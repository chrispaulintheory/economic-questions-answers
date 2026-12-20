# Investigation 019 | publication working paper

## Deliverables

- manuscript.tex and manuscript.pdf — full anonymized LaTeX manuscript and compiled paper
- references.bib — author-year BibTeX library
- figures/ — two publication-quality vector PDFs
- tables/ — reproducible LaTeX tables derived from frozen outputs
- build_assets.py — regenerates figures and table fragments without modifying the investigation
- SOURCE-CHECKS.md — citation provenance and audit map
- SUBMISSION-AND-ASSESSMENT.md — journal requirements, AI policies, originality, known weaknesses and before-submission plan
- build.log — actual typesetting diagnostics

All files are within this publication directory. The original investigation, original log files and data are preserved. No commit, push or submission.

## Compile and regenerate

From this directory, with Python 3 (ReportLab 4.4.10 used here) and Tectonic 0.17.0:

    python3 build_assets.py
    tectonic --keep-logs manuscript.tex

The asset script reads the existing annual and spell tables and imports the original rational model for seven first-week cases only. It does not rerun the comprehensive model grid, forecasts, data collection or Lean checks. Other numerical summaries are taken from the archival reports. First-time Tectonic compilation may fetch TeX resource files. No data retrieval is necessary. Vector figures use distinct line styles for monochrome reproduction and have descriptive captions.

Full reproduction of research results is documented in [the original README](../README.md) and uses the existing ../verify.sh. It regenerates original derived files/logs, so run it on an isolated copy if preserving the archived delivery snapshot. Original dependency revisions and source endpoints are in [manifest](../manifest.md) and [vintage](../data/vintage.json). The manuscript alone introduces no additional substantive empirical estimates.
