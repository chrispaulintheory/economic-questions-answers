"""Post-freeze self-audit. Do not refit to observed results."""
from paths import simulate,mx,crossing
import csv
def regime(p,field):
    x=[1]+[r[field] for r in p]
    return max(100*(b/a-1) for a,b in zip(x,x[12:]))
with open('models/forecast-scenarios/sensitivity.csv','w') as out:
    w=csv.writer(out);w.writerow('k f structural_policy extension peak_quote first7 rollingFX rollingPrice credit_loss peakService finalB finalR'.split())
    for k in (0,5.3,30.3,30.4,40,60):
        for f in (.1,.5,1):
            for policy in ('market','cap','money','defend'):
                for tax in (0,.5,1):
                    p=simulate(k=k,flight=f,policy=policy,tax=tax)
                    row=[k,f,policy,tax,mx(p,'yield10'),crossing(p,'yield10',7),regime(p,'fx'),regime(p,'level'),mx(p,'leverageLoss'),mx(p,'runRate'),p[-1]['bonds'],p[-1]['reserves']]
                    w.writerow(row)
                    if tax==1 and k in (5.3,60) and f in (.1,1):print(*[round(v,3) if type(v)==float else v for v in row])
                    if policy=='cap':assert mx(p,'yield10')<=4
                    if policy=='market' and tax==0:assert mx(p,'yield10')==4
print('216 matched settings, bounds checked')
# Narrower dealer exposure and hedge test by independent analytical valuation
for y in (4,7,10):
    for duration in (1,5,10):
        print(y,duration,'loss in equity points, E7 / niche / half-hedged niche',*[round(100*lev*(1-(1.0182/(1+y/100))**duration),2) for lev in (172.9/1578.984,1.5,.75)])
