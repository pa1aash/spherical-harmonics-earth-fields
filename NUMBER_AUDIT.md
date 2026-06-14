# NUMBER_AUDIT.md — Numerical-claim verification sweep

Every numerical claim in `main.tex` + `theoretical_framework.tex` matched to its
source in `results/numbers.tex` or a `results/` file. One known error fixed (the
codec "factor of 1.4"); all other anomalies are flagged **MISMATCH-FOR-REVIEW**
for Palaash to adjudicate (no auto-edit). Source values recomputed for this audit
use the cached pyshtools models via `diagnostics/audit_planetary_probe.py` and one-off
checks; reproducible numbers trace to the committed `results/` files.

Legend: **MATCH** = text agrees with source (within stated rounding);
**FIXED** = was wrong, corrected this session; **MISMATCH-FOR-REVIEW** = text not
reproduced by data, awaiting adjudication; **NOT-IN-RESULTS** = produced by a
verification script, not stored in a committed `results/` file.

---

## A. Auto-generated macros (`\input{numbers}`) — MATCH by construction

These resolve from `results/numbers.tex`, emitted by `make_figures.py`
(`_write_numbers_tex`) directly from `results/fit.json` / `results/thresholds.csv`
/ `results/codec_gap.json`. Spot-checked against the source files; all MATCH.

| Macro | Text value | Source file | Source value | Status |
|---|---|---|---|---|
| `\gravSlope` ± `\gravSlopeSE` | −0.861 ± 0.033 | fit.json gravity | −0.86072 / 0.03336 | MATCH |
| `\gravRsq` | 0.969 | fit.json | 0.96876 | MATCH |
| `\gravAlpha` ± SE | 2.839 ± 0.027 | fit.json | 2.83884 / 0.02660 | MATCH |
| `\gravLten/Lfive/Ltwofive/Lone` | 12.1 / 37.5 / 94.4 / 191.2 | thresholds.csv gravity | 12.14 / 37.53 / 94.38 / 191.15 | MATCH |
| `\gravCoeffsOnePct` | 37,249 | thresholds.csv (⌈191.15⌉+1)² | 37,249 | MATCH |
| `\compressionRatio` | 760 | 37,249 / 49 | 760.2 → 760 | MATCH |
| `\magSlope` ± SE | −2.924 ± 0.724 | fit.json magnetic | −2.92381 / 0.72369 | MATCH |
| `\magRsq` | 0.908 | fit.json | 0.90775 | MATCH |
| `\magAlpha` ± SE | 7.509 ± 0.647 | fit.json | 7.50871 / 0.64666 | MATCH |
| `\magLten/Lfive/Lone` | 2.5 / 3.4 / 5.9 | thresholds.csv magnetic | 2.5 / 3.43 / 5.86 | MATCH |
| `\magCoeffsOnePct` | 49 | (⌈5.86⌉+1)² | 49 | MATCH |
| `\lithSlope` ± SE | −0.248 ± 0.037 | fit.json lithospheric | −0.24762 / 0.03707 | MATCH |
| `\lithAlpha` | −0.455 | fit.json | −0.45505 | MATCH |
| `\lithLten/Lfive/Lone` | 129.5 / 131.2 / 132.6 | thresholds.csv | 129.46 / 131.22 / 132.64 | MATCH |
| `\lithCoeffsOnePct` | 17,956 | thresholds.csv | 17,956 | MATCH |
| `\codecFloatOverFloor` | 11.3 | codec_gap.json gravity@1% B_float32/B_WF | 11.263 | MATCH (new) |
| `\codecGapGreedy` | 1.59 | codec_gap.json gravity@1% B_real/B_WF | 1.594 | MATCH (new) |
| `\codecGapEntropy` | 1.23 | codec_gap.json gravity@1% B_entropy/B_WF | 1.227 | MATCH (new) |

---

## B. The fixed error

| Claim (location) | Old text | Source | Source value | Status |
|---|---|---|---|---|
| Codec gap reduction (Abstract + Discussion) | "reduces to within a **factor of 1.4**" | codec_gap.json gravity@1% | greedy B_real/B_WF = **1.59**; entropy B_entropy/B_WF = **1.23** | **FIXED** |

Replaced with `\codecGapGreedy` (1.59, greedy quantizer) and `\codecGapEntropy`
(1.23, entropy-coded), both stated explicitly with the coder variant and the
ε=1% operating point; no single round number. Fixed in `main.tex` (abstract +
Discussion) and mirrored in `main_casc.tex`. Macros added to `numbers.tex` (both
copies) and to the `_write_numbers_tex` generator so future runs stay in sync.

---

## C. Hardcoded numbers — verified MATCH

| Claim (location) | Text value | Source | Source value | Status |
|---|---|---|---|---|
| EGM2008 max degree (Intro, App.) | 2190 | pavlis2012egm2008 / resolution.csv | 2190 | MATCH |
| EGM2008 effective ceiling (Intro/Disc) | degree 1787 | bandlimit.csv `l_useful_perdegree` gravity | 1787 | MATCH |
| Noise-dominated degrees (Intro) | 403 | 2190 − 1787 | 403 | MATCH |
| Combined-model half-wavelength (Intro) | ≈9 km | hirt2013 / resolution.csv deg 2190 | 9.14 km | MATCH |
| IGRF reference radius (Methods) | 6371.2 km | fit.json provenance / config MAG | 6371.2 | MATCH |
| Reference degrees (Methods) | 360 / 13 / 133 | fit.json l_ref | 360 / 13 / 133 | MATCH |
| Fit ranges (Methods) | 4–300 / 1–12 / 16–110 | config GRAV/MAG/LITHO_FIT_RANGE | (4,300)/(1,12)/(16,110) | MATCH |
| ε at degree 100 (Results) | 2.4 % | epsilon_curves.csv (interp.) / exact recompute | 2.36 % | MATCH |
| Slope ratio gravity/main (Results, figs) | 3.4-fold | 0.861 / 2.924 | 3.40 | MATCH |
| Excl-dipole main slope (Results) | ≈ −3.65 | recompute (eps slope, deg 2–12) | −3.653 | MATCH |
| Best-N-term gain, geoid (Results, Disc, tab) | 0.3 pp | anisotropy.csv gravity 1% `gap_pp` | 0.3137 | MATCH |
| Float32 above floor, geoid (Disc) | ≈11× | codec_gap.json gravity@1% | 11.26 | MATCH |
| Half-wavelength @ deg 38 (Disc) | ≈527 km | πR/38, R=6371 | 526.8 | MATCH |
| Half-wavelength @ deg 12 (Disc) | ≈1668 km | πR/12 | 1668 | MATCH |
| Half-wavelength @ deg 6 (Disc) | ≈3336 km | πR/6 | 3335.7 | MATCH |
| Outer-core radius (Disc) | ≈3480 km | radius_compressibility.csv min r_km | 3480.00 | MATCH |
| Bruns 2nd-order term (Limitations) | ∼1 mm | N²/R, N=100 m, R=6371 km | 1.57 mm (order 1) | MATCH |
| Degree-2 sensitivity (Verification) | 191 → ~219 | summary.txt note | ~191 → ~219 | MATCH |
| Parseval grid-vs-analytic (Verification) | better than 2×10⁻¹⁴ | fit.json parseval_max_rel (max) | 1.01×10⁻¹⁵ | MATCH (bound holds) |
| GLQ area to 4π (Verification) | ≈9×10⁻¹⁵ | fit.json quadrature_area_error (magnetic) | 8.88×10⁻¹⁵ | MATCH |
| **Table 2** Earth | −0.861 / 2.839 / −0.919 / 191.2 / 37,249 | planetary.csv earth + (1−α)/2 | −0.8607 / 2.8388 / −0.9195 / 191.15 / 37,249 | MATCH |
| **Table 2** Moon | −0.961 / 3.300 / −1.150 / 201.7 / 41,209 | planetary.csv moon | −0.9613 / 3.3002 / −1.1501 / 201.67 / 41,209 | MATCH |
| **Table 2** Mars | −1.129 / 3.448 / −1.224 / 59.8 / 3,721 | planetary.csv mars | −1.1287 / 3.4478 / −1.2239 / 59.84 / 3,721 | MATCH |
| **Table 2** Geoid N | −0.898 / 2.959 / −0.979 / 194.9 / 38,416 | functionals.csv geoid | −0.8979 / 2.9589 / −0.9795 / 194.95 / 38,416 | MATCH |
| **Table 2** Disturbance | −0.253 / 0.982 / +0.009 / 357.0 / 128,881 | functionals.csv disturbance | −0.2527 / 0.9824 / +0.0088 / 357.03 / 128,881 | MATCH |
| **Table 2** Anomaly | −0.241 / 0.934 / +0.033 / 357.5 / 128,881 | functionals.csv anomaly | −0.2411 / 0.9340 / +0.0330 / 357.47 / 128,881 | MATCH |
| **Table 2** Gradient T_rr | −0.076 / −0.972 / +0.986 / 359.0 / 129,600 | functionals.csv Trr | −0.0761 / −0.9718 / +0.9859 / 358.96 / 129,600 | MATCH |
| **Table 2** Epoch 1900 | −2.370 / 6.066 / −2.533 / 5.6 / 49 | temporal_igrf.csv 1900 | −2.3703 / 6.0662 / −2.5331 / 5.623 / 49 | MATCH |
| **Table 2** Epoch 2020 | −2.924 / 7.509 / −3.254 / 5.9 / 49 | temporal_igrf.csv 2020 | −2.9238 / 7.5087 / −3.2544 / 5.860 / 49 | MATCH |
| Table 2 caption: Earth vs Geoid-N gap | 4 % | (0.898−0.861)/0.898 | 4.1 % | MATCH |
| **App. resolution table** (9 rows) | 10…2190 → λ/2 + coeffs | resolution.csv | all rows | MATCH |
| App. deg-2190 coeffs | 4,800,481 | (2191)² | 4,800,481 | MATCH |

### `theoretical_framework.tex`

| Claim | Text value | Source | Source value | Status |
|---|---|---|---|---|
| α from measured geoid slope | α = 1−2p ≈ 2.72 | 1−2(−0.861) | 2.722 | MATCH |
| Slope-vs-spectrum α gap | ≈4 % | (2.839−2.722)/2.839 | 4.1 % | MATCH |
| Euler–Maclaurin tail accuracy | <10⁻⁹ @ ℓ=100 | (analytic claim) | — | NOT-IN-RESULTS (analytic) |
| Geoid critical Sobolev index | s\* ≈ 0.9 (0.86 from −p, 0.92 from α) | −p=0.861; (α−1)/2=(2.839−1)/2 | 0.86 / 0.92 | MATCH |
| Main-field slope-implied index | ℓ⁻⁶·⁸⁵ | α = 1−2(−2.924) | 6.848 | MATCH |
| Main-field s\* | ≈2.9 | −p = 2.924 | 2.92 | MATCH |
| Kaula per-degree convention | α=3 (p=−1) | definition | — | MATCH (definition) |
| Crustal slope-implied α | ≈1.5 | 1−2(−0.248) | 1.496 | MATCH |

---

## D. MISMATCH-FOR-REVIEW (no auto-edit — Palaash adjudicates)

| # | Claim (location) | Text value | Source / recompute | Source value | Likely cause |
|---|---|---|---|---|---|
| 1 | Dipole power fraction (Fig. 3 caption "(b)…∼97 per cent"; `theoretical_framework.tex` "about 97% of the radial-field power in the ℓ=1 dipole") | **97 %** | temporal_igrf.csv 2020 `dipole_power_frac`; recompute both conventions | **93.8 %** (B_r degree variance) / **93.0 %** (Lowes–Mauersberger), at epoch 2020.0 | The analysed epoch is 2020.0, where the dipole holds ~94 %. **97 % corresponds to epoch 1900** (temporal_igrf.csv 1900 = 0.9713). Text appears to quote a historical / textbook figure rather than the 2020 value actually analysed. Suggest "~94 %" (or state the epoch for 97 %). |
| 2 | Geoid undulation range (Results "spans roughly −111 to +95 m"; Fig. 1 ±vmax) | **−111 to +95 m** | recompute: DH2 grid, degrees 0–1 removed, ℓ_ref=360 | **−112.6 to +100.9 m** | Extremes are grid-/percentile-dependent and **not stored in any results file**. The −111 m end is close; the +95 m end under-states the recomputed +100.9 m. Suggest recompute and quote from the actual grid, or soften to "about −110 to +100 m". |
| 3 | Pure ℓ⁻⁶·⁸⁵ error slope (`theoretical_framework.tex`: "yields a log-log error slope of only about **−2.56**") | **−2.56** | recompute: synthetic σ_ℓ²∝ℓ⁻⁶·⁸⁵ over ℓ=1…13, eps slope 1–12 | **−3.28** (this convention) | Not in any results file; **convention-dependent** (depends on whether the ℓ⁻⁶·⁸⁵ law is applied to σ_ℓ², the Lowes R_ℓ, or per-coefficient power, and on the fit window). A straightforward σ_ℓ²∝ℓ⁻⁶·⁸⁵ calc gives −3.28, not −2.56. Re-derive and state the convention, or correct the value. |

---

## E. NOT-IN-RESULTS — verification micro-numbers (flagged, not auto-edited)

These appear in the Verification paragraph but are produced by verification
scripts (`audit.py` and the in-pipeline checks), not stored in a committed
`results/` file, so they cannot be matched to a source here. They are plausible
and consistent with the stored tolerances, but should be re-emitted into a
results artifact (or cited to the script output) for full traceability.

| Claim (Verification) | Text value | Note |
|---|---|---|
| Magnetic degree variance vs raw Gauss | 7×10⁻¹³ | not in committed results; fit.json stores parseval_max_rel = 9.76×10⁻¹⁶ for the magnetic field (different quantity) |
| Equiangular sin θ quadrature vs GLQ | 4×10⁻⁷ | verification-script output; not stored |
| Unweighted-average error offset | 0.07 in ε | verification-script output; not stored |

---

## Summary

- **1 error fixed** (codec "1.4" → 1.59 greedy / 1.23 entropy, macro-traced to `codec_gap.json`).
- **3 MISMATCH-FOR-REVIEW** (dipole 97 %, geoid range, pure-ℓ⁻⁶·⁸⁵ slope −2.56) — all await Palaash's call; none auto-edited.
- **3 NOT-IN-RESULTS** verification micro-numbers flagged for traceability.
- **All other numerical claims MATCH** their committed sources, including every
  `\input{numbers}` macro, all of Table 2, the resolution appendix, and the
  physical-scale conversions.
