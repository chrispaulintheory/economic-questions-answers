# Manifest · 001 · Demand and price

Created and last revised 2026-12-17, America/Denver. Revision 1. Research question “Does an increase in demand necessarily cause an increase in price?” Research and code prepared with Codex (GPT-6). No separate external audit or reasoning configuration recorded.

## Provenance

* Q&A base ff73458810030fe64d3a56fefb205a25df1f7fde on main, clean at start. Governing instructions AGENTS.md and prompts/001-demand-and-price.md, SHA-256 d76aa5090f96c2d99715196096fb4285b5a823125a5ab48902e1d9ea15014fbf for the prompt. Empty foundations and registers at intake. No prior 001 output. The prompt and permanent standards are unchanged.
* [Formal Economics](https://github.com/formal-economics/formal-economics/tree/0747db1a64949b3b1d744fa76eb46898fca7d518) at 0747db1a64949b3b1d744fa76eb46898fca7d518. Original checkout /Users/denisse/Documents/formal-economics remained read only. Its existing untracked 002-price-and-quantity-demanded directory remained separate. Built only in economic-questions-answers/.lake/001-source from git archive. Mathlib cache copied from /private/tmp/fe002-lean/upstream/.lake/packages. This machine's existing Lean binaries reside under /private/tmp/fe002-lean, which can be purged by the operating system.
* Lean 4.31.0 arm64 macOS, commit 68218e876d2a38b1985b8590fff244a83c321783. Mathlib v4.31.0 revision fabf563a7c95a166b8d7b6efca11c8b4dc9d911f. Lake uses the snapshot's lakefile.toml, lean-toolchain and lake-manifest.json. Python 3.15.3, Node 24.24.0, standard libraries, HTML/CSS/JS, local Chrome headless. Deterministic examples. No seeds or statistical simulation.
* [Source inventory](sources.md) covers T1–T3, Q1 and E1–E10. [Repository review](audits/repository-audit.md) identifies the ledger locations and source interpretations.

## Commands and results

From this directory after [isolated setup](README.md), the consolidated run was `sh verification/run.sh > verification/logs/replay.log 2>&1`. The saved [transcript](verification/logs/replay.log) includes the target names, build warnings, printed statements, 50 axiom reports and independent tests. The initial five-target build and two supplemental builds have separate transcripts. The first failed Lean attempt is historical, excluded from the verification claims. The replay completed successfully. Only standard Lean foundational axioms were found in the selected final declarations.

* `python3 verification/python/upstream.py ../../.lake/001-source` generated the index from 190 Lean files. This is a keyword search followed by manual selection.
* `python3 verification/python/check.py --emit` wrote 44 exact-reference cases converted to numbers for JavaScript. A three-tick finite search compared 19,683 pairs of clearing choices. `python3 verification/tests/extra.py` also checked 64 relational configurations meeting its premises.
* `node verification/tests/site.cjs` compared the 44 cases at absolute tolerance 1e−9, checked finite outputs over 31,934 available settings and sampled competing prices in E. The mathematical certificate for the global optimum is separate.
* `python3 verification/tests/browser.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"` exercised nine choices and resets with 64 chart and layout checks at each of 390 and 1230 pixels. A desktop preview was also inspected. Browser emulation does not cover every device.
* `python3 verification/python/archive.py` and `python3 verification/tests/validate.py --zip` package and check the sibling ZIP, local document links and final axiom reports. The replay build directory (about 3 GB logical size), browser profile and preview are ignored local test files, excluded from the archive.

## Scope and preservation

All requested deliverable categories are present. The seven requested audits are supplemented by the repository audit. Mathematical results outside the Lean scope are identified in the proof guide and report. The empirical review is targeted and based on published estimates, with partial access recorded per source. No raw-data replication, universal prevalence estimate, comprehensive macroeconomic investigation or independent peer review is claimed. Further tests and unresolved assumptions are listed in [open questions](unresolved-questions.md) and [dependencies](dependency-register.md).

This revision bundles the investigation, six updated cumulative indexes and the sibling ZIP in one Git commit. The archive is explicitly tracked despite the general ZIP ignore rule. The external knowledge indexes are pointers to the detailed registers contained here.

## Inventory

In the Q&A project outside this directory the updated files are knowledge/assumptions.md, counterexamples.md, definitions.md, empirical-findings.md, open-questions.md and theorems.md under that same knowledge directory. The portable archive is investigations/001-demand-and-price.zip. The following files comprise its single investigation directory.

* `001-demand-and-price.md`
* `README.md`
* `assumptions-register.md`
* `audits/conventional-formulation.md`
* `audits/economic-audit.md`
* `audits/empirical-audit.md`
* `audits/epistemic-audit.md`
* `audits/logical-audit.md`
* `audits/mathematical-audit.md`
* `audits/repository-audit.md`
* `audits/semantic-audit.md`
* `dependency-register.md`
* `executive-summary.md`
* `knowledge-register.md`
* `manifest.md`
* `research-plan.md`
* `sources.md`
* `unresolved-questions.md`
* `verification/lean/Price.lean`
* `verification/lean/README.md`
* `verification/lean/Upstream.lean`
* `verification/logs/browser.log`
* `verification/logs/build.log`
* `verification/logs/correspondence.log`
* `verification/logs/directives.txt`
* `verification/logs/first-pass.log`
* `verification/logs/lean.log`
* `verification/logs/python.log`
* `verification/logs/replay.log`
* `verification/logs/search.log`
* `verification/logs/technology.log`
* `verification/logs/upstream.log`
* `verification/logs/website.log`
* `verification/python/archive.py`
* `verification/python/check.py`
* `verification/python/upstream.py`
* `verification/run.sh`
* `verification/tests/browser.py`
* `verification/tests/examples.json`
* `verification/tests/extra.py`
* `verification/tests/site.cjs`
* `verification/tests/validate.py`
* `website/experiments.js`
* `website/index.html`
* `website/styles.css`
* `website/view.js`
