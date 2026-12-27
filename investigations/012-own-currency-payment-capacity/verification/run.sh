#!/bin/sh
# Run from the investigation root. Keep all output on stdout/stderr.
set -eu
export PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
set -x
python3 --version
node --version
python3 verification/python/accounts.py
python3 verification/python/check.py
python3 verification/tests/supplement.py
node verification/tests/site.cjs
if [ -n "${CHROME:-}" ]; then
  "$CHROME" --version
  python3 verification/tests/browser.py "$CHROME"
fi
lean --version
lean_work=$(mktemp -d)
trap 'rm -rf "$lean_work"' EXIT
LEAN_PATH="$lean_work" lean -DwarningAsError=true -o "$lean_work/Capacity.olean" verification/lean/Capacity.lean
lean -DwarningAsError=true verification/lean/Journal.lean
LEAN_PATH="$lean_work" lean -DwarningAsError=true verification/lean/RuleChange.lean
set +x
echo 'Replay passed'
