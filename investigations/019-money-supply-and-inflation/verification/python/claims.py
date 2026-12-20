"""Algebra, behavioral counterpaths and a second maturity implementation."""
from fractions import Fraction as Q
from itertools import product
from math import log
import csv
def sign(t):return (t>0)-(t<0)
n=0
for m,v,y,M,V,Y in product(range(1,8), repeat=6):
    p,P=Q(m*v,y),Q(M*V,Y)
    assert sign(P-p)==sign(M*V*y-m*v*Y)
    assert (P*m==p*M)==(V*y==v*Y)
    assert P/p==Q(M,m)*Q(V,v)/Q(Y,y)
    assert abs(log(P/p)-(log(M/m)+log(V/v)-log(Y/y)))<1e-12
    n+=1
print(n,'exact factor, direction, proportionality tests; logs abs tol 1e-12')
def index(p,P,q):
    return sum(a*b for a,b in zip(P,q))/sum(a*b for a,b in zip(p,q))
for p,P,bundles,ans in [
    ([100,100],[400,100],[(2,2),(Q(1,2),2)],[Q(5,2),Q(8,5)]),
    ([2,2],[4,1],[(3,1),(1,3)],[Q(13,8),Q(7,8)])]:
    vals=[index(list(map(Q,p)),list(map(Q,P)),q) for q in bundles]
    assert vals==ans
    print('indexes',*vals)
# Distribute all proceeds to same households after each round. Monetary
# increments are transfers backed by newly placed par bills (or direct issue).
def auction(m,cap,share=Q(1,2)):
    bid=m*share
    assert 0<bid<=m and cap>0
    quote=bid/cap
    assert bid/quote==cap
    return quote
for t in range(101):
    factor=Q(11,10)**t
    assert auction(20*factor,10)==factor
    assert auction(20*factor,10*factor)==1
    assert auction(20*factor,10*factor**2)==1/factor
    assert auction(Q(20),10/factor)==factor
    assert auction(Q(20+4*(t>0)),10)==(Q(6,5) if t else 1)
    # Common data, different interventions. u determines nominal sales target.
    u=10+t
    def outcome(m,rule):
        share=Q(1,2) if rule=='fraction' else min(Q(1),Q(u,m))
        return auction(Q(m),10,share)
    assert outcome(2*u,'fraction')==outcome(2*u,'target')
    assert outcome(4*u,'fraction')==2*outcome(4*u,'target')
assert auction(Q(20),8)==Q(5,4) and auction(Q(25),8,Q(2,5))==Q(5,4)
# Stable vs deflation, and rising vs larger rise.
for cap,baseline,new in [(12,Q(5,6),1),(8,Q(5,4),Q(9,8))]:
    assert auction(Q(20),cap)==baseline
    assert auction(Q(24),cap,Q(1,2) if cap==12 else Q(3,8))==new
print('101 dates of growth, adjustment and identification examples. Two counterfactual comparisons verified.')
# Same zero-rate purchases and taxes, different holders. Orders, wages and
# purchases within private sector just redistribute deposits. Net fiscal flow
# increases them. Track every bridge before resale. All figures in dollars.
def path(fed):
    bank=central=treasury=0
    reserves=80
    deposits=280
    issued=[]
    for t in range(41):
        tax,pay=2,6
        due=issued[t-13] if t>=13 else 0
        exchanged=due if fed else 0
        assert exchanged<=central and due-exchanged<=bank
        treasury+=tax
        reserves-=tax
        deposits-=tax
        placement=pay+due-exchanged-treasury
        bridge=placement
        reserves+=bridge
        assert reserves>=placement
        reserves-=placement
        treasury+=placement
        bank+=placement
        # Fed rollover retires old and buys equal new face. No net cash.
        issued.append(placement+exchanged)
        treasury-=due-exchanged
        bank-=due-exchanged
        reserves+=due-exchanged
        assert treasury>=pay
        treasury-=pay
        reserves+=pay
        deposits+=pay
        assert reserves>=bridge
        reserves-=bridge
        bought=placement if fed else 0
        bank-=bought
        central+=bought
        reserves+=bought
        assert treasury==0 and min(bank,central,reserves)>=0
        assert sum(issued[-13:])==bank+central==4*(t+1)
        assert reserves+bank-80==deposits-280==4*(t+1)
        yield [t,fed,due,exchanged,placement,bridge,bought,bank,central,reserves,deposits]
with open('data/rollover.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('week fed maturity exchange placement bridge resale bankBills fedBills reserves deposits'.split())
    for a,b in zip(path(False),path(True)):
        assert a[2]==b[2] and a[-1]==b[-1] and a[7]+a[9]==b[7]+b[9]
        assert auction(Q(a[-1]),140)==auction(Q(b[-1]),140)
        w.writerows([a,b])
        if a[0] in [0,13,26,39]:print(a,b)
# Isolated post-swap channels. Increment relative to $8 orders. Each
# funded by a loan, interest dividend or spending of liquid savings.
for channel,(keep,swap) in dict(equal=(0,0),collateral=(4,0),liquidity=(0,4),
                                interest=(1,0),credit=(0,2),preference=(2,0)).items():
    prices=[auction(Q(8+x),8,Q(1)) for x in (keep,swap)]
    assert sign(prices[1]-prices[0])==sign(swap-keep)
    print(channel,'hold/reserve quote',*prices)
for x in [0,1]:
    try: auction(Q(0 if x else 10),x)
    except AssertionError:pass
    else:raise ValueError('zero permitted')
print('zero budget or capacity rejected')
