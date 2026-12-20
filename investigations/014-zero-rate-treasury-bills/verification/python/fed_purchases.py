"""Exhaust one-date integer plans independently of the Lean proof."""
from itertools import product
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Run without -O")

tested = successes = 0
for c,p,m,r,d,h,f in product(range(5),repeat=7):
    # Enumerate gross primary sales and each possible Fed resale.
    feasible = r <= m and any(
        x-y <= h and y <= f and c+x >= p+(m-r)
        for x in range(d+1) for y in range(x+1)
    )
    bound = r <= m and p+m <= c+r+min(d,h+f)
    assert feasible == bound, (c,p,m,r,d,h,f)
    if r == m and h == 0:
        assert feasible == (p <= c+d and p <= c+f)
    if r == m and d == 0:
        assert feasible == (p <= c)
    tested += 1
    successes += feasible
print(tested,"one-date capacity combinations verified,",successes,"feasible")

source = Path("verification/lean/FedPurchases.lean").read_text()
log = Path("verification/logs/fed-purchases.log").read_text()
assert not re.search(r"\b(sorry|admit|axiom|unsafe|opaque|native_decide)\b",source)
names = sorted(re.findall(r"^theorem (\w+)",source,re.M))
found = re.findall(r"^'FedPurchases\.(\w+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)$",log,re.M)
assert len(names)==4 and names == sorted(name for name,_ in found)
deps = {a for _,items in found if items for a in items.split(", ")}
assert deps <= {"propext","Classical.choice","Quot.sound"}
print(len(names),"proofs, foundations:",sorted(deps))
