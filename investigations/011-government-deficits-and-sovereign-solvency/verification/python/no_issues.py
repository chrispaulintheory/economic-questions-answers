"""011 follow-up. From the investigation root use python3 -B verification/python/no_issues.py.
No live data. Fixed original cash calendar. Money and rates are USD bn and annual percentage points.
"""
from math import exp, isclose
from pathlib import Path
from itertools import product
import csv
import paths as base

def same(a,b):
    assert isclose(a,b,rel_tol=0,abs_tol=1e-7),(a,b)

def annual(rows, name, inverse=False):
    levels=[1.]+[row[name] for row in rows]
    return [(100*(1-a/b) if inverse else 100*(b/a-1)) for a,b in zip(levels,levels[12:])]

def hits(rows, vals, cutoff):
    return next((r['date'] for r,v in zip(rows[11:],vals) if v>=cutoff),'-')

# Direct change only in frozen simulator. It uses .25 + accrue, so -.25 sets zero.
def frozen(tax,f):
    p=base.simulate(k=0,tax=tax,policy='money',accrue=-.25,flight=f)
    for r in p:
        assert r['issue']==r['ior']==0
        same(r['created'],r['gross'])
    return p

# Pre-existing liabilities as of the forecast. Derive payments independently from the
# contract CSV-equivalent, then check against the original scaled monthly cohorts.
from decimal import Decimal as D
import json
book=json.loads(Path('data/maturities.json').read_text())['data']
lines=[r for r in book if 'null' not in (r['outstanding_amt'],r['maturity_date'])]
scale=D('8716.483')/sum(D(r['outstanding_amt']) for r in lines)
cash=[]
for i in range(1,62):
    cutoff=base.date(i)
    prev=base.date(i-1) if i>1 else '2011-12-19'
    face=interest=D(0)
    for r in lines:
        mat=r['maturity_date']
        c=D(r['interest_rate_pct']) if r['interest_rate_pct']!='null' else D(0)
        if mat<='2011-12-19':
            mat,c='2012-12-19',D('.11')
        units=D(r['outstanding_amt'])*scale
        if prev<mat<=cutoff:
            face+=units
        if prev<mat:
            interest+=units*c/1200
    same(float(face),base.due(i)[0])
    cash.append((float(face),float(interest)))

# Matched ablation. No rate, shadow yield, bond mark, nominal funding test or forced shock.
# Old bonds mature once or start absent. All balances prior to the window are assumed desired.
def clean(tax,f,legacy=True,weight=0,pt=.16,direct=.18,adapt=.2,fxdrag=.1,receipt=.2,buffer=1):
    assert legacy or weight==0
    y=ref=15190.
    b=8716.483 if legacy else 0.
    h=1612.669
    deficits=redemptions=expected=0.
    price=fx=1.
    rows=[]
    for i,(due,coupon) in enumerate(cash,1):
        if not legacy:
            due=coupon=0.
        day=base.date(i)
        fy=int(day[:4])+(day[5:7]>='10')
        a=base.fiscal[fy]
        g=100*(a['gdp']/base.fiscal[fy-1]['gdp']-1)
        u=tax*a['extension']
        ref*=exp(g/1200)
        # Keep net deficits separate from redemption of existing principal.
        z=max(0.,100*(deficits+weight*redemptions)/y-buffer)
        d=f*z+.4*expected
        pi=2+pt*d+direct*f*z+.25*expected
        expected=(1-adapt)*expected+adapt*(pi-2)
        real=g-2+.3*100*u/a['gdp']-fxdrag*max(d,0)
        y*=exp((real+pi)/1200)
        primary=(a['deficit']-a['interest']+u+receipt*(ref-y))/12
        delta=primary+coupon
        before=h+b
        b-=due
        h+=delta+due
        deficits+=delta
        redemptions+=due
        same((h+b)-before,delta)
        same(h-1612.669,deficits+redemptions)
        assert min(h,b,y)>=0
        price*=exp(pi/1200)
        fx*=exp(d/1200)
        rows.append(dict(date=day,primary=primary,service=coupon,due=due,issue=0,ior=0,
                     created=delta+due,bonds=b,reserves=h,net=deficits,swap=redemptions,
                     z=z,dep=d,pi=pi,growth=real,Y=y,fx=fx,level=price))
    return rows

def summarize(rows):
    p=annual(rows,'level')
    x=annual(rows,'fx',True)
    last=rows[-1]
    return dict(net=sum(r['primary']+r['service'] for r in rows),coupons=sum(r['service'] for r in rows),
                principal=sum(r['due'] for r in rows),closingH=last['reserves'],closingB=last['bonds'],
                peakAnnualPrice=max(p),first6=hits(rows,p,6),peakDollarFall=max(x),first20=hits(rows,x,20))

def save(path,rows):
    with open(path,'w',newline='') as out:
        w=csv.DictWriter(out,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

specs={'runoff':{},'no_stock':dict(legacy=False),'quarter_swap':dict(weight=.25),
       'full_swap':dict(weight=1),'weaker_pass':dict(pt=.05),'fx_only':dict(pt=.05,direct=0),
       'fixed_expect':dict(adapt=0),'exports':dict(fxdrag=-.1),
       'fixed_tax':dict(receipt=0),'large_buffer':dict(buffer=5)}

if __name__=='__main__':
    panel=[]
    examples=[]
    for spec,tax,f in product(['original_zero',*specs],[0,1],[0,.1,.25,.5,1]):
        p=frozen(tax,f) if spec=='original_zero' else clean(tax,f,**specs[spec])
        assert len(p)==61
        for r,(mat,j) in zip(p,cash):
            same(r['due'],0 if spec=='no_stock' else mat)
            same(r['service'],0 if spec=='no_stock' else j)
            assert r['ior']==r['issue']==0
        s=summarize(p)
        same(s['net']+s['principal'],s['closingH']-1612.669)
        if f==0 and spec!='original_zero':
            same(s['peakAnnualPrice'],100*(exp(.02)-1))
            same(s['peakDollarFall'],0)
        panel.append(dict(spec=spec,extension=tax,f=f,**s))
        if spec in ['runoff','no_stock','full_swap'] and f in (0,.5,1):
            examples.extend(dict(spec=spec,extension=tax,f=f,**r) for r in p)
    save('models/zero-rate-summary.csv',panel)
    save('models/zero-rate-months.csv',examples)
    print(len(panel),'x 61 months. No new issues, no reserve interest. All principal and coupon checks passed.')
    print('spec extension f | net coupons principal closingH closingB peakPrice first6 peakDollarFall first20')
    for r in panel:
        if r['spec'] in ['runoff','no_stock','full_swap','original_zero'] or (r['extension'] and r['f']==1):
            print(*(round(v,4) if type(v)==float else v for v in r.values()))
    # First observed crossing on a bounded grid. Do not assume global monotonicity.
    for label,opts in specs.items():
        for tax in (0,1):
            found=[None,None]
            for n in range(201):
                p=clean(tax,n/100,**opts)
                for ix,(v,c) in enumerate(((annual(p,'level'),6),(annual(p,'fx',True),20))):
                    if found[ix] is None and max(v)>=c:
                        found[ix]=(n/100,hits(p,v,c))
            print('first f on 0:.01:2 grid and month for 6% price, 20% dollar fall',label,tax,*found)
    # Independent one-year, collateral and importer checks detailed in the note.
    print('FY16 expansion (%), first round at 1/3 (%), spend multiplier for price screen (0/2% slack)')
    print(100*414/19110,100*138/19110,*[((1.06/1.02)*(1+u)-1)*19110/414 for u in (0,.02)])
    print('Treasury share of Feb 2011 tri-party collateral (%)',100*(491.03+46.02)/1641.25)
    print('Unhedged imported cost increase at 20% dollar fall, pass-through 100/20%, firm buffer, bank exposure boundary')
    print(*[15*(1/.8-1)*a for a in (1,.2)],100-77-15-5,.25/.4)
    assert 15*(1/.8-1)>3>15*(1/.8-1)*.2
    print('Liquidity restored by full payout on 100 par posted against 98. Post-repayment cash',100-98)
    # Conditional private credit link. A frozen USD revenue business cannot adjust for one billing cycle.
    for weight in (0,.25,1):
        for tax in (0,1):
            for f in (.5,1,1.5):
                p=clean(tax,f,weight=weight)
                stress=annual(p,'fx')
                first=next((row['date'] for row,z in zip(p[11:],stress) if 15*z/100>3),'-')
                print('w tax f peakInputCostPct firstGapFull firstGapLow',weight,tax,f,round(max(stress),3),first,
                    next((row['date'] for row,z in zip(p[11:],stress) if .2*15*z/100>3),'-'))
    print('All zero-rate follow-up checks passed')
