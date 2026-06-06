# Spherical-harmonic spectral truncation of Earth's fields

**Seed 1A — a computational characterisation of how spherical-harmonic
truncation degree `l_max` trades reconstruction error against compression, for
Earth's gravity field (EGM2008) and Earth's magnetic field (IGRF-13).**

This repository is fully self-contained and reproducible. One command downloads
the data (via `pyshtools`' built-in datasets), runs the entire analysis, renders
all five figures, writes every results table, and runs the verification checks.

### Where to start

- **The analysis** — run `python make_figures.py` (see §4) to regenerate every
  figure and results table from scratch.
- **The audited results** — `results/` (tables), `figures/` (figures), and
  `AUDIT_REPORT.md` (an independent re-derivation from the raw coefficients,
  produced by `audit.py`; run `python audit.py` to reproduce it).
- **The paper** — `geoid/paper_draft.pdf` is the rendered first draft; the
  editable LaTeX source is in `geoid/geoid_paper_arxiv_overleaf/`
  (`main.tex` + `references.bib` + `figures/`), also packaged as
  `geoid/geoid_paper_arxiv_overleaf.zip` for one-click upload to Overleaf.

> The paper draft is a starting point generated from the audited results, not a
> finished manuscript. It is intended to be rewritten in the author's own words
> and completed for submission (see the draft's own README for the open items).

---

## 1. Research question and primary outcome

We measure the **relative L²(S²) reconstruction error**

```
        eps(l_max) = || f - S_{l_max} f ||  /  || f ||
```

where `f` is a real scalar field on the sphere expanded to a reference degree
`l_ref`, `S_{l_max} f` is the same field truncated at degree `l_max`, and `||·||`
is the **area-weighted L² norm on the sphere** (proper spherical quadrature, not
a naive grid RMS). The primary analysis is a log–log OLS regression of `eps` vs
`l_max` with bootstrapped 95 % confidence intervals over random grid-cell
subsets, yielding (i) an empirical **decay exponent** and (ii) the `l_max` at
which `eps` falls below 10 %, 5 % and 1 %.

This is a *descriptive characterisation* of two real signals. We make **no**
claim of a new approximation theorem, **no** claim that spherical harmonics are
"best", and **no** comparison against non-SH compressors.

---

## 2. Headline results

| Field | Analysed scalar field | `l_ref` | Decay exponent p̂ (95 % CI) | l@10 % | l@5 % | l@1 % |
|---|---|---:|---|---:|---:|---:|
| **Gravity** (EGM2008) | geoid undulation `N` (m) | 360 | **−0.84** (−0.84, −0.83) | 11.7 | 37.8 | 191.3 |
| **Magnetic** (IGRF-13) | radial field `B_r` (nT) | 13 | **−2.92** (−2.93, −2.92) | 2.6 | 3.5 | 5.9 |
| *Magnetic crustal* (NGDC-720, secondary) | crustal `B_r` (nT) | 133 | *−0.24* (−0.26, −0.23) | 128.9 | 130.9 | 132.6 |

**Take-away.** The IGRF-13 main field decays far more steeply than the geoid
(p̂ ≈ −2.9 vs −0.8): it is dipole-dominated and intrinsically band-limited to
`l ≤ 13`, so ~**47 coefficients** already give 1 % error. The geoid follows an
approximately Kaula-like spectrum with much more high-degree power, needing
~**37 000 coefficients** for 1 %. The (secondary) crustal field has a nearly
white spectrum (p̂ ≈ −0.2) and compresses poorly.

All numbers are regenerated into `results/` on every run; see
`results/summary.txt` for the authoritative copy.

---

## 3. Repository layout

```
spherical_harmonics/
├── config.py          # all tunable parameters (degrees, grids, seed, palette)
├── shtrunc.py         # core analysis library (synthesis, L² error, bootstrap, fit)
├── figures.py         # the five figures + caption text
├── make_figures.py    # SINGLE ENTRY POINT: runs everything end-to-end
├── requirements.txt   # pinned versions
├── README.md          # this file
├── figures/           # fig1..fig5 as 300-dpi PNG + vector PDF, and captions.md
├── results/           # thresholds.csv, epsilon_curves.csv, fit.json, summary.txt
└── data/              # download logs (raw model files are cached by pyshtools)
```

---

## 4. How to reproduce

```bash
cd spherical_harmonics
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt      # numpy, scipy, matplotlib, cartopy, pandas, pyshtools, boule
python make_figures.py               # ~30 s; downloads data on first run
```

The first run downloads three model files into pyshtools' cache
(`~/.cache/pyshtools/`): EGM2008 (~250 MB from ICGEM), IGRF-13 (~40 kB from
NOAA NCEI) and, for the optional secondary curve, NGDC-720 V3 (~3 MB from NOAA
NCEI). Subsequent runs use the cache and need no network.

`python make_figures.py` prints the seed, software versions, per-field progress,
the verification block (PASS/FAIL), and the headline numbers, then exits non-zero
if any check fails.

---

## 5. Data provenance

All data are loaded through **pyshtools' built-in datasets**
(`pyshtools.datasets.Earth`); the accessor names were introspected from the
installed version (pyshtools 4.14.1) rather than assumed.

| Model | Accessor | Origin | Reference |
|---|---|---|---|
| **EGM2008** (gravity) | `Earth.EGM2008(lmax=360)` | ICGEM (`icgem.gfz-potsdam.de`), `.gfc` | Pavlis et al. (2012), *JGR Solid Earth* 117, B04406 |
| **IGRF-13** (magnetic main field) | `Earth.IGRF_13(lmax=13, year=2020)` | NOAA NCEI (`ngdc.noaa.gov`) | Alken et al. (2021), *Earth Planets Space* 73, 49 |
| **NGDC-720 V3** (crustal, *secondary*) | `Earth.NGDC_720_V3(lmax=133)` | NOAA NCEI | Maus (2010), *G³* 11, Q06015 |

The reference ellipsoid for the geoid is **WGS84**, supplied by `boule.WGS84`
(a pyshtools dependency).

---

## 6. Methods and modelling choices

The places where people make mistakes are called out explicitly below.

### 6.1 The analysed scalar field

The truncation study is performed on a single **scalar** field per dataset,
expanded from real, 4π-normalised spherical-harmonic coefficients:

* **Gravity → geoid undulation `N` (metres).** We synthesise the geoid relative
  to the WGS84 normal ellipsoid (first-order Bruns formula). Because the geoid
  is the height of the equipotential above the *reference ellipsoid*, the
  dominant **J2 flattening (and the rest of the even-zonal normal field) is
  already removed** — the maps therefore show *anomalies*, not the ellipsoid. We
  additionally remove **degrees 0 and 1** (a constant offset and the geocentre
  term). The residual degree-2 signal is retained because, once the reference
  ellipsoid is removed, it is a genuine anomaly rather than the bulk flattening.
  First-order Bruns is linear in the coefficients, so the geoid is **exactly
  band-limited** and truncating it is identical to truncating the source model.

* **Magnetic → radial field `B_r` (nT) at Earth's surface.** Synthesised from
  the IGRF-13 Gauss coefficients (epoch 2020.0) at the model reference radius
  `r0 = 6371.2 km`, retaining **all degrees 1…13**. No reference field is
  removed (the degree-1 dipole is the dominant real signal). Because IGRF-13 is
  only degree 13, the magnetic `eps(l_max)` curve is naturally short — this is
  handled and labelled throughout.

* **Crustal magnetic (secondary, optional).** `B_r` from NGDC-720 V3. By
  construction this model is zero below degree 16 (the main field is removed). It
  provides a *longer* magnetic curve and a striking spectral contrast, kept
  clearly separate from the primary IGRF-13 result. **Caveat:** its reference is
  itself a practical truncation (`l_ref = 133`) of a degree-720 model, and its
  spectrum is nearly white, so its threshold degrees sit close to `l_ref` (you
  must keep almost all degrees to get below 10 %). The meaningful descriptor for
  it is the *decay exponent*, not the thresholds.

Synthesising the derived field once and re-expanding it to 4π coefficients makes
the whole study internally exact: the geoid/`B_r` synthesis is **diagonal in
degree**, so truncating the scalar field equals truncating the source model.

### 6.2 The area-weighted L² norm (the most common bug)

The L²(S²) inner product is evaluated on a **Gauss–Legendre quadrature (GLQ)
grid**, which integrates band-limited functions *exactly*:

```
        || f ||² = ∫_{S²} f² dΩ = Σ_ij W_ij f(θ_i, φ_j)²,   Σ_ij W_ij = 4π
```

where `W_ij = w_i · (2π / n_lon)` and `w_i` are the Gauss–Legendre latitude
weights (`pyshtools.expand.SHGLQ`). The grid is generated with `extend=False` so
the 360° meridian is **not duplicated** (which would double-count). A naive
unweighted grid RMS would over-weight the poles and is *wrong* on a sphere; we
do not use it. The gravity analysis grid has bandwidth 360 (exact for the
degree-360 field); the magnetic grid is oversampled to bandwidth 90 (still exact
for the degree-13 field, giving more cells for the bootstrap).

### 6.3 Reference field and truncation

The reference ("ground truth") is the full field expanded to `l_ref`
(360 gravity, 13 magnetic). `eps(l_max)` measures the truncation `S_{l_max} f`
against this reference on the **same grid**. By construction `eps(l_ref) = 0`.

### 6.4 Bootstrap (fixed seed)

For each field we draw `N_BOOTSTRAP = 1000` random subsets of grid cells (30 %
of cells, sampled without replacement) and recompute the **area-weighted**
relative error on each subset. From the 1000 curves we take the 2.5/97.5
percentiles for: (a) the CI band on `eps(l_max)`, (b) the CI on the fitted decay
exponent, and (c) the CI on each threshold degree. The RNG seed
(`RANDOM_SEED = 20240606`) is fixed and printed.

### 6.5 Decay exponent and thresholds

* **Decay exponent:** OLS fit of `log10(eps)` vs `log10(l_max)` over a fit range
  chosen to avoid the low-degree non-power-law head and the finite-reference
  roll-off near `l_ref` (gravity `[4, 300]`, magnetic `[1, 12]`, crustal
  `[16, 110]`; see `config.py`). For a spectrum `σ_l² ∝ l^{-α}` the error decays
  as `eps ∝ l_max^{(1-α)/2}`, so this exponent is a compact, physically
  interpretable descriptor.
* **Thresholds:** `eps(l_max)` is interpolated (linear in `log10 eps` vs
  `l_max`) to find where it crosses 10 %, 5 % and 1 %.

### 6.6 Power spectra (Figure 3)

Field-appropriate definitions, stated on the figure:

* **Gravity:** geoid degree variance `σ_l²` (m²) — i.e. the spectrum of the
  analysed scalar field itself, so it ties directly to `eps` via Parseval.
* **Magnetic:** the conventional **Lowes–Mauersberger** spatial power spectrum
  `R_l = (l+1) Σ_m (g_l^m² + h_l^m²)` (nT²), computed from the Schmidt-normalised
  Gauss coefficients. (The `B_r` truncation error in Fig. 2 is governed by the
  closely related `B_r` degree variance, which differs from `R_l` only by a
  smooth degree factor; the internal Parseval check below uses the `B_r`
  spectrum.)

---

## 7. Figures (in `figures/`, 300-dpi PNG + vector PDF)

* **fig1_gravity_reconstructions** — EGM2008 geoid reconstructed at
  `l_max ∈ {10, 30, 90, 360}`, 2×2, shared diverging colour scale (centred at
  zero), coastlines.
* **fig2_error_curves** — `eps(l_max)` for gravity vs magnetic on log–log axes,
  bootstrap 95 % CI bands, log–log fit lines, and 10/5/1 % threshold markers.
  The crustal curve is shown clearly separated as a secondary dashed line.
* **fig3_power_spectra** — degree-variance spectra: geoid (m², log–log) and the
  IGRF-13 Lowes–Mauersberger spectrum (nT²).
* **fig4_compression_pareto** — error vs **number of coefficients**
  `N = (l_max+1)²` (storage cost); compression ratio `N/(l_ref+1)²` defined in
  the caption. The magnetic main field dominates the Pareto front in absolute
  terms.
* **fig5_gravity_residual** — map of the geoid signal lost by truncating at the
  `l_max` where `eps ≈ 5 %` (l=38); the lost power concentrates over subduction
  zones and mountain belts.

Ready-to-paste captions are in `figures/captions.md`.

Palette: colour-blind-friendly (Wong 2011) — gravity blue, magnetic vermillion,
crustal green; diverging `RdBu_r` centred at zero for all anomaly/residual maps.

---

## 8. Results files (in `results/`)

* **thresholds.csv** — `l_max` (with 95 % CI), coefficient count and compression
  ratio at 10/5/1 % error, per field.
* **epsilon_curves.csv** — the full `eps(l_max)` curves: grid-based, Parseval,
  and bootstrap CI bounds, plus coefficient counts.
* **fit.json** — decay exponents and CIs, R², fit ranges, software versions,
  provenance, and the verification diagnostics, per field.
* **summary.txt** — the seed, data versions, and all key numbers in one place.

---

## 9. Verification (printed every run)

1. **Parseval cross-check.** The empirical grid-based `eps(l_max)` is compared
   against the analytic Parseval prediction
   `eps² ≈ (Σ_{l>l_max} σ_l²) / (Σ_all σ_l²)` from the field's degree variance.
   Because we use exact GLQ quadrature they agree to **machine precision**
   (max relative discrepancy ≈ 1e-14 ≪ tolerance 1e-3) → **PASS**.
2. **Monotonicity.** `eps(l_max)` is asserted monotonically non-increasing.
3. **Threshold ordering.** `l@1 % > l@5 % > l@10 %` is asserted.
4. **Quadrature self-test.** The GLQ weights integrate the sphere to 4π
   (error ≈ 1e-14) and reproduce `∫f² = 4π Σ σ_l²`.
5. **File existence.** All ten figure files (PNG + PDF) are confirmed present.

`make_figures.py` exits non-zero if any check fails.

---

## 10. Scope, assumptions and limitations

* This is a **descriptive** study of truncation error and compression for two
  real spherical signals. No optimality or theorem claims; no causal language;
  no comparison against modern non-SH compressors.
* The geoid uses **first-order Bruns**; higher-order corrections are sub-metre
  and do not affect the truncation-error characterisation. The analysed field is
  the geoid *with degrees 0–1 removed* — a constant offset and geocentre term.
* IGRF-13 is a degree-13 main-field model, so its curve is intrinsically short;
  this is a property of the model, not an artefact.
* The crustal (NGDC-720) result is **secondary**: its reference is a practical
  truncation of a degree-720 model, so its *threshold* degrees are reference-edge
  effects of a near-white spectrum; its *decay exponent* is the meaningful
  descriptor.
* "Compression ratio" is defined purely as a coefficient-count ratio
  `(l_max+1)²/(l_ref+1)²`; it does not model quantisation or entropy coding.

---

## 11. References

* Pavlis, N. K., Holmes, S. A., Kenyon, S. C., Factor, J. K. (2012). The
  development and evaluation of EGM2008. *J. Geophys. Res.* 117, B04406.
* Alken, P., et al. (2021). International Geomagnetic Reference Field: the
  thirteenth generation. *Earth, Planets and Space* 73, 49.
  doi:10.1186/s40623-020-01288-x.  [IGRF-13 — corrected from the IGRF-12 paper
  Thébault et al. 2015, which an earlier draft cited in error.]
* Maus, S. (2010). An ellipsoidal harmonic representation of Earth's
  lithospheric magnetic field to degree and order 720. *G³* 11, Q06015.
* Wieczorek, M. A., Meschede, M. (2018). SHTools: Tools for working with
  spherical harmonics. *G³* 19, 2574–2592. (pyshtools)
* Uieda, L., et al. (2020). Boule: ellipsoids for geodesy and geophysics.
```

