# AUDIT REPORT — spherical-harmonic truncation paper (Seed 1A)

**Date:** 2026-06-07 **Auditor pass:** independent recomputation from raw
spherical-harmonic coefficients (script `audit.py`), not trusting saved outputs.
**Random seed:** 20240606 (fixed). **Verdict:** **No showstopper.** The core
result is sound and reproducible. One real citation error fixed; one documented
sensitivity flagged; the magnetic-vs-gravity comparison is fair but needed
honest framing (now added).

---

## How the audit was done

`audit.py` re-derives `eps(l_max)` three independent ways and compares them:

* **(R) Raw-coefficient Parseval** — degree variances built *by hand* from the
  raw Gauss/Stokes coefficients with explicit normalisation bookkeeping
  (B_r: `sigma_l^2 = (l+1)^2/(2l+1) * sum_m(g^2+h^2)`; geoid: `sum_m(dC^2+dS^2)`
  with the WGS84/GRS80 normal field removed). No grid, no round-trip.
* **(G) GLQ exact quadrature** on the analysed field (the primary method).
* **(S) Independent regular lat/lon grid with explicit sin(theta) weights** — a
  different quadrature — plus the deliberately **wrong unweighted RMS** to prove
  area weighting matters.

---

## Item-by-item findings

### 1. Inventory of code, data, and degrees — **VERIFIED**
| Field | Model (pyshtools built-in) | Native max degree | Used here (`l_ref`) |
|---|---|---|---|
| Gravity | **EGM2008** (`datasets.Earth.EGM2008`) | 2190 | **360** (geoid undulation `N`, m) |
| Magnetic main | **IGRF-13** (`datasets.Earth.IGRF_13`, 2020.0) | 13 | **13** (radial `B_r`, nT) |
| Magnetic crustal *(secondary)* | **NGDC-720 V3** (`datasets.Earth.NGDC_720_V3`) | 740 (starts at 16) | **133** (`B_r`, nT) |

Code: `config.py`, `shtrunc.py`, `figures.py`, `make_figures.py` (+ new
`audit.py`). The "crustal magnetic" piece **was** added beyond the original
two-field plan; it is kept and clearly labelled **secondary** (see item 3).

### 2. Independent recomputation of the key quantities
* **Area-weighted L² norm — VERIFIED.** GLQ (G) and the independent sin(theta)
  grid (S) agree to **4.2e-7** on the same field. The **unweighted** RMS differs
  by **0.074** in `eps` — i.e. forgetting the area weight is a real, large error,
  and it is *not* present here. The GLQ weights integrate the sphere to 4π to
  1e-14. **The most common bug is absent.**
* **Parseval cross-check — VERIFIED.** For the magnetic field the raw-coefficient
  Parseval prediction (R) matches the analysed field spectrum to **7.2e-13**
  (relative). For gravity, (G)==(S) and the pipeline's internal
  `eps_grid`==`eps_parseval` to ~1e-14. PASS.
* **Monotonicity — VERIFIED.** `eps(l_max)` is monotonically non-increasing for
  all three fields.
* **"Sub-1% just above l≈100" — FIXED (claim was FALSE).** Independently,
  gravity `eps(l=100) ≈ 0.024` (≈2.4%, not <1%). `eps` crosses **1% near
  l≈191**, 5% near l≈38, 10% near l≈12. The "sub-1% near 100" statement is
  refuted and must not appear in the paper. (Near l≈94 you reach ~2.5%.)

### 3. Magnetic-vs-gravity gap — **VERIFIED + reframed (was under-explained)**
The gap is **real, not an artefact**, but it was stated too bluntly. Honest
framing (now in `summary.txt`, README, and the draft):
* Each field's `eps` is measured against **its own** reference degree (gravity
  360, magnetic main field 13). The **decay exponent** (log–log slope) is the
  scale-free comparator.
* The **IGRF-13 main field decays fastest** (p̂≈−2.9) because it is a deep,
  core-dynamo, **dipole-dominated** signal that is intrinsically band-limited to
  `l≤13`. The **geoid is intermediate** (p̂≈−0.86). The **crustal magnetic field
  decays SLOWER than gravity** (p̂≈−0.25, nearly white).
* **Therefore "magnetic compresses better than gravity" is TRUE ONLY for the
  core/main field, and FALSE for the crustal field.** The two magnetic panels are
  different physical sources; this is now stated explicitly so the comparison is
  not apples-to-oranges. Choosing the *geoid* (the reddest gravity functional) is
  actually the most favourable case for gravity, and it still loses to the core
  field — which strengthens, rather than fakes, the contrast.

### 4. Storage / compression chart — **VERIFIED + FIXED**
* Compression definition confirmed: `N(l_max) = (l_max+1)^2`; compression ratio
  `= N/(l_ref+1)^2`. Correct.
* The Pareto axis was changed to **absolute coefficient count** `N` (shared,
  unambiguous storage cost) with the ratio defined in the caption — this avoids a
  misleading "fraction of own reference" reading.
* **Added the requested ε≈2.5% and ε≈15% markers** (now 15/10/5/2.5/1%), and the
  curve is sampled at ~48 degrees per field, so it renders as a **smooth line**,
  not a few markers. All five levels are tabulated in
  `results/thresholds.csv` (exact crossings).

### 5. Residual / geosignal-loss map — **VERIFIED + claim softened**
* Confirmed it is the residual `N_ref − N_(l_max=38)`, at the degree where
  `eps≈5%`. Correct.
* The "matches mountain ranges" reading was **overclaimed**. Rewritten: the lost
  short-wavelength power is organised along **tectonically active plate
  boundaries** (subduction zones/trenches — Andes, Indonesia, western Pacific —
  and active orogens such as the Himalaya), where short-wavelength geoid
  anomalies are largest because the masses are only **partially isostatically
  compensated**. Stated **qualitatively**; we do **not** claim a quantitative
  geoid–topography correlation (a topography model could not be fetched within
  the project's data-provenance rules, so no number is asserted).

### 6. References — **FIXED (one real error)**
`.bib` did not exist yet; the references embedded in the README were audited via
web search:
| Citation | Status | Note |
|---|---|---|
| EGM2008 — Pavlis et al. 2012, *JGR Solid Earth* 117, B04406, doi:10.1029/2011JB008916 | **VERIFIED** | real (2013 corrigendum exists) |
| **IGRF-13** — was "Thébault et al. 2015" | **FIXED → Alken et al. 2021**, *Earth Planets Space* 73, 49, doi:10.1186/s40623-020-01288-x | **Thébault 2015 is IGRF-12, the wrong generation.** Corrected in code + README |
| NGDC-720 — Maus 2010, *G³* 11, Q06015, doi:10.1029/2010GC003026 | **VERIFIED** | real |
| SHTools — Wieczorek & Meschede 2018, *G³* 19, 2574–2592, doi:10.1029/2018GC007529 | **VERIFIED** | real |

(The full, tagged `references.bib` is produced in the Phase-2 hand-off.)

### 7. Fixes applied & figures regenerated — **DONE**
Fixed seed 20240606. Citation corrected (Alken 2021). Pareto: absolute-N axis +
2.5%/15% markers + denser sampling. Fig 5 caption softened. Fair-comparison and
gravity-sensitivity notes added to `summary.txt`/README. `make_figures.py`
re-run: **ALL CHECKS PASSED**.

---

## CORRECTED HEADLINE NUMBERS (audited)

Decay exponent = directly-measured log–log slope of ε ± delete-one-degree jackknife SE (the earlier subsampling "bootstrap" was removed as statistically invalid — ε is the exact deterministic Parseval ratio). α = weighted spectral index (companion); the asymptotic p = (1−α)/2 reproduces the geoid slope, is an effective index for the 13-degree magnetic field, and does not apply to the near-white crustal spectrum (α < 1).

| Field | Decay exponent p̂ ± SE | spectral index α | ℓ@10% | ℓ@5% | ℓ@1% | coeffs @1% |
|---|---|---:|---:|---:|---:|---:|
| **Gravity** (EGM2008 geoid, ref 360) | **−0.861** ± 0.033 | 2.84 | 12.1 | 37.5 | **191.2** | ~37 249 |
| **Magnetic** (IGRF-13 B_r, ref 13) | **−2.924** ± 0.724 | 7.51 | 2.5 | 3.4 | **5.9** | 49 |
| *Crustal* (NGDC-720 B_r, ref 133, secondary) | *−0.248* ± 0.037 | −0.46 | 129.5 | 131.2 | 132.6 | ~17 956 |

**Decay behaviour:** magnetic main field steep → gravity intermediate → crustal
nearly flat. **Gravity needs ~hundreds of degrees / ~10⁴ coefficients for 1%;
the magnetic main field needs ~6 degrees / ~50 coefficients.** Qualitative result
robust to all modelling choices tested.

---

## STILL-UNCERTAIN / things for YOU to eyeball

1. **Gravity threshold sensitivity (documented, not a bug).** The geoid's
   low-degree power (esp. degree 2) depends on the reference-ellipsoid / tide-
   system treatment. With the standard pyshtools-geoid-vs-WGS84 choice the 1%
   threshold is **l≈191**; if degree 2 is dropped entirely it rises to **~219**;
   a hand GRS80 subtraction gives ~195. The exponent and the qualitative gap are
   robust. **Decide** whether the paper reports 191 with a sensitivity note (my
   recommendation, already drafted) or excludes degree 2.
2. **Fig 5 visual reading.** Please eyeball the residual map and confirm you're
   comfortable with the "active plate boundaries / partial isostatic
   compensation" wording (no quantitative topography correlation is claimed).
3. **Crustal (NGDC-720) curve.** It is *secondary* and its thresholds sit near
   `l_ref=133` (near-white spectrum truncated at a practical degree). Confirm you
   want it shown at all; if kept, its value is the *exponent contrast*, not its
   thresholds.
4. **`year=2020.0` IGRF epoch and `l_ref=360` for gravity** are defensible
   defaults; confirm they match what you want to state in the paper.
