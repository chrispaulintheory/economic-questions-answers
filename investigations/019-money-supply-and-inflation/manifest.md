# Investigation 019 • preservation manifest

**Question** Does increasing the money supply necessarily cause inflation? Created and last revised 20 December 2026 UTC, revision 1. [Original](../../prompts/019.md) copied byte-for-byte to [prompt.md](prompt.md). Codex, GPT-6. No further execution configuration asserted.

Project base 974abaab85be171d1f21eda02964ad65eeac2564 on main. Earlier untracked work retained. External [Formal Economics](https://github.com/formal-economics/formal-economics) read-only at 0747db1a64949b3b1d744fa76eb46898fca7d518. Upstream Lean 4.31.0 and mathlib fabf563a7c95a166b8d7b6efca11c8b4dc9d911f. [Inspection](audits/repository.md). Local proofs use only Std. No changes to AGENTS, foundations, earlier investigations or papers. No commit or push.

## Inventory

[SHA256SUMS](SHA256SUMS) lists each new investigation file other than itself, plus the seven project files updated or created outside this folder. It records the delivery snapshot. Six knowledge files gained appended 019 entries and [website/index.html](../../website/index.html) provides a project index.

* README, original prompt, plan, summary, report, translations, sources, premises, knowledge, unresolved questions and audits document stages 1–13. The source register identifies F, F56, F70, K, B, L, M, D, U, I, W, E, H, P, BB, R and KS. [Records and URLs](sources.md).
* data has the series vintage, two observation extracts, annual levels, individual forecasts, two episode tables, blocks, journal and rollover paths. Empty empirical cells denote missing values. The journal's H means the second household. Opening balances use week 0. The separate refinancing CSV starts its first issue at week 0.
* verification includes the independent Lean source, exact Python engine, algebra and dated comparisons, extraction, empirical script, tests, inherited replay, optional repository scan and diagnostic logs. The site has HTML, CSS, a numerical engine and a display script. No build required.
* [Single replay](README.md) via verify.sh, [actual overview](verification/logs/replay.log) and per-stage logs. Python 3.14.6, Node 16.13.0, Lean 4.31.0 x86_64 Darwin (commit 68218e876d2a38b1985b8590fff244a83c321783) and Chrome 159.0.8154.110 here. No randomization. Tolerances, prior failure, precise proof scope and external-review limitation in [self-audit](audits/review.md).

## Verification and remaining work

12 new and 32 inherited Lean theorems passed with axiom reports. Checks include 117,649 exact factor combinations, all legs in 2,088 finite transaction paths, 657,720 numerical comparisons to the browser model, desktop and mobile layout and controls, 65 US annual growth years, 35 forecast targets and international spells checked independently. [Results](verification/logs/evidence.log). The US comparisons, spells and model calculations are reproducible from the preserved inputs. Primary studies reviewed rather than reconstructed. Limits include differing data definitions, revisions, omitted or missing country histories, speculative seller and bank behavior, untested legal transition, and no identified direct estimate for a permanent zero-rate swap. Infinite real limits have written proofs only. The [research questions](unresolved-questions.md) describe what evidence and additional verification would help. No known outstanding implementation stage.

The final additional documentation check passed separately and is included in verify.sh for future replays. [Link log](verification/logs/links.log). The prompt copy is byte-identical, so its relative references still use the original prompts/ location.
