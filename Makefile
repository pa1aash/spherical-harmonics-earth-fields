# One-command reproduction of the spherical-harmonic truncation study.
#
#   make            -> create venv, install pinned deps, run the full pipeline
#   make figures    -> run the pipeline (assumes deps already installed)
#   make clean      -> remove generated figures and results (keeps cached data)
#   make distclean  -> also remove the virtual environment

PYTHON ?= python3
VENV    = venv
BIN     = $(VENV)/bin

.PHONY: all figures clean distclean

all: $(VENV)/.installed figures

$(VENV)/.installed: requirements.txt
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -r requirements.txt
	touch $@

figures:
	$(BIN)/python make_figures.py

clean:
	rm -f figures/fig*.png figures/fig*.pdf figures/captions.md
	rm -f results/*.csv results/*.json results/*.txt

distclean: clean
	rm -rf $(VENV)
