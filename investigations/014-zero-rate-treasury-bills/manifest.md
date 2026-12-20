# Investigation 014 manifest

Created and last revised 19 December 2026 (project local time), revision 1. Codex, GPT-6. No separate reasoning configuration recorded.

**Question.** Can the US pay all authorized dollar obligations with permanent zero rates and only three-month bills? Does currency issuance remove dependence on selling debt? [Original prompt](../../prompts/014-zero-rate-treasury-bills.md) and [initial plan](research-plan.md). Number 013 was reserved by prompts/013.md.

## Revisions and scope

- /Users/chris/economic-questions-answers on main. Initial inspection saw the working tree transition from untracked root Lean materials to 11eb0ea284a46c045a16362119e3debd51d99347. During the investigation HEAD moved separately to 974abaab85be171d1f21eda02964ad65eeac2564. The latter renamed the standalone namespace and updated the root README. Both root proof versions passed, as shown in prior.log and context.log. No edits to those files, staging, commits or pushes were made for 014. Existing untracked research preserved.
- /Users/chris/formal-economics read-only, 0747db1a64949b3b1d744fa76eb46898fca7d518. Upstream lean-toolchain 4.31.0, lake-manifest.json Mathlib fabf563a7c95a166b8d7b6efca11c8b4dc9d911f. lakefile.toml defaults Rubinstein, Exams and Papers, relaxedAutoImplicit false, standard lints with header exception, maxSynthPendingDepth 3. [Search findings and dependencies](audits/review.md). All 014 proofs independent of upstream.
- [SHA256SUMS](SHA256SUMS) lists all new files inside this directory except itself. Outside it, prompts/014-zero-rate-treasury-bills.md was created and 014 entries were appended to knowledge/assumptions.md, counterexamples.md, definitions.md, empirical-findings.md, open-questions.md and theorems.md. The two audit files group the semantic, formal, empirical and adversarial reviews. The local register includes open questions and the assumption audit serves as the assumptions register. These groupings avoid duplicating evidence for this focused formalization.
- [Sources](sources.md) records directly consulted evidence, transcription, data units, selection and access limitations. No historical payment simulator or legal certification. The readiness of buyers, same-day account mechanics in the specific US transition, real effects and empirical prevalence remain open in [Q-014-1 through 3](knowledge-register.md).

## Reproduction

See [commands](README.md). Verified with Lean 4.31.0 x86_64-apple-darwin24.6.0, commit 68218e876d2a38b1985b8590fff244a83c321783 using Std, Python 3.14.6 and Node 16.13.0 standard libraries, POSIX shell and a separate headless Chrome test. Lean was available in a preexisting temporary distribution at /private/tmp/eqa-standalone-lean/lean-4.31.0-darwin/bin. Add the matching installation to PATH. No stochastic tests. Exact integer and rational checks, published prices rounded to six decimals.

- `sh verify.sh` exited successfully. [Lean](verification/logs/lean.log) ran with warnings fatal. 28 named proofs, 28 transitive axiom reports, no admitted declarations or additional axioms. Foundational union of propositional extensionality, classical choice and quotient soundness. [Failed drafts](audits/review.md) document corrections. The axiom check applies to the final source and final output.
- [Python](verification/logs/check.log) matched 32,768 sparse 28-week cases and 8,192 four-week cases, four schedules in three regimes, 7,168 signed posting examples and two US 91-day prices. [Node](verification/logs/interactive.log) passed 1,536 configurations and five boundary checks. [Chrome](verification/logs/browser.log) tested the examples, field validation, labels and document width at 390 and 1230 pixels using the optional browser command.
- Prior evidence was rechecked using `lean -DwarningAsError=true FILE` on the files named in [prior.log](verification/logs/prior.log) and [context.log](verification/logs/context.log). No upstream build required. Run `shasum -a 256 -c SHA256SUMS` from this directory before replay to check the preserved revision. Replay rewrites its own diagnostic logs, whose platform lines can differ.

## Follow-up · 19 December 2026

[User question, model, self-checks and sources](fed-purchases.md) address Fed ownership. Initial 014 report and replay preserved. Project HEAD 974abaab85be171d1f21eda02964ad65eeac2564. Repeat upstream search at the same revision for Treasury bills, maturing debt, open market purchases, sovereign debt and Federal Reserve found no applicable Lean or Markdown declaration. The supplement is independent. Added fed-purchases.md, verification/lean/FedPurchases.lean, verification/python/fed_purchases.py and the two logs below. Updated README, local register, this manifest, checksums and the cumulative theorems and empirical findings indexes.

From the investigation directory, run with the same tools and stop on any nonzero exit.

```sh
(lean --version && lean -DwarningAsError=true verification/lean/FedPurchases.lean) >verification/logs/fed-purchases.log 2>&1
python3 verification/python/fed_purchases.py >verification/logs/fed-enumeration.log
```

Both exited successfully. [Four additional theorems](verification/logs/fed-purchases.log), same three foundational axioms, [78,125 exact cases](verification/logs/fed-enumeration.log), 29,371 feasible. Single deadline conditional on execution and par terms. No inference about the amount of real auction demand.
