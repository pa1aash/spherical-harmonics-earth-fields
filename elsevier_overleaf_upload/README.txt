ELSEVIER (cas-sc) SUBMISSION BUNDLE
Spectral Truncation of Earth's Gravity and Magnetic Fields
===========================================================

OVERLEAF: New Project -> Upload Project -> select elsevier_submission.zip.
Set the MAIN DOCUMENT to:  main_casc.tex
Compiler: pdfLaTeX. Compile order: pdflatex -> bibtex -> pdflatex -> pdflatex.

This folder is self-contained: it compiles with only the files listed below
(no external class/style/bst, no data files, no scripts).

CONTENTS
--------
  main_casc.tex            Manuscript (Elsevier cas-sc class, [review] = double spaced)
  theoretical_framework.tex  \input by main_casc.tex (Section: framework)
  numbers.tex              \input by main_casc.tex (auto-generated headline-number macros)
  references.bib           Primary bibliography
  references_phase2.bib    Framework / information-theory bibliography
  cas-sc.cls               Elsevier CAS single-column class
  cas-common.sty           Required by cas-sc.cls
  cas-model2-names.bst      Bibliography style (\bibliographystyle{cas-model2-names})
  highlights.tex           Research Highlights (also inline in main_casc.tex)
  cover_letter.tex         Cover letter (compile separately if needed)
  thumbnails/              Small icons used by cas-sc for the author email/URL marks
                           (cas-email.jpeg, cas-url.jpeg, etc.)
  figures/
    fig1_gravity_reconstructions.pdf
    fig2_error_curves.pdf
    fig3_power_spectra.pdf
    fig4_compression_pareto.pdf
    fig5_gravity_residual.pdf
    figA_codec_bits.pdf      Rate-distortion / codec bit-efficiency
    figB_radius.pdf          Downward-continuation compressibility
    figD_planetary.pdf       Planetary geoid decay curves (Earth/Moon/Mars)

NOTES
-----
  - main_casc.tex resolves figures via \graphicspath{{figures/}}.
  - The body matches the venue-neutral preprint (main.tex); the two differ only
    in document class and front-matter.
  - Figure captions contain [PALAASH: ...] gaps awaiting interpretive prose.
