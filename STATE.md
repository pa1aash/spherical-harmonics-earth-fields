# STATE.md — spherical-harmonics-earth-fields

**Phase done:** additions-v1 (data-grounded corrections + 3 figures; interpretive prose deferred to Palaash)  
**Gate A:** PASS · **Gate B:** PASS · **Phase 2:** PASS · **Gate C:** PASS · **Gate D:** NULL · **Final Gate:** PASS · **Additions-v1 Gate:** PASS  
**Venue decision:** EarthArXiv (preprint, preferred) + C&G (journal, deferred)  
**Last updated:** 2026-06-14

---

## Additions-v1 result (data-first audit follow-through; tag `additions-v1`)

Data-grounded corrections + additions from `AUDIT.md`. **No interpretive prose written** —
all interpretation left as `[PALAASH: ...]` gaps in the new figure captions/run-ins; new
captions are factual only.

### Number audit + the fixed error
- **`NUMBER_AUDIT.md`** added: every numerical claim in `main.tex` + `theoretical_framework.tex`
  matched to its `results/` source.
- **Codec "factor of 1.4" was WRONG → FIXED.** `codec_gap.json` (geoid@1%) gives greedy
  `B_real/B_WF = 1.59` and entropy `B_entropy/B_WF = 1.23`, not 1.4. Replaced with macros
  `\codecGapGreedy` (1.59), `\codecGapEntropy` (1.23), `\codecFloatOverFloor` (11.3) —
  added to both `numbers.tex` copies and to the `_write_numbers_tex` generator
  (`make_figures.py`). Fixed in `main.tex` (abstract + Discussion) and `main_casc.tex`.
- **3 MISMATCH-FOR-REVIEW (NOT auto-edited; Palaash adjudicates):** (1) dipole "97 %" — data is
  93.8 % (B_r) / 93.0 % (Lowes) at epoch 2020; 97 % = the 1900 epoch (Fig 3 caption +
  `theoretical_framework.tex`); (2) geoid range "−111 to +95 m" — recompute −112.6/+100.9,
  grid-dependent, not in results; (3) pure ℓ⁻⁶·⁸⁵ slope "−2.56" — recompute −3.28,
  convention-dependent. Plus 3 NOT-IN-RESULTS verification micro-numbers (7e-13, 4e-7, 0.07).

### New figures (CORE A/B + BREADTH D)
- **Figure A** `figA_codec_bits.pdf` (Discussion, `fig:codec`): float32 / RD floor / greedy /
  entropy bits per field across ε levels. From `codec_gap.json` + `water_fill.json`.
- **Figure B** `figB_radius.pdf` (Discussion, `fig:radius`): ℓ@1% and slope vs a/r, surface→CMB,
  with the model-continuation caveat. From `radius_compressibility.csv`.
- **Figure D** `figD_planetary.pdf` (Results, `fig:planetary`): exact ε(L) Earth/Moon/Mars;
  Earth+Moon comparable (ℓ_ref=360), Mars NOT comparable on coefficient count (ℓ_ref=90),
  no "paradox" framing. From new `results/planetary_curves.csv` (verified vs the probe:
  191.25/201.82/59.84 crossings).

### Reproducibility
- `planetary.py` emits `results/planetary_curves.csv`. `figures.py` gains `figureA/B/D_*`,
  `render_aux_figures()`, `render_from_cache()`, and `--aux-only`. `make_figures.py` gains
  `--from-cache` and renders A/B/D in the normal run. Makefile: `aux`, `figures-cache` targets.
- `audit_planetary_probe.py` moved to `diagnostics/` (read-only; writes nothing to `results/`),
  `export-ignore`d from published snapshots via `.gitattributes`.

### 🚦 ADDITIONS-V1 GATE — ALL PASS
| Check | Result |
|---|---|
| `make test` (139 tests) | **PASS** |
| pdflatex 3×+bibtex: 0 errors, 0 undefined refs (18 pp) | **PASS** |
| `NUMBER_AUDIT.md` complete; 1.4 fixed → `codec_gap.json`; others MATCH or flagged | **PASS** |
| Banned-word grep = 0; new captions free of causal/superlative language | **PASS** |
| Figures A/B/D referenced + rendered in PDF | **PASS** |
| Figure D caption flags Mars ℓ_ref=90 caveat; no "paradox" | **PASS** |
| Every new figure traces to its JSON/CSV source (named in caption) | **PASS** |

### Deferred to Palaash (interpretive)
- Fill the `[PALAASH: ...]` gaps in `fig:codec`, `fig:radius`, `fig:planetary`.
- Adjudicate the 3 MISMATCH-FOR-REVIEW items in `NUMBER_AUDIT.md`.

---

## Preprint-final result

Compile: **article class, 16 pp (single-spaced), 0 errors, 0 undefined refs**. Plainnat bibliography. GitHub-only data section.  
C&G version preserved in `main_casc.tex`.

### 🚦 PREPRINT-FINAL GATE — ALL PASS

| Check | Result |
|---|---|
| `make test` (139 tests) | **PASS** |
| pdflatex 3×+bibtex: 0 errors | **PASS** |
| pdflatex 3×+bibtex: 0 undefined refs | **PASS** |
| Banned-word grep = 0 | **PASS** |
| Scaffold grep (`PLACEHOLDER`, `XXXXXXX`) = 0 in main.tex | **PASS** |
| No cas-sc/Elsevier macros in working main.tex | **PASS** |
| `\bintern\b` = 0 in public-release snapshot | **PASS** |
| Names (Ninaad, Adhvaryu) = 0 in snapshot | **PASS** |
| `\compressionRatio` = 760 everywhere | **PASS** |
| Table I (−0.861) vs Table II (−0.898) reconciled in caption | **PASS** |
| l=1787 framed as information ceiling | **PASS** |
| All citations resolve | **PASS** |

### FINAL MANUAL STEPS (only Palaash)
1. Push `public-release` branch → GitHub, make repo public
2. Fill ORCID: replace `\texttt{[..]}` in main.tex
3. Author prose rewrite (AI-generated text)
4. Post to EarthArXiv (preferred, no endorsement); arXiv `physics.geo-ph` only with endorser
5. C&G deferred: use `main_casc.tex`; register Zenodo DOI first

### Preprint commits
- `41cc300` — preprint conversion (article class, plainnat, GitHub-only data)

---

## Phase 6 result (Submission Prep)

Compile: **cas-sc, 21 pp (double-spaced review), 0 errors**. Author-date cites: 0 numeric `\cite{}` remain.

### 🚦 PHASE 6 STATUS

| Task | Result |
|---|---|
| 6.1 Reformat to cas-sc.cls (review, double-spaced) | **DONE** — `\documentclass[a4paper,review]{cas-sc}` |
| 6.2 Author-date citations (\citep) | **DONE** — 0 numeric `\cite{}` remain; cas-model2-names.bst |
| 6.2b DOI fixes: kamzolov1982 (BF01140192), rexer2015spectral (-0822-4) | **DONE** |
| 6.3 Highlights (5 bullets ≤85 chars) | **DONE** |
| 6.4 Clean snapshot (orphan branch `public-release`, 1 commit) | **DONE** — forbidden-string grep: names=0, `\bintern\b`=0, -0.84=0, "about 47"=0 |
| 6.5 CRediT + competing-interests | **DONE** — added to paper body |
| 6.6 Cover letter | **DONE** — `cover_letter.tex` + PDF |
| 6.7 arXiv preprint | **PENDING MANUAL** — endorser required; submit only after endorser confirmed |
| 6.8 Final gate (push public + Zenodo DOI) | **PENDING MANUAL** — push `public-release` branch, register Zenodo DOI, update placeholder URLs in main.tex + cover_letter.tex |

### Other fixes
| Fix | Result |
|---|---|
| Compression ratio 755→760 (37249/49=760) via `\compressionRatio` macro | **DONE** |
| Table II caption: explains −0.861 vs −0.898 slope (Bruns γ) | **DONE** |
| EGM2008 effective bandlimit l=1787 framed as information ceiling | **DONE** |
| cas-common.sty + thumbnails/ added to paper dir | **DONE** |

### Remaining manual steps before submission
1. **GitHub**: push `public-release` branch to public repo; confirm URL
2. **Zenodo**: archive `public-release`, get DOI → replace `XXXXXXX` in main.tex + cover_letter.tex
3. **arXiv 6.7**: only if physics.geo-ph endorser is confirmed — submit preprint
4. **Re-compile** main.tex after updating Zenodo URL placeholder
5. Verify word count: `texcount -merge -sum main.tex` should be ≤5500 for body

### Phase 6 commits
- `496070e` — cas-sc reformat, author-date cites, 760× ratio, DOI fixes, highlights, CRediT
- `252d6be` — add cas-sc template files (cls, sty, bst, thumbnails)
- `e41115b` — cover letter
- `39a43a6` — rename audit.py intern→pysh

---

## Phase 5 result (Writing — all tasks 5.1–5.11 complete)

Compile: **9 pages, 0 warnings, 0 undefined refs**. Banned-word grep = 0.

### 🚦 PHASE 5 GATE — PASS

| Check | Result |
|---|---|
| Banned-word grep (`descriptive\|deliberately limited\|do not propose\|do not claim\|associative`) | **0 hits** |
| pdflatex 3× + bibtex (9 pp, 0 undefined) | **PASS** |

### Task summary

| Task | Deliverable |
|---|---|
| 5.1 | All disclaimers deleted; abstract/intro fully rewritten |
| 5.2 | `\section{Mathematical Background}` replaced with `\input{theoretical_framework}`; `\bibliography` extended to `references,references_phase2` |
| 5.3 | `\rh{Compression efficiency.}` in Discussion: η_coeff=1 (n-width), float32 11× above RD floor, codec within 1.4× |
| 5.4 | Abstract rewritten: ≤250 words; −0.861/−2.924; 755×; RD/codec gap; no banned words |
| 5.5 | Intro restructured: open problem → context/survey → 4-bullet contributions list |
| 5.6 | `\rh{Physical scales.}` paragraph: degree-12 ↔ 1668 km mantle convection, degree-6 ↔ outer-core scale |
| 5.7 | Table I + Figs 1–4 captions rewritten (what/observe/imply; 755× explicit in Fig-3/Fig-4 captions) |
| 5.9 | `references_phase2.bib`: added `simons2006slepian`, `cover2006elements`, `rexer2015spectral` (DOIs need Phase 6 web-verify) |
| 5.10 | Parseval claim: `1×10^{-14}` → `2×10^{-14}` |
| 5.11 | `\rh{Global scope and localised alternatives.}` paragraph: Slepian positioning; Gate D null = global-vs-local artifact |

### Phase 5 commit
`4c0c4cd` — all 5.1–5.11 changes in one commit.

---

## Phase 4 result (Reproducibility / Code Hardening) — Gate PASS

All tasks 4.1–4.10 complete; code-reviewed (voltagent-qa-sec:code-reviewer);
**139 pytest pass**; all four gate checks green.

### 🚦 PHASE 4 GATE — all green

| Check | Result |
|---|---|
| `make test` (pytest 139/139) | **PASS** |
| `make audit` (independent re-derivation from raw coeffs) | **PASS** |
| `make pdf` (pdflatex 3× + bibtex, 7 pp, 0 undefined) | **PASS** |
| `python figures.py --from-cache results/cache.pkl` (no downloads) | **PASS** (cache loads <1 s; rendering ~27 s cartopy/matplotlib at 300 DPI) |

### Task summary

| Task | Deliverable |
|---|---|
| 4.1 | `requirements.txt` — added `PyWavelets==1.8.0` (installed for Phase 3.10) |
| 4.2 | `pyproject.toml` — setuptools flat-layout; `pip install -e .` makes `import shtrunc` work anywhere; 16 py-modules listed |
| 4.3 | `make_figures.py` / `audit.py` — argparse CLIs: `--seed`, `--lref`, `--outdir`, `--fields`, `--no-litho` (`--save-cache` in make_figures.py) |
| 4.4 | `save_results_cache` + `figures.py --from-cache`: pickles pre-synthesised map arrays for figs 1 and 5 and all curve/fit data; `--from-cache` renders all 5 figures without downloads |
| 4.5 | `shtrunc.glq_setup` — `assert np.isclose(W.sum(), 4π, atol=1e-12)` |
| 4.6 | `Makefile` — `test`, `audit`, `pdf` targets (`.PHONY`); use `PYTHON ?= python` for activated-env use after `pip install -e .` |
| 4.7 | `np.random.default_rng(20240606)` — confirmed; analysis deterministic, seed retained for provenance only |
| 4.8 | `make_figures.main()` — `root_rng.spawn(len(fields))` per-field RNGs; future stochastic steps cannot introduce field-order dependence |
| 4.9 | `shtrunc.py` docstring — "Import-only module" section; no `__main__` block |
| 4.10 | `data/README.md` — exact accessor signatures, no-errors= kwarg warning, IGRF degrees 11–13 zero pre-2000, boule ellipsoid ref, pooch cache path, pyshtools `__version__=None` workaround |

### Code-review issues fixed

- **WARN-1** (audit.py): magnetic monotonicity was hardcoded `True` and excluded from the `ok` verdict conjunction. Fixed: `mono_mR` computed, stored, printed, and included in `ok`.
- **WARN-2** (figures.py): pickle.load trusted-local caveat added to `--from-cache` help text.
- **NIT-1** (pyproject.toml): `phase2_framework_check` added to `py-modules`.

### Phase 4 commits

084a82d (4.1+4.2), 1790fc9 (4.6), 3dfeefe (4.5+4.9), 0cb6e93 (4.3+4.8),
4fde8e4 (4.4), 2ab0f36 (4.10), 57c61d4 (outputs+.gitignore), 076cbc8 (review fixes)

---

## Phase 3b result (Headline tasks 3.8–3.11) — Gate D NULL; venue = C&G-only

All deterministic, code-reviewed, committed per task; **139 pytest pass**.

### 🚦 GATE D: NULL under the paper's global-compression accounting

SH-vs-wavelet showdown, planar first cut (mid-latitude ~32° patch, matched
patch-$\varepsilon$, 16-bit quantizer, sparse-index overhead charged to wavelets
only). Every number independently re-verified by code review (correct spherical
solid-angle fraction $f=0.0184$; thresholding/bisection/quantizer all correct).
The result is **accounting-dependent**:

| Field | ε | bits_wavelet | SH amortized (×, f=0.0184) | SH raw global (×) |
|---|---|---|---|---|
| Geoid | 5% | 19,950 | 14,101 → **SH 1.42×** | 767,376 → wavelet 38× |
| Geoid | 1% | 65,400 | 33,788 → **SH 1.94×** | 1,838,736 → wavelet 28× |
| Magnetic B_r | 5% | 8,310 | 1.2 → **SH ~7000×** | 64 → SH |
| Magnetic B_r | 1% | 11,790 | 10.6 → **SH ~1100×** | 576 → SH |

- **Amortized** (one global SH model shared across the sphere = the paper's
  global-compression framing): **SH wins BOTH fields** → **no bifurcation**.
- **Raw global** (SH ships the whole globe to serve one patch = a *regional* use
  case): geoid wavelet beats SH-global ~28–38× → bifurcation appears only here.

**DECISION: Gate D = NULL under the global accounting the paper uses.** The apparent
bifurcation is a **global-vs-local accounting-framing artifact** (a global basis vs
a patch-local basis), **NOT a planar-approximation artifact** — so spherical/HEALPix
escalation cannot change it and was **not authorized**. This is precisely the
**Slepian global-vs-local trade-off** (regional/localized signals favour localized
bases; a global signal favours SH ≈ truncation), which is **out of scope** for this
global-field compression paper. Report it honestly as such (Phase 5.11 positioning).

### VENUE: Computers & Geosciences (C&G-only) — decided

Not pursuing J. Geodesy: **Gate C is supporting-only** (information ceiling, not a
compression bound) and **Gate D is null** under global accounting. The headline rests
on three robust, venue-agnostic pillars:
1. **Rate-distortion / codec bit-efficiency gap** (3.5/3.6): SH is coefficient-optimal
   (η_coeff≈1, confirmed by the 3.8 best-N-term null ~0.3pp) but **bit-wasteful** —
   naive float32 truncation spends **5–13× the RD floor** (eps-dependent); a real codec
   lands **1.1–1.6× above the floor**.
2. The **reproducible, tested** open framework.
3. The **cross-field / planetary (Earth–Moon–Mars) / temporal (1900–2025) / functional**
   comparison.

### Task results
- **3.8** best-N-term (`anisotropy.csv`): geoid gap ~0.3pp at 1% (degree 0.99% vs
  best-N-term 0.68% at 37,249 coeffs) → NULL, SH ≈ best-N-term globally (η_coeff≈1).
  Table I footnote added (replaces the old optimality disclaimer).
- **3.9** resolution table (`resolution.csv`) + "200 m" fix: degree 2190 = ~9.1 km SH
  half-wavelength (the ~200 m is Hirt 2013's auxiliary topographic-grid spacing, not the
  harmonic resolution); new appendix Table `tab:resolution`.
- **3.10** Gate D wavelet (`wavelet_comparison.json`): see Gate D above.
- **3.11** Table II (`tab:extended`): planetary + functionals + temporal + analytic
  $(1-\hat\alpha)/2$ column.

### Phase 3b commits
8427c6c (3.8), 7301a64 (3.9 + 3.8 footnote), 705947f (3.11), 54d5b98 (3.10).

### Phase 4/5 notes
- **pywavelets** was added to the analysis env for 3.10 — **PIN it in requirements.txt
  at Phase 4** (installed: pywavelets 1.x, imports under numpy 2.4.6).
- Wavelet showdown writing (Phase 5.11): frame as the global-vs-local accounting
  artifact tied to the **out-of-scope Slepian literature**; state the planar
  approximation as a limitation.
- (Carry-over: ROADMAP App. A C3 `eta_bits` typo = B_real/B_WF, code is correct;
  functionals geoid −0.898 raw-Stokes vs Table I −0.861 round-tripped = Bruns/γ.)

---

## Phase 3a result (Experiments / Novelty Core, tasks 3.1–3.7) — Gate C PASS

Components 1, 2, 3, 5 plus the planetary / functional / temporal base. All
deterministic, all code-reviewed (voltagent-qa-sec:code-reviewer) and committed
per task; **117 pytest pass**.

### 🚦 GATE C: PASS (literal) — but a SUPPORTING result, NOT a headline

Gravity (EGM2008) signal-vs-noise degree-variance crossover, from the model's OWN
calibrated commission errors: **l_useful = 1787** (per-degree S_ℓ<N_ℓ) / **1573**
(cumulative tail) vs **l_nominal = 2190** — ~18–28% of the band is noise-dominated.
Independently reproduced; signal/error cross-check 4.6e-16. SNR(360)=61.5, <10 at
ℓ=879, <2 at ℓ=1456. Magnetic: **signal-dominated across its whole 13-degree band**
(l_useful = l_nominal = 13) — the contrast.

**Corrected framing (do not overstate): Gate C passes only LITERALLY (1787 < 2190).
The 1787 bandlimit does NOT bind the compression range the paper trades on — the
geoid hits 1% at degree 191 (SNR≈190 there), so truncation at the reported levels
stores pure signal. The bandlimit is a SUPPORTING information-ceiling / effective-
resolution result about EGM2008, NOT a compression headline.** The J. Geodesy
decision rests on **Gate D (3.10, SH-vs-wavelet) + the rate-distortion/codec gap
(3.5/3.6)** — not the bandlimit.

### Task results (one row per committed task)

| Task | Output | Headline result |
|---|---|---|
| 3.1 planetary | `planetary.csv` | Earth row reproduces headline (−0.861, l@1%=191.2); **Mars −1.13 > Moon −0.96 > Earth −0.86** (planetary geoids redder/more compressible). Moon GRGM1200B+Moon2015; Mars GMM3 (MRO120D absent)+Mars2009 |
| 3.2 functionals | `functionals.csv` | geoid −0.90 > disturbance −0.25 > anomaly −0.24 > T_rr −0.08 (radial derivatives un-redden → less compressible); dist/anom/T_rr α<1 = off-framework. Moved eps_from_degree_variance + NORMAL_CBAR into shtrunc (single source) |
| 3.3 temporal | `temporal_igrf.csv` | 1900–2025, per-epoch effective lref (10 pre-2000, 13 from 2000); 2020 reproduces −2.924/7.509. Secular flattening: dipole frac 0.971→0.936, l@1% 5.62→5.86 |
| 3.4 bandlimit | `bandlimit.csv` | Gate C (above) |
| 3.5 rate-distortion | `water_fill.json` | B_WF floor; float32/floor ratio **eps-dependent** (gravity 12.9×@5%→11.3×@1%, magnetic 11.7×→7.8×, crustal 7.6×→4.9×) |
| 3.6 codec gap | `codec_gap.json` | η_bits=B_real/B_WF (gap above floor) gravity 1.36→1.59, magnetic 1.33→1.11, crustal 1.21→1.14; float32/entropy saving ~5–13×; all eps-dependent |
| 3.7 radius | `radius_compressibility.csv` | IGRF reversal: surface l@1%=5.86/slope −2.92 → CMB l@1%=12.96/slope −0.43 (downward-continuation un-reddening) |

### Phase 3a commits
fb8694b (3.2), 19ac71e (3.1), 0edba2c (3.4), add099b (3.3), ad1ac63 (3.5),
db442f7 (3.7), 39a9710 (3.6). New test files: test_functionals, test_bandlimit_synthetic,
test_ratedist, test_radius, test_codec.

### Notes for Phase 5 (writing)
- **ROADMAP Appendix A C3 typo** (line 200): `η_bits = B_real/B_float32` is wrong;
  the correct definition (line 121) is `B_real/B_WF`. The code uses the correct one.
- **functionals geoid −0.898** (raw-Stokes path) vs Table I **−0.861** (round-tripped)
  = latitude-dependent Bruns/γ factor; `functionals.csv` `method` column documents it.
- η_coeff=1 (Phase 2 n-width) is the coefficient-optimality baseline; 3.5/3.6 quantify
  the bit-inefficiency η_bits against it (Discussion 5.3 material).

---

## Gate A result

All Phase-0 verification greps returned **0 hits** in tracked source files:
- Scrubbed strings (ninaad / adhvaryu / athena / "the intern" / pipeline-generated / "to be rewritten" / "own words"): **0**
- Stale numbers (−0.84 / "about 47"): **0**

---

## Canonical numbers (from `results/numbers.tex`, Phase 1 regeneration)

Primary decay exponent p̂ = directly-measured ε-curve log–log slope ± **delete-one-degree
jackknife SE** (the fake bootstrap is gone). α = weighted spectral-index companion.

| Field | Slope p̂ ± SE | spectral index α | l@1% | coeffs@1% |
|---|---|---|---|---|
| Gravity (EGM2008 geoid, ref 360) | −0.861 ± 0.033 | 2.839 ± 0.027 | 191.2 | 37 249 |
| Magnetic main (IGRF-13 B_r, ref 13) | −2.924 ± 0.724 | 7.509 ± 0.647 | 5.9 | 49 |
| Crustal (NGDC-720 B_r, ref 133) | −0.248 ± 0.037 | −0.455 ± 0.042 | 132.6 | 17 956 |

- Thresholds shifted <0.3 from Phase 0 (191.4→191.2 etc.) due to the 1.7 log–log interpolation.
- Magnetic SE is large (±0.724): the slope is fitted over only 13 degrees; excluding the
  degree-1 dipole steepens it to ≈ −3.65 (1.8), so it is a dipole-dominated summary statistic.
- The asymptotic p = (1−α)/2 reproduces the geoid slope, is an **effective index** for the
  band-limited magnetic field, and **does not apply** to the near-white crustal spectrum
  (α < 1, where it would give a nonsensical +0.73) — so it is NOT the reported headline slope.

---

## Phase 2 result (Theoretical Framework) — gate PASS

The slope law (2.1), Sobolev identity (2.2) and Kolmogorov n-width (2.3) are the
author's derivations; Phase 2 **verified** them and encoded them as *cited
framework* (never "ours"). Full record in `PHASE2_VERIFICATION.md`.

- **Math verification:** four independent adversarial math-olympiad referees
  (one per derivation + one cross-consistency skeptic) returned
  **CORRECT-WITH-MINOR-GAPS / CONSISTENT-WITH-CAVEATS** with **no mathematical
  errors**. Confirmed: Euler–Maclaurin sign/coeff; Sobolev `2s` exponent and the
  `d/2=1` embedding (`s>k+1`); n-width rate `n^{-s/2}` (two-sided, via Weyl +
  ellipsoid-width); master identity `s* = -p = (alpha-1)/2`; one convention
  `sigma_l^2 = sum_m c_lm^2` through all three; CRB correctly excluded.
- **Numeric corroboration** (`phase2_framework_check.py`, mpmath dps=50):
  EM tail vs exact Hurwitz-zeta tail reproduces to **1.2e-13** at L=100 (`<1e-9` ✓);
  geoid spectrum-fit alpha vs slope-implied alpha agree to **4.14% (<5%)**;
  main/crustal alpha **diverge** and are flagged off-asymptotic / outside.
- **Finite-band check (2.5):** a pure `l^-6.85` over l=1..13 gives an eps-slope of
  **-2.561**, not the measured -2.924 — off-asymptotic; -2.924 is dipole-dominated.

### Per-field framework constants (verified)

| Field | alpha (spectrum / slope=1-2p) | s* = -p ((alpha-1)/2) | framework status |
|---|---|---|---|
| Geoid (EGM2008) | 2.839 / 2.721 (gap 4.1%) | 0.86 (0.92) → **report ~0.9** | **in-regime** — 2.1/2.2/2.3 apply |
| Magnetic main (IGRF-13) | 7.509 / 6.848 (gap 8.8%) | 2.92 (3.25) — **effective only** | **off-asymptotic** (13-deg band, ~97% dipole) — 2.5 |
| Crustal (NGDC-720) | -0.455 / 1.495 (diverge) | **none** | **outside** — measured slope only; never write alpha=0.25 — 2.6 |

### Phase 2 deliverables
- `geoid/geoid_paper_arxiv_overleaf/theoretical_framework.tex` — `\section{Theoretical
  Framework}` (2.1–2.6) as cited standard results; uses numbers.tex macros; 16 cite
  keys; standalone test-compile clean (3× pdflatex + bibtex, 0 undefined, 2 pp).
  Folds into main.tex (replacing "Mathematical Background") at Phase **5.2**.
- `geoid/geoid_paper_arxiv_overleaf/references_phase2.bib` — 6 new framework cites
  (eckart1936, mirsky1960, pinkus1985, kamzolov1982, atkinson2012spherical,
  daixu2013); DRAFT — web-confirm + merge into references.bib at Phase **5.9**.
- `phase2_framework_check.py`, `PHASE2_VERIFICATION.md` — reproducible corroboration
  + verification record (Phase 2 gate evidence).

## Gate B result (Phase 1)

- `pytest tests/` → **12 passed** (GLQ weights = 4π; grid ε = Parseval to <3e-17; ε monotonic).
- `audit.py` independent recomputation → all verdicts **PASS** (area-weighting, raw-coeff B_r
  spectrum agrees to 3.7e-13, monotonic, "sub-1% near l=100" refuted, gravity degree-2
  sensitivity documented).
- Fake 30%-cell bootstrap **removed**; ε(l_max) is the exact deterministic Parseval ratio.
- Honest uncertainty in place: jackknife SE on the slope (Table I) + weighted-spectrum α with
  misfit-scaled SE and reduced χ² (gravity 1.51, magnetic 1.74, crustal 0.35).

## Key Phase 1 decision (jackknife replaces bootstrap)

The subsampling "bootstrap" was statistically invalid (it resampled a deterministic field).
Removed entirely. The primary decay exponent stays the **directly-measured ε-OLS slope** (matches
the figures, the published −0.861/−2.924/−0.248, and is well-defined for all fields), with a
**delete-one-degree jackknife SE**. The ROADMAP-1.6 weighted spectrum fit is implemented and
reported as the **spectral-index companion** (α with misfit-scaled WLS SE); making its (1−α)/2 the
headline was rejected because it is nonsensical for the near-white crustal field and contradicts
the figure-consistent measured slope — consistent with ROADMAP 2.5/2.6.

## Phase 1 commits

| Tasks | Commit | Description |
|---|---|---|
| 1.1–1.4 | ed58ad1 | Document the verified non-bugs in main.tex |
| 1.5/1.6/1.7/1.9/1.11 | a2e4add | Jackknife + WLS spectrum fit; log–log interp; edge guard; O(l) Parseval |
| 1.10 | c01a9d5 | tests/test_shtrunc.py (3 invariants, no downloads) |
| 1.8 | b29471b | Magnetic fit-range sensitivity in audit.py |
| — | 4b95d24 | Regenerate figures + results tables |
| — | 64412bc | Paper + docs report SE not CI; numbers.tex; recompiled PDF |

## Environment

Analysis runs in an isolated conda env **`shtrunc`** (pyshtools 4.14.1 + boule 0.6.0 +
numpy 2.4.6 / scipy 1.17.1 / pandas 3.0.3, pin-exact) at
`/opt/homebrew/Caskroom/miniforge/base/envs/shtrunc/bin/python`. Note: this pyshtools build
exposes no `__version__`, so `summary.txt`/`fit.json` record `pyshtools=unknown` (provenance
only; the conda pin is 4.14.1). TeX is local (`/Library/TeX/texbin`).

---

## Phase 0 commits

| Task | Commit | Description |
|---|---|---|
| 0.1 | d064ebd | Author email + affiliation in main.tex |
| 0.2 | 69ffe0f | numbers.tex + \input{numbers} + all macros |
| 0.3 | b2d9ea3 | Ceil convention at all 4 sites; regenerated outputs |
| 0.4 | 851d1e0 | README table + AUDIT_REPORT CI to 3 sig figs |
| 0.5 | b6f6e6d | Seed footnote (arbitrary integer, not a date) |
| 0.6 | 3c3169c | README cd path fix |
| 0.7 | 3b9b25d | Build status documented (Overleaf required) |
| S0 | 7aaea2b | Foundation cleanup: compile + PDF + scrub + references |

---

## Open issues — RESOLVED

1. **CLOSED — Local TeX installed.** BasicTeX (TeX Live 2026) + IEEEtran + Courier
   installed via Homebrew + tlmgr. First full IEEEtran two-column compile verified:
   7 pages, 0 undefined citations, 0 fatal errors. Two cosmetic warnings only
   (float-only page, overfull vbox — expected with 3 figure* + 1 table*).
   `pdflatex` at `/Library/TeX/texbin/pdflatex`.

2. **CLOSED — Degree-2 decision locked: report l≈191, degree 2 retained.**
   Decision: standard ellipsoid-referenced geoid, degree 2 retained → l@1% ≈ 191.4.
   Sensitivity note already present in Results (lines 429–432 of main.tex) and
   Limitations paragraph. Hard-coded 191 in sensitivity text is correct; all other
   occurrences use `\gravLone` macro. Quantitative re-confirmation refit
   (degree-2-excluded → l≈219 + slope robustness) deferred to Session 2 (task 1.4).

3. **CLOSED — Fig 5 wording verified correct.**
   Results body: "This spatial association is reported qualitatively." (no
   quantitative topography correlation claim). Caption in captions.md: "We report
   this spatial association qualitatively and do not quantify a geoid–topography
   correlation here." Main.tex \caption{} is purely technical (no plate-boundary
   claims). No action needed.

---

## Regenerated PDF

`geoid/paper_draft.pdf` recompiled (commit 64412bc) from the Phase 1 main.tex:
7 pp, 0 undefined refs. PDF text verified: author "Palaash Gang", gravity
−0.861 ± 0.033, magnetic −2.924 ± 0.724, crustal −0.248 ± 0.037, α = 2.84 / 7.51,
"jackknife" present, no "95% CI"/"bootstrap" (except the footnote recording the
removal). Zero forbidden strings (ninaad/adhvaryu/athena/the-intern/−0.84/about 47).

---

## Deferred task (Session 8)

**S8 — git-history fresh-init snapshot.**
The current git history (commits before d064ebd) still contains pre-scrub strings
(ninaad/adhvaryu/athena/intern) in older diffs and the initial commit. Rewriting
history now is premature. At Session 8, immediately before the repo goes public,
perform a fresh-init snapshot: squash or orphan-branch to a clean root commit
that contains only the current tree state, eliminating the pre-scrub history
from the public record.

---

## NEXT: Session 8 (Phase 6 — submission prep)

**Phase 5 (Writing) is COMPLETE.** Banned-word gate PASS; 9-page draft compiles clean.

**NEXT: Session 8 = Phase 6 (Submission Prep, C&G formatting):**
- 6.1: Reformat to `cas-sc.cls` (single-column, double-spaced; drop IEEEtran)
- 6.2: Convert all citations to author-date (Pavlis et al., 2012 style)
- 6.3: Write Highlights (5 bullets ≤85 chars each)
- 6.4: Code availability section + push repo public + Zenodo DOI
- 6.5: CRediT authorship statement + competing-interests statement
- 6.6: Cover letter
- 6.7: arXiv preprint post
- 6.8: Final gate (`make all` clean; PDF recompiled; repo public + archived)
- Web-verify DOIs in `references_phase2.bib` for `simons2006slepian`, `rexer2015spectral` (marked NEEDS-VERIFY)
- S8: git-history fresh-init snapshot (before repo goes public)
