#!/bin/sh
# From any directory. Logs are local to this investigation.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
lean --version >verification/logs/lean.log
grep -q 'version 4.31.0,' verification/logs/lean.log || { echo 'Use Lean 4.31.0'; exit 1; }
lean -DwarningAsError=true verification/lean/Bills.lean >>verification/logs/lean.log 2>&1 || {
  cat verification/logs/lean.log
  exit 1
}
cat verification/logs/lean.log
python3 verification/python/check.py >verification/logs/check.log
cat verification/logs/check.log
node verification/test-model.js >verification/logs/interactive.log
cat verification/logs/interactive.log
