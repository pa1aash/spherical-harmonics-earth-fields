"""
shtrunc.py  --  Core analysis for spherical-harmonic spectral truncation of
Earth's gravity (EGM2008) and magnetic (IGRF-13) fields.

Primary outcome
---------------
The relative L2(S^2) reconstruction error

        eps(l_max) = || f - S_{l_max} f ||  /  || f ||

evaluated with proper spherical-area (Gauss-Legendre quadrature) weighting, where
f is a real, band-limited scalar field expanded to a reference degree l_ref and
S_{l_max} f is the same field truncated at degree l_max.

Design notes (see README.md for the full rationale)
---------------------------------------------------
* We analyse a SCALAR derived field per dataset:
    - gravity  -> geoid undulation N (metres), relative to the WGS84 normal
                  ellipsoid (so the J2 flattening / reference ellipsoid is
                  removed and maps show anomalies).  Degrees 0 and 1 are also
                  removed (constant offset + geocentre term).
    - magnetic -> radial field B_r (nT) at Earth's surface, all degrees 1..13.
* The geoid is built with first-order Bruns (linear in the Stokes coefficients)
  so the analysed field is EXACTLY band-limited.  Truncating this scalar field at
  degree l is therefore identical to truncating the source model at degree l,
  because the geoid / B_r synthesis is diagonal in degree.
* Quadrature: Gauss-Legendre (GLQ) grids give an EXACT discrete L2 inner product
  for band-limited fields, so the grid-based eps equals the analytic Parseval
  prediction to numerical precision (this is the verification cross-check).
"""
from __future__ import annotations

import json
import os

import numpy as np
import pyshtools as pysh
import pyshtools.datasets.Earth as Earth
import boule

import config as C


# --------------------------------------------------------------------------- #
# 1.  Data loading + scalar-field synthesis
# --------------------------------------------------------------------------- #
def _zero_low_degrees(coeffs, lmin):
    """Return a copy of an SHCoeffs with all degrees < lmin set to zero."""
    out = coeffs.copy()
    out.coeffs[:, :lmin, :] = 0.0
    return out


def gravity_scalar_field():
    """EGM2008 geoid undulation (m) as a 4pi-normalised SHCoeffs scalar field.

    Returns a dict with the field and its provenance/metadata.
    """
    grav = Earth.EGM2008(lmax=C.GRAV_LREF)            # SHGravRealCoeffs (4pi)
    ell = boule.WGS84
    # First-order Bruns geoid on a DH grid at the reference bandwidth.
    geoid = grav.geoid(ell, lmax=C.GRAV_LREF, lmax_calc=C.GRAV_LREF,
                       order=C.GRAV_GEOID_ORDER)
    grid = geoid.geoid                                # DHRealGrid, units = m
    s = grid.expand()                                 # SHCoeffs (4pi), lmax=lref
    s = _zero_low_degrees(s, lmin=2)                  # remove deg 0 (offset) & 1
    prov = ("EGM2008 (Pavlis et al. 2012), tide-free, via pyshtools.datasets."
            "Earth.EGM2008 -> ICGEM. Derived field: geoid undulation N relative "
            "to the WGS84 normal ellipsoid (boule.WGS84), first-order Bruns; "
            "degrees 0 and 1 removed; reference degree l_ref=%d." % C.GRAV_LREF)
    return dict(
        key="gravity", label="Gravity (EGM2008 geoid)", short="gravity",
        color=C.COLOR_GRAVITY, units="m", field_symbol="N",
        s=s, lref=C.GRAV_LREF, lmax_grid=C.GRAV_LMAX_GRID,
        map_lmax=C.GRAV_MAP_LMAX, lmax_list=C.GRAV_LMAX_LIST,
        fit_range=C.GRAV_FIT_RANGE, map_degrees=C.GRAV_MAP_DEGREES,
        spectrum_label="Geoid degree variance", spectrum_units="m$^2$",
        secondary=False, provenance=prov,
    )


def _magnetic_from_coeffs(mag, lref, lmax_grid, map_lmax, lmax_list, fit_range,
                          key, label, short, color, provenance, secondary=False):
    """Common builder: synthesise B_r (nT) at r0 and return the field dict."""
    grid = mag.expand(lmax=lref, lmax_calc=lref)      # SHMagGrid at r = r0
    rad = grid.rad                                     # DHRealGrid, B_r (nT)
    s = rad.expand()                                   # SHCoeffs (4pi)
    s = _zero_low_degrees(s, lmin=1)                   # (no degree-0 monopole)
    return dict(
        key=key, label=label, short=short, color=color, units="nT",
        field_symbol="B_r", s=s, lref=lref, lmax_grid=lmax_grid,
        map_lmax=map_lmax, lmax_list=lmax_list, fit_range=fit_range,
        map_degrees=None,
        spectrum_label="Lowes--Mauersberger spectrum $R_l$",
        spectrum_units="nT$^2$", secondary=secondary,
        # conventional geomagnetic spectrum, computed from Gauss coefficients:
        lowes=lowes_mauersberger(mag, lref),
        provenance=provenance,
    )


def magnetic_scalar_field():
    """IGRF-13 radial field B_r (nT) at Earth's surface, degrees 1..13."""
    mag = Earth.IGRF_13(lmax=C.MAG_LREF, year=C.MAG_YEAR)
    prov = ("IGRF-13 (Alken et al. 2021) epoch %.1f, via pyshtools.datasets."
            "Earth.IGRF_13 -> NOAA NCEI. Derived field: radial component B_r at "
            "Earth's surface (r0 = %.1f km); all degrees 1..%d retained."
            % (C.MAG_YEAR, mag.r0 / 1e3, C.MAG_LREF))
    return _magnetic_from_coeffs(
        mag, C.MAG_LREF, C.MAG_LMAX_GRID, C.MAG_MAP_LMAX, C.MAG_LMAX_LIST,
        C.MAG_FIT_RANGE, key="magnetic", label="Magnetic (IGRF-13 $B_r$)",
        short="magnetic", color=C.COLOR_MAGNETIC, provenance=prov)


def lithospheric_scalar_field():
    """Optional: NGDC-720 V3 crustal B_r (nT), a longer high-degree magnetic
    curve.  Returns None if the dataset cannot be downloaded."""
    try:
        mag = Earth.NGDC_720_V3(lmax=C.LITHO_LREF)
    except Exception as exc:                           # pragma: no cover
        print("  [litho] NGDC-720 unavailable (%s); skipping." % exc)
        return None
    prov = ("NGDC-720 V3 (Maus 2010) lithospheric model, via pyshtools.datasets."
            "Earth.NGDC_720_V3 -> NOAA NCEI. Derived field: crustal B_r at "
            "Earth's surface; degrees 16..%d (degrees <16 are zero by "
            "construction). SECONDARY/optional curve." % C.LITHO_LREF)
    return _magnetic_from_coeffs(
        mag, C.LITHO_LREF, C.LITHO_LMAX_GRID, C.LITHO_LMAX_GRID,
        C.LITHO_LMAX_LIST, C.LITHO_FIT_RANGE, key="lithospheric",
        label="Magnetic crustal (NGDC-720 $B_r$)", short="lithospheric",
        color=C.COLOR_LITHO, provenance=prov, secondary=True)


def lowes_mauersberger(mag, lref):
    """Lowes--Mauersberger spatial power spectrum R_l = (l+1) sum_m (g^2 + h^2)
    at the reference radius, from Schmidt-normalised Gauss coefficients (nT^2).
    """
    # Convert to Schmidt-normalised real arrays (g,h) -> array[2, l+1, m+1].
    sch = mag.convert(normalization="schmidt", csphase=1)
    arr = sch.to_array()                # shape (2, lref+1, lref+1)
    ls = np.arange(lref + 1)
    power = np.sum(arr[0] ** 2 + arr[1] ** 2, axis=1)   # sum over m, per degree
    Rl = (ls + 1) * power
    return ls, Rl


# --------------------------------------------------------------------------- #
# 2.  Grid + exact spherical-area (GLQ) weights
# --------------------------------------------------------------------------- #
def glq_setup(lmax_grid):
    """Return (zeros, lat_weights, area_weights_2d, nlat, nlon) for a GLQ grid.

    area_weights sum to 4*pi and give an EXACT discrete integral over S^2 for
    fields band-limited to <= lmax_grid:  integral f dOmega = sum_ij W_ij f_ij.
    """
    zeros, w = pysh.expand.SHGLQ(lmax_grid)            # w: Gauss-Legendre weights
    nlat = lmax_grid + 1
    nlon = 2 * lmax_grid + 1
    dphi = 2.0 * np.pi / nlon
    W = w[:, None] * dphi                               # (nlat, 1) -> broadcast
    W = np.broadcast_to(W, (nlat, nlon)).copy()
    return zeros, w, W, nlat, nlon


def expand_on_glq(s, zeros, lmax_grid):
    """Expand SHCoeffs s on the GLQ nodes `zeros` at bandwidth lmax_grid.

    extend=False so the grid is exactly (lmax+1) x (2*lmax+1) with no duplicated
    360-degree meridian -- required for correct (non-double-counted) quadrature.
    """
    sp = s.pad(lmax_grid) if s.lmax != lmax_grid else s
    grid = sp.expand(grid="GLQ", zeros=zeros, extend=False)
    return grid.data


def truncate(s, lmax):
    """Copy of s with all degrees > lmax set to zero."""
    out = s.copy()
    if lmax < out.lmax:
        out.coeffs[:, lmax + 1:, :] = 0.0
    return out


# --------------------------------------------------------------------------- #
# 3.  epsilon(l_max): grid-based (primary) and Parseval (cross-check)
# --------------------------------------------------------------------------- #
def epsilon_curve(field):
    """Compute the truncation-error curve for one field.

    Returns a dict with:
        lmax            (n,)        truncation degrees
        eps_grid        (n,)        area-weighted relative L2 error (PRIMARY)
        eps_parseval    (n,)        analytic Parseval prediction (cross-check)
        num_cell        (n, ncells) per-cell weighted squared residual (float32)
        den_cell        (ncells,)   per-cell weighted squared reference value
        Pl              (lref+1,)   4pi degree variance of the analysed field
    """
    s = field["s"]
    lmax_grid = field["lmax_grid"]
    lmax_list = np.asarray(field["lmax_list"], dtype=int)

    zeros, w, W, nlat, nlon = glq_setup(lmax_grid)
    Wf = W.ravel()
    f_ref = expand_on_glq(s, zeros, lmax_grid).ravel()
    den_cell = Wf * f_ref ** 2
    total_ref = den_cell.sum()                          # = integral f_ref^2 dOmega

    n = len(lmax_list)
    ncells = f_ref.size
    num_cell = np.empty((n, ncells), dtype=np.float32)
    eps_grid = np.empty(n)
    for i, lm in enumerate(lmax_list):
        f_tr = expand_on_glq(truncate(s, int(lm)), zeros, lmax_grid).ravel()
        nc = Wf * (f_ref - f_tr) ** 2
        num_cell[i] = nc.astype(np.float32)
        eps_grid[i] = np.sqrt(nc.sum() / total_ref)

    # Analytic Parseval prediction from the field's own degree variance.
    Pl = s.spectrum()                                   # 4pi power per degree
    tail = np.array([Pl[lm + 1:].sum() for lm in lmax_list])
    eps_parseval = np.sqrt(tail / Pl.sum())

    return dict(lmax=lmax_list, eps_grid=eps_grid, eps_parseval=eps_parseval,
                num_cell=num_cell, den_cell=den_cell, total_ref=total_ref,
                Pl=Pl, ncells=ncells)


# --------------------------------------------------------------------------- #
# 4.  Bootstrap over random grid-cell subsets (area-weighted)
# --------------------------------------------------------------------------- #
def bootstrap(curve, field, rng):
    """Bootstrap eps(l_max), the decay exponent, and threshold l_max values by
    repeatedly evaluating the area-weighted error on random subsets of cells."""
    num_cell = curve["num_cell"]            # (n, ncells) float32
    den_cell = curve["den_cell"]            # (ncells,)
    lmax = curve["lmax"]
    ncells = curve["ncells"]
    n = len(lmax)

    n_sub = max(50, int(round(C.BOOTSTRAP_SUBSET_FRACTION * ncells)))
    n_sub = min(n_sub, ncells)

    eps_boot = np.empty((C.N_BOOTSTRAP, n))
    for b in range(C.N_BOOTSTRAP):
        idx = rng.choice(ncells, size=n_sub, replace=False)
        den_b = den_cell[idx].sum()
        num_b = num_cell[:, idx].sum(axis=1)           # (n,)
        eps_boot[b] = np.sqrt(num_b / den_b)

    eps_lo = np.percentile(eps_boot, C.CI_LOW, axis=0)
    eps_hi = np.percentile(eps_boot, C.CI_HIGH, axis=0)

    # Decay exponent on each bootstrap curve.
    fit_lo, fit_hi = field["fit_range"]
    fitmask = (lmax >= fit_lo) & (lmax <= fit_hi)
    exp_boot = np.array([fit_loglog(lmax[fitmask], eps_boot[b][fitmask])[0]
                         for b in range(C.N_BOOTSTRAP)])

    # Threshold l_max on each bootstrap curve.
    thr_boot = {t: [] for t in C.THRESHOLDS}
    for b in range(C.N_BOOTSTRAP):
        cr = crossing_degrees(lmax, eps_boot[b], C.THRESHOLDS)
        for t in C.THRESHOLDS:
            if cr[t] is not None:
                thr_boot[t].append(cr[t])

    return dict(
        eps_boot=eps_boot, eps_lo=eps_lo, eps_hi=eps_hi,
        exp_lo=np.percentile(exp_boot, C.CI_LOW),
        exp_hi=np.percentile(exp_boot, C.CI_HIGH),
        exp_boot=exp_boot,
        thr_ci={t: (np.percentile(thr_boot[t], C.CI_LOW),
                    np.percentile(thr_boot[t], C.CI_HIGH))
                if len(thr_boot[t]) > 1 else (None, None)
                for t in C.THRESHOLDS},
        n_sub=n_sub,
    )


# --------------------------------------------------------------------------- #
# 5.  Log-log fit and threshold crossing
# --------------------------------------------------------------------------- #
def fit_loglog(lmax, eps):
    """OLS fit of log10(eps) vs log10(l_max).  Returns (slope, intercept, r2)."""
    m = (eps > 0) & (lmax > 0)
    x = np.log10(lmax[m].astype(float))
    y = np.log10(eps[m])
    if x.size < 2:
        return np.nan, np.nan, np.nan
    A = np.vstack([x, np.ones_like(x)]).T
    (slope, intercept), *_ = np.linalg.lstsq(A, y, rcond=None)
    yhat = slope * x + intercept
    ss_res = np.sum((y - yhat) ** 2)
    ss_tot = np.sum((y - y.mean()) ** 2)
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else np.nan
    return slope, intercept, r2


def crossing_degrees(lmax, eps, thresholds):
    """For each threshold, the (interpolated) l_max where eps first drops to it.

    eps is assumed monotonically non-increasing in l_max.  Interpolation is
    linear in (log10 eps) vs l_max.  Returns {threshold: l_max or None}.
    """
    lmax = np.asarray(lmax, float)
    eps = np.asarray(eps, float)
    order = np.argsort(lmax)
    lmax, eps = lmax[order], eps[order]
    out = {}
    for t in thresholds:
        if eps.min() > t:                # never gets that low
            out[t] = None
            continue
        if eps.max() <= t:               # already below at the smallest l_max
            out[t] = float(lmax[0])
            continue
        # first index where eps <= t
        k = np.argmax(eps <= t)
        if k == 0:
            out[t] = float(lmax[0])
            continue
        e1, e0 = eps[k], eps[k - 1]      # e0 > t >= e1
        l1, l0 = lmax[k], lmax[k - 1]
        if e1 <= 0 or e0 <= 0:           # linear fallback if eps hits zero
            frac = (e0 - t) / (e0 - e1)
        else:
            frac = (np.log10(e0) - np.log10(t)) / (np.log10(e0) - np.log10(e1))
        out[t] = float(l0 + frac * (l1 - l0))
    return out


# --------------------------------------------------------------------------- #
# 6.  Compression ratio
# --------------------------------------------------------------------------- #
def compression_ratio(lmax, lref):
    """#coeffs(l<=l_max) / #coeffs(l<=l_ref) = (l_max+1)^2 / (l_ref+1)^2."""
    return (np.asarray(lmax, float) + 1) ** 2 / (lref + 1) ** 2


# --------------------------------------------------------------------------- #
# 7.  Self-tests (quadrature exactness)
# --------------------------------------------------------------------------- #
def selftest_quadrature(field):
    """Check that (a) the GLQ weights integrate the sphere to 4*pi and (b) the
    grid mean-square equals 4*pi * sum_l P_l (Parseval) for the analysed field.
    Returns a dict of diagnostics."""
    s = field["s"]
    zeros, w, W, nlat, nlon = glq_setup(field["lmax_grid"])
    area = W.sum()
    f = expand_on_glq(s, zeros, field["lmax_grid"])
    integral_f2 = (W * f ** 2).sum()
    parseval_f2 = 4.0 * np.pi * s.spectrum().sum()
    return dict(area=area, area_err=abs(area - 4 * np.pi),
                integral_f2=integral_f2, parseval_f2=parseval_f2,
                rel_err=abs(integral_f2 - parseval_f2) / parseval_f2)


# --------------------------------------------------------------------------- #
# 8.  Drive one field end-to-end
# --------------------------------------------------------------------------- #
def analyse_field(field, rng):
    curve = epsilon_curve(field)
    boot = bootstrap(curve, field, rng)

    slope, intercept, r2 = fit_loglog(
        curve["lmax"][(curve["lmax"] >= field["fit_range"][0]) &
                      (curve["lmax"] <= field["fit_range"][1])],
        curve["eps_grid"][(curve["lmax"] >= field["fit_range"][0]) &
                          (curve["lmax"] <= field["fit_range"][1])])
    thr = crossing_degrees(curve["lmax"], curve["eps_grid"], C.THRESHOLDS)
    qa = selftest_quadrature(field)

    # Parseval verification: max relative discrepancy where eps is meaningful.
    eg, ep = curve["eps_grid"], curve["eps_parseval"]
    good = ep > 1e-6
    pars_max_rel = float(np.max(np.abs(eg[good] - ep[good]) / ep[good])) \
        if good.any() else 0.0
    pars_pass = pars_max_rel < C.PARSEVAL_RTOL

    # Monotonicity (allow tiny numerical noise).
    mono = bool(np.all(np.diff(eg) <= 1e-9))

    return dict(field=field, curve=curve, boot=boot,
                fit=dict(slope=slope, intercept=intercept, r2=r2),
                thresholds=thr, qa=qa,
                parseval=dict(max_rel=pars_max_rel, passed=pars_pass),
                monotonic=mono)
