"""Reprice by independent contract list, read posted cash and fiscal flows."""
import csv,glob,json,datetime,math
from decimal import Decimal as D
rows=json.load(open('data/maturities.json'))['data']
assets=[r for r in rows if r['maturity_date']!='null' and r['outstanding_amt']!='null']
assert len(assets)==315==len(set(r['security_class2_desc'] for r in assets))
def sumface(seq):return sum(D(r['outstanding_amt']) for r in seq)/1000
m=sumface(r for r in assets if '2011-12-19'<r['maturity_date']<='2017-01-19')
assert m==D('6400.84959466704')
print('315 unique outstanding lines, dated face',m)
def ck(x,y):assert math.isclose(x,y,abs_tol=1e-7,rel_tol=0),(x,y)
for file in sorted(glob.glob('models/forecast-scenarios/*.csv')):
    case=file.split('/')[-1].split('.')[0]
    if case=='sensitivity':continue
    w=.8 if case=='short' else .3
    price=.99 if case=='discount' else 1
    contracts=[]
    for r in assets:
        date=r['maturity_date']; rate=r['interest_rate_pct']
        q=0 if rate=='null' else float(rate)
        if date<='2011-12-19':date,q='2012-12-19',.11
        contracts.append((date,float(r['outstanding_amt'])/1000*8716.483/float(sumface(assets)),q))
    money=1612.669
    with open(file) as stream: p=list(csv.DictReader(stream))
    assert len(p)==61
    for j,row in enumerate(p):
        f=lambda key:float(row[key])
        date=row['date']
        assert date==datetime.date(2012+j//12,j%12+1,19).isoformat()
        ck(sum(a for _,a,q in contracts),f('open'))
        ck(sum(a for d,a,q in contracts if d<=date),f('due'))
        ck((sum(a*q for d,a,q in contracts)+money*f('ior'))/1200,f('service'))
        ck(f('primary')+f('service')+f('due'),f('created')+f('issue')*price)
        contracts=[t for t in contracts if t[0]>date]
        for delay,frac,rate in [(1,w,'shortRate'),(10,1-w,'yield10')]:
            contracts.append((str(int(date[:4])+delay)+date[4:],frac*f('issue'),f(rate)))
        money+=f('created')
        ck(money,f('reserves'))
        ck(sum(a for d,a,q in contracts),f('bonds'))
    print(case,'61 settlements and accruals reconciled')
