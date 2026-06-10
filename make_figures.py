#!/usr/bin/env python
"""
make_figures.py  --  One-command, end-to-end reproduction of the entire study.

    python make_figures.py

Loads EGM2008 (gravity) and IGRF-13 (magnetic) via pyshtools' built-in datasets,
synthesises the analysed scalar fields (geoid undulation; radial field B_r),
computes the area-weighted relative L2(S2) truncation error eps(l_max) with
bootstrap 95% CIs, fits the log-log decay exponent, extracts 10/5/1% threshold
degrees, produces Figures 1-5, writes results/ tables, and runs the Parseval and
monotonicity verifications (PASS/FAIL).
"""
from __future__ import annotations

import json
import os
import platform
import sys

import numpy as np

import config as C
import shtrunc as S
import figures as F


def _versions():
    import scipy, matplotlib, pandas, pyshtools, boule
    v = dict(python=platform.python_version(), numpy=np.__version__,
             scipy=scipy.__version__, matplotlib=matplotlib.__version__,
             pandas=pandas.__version__, pyshtools=pyshtools.__version__,
             boule=boule.__version__)
    try:
        import cartopy
        v["cartopy"] = cartopy.__version__
    except Exception:
        v["cartopy"] = "unavailable"
    return v


def main():
    os.makedirs(C.DIR_FIGURES, exist_ok=True)
    os.makedirs(C.DIR_RESULTS, exist_ok=True)

    print("=" * 72)
    print("Spherical-harmonic spectral truncation of Earth's fields (Seed 1A)")
    print("=" * 72)
    print("RANDOM_SEED = %d   N_BOOTSTRAP = %d   subset fraction = %.2f"
          % (C.RANDOM_SEED, C.N_BOOTSTRAP, C.BOOTSTRAP_SUBSET_FRACTION))
    versions = _versions()
    print("versions:", ", ".join("%s=%s" % kv for kv in versions.items()))

    # ----------------------------------------------------------------- load
    print("\n[1/5] Loading data and synthesising fields ...")
    grav_field = S.gravity_scalar_field()
    mag_field = S.magnetic_scalar_field()
    fields = [grav_field, mag_field]
    litho_field = S.lithospheric_scalar_field() if C.INCLUDE_LITHOSPHERIC else None
    if litho_field is not None:
        fields.append(litho_field)
    for f in fields:
        print("   - %-28s l_ref=%-4d grid=%-4d  %s"
              % (f["label"], f["lref"], f["lmax_grid"], "[%s]" % f["units"]))

    # ----------------------------------------------------------------- analyse
    print("\n[2/5] Computing eps(l_max), bootstrap CIs, fits, thresholds ...")
    rng = np.random.default_rng(C.RANDOM_SEED)
    results = []
    for f in fields:
        r = S.analyse_field(f, rng)
        results.append(r)
        print("   - %-28s p_hat=%+.3f (R2=%.3f)  Parseval=%s  monotonic=%s"
              % (f["label"], r["fit"]["slope"], r["fit"]["r2"],
                 "PASS" if r["parseval"]["passed"] else "FAIL", r["monotonic"]))
    grav_res, mag_res = results[0], results[1]

    # ----------------------------------------------------------------- figures
    print("\n[3/5] Rendering figures ...")
    captions = []
    p, cap = F.figure1_reconstructions(grav_field); captions.append(("Figure 1", cap)); print("   -", os.path.basename(p[0]))
    p, cap = F.figure2_error_curves(results);       captions.append(("Figure 2", cap)); print("   -", os.path.basename(p[0]))
    p, cap = F.figure3_spectra(grav_res, mag_res);  captions.append(("Figure 3", cap)); print("   -", os.path.basename(p[0]))
    p, cap = F.figure4_pareto(results);             captions.append(("Figure 4", cap)); print("   -", os.path.basename(p[0]))
    p, cap = F.figure5_residual(grav_res);          captions.append(("Figure 5", cap)); print("   -", os.path.basename(p[0]))
    cap_path = F.write_captions(captions)
    print("   -", os.path.basename(cap_path))

    # ----------------------------------------------------------------- results
    print("\n[4/5] Writing results tables ...")
    write_results(results, versions)

    # ----------------------------------------------------------------- verify
    print("\n[5/5] Verification")
    ok = verify(results)

    print("\n" + "=" * 72)
    print("HEADLINE NUMBERS")
    print("=" * 72)
    for r in results:
        f = r["field"]
        thr = r["thresholds"]
        thr_s = ", ".join("%s:%s" % ("%g%%" % (t * 100),
                          ("--" if thr[t] is None else "l=%.1f" % thr[t]))
                          for t in C.THRESHOLDS)
        print("%-28s decay exponent p_hat = %+.2f  [%.2f, %.2f]"
              % (f["label"], r["fit"]["slope"], r["boot"]["exp_lo"],
                 r["boot"]["exp_hi"]))
        print("%-28s thresholds: %s" % ("", thr_s))
    print("=" * 72)
    print("ALL CHECKS PASSED" if ok else "*** SOME CHECKS FAILED ***")
    return 0 if ok else 1


# --------------------------------------------------------------------------- #
def write_results(results, versions):
    import pandas as pd

    # thresholds.csv  (extended marker levels: 15/10/5/2.5/1%, with bootstrap CI)
    rows = []
    for r in results:
        f = r["field"]
        lm = np.asarray(r["curve"]["lmax"])
        eps_boot = r["boot"]["eps_boot"]                 # (B, n)
        cen = S.crossing_degrees(lm, r["curve"]["eps_grid"], C.MARKER_THRESHOLDS)
        for t in C.MARKER_THRESHOLDS:
            l_at = cen[t]
            vals = [S.crossing_degrees(lm, eps_boot[b], [t])[t]
                    for b in range(eps_boot.shape[0])]
            vals = [v for v in vals if v is not None]
            lo, hi = ((np.percentile(vals, C.CI_LOW),
                       np.percentile(vals, C.CI_HIGH))
                      if len(vals) > 1 else (None, None))
            cr = None if l_at is None else (l_at + 1) ** 2 / (f["lref"] + 1) ** 2
            ncoef = None if l_at is None else (int(np.ceil(l_at)) + 1) ** 2
            rows.append(dict(field=f["key"], field_label=f["label"],
                             threshold=t, threshold_pct=t * 100,
                             lmax=None if l_at is None else round(l_at, 2),
                             lmax_ci_low=None if lo is None else round(lo, 2),
                             lmax_ci_high=None if hi is None else round(hi, 2),
                             frac_coeffs_retained=None if cr is None else round(cr, 6),
                             n_coeffs=ncoef, l_ref=f["lref"]))
    df_thr = pd.DataFrame(rows)
    df_thr.to_csv(os.path.join(C.DIR_RESULTS, "thresholds.csv"), index=False)

    # epsilon_curves.csv
    crows = []
    for r in results:
        f = r["field"]
        lm = np.asarray(r["curve"]["lmax"])
        cr = S.compression_ratio(lm, f["lref"])
        for i, lv in enumerate(lm):
            crows.append(dict(field=f["key"], lmax=int(lv),
                              eps_grid=r["curve"]["eps_grid"][i],
                              eps_parseval=r["curve"]["eps_parseval"][i],
                              eps_ci_low=r["boot"]["eps_lo"][i],
                              eps_ci_high=r["boot"]["eps_hi"][i],
                              frac_coeffs_retained=cr[i],
                              n_coeffs=int((lv + 1) ** 2)))
    pd.DataFrame(crows).to_csv(
        os.path.join(C.DIR_RESULTS, "epsilon_curves.csv"), index=False)

    # fit.json
    fit = dict(seed=C.RANDOM_SEED, n_bootstrap=C.N_BOOTSTRAP,
               bootstrap_subset_fraction=C.BOOTSTRAP_SUBSET_FRACTION,
               versions=versions, fields={})
    for r in results:
        f = r["field"]
        fit["fields"][f["key"]] = dict(
            label=f["label"], units=f["units"], l_ref=f["lref"],
            decay_exponent=r["fit"]["slope"],
            decay_exponent_ci=[r["boot"]["exp_lo"], r["boot"]["exp_hi"]],
            intercept_log10=r["fit"]["intercept"], r2=r["fit"]["r2"],
            fit_range=list(f["fit_range"]),
            parseval_max_rel_error=r["parseval"]["max_rel"],
            parseval_pass=bool(r["parseval"]["passed"]),
            monotonic=bool(r["monotonic"]),
            quadrature_area_error=r["qa"]["area_err"],
            quadrature_parseval_rel_error=r["qa"]["rel_err"],
            provenance=f["provenance"])
    with open(os.path.join(C.DIR_RESULTS, "fit.json"), "w") as fh:
        json.dump(fit, fh, indent=2)

    # summary.txt
    lines = []
    lines.append("Spherical-harmonic spectral truncation of Earth's fields")
    lines.append("Seed 1A: gravity (EGM2008) vs magnetic (IGRF-13)")
    lines.append("=" * 64)
    lines.append("Random seed: %d   bootstrap resamples: %d   subset frac: %.2f"
                 % (C.RANDOM_SEED, C.N_BOOTSTRAP, C.BOOTSTRAP_SUBSET_FRACTION))
    lines.append("Software: " + ", ".join("%s=%s" % kv for kv in versions.items()))
    lines.append("")
    lines.append("Primary outcome: relative L2(S2) reconstruction error")
    lines.append("  eps(l_max) = ||f - S_{l_max} f|| / ||f||  (area-weighted, GLQ)")
    lines.append("")
    for r in results:
        f = r["field"]
        lines.append("-" * 64)
        lines.append("FIELD: %s   [analysed scalar field: %s, %s]"
                     % (f["label"], f["field_symbol"], f["units"]))
        lines.append("  provenance: " + f["provenance"])
        lines.append("  reference degree l_ref = %d" % f["lref"])
        lines.append("  decay exponent p_hat = %+.3f  (95%% CI [%.3f, %.3f], "
                     "R^2=%.3f, fit l_max in [%d,%d])"
                     % (r["fit"]["slope"], r["boot"]["exp_lo"],
                        r["boot"]["exp_hi"], r["fit"]["r2"],
                        f["fit_range"][0], f["fit_range"][1]))
        for t in C.THRESHOLDS:
            l_at = r["thresholds"][t]
            lo, hi = r["boot"]["thr_ci"][t]
            if l_at is None:
                lines.append("  eps < %4.0f%%: not reached within l_ref"
                             % (t * 100))
            else:
                lines.append("  eps < %4.0f%%: l_max = %6.1f  (95%% CI [%.1f, "
                             "%.1f]),  %d coeffs, %.3f%% of reference"
                             % (t * 100, l_at,
                                lo if lo is not None else float("nan"),
                                hi if hi is not None else float("nan"),
                                (int(np.ceil(l_at)) + 1) ** 2,
                                100 * (l_at + 1) ** 2 / (f["lref"] + 1) ** 2))
        lines.append("  VERIFICATION: Parseval %s (max rel err %.2e); "
                     "monotonic %s; quadrature area err %.2e"
                     % ("PASS" if r["parseval"]["passed"] else "FAIL",
                        r["parseval"]["max_rel"],
                        r["monotonic"], r["qa"]["area_err"]))
    lines.append("-" * 64)
    lines.append("NOTES (see AUDIT_REPORT.md):")
    lines.append("  * Fair comparison: each field's eps is measured against ITS "
                 "OWN reference degree (gravity 360, magnetic main field 13). The")
    lines.append("    decay exponent (log-log slope) is the scale-free comparator. "
                 "The IGRF main field decays fastest because it is a deep-core,")
    lines.append("    dipole-dominated signal that is intrinsically band-limited "
                 "to l<=13; the geoid is intermediate; the CRUSTAL magnetic field")
    lines.append("    decays SLOWER than gravity. So 'magnetic compresses better' "
                 "is true ONLY for the core/main field, not magnetism in general.")
    lines.append("  * Gravity threshold sensitivity: the geoid's low-degree power "
                 "(esp. degree 2) depends on the reference-ellipsoid/tide-system")
    lines.append("    treatment; dropping degree 2 raises the 1%% threshold from "
                 "~191 to ~219. The decay exponent and the qualitative gap are")
    lines.append("    robust to this choice. Magnetic results are verified against "
                 "the raw Gauss coefficients to ~1e-13 (no such sensitivity).")
    with open(os.path.join(C.DIR_RESULTS, "summary.txt"), "w") as fh:
        fh.write("\n".join(lines) + "\n")

    _write_numbers_tex(results)
    print("   - thresholds.csv, epsilon_curves.csv, fit.json, summary.txt, numbers.tex")


# --------------------------------------------------------------------------- #
def _write_numbers_tex(results):
    """Emit results/numbers.tex (and a copy next to main.tex) with \\newcommand
    macros for every headline number.  Rerun make_figures.py + recompile to
    propagate any change end-to-end with zero manual .tex edits."""

    def _fmt(v, decimals=3):
        return "%.*f" % (decimals, v)

    def _ncoef_ceil(l_at):
        return (int(np.ceil(l_at)) + 1) ** 2

    def _tex_approx(n):
        """Large coeff count as LaTeX '37{,}249' (comma separator, no ~)."""
        s = "%d" % n
        if len(s) > 3:
            s = s[:-3] + "{,}" + s[-3:]
        return s

    # Pull extra threshold (2.5%) from the stored curve — it is not in the
    # primary C.THRESHOLDS dict but lives in the full epsilon curve.
    def _thr_025(r):
        return S.crossing_degrees(
            r["curve"]["lmax"], r["curve"]["eps_grid"], [0.025])[0.025]

    grav_r, mag_r = results[0], results[1]
    lith_r = results[2] if len(results) > 2 else None

    gfit = grav_r["fit"]; gboot = grav_r["boot"]; gthr = grav_r["thresholds"]
    mfit = mag_r["fit"];  mboot = mag_r["boot"];  mthr = mag_r["thresholds"]

    macros = [
        ("% Gravity (EGM2008 geoid)", None),
        ("\\gravSlope",        _fmt(gfit["slope"])),
        ("\\gravSlopeCILo",    _fmt(gboot["exp_lo"])),
        ("\\gravSlopeCIHi",    _fmt(gboot["exp_hi"])),
        ("\\gravRsq",          _fmt(gfit["r2"])),
        ("\\gravLten",         _fmt(gthr[0.10], 1)),
        ("\\gravLfive",        _fmt(gthr[0.05], 1)),
        ("\\gravLtwofive",     _fmt(_thr_025(grav_r), 1)),
        ("\\gravLone",         _fmt(gthr[0.01], 1)),
        ("\\gravCoeffsOnePct", _tex_approx(_ncoef_ceil(gthr[0.01]))),
        ("% Magnetic main field (IGRF-13 B_r)", None),
        ("\\magSlope",         _fmt(mfit["slope"])),
        ("\\magSlopeCILo",     _fmt(mboot["exp_lo"])),
        ("\\magSlopeCIHi",     _fmt(mboot["exp_hi"])),
        ("\\magRsq",           _fmt(mfit["r2"])),
        ("\\magLten",          _fmt(mthr[0.10], 1)),
        ("\\magLfive",         _fmt(mthr[0.05], 1)),
        ("\\magLtwofive",      _fmt(_thr_025(mag_r), 1)),
        ("\\magLone",          _fmt(mthr[0.01], 1)),
        ("\\magCoeffsOnePct",  "%d" % _ncoef_ceil(mthr[0.01])),
    ]
    if lith_r:
        lfit = lith_r["fit"]; lboot = lith_r["boot"]; lthr = lith_r["thresholds"]
        macros += [
            ("% Crustal magnetic (NGDC-720 B_r)", None),
            ("\\lithSlope",        _fmt(lfit["slope"])),
            ("\\lithSlopeCILo",    _fmt(lboot["exp_lo"])),
            ("\\lithSlopeCIHi",    _fmt(lboot["exp_hi"])),
            ("\\lithLten",         _fmt(lthr[0.10], 1)),
            ("\\lithLfive",        _fmt(lthr[0.05], 1)),
            ("\\lithLone",         _fmt(lthr[0.01], 1)),
            ("\\lithCoeffsOnePct", _tex_approx(_ncoef_ceil(lthr[0.01]))),
        ]

    tex_lines = [
        "% numbers.tex -- AUTO-GENERATED by make_figures.py; do not edit by hand.",
        "% Rerun make_figures.py and recompile main.tex to update all headline numbers.",
        "",
    ]
    for cmd, val in macros:
        if val is None:          # comment line
            tex_lines.append("")
            tex_lines.append(cmd)
        else:
            tex_lines.append("\\newcommand{%s}{%s}" % (cmd, val))

    content = "\n".join(tex_lines) + "\n"
    canonical = os.path.join(C.DIR_RESULTS, "numbers.tex")
    with open(canonical, "w") as fh:
        fh.write(content)
    # Copy next to main.tex so \input{numbers} resolves without a path.
    tex_dir = os.path.join(C.ROOT, "geoid", "geoid_paper_arxiv_overleaf")
    if os.path.isdir(tex_dir):
        with open(os.path.join(tex_dir, "numbers.tex"), "w") as fh:
            fh.write(content)


# --------------------------------------------------------------------------- #
def verify(results):
    ok = True
    # (a) Parseval cross-check
    for r in results:
        f = r["field"]
        status = "PASS" if r["parseval"]["passed"] else "FAIL"
        print("   Parseval  %-26s %s (max rel err %.2e, tol %.0e)"
              % (f["label"], status, r["parseval"]["max_rel"], C.PARSEVAL_RTOL))
        ok &= r["parseval"]["passed"]
    # (b) monotonicity
    for r in results:
        f = r["field"]
        print("   Monotonic %-26s %s"
              % (f["label"], "PASS" if r["monotonic"] else "FAIL"))
        ok &= r["monotonic"]
    # (c) threshold ordering  l@1% > l@5% > l@10%
    for r in results:
        f = r["field"]
        vals = [r["thresholds"][t] for t in C.THRESHOLDS]   # 10,5,1%
        present = [v for v in vals if v is not None]
        ordered = all(x < y for x, y in zip(present, present[1:]))
        print("   Ordering  %-26s %s  (l@10%%<l@5%%<l@1%%: %s)"
              % (f["label"], "PASS" if ordered else "FAIL",
                 " < ".join("%.1f" % v for v in present)))
        ok &= ordered
    # (d) figure files exist
    expected = ["fig1_gravity_reconstructions", "fig2_error_curves",
                "fig3_power_spectra", "fig4_compression_pareto",
                "fig5_gravity_residual"]
    for name in expected:
        for ext in C.FIG_FORMATS:
            path = os.path.join(C.DIR_FIGURES, "%s.%s" % (name, ext))
            exists = os.path.isfile(path) and os.path.getsize(path) > 0
            ok &= exists
            if not exists:
                print("   MISSING FILE:", path)
    print("   Files     all figures present: %s"
          % ("PASS" if ok else "FAIL"))
    return ok


if __name__ == "__main__":
    sys.exit(main())
