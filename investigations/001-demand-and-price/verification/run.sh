#!/bin/sh
# Run only in an independent export under the Q&A repository's ignored .lake.
set -eu
d=$(cd "$(dirname "$0")/.." && pwd -P)
b=$(cd "$d/../../.lake/001-source" && pwd -P)
test "$b" = "$(cd "$d/../.." && pwd -P)/.lake/001-source"
test ! -e "$b/.git"
cd "$b"
test "$(cat lean-toolchain)" = leanprover/lean4:v4.31.0
grep -q fabf563a7c95a166b8d7b6efca11c8b4dc9d911f lake-manifest.json
set -x
lake env lean --version
lake build Rubinstein.Lecture06.SupplyProperties Rubinstein.Lecture05.LawOfDemand Exams.MIT14121.MonopolyOutput Exams.MIT14121.IncreasingDifferences Exams.MIT14121.DemandElasticity Rubinstein.Lecture05.DemandFunction Rubinstein.Lecture06.Technology
lake env lean "$d/verification/lean/Upstream.lean"
lake env lean "$d/verification/lean/Price.lean"
cd "$d"
python3 --version
node --version
python3 verification/python/check.py
python3 verification/tests/extra.py
node verification/tests/site.cjs
