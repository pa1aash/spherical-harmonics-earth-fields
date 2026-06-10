# STATE.md — spherical-harmonics-earth-fields

**Phase done:** 0 + S0-foundation cleanup  
**Gate A:** PASS  
**Last updated:** 2026-06-10

---

## Gate A result

All Phase-0 verification greps returned **0 hits** in tracked source files:
- Scrubbed strings (ninaad / adhvaryu / athena / "the intern" / pipeline-generated / "to be rewritten" / "own words"): **0**
- Stale numbers (−0.84 / "about 47"): **0**

---

## Canonical numbers (from `results/numbers.tex`)

| Field | Slope p̂ | 95% CI | l@1% | coeffs@1% |
|---|---|---|---|---|
| Gravity (EGM2008 geoid, ref 360) | −0.861 | (−0.864, −0.857) | 191.4 | 37 249 |
| Magnetic main (IGRF-13 B_r, ref 13) | −2.924 | (−2.932, −2.916) | 5.9 | 49 |
| Crustal (NGDC-720 B_r, ref 133) | −0.248 | (−0.266, −0.230) | 132.7 | 17 956 |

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

`geoid/paper_draft.pdf` replaced with the freshly compiled IEEEtran build
(commit 7aaea2b). PDF text verified: author "Palaash Gang",
email `palaash.gang@indusschoolpune.com`, gravity −0.861 (−0.864, −0.857),
l@1%=191.4, 37,249 coefficients, magnetic −2.924 (−2.932, −2.916), 49 coefficients.
Zero forbidden strings (no ninaad/adhvaryu/athena/intern/−0.84/about 47).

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

## NEXT: Session 2 (Phase 1 correctness)

See ROADMAP.md Phase 1 for task list (tasks 1.1–1.11, Gate B).
