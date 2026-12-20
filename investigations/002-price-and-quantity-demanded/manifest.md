# Manifest · 002.1

**Question** Does an increase in price necessarily reduce quantity demanded? Created and revised 17 December 2026, Denver. Codex, GPT-6. No reasoning configuration recorded.

Original project prompt prompts/002-price-and-quantity-demanded.md, SHA-256 2b3055070f5ada459021c9b5de6762b88eccc30c76be93d05b616be941de935b. Research repository economic-questions-answers main at 30ee74f3a903e2415be3022922f12cf135392238. The prior investigation and prompt are unchanged from add49be616f46c716d7246e8ead815e23a7841f9. This rerun uses the hyphenated formal-economics checkout at 0747db1a64949b3b1d744fa76eb46898fca7d518 read-only. Independent investigation content is outside the archived formal source.

Lean 4.31.0 arm64 macOS commit 68218e876d2a38b1985b8590fff244a83c321783. Mathlib v4.31.0 at fabf563a7c95a166b8d7b6efca11c8b4dc9d911f. Python 3.15.3, Node 24.24.0, standard libraries, headless Chrome. No external site service. [Commands](README.md) and [actual replay](verification/logs/replay.log) include the isolated Lake environment and scripts. Absolute temporary paths in original logs need not exist after extraction.

## Verification

* Source search, 52 direct inventory imports, 224 printed dependencies, 218 with standard or no axioms, six open. The [inventory log](verification/logs/inventory.log) includes upstream warnings. No dependency on the six open items is used as a proof.
* 26 local theorems, four separate upstream checks and 21 checks from Investigation 001 passed. A failed draft from the earlier 002 is preserved in rejected-strictness.log for the equality condition. It was superseded. The historical log uses a repository-relative path in place of the local home directory. The authoritative rerun used the portable shell script.
* Exact linear optimization and budget checks including 147 slider settings, numerical smooth checks, 2,418 site comparisons including 1,960 revealed-choice cases, 98 layout checks per viewport at 390 and 1230 pixels. The browser report records the command and captured success lines. Screen checks are distinct from numeric tests. Some worked examples use direct formula comparisons rather than independent optimization.
* [Source list](sources.md), [assumptions](assumptions-register.md) and [earlier results](investigation-001-implications.md) define scope. No independent field-data replication, comprehensive aggregation theorem, formal smooth-calculus proof or new Lean proof of Afriat. The counterexamples settle the universal ordinary claim. Empirical prevalence, behavioral mechanism and market feedback remain [open](unresolved-questions.md).

## Files

The sibling 002-price-and-quantity-demanded.zip contains this directory only. Six project indexes in knowledge/ receive appended links in assumptions.md, counterexamples.md, definitions.md, empirical-findings.md, open-questions.md and theorems.md. No foundational file, 001 artifact, prompt or upstream file is modified. The prompt-specific filename replaces the generic investigation.md. Build products and package caches are excluded.

- `002-price-and-quantity-demanded.md`
- `README.md`
- `assumptions-register.md`
- `audits/LICENSE-formal-economics`
- `audits/axioms.md`
- `audits/consumer-choice-audit.md`
- `audits/conventional-formulation.md`
- `audits/economic-audit.md`
- `audits/empirical-audit.md`
- `audits/epistemic-audit.md`
- `audits/logical-audit.md`
- `audits/mathematical-audit.md`
- `audits/repository-audit.md`
- `audits/repository-statements.md`
- `audits/revealed-preference-audit.md`
- `audits/semantic-audit.md`
- `dependency-register.md`
- `executive-summary.md`
- `investigation-001-implications.md`
- `knowledge-register.md`
- `manifest.md`
- `models/compensated-demand/README.md`
- `models/discrete-demand/README.md`
- `models/giffen-examples/README.md`
- `models/ordinary-demand/README.md`
- `models/revealed-preference/README.md`
- `sources.md`
- `unresolved-questions.md`
- `verification/inventory.sh`
- `verification/lean/Demand.lean`
- `verification/lean/Inventory.lean`
- `verification/lean/README.md`
- `verification/logs/browser.log`
- `verification/logs/build.log`
- `verification/logs/inventory.log`
- `verification/logs/lean.log`
- `verification/logs/prior.log`
- `verification/logs/rejected-strictness.log`
- `verification/logs/replay.log`
- `verification/logs/search.log`
- `verification/python/catalogue.py`
- `verification/python/check.py`
- `verification/python/extend.py`
- `verification/python/readings.txt`
- `verification/python/search.py`
- `verification/python/status.py`
- `verification/run.sh`
- `verification/tests/browser.py`
- `verification/tests/fixtures.json`
- `verification/tests/site.cjs`
- `verification/tests/validate.py`
- `verification/upstream.sh`
- `website/experiments.js`
- `website/index.html`
- `website/styles.css`
