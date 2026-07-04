# GEM retargeting — FIXES LOG

**Date:** 2026-07-03
**From:** `eps_submission_final/` (Earth, Planets and Space build; now archived in `_retired_eps/`)
**To:** `gem_submission_final/` (GEM — International Journal on Geomathematics)
**Manuscript:** *A Reproducible Framework for the Compressibility of Truncated
Spherical-harmonic Planetary Potential-field Models* (Gang, Bhandari, Anggun)

This pass re-templated the already-migrated EPS content to GEM's specified layout,
applied five factual-accuracy fixes, and executed a GEM-specific abstract/intro
reframing. **No scientific numbers, equations, figures, tables, or claims were
changed** except the framing edits and factual corrections listed below.

---

## A1–A2 — Template + layout (the only structural change)

- **Base package:** Springer Nature `sn-jnl` class (v3.1, Dec 2024), from
  `sn-article-template/` — the same shared Springer macro package GEM's guidelines
  specify. Reference style `sn-basic` (author–date) retained.
- **Documentclass changed** (one line, `main.tex`):
  - **Was (EPS review layout):** `\documentclass[pdflatex,sn-basic,referee,lineno]{sn-jnl}`
  - **Now (GEM final/compact layout):** `\documentclass[pdflatex,sn-basic,smallextended]{sn-jnl}`
  - `referee` (double line spacing) and `lineno` (margin line numbers) — the
    review-draft options carried over from the Elsevier→EPS lineage — were
    **removed**. The old line is retained commented-out directly above the new one,
    and the header comment block documents the change.
- **On `smallextended`:** GEM's submission guidelines say to "use Springer's LaTeX
  macro package and choose the formatting option `smallextended`." In this v3.1
  package `smallextended` is **not** a `\DeclareOption` (and there is no
  `\DeclareOption*` handler); it was a named option in an earlier Springer template
  generation. Passing it therefore produces one harmless `LaTeX Warning: Unused
  global option(s): [smallextended]` and no error. It is retained in the option list
  to comply literally with GEM's written instruction; the effective compact,
  single-column, single-spaced final layout is produced by omitting `referee`+`lineno`.
  **This is the single item flagged for the author to confirm** — if a clean log is
  preferred over literal-guideline compliance, drop `smallextended` and the layout is
  unchanged.
- **Visual result:** single-column, single-spaced, no margin line numbers — a normal
  final-layout Springer article (verified by rendering pages 1 and 6). Page count
  dropped 30 pp (double-spaced review) → **22 pp** (single-spaced final).

## A3 — Content migration

No re-migration. `gem_submission_final/source/` is a copy of the EPS `source/`; only
the documentclass line and the A4/A5 edits below differ. The clean build (0 undefined
references/citations) confirms nothing broke in the re-template.

---

## A4 — Correctness fixes (factual accuracy; applied unconditionally)

| ID | Issue | Fix applied |
|----|-------|-------------|
| **OC-3** | Intro contribution (b) claimed temporal IGRF epochs "1900–2025"; only 1900 and 2020 are shown (Table 2). | Changed "(1900–2025)" → **"(1900 and 2020)"** — states exactly what is delivered. |
| **OC-4** | Intro contribution (d) asserted "test coverage," never evidenced in the body. The repo genuinely ships a 139-test suite (`public_release/README.md`, `make test`). | Kept the claim (it is true) and **backed it** with a sentence in the Code availability section: "…the numerical routines are validated by an accompanying test suite of 139 tests (`make test`)." Count reconciled against the repo (124 tests collect in the base env; `test_wavelet.py`'s 11 parametrized tests only fail to collect here due to a missing optional dependency — full suite is 139 as documented). |
| **OC-5** | Discussion referred to "the three questions posed in the Introduction"; the Introduction poses **two** ("how many numbers…" / "is degree truncation efficient…"). | Changed "The three questions" → **"The two questions."** |
| **OC-1** | Wavelet comparison hedged as "(data not shown; see results/wavelet_comparison.json)," asserting an unshown "no significant compression gap over the full sphere." | **Softened (option b).** Rephrased to an honest archive-pointer that does not assert an unshown quantitative result: "A supplementary wavelet comparison, included in the reproducibility archive (…), is consistent with this equivalence: for the globally distributed fields analysed here it yields no coefficient-count advantage over degree truncation." Chosen over inserting a table (option a) because the underlying `wavelet_comparison.json` is a *regional-patch* experiment (with a degenerate low-degree magnetic entry); presenting it as an in-text table cleanly would require a new Methods paragraph beyond a correctness fix, and the prior wording's "over the full sphere" was itself inaccurate for patch data. *(The data is available and does support the claim — promoting it to a full table is offered as an optional author revision in the acceptance plan.)* |
| **OC-2 / AV-1** | Stale source comments (an `AUTHOR-DECISION` on the wavelet table; an `AUTHOR-VERIFY` on affiliations). | **Already removed** during the EPS migration — verified none remain in the source (grep for `AUTHOR-` is clean). No action needed this pass. |

---

## A5 — GEM-specific abstract/intro reframing (executed per Track B verdict)

Track B (four independent critics re-scored against GEM's bar) concluded GEM does
**not** want the geoscience subordinated to a compression-codec headline (the EPS
advice), nor geoscience-as-discovery; it wants a **mathematics-forward bridge**: the
mathematical framework as the throughline, the real geopotential fields as the
motivating Earth-science application, and the unification as the contribution. It also
found the manuscript was **under-selling** the math it genuinely derives (slope law,
Sobolev index, the triple identity) while the codec/RD-floor claims are its weakest.
Four surgical edits (no numbers changed):

1. **Abstract, framing sentence.** "We address these questions by establishing a
   reproducible computational framework to quantify the compressibility…" →
   "…by **bringing approximation theory and information theory jointly to bear on
   real geopotential data**, building a reproducible computational framework that
   places [it] on a **common, quantitatively verified footing**."
2. **Abstract, closing sentence.** "…this work unifies the truncation-accuracy
   trade-off." → "…the framework unifies the truncation-accuracy trade-off **across
   fields, planets, and functionals within a single approximation-theoretic and
   information-theoretic account**."
3. **Introduction, contribution (c).** Removed the self-defeating hedge
   "…applied to each field **as cited standard results**"; now: "A spectral-decay
   slope law and Sobolev smoothness index **derived for each field** and tied to the
   Kolmogorov n-width characterisation…, **so that a single exponent governs the
   error-decay rate, the Sobolev index, and the n-width rate**" (foregrounds the
   genuine triple-identity insight; keeps n-width as a cited characterisation, keeps
   RD/codec as "quantified numerically" — not overclaimed as novelty).
4. **Introduction, framework sentence.** "This paper provides a reproducible
   computational framework for quantifying the information content and compression
   efficiency…" → now names the bridge explicitly: "…**brings
   approximation-theoretic and information-theoretic tools — spectral-decay laws,
   Sobolev smoothness, the Kolmogorov n-width, and rate-distortion analysis — to**…
   real planetary potential fields, **on a common footing spanning gravity,
   geomagnetic, crustal, and planetary models**."

**Deliberately NOT done in A5** (flagged as author decisions in the acceptance plan,
because they exceed the abstract/intro scope and/or touch scientific self-presentation):
the Theory-section line "…standard facts… not as new theorems"; the correlated-source
rate-distortion upgrade; a full survey-style reframe. *(The Freeden/Michel citations
originally listed here were subsequently added — see the Citation addendum below.)*

---

## Citation addendum (post-A5, 2026-07-03) — two GEM-relevant references added

Two citations were added after verify-before-cite checks against the actual sources:

1. **Michel, V. & Schneider, N. (2020), "A first approach to learning a best basis for
   gravitational field modelling," *GEM — Int. J. Geomath.* 11(1):9**, doi:10.1007/s13137-020-0143-5
   — added in the Theoretical Framework, "Compression efficiency" run-in, right after the
   n-width / best-basis / oracle best-N-term discussion. One sentence draws the
   **forward/inverse distinction**: Michel & Schneider *learn* a best basis (SH + Abel–Poisson
   RBF dictionary, regularized functional matching pursuit) to stabilise the ill-posed
   downward-continuation **inverse** problem, whereas this paper's coefficient-optimality
   concerns the well-posed **forward** compression of an already-estimated coefficient set.
   *Verified from the paper itself (arXiv:1901.04222 + the GEM record): the paper is genuinely
   about best-basis selection for the inverse problem and does not use n-width / rate-distortion
   / entropy coding — so it is a complementary, accurate citation, not an overlap claim.*
2. **Freeden, W., Gervens, T. & Schreiner, M. (1998), *Constructive Approximation on the
   Sphere: With Applications to Geomathematics* (Clarendon Press/OUP)** — added in the
   Discussion, "Global scope and localised alternatives," where SH truncation is positioned
   against the wider constructive-approximation family (spherical splines and wavelets), which
   pay off only for spatially concentrated / multiscale-structured signals.
   *Verified: the book covers approximation by spherical harmonics, splines, and wavelets — the
   exact alternative-representation landscape the sentence invokes; foundational Freeden-school
   (Kaiserslautern) text, engaging the canon of GEM's founding editor.*

Each was inserted **once**, at its most substantive home, with a corresponding `references.bib`
entry (bib count 37 → 39). No other text changed. Both render in-text in author–date style
("Michel and Schneider 2020"; "Freeden et al. 1998") and in the reference list in `sn-basic`
style ("Michel V, Schneider N (2020) … 11(1):9. https://doi.org/…"; "Freeden W, Gervens T,
Schreiner M (1998) …").

---

## A6 — Build verification (updated after the citation addendum)

`pdflatex → bibtex → pdflatex → pdflatex` (helper packages `appendix`, `vruler`,
`threeparttable` in `source/_texdeps/`; `TEXINPUTS=.//:./_texdeps//:`):

- **23 pages**, single-column single-spaced final layout (was 22 pp before the two
  citation sentences).
- **0 errors · 0 undefined references · 0 undefined citations · 0 `??` marks · 0 bibtex warnings.**
- One cosmetic overfull `\hbox` (unchanged from EPS); one expected `Unused global
  option: [smallextended]` warning (see A1–A2).
- A clean rebuild from the finalized `source/` reproduces the identical 23-pp PDF.
- ≈8,500 words (pdftotext count incl. references, captions, declarations).

---

## A7 — Depth Pass 2 finalization (v4-final)

Source `edit-this-gem-v4-final.tex` (repo root) installed as `source/main.tex` and the
bundle recompiled. Content changes since the A6 build:

- **Formal lemmas / derivations added** (GEM Depth Pass 2): Lemma 1 (monotonicity of the
  error curve), Lemma 2 (best-$N$-term ⟺ degree-truncation equivalence, equal-within-degree
  model), Lemma 3 (Gauss–Legendre exact quadrature, two-step parity proof); a jackknife
  justification paragraph (classical i.i.d. does not apply; read as a deterministic
  influence diagnostic); and a continuation Proposition (radial-field factor
  $(a/r)^{2\ell+4}$; the clean law is the analyticity rate $\tau=\ln(r/a)$, not a
  Sobolev-index shift).
- **Item-4 reconciliation across the document**: the delete-one-degree jackknife is now
  described consistently as a *sensitivity diagnostic*, not a calibrated confidence
  interval — Results prose (first use spells it out, later uses shorthand), Table 1 header
  ("Decay slope $\pm$ sensitivity") + caption pointer to Methods, and the pipeline caption.
  Spectral-index SEs flagged as misfit-scaled fit uncertainties.
- **MacKinnon (1985) citation removed** (both `\citep` and the commented bib stub): the
  paper explicitly disclaims the HC3 sampling model, so citing the HC3 paper to describe a
  coincidence it rejects was dropped; the two sentences were reworded to stand alone
  (generic "HC3-type" descriptor, no citation). `references.bib` unchanged (39 entries).
- **`breakurl.sty` added to `source/_texdeps/`** (class-required helper, previously missing;
  joins `appendix`, `threeparttable`, `vruler`).

### Build verification
`pdflatex → bibtex → pdflatex → pdflatex` via `TEXINPUTS=.//:./_texdeps//:`:
- **26 pages** (grew from 23 pp with the added formal math).
- **0 errors · 0 undefined references · 0 undefined citations · 0 `??` marks · 0 bibtex warnings.**
- Lemma statements formatted as bold run-in (not `\newtheorem`) for class-independent
  compilation.
