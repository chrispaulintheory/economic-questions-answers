# 014 · Zero rates and 13-week Treasury bills

**The bills-only path can work, and it still uses borrowing.** A separate, stronger rule makes Treasury independent of buyers.

[Summary](executive-summary.md) · [Self-contained report](investigation.md) · [Interactive rollover test](website/index.html) · [Lean](verification/lean/Bills.lean) · [Sources](sources.md) · [Register](knowledge-register.md) · [Manifest](manifest.md)

Open website/index.html locally. No server or network is required. From the project root, with Lean 4.31.0 (pinned in the root lean-toolchain), Python 3.10+ and Node 16.13+ on PATH, run

```sh
cd investigations/014-zero-rate-treasury-bills
sh verify.sh
```

The script reruns Lean, writes its actual output, checks each theorem's axiom report, tests the funding condition, rechecks the price calculations and runs the interactive model tests. No Mathlib, package manager or external Python dependencies are required. For the proof alone run

```sh
lean -DwarningAsError=true verification/lean/Bills.lean
```

For the optional two-width browser test supply the location of a Chrome executable. For example on macOS

```sh
python3 verification/python/browser.py "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
```

The browser test uses a temporary instrumented copy and a disposable profile. [Verification record](verification/logs/lean.log) · [Arithmetic](verification/logs/check.log) · [Interactive cases](verification/logs/interactive.log) · [Layouts](verification/logs/browser.log)

## Follow-up on Fed purchases

[Who holds the bill at maturity?](fed-purchases.md) distinguishes Fed rollovers from new cash and tests whether private holders are necessary. From this directory replay the separate supplement with

```sh
lean -DwarningAsError=true verification/lean/FedPurchases.lean
python3 verification/python/fed_purchases.py
```

The Python check uses the saved axiom report. The [manifest](manifest.md) includes the command to refresh it.
