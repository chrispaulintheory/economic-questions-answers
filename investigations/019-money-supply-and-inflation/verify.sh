#!/bin/sh
set -eu
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
if ! command -v lean >/dev/null; then
  export PATH="/tmp/eqa-standalone-lean/lean-4.31.0-darwin/bin:$PATH"
fi
logs=verification/logs
check() {
    name=$1
    shift
    echo "Checking $name"
    "$@" >"$logs/$name.log" 2>&1 || { cat "$logs/$name.log"; exit 1; }
    tail -1 "$logs/$name.log"
}
python3 --version
node --version
cmp prompt.md ../../prompts/019.md
fixtures=$(mktemp)
trap 'rm -f "$fixtures"' EXIT
check lean sh verification/proof.sh
check prior sh verification/prior.sh
check claims python3 verification/python/claims.py
check evidence python3 verification/python/evidence.py
check integrity python3 verification/tests/integrity.py
check challenge python3 verification/tests/challenge.py
check model python3 verification/python/model.py "$fixtures"
check interactive node verification/tests/model.js "$fixtures"
chrome=${CHROME:-"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"}
if [ -x "$chrome" ]; then
  "$chrome" --version
  check browser python3 verification/tests/browser.py "$chrome"
else
  echo 'Browser check skipped. Set CHROME to a Chromium executable.'
fi
check links python3 verification/tests/links.py
echo 'Replay finished'
