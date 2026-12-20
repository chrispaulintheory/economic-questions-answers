# 011 · Sovereign crisis risk

[Executive summary](executive-summary.md) • [Self-contained report](011-government-deficits-and-sovereign-solvency.md) • [Offline laboratory](website/index.html) • [Initial verdict](forecast/ex-ante-verdict.md) • [Historical evaluation](case-studies/historical-forecast-evaluation.md) • [Source register](sources.md) • [Manifest](manifest.md)

Start with the reported [forecast and criteria](forecast/original-claim-and-criteria.md). Read [2011 evidence](forecast/evidence-available-in-2011.md), [competing accounts](forecast/competing-mechanisms.md), [economic experiments](forecast/economic-baseline-and-stress-tests.md) and [actual rules](forecast/restrictions-comparison.md) in that order. The reported date is historical. Research files are dated 19 December 2026 UTC by the execution host. No claim to have been blind to later outcomes.

## Reproduce

Extract to a clean directory. Open website/index.html directly, JavaScript enabled. No server or external package required. Markdown links open source files. Before rerunning, from inside this directory:

    shasum -a 256 -c SHA256SUMS
    sh verification/run.sh

Use Python 3.14, Node 16.13 or later, and Lean 4.31.0 on PATH. The Lean toolchain file is under verification/lean. With elan use ELAN_TOOLCHAIN=leanprover/lean4:v4.31.0 or unpack the [official binary](https://github.com/leanprover/lean4/releases/tag/v4.31.0) for the platform and add its bin to PATH. No Lake build, Mathlib install or upstream checkout is needed for the local proofs. For browser tests set CHROME to the full path of a recent Chrome executable before running, e.g.

    CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" sh verification/run.sh

The replay rewrites generated panels and inputs in place. Saved logs remain as evidence. Use a copy when checking reproducibility. The archive includes data for offline execution. Optional research steps from this directory follow. Live data may be revised. Use an empty scratch path in a copy. curl and pdftotext required only for retrieval. Some legacy URLs fail. For CBO use the web PDF and compare the manual rows in data/fiscal.csv.

    mkdir -p /tmp/011-research
    python3 -B verification/python/fetch.py /tmp/011-research
    python3 -B verification/python/observations.py /tmp/011-research
    python3 -B verification/python/history.py /tmp/011-research
    python3 verification/python/upstream.py /Users/chris/formal-economics

See [input definitions](data/README.md). Prior 012 replay requires its sibling checkout, run sh verification/run.sh there. To recreate the ZIP in a clean parent with no existing archive, run python3 verification/python/package.py from a folder named exactly 011-government-deficits-and-sovereign-solvency. The script generates checksums, tests archive bytes and writes a sibling ZIP. It includes the packaging script and excludes nested archives.

[Findings](knowledge-register.md) · [Assumptions](assumptions-register.md) · [Dependencies](dependency-register.md) · [Unresolved](unresolved-questions.md) · [Laboratory notes](models/guide.md) · [Self-audit](audits/epistemic-audit.md)
For the separate post-assessment survey calculation, run `python3 -B verification/python/survey.py`. To check the transcribed bins, run `pdftotext -layout spfq411.pdf spfq411.txt` on [the cited release](https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/2011/spfq411.pdf) and supply spfq411.txt as the script's only argument. The commands assume the investigation directory as the working directory.

[Follow-up on Romney’s own borrowing and bailout argument](audits/romney-argument.md) · [Separate zero-interest verification commands](manifest.md)
