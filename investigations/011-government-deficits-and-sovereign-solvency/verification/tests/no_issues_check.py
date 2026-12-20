"""Audit saved scenarios without importing either simulator. Run from the investigation root."""
import csv,math
from decimal import Decimal as D
from collections import defaultdict

def close(a,b):
    assert abs(float(a)-float(b)) < 1e-7,(a,b)

def key(r):
    return (r['spec'],int(r['extension']),float(r['f']))

panel={key(r):r for r in csv.DictReader(open('models/zero-rate-summary.csv'))}
assert len(panel)==110
months=defaultdict(list)
for r in csv.DictReader(open('models/zero-rate-months.csv')):
    months[key(r)].append(r)
assert len(months)==18
for k,rows in months.items():
    assert len(rows)==61
    b=D(0) if k[0]=='no_stock' else D('8716.483')
    h=D('1612.669')
    price=[]
    currency=[]
    for row in rows:
        assert D(row['issue'])==D(row['ior'])==0
        h+=D(row['primary'])+D(row['service'])+D(row['due'])
        b-=D(row['due'])
        close(h,row['reserves'])
        close(b,row['bonds'])
        price.append(D(row['pi']))
        currency.append(D(row['dep']))
    # Recreate growth directly from annualized log flows instead of the level series.
    for stream,target,sign in [(price,'peakAnnualPrice',1),(currency,'peakDollarFall',-1)]:
        z=max(sum(stream[t-12:t]) for t in range(12,len(rows)+1))
        close(sign*100*math.expm1(sign*float(z)/1200),panel[k][target])
for k,r in panel.items():
    close(D(r['net'])+D(r['principal']),D(r['closingH'])-D('1612.669'))
    close(D(r['principal'])+D(r['closingB']),0 if k[0]=='no_stock' else D('8716.483'))
for tax in (0,1):
    for f in (0,.1,.25,.5,1):
        assert float(panel['runoff',tax,f]['peakDollarFall'])<20
for spec,f,expected in [('runoff',.5,4.33),('full_swap',.5,9.61),('no_stock',.5,3.62),
                        ('runoff',1,6.11),('weaker_pass',1,4.92),('fixed_expect',1,5.02)]:
    assert round(float(panel[spec,1,f]['peakAnnualPrice']),2)==expected
assert panel['runoff',1,1]['first6']=='2015-03-19'
assert panel['runoff',0,1]['first6']=='-'
print('110 final balances and 18 x 61 monthly records verified. Price and FX maxima reproduced by log sums. Selected figures and crossings agree.')
