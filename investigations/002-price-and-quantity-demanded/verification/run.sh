#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")/.." && pwd -P)
b=$(cd "${FE_BUILD:-$d/../../.lake/002-source}" && pwd -P)
test ! -e "$b/.git"
v="$d/verification"
cd "$b"
set -x
sh "$v/upstream.sh"
sh "$v/inventory.sh" > "$v/logs/inventory.log" 2>&1
lake env lean "$v/lean/Demand.lean" > "$v/logs/lean.log" 2>&1
prior="$d/../001-demand-and-price/verification/lean/Price.lean"
if test -f "$prior"; then
 lake env lean "$prior" > "$v/logs/prior.log" 2>&1
else
 echo '001 unavailable, inspecting saved output only'
fi
cd "$d"
python3 -B verification/python/status.py
python3 -B verification/python/extend.py
node --version
node verification/tests/site.cjs
