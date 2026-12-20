#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")/.." && pwd -P)
b=$(cd "${FE_BUILD:-$d/../../.lake/002-source}" && pwd -P)
test ! -e "$b/.git"
cd "$b"
q="$d/verification/lean/Inventory.lean"
set -x
lake build $(awk '/^import / {print $2}' "$q")
lake env lean "$q"
