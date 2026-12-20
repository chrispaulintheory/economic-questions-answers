from itertools import product
import csv
# Identical need 100 due and 20 opening, 90 available face before statutory cap.
def test(direct=True,ceiling=False,approve=True,support=False,stress=True):
    # expected repayment if direct or guaranteed. Otherwise coordination on low or high bid
    q=1 if direct or support or not stress else .8
    face=min(90,60 if ceiling else 90)
    proceeds=face*q
    gap=max(0,80-proceeds)
    draw=gap if direct else 0
    paid=approve and draw>=gap
    return q,face,proceeds,gap,draw,paid
with open('models/monetary-unions/controls.csv','w') as out:
    w=csv.writer(out);w.writerow('direct ceiling approval guarantee panic price face proceeds gap draw paid'.split())
    for t in product([False,True],repeat=5):
        r=test(*t);w.writerow((*t,*r))
        assert r[-1]==(t[2] and (t[0] or (not t[1] and (t[3] or not t[4]))))
        if t[2] and t[4]:print(t,r)
for name,opening,net,cap in [('household',20,-4,8),('firm',20,-5,10),('local',20,-2,0),('foreign',20,-4,0)]:
    first=(opening+cap)//(-net)+1
    assert opening+cap+first*net<0<=opening+cap+(first-1)*net
    print(name,'miss',first)
# Common dollars, changed contractual delivery
for fx,peg in product((0,12),(0,10)):
    need=fx+peg
    available=7+3
    print('fx debt, conversions, shortfall',fx,peg,max(0,need-available))
    assert (need<=available)==(fx==0)
for m in [1,7,12,24,61]:
    r=list(csv.DictReader(open('models/forecast-scenarios/central.csv')))[m-1]
    n=float(r['gross'])
    print('matched month',m,'need',n,'gap if market supplies 80%, ceiling 90%, both, backstop',n*.2,n*.1,n*.2,0)
