#!/bin/sh
set -eu
cd "$(dirname "$0")"
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
export LEAN_PATH="$temp"
unset PYTHONOPTIMIZE
lean --version
if grep -En '(^|[^[:alnum:]_])(sorry|admit|axiom|unsafe|sorryAx|native_decide)([^[:alnum:]_]|$)' ./*.lean; then exit 1; fi
lean -DwarningAsError=true -o "$temp/SovereignPaymentCapacity.olean" SovereignPaymentCapacity.lean
lean -DwarningAsError=true Liquidity.lean
python3 -B refresh.py --offline "$temp/rebuilt"
python3 -B romney.py
python3 -B check.py
