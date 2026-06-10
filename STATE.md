# STATE.md — spherical-harmonics-earth-fields

**Phase done:** 0  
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

---

## Open issues

1. **No local TeX install.** `pdflatex`/`latexmk` absent. First full IEEEtran compile (two-column layout, drop cap, running heads, BibTeX) must happen on Overleaf. Source validated via article-class proxy: all 27 cite keys resolve, math/tables/figures compile cleanly.

2. **Gravity threshold sensitivity.** The geoid's 1% threshold is l≈191 with standard WGS84 treatment; dropping degree 2 raises it to l≈219. Decay exponent and qualitative gap are robust. Decision pending: report 191 with sensitivity note (recommended in AUDIT_REPORT) or exclude degree 2.

3. **Fig 5 wording.** "Active plate boundaries / partial isostatic compensation" — eyeball requested (no quantitative topography correlation claimed).

---

## NEXT: Session 2 (Phase 1 correctness)

See ROADMAP.md Phase 1 for task list.
