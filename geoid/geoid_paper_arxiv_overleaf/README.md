# Geoid / magnetic SH-truncation paper — arXiv source (IEEEtran, two-column)

Self-contained LaTeX source for *"Spectral Truncation of Earth's Gravity and
Magnetic Fields: How Reconstruction Error Trades Against Spherical-Harmonic
Degree."* All numbers come from the audited analysis (seed 20240606) and were
independently re-derived from the raw coefficients.

## Build  (compile on Overleaf — recommended)

`main.tex` uses the **IEEEtran** document class (`\documentclass[journal]{IEEEtran}`,
two-column). IEEEtran ships with Overleaf and full TeX Live (package `IEEEtran`,
providing `IEEEtran.cls` and `IEEEtran.bst`).

**Overleaf:** New Project → *Upload Project* → select the zip. `main.tex` is at
the root. Compiler: **pdfLaTeX**. BibTeX runs automatically.

**Locally:**
```
pdflatex main
bibtex   main
pdflatex main
pdflatex main
```

> Compile note: this revision was prepared in an offline environment that did
> **not** have `IEEEtran.cls`/`IEEEtran.bst` installed, so it could not be
> compiled in the IEEEtran class here. It was instead validated with an
> **article-class proxy build** (two-column `article` + small shims for the
> IEEE-only macros, using `plain.bst`): the bibliography parses, **all 27 cited
> keys resolve with zero undefined references**, and the math, tables, the
> three full-width `figure*` floats, the `table*`, and the two single-column
> figures all compile cleanly. The IEEEtran-specific items below are therefore
> *not* exercised by that proxy and should be eyeballed on the first Overleaf
> build: the two-column layout, the `\IEEEPARstart` drop cap, the
> `IEEEkeywords` block, the `\markboth` running heads, and the
> `\bstctlcite{IEEEexample:BSTcontrol}` "show all authors" control.

## Contents
- `main.tex` — IEEEtran two-column preprint (Abstract, Introduction,
  Mathematical Background, Methods, Results, Discussion, Conclusion, Data &
  Code Availability, Acknowledgments).
- `references.bib` — **27 references** (+1 `@IEEEtranBSTCTL` control entry),
  every entry web-verified June 2026 (DOI / volume / issue / pages) and **all
  author names spelled out — no "et al." anywhere**.
- `figures/` — the five audited figures as vector PDF (fig1…fig5).

## What changed in this revision
- **Class:** single-column `article` → **two-column `IEEEtran`** (arXiv look you
  asked for). RevTeX 4.2 would be a one-line swap
  (`\documentclass[aps,prd,twocolumn]{revtex4-2}` + `apsrev4-2` bib); IEEEtran
  was chosen because it is self-contained and the safer bet for a file that
  could not be test-compiled in-class here.
- **Conservative, compile-safe package set on purpose:** IEEEtran + amsmath +
  graphicx + booktabs + microtype + cite + hyperref. `siunitx` and `cleveref`
  were deliberately *not* used (to avoid surprises in a class we could not
  test); numbers/units are hand-set and cross-references use `Fig.~\ref{}` /
  `Table~\ref{}` / `\eqref{}`.
- **References: 17 → 27.** Verified the 9 previously-`% UNVERIFIED` entries and
  added **10 new primary peer-reviewed articles** (Kaula 1963, Rapp 1989,
  Mauersberger 1956, Sneeuw 1994, Holmes & Featherstone 2002, Hirt et al. 2013,
  Sandwell & Smith 1997, Pail et al. 2011, Finlay et al. 2016, Maus 2008). This
  brings **genuine primary research articles to 18** (clears NHSJS's ≥15;
  books and software papers are excluded from that count — see the header
  comment in `references.bib`).
- **All in-text citations fixed** and the 10 new references woven in at natural
  points (GRACE/GOCE/altimetry/CHAOS in the Introduction; Sneeuw & Holmes in
  Methods; the white crustal spectrum, the core dipole and the geoid spectrum
  in the Discussion). `backus1996`, previously an **orphan** in the `.bib`, is
  now cited in the Mathematical Background.
- **No "et al." in author lists:** the `@IEEEtranBSTCTL` control entry +
  `\bstctlcite` force IEEEtran.bst to print every author. The IGRF-13 entry
  therefore lists **all 65 authors** — accurate, but long; flip
  `CTLnames_show_etal` in `references.bib` if you prefer abbreviation.
- **Numbers fixed:** confidence intervals now reported to 3 significant figures
  everywhere (e.g. geoid slope −0.861 [−0.864, −0.857]) so they are no longer
  degenerate; the "degree 6 / 47 coefficients" inconsistency is resolved to
  **49** (= (6+1)²), with a Table 1 note that coefficient counts use the
  smallest integer degree ≥ the interpolated 1% threshold.
- **Abstract** trimmed to **240 words** (within the NHSJS 250 cap).
- Added a **Data and Code Availability** section.
- 22 run-in `\paragraph` heads → a spaced `\rh` run-in macro. Figures 1, 3, 5
  span both columns (`figure*`); Table 1 spans both columns (`table*`); Figures
  2 and 4 are single-column.

## Before you submit — please check
1. **Author block / affiliation** — set to Palaash Gang, palaash.gang@indusschoolpune.com, Student.
2. **IGRF-13 author list** prints all 65 names; trim via `CTLnames_show_etal`
   if you'd rather abbreviate.
3. **boule** is cited as the Zenodo software archive v0.2.0 (2020), DOI
   10.5281/zenodo.3939204 — switch to whichever version DOI you actually used.
4. First Overleaf build: confirm float placement of the four full-width floats
   (3 `figure*` + 1 `table*`) is to your taste.

## NHSJS adaptation (next phase — this revision targets arXiv first)
- Single-column 12 pt; fold the Conclusion into a Discussion *"Closing Thought."*
- Anonymised review copy (strip author block + Acknowledgments).
- NHSJS citation styles (superscript numbers; double-parenthesis online form)
  and the NHSJS reference format (initials + surname, sentence-case unitalicised
  article titles, italic book titles, "Journal. Vol. X, pg. Y–Z, Year, DOI.").
- The primary-article count (18) already satisfies the ≥15 requirement.
