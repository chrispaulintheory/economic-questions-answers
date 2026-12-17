# 002 · Price and quantity demanded

**Does a higher price necessarily reduce quantity demanded? No.** Compare [three buyers with the same budget](002-price-and-quantity-demanded.md) or start with the [executive summary](executive-summary.md).

Open [the eleven experiments](website/index.html) directly from the extracted folder. They work offline. Start with B to see what is affordable, F to change the price of a staple, H to test choice consistency and K to explore why sales can mislead. Some browsers display linked Markdown and Lean as plain text or downloads.

## Evidence trail

* [Meaning](audits/semantic-audit.md) · [Conventional claims](audits/conventional-formulation.md) · [Logic](audits/logical-audit.md) · [Mathematics](audits/mathematical-audit.md) · [Consumer models](audits/consumer-choice-audit.md) · [Revealed preference](audits/revealed-preference-audit.md)
* [Institutions](audits/economic-audit.md) · [Evidence](audits/empirical-audit.md) · [Confidence and limits](audits/epistemic-audit.md) · [Sources](sources.md)
* [Prior investigation](investigation-001-implications.md) · [Knowledge](knowledge-register.md) · [Assumptions](assumptions-register.md) · [Dependencies](dependency-register.md) · [Open questions](unresolved-questions.md)
* [Repository](audits/repository-audit.md) · [Proof guide](verification/lean/README.md) · [Axiom inventory](audits/axioms.md) · [Replay log](verification/logs/replay.log) · [Manifest](manifest.md)

## Reproduce

Work from this folder on an extracted copy. Python 3.10+ and Node 18+ use only standard libraries. Keep assertions enabled. The first script imports check.py and compares regenerated results with the saved fixtures. The second tests the actual website functions. The third checks the saved outputs and local references without running Lean.

```sh
python3 -B verification/python/extend.py
node verification/tests/site.cjs
python3 -B verification/tests/validate.py
```

Use the following optional commands to regenerate fixtures and run the layout test. Adjust the Chrome path for your platform. The browser test creates a temporary profile.

```sh
python3 -B verification/python/extend.py --emit
python3 -B verification/tests/browser.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
```

### Full formal replay

Install Lean and Lake 4.31.0 (e.g. using elan), Git, tar and the tools above. Set FE_READ_ONLY to a Formal Economics checkout containing the indicated commit. The archive excludes untracked work. Use a fresh temporary directory and the pinned manifest. Network access and several gigabytes of space may be needed for packages and Mathlib binaries. Do not run lake update. This run reused locked local package caches. A fresh installation can use the cache command below. Keep the prior project folder beside this folder if you want the 001 replay. Otherwise the script explicitly checks only its saved report.

```sh
export FE_READ_ONLY=/path/to/formal-economics
export FE_BUILD="$(mktemp -d)"
git -C "$FE_READ_ONLY" archive 0747db1a64949b3b1d744fa76eb46898fca7d518 | tar -xf - -C "$FE_BUILD"
(cd "$FE_BUILD" && lake exe cache get)
sh verification/run.sh > verification/logs/replay.log 2>&1
python3 -B verification/tests/validate.py
```

The runner replaces local inventory, Lean and, if available, prior logs. It checks the saved axiom table, numerical results and site. For source re-extraction use a clean tracked checkout at the specified revision. These commands rewrite generated investigation artifacts only.

```sh
python3 -B verification/python/catalogue.py
python3 -B verification/python/search.py > verification/logs/search.log
sh verification/inventory.sh > verification/logs/inventory.log 2>&1
python3 -B verification/python/status.py --emit
```

Expect 224 dependency rows, six open items, 30 clean focal checks including 26 local theorems, 21 prior checks and 2,418 browser-model reference cases. Warnings from imported sources remain visible. The historical failed attempt is intentionally excluded from success counts.
