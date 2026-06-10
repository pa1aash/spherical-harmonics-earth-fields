# STATE.md — spherical-harmonics-earth-fields

**Phase done:** 3a (Experiments / Novelty Core — tasks 3.1–3.7)  
**Gate A:** PASS · **Gate B:** PASS · **Phase 2 gate:** PASS · **Gate C:** PASS  
**Last updated:** 2026-06-11

---

## Phase 3a result (Experiments / Novelty Core, tasks 3.1–3.7) — Gate C PASS

Components 1, 2, 3, 5 plus the planetary / functional / temporal base. All
deterministic, all code-reviewed (voltagent-qa-sec:code-reviewer) and committed
per task; **117 pytest pass**.

### 🚦 GATE C: PASS — effective bandlimit lands meaningfully below nominal lmax

Gravity (EGM2008) signal-vs-noise degree-variance crossover, from the model's OWN
calibrated commission errors: **l_useful = 1787** (per-degree S_ℓ<N_ℓ) / **1573**
(cumulative tail) vs **l_nominal = 2190** — ~18–28% of the band is noise-dominated.
Independently reproduced; signal/error cross-check 4.6e-16. SNR(360)=61.5, <10 at
ℓ=879, <2 at ℓ=1456. Magnetic: **signal-dominated across its whole 13-degree band**
(l_useful = l_nominal = 13) — the contrast. **⇒ bandlimit is headline-capable,
J. Geodesy in play.** Honest scope: 1787 sits FAR above the compression range
(geoid hits 1% at degree 191, SNR≈190), so it characterizes EGM2008's information
ceiling / effective resolution, NOT practical truncation savings.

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

## NEXT: Session 5 (Phase 3 headline / remainder)

Phase 3a (3.1–3.7) is complete and **Gate C PASS**. Remaining Phase 3 tasks:
- **3.8** anisotropy / best-N-term gap (expect a NULL result — gap <0.3% at 1% for
  the geoid; confirms SH ≈ best-N-term globally, supports η_coeff=1.0). Table I footnote.
- **3.9** resolution table (degree ↔ half-wavelength ↔ coeffs) + fix the "200 m" error
  (ℓ=2190 → 9.1 km, NOT 200 m).
- **3.10** SH-vs-wavelet showdown — **Gate D** (does the geoid-vs-magnetic bifurcation
  appear? Yes → J. Geodesy headline; No → negative result, stay C&G).
- **3.11** Table II skeleton (planetary/temporal/functionals + analytic (1−α̂)/2 column);
  fill from 3.1–3.3 + this session's CSVs.

Gate C is positive, so the bandlimit + RD/codec story (Components 1–3) plus the
cross-planetary and radius results give a strong C&G submission with J. Geodesy
upside; Gate D (3.10) decides whether the wavelet bifurcation adds a second headline.
