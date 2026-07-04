# GEM full revision pass — REVISION LOG

**Date:** 2026-07-04
**Bundle:** `gem_submission_final/` (GEM — International Journal on Geomathematics)
**Manuscript:** *A Reproducible Framework for the Compressibility of Truncated
Spherical-harmonic Planetary Potential-field Models* (Gang, Bhandari, Anggun)
**Prior version preserved at:** `versions/pre-full-revision-2026-07-04/main.tex`

Single consolidated revision pass: reframe (lead with the unification result), new
agent-verified mathematics, rigor fixes, sanctioned trims, and a document-wide
math-density pass. **No headline number was changed** — every `\newcommand` number
macro is byte-identical to the pre-revision source (verified by diff).

---

## Step 0 — Baseline
- Authoritative file `source/main.tex` confirmed; theorem environments already present
  (`amsthm`, `\newtheorem{lemma}`/`{proposition}`, `\begin{proof}` blocks).
- Restored the dropped Methods footnote (fixed integer 20240606 / removed grid-cell
  bootstrap provenance).
- Abstract had reverted to a geophysics-first opening → revised to lead with the
  math-shaped unification claim (A1).

## Step 1 — Math-density pass (document-wide)
- All new content (B1–B4, C1) written in step-per-line display form from the start.
- Pre-existing crammed derivations converted to display: the Sobolev summability chain
  and the Sobolev embedding condition (Theory §2).

## Step 2 — Front matter (Part A)
- A1: abstract now leads with "a single measured exponent simultaneously fixes … the
  truncation-error decay rate, the Sobolev smoothness index, and the Kolmogorov
  n-width rate."
- A2: added "What is and is not new" paragraph at the end of the Introduction,
  referencing `Proposition~\ref{prop:unification}`.
- A3: GRACE/GOCE background compressed ~15→~5 lines; EGM2008/SNR-1787 ceiling fact and
  all citations retained.
- A4: two verified GEM citations added — Michel & Telschow (2014, GEM 5:195–224) for
  localized multiscale dictionaries; Schneider, Michel & Sneeuw (2024, GEM 16(1):2)
  for LRFMP downward continuation. Existing Michel & Schneider (2020) confirmed a real,
  exact-fit citation (unchanged).

## Step 3 — New mathematics (Part B) — NEW; agent-verified
- **B1** Proposition `prop:unification`: `p = -s_* = w = (1-α)/2` (α>1).
- **B2** Corollary `cor:storage`: `ε(N) ~ K' N^{-s_*/2}`, storage-axis slope = half the
  degree-axis slope; backbone for Fig. `fig:pareto`.
- **B3** Explicit Euler–Maclaurin remainder `eq:emremainder`:
  `|ρ_α(N)| ≤ (α/6) N^{-α-1}` (replaces the unbounded `O(N^{-α-1})`).
- **B4** Rate–distortion inequality `R_Σ(D) ≤ B_WF` derived at high rate via Hadamard
  `det Σ ≤ Π Σ_ii`, extended to all D by marginal-coding feasibility and to non-Gaussian
  coefficients by the Gaussian-worst-case bound (Cover & Thomas 2006).
- **B5** Boundary respected: no Besov / anisotropic generalization added.
- Verified by `hyperresearch-depth-critic` (all five CONFIRMED correct, independently
  re-derived + numerically checked) and `hyperresearch-dialectic-critic` (math confirmed;
  framing/consistency concerns applied — see below).

## Step 4 — Rigor fixes (Part C)
- C1: `prop:continuation` — closed the upward gap (`ℓ^k σ_ℓ²(r) → 0` for all k, explicit)
  and the downward gap (divergence shown directly via term/ratio test, Freeden kept as
  supporting context); relabeled `[Argument]` → `Proof` only after both gaps closed.
- C2–C4: Lemmas 1–3 unchanged. C5: no classical result reproved. C6: jackknife/R²/
  threshold diagnostics left as hedged (not pseudo-proofs).

## Dialectic-critic fixes (framing/consistency; no number changed)
- B1: replaced the illegitimate "evaluate at s=s_*" substitution (norm diverges at the
  supremum) with a boundary-rate derivation from the slope law.
- B3: clarified the `<10⁻⁹` check is EM-vs-exact-sum of the idealized power law
  (summation-formula check), not a model-to-data fit.
- B4: fixed an internal contradiction — the scalar (correlation-blind) entropy coder's
  dip below `B_WF` is now attributed to marginal non-Gaussianity, not correlation
  (correlation reserved for a vector code); all-D inequality leans on feasibility.
- C1: stated the source-free (harmonic-shell) hypothesis; softened "wrong invariant"
  to "the asymptotic index saturates."
- Conclusion: qualified the three-way identity to α>1 and marked the near-white crustal
  field as ranked by decay slope alone, outside the identity.

## Step 5 — Trims (Part D)
- D1: jackknife caveat consolidated — full form once in Methods §3; Results prose → 
  "(jackknife sensitivity; see §3)"; Table 1 caption kept its short-but-real clause
  (deliberate exception).
- D2: "Physical scales" trimmed to 2 sentences (kept the depth→compressibility link).
- D3: 37,249-vs-49/760× restatements de-duplicated — Table 1 is canonical; Figs
  `fig:spectra`/`fig:eps`/`fig:pareto` captions now describe what's plotted and point
  to Table 1.
- D4: "Recommendations" paragraph cut. D5: "Key findings"+"Interpretation" merged into
  one paragraph. D6: Methods §3, Theory §2, Limitations, Table 2, and the
  multi-field/multi-planet comparisons kept full-length.

## Step 6 — Structural (Part E)
- E1: Introduction references `Proposition~\ref{prop:unification}`.
- E2: every Proposition/Lemma/Corollary has a labeled `Proof` (Lemma 3 keeps the honest
  "(standard)" tag).
- E4: cover letter updated — explicit GEM scope bullets, 139-test suite + Zenodo already
  present, and a verified suggested-reviewers paragraph (Simons / Michel / Sneeuw).

## Compile / length
- `pdflatex → bibtex → pdflatex → pdflatex`: 0 errors, 0 undefined refs/citations, 0 `??`.
- Length: 26 pp (baseline) → 29 pp. New math (4 formal results + explicit derivations)
  and the mandated display-math pass add vertical space; the five sanctioned trims
  offset ~1.5 pp. Math density per page is materially higher.
