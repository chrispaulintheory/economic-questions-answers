#!/bin/sh
set -eu
cd "$1"
pwd
git remote get-url origin
git rev-parse HEAD
git status --short
cat lean-toolchain
head -12 lake-manifest.json
cat lakefile.toml
for pattern in 'money supply|quantity theory|inflation|price index|velocity of money|nominal money|monetary base|central bank|treasury bill' 'money|prices?|index number|exchange|production|equilibrium|dynamic|counterexample' 'known issue|sorry|admit|open problem'; do
  echo "$pattern"
  git grep -ilE "$pattern" -- '*.lean' '*.md' '*.json' '*.toml' | sort
done
