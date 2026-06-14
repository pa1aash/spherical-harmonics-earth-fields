# AUDIT.md — Data-First Audit of Defensible Additions

**Scope:** Proposal only. No manuscript or `numbers.tex` edits made. Every claim below
cites its exact source (results file + column/number). Paper identity held fixed: a
reproducible framework for **information content / compression efficiency** of
spherical-harmonic potential fields. CORE = strengthens the rate-distortion / codec
bit-efficiency result; BREADTH = extends coverage.

Diagnostic helper written for this audit: `audit_planetary_probe.py` (read-only;
recomputes per-degree spectra + exact Parseval ε-curves for Earth/Moon/Mars from the
cached pyshtools models; writes nothing to `results/`).

---

## 1. Planetary numbers — RESOLVED

### 1a. The external draft's numbers are REAL, not fabricated

Direct from `results/planetary.csv` (columns `decay_slope`, `l_at_1pct`, `coeffs_at_1pct`, `lref`):

| Body | accessor | `lref` | `decay_slope` | `l_at_1pct` | `coeffs_at_1pct` |
|------|----------|-------|---------------|-------------|------------------|
| Earth (EGM2008) | Earth.EGM2008 | **360** | −0.86072 | 191.15 | **37,249** |
| Moon (GRGM1200B) | Moon.GRGM1200B | **360** | −0.96134 | 201.67 | **41,209** |
| Mars (GMM3) | Mars.GMM3 | **90** | −1.12875 | 59.84 | **3,721** |

The external draft's claim — *Moon ~41,209 > Earth 37,249, Mars ~3,721* — **matches
`planetary.csv` exactly**. CONFIRMED, not a fabricated number. My independent recompute
of the exact Parseval crossing reproduces them: Earth 191.25 → 37,249; Moon 201.82 →
41,209 (agree to interpolation precision).

**Yes — the Moon requires MORE coefficients than Earth to reach 1%** (41,209 vs 37,249),
crossing 1% at a higher degree (201.7 vs 191.2), on a *matched* `lref = 360` footing
(Earth and Moon share the same reference degree, so this comparison is fair).

### 1b. Is "more coefficients despite a steeper slope" a real effect or an artifact?

It is a **real, reproduced effect — but it is NOT a paradox, and NOT a tail artifact.**
The per-degree spectra (from `audit_planetary_probe.py`) settle it:

- **No heavy high-degree tail in the Moon.** Median ratio of actual σ_ℓ² to the fitted
  power law in the top band (300,360] is 0.66 for the Moon and 0.61 for Earth — both
  **below 1**, i.e. a mild *roll-off* near `lref` (Kaula-constrained), not an excess tail.
  Power above ℓ=300 is 0.0018% (Moon) / 0.0014% (Earth) of the total — negligible.
- **The Moon is actually a *cleaner* power law than Earth.** Extrapolating the fitted
  slope to the 1% level predicts the crossing at 202.5 for the Moon (exact: 201.8;
  deviation −0.7°) but only 181.6 for Earth (exact: 191.3; deviation +9.7°). So if either
  body's single slope "misses" structure, it is **Earth's**, not the Moon's.
- **The real mechanism is the curve *level* (intercept), not the local slope.** The
  Moon's normalized cumulative tail ε(L) = √(Σ_{ℓ>L}σ_ℓ² / Σσ_ℓ²) exceeds Earth's at
  **every** degree from 5 to 359 (max gap 9.6 pp at ℓ=10; at ℓ=190, Moon 1.11% vs Earth
  1.01%). The Moon's selenoid carries a larger *fraction* of its total geoid power at
  intermediate degrees. A steeper local mid-band slope starting from a higher level still
  crosses 1% later — the slope (a local rate) and the coefficient count (a level-dependent
  threshold) are simply different summaries of the curve.

**Bottom line for §1:** A planetary-*compressibility* statement is defensible as a DATA
FACT — "on a matched degree-360 footing, the Moon's selenoid is slightly less
compressible than Earth's geoid (≈11% more coefficients to reach 1%)." What is **not**
licensed: (i) framing it as a slope-vs-coefficient paradox; (ii) letting the slope
"explain" the coefficient count; (iii) any three-body coefficient comparison that puts
Mars on the same axis — **Mars uses `lref = 90`, a 4× lower ceiling**, so its 3,721 is not
commensurable with Earth/Moon's degree-360 counts (the decay slope is the only fair
cross-body comparator, as `planetary.py`/`summary.txt` already state). A
planetary-*morphology* story (why the Moon is rougher) is SPECULATION the spectral data
cannot isolate — see §3.

---

## 2. Headline-first gap analysis

**The core result has no figure.** The paper's information-theoretic headline — float32
storage sits ≈11× above the rate-distortion floor, reducible toward it by a water-fill
quantizer (`water_fill.json`, `codec_gap.json`) — lives **only in prose** (Discussion,
"Compression efficiency"). The five existing figures are: fig1 reconstructions, fig2 error
curves, fig3 power spectra, fig4 coefficient-count Pareto, fig5 residual map. **None shows
bits.** This is the single highest-value addition (Candidate A below).

**Core-claim integrity flag (must fix before any codec figure is drawn).** The
abstract and Discussion both state the quantizer "reduces this gap to **within a factor of
1.4**." `codec_gap.json` does not support 1.4 at the 1% operating point:

| Source quantity (geoid, ε=1%) | Value | Ratio to floor |
|---|---|---|
| `B_float32` | 1,191,968 bits | **11.26×** floor ✓ (matches "~11") |
| `B_real` (greedy quantizer) | 168,671 bits | **1.59×** floor (`eta_bits`=1.594) |
| `B_entropy` (entropy-coded) | 129,862 bits | **1.23×** floor |
| `B_WF` (RD floor) | 105,829 bits | 1.00× |

The achievable gap is **1.59× (greedy)** or **1.23× (entropy-coded)** — *neither is 1.4*.
The "~11×" float32 claim is solid; the "1.4" reduced-gap claim is not reproduced and must
be reconciled (state which codec, use its number) before a figure makes the true value
visible. (Not an addition — an existing-claim correction surfaced by the data-first scan.)

**Other on-core results currently text/table-only that a low-risk figure would help:**

- **Downward-continuation compressibility** (`radius_compressibility.csv`): as the IGRF
  main field is continued from the surface (a/r=1.0) to the CMB (a/r=1.83), `l_at_1pct`
  rises 49 → 196 coeffs and `decay_slope` flattens −2.92 → −0.43. Clean, monotone,
  on-core (compressibility vs depth). Candidate B.
- **Functional un-reddening** (`functionals.csv`): geoid `decay_slope` −0.898 → gravity
  disturbance −0.253 → anomaly −0.241 → radial gradient T_rr −0.076; `spectrum_alpha`
  crosses 2.96 → 0.98 → 0.93 → −0.97 (red → white → blue). Visualizes "compressibility
  tracks spectral redness." Candidate C (already in Table 2, so reinforcing not new).
- **Temporal IGRF** (`temporal_igrf.csv`): `coeffs_at_1pct` is **constant at 49** across
  all 26 epochs (1900–2025); `l_at_1pct` 5.6 → 5.9. Compression is temporally flat — a
  *null* result for the compression framing. Candidate E (drop / hedge only).

---

## 3. Ranked candidate menu (value × safety; CORE above BREADTH)

### CORE

**A. Rate-distortion / codec bit-efficiency figure** — *highest value*
- (a) Source: `codec_gap.json` (`B_float32`, `B_real`, `B_entropy`, `B_WF`, per field × 4 ε
  levels) + `water_fill.json` (RD floor `B_WF_bits`, `float32_over_floor_ratio`).
- (b) Total storage bits vs target ε for each field, with three curves — float32, achieved
  codec, and the water-fill RD floor — making the ≈11× gap and its closure visible.
- (c) **DATA FACT** (the bits are computed quantities).
- (d) Sharpest objection: *"Your text says 1.4× but the figure shows 1.6×."* — exactly the
  integrity flag in §2; the figure must use the number that matches `codec_gap.json`.
- (e) **SAFE TO ADD — conditional on fixing the 1.4 claim first.**
- (f) **CORE.**

**B. Downward-continuation compressibility figure**
- (a) Source: `radius_compressibility.csv` (`a_over_r`, `l_at_1pct`, `coeffs_at_1pct`,
  `decay_slope`).
- (b) `l_at_1pct` (and/or slope) vs a/r from Earth's surface to the CMB, showing the main
  field becomes markedly less compressible as it is continued toward its source depth.
- (c) **DATA FACT** for the curve; **SUPPORTED INTERPRETATION** for "downward continuation
  whitens the spectrum" (standard potential theory).
- (d) Sharpest objection: *"Continuing a degree-13 field to the CMB is an extrapolation of a
  band-limited model; the high-degree amplification acts on coefficients near the noise
  floor."* — true; caption must say this is the analytic continuation of the IGRF model,
  not a claim about the actual field at the CMB.
- (e) **SAFE TO ADD** (with that one-line caveat).
- (f) **CORE.**

**C. Functional un-reddening figure**
- (a) Source: `functionals.csv` (`decay_slope`, `spectrum_alpha` for geoid / disturbance /
  anomaly / T_rr).
- (b) Error-decay slope (or α) across the four functionals, showing the spectrum whitening
  from geoid (red) to gradient (blue) and compressibility degrading accordingly.
- (c) **DATA FACT** (slopes/α tabulated) + **SUPPORTED INTERPRETATION** (each derivative
  multiplies σ_ℓ² by ∼[(ℓ+1)/R]², the textbook whitening of differentiation).
- (d) Sharpest objection: *"This is already Table 2 — a figure adds little."* Fair; value is
  pedagogical reinforcement of the core "redness ⇒ compressibility" thesis, not new data.
- (e) **SAFE TO ADD** (modest value).
- (f) **CORE-adjacent / BREADTH.**

### BREADTH

**D. Planetary decay-curve figure (Earth / Moon / Mars)**
- (a) Source: `planetary.csv` + ε(L) curves recomputed by `audit_planetary_probe.py`.
- (b) The three geoid error curves on common log–log axes with fitted slopes and 1%
  crossings marked.
- (c) **DATA FACT** for the curves; the "Moon less compressible than Earth" reading is a
  **SUPPORTED INTERPRETATION** only on the matched `lref=360` footing; any geology-based
  *why* is **SPECULATION**.
- (d) Sharpest objection: *"Mars is referenced to degree 90, not 360 — plotting all three
  coefficient counts together is an apples-to-oranges comparison,"* plus *"GMM3>90 and
  GRGM1200B>600 are Kaula-constrained, so the high-degree tail is partly prior, not data."*
- (e) **ADD ONLY IF HEAVILY HEDGED** — must (i) compare only Earth↔Moon on coefficients,
  (ii) flag Mars's different `lref` and the Kaula-constrained bands, (iii) present slope as
  the cross-body comparator and avoid the slope-vs-count "paradox" framing (§1b).
- (f) **BREADTH.**

**E. Temporal IGRF epoch figure**
- (a) Source: `temporal_igrf.csv`.
- (b) `coeffs_at_1pct` / `l_at_1pct` vs epoch 1900–2025.
- (c) **DATA FACT** — and the fact is *no change* (49 coeffs throughout).
- (d) Sharpest objection: *"There is nothing to see — compressibility is flat; the declining
  `dipole_power_frac` is geomagnetic secular variation, not a compression result you can
  isolate."*
- (e) **DROP** (or, at most, one hedged sentence: "compressibility is temporally stable
  over 1900–2025"). Do **not** spend a figure on it.
- (f) **BREADTH.**

**F. Planetary residual / morphology map (Moon or Mars)**
- (a) Source: would require *new* residual-map computation (not in `results/`).
- (b) Spatial map of the discarded short-wavelength selenoid/areoid signal.
- (c) **SPECULATION** — any "discarded power sits over basin X / dichotomy Y" reading is a
  morphology causal claim the spectral framework cannot isolate.
- (d) Sharpest objection: *"This converts an information-theory paper into a comparative-
  planetology paper and asserts mechanism the data don't support."*
- (e) **DROP** (out of paper identity; violates the no-causal-claim constraint).
- (f) BREADTH (off-identity).

---

## 4. Literature check (SAFE / HEDGED candidates only)

Light-tier check. Used **only to verify/cite what the data already support** — not to
manufacture or upgrade claims. (Semantic Scholar API was rate-limited mid-session; DOIs
marked † are carried from the project's own model-provenance strings in
`shtrunc.py`/source providers and are high-confidence; those marked ‡ should be
DOI-verified before they enter `references.bib`.)

- **A (codec / RD floor):** Reverse water-filling for parallel Gaussian sources is textbook
  rate-distortion theory — **already cited** as `cover2006elements` (Cover & Thomas,
  *Elements of Information Theory*). No new citation needed; literature is *consistent*. The
  only issue is internal (the 1.4 vs 1.59 mismatch), not a literature conflict.

- **B (downward continuation whitens the spectrum):** Standard potential theory; the
  upward/downward-continuation operator scales degree ℓ by (a/r)^(ℓ+1), amplifying high
  degrees as r decreases. Citable to **Hofmann-Wellenhof & Moritz, *Physical Geodesy*
  (already in bib as `hofmann2006physical`)** and Blakely, *Potential Theory in Gravity and
  Magnetic Applications*, Cambridge Univ. Press, 1995‡. Literature *consistent*; no new
  dependency strictly required (Hofmann-Wellenhof already present).

- **C (differentiation whitens the gravity spectrum):** The geoid→disturbance→anomaly→T_rr
  reddening-to-whitening is the well-known effect of vertical differentiation on the
  degree-variance spectrum; covered by `hofmann2006physical` and `rexer2015spectral`
  (already in bib). Literature *consistent*; no new citation needed.

- **D (Moon less compressible / planetary spectral character) — needs NEW citations if used:**
  the repo's bib has **no** lunar/Mars gravity references. To support a hedged
  Earth↔Moon compressibility remark:
  - Moon model: **Goossens et al. (2020), GRGM1200B**, *J. Geophys. Res. Planets*,
    doi:10.1029/2019JE006086 †.
  - Lunar crust / uncompensated high-degree power: **Wieczorek et al. (2013), "The crust
    of the Moon as seen by GRAIL," *Science* 339:671, doi:10.1126/science.1231530 ‡** —
    supports that the lunar gravity field retains substantial high-degree (porosity/impact-
    related, weakly compensated) power. *Consistent* with the data (Moon's higher normalized
    mid-degree power, §1b).
  - Planetary spectra overview: **Wieczorek (2015), "Gravity and Topography of the
    Terrestrial Planets," *Treatise on Geophysics* 2nd ed., doi:10.1016/B978-0-444-53802-4.00169-X ‡.**
  - Mars model: **Genova et al. (2016), GMM3**, *Icarus* 272:228,
    doi:10.1016/j.icarus.2016.02.050 †.
  - **Flag:** nothing in the literature contradicts the *compressibility* fact, but the
    literature also warns that GMM3 (>deg 90) and GRGM1200B (>deg 600) are
    **Kaula-regularized** — reinforcing the §3-D hedge that high-degree behaviour is partly
    prior-driven, and that Mars's `lref=90` count must not be compared to degree-360 counts.

No candidate rated SAFE/HEDGED is *contradicted* by the literature. Candidate F is not
literature-checked (rated DROP on identity/causal-claim grounds, per the task rule).

---

## 5. Recommendation

**Honest minimal set that genuinely strengthens the paper:**

1. **Fix the codec claim, then add the RD/codec bit-efficiency figure (Candidate A).** This
   is the real win: the paper's information-theoretic headline currently has no
   visualization, and the "factor of 1.4" in the abstract/Discussion is **not** what
   `codec_gap.json` contains (1.59× greedy, 1.23× entropy-coded at 1%). Reconcile the number
   first, then draw float32 / codec / RD-floor across fields. CORE, high value, all data in
   hand.
2. **Add the downward-continuation compressibility figure (Candidate B).** Clean, monotone,
   on-core, data already in `radius_compressibility.csv`, one-line caveat covers the
   objection. CORE, low risk.

**Optional / only if space and appetite allow:**

3. Candidate C (functional un-reddening) — safe but largely duplicates Table 2; add only as
   pedagogy.
4. Candidate D (planetary decay curves) — admissible **only** with the heavy hedges in §3-D
   (Earth↔Moon coefficients only; Mars slope-only; Kaula-band caveat; no paradox framing).
   It is BREADTH, not CORE; it does not strengthen the rate-distortion result.

**Leave out, and why:**

- **Candidate E (temporal):** the compression metric is flat (49 coeffs at every epoch) —
  a figure would show a null. The dipole-fraction decline is secular variation, not a
  compression finding.
- **Candidate F (planetary morphology / residual maps):** off-identity (turns the paper into
  comparative planetology) and requires causal claims the spectral data cannot isolate.
- **The "Moon needs more coefficients despite a steeper slope" framing as a headline:** the
  effect is real but it is a level-vs-rate distinction, not a paradox; presenting it as
  surprising would be a self-inflicted reviewer target (§1b).

**If the honest answer were "one figure and little else," it would be Candidate A.** It is
not *quite* that minimal — Candidate B is an equally safe, genuinely on-core second figure —
but the temporal and morphology material should be left out rather than padded in, and the
planetary curves earn a place only behind a wall of hedges. The largest single act of
strengthening here is not an addition at all: it is correcting the unsupported "1.4"
codec-gap number so the paper's core claim matches its own data.
