# diagnostics/

Read-only diagnostic scripts used to audit the study. **Not part of the
reproducible pipeline** and **excluded from published source snapshots** via
`.gitattributes` (`export-ignore`); they write nothing to `results/`.

- `audit_planetary_probe.py` — recomputes the per-degree power spectra and exact
  Parseval error curves for the Earth / Moon / Mars geoids from the cached
  pyshtools models, and reports whether the "Moon needs more coefficients than
  Earth despite a steeper slope" effect is a power-law artifact or a real
  level-vs-rate distinction. Used to verify `results/planetary_curves.csv`
  (which feeds Figure D).

  Run: `/opt/homebrew/Caskroom/miniforge/base/envs/shtrunc/bin/python diagnostics/audit_planetary_probe.py`
