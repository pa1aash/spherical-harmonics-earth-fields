# One-command reproduction of the spherical-harmonic truncation study.
#
#   make            -> create venv, install pinned deps, run the full pipeline
#   make figures    -> run the pipeline (assumes deps already installed)
#   make clean      -> remove generated figures and results (keeps cached data)
#   make distclean  -> also remove the virtual environment

PYTHON ?= python
VENV    = venv
BIN     = $(VENV)/bin

.PHONY: all figures clean distclean test audit pdf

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

test:
	$(PYTHON) -m pytest tests/ -v

audit:
	$(PYTHON) audit.py

pdf:
	(cd geoid/geoid_paper_arxiv_overleaf && \
	 PATH=/Library/TeX/texbin:$$PATH pdflatex main.tex && \
	 PATH=/Library/TeX/texbin:$$PATH bibtex main && \
	 PATH=/Library/TeX/texbin:$$PATH pdflatex main.tex && \
	 PATH=/Library/TeX/texbin:$$PATH pdflatex main.tex) && \
	cp geoid/geoid_paper_arxiv_overleaf/main.pdf geoid/paper_draft.pdf
