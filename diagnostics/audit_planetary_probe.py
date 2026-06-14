#!/usr/bin/env python
"""audit_planetary_probe.py -- READ-ONLY diagnostic for AUDIT.md (not part of pipeline).

Computes per-degree power spectra and the exact eps(L) curve for Earth / Moon /
Mars geoids, then tests whether the 'Moon needs MORE coefficients than Earth to
reach 1% despite a steeper fitted slope' effect is real or a power-law artifact.
Writes nothing to results/.  Prints a report only.
"""
import os
import sys

# Allow running from anywhere: the pipeline modules live in the repo root.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import config as C
import shtrunc as S


def analyse(body, field):
    s = field["s"]
    lref = field["lref"]
    fit_range = field["fit_range"]
    # per-degree power spectrum sigma_l^2 = sum_m c_lm^2  (4pi norm)
    Pl = s.spectrum()                      # index = degree, 0..lref
    deg = np.arange(len(Pl))
    total = Pl.sum()
    # exact eps(L)^2 = (sum_{l>L} Pl) / (sum_l Pl)  -- Parseval, no grid needed
    tail = np.array([Pl[L + 1:].sum() for L in range(lref + 1)])
    eps = np.sqrt(tail / total)
    Larr = np.arange(lref + 1)
    # fitted slope of eps vs L over fit_range (log-log OLS), same window as pipeline
    lo, hi = fit_range
    m = (Larr >= lo) & (Larr <= hi) & (eps > 0)
    pslope, pint = np.polyfit(np.log10(Larr[m]), np.log10(eps[m]), 1)
    # power-law extrapolation of eps to find where it WOULD cross 1%
    L_pl = 10 ** ((np.log10(0.01) - pint) / pslope)
    # actual 1% crossing by interpolation on the exact curve
    def cross(level):
        idx = np.where(eps <= level)[0]
        if len(idx) == 0:
            return None
        i = idx[0]
        if i == 0:
            return 0.0
        x0, x1 = np.log10(Larr[i - 1]), np.log10(Larr[i])
        y0, y1 = np.log10(eps[i - 1]), np.log10(eps[i])
        return 10 ** (x0 + (np.log10(level) - y0) * (x1 - x0) / (y1 - y0))
    L1 = cross(0.01)
    # spectral-slope of sigma_l^2 over fit window (unweighted, for tail diagnosis)
    ms = (deg >= lo) & (deg <= hi) & (Pl > 0)
    aslope, aint = np.polyfit(np.log10(deg[ms]), np.log10(Pl[ms]), 1)
    # heavy-tail test: compare actual Pl at high degree to the power-law fit
    hi_band = (deg > hi) & (deg <= lref) & (Pl > 0)
    if hi_band.any():
        pred = 10 ** (aint + aslope * np.log10(deg[hi_band]))
        excess = Pl[hi_band] / pred           # >1 => heavier than power law
        tail_excess_med = float(np.median(excess))
        # fraction of TOTAL power that lives above the fit window upper edge
        frac_above_hi = float(Pl[deg > hi].sum() / total)
    else:
        tail_excess_med = float("nan")
        frac_above_hi = float("nan")
    # fraction of power above the 1% crossing degree (sanity)
    print("=" * 70)
    print("%-6s lref=%d  fit=[%d,%d]" % (body, lref, lo, hi))
    print("  eps-curve slope (over fit)      p = %.4f" % pslope)
    print("  sigma_l^2 slope (over fit)  -alpha = %.4f  (alpha=%.4f)" % (aslope, -aslope))
    print("  exact 1%% crossing  L_1%%        = %.2f  -> coeffs=%d" %
          (L1, (int(np.ceil(L1)) + 1) ** 2))
    print("  power-law-extrapolated 1%% L    = %.2f" % L_pl)
    print("  (actual - extrap) at 1%%        = %+.2f degrees" % (L1 - L_pl))
    print("  frac of TOTAL power above l=%d  = %.4f%%" % (hi, 100 * frac_above_hi))
    print("  median Pl/powerlaw in (%d,%d]  = %.3f  (>1 = heavier-than-fit tail)" %
          (hi, lref, tail_excess_med))
    # print eps at a few common degrees for direct cross-body comparison
    for L in [90, 150, 190, 200, 250, 300]:
        if L <= lref:
            print("    eps(L=%3d) = %.4f%%" % (L, 100 * eps[L]))
    return dict(body=body, eps=eps, Pl=Pl, L1=L1, pslope=pslope, lref=lref)


def main():
    fields = [
        ("earth", S.gravity_scalar_field()),
        ("moon", S.planetary_geoid_field("moon")),
        ("mars", S.planetary_geoid_field("mars")),
    ]
    res = {}
    for body, f in fields:
        res[body] = analyse(body, f)
    print("=" * 70)
    print("DIRECT EARTH vs MOON (both lref=360, identical pipeline):")
    e, mo = res["earth"], res["moon"]
    print("  Earth: slope %.3f, L_1%%=%.2f" % (e["pslope"], e["L1"]))
    print("  Moon : slope %.3f, L_1%%=%.2f" % (mo["pslope"], mo["L1"]))
    print("  Moon steeper slope? %s" % (mo["pslope"] < e["pslope"]))
    print("  Moon later 1%% crossing? %s" % (mo["L1"] > e["L1"]))
    # at which degree does Moon eps exceed Earth eps?
    L = np.arange(361)
    diff = mo["eps"][:361] - e["eps"][:361]
    pos = np.where(diff > 0)[0]
    if len(pos):
        print("  Moon eps > Earth eps for degrees: %d..%d (max gap %.4f%% at l=%d)" %
              (pos[0], pos[-1], 100 * diff.max(), int(np.argmax(diff))))


if __name__ == "__main__":
    main()
