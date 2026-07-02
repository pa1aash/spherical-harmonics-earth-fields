# README_SUBMISSION.md — Computers & Geosciences submission package

**Manuscript:** *A Reproducible Framework for the Compressibility of Truncated Spherical-harmonic Planetary Potential-field Models*
**Prepared:** 2026-07-02 · **Class:** Elsevier CAS single-column **v1.0 (2018/09/22)** — the CAGEO journal's own template · **Layout:** single-column, double-spaced.

---

## What to upload (folder `elsevier_submission_final/`)

| File | What it is | Portal item |
|------|------------|-------------|
| `manuscript.pdf` | Full compiled paper (24 pp, single-column, double-spaced, line-numbered; Highlights on p.1; regenerated figures; AI disclosure before the references). Only file Elsevier needs for an initial LaTeX submission. | Manuscript |
| `highlights.pdf` | The 5 Highlights as their own document. | Highlights |
| `cover_letter.pdf` | Cover letter (signature/date placeholder to complete by hand). | Cover letter |
| `source/` | Everything needed to rebuild (see below). Not required at initial submission; needed at revision. | (source, on request) |
| `FIXES_LOG.md` | Full change log for this pass — **read before submitting** (esp. the "STILL NEEDS YOU" table). | (your records) |
| `README_SUBMISSION.md` | This file. | (your records) |

### `source/` (self-contained; compiled in isolation to verify)
```
main.tex                     ← single consolidated manuscript
cas-sc.cls, cas-common.sty, cas-model2-names.bst   ← pristine CAGEO v1.0
references.bib               ← merged (37 entries)
thumbnails/                  ← required by the CAS class (title-page email mark)
figures/  fig1..fig5 .pdf, figA/figB/figD .pdf, schematic.tex
```
Rebuild: `pdflatex main → bibtex main → pdflatex main → pdflatex main`.
Iterate on the schematic alone via `figures/schematic.tex` (`\input` into `main.tex`).

---

## Submission checklist → where satisfied

| Requirement | Status | Where |
|-------------|--------|-------|
| **Cover letter** | ✅ | `cover_letter.pdf` |
| **Highlights** (≤ 85 chars each) | ✅ native v1.0 env | `highlights.pdf`; also p.1 of manuscript. Re-check the count against the portal's live limit on upload. |
| **Authorship statement (CRediT)** | ✅ | `\printcredits` after the Conclusion. Roles: Gang full; Bhandari & Anggun "Writing – Review & Editing" (**confirm — FIXES_LOG V1**). |
| **Single-column + double-spaced** | ✅ | `cas-sc` v1.0 + `\usepackage{setspace}\doublespacing` (v1.0 doesn't auto-apply it). |
| **References author-date** | ✅ | `cas-model2-names.bst` + `natbib[authoryear]`; 34 cited keys, 0 undefined. |
| **Code availability** | ✅ | "Data and Code Availability" section. Repo/DOI resolve (HTTP 200 / DOI 302); **confirm the `-data-release` repo is intended — FIXES_LOG V3**. |
| **Competing interests** | ✅ in text | "Declaration of competing interest". |
| **Generative-AI disclosure** | ✅ active | Rendered directly before the references (per your KEEP instruction). |
| **Word limit** (5,500) | ✅ | ≈ 4,240 words (body + appendix). |

---

## Before you submit
1. **Phase 5 checklist** (top of `FIXES_LOG.md`): confirm CRediT roles, affiliation cities, the repo/DOI, and read the AI-disclosure wording once.
2. **Adversarial flags** F1–F4 in `FIXES_LOG.md` (e.g. abstract "unifies"; the hard-coded "−3.65"): editorial judgment calls, left for you.
3. Complete the cover-letter date/signature placeholders.

## Key changes this pass (plain language)
- **Real CAGEO v1.0 template** swapped in (was the newer v2.4). Four v1.0 incompatibilities fixed natively (double-spacing, `\address`, table placement) or via a logged, class-preserving shim (a removed expl3 function).
- **One consolidated `main.tex`** (numbers + theory merged in; schematic kept separate) and **one `references.bib`** (verified: nothing dropped).
- **Figures regenerated** with the current pipeline. The error-curves figure was stale (old "bootstrap 95% CI" legend and unsigned slopes); it is now correct. **No headline number changed.** figA/figB/figD could not be regenerated here (their source scripts/data aren't in this repo) but were verified already-correct.
- **Adversarial review**: Table 2 moved to sit after its introducing sentence; 3 long sentences split; duplicate hyperref anchors cut 11 → 2; AI disclosure activated; numeric consistency and word count re-verified.
