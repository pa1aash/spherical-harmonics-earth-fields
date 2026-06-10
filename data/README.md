# data/

This study does **not** vendor the raw model files. They are downloaded on first
run and cached by `pyshtools` under `~/.cache/pyshtools/`:

- **EGM2008** (gravity), ~250 MB, from ICGEM. Loaded with `errors='calibrated'`,
  so the per-coefficient **calibrated commission errors** are available
  (`SHGravCoeffs.errors`) and are used as the gravity noise floor in the
  effective-bandlimit analysis (Component 1 / task 3.4). Pavlis, Holmes, Kenyon &
  Factor (2012), JGR Solid Earth 117, B04406, doi:10.1029/2011JB008916.
- **IGRF-13** (magnetic main field), ~40 kB, from NOAA NCEI. Time-variable
  1900–2025 (5-yr epochs; degrees 11–13 are zero before 2000); the secular
  variation is used as the magnetic noise proxy (3.4) and the epoch series feeds
  the temporal analysis (3.3). Alken et al. (2021), Earth Planets Space 73, 49.
- **NGDC-720 V3** (crustal magnetic, secondary), ~3 MB, from NOAA NCEI.

**Planetary gravity (task 3.1)** — accessors confirmed against the installed
pyshtools 4.14.1 (note: Mars `MRO120D` does **not** exist; GMM3 is used):

- **Moon GRGM1200B** (GRAIL), degree 1200, via `pyshtools.datasets.Moon.GRGM1200B`;
  selenoid relative to the `boule.Moon2015` sphere (R=1737151 m). Goossens et al.
  (2020), JGR Planets 125, e2019JE006086, doi:10.1029/2019JE006086. Ellipsoid:
  Wieczorek (2015), Treatise on Geophysics 2nd ed. 10.05.
- **Mars GMM3**, degree 120, via `pyshtools.datasets.Mars.GMM3`; areoid relative to
  the `boule.Mars2009` ellipsoid (a=3395428 m, f=0.005228). Genova et al. (2016),
  Icarus 272, 228–245, doi:10.1016/j.icarus.2016.02.050. Ellipsoid: Ardalan,
  Karimi & Grafarend (2009), Earth Moon Planets 106, 1–13,
  doi:10.1007/s11038-009-9342-7. (MRO120F, Konopliv et al. 2020, is the
  independent JPL Mars model, not used numerically here.)

Running `python make_figures.py` (Earth) / `python planetary.py` (Moon, Mars) /
`python functionals.py` re-downloads anything missing. Per-run download logs are
written here but are git-ignored.
