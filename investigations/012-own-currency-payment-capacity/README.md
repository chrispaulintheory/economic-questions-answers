# Investigation 012 • Own-currency payment capacity

A supplier is owed 100 at noon. Treasury has 20. Can a government with its own currency still be short? **Yes under a binding access constraint. A lawful route that can create and deliver the missing amount in time rules out that shortage.** Historical identification requires evidence on the unused options too.

[Executive summary](executive-summary.md) · [Complete report](012-own-currency-payment-capacity.md) · [Offline experiments](website/index.html) · [Manifest](manifest.md)

Open website/index.html in a modern browser. Make a prediction to reveal the seven experiments. No build, network, remote assets or service is required. Use the experiment buttons, keyboard controls and reset. Open Markdown in a text editor or compatible viewer. The ZIP contains one directory. Extract it before opening the website.

## Research trail

* [Original prompt](original-prompt.txt) · [Intake](research-plan.md) · [Repository audit](audits/repository-audit.md)
* [Terms](audits/semantic-audit.md) · [Translation ledger](audits/translation-ledger.md) · [Logical tests](audits/logical-audit.md) · [Proofs](audits/mathematical-audit.md) · [Lean guide](verification/lean/README.md)
* [Accounts](audits/accounting-audit.md) · [Journal](models/balance-sheets/journal.csv) · [Funding rules](models/settlement/README.md) · [Counterexamples](models/counterexamples/README.md)
* [Institutions](audits/institutional-audit.md) · [Comparison](cases/institutional-comparison.md) · [History](cases/historical-episodes.md) · [Empirical screen](audits/empirical-audit.md) · [Economics](audits/economic-audit.md) · [Sources](sources.md)
* [Adversarial review](audits/epistemic-audit.md) · [Knowledge](knowledge-register.md) · [Assumptions](assumptions-register.md) · [Dependencies](dependency-register.md) · [011 implications](investigation-011-implications.md) · [Open questions](unresolved-questions.md)

## Reproduce locally

Run in the extracted investigation directory. Use Python 3.10+ with assertions enabled, Node 16+ and the official [Lean 4.31.0 release](https://github.com/leanprover/lean4/releases/tag/v4.31.0) for your architecture. Put the extracted Lean bin directory on PATH, or use elan with ELAN_TOOLCHAIN=leanprover/lean4:v4.31.0. No external Lean packages, pip or npm installs. Use a current Chromium or Chrome executable for browser verification. The commands use a POSIX shell.

```sh
python3 verification/tests/validate.py
python3 verification/tests/observations.py
export CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
sh verification/run.sh
```

Replace CHROME with the local executable path. Unset it for calculations and proofs alone. Compare with [actual output](verification/logs/replay.log). Browser tests use temporary profiles. To regenerate cases and accounting files in a disposable copy, run `python3 verification/python/accounts.py --emit` and `python3 verification/python/check.py --emit`. Validation regenerates the accounting files in a temporary directory and compares bytes. No statistical sampling or tolerances.

## Refresh the empirical and upstream checks

These optional steps require internet access and curl or the separate upstream checkout, respectively. Use a fresh download directory. Source changes should be investigated before accepting revised counts.

```sh
data=$(mktemp -d)
python3 verification/python/fetch.py "$data"
LC_ALL=C python3 verification/python/records.py "$data"
python3 verification/python/screen.py "$data/data.xlsx"
python3 verification/python/search.py /Users/chris/formal-economics
```

The 1,001 observations used from the Treasury par rate series are preserved in [a compact CSV](cases/treasury-yields.csv). records.py verifies the downloaded values against this excerpt. Its --emit option writes that excerpt in a research copy. Compare [input fingerprints and observations](verification/logs/research.log), [issuer screen](verification/logs/screen.log) and [upstream index](verification/logs/search.log). Adjust the last path to a checkout at the recorded commit. The screen pins the workbook hash. Use the recorded vintage if a later download differs. The archive does not depend on a local upstream tree for any proof.

## Repackage

Validate the delivered checksums before any regeneration. With CHROME set, the following rebuilds the sibling archive, tests CRC and compares extracted bytes, then exercises the extracted calculations and website. Use a fresh parent directory to avoid overwriting an existing archive.

```sh
python3 verification/tests/validate.py --pack --zip
```

For a revised research edition, update the evidence, replay log and manifest before using the additional `--index` flag to replace the hash list. The checksum inventory excludes itself. The archive cannot contain its own final digest.
