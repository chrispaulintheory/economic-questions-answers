"""Run from the investigation directory with ordinary Python (no -O)."""
import csv
import itertools
import re
from datetime import date
from fractions import Fraction
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")

# Check original high rates against actual/360, rounded to 6 price decimals.
with open("verification/auction-input.csv", encoding="utf-8") as fp:
    for row in csv.DictReader(fp):
        days = (date.fromisoformat(row["maturity"]) - date.fromisoformat(row["issue"])).days
        rate = Fraction(row["high_discount_percent"])
        price = Fraction(row["price_per_100"])
        assert days == 91 and round(100 - rate * days / 360, 6) == price
        print(row["cusip"], days, "days, verified price", row["price_per_100"])

# Independent forward search. A state records each unmatured vintage and
# inventory of cash. Explore every legal sale size. Do not use the window
# test when selecting actions or rejecting a path.
def viable(opening, recv, pay, caps):
    states = {(opening, (0,) * 13)}
    for r, p, cap in zip(recv, pay, caps, strict=True):
        states = {(cash+r+x-p-q[0], q[1:]+(x,))
                  for cash, q in states for x in range(cap+1) if cash+r+x >= p+q[0]}
        if not states:
            return False
    return True

def test(o, r, p, b):
    return all(sum(p[:n]) <= o + sum(r[:n]) + sum(b[max(n-13, 0):n])
               for n in range(1, len(p)+1))

def sparse(values):
    f = [0]*28
    for t, n in zip((0, 1, 12, 13, 14, 26, 27), values, strict=True):
        f[t] = n
    return f

count = good = 0
grid = list(itertools.product(range(2), repeat=7))
for opening, b, p in itertools.product(range(2), grid, grid):
    r = sparse([0, 0, 0, 0, 0, 0, 0])
    pay, caps = sparse(p), sparse(b)
    actual = viable(opening, r, pay, caps)
    assert actual == test(opening, r, pay, caps)
    count += 1
    good += actual
print("28-week cases with 7 active dates:", count, "feasible:", good)
count = 0
for o, r, p, b in itertools.product(range(2), *([list(itertools.product(range(2), repeat=4))]*3)):
    assert viable(o, r, p, b) == test(o, r, p, b)
    count += 1
print("4-week cases including receipts:", count)

# Gross postings. Four separate institutions record their own assets,
# liabilities and net worth. These are incremental flows from zero stocks.
# p is a transfer, not pre-recognized as an invoice, and r is zero.
def ledger(pay, mode, freeze=None):
    cash = treasury_credit = bank_loan = reserves = deposits = 0
    q = [0]*13
    face = paid = 0
    records = []
    for t, p in enumerate(pay):
        m = q.pop(0)
        need = p + m
        s = need if mode == "bank" or (mode == "switch" and t < freeze) else 0
        # In these cases any shortfall can be credited to Treasury.
        a = max(need - cash - s, 0)
        if mode == "bank":
            assert a == 0
        treasury_credit += a
        cash += a
        # Intraday credit goes to bank only. Credit, sale, then release payments.
        bank_loan += s
        reserves += s
        assert reserves >= s
        reserves -= s
        face += s
        cash += s
        assert face >= m and cash >= need
        face -= m
        q.append(s)
        cash -= need
        reserves += need
        deposits += p
        paid += p
        assert reserves >= bank_loan
        reserves -= bank_loan
        bank_loan = 0
        # Treasury, Fed, deposit bank, recipients, consolidated public liabilities.
        assert cash == face + treasury_credit - paid
        assert bank_loan + treasury_credit == cash + reserves
        assert reserves + face == deposits + bank_loan
        assert deposits == paid
        assert reserves + face - bank_loan == paid
        assert sum(q) == face and s == (sum(pay[t::-13]) if s else 0)
        records.append((t, p, m, s, a, face, reserves, deposits))
    return records

fields = ("week", "transfer", "mature", "issue", "draw", "stock", "reserves", "deposits")
for f in ([100]+[0]*39, [1]*131, [0]*27, [(t*t+7*t+1)%37 for t in range(1040)]):
    runs = [ledger(f, mode, 13) for mode in ("bank", "direct", "switch")]
    assert all(x[-1] == y[-1] == z[-1] for x, y, z in zip(*runs))
    print(len(f), "weeks x 3 regimes, ending deposits:", runs[0][-1][-1])
for mode in ("bank", "switch"):
    print(mode, *fields)
    for row in ledger([100]+[0]*26, mode, 13):
        if row[0] in (0, 13, 26):
            print(*row)

# Taxes, partial auctions, discretionary government credit. Check signed
# capital and financing identities with positive and negative bank credit.
n = 0
for r, p, s, m, a, loan in itertools.product(*([range(4)]*5), range(-3, 4)):
    cash = r+s+a-p-m
    reserves = loan+p+m-r-s
    assert cash == s-m+a+(r-p)
    assert a+loan == cash+reserves
    assert reserves+s-m == p-r+loan
    assert reserves+s-m-loan == p-r
    n += 1
print("signed posting identities:", n)

# Reconcile each named theorem with its actual transitive axiom report.
src = Path("verification/lean/Bills.lean").read_text()
log = Path("verification/logs/lean.log").read_text()
names = re.findall(r"^theorem (\w+)", src, re.M)
assert not re.search(r"\b(sorry|admit|axiom|unsafe|opaque|native_decide)\b", src)
assert sorted(names) == sorted(re.findall(r"^#print axioms (\w+)", src, re.M))
found = re.findall(r"^'Bills\.(\w+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)$", log, re.M)
assert sorted(names) == sorted(name for name, _ in found)
axioms = {item for _, deps in found if deps for item in deps.split(", ")}
assert axioms <= {"propext", "Quot.sound", "Classical.choice"}
print(len(names), "theorems checked, foundations:", sorted(axioms))
