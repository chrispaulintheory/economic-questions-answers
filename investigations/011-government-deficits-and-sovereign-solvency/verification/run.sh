#!/bin/sh
# Run in a clean copy of the investigation directory.
set -eu
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
set -x
python3 --version
node --version
lean --version
python3 verification/python/paths.py
python3 verification/python/annual.py
python3 verification/python/bounds.py
python3 verification/python/robustness.py
python3 verification/python/margin.py
python3 verification/python/accounts.py
python3 verification/python/controls.py
python3 verification/python/results.py
python3 verification/tests/transactions.py
python3 verification/tests/independent.py
python3 verification/python/observations.py
python3 verification/python/history.py
node verification/tests/site.cjs
if [ -n "${CHROME:-}" ]; then
  "$CHROME" --version
  python3 verification/tests/browser.py "$CHROME"
fi
if grep -En '(^|[^a-zA-Z])(sorry|sorryAx|admit|axiom|unsafe)([^a-zA-Z]|$)' verification/lean/Forecast.lean; then exit 1; fi
lean -DwarningAsError=true verification/lean/Forecast.lean
python3 verification/tests/audit.py
echo 'Investigation 011 replay passed'
