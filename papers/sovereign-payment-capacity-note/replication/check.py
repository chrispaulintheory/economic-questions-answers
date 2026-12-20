"""Offline reproduction. All Treasury cash values are millions of USD except where noted."""
import csv
from decimal import Decimal as D, ROUND_HALF_UP
from itertools import accumulate, product
from statistics import median
from datetime import date
from collections import Counter
from fractions import Fraction as F

rows={}
with open('daily.csv') as src:
    for d,c,e,i,r in list(csv.reader(src))[1:]:
        assert d not in rows
        rows[d]=tuple(map(int,(c,e,i,r)))
assert len(rows)==241 and sorted(rows)==list(rows)
assert all(x[1]==y[0] for x,y in zip(rows.values(),list(rows.values())[1:]))
assert rows['2011-03-31']==(59201,111203,221299,160628)
assert rows['2011-12-15']==(25651,106625,192882,147350)
def billions(millions):
    if millions is None:
        return 'n.a.'
    return str((D(millions.numerator)/D(millions.denominator)/1000).quantize(D('0.01'), rounding=ROUND_HALF_UP))
table=[]
for portion in (F(1,10),F(1,4),F(1,2),F(3,4),F(1)):
    delta={d:portion*i-e for d,(c,e,i,r) in rows.items()}
    pos=sorted(x for x in delta.values() if x>0)
    assert all(abs(x)>F(1,2)*(1+portion) for x in delta.values())
    print('withdrawal share, negative closes, median positive, max positive, min distance to zero (USD m)',
          portion,len(pos),float(median(pos)) if pos else None,float(max(pos,default=0)),float(min(map(abs,delta.values()))))
    table.append((int(100*portion),len(pos),billions(median(pos) if pos else None),billions(max(pos,default=F(0)))))
assert table == [(10,0,'n.a.','0.00'),(25,9,'5.95','13.61'),(50,28,'20.69','41.89'),
                 (75,44,'36.86','72.66'),(100,56,'56.84','110.10')]
print('Table 2. Percent, dates, median, maximum in billions',table)
assert len(pos)==56 and max(pos)==110096
print('Peak day',max(delta,key=delta.get))
print('Days negative by weekday, Monday = 0',sorted(Counter(date.fromisoformat(d).weekday() for d,v in delta.items() if v>0).items()))
for k in [0,25000,50000,100000,110096]:
    print('At cap',k,'number of day-end deficits exceeding cap',sum(v>k for v in delta.values()))
print('With redemptions also excluded, negative close count (different contracts)',
      sum(i>e+r for _,e,i,r in rows.values()))
print('December 15, Fed account. Residual using reported totals, USD m',25651+242822-161847-106625)
print('December 15, no debt receipts. Endpoint via closing, via flows, deficit upper bound',
      106625-192882,25651+242822-192882-161847,161847-25651)
# Published note terms from the auction result, not the entire daily issues line.
face=D(21000057400)
paid=face*(D('99.819684')/100+D('1.64835')/1000)
print('Dec 13 subtotal non-SOMA estimated settlement amount ($), naive closing residual ($m)',paid,106625-paid/1000000)
print('Dec 13 cover ratio',D(74206867000)/face)
with open('yields.csv') as src:
    rates=[(D(r['par10']),r['date']) for r in csv.DictReader(src)]
assert len(rates)==len(set(d for _,d in rates))==1000
assert all('2013-01-20'<=d<'2017-01-20' for _,d in rates)
print('Treasury ten-year proxy, N, minimum, maximum',len(rates),min(rates),max(rates))
assert max(rates)==(D('3.04'),'2013-12-31')

# Integer tests independent of proof scripts. Gap increments = dues minus other receipts.
def minimum(g,c):
    return max([0]+[v-c for v in accumulate(g)])
def simulate(g,c,k):
    used=0
    for x in g:
        d=max(x-c,0)
        if d+used>k:return False
        used+=d
        c+=d-x
        assert c>=0
    return True
count=0
for g in product(range(-2,3),repeat=3):
    for c,q,i,k in product(range(3),range(4),range(3),range(6)):
        for j,m in ((0,1),(0,2),(1,2),(1,3)):
            sale=[x-q*(t==j)+(q+i)*(t==m) for t,x in enumerate(g)]
            no=minimum(g,c)
            yes=minimum(sale,c)
            assert (yes<=k)==simulate(sale,c,k)
            assert (no<=k)==simulate(g,c,k)
            gaps=[x-c for x in accumulate(g)]
            pivotal=(all(v<=k for v in gaps[:j]) and k<max(gaps[j:m])<=k+q and
                     all(v+i<=k for v in gaps[m:]))
            assert pivotal==(yes<=k<no)
            if i==0: assert yes<=no
            count+=1
print('Independent schedule and maturity checks',count)
for g in ([0,80,-80],[0,80,0],[0,80,-3],[0,80,-90]):
    h=[g[0]-60,g[1],g[2]+65]
    print('No sale gaps, sale gaps, minimums',list(accumulate(g)),list(accumulate(h)),minimum(g,0),minimum(h,0))
print('All checks passed')
