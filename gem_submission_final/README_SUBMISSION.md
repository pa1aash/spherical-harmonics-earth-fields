# README_SUBMISSION.md — GEM (International Journal on Geomathematics) submission package

**Manuscript:** *A Reproducible Framework for the Compressibility of Truncated Spherical-harmonic Planetary Potential-field Models*
**Prepared:** 2026-07-03 · **Class:** Springer Nature `sn-jnl` (v3.1, Dec 2024 template) · **Reference style:** `sn-basic` author–date (Springer Basic) · **Layout:** single-column, single-spaced, **`smallextended` final/compact** (no line numbers).

This is a **venue reformat** of the manuscript previously prepared for *Earth, Planets and Space* (now archived in `_retired_eps/`), which was itself a reformat of the earlier Elsevier *Computers & Geosciences* build. The scientific content is unchanged; this pass changed only the layout option (review → final), applied five factual-accuracy fixes, and reframed the abstract/introduction for GEM's mathematics-with-Earth-science-relevance audience. See `FIXES_LOG.md` for the exact diff.

---

## What to upload (folder `gem_submission_final/`)

| File | What it is | Portal item |
|------|------------|-------------|
| `manuscript.pdf` | Full compiled paper (**26 pp, single-column, single-spaced, `smallextended` final layout**). Author–year citations, Declarations, appendix. | Manuscript (PDF) |
| `cover_letter.pdf` | Cover letter addressed to the GEM Editor-in-Chief, with a GEM-specific fit statement (the math↔geoscience bridge; unified approximation-theoretic + information-theoretic footing). Date/signature placeholders to complete by hand. | Cover letter |
| `source/` | Everything needed to rebuild (see below). GEM/Springer asks for the LaTeX `.tex` as the main manuscript file plus the `.bib`/`.bbl` and figures as dependent files. | (source) |
| `FIXES_LOG.md` | Change log for this GEM pass — **read before submitting** (esp. the `smallextended` note and the author-decision items). | (your records) |
| `README_SUBMISSION.md` | This file. | (your records) |

### `source/` (self-contained; rebuilt in isolation to verify)
```
main.tex                     ← single consolidated manuscript (numbers + theory inlined)
sn-jnl.cls                   ← Springer Nature class (v3.1, Dec 2024)
sn-basic.bst                 ← Springer Basic author–date BibTeX style
references.bib               ← 37 entries; 34 cited keys; 0 undefined
main.bbl                     ← pre-built bibliography (upload as a dependent file)
figures/  fig1..fig5.pdf, figA/figB/figD.pdf, schematic.tex   ← Figure 1 is \input TikZ
_texdeps/  threeparttable.sty, appendix.sty, vruler.sty        ← see note below
```
**Rebuild:** `pdflatex main → bibtex main → pdflatex main → pdflatex main`
(with `TEXINPUTS=.//:./_texdeps//:` so the helper packages are found — or omit
`_texdeps/` entirely on a full TeX Live, which already provides them).

**Note on `_texdeps/`:** `threeparttable.sty` and `appendix.sty` (required by
`sn-jnl.cls`) and `vruler.sty` are **standard CTAN packages**, not Springer- or
GEM-specific; they are bundled only so the source rebuilds on a minimal TeX
installation and are **not** part of the manuscript source you need to send.
(`vruler.sty` is no longer exercised now that `lineno` is off, but is left in place
for a clean rebuild on minimal installs.)

**Note on the `smallextended` option:** GEM's guidelines say to use Springer's LaTeX
macro package with the `smallextended` formatting option. In this v3.1 package
`smallextended` is not an implemented class option, so it produces one harmless
`Unused global option: [smallextended]` warning and no error; the compact final
layout comes from having removed the `referee`/`lineno` review options. It is kept in
the option list for literal compliance with GEM's instruction. **If you prefer a
warning-free log, delete `smallextended` from the `\documentclass` line — the layout
is identical either way.** (Details in `FIXES_LOG.md`, A1–A2.)

---

## Submission checklist → where satisfied (GEM / Springer)

| Requirement | Status | Where |
|-------------|--------|-------|
| **Cover letter** (GEM values a clear fit statement) | ✅ | `cover_letter.pdf` — frames the math↔geoscience bridge and cites GEM's own stated interest in bridge articles |
| **Article type** | ⚠️ confirm on portal | Submit as an **original research article** (functions as a math–geoscience bridge; GEM explicitly welcomes bridge work). Confirm the exact portal label. |
| **LaTeX package** | ✅ | Springer `sn-jnl` (v3.1), `smallextended` final layout per GEM guidelines |
| **Author contributions** | ✅ | Springer prose format under `Declarations` |
| **Competing interests** | ✅ | `Declarations → Competing interests` (none) |
| **Funding** | ✅ | `Declarations → Funding` (none) |
| **Data availability / Code availability** | ✅ | `Declarations` — GitHub repo + Zenodo DOI `10.5281/zenodo.20716351`; `make all`; 139-test suite (`make test`) |
| **References author–date** | ✅ | `sn-basic.bst` + `natbib[authoryear]`; renders "(Alken et al. 2021)" / "Author I (Year) Title. Journal Vol:pp" |
| **Generative-AI disclosure** | ✅ | In the **Methods** section, per Springer Nature LLM policy |
| **Final (not review) layout** | ✅ | `referee`+`lineno` removed; single-spaced, no line numbers |
| **ORCID iDs** | ⚠️ portal | Enter in the Editorial Manager submission system (Springer workflow), not the PDF |

**ORCID iDs (enter in the portal):** P. Gang 0009-0006-7448-9488 · A. Bhandari 0009-0009-7551-4122 · K. Anggun 0009-0005-4629-3798

---

## Compile verification (this pass)
- `pdflatex + bibtex + pdflatex ×2`: **0 errors, 0 undefined references, 0 undefined citations, 0 `??` marks, 0 bibtex warnings.**
- **26 pages** (single-column, single-spaced, `smallextended` final layout).
- One cosmetic overfull `\hbox`; one expected `Unused global option: [smallextended]` warning.
- Clean rebuild from the finalized `source/` reproduced the identical 22-pp PDF.

## Before you submit
1. Read `FIXES_LOG.md` (the `smallextended` confirm; the A5 framing edits; the deliberately-deferred author-decision items).
2. Confirm the GEM **article type** on the portal (original research article recommended).
3. Fill the cover-letter date/signature; enter ORCID iDs in the portal.
4. Review the **GEM-specific acceptance plan** in the main task report. Note: the two canon-engagement citations it recommended — **Michel & Schneider (2020, *GEM* 11:9)** and a **Freeden-school** reference (Freeden, Gervens & Schreiner 1998) — have now been **added** (see `FIXES_LOG.md` → Citation addendum). The remaining recommendations there (softening the Theory-section "…not as new theorems" line; scoping the n-width claim / upgrading the RD floor; showing the wavelet comparison as a table) are still **your decision**, not applied edits.
