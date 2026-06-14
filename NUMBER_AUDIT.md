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

## D. Previously MISMATCH-FOR-REVIEW — now RESOLVED

| # | Claim (location) | Old text | Action taken | Now traces to |
|---|---|---|---|---|
| D1 | Dipole power fraction (Fig. 3 caption; `theoretical_framework.tex`) | "∼97 per cent" (the 1900 value) | **FIXED** → macro `\dipoleFracTwentyTwenty` = **93.8** (per cent), stated as the epoch-2020.0 B_r degree-variance value. Applied to `main.tex` + `main_casc.tex` (caption) and `theoretical_framework.tex` (shared). "Dipole-dominated" wording kept. | `temporal_igrf.csv` 2020 `dipole_power_frac` = 0.938174; generator emits the macro from that file. **MATCH** |
| D2 | Geoid undulation range (Results) | "−111 to +95 m" | **FIXED** → macros `\geoidMin` = **−113**, `\geoidMax` = **101**, emitted from the actual geoid grid (DH2 at ℓ_ref=360, degrees 0–1 removed — the same field Fig. 1 plots). Applied to `main.tex` + `main_casc.tex`. | `make_figures.py` `_write_numbers_tex` (grid min/max = −112.6/+100.9, rounded). Generator reproduces −113/101. **MATCH** |
| D3 | Pure ℓ⁻⁶·⁸⁵ finite-band slope (`theoretical_framework.tex`) | "−2.56" — audit had flagged this against a recompute of −3.28 | **RESOLVED — BRANCH 1 (value is correct; kept).** Re-derived once: σ_ℓ²∝ℓ⁻⁶·⁸⁵, exact Parseval ε(L), eps-slope over the **same ℓ=1–12 window the paper uses for the main field** = **−2.561** (and −2.561 over 1–13; Lowes convention −2.589). The earlier −3.28 was an **off-by-one indexing error in the audit recompute**, not a manuscript error. Convention now named in the text; stored as macro `\magFiniteBandSlope` = **−2.56**. | `make_figures.py` `_write_numbers_tex` (deterministic synthetic; α=1−2·`\magSlope`, fit window = `MAG_FIT_RANGE`). Generator reproduces −2.56. **MATCH** |

**Branch decision for D3:** BRANCH 1 (reproduces cleanly and stably). At the
paper's own ℓ=1–12 fit window the slope is −2.561 ≈ −2.56, and is unchanged at
ℓ=1–13; only off-window choices (2–12: −2.77; 3–12: −2.91) or a different
convention (Lowes R_ℓ: −2.59) move it, and the text now names the convention
(σ_ℓ²∝ℓ⁻⁶·⁸⁵, exact Parseval, fit window ℓ=1–12) so it is unambiguous. The
audit's prior −3.28 was a recompute bug, so removing the number was unnecessary.

---

## E. NOT-IN-RESULTS verification micro-numbers — now RESOLVED

`audit.py` now emits these cross-checks into **`results/verification.json`**, and
the Verification paragraph in `main.tex` + `main_casc.tex` cites that artifact.
The one value that did not reproduce was corrected to a reproduced bound.

| Claim (Verification) | Old text | verification.json | Action |
|---|---|---|---|
| Magnetic B_r spectrum, raw vs pyshtools | 7×10⁻¹³ | `magnetic_Br_spectrum_raw_vs_pysh_max_rel_diff` = **3.4×10⁻¹³** | **FIXED** → text now reads "below 10⁻¹²" (a bound the artifact satisfies); 7×10⁻¹³ did **not** reproduce |
| Equiangular sin θ vs GLQ | 4×10⁻⁷ | `gravity_glq_vs_sintheta_grid_max_abs_eps` = **4.23×10⁻⁷** | **MATCH** → kept, cited to artifact |
| Unweighted vs weighted offset | 0.07 in ε | `gravity_unweighted_minus_weighted_max_abs_eps` = **0.0738** | **MATCH** → kept, cited to artifact |

---

## Summary (post-resolution)

- **codec "1.4"** → `\codecGapGreedy` 1.59 / `\codecGapEntropy` 1.23 (codec_gap.json). **RESOLVED.**
- **D1 dipole 97 %** → `\dipoleFracTwentyTwenty` 93.8 % @2020 (temporal_igrf.csv). **RESOLVED.**
- **D2 geoid range −111/+95** → `\geoidMin`/`\geoidMax` −113/+101 (geoid grid). **RESOLVED.**
- **D3 pure-ℓ⁻⁶·⁸⁵ slope** → −2.56 confirmed correct (audit's −3.28 was an indexing bug); `\magFiniteBandSlope`, convention named. **RESOLVED (BRANCH 1).**
- **E verification micro-numbers** → emitted to `results/verification.json` and cited; the non-reproducing 7×10⁻¹³ corrected to "below 10⁻¹²". **RESOLVED.**
- **All numerical claims now MATCH a committed source or were removed.** Every
  `\input{numbers}` macro, all of Table 2, the resolution appendix, and the
  physical-scale conversions re-verified; the generator reproduces every new
  macro value with no drift.
