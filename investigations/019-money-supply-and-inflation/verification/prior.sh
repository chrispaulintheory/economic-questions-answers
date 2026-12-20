#!/bin/sh
set -eu
cd ../014-zero-rate-treasury-bills
for f in Bills FedPurchases; do
  lean -DwarningAsError=true "verification/lean/$f.lean"
done
python3 verification/python/check.py
python3 verification/python/fed_purchases.py
