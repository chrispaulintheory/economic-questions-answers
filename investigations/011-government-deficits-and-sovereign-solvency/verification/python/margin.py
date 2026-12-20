"""Global one-auction collateral test applied to every monthly quote, not a second interest shock."""
import csv
def capacity(y,impact,cash=4,repo=80):
    v=(1.0182/(1+y/100))**5
    def proceeds(s):return (v-impact*s)*(80+.2*s)
    s=min(100,max(0,(.2*v-80*impact)/(.4*impact))) if impact else 100
    # private sales can be zero. Reject negative prices.
    if impact:s=min(s,v/impact)
    resources=cash+proceeds(s)
    for i in range(101):
        assert resources+1e-8>=cash+proceeds(i)
    return v,s,resources,repo>resources
for impact in (0,.0005,.001,.002):
    print('7%',impact,capacity(7,impact))
    for name in ('scheduled','central','amplify','fast','cap','flight'):
        a=list(csv.DictReader(open('models/forecast-scenarios/'+name+'.csv')))
        p=[(r['date'],*capacity(float(r['yield10']),impact)) for r in a]
        print(name,'first no private solution',next((r[0] for r in p if r[-1]),'-'),'min funding',round(min(r[-2] for r in p),3))
print('at 7%, 5y cap-only loss with .001 impact, 4 and 20 cash',capacity(7,.001),capacity(7,.001,20))
assert not capacity(7,0)[-1] and capacity(7,.001)[-1] and not capacity(7,.001,20)[-1]
