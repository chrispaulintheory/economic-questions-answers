#!/bin/sh
set -eu
if ! command -v lean >/dev/null; then
  export PATH="/tmp/eqa-standalone-lean/lean-4.31.0-darwin/bin:$PATH"
fi
lean --version
lean --version | grep -q 'version 4.31.0,'
lean -DwarningAsError=true verification/lean/Money.lean
