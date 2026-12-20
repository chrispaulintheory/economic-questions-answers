# 001 · Demand and price

**Does an increase in demand necessarily cause an increase in price?** No. See the [executive summary](executive-summary.md) or the [self-contained investigation](001-demand-and-price.md).

Open [the interactive experiments](website/index.html) directly in a browser. No server, account or network is needed for the nine experiments. Start with A for market clearing, E for an optimizing seller, G for adjustment and I for the limits of sales data. Files linked as Markdown or Lean may open as source text.

## Evidence trail

* [Meaning](audits/semantic-audit.md), [conventional formulations](audits/conventional-formulation.md), [upstream research](audits/repository-audit.md), [logic](audits/logical-audit.md) and [mathematics](audits/mathematical-audit.md)
* [Institutions](audits/economic-audit.md), [empirical research](audits/empirical-audit.md), [sources](sources.md) and [self-audit](audits/epistemic-audit.md)
* [Knowledge](knowledge-register.md), [assumptions](assumptions-register.md), [dependencies](dependency-register.md), [open questions](unresolved-questions.md) and [manifest](manifest.md)
* [Proof guide](verification/lean/README.md), [Lean results](verification/logs/lean.log), [replay](verification/logs/replay.log) and [browser checks](verification/logs/browser.log)

## Reproduce the examples

Run from the directory containing this README with Python 3.10+ and Node 18+.

```sh
python3 verification/python/check.py
python3 verification/tests/extra.py
node verification/tests/site.cjs
python3 verification/tests/validate.py
```

The validator inspects the saved Lean reports and links. It does not execute Lean. Add --emit to check.py to regenerate the independent fixtures before running Node. The optional layout test takes a path to a Chrome executable, e.g. on macOS

```sh
python3 verification/tests/browser.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
```

## Reproduce the formal work without building in the source checkout

Use Lean and Lake 4.31.0 on PATH or install that toolchain via elan. Preserve the layout PROJECT/investigations/001-demand-and-price when extracting. PROJECT can be a fresh scratch directory. Run from inside 001-demand-and-price. The following creates an **independent** build directory. On this computer that directory already exists, so use only the replay command below. For fresh setup point FE_READ_ONLY at a clone containing the pinned revision. Git archive reads the commit and omits all untracked material.

```sh
set -eu
: "${FE_READ_ONLY:?Set FE_READ_ONLY to the absolute path of the source clone}"
rev=0747db1a64949b3b1d744fa76eb46898fca7d518
mkdir -p ../../.lake
b=../../.lake/001-source
mkdir "$b"
git --no-optional-locks -C "$FE_READ_ONLY" archive "$rev" | tar -x -C "$b"
(cd "$b" && lake exe cache get)
```

Dependency fetching needs network on a fresh installation. The release manifest pins Mathlib and transitive dependencies. The original run reused a local dependency cache at the pinned Mathlib revision. The seven selected modules were built from the source export. For replay use

```sh
sh verification/run.sh
```

On the original machine, if Lean is absent from PATH and the temporary toolchain is still available, prepend its bin directory first.

```sh
export PATH="/private/tmp/fe002-lean/lean-4.31.0-darwin_aarch64/bin:$PATH"
sh verification/run.sh
```

Expect 29 upstream and 21 independent axiom reports and all tests to pass. Upstream linter warnings are recorded. The replay prints results without overwriting the saved transcripts. To regenerate the search report and query file from the exact export run `python3 verification/python/upstream.py ../../.lake/001-source`. No build or cache operation belongs in formal-economics.

## Preservation

`python3 verification/python/archive.py` builds or replaces the sibling 001-demand-and-price.zip from the investigation files. Run `python3 verification/tests/validate.py --zip` to compare it with the working directory. The archive excludes the build environment. This ZIP is tracked alongside the sources, fixtures and logs. Regenerate and verify it when updating the investigation.
