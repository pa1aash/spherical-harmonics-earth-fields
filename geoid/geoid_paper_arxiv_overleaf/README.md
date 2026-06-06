# Geoid / magnetic SH-truncation paper — arXiv/Overleaf source

Self-contained LaTeX source for the paper *"Spectral truncation of Earth's
gravity and magnetic fields."* This is a **first draft** built from audited
results — edit freely. It compiles out of the box.

## Build

**Overleaf:** create a new project → *Upload Project* → select
`geoid_paper_arxiv_overleaf.zip`. `main.tex` is at the zip root. Compiler:
**pdfLaTeX** (Menu → Compiler). It uses BibTeX automatically.

**Locally:**
```
pdflatex main
bibtex   main
pdflatex main
pdflatex main
```
(or simply `tectonic main.tex`). Verified to build cleanly: 10 pages, no
errors, no overfull boxes, all references resolved.

## Contents
- `main.tex` — full IMRaD draft (Abstract, Introduction, Mathematical
  Background, Methods, Results, Discussion, Conclusion).
- `references.bib` — 16 references, each tagged `% VERIFIED` or `% UNVERIFIED`.
- `figures/` — the five audited figures as vector PDF (fig1…fig5).

## Before you submit — please check
1. **References tagged `% UNVERIFIED`** in `references.bib` (boule, NumPy,
   SciPy, Matplotlib, Moritz 1980, Hofmann-Wellenhof & Moritz, Backus et al.,
   Tapley 2004, Sandwell 2014, Wong 2011): confirm volume/pages/DOI. The seven
   `% VERIFIED` entries were web-confirmed (EGM2008, IGRF-13, NGDC-720, SHTools,
   Lowes 1966, Driscoll & Healy 1994, Kaula 1966).
2. **Author block / affiliation** — fill in; the placeholder uses your email.
3. All numbers come from the audited analysis (`results/`, seed 20240606) and
   were independently re-derived from the raw coefficients (see
   `AUDIT_REPORT.md` in the analysis repo).

## NHSJS adaptation (later — this draft targets arXiv first)
- NHSJS has **no standalone Conclusion**: fold §Conclusion into a Discussion
  *"Closing Thought"* subsection.
- NHSJS requires **≥15 primary peer-reviewed articles** and **all author names
  spelled out** (no "et al."). This draft cites ~12 primary articles plus
  books/software; add a few more primary references and expand the "and others"
  author lists.
- Produce an **anonymised review copy** (remove the author block and
  Acknowledgments) and convert citations to the NHSJS superscript/double-paren
  formats. See `NHSJS Writing Prompt.md` and `NHSJS Revise-After-Review-v2.2.md`
  in the analysis repo.
- Keep the language descriptive (no causal claims) and reserve the word
  "significant" for statistical significance — already followed here.
