"""First detected crossings on declared grids. No distribution over inputs."""
from paths import *
def longest(p,cut):
    n=best=0
    for r in p:
        n=n+1 if r['yield10']>=cut else 0
        best=max(best,n)
    return best
def peak(p,key):
    if key in ('fx','level','real'):
        v=[1]+[r[key] if key!='real' else r['Y']/15190/r['level'] for r in p]
        seq=[100*(b/a-1) for a,b in zip(v,v[12:])]
        return max(seq) if key!='real' else min(seq)
    return mx(p,key)
for name,kw in cases.items():
    p=simulate(**kw)
    print(name,'max rolling depreciation, inflation, min real, months>=7, max premium',*[round(x,3) for x in (peak(p,'fx'),peak(p,'level'),peak(p,'real'),longest(p,7),mx(p,'premium'))])
for key,den,n,params,tests in [
    ('k',10,700,{},[('yield10',5.82),('yield10',6),('yield10',6.82),('yield10',7),('yield10',7.56),('premium',4),('leverageLoss',25),('runRate',600)]),
    ('k',10,700,{'feedback':0},[('yield10',7)]),
    ('k',10,700,{'short':.8},[('yield10',7)]),
    ('k',10,700,{'slump':2},[('yield10',7)]),
    ('shock',100,400,{},[('yield10',7)]),
    ('shock',100,400,{'tax':0},[('yield10',7)]),
    ('flight',1000,800,{'policy':'money','k':0},[('level',4),('level',6),('level',10),('fx',10),('fx',20),('fx',30),('yield10',7)])]:
    print(key,params)
    work=tests.copy()
    for j in range(n+1):
        p=simulate(**params,**{key:j/den})
        for field,c in work[:]:
            if peak(p,field)>=c:
                print(field,c,'first',j/den,'previous',round(peak(prev,field),5) if j else None,'here',round(peak(p,field),5))
                work.remove((field,c))
        if not work:break
        prev=p
    print('no hit through',n/den,work)
print('FX and prices for 12-month, annual constant log equivalent',[(x,100*math.log1p(x/100)) for x in (4,6,10,20,30)])
print('additional $bn annual run rate, +518bp on initial maturities only')
for m in (1,12,24,61):print(m, .0518*sum(due(i)[0] for i in range(1,m+1)))
print('Laubach approx normal intervals',[(v-1.96*v/t,v+1.96*v/t) for v,t in ((.29,10.83),(.053,5.52))])
print('E1',[(f,fiscal[f]['public']-fiscal[f-1]['public']-fiscal[f]['deficit']) for f in range(2012,2018)])
print('E4',74.206867/21.0000574,'E7',10.4/.064+10.4, (10.4/.064+10.4)/1578.984)
print('five year zeros')
for q in (6,7,7.56):
    loss=1-(1.0182/(1+q/100))**5
    print(q,loss,'exposure/equity thresholds',*[x/loss for x in (.1,.25,.5)],'direct loss',loss*172.9)
print('required fiscal news for +300bp',3/.053,3/.29,'tax effect FY16',414/19110*100*.29)
print('bank fixed case, repo collateral, loss',100*(1.0182/1.07)**5,90-80*(1.0182/1.07)**5)
print('reference 0/8 independent upper',1-.05**(1/8),'7/36',7/36)
