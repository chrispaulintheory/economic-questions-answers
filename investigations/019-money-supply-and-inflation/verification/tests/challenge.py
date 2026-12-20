"""Attack the interpretation of the headline results. No fitted parameters."""
from fractions import Fraction as Q
from math import log
from itertools import product
import csv
from pathlib import Path

# Relative rate vs relative level. Actively compare matched time paths.
for n in range(1,65):
    # Positive velocity bounded in [1,2]. Money doubles once and stays there.
    v=1+n%2
    p=2*v
    assert abs(log(p)/n-log(2)/n)<=log(2)/n+1e-14
    # Fixed dollar recirculation, auctioned equal lots, same real basket.
    rounds=2**n
    lot=Q(1,rounds)
    assert lot*rounds==1 and 1/lot==rounds
print('64 horizons bounded velocity (tol 1e-14) and accelerating settlement')
# Positive average, declining in alternate periods. A finite accelerating
# growth window can also leave a permanent gap with a flat rate afterward.
changes=[3,-1]*50
assert sum(changes)==100 and min(changes)<0
m=[Q(20),Q(22),Q(121,5),Q(121,5)]
assert [b/a for a,b in zip(m,m[1:])]==[Q(11,10),Q(11,10),1]
# Holding a dollar vs retaining a bill after the same dated payment.
# A loan approval rule applied to actual balances above inherited buffers.
def bids(bank_bills, reserves, rule):
    face=bank_bills
    free=reserves-80
    if rule=='collateral': return min(4,face)
    if rule=='liquidity': return min(4,free)
    if rule=='credit': return 2*int(free>=4)
    if rule=='interest': return face*Q(1,4)
    if rule=='preference':return 2*int(face>=4)
    return 0
with Path('data/rollover.csv').open() as f:
    rows=list(csv.DictReader(f))
for rule,expected in zip('equal collateral liquidity credit interest preference'.split(),[0,-1,1,1,-1,-1]):
    vals=[bids(int(r['bankBills']),int(r['reserves']),rule) for r in rows[:2]]
    prices=[Q(8+v,8) for v in vals]
    assert (prices[1]>prices[0])-(prices[1]<prices[0])==expected
    print(rule,'first cohort incremental bids',*vals,'prices',*prices)
# Currency conversion from vault, and par bill for deposit. No forced expenditure.
for cash,vault,reserve,dep,bill in product(range(1,5),repeat=5):
    after=(cash+1,vault-1,reserve,dep-1,bill)
    assert sum(after[:3])==cash+vault+reserve and after[0]+after[3]==cash+dep
    assert (dep+1)+(bill-1)==dep+bill
# Against fixed-bid necessity, shell out $10 before and after a supply shock.
old=Q(10,10)
shock=Q(10,8)
loan=20*shock-20
assert old==1 and shock==Q(5,4) and loan==5 and Q(10,20+loan)==Q(2,5)
print('currency, asset conversion, price first and subsequent loan confirmed')
# Check the reported US same-year signs directly from source sums.
with Path('data/us.csv').open() as f:
    data=list(csv.DictReader(f))
def change(s,t):
    def total(year):
        return sum(Q(r['value']) for r in data if r['series']==s and int(r['date'][:4])==year)
    return total(t)-total(t-1)
assert all(change(s,2009)>0 for s in ['M2SL','BOGMBASE','BOGMBBM','CURRSL','DEMDEPSL','GDPDEF'])
assert change('CPIAUCSL',2009)<0 and change('PCEPI',2009)<0
assert change('M2SL',2023)<0<change('CPIAUCSL',2023)
print('2009 and 2023 annual signs independently verified with decimal inputs as rationals')
