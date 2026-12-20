"""Monthly forward stress. Units bn dollars, percentage points. No future observations."""
import csv,json,math,datetime as dt
from pathlib import Path
fiscal={int(r['fy']):{k:int(v) for k,v in r.items()} for r in csv.DictReader(open('data/fiscal.csv'))}
raw=json.load(open('data/maturities.json'))['data']
start='2011-12-19'
buckets={}
for r in raw:
    d=r['maturity_date']
    if d=='null' or r['outstanding_amt']=='null':continue
    t=dt.date.fromisoformat(d)
    m=(t.year-2011)*12+t.month-12+(t.day>19)
    n=float(r['outstanding_amt'])/1000
    c=float(r['interest_rate_pct']) if r['interest_rate_pct']!='null' else 0
    a,b=buckets.get(m,(0,0))
    buckets[m]=a+n,b+n*c/100
def date(m):return f'{2012+(m-1)//12}-{(m-1)%12+1:02}-19'
# Keep constant the face due before the forecast by replacing at one year.
early=sum(a for m,(a,b) in buckets.items() if m<=0)
total=sum(a for a,b in buckets.values())
assert abs(total-9869.796287216)<1e-6
scale=(10389.958-1673.475)/total
def due(m):
    a,b=buckets.get(m,(0,0))
    return [scale*(a+(early if m==12 else 0)),scale*(b+(.0011*early if m==12 else 0))]
initial=sum(due(m)[0] for m in range(1,401))
coupon=sum(due(m)[1] for m in range(1,401))
assert abs(initial-8716.483)<1e-6
def path(k=5.3,tax=1,policy='market',flight=.1,shock=0,slump=0,short=.3,reference=None,feedback=1,accrue=.0,anchor=0,price=1):
    # Precommitted reference has no adverse response, same known term structure.
    b=initial; reserves=1612.669; bill=coupon; y=15190.; expected=0.; fx=1.; P=1.
    new={}; rows=[]; cum=0; lag=0;loss=0; gap=0; old=0
    for m in range(1,62):
        fy=int(date(m)[:4])+(int(date(m)[5:7])>=10)
        f=fiscal[fy]; ref=reference[m-1] if reference else None
        g=100*((f['gdp']/fiscal[fy-1]['gdp'])-1)
        base=[2.52,3.07,3.90,4,4,4][fy-2012]
        # excess opening bond ratio relative to anticipated path
        x=100*(b/y-ref['open']/ref['Y0']) if ref else 0
        premium=k*(x+anchor)/100+shock+expected+lag
        shadow=max(.01,base+premium)
        back=policy=='cap' and shadow>4
        money=policy=='money' or back or policy=='defend'
        quote=min(4,shadow) if back else shadow
        rate=.25+(1.5*max(0,expected) if policy=='defend' else 0)+accrue
        # monthly desired exchange and money adjustment, relative to original reserves
        excess=max(0,100*(reserves-1612.669)/y-1)
        dep=flight*excess+.4*expected-.8*(rate-.25)
        pi=2+.16*dep+.18*flight*excess+.25*expected
        expected=.8*expected+.2*(pi-2)
        real=g-2+tax*.3*f['extension']/f['gdp']*100-feedback*(.35*max(0,quote-base)+.1*max(0,dep)+.25*(rate-.25)+gap)-slump
        nxt=y*math.exp((pi+real)/1200)
        # realized revenue shift against unshocked path, no costless tax windfall assumed ex ante
        revloss=.2*(ref['Y']-nxt)*feedback if ref else 0
        primary=(f['deficit']-f['interest']+tax*f['extension']+revloss)/12
        interest=(bill+reserves*rate/100)/12
        a,c=due(m); old+=a
        u,v=new.pop(m,(0,0)); face=a+u
        need=primary+interest+face
        # if surplus beyond maturity, retire reserves
        issue=0 if money else max(0,need)/price
        made=need-issue*price
        shortRate=max(.01,rate+.35*(quote-base))
        for length,w,q in [(12,short,shortRate),(120,1-short,quote)]:
            d,e=new.get(m+length,(0,0))
            new[m+length]=d+issue*w,e+issue*w*q/100
        before=b+reserves
        bb=b-face+issue; rr=reserves+made
        assert min(bb,rr)>=-1e-7
        assert abs(bb+rr-before-primary-interest-issue*(1-price))<1e-7
        nextbill=bill-c-v+issue*(short*shortRate+(1-short)*quote)/100
        assert abs(nextbill-sum(z[1] for i,z in new.items())-sum(due(i)[1] for i in buckets if i>m))<1e-6
        loss=100*(1-(1+(quote-1.82)/100/1.0182)**(-5))
        # leveraged niche exposure/equity 1.5 under unhedged stress
        lag=.04*max(0,loss*1.5-20) if feedback else 0
        gap=.06*max(0,loss*1.5-20) if feedback else 0
        fx*=math.exp(dep/1200);P*=math.exp(pi/1200)
        cum+=face
        rows.append(dict(month=m,date=date(m),open=b,Y0=y,x=x,shadow=shadow,yield10=quote,ior=rate,
            shortRate=shortRate,oldPct=100*old/initial,due=face,gross=need,issue=issue,created=made,
            service=interest,runRate=interest*12,eff=interest*1200/before,primary=primary,revloss=revloss,
            growth=real,pi=pi,fx=fx,level=P,Y=nxt,bonds=bb,reserves=rr,leverageLoss=1.5*loss,
            cumulativeDue=cum,premium=quote-base,cap=back))
        y,b,reserves,bill=nxt,bb,rr,nextbill
    return rows
reference=path(k=0,tax=0,feedback=0)
def simulate(**kw):return path(reference=reference,**kw)
cases={'scheduled':dict(tax=0),'elastic':dict(k=0),'central':{},'small':dict(k=3),'short':dict(short=.8),
    'amplify':dict(k=40),'fast':dict(k=60),'cap':dict(k=60,policy='cap'),
    'money':dict(policy='money',k=0),'flight':dict(policy='money',flight=1,k=0),
    'defend':dict(policy='defend',flight=1,k=0),'safeSlump':dict(slump=4,shock=-1),
    'safeBase':dict(slump=4,shock=-1,tax=0),'shock':dict(shock=3),'shockBase':dict(shock=3,tax=0),
    'surprise':dict(anchor=2),'discount':dict(price=.99),'fixed':dict(k=60,feedback=0),
    'premium':dict(k=75),'paid':dict(policy='money',k=0,accrue=3)}
def mx(p,key):return max(r[key] for r in p)
def crossing(p,key,cut):
    return next((r['date'] for r in p if r[key]>=cut),'-')
if __name__=='__main__':
    print('unscaled $bn initial, already due, scheduled from Dec20 to Jan19 2017',total,early,sum(a for i,(a,b) in buckets.items() if 1<=i<=61))
    print('by date (unscaled cumulative, scaled, old share)',initial,coupon)
    for m in (1,9,12,21,33,45,57,61):
        print(date(m),sum(a for i,(a,b) in buckets.items() if 1<=i<=m),sum(due(i)[0] for i in range(1,m+1)),reference[m-1]['oldPct'])
    print('case maxYld first7 maxI finalI last12I maxPi minReal endFX endGDP finalB endR maxLoss cumMaturity')
    for name,params in cases.items():
        p=simulate(**params)
        with open('models/forecast-scenarios/'+name+'.csv','w') as f:
            w=csv.DictWriter(f,p[0]);w.writeheader();w.writerows(p)
        print(name,round(mx(p,'yield10'),3),crossing(p,'yield10',7),*[round(z,3) for z in
              (mx(p,'runRate'),p[-1]['runRate'],sum(r['service'] for r in p[-12:]),mx(p,'pi'),min(r['growth'] for r in p),p[-1]['fx'],p[-1]['Y'],p[-1]['bonds'],p[-1]['reserves'],mx(p,'leverageLoss'),p[-1]['cumulativeDue'])])
    for k in ['central','fast','cap','flight','defend']:
        p=simulate(**cases[k])
        print(k,'FY, yield, service ann., GDP, pi, FX')
        for r in p[8::12]+[p[-1]]:print(r['date'],*[round(r[z],2) for z in ('yield10','runRate','Y','pi','fx')])
    summary={'initial':initial,'coupon':coupon,'schedule':[due(i) for i in range(1,62)],'fiscal':fiscal,'ref':[[r['open']/r['Y0'],r['Y']] for r in reference]}
    Path('website/inputs.js').write_text('const inputs='+json.dumps(summary)+';\n')
