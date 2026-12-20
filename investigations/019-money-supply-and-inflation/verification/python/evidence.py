"""Annual US levels and changes, expanding forecasts and international stress tests."""
from collections import defaultdict, Counter
from statistics import mean, correlation
from math import log, log1p, sqrt
import csv, itertools
def save(name,header,rows):
    with open('data/'+name+'.csv','w',newline='') as out:
        w=csv.writer(out,lineterminator='\n')
        w.writerow(header.split())
        for row in rows:
            w.writerow([round(x,8) if isinstance(x,float) else x for x in row])
def sample(name):
    with open('data/'+name+'.csv') as f:
        it=csv.reader(f)
        next(it)
        yield from it
raw=defaultdict(dict)
for s,d,v in sample('us'):
    assert d not in raw[s]
    raw[s][d]=float(v)
S='CURRSL BOGMBBM BOGMBASE DEMDEPSL M2SL GDP GDPC1 GDPDEF CPIAUCSL PCEPI CPIENGSL TCU MTSDS133FMS'.split()
A={}
for t in range(1959,2025):
    a=A[t]={}
    for s in S:
        vs=[v for d,v in raw[s].items() if int(d[:4])==t]
        if s=='MTSDS133FMS' and t<1981: continue
        if s=='TCU' and t<1967: continue
        assert len(vs)==(4 if s.startswith('GDP') else 12),(s,t,len(vs))
        a[s]=sum(vs)/1000 if s=='MTSDS133FMS' else mean(vs)
    a['implicit']=100*a['GDP']/a['GDPC1']
    a['residualV']=a['GDP']/a['M2SL']
S+=['implicit','residualV']
save('annual','year '+' '.join(S),([t]+[a.get(s) for s in S] for t,a in A.items()))
G={t:{s:100*log(a[s]/A[t-1][s]) for s in S if s not in ('TCU','MTSDS133FMS')}
   for t,a in A.items() if t>=1960}
for t,g in G.items():
    assert abs(g['implicit']-(g['M2SL']+g['residualV']-g['GDPC1']))<1e-9
print('Annual log points except utilization level and Treasury calendar balance $bn')
print('year',' '.join(S))
for t,g in G.items():
    if 2007<=t<=2013 or t>=2019:
        print(t,*['%.2f'%g.get(s,A[t][s]) for s in S])
print('sign failures: m>0,p<=0 / m<=0,p>0. lag 0,1,2. Pearson r at each lag')
for m,p in itertools.product(S[:5],S[7:10]):
    line=[]
    for j in range(3):
        x,y=zip(*[(G[t-j][m],G[t][p]) for t in G if t-j in G])
        line.append('%d/%d %.3f'%(sum(i>0>=v for i,v in zip(x,y)),sum(i<=0<v for i,v in zip(x,y)),correlation(x,y)))
    print(m,p,*line)
print('start end M2 real excess implicit V; log points/year')
for lo in range(1960,2021,10):
    hi=min(2024,lo+10)
    m,y,p,v=[100*log(A[hi][s]/A[lo][s])/(hi-lo) for s in ('M2SL','GDPC1','implicit','residualV')]
    print(lo,hi,*['%.3f'%u for u in (m,y,m-y,p,v)])
# OLS via centered sums, first residualize second regressor against first.
def predict(t):
    def row(i):
        return G[i-1]['CPIAUCSL'],G[i-1]['M2SL'],G[i]['CPIAUCSL']
    x,z,y=zip(*(row(i) for i in range(1961,t)))
    def slope(u,v):
        a,b=mean(u),mean(v)
        return sum((i-a)*(j-b) for i,j in zip(u,v))/sum((i-a)**2 for i in u)
    b,d=slope(x,y),slope(x,z)
    r=[j-mean(z)-d*(i-mean(x)) for i,j in zip(x,z)]
    c=slope(r,y)
    X,Z,Y=row(t)
    f=mean(y)+b*(X-mean(x))
    residual=[h-mean(y)-b*(i-mean(x))-c*k for h,i,k in zip(y,x,r)]
    assert max(abs(sum(i*j for i,j in zip(residual,col))) for col in (x,z,[1]*len(x)))<1e-8
    return t,Y,f,f+c*(Z-mean(z)-d*(X-mean(x))),c
F=list(map(predict,range(1990,2025)))
save('forecasts','year CPI AR AR_M2 M2_coefficient',F)
for l,h in ((1990,2024),(2007,2013),(2019,2024),(1990,2019)):
    print('RMSE',l,h,*[round(sqrt(mean((r[1]-r[k])**2 for r in F if l<=r[0]<=h)),4) for k in (2,3)])
print('maximum annual mean published vs matched deflator level gap',max(abs(a['implicit']-a['GDPDEF']) for a in A.values()))
W=defaultdict(dict)
for c,name,t,*vals in sample('world'):
    W[c][int(t)]=[float(x) if x and float(x)>-100 else None for x in vals]
def episodes(kind,threshold,n):
    out=[]
    for c in sorted(W):
        years=[t for t,row in W[c].items() if row[kind]!=None and row[kind]>=threshold]
        for _,g in itertools.groupby(enumerate(years),lambda pair:pair[1]-pair[0]):
            ts=[t for _,t in g]
            if len(ts)<n:continue
            def avg(k):
                vals=[W[c][i][k] for i in ts]
                return None if None in vals else mean(100*log1p(x/100) for x in vals)
            m,p,y=map(avg,range(3))
            e=None if None in (m,y) else m-y
            out.append([c,ts[0],ts[-1],len(ts),m,p,y,e,None if None in (p,e) else p-e])
    return out
print('WDI reported economies',len(W),'usable fields',*[sum(row[i]!=None for rows in W.values() for row in rows.values()) for i in range(3)])
for th,n in [(25,5),(20,5),(25,10),(50,5)]:
    for k in [1,0]:
        es=episodes(k,th,n)
        good=[r for r in es if r[-1]!=None]
        print('screen',('money','CPI')[k],th,n,'spells/complete/excess<=0/cpi<=0/mean abs gap/median abs gap/within 10',
              len(es),len(good),sum(r[7]<=0 for r in good),sum(r[5]<=0 for r in good),
              *([round(f(abs(r[-1]) for r in good),2) for f in (mean,__import__('statistics').median)] if good else []),
              sum(abs(r[-1])<=10 for r in good))
        if th==25 and n==5:
            save(('money','prices')[k]+'-spells','iso start end count m p y excess gap',es)
            if k:
                for row in good:print(*[round(x,2) if isinstance(x,float) else x for x in row])
# Disjoint five-year blocks regardless of outcome. No pooling as independent trials.
blocks=[]
for c in sorted(W):
    for t in range(1960,2025,5):
        vs=[W[c].get(i,[None]*3) for i in range(t,t+5)]
        if any(None in r for r in vs): continue
        m,p,y=[mean(100*log1p(x/100) for x in col) for col in zip(*vs)]
        blocks.append((c,t,m,p,y,m-y,p-m+y))
save('blocks','iso start m p y excess gap',blocks)
for l,h in [(-1000,10),(10,25),(25,10000),(-1000,10000)]:
    b=[r for r in blocks if 100*log1p(max(-99.99,l)/100)<=r[3]<100*log1p(h/100)]
    x,y=zip(*[(r[5],r[3]) for r in b])
    mx,my=mean(x),mean(y)
    print('geometric CPI bin',l,h,len(b),'positive excess',sum(i>0 for i in x),'r, slope, MAE',
          round(correlation(x,y),3),round(sum((i-mx)*(j-my) for i,j in zip(x,y))/sum((i-mx)**2 for i in x),3),round(mean(abs(r[-1]) for r in b),2))
# Exploratory reverse screen on sustained *excess* growth, plus 20-year checks.
for threshold in [0,100*log1p(.25)]:
    spells=[]
    for c in sorted(W):
        ts=[t for t,(m,p,y) in W[c].items() if m!=None and y!=None and 100*log((100+m)/(100+y))>threshold]
        for _,items in itertools.groupby(enumerate(ts),lambda pair:pair[1]-pair[0]):
            years=[t for _,t in items]
            if len(years)<5:continue
            ps=[W[c][t][1] for t in years]
            avg=None if None in ps else mean(100*log1p(v/100) for v in ps)
            spells.append((c,years[0],years[-1],avg))
    values=[r[-1] for r in spells if r[-1]!=None]
    print('excess>',round(threshold,2),'n complete nonpositive CPI minimum',len(spells),len(values),sum(p<=0 for p in values),min(values))
    print('exceptions',[s for s in spells if s[-1]!=None and s[-1]<=0])
for lo in (1960,1980,2000):
    span=range(lo+1,lo+21)
    print('20y US',lo,'excess, implicit',mean(G[t]['M2SL']-G[t]['GDPC1'] for t in span),mean(G[t]['implicit'] for t in span))
for k in [0,1]:
    good=[r for r in episodes(k,25,5) if r[-1]!=None]
    print('screen',k,'other growth also >=25% geometric',sum(r[5-k]>=100*log1p(.25) for r in good),'of',len(good))
