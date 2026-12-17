#!/bin/sh
set -eu
d=$(cd "$(dirname "$0")/.." && pwd -P)
b=$(cd "${FE_BUILD:-$d/../../.lake/002-source}" && pwd -P)
test ! -e "$b/.git"
cd "$b"
test "$(cat lean-toolchain)" = leanprover/lean4:v4.31.0
grep -q fabf563a7c95a166b8d7b6efca11c8b4dc9d911f lake-manifest.json
set -x
lake env lean --version
lake build Rubinstein.Lecture03.Correspondences Rubinstein.Lecture05.LawOfDemand Rubinstein.Lecture06.HicksianProperties Exams.MIT14121.DeadweightLoss Exams.MIT14121.RepresentativeConsumer Rubinstein.Lecture05.DemandFunction Rubinstein.Lecture05.RationalizableDemand Rubinstein.Lecture05.WalrasLaw Exams.MIT14121.DemandElasticity Exams.MIT14121.QuasiLinearDemand Exams.MIT14121.LinearLeontief
