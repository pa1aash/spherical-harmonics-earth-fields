# data/

This study does **not** vendor the raw model files. They are downloaded on first
run and cached by `pyshtools` under `~/.cache/pyshtools/`:

- **EGM2008** (gravity), ~250 MB, from ICGEM
- **IGRF-13** (magnetic main field), ~40 kB, from NOAA NCEI
- **NGDC-720 V3** (crustal magnetic, secondary), ~3 MB, from NOAA NCEI

Running `python make_figures.py` re-downloads anything missing. Per-run download
logs are written here but are git-ignored.
