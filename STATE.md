# STATE.md — spherical-harmonics-earth-fields

**Phase done:** 1 (Correctness Lockdown)  
**Gate A:** PASS · **Gate B:** PASS  
**Last updated:** 2026-06-10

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

## NEXT: Session 3 (Phase 2 — Theoretical Framework)

See ROADMAP.md Phase 2 (tasks 2.1–2.6): the slope law p=(1−α)/2 (Euler–Maclaurin),
the Sobolev identity, Kolmogorov n-width, Eckart–Young, the magnetic finite-band
caveat, and the Kaula-departure / crustal near-white notes — all as *cited
framework*, never as "ours". The Phase 1 spectral indices α (2.84 / 7.51 / −0.46)
and the (1−α)/2 caveats already feed directly into 2.1/2.5/2.6.
