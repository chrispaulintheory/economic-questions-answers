# 019 · Money supply and inflation

Start with the [executive summary](executive-summary.md), [self-contained report](investigation.md) or [Where did the new money go?](website/index.html). Open website/index.html directly in a browser. No network, packages or server are needed to run the experiment. Use the [project experiment index](../../website/index.html) to return to earlier models.

## Replay

From the repository root, run this single command.

```sh
./investigations/019-money-supply-and-inflation/verify.sh
```

Use Lean 4.31.0 (Std), Python 3.10+ standard library, Node 16+ and a Chromium-family executable for the layout check. The script recognizes the standalone Mac Lean location used here as a fallback. Else put lean on PATH. Set CHROME to the full browser executable path outside the default macOS Chrome location. Absent that executable the replay reports the browser check as skipped. The recorded run included it. Keep the adjacent 014 directory and prompts/019.md. No upstream build or network calls. The script regenerates derived tables and per-stage logs in 019. It uses a temporary fixture file and browser profile. Allow several minutes for exact rational journals and the inherited checks. The captured overview is [replay.log](verification/logs/replay.log).

Inputs [us.csv](data/us.csv) and [world.csv](data/world.csv) remain fixed. To examine a later vintage, from this folder run `python3 verification/python/extract.py /path/to/new-empty-cache /path/to/new-output` with curl available. Do not overwrite the original vintage. The [metadata](data/vintage.json) records precise endpoints and hashes of downloaded responses. Source websites can revise the series and page layout. The preserved extracts are sufficient for replay. An optional read-only search of a local checkout uses `sh verification/upstream.sh /path/to/formal-economics` with git. These optional retrievals are separate from verification.

## Research record

* [Verbatim prompt](prompt.md), [initial design](research-plan.md), [local and external repository audit](audits/repository.md)
* [Translation ledger](translation-ledger.md), [assumptions](assumptions-register.md), [source register](sources.md)
* [Mechanisms and counterexamples](audits/mechanisms.md), [empirical audit](audits/empirical.md), [self-review and formal map](audits/review.md)
* [Knowledge register](knowledge-register.md), [open questions](unresolved-questions.md), [manifest](manifest.md) and [file hashes](SHA256SUMS)

The report contains the core logic and mathematics. The audits group related stages to avoid duplicate accounts. Log files record this run. A later environment or timing of the upstream search may produce a different log. Check the original files before regenerating with `shasum -a 256 -c SHA256SUMS` from this directory.

The preserved prompt copy retains its original relative paths. Use [the original in prompts](../../prompts/019.md) to follow them. The documentation check resolves the copy against that original location.
