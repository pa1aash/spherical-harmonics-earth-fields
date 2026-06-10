# Phase 2 — Theoretical Framework: verification record

**Status:** PASS · **Date:** 2026-06-10 · **Scope:** ROADMAP 2.1–2.6 (cited framework, not "ours")

The derivations are the author's; this record documents their *independent verification*
(math-olympiad referees) and *numerical corroboration* (`phase2_framework_check.py`).
The framework is encoded as **cited standard results** used to explain the empirical
truncation behaviour — never as a named "Proposition (ours)."

---

## 1. Math verification (four independent adversarial referees, math-olympiad)

| Derivation | Verdict | Decisive checks (no errors found) |
|---|---|---|
| **2.1 slope law** `p=(1−α)/2`, `α=1−2p` | CORRECT (minor gaps) | Parseval `ε²=T(L)/S` exact; Euler–Maclaurin sign/coeff correct (`B₂=1/6 ⇒ −1/12 g'`, both corrections positive); leading-term dominance `1−α>−α`; `α>1` necessary **and** sufficient; `α=1` knife-edge (1/(α−1) pole, log tail) correctly excluded |
| **2.2 Sobolev** `s*=(α−1)/2=−p` | CORRECT (minor gaps) | `(1+ℓ(ℓ+1))^s ~ ℓ^{2s}` (exponent **2s**, not s); `Σ ℓ^{2s−α}` converges iff `s<(α−1)/2`; embedding `H^s↪C^k` for `s>k+d/2` with **d/2=1** ⇒ `s>k+1` (dimension factor correct) |
| **2.3 n-width** `d_n~n^{−s/2}`, `η_coeff=1` | CORRECT (minor gaps) | rate `n^{−s/d}=n^{−s/2}` confirmed via Weyl law + ellipsoid-width theorem (two-sided, not just upper); achievability `‖f−S_Lf‖~L^{−s}=n^{−s/2}` tight (worst case: power at degree L+1); Cramér–Rao correctly identified as the *wrong* object (estimator variance ≠ approximation rate) |
| **Cross-consistency skeptic** | CONSISTENT-WITH-CAVEATS | master identity `s*=−p=(α−1)/2` holds (re-derived, no sign slip); exponent chain `L^{(1−α)/2}=L^{−s*}` exact; **one** convention `σ²_ℓ=Σ_m c²_ℓm` flows through all three steps (no silent switch); off-asymptotic scoping is honest (excluded fields *violate the hypothesis*, law "does not apply" ≠ "is wrong") |

**No mathematical errors were found.** The "minor gaps" are referee-grade caveats to state
explicitly (now folded into the writeup):
- Declare the per-degree convention `σ²_ℓ = Σ_m c²_ℓm`; α is convention-dependent (a `(2ℓ+1)`
  per-coefficient normalisation, or the Lowes–Mauersberger `(ℓ+1)` factor, shifts α by 1).
- The slope law is the **large-L asymptotic** log–log slope; a finite-window fitted `p` is a
  tail-weighted slope, so a ~4% gap to the spectral α is consistency, not contradiction.
- `f ∈ H^s` for **all s < s\*** (open); `s\*` is a supremum, not attained. Embedding is strict.
- n-width optimality is **rate/order** optimal (not constant-sharp) and worst-case over the
  **isotropic** ball; localised/anisotropic signals can beat it (handled separately).

**Strongest hostile objection** (skeptic): the `s<s*` (open membership) vs `s=s*` (rate evaluated
at the boundary) tension — **not fatal**, needs one sentence ("ε ~ L^{−s*} is the limiting rate,
with f ∈ H^s for all s<s*; we never claim f ∈ H^{s*}"). Folded in.

---

## 2. Numerical corroboration (`phase2_framework_check.py`, mpmath dps=50)

**(A) Euler–Maclaurin tail at L=100 (N=101), vs exact Hurwitz-ζ tail `Σ_{ℓ>100} ℓ^{−α}`:**

| α | leading-order rel.err | int+½g(N) rel.err | EM +2 corr. rel.err |
|---|---|---|---|
| 2.84 (geoid) | 9.2e−3 | 4.2e−5 | **1.2e−13** |
| 3.0 (Kaula) | 1.0e−2 | 4.9e−5 | **1.6e−13** |
| 7.51 (main) | 3.3e−2 | 3.9e−4 | **1.4e−11** |

EM series reproduces the exact tail to **< 1e-9** at L=100. ✓

**(B)/(C) spectrum-fit α vs slope-implied α = 1−2p, and s\* per field:**

| Field | p (measured) | α=1−2p | α (spectrum) | rel. gap | s* (−p) | s* ((α−1)/2) | regime |
|---|---|---|---|---|---|---|---|
| Geoid (EGM2008) | −0.861 | **2.721** | **2.839** | **4.14%** | 0.861 | 0.919 | **in-regime** (report s*≈0.9) |
| Main field (IGRF-13) | −2.924 | 6.848 | 7.509 | 8.80% | 2.924 | 3.254 | **off-asymptotic** (effective index only) |
| Crustal (NGDC-720) | −0.248 | 1.495 | −0.455 | 429% | — | — | **outside framework** (no α, no s*) |

- Geoid α agree to **4.14% < 5%** ⇒ approximate power law, slope law holds. ✓
- Main/crustal α **diverge** and are flagged off-asymptotic / outside; framework **not force-fit**. ✓

**(2.5) finite-band caveat:** a pure `σ²_ℓ=ℓ^{−6.85}` over ℓ=1..13 gives an ε-curve OLS slope of
**−2.561** (and `ℓ^{−7.51}` gives −2.816), **not** the measured −2.924 — the 13-degree,
~97%-dipole band breaks the asymptotic relation; −2.924 is a dipole-dominated summary statistic.
(ROADMAP 2.5 predicted ≈−2.56; reproduced.) ✓

**Numeric gate:** EM<1e-9 PASS · geoid in-regime PASS · main flagged off-asymptotic PASS ·
crustal flagged outside PASS ⇒ **PASS**.

---

## 3. Per-field framework values (canonical, for STATE.md / paper)

| Field | α used | s* | framework status |
|---|---|---|---|
| Geoid | 2.84 (spectrum) / 2.72 (slope) | ≈ 0.9 | **in-regime** — slope law + Sobolev + n-width apply |
| Magnetic main | 7.51 (spectrum) / 6.85 (slope) | ≈ 2.9 (−p) / 3.25 (spec) | **off-asymptotic** — effective index only (2.5) |
| Crustal | none (fit α=−0.455 <1) | none | **outside** — report measured slope −0.248 only; never write α=0.25 (2.6) |
