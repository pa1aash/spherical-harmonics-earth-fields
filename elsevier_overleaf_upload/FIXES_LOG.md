# FIXES_LOG.md — Final submission-ready pass (v1.0 template)

**Manuscript:** *A Reproducible Framework for the Compressibility of Truncated Spherical-harmonic Planetary Potential-field Models*
**Venue:** Computers & Geosciences (Elsevier), CAS single-column **v1.0** (2018/09/22 — the journal's own template)
**Date:** 2026-07-02
**Build:** `pdflatex → bibtex → pdflatex → pdflatex`, all exit 0. **0 LaTeX errors, 0 undefined references, 0 undefined citations, 0 bibtex warnings.** 24 pages, single-column, double-spaced. Body ≈ **4,240 words** (< 5,500).

---

## ⛔ STILL NEEDS YOU (Phase 5 — verify/decide; NOT resolved here)

| # | Item | State | Action needed |
|---|------|-------|---------------|
| V1 | **CRediT roles** for Aaren Bhandari & Kianu Anggun | Both default to "Writing – Review & Editing" | Confirm or replace with specific roles. |
| V2 | **Affiliation cities** | Stonehill International School → Bengaluru, India; Jakarta Intercultural School (JIS) → Jakarta, Indonesia (filled from public knowledge) | Confirm both. |
| V3 | **Repo + DOI** | Manuscript/cover letter cite `github.com/pa1aash/spherical-harmonics-earth-fields-data-release` + Zenodo `10.5281/zenodo.20716351`. **Courtesy network check this pass: GitHub returned HTTP 200 (public), Zenodo DOI returned 302 (resolves).** However, the working-code repos on disk have git remote `github.com/pa1aash/spherical-harmonics-earth-fields` (a *different* name). | Confirm the `-data-release` repo is the intended public archive that matches the Zenodo deposit. |
| V4 | **Generative-AI disclosure** | Now ACTIVE in the PDF (per your KEEP instruction), rendered directly before the references. Wording re-checked against the 3 AI-assisted passages — still accurate (those passages were not edited this pass). | Read it once more and confirm the wording. |

## 🔎 Adversarial-review flags (Phase 4.8 — judgment calls, NOT edited)

| # | Location | Flag |
|---|----------|------|
| F1 | Abstract ("this work **unifies** the truncation-accuracy trade-off") | Reads as an overclaim: Mars is explicitly non-comparable (ℓ_ref=90) and only some functionals are covered. Consider "characterises"/"places on a common footing". |
| F2 | Discussion ("excluding the degree-1 dipole steepens the slope to about **−3.65**") | This number is hard-coded and is **not** emitted by the regenerated pipeline (the pipeline outputs `\magFiniteBandSlope=−2.56`, a different quantity). Confirm −3.65 against a manual computation. |
| F3 | Discussion "Global scope…" (`tab:extended`) | The wavelet comparison rests on a data-pointer to `results/wavelet_comparison.json`; the old `\ref{tab:extended}` survives only in a source comment (no `??` in the PDF). Decide whether to add a real wavelet-comparison table. |
| F4 | Theoretical framework (`\label{eq:sstar}`) | A numbered equation that is never `\ref`-ed (benign; renders fine). Reference it or leave as-is. |

---

## Phase 1 — True CAGEO v1.0 template swap

Replaced `cas-sc.cls`, `cas-common.sty`, `cas-model2-names.bst` with the exact files from a **fresh clone** of `github.com/cageo/CAGEO_LaTeXTemplate` (v1.0, 2018/09/22). The class files in the bundle are now **byte-identical** to the journal template. v1.0 lacks/breaks four things v2.4 provided; each was fixed with a v1.0-native mechanism or a logged, class-preserving shim:

| # | File · line | Gap under v1.0 | Fix (logged) |
|---|------|----------------|--------------|
| 1 | `main.tex` preamble | v1.0's `\cortext`/`\fntext`/`\tnotetext` call `\msg_term:n`, an expl3 function **removed** from the modern LaTeX3 kernel → "Undefined control sequence" at `\cortext`. | Added a preamble shim `\cs_if_exist:NF \msg_term:n { \cs_new_eq:NN \msg_term:n \iow_term:n }` restoring the function to its historical behaviour (terminal message). **Class files left pristine.** |
| 2 | `main.tex` front matter | v1.0 has **no** structured `\affiliation{organization=…,city=…,country=…}` (that is a v2.4 macro); only `\address{}` exists. | Converted all three affiliations to `\address[n]{Institution, City, Country}`, preserving the exact affiliation text. |
| 3 | `main.tex` preamble + after `\maketitle` | v1.0 does **not** auto-apply double spacing from the `review` option (v2.4 did). | Added `\usepackage{setspace}` and `\doublespacing` — the same mechanism the CAGEO template's own `main_document.tex` uses. Verified: body is double-spaced. |
| 4 | `main.tex` (2 tables) | v1.0's `table` environment parses its optional arg as **key-value** (`cas/tbl`), so `\begin{table}[!t]` → "key '!t' unknown". | Changed to `\begin{table}[pos=t]` (v1.0-native; `pos` default is already `t`). |

Verified after swap: highlights render via v1.0's **native** `highlights` environment; `\printcredits` renders the CRediT statement for all three authors; corresponding-author mark/footnote render; double-spacing active.

## Phase 2 — Consolidate to a single `main.tex` + single `references.bib`

- Merged `numbers.tex` and `theoretical_framework.tex` **inline** into `main.tex` at their `\input` points; kept `figures/schematic.tex` as a separate `\input` (it is genuinely modular). Changed `\bibliography{references,references_phase2}` → `\bibliography{references}`.
- Merged `references_phase2.bib` (9 entries) into `references.bib` (28 entries) = 37 unique entries. **No duplicate keys** across the two files (checked), so no dedup/`\citep` rewrites were needed.
- **Verification:** an order-independent line diff of (old source files) vs (`main.tex`) reported **0 lines dropped, 0 lines added**. `main.tex` compiles identically to the pre-merge document (24 pages, 34 citations).
- Retired `main_casc.tex` (fully superseded).

## Phase 3 — Figure-generation driver + figure regeneration

- **Finding:** the bugs Phase 3 described (`analyse_field(f, rng)`, `r["boot"]` keys, bootstrap CSV columns) are **already fixed** in the repo's current `make_figures.py` — it calls `S.analyse_field(f)` (one arg) and contains **zero** `r["boot"]` references or CI columns (grep-verified). The only live "boot" mentions are comments documenting the removal. `figures.py::figure2_error_curves` already builds its legend from the **signed** slope (`$\hat p=%.2f\pm%.2f$`) with jackknife SE and draws no CI band.
- Installed `pyshtools 4.14.1` (the version the manuscript cites), `boule`, `cartopy` from wheels, and ran `python make_figures.py` **end-to-end (exit 0)**. All Parseval/monotonicity/ordering checks PASS.
- **`fig2_error_curves.pdf` was genuinely stale** (rendered before the code fix): it showed "shaded = bootstrap 95% CI" and unsigned/mislabeled slopes (p = 0.86 / 2.92 / 0.25). **Regenerated → now correct**: signed `p̂ = −0.86 ± 0.03 / −2.92 ± 0.72 / −0.25 ± 0.04`, no CI band. fig1/fig3/fig4/fig5 were already clean and were regenerated identically.
- **`figA`/`figB`/`figD` were NOT regenerated**: their producing scripts (`codec.py`, `radius.py`, `planetary.py`) and `results/*.json|csv` are **not in this repo**, so `render_aux_figures()` skips them. They were **verified already clean** (no bootstrap/CI/unsigned-p text) and are unchanged.
- **HARD GATE — no headline number moved.** The freshly regenerated `results/numbers.tex` is **byte-identical** to the manuscript's `numbers.tex` for every pipeline-computed macro: slopes (−0.861/−2.924/−0.248 ± 0.033/0.724/0.037), thresholds (12.1/37.5/191.2; 2.5/3.4/5.9; 129.5/131.2/132.6), coefficient counts (49; 37,249; 17,956), α, compression ratio 760, geoid extremes, finite-band slope. The only 4 macros missing from the regenerated file (`\codecFloatOverFloor`, `\codecGapGreedy`, `\codecGapEntropy`, `\dipoleFracTwentyTwenty`) are aux-derived from data not in this repo; they are not figure-derived and are unchanged.

## Phase 4 — Harsh adversarial review

| # | What | Fix |
|---|------|-----|
| 4.1 | **Table 2 placement.** Its `[pos=t]` top-float lifted it *above* the "A. Spherical-harmonic resolution" heading and the sentence that introduces it. | Changed to `[pos=H]` (float package, already used for figures) so it now renders **right after the introducing sentence**, inside Appendix A. Verified visually. |
| 4.2 | **Three `% LONG-SENTENCE` markers.** | All three split at their marked semicolons (→ full stop + capital), meaning unchanged: Intro EGM2008/SNR sentence; Methods OLS-fit sentence; Limitations first-order-Bruns sentence. |
| 4.3 | **Cross-reference sweep.** | 0 `??` in the PDF; 0 undefined refs/cites. `tab:extended` survives only in a comment (flag F3); `eq:sstar` is defined-but-unreferenced (flag F4). Removed the redundant `\renewenvironment{figure}` [H]-hack (it double-emitted hyperref anchors) → `\restylefloat{figure}` + the `[H]` each figure already passes; **duplicate-destination warnings dropped 11 → 2**. The remaining 2 (`table.1`, `table.2`) come from v1.0's own `table` environment and are benign (tables render correctly, refs resolve). |
| 4.4 | **Numeric consistency sweep** (post-regeneration). | Verified and shown: `main.tex` is macro-driven (760/191.2/5.9/37,249/49/17,956/−0.861/−2.924/−0.248/11.3/1.59/1.23/93.8 all via `\newcommand`, cannot drift). Hard-coded "3.4" = 2.924/0.861 = 3.40 (3 spots). Highlights bullet "11.3× … 1.2×" and cover letter "37,000 / 49 / 760-fold / 3.4-times / 11 times / 1.2× / 1787 / 2190" all agree (rounded) with canonical. |
| 4.5 | **Word count under v1.0.** | 4,240 words (Intro–Conclusion + Appendix, excl. abstract/keywords/highlights/captions/tables/refs). Under 5,500. |
| 4.6 | **Overfull hbox.** | 1 remains: 117.08pt at line 199 = `\maketitle`, i.e. inside the CAS title-block machinery (same box as under v2.4). Page 2 (title) rendered and inspected — nothing overflows the margin; content is intact. Benign; class-internal, not fixable without editing the pristine class. |
| 4.7 | **Generative-AI disclosure.** | Re-checked wording vs the 3 AI-assisted passages (unchanged this pass) → accurate. **Uncommented** into the rendered PDF as `\section*{Declaration of generative AI…}`, placed directly before the references (renders on the last content page, before the reference list). |
| 4.8 | **Adversarial read.** | Flags F1–F4 above, surfaced for your judgment (not edited). |

## Phase 6 — Clean submission folder

Built `elsevier_submission_final/` (see `README_SUBMISSION.md`). `source/` was compiled in isolation (exit 0, 24 pp) to prove it is self-contained. `thumbnails/` is included because the CAS class draws the title-page email mark from `thumbnails/cas-email.jpeg`. Excluded: all build artifacts, the pipeline `.py` scripts, `results/`, `main_casc.tex` and the v2.4 class files, `theoretical_framework.tex`/`numbers.tex` (now merged), `references_phase2.bib` (now merged), `figures/schematic_standalone.tex` and `*.png`.

---

## Files changed this pass
- `cas-sc.cls`, `cas-common.sty`, `cas-model2-names.bst` — replaced with pristine v1.0.
- `main.tex` — NEW (merge of `main_casc.tex` + `numbers.tex` + `theoretical_framework.tex`); v1.0 adaptations (msg_term shim, `\address`, setspace/doublespacing, `[pos=…]`); Table 2 `[pos=H]`; 3 sentence splits; figure-hack → `\restylefloat`; AI disclosure uncommented.
- `references.bib` — merged (now 37 entries).
- `figures/fig1..fig5*.pdf` — regenerated (fig2 was stale, now correct).
- `cover_letter.tex` / `highlights.tex` — unchanged content (recompiled).
- Retired: `main_casc.tex`. Superseded (kept in repo, excluded from bundle): `numbers.tex`, `theoretical_framework.tex`, `references_phase2.bib`.
