from pathlib import Path
from math import prod, log
import csv, re
assert __debug__
assert Path('prompt.md').read_bytes()==Path('../../prompts/019.md').read_bytes()
prior=Path('../014-zero-rate-treasury-bills')
for folder,module,ns,logname in [(Path('.'),'Money','Money','lean'),(prior,'Bills','Bills','prior'),(prior,'FedPurchases','FedPurchases','prior')]:
    src=(folder/f'verification/lean/{module}.lean').read_text()
    output=Path(f'verification/logs/{logname}.log').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|unsafe|opaque|native_decide)\b',src)
    names=sorted(re.findall(r'^theorem (\w+)',src,re.M))
    assert names==sorted(re.findall('^#print axioms (\\w+)',src,re.M))
    found=re.findall(r"^'"+ns+r"\.(\w+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)$",output,re.M)
    assert names==sorted(x[0] for x in found)
    deps={a for _,items in found if items for a in items.split(', ')}
    assert deps<={'propext','Quot.sound','Classical.choice'}
    print(module,len(names),'complete reports',sorted(deps))
def read(s):
    with open('data/'+s+'.csv') as f:return list(csv.reader(f))[1:]
world={(c,int(t)):(m,p,y) for c,_,t,m,p,y in read('world')}
for i,kind in enumerate(('money','prices')):
    rows=read(kind+'-spells')
    complete=0
    for c,a,b,n,m,p,y,e,gap in rows:
        a,b,n=map(int,(a,b,n))
        assert b-a+1==n>=5
        for t in [a-1,b+1]:
            assert float(world.get((c,t),['',''])[i] or 0)<25
        vs=[world[c,t] for t in range(a,b+1)]
        assert all(float(row[i])>=25 for row in vs)
        if not gap:continue
        complete+=1
        for actual,values in zip([m,p,y],zip(*vs)):
            assert abs(100*log(prod(1+float(v)/100 for v in values))/n-float(actual))<1e-7
    assert (len(rows),complete)==[(80,56),(39,23)][i]
    print(kind,complete,'episode means verified via products to 1e-7')
for case,year in [('ECU',1999),('BFA',1986)]:
    print(case,year,world[case,year])
for s in ['M2SL','CPIAUCSL','GDPDEF']:
    for t in (2009,2020,2022,2023):
        def total(k):return sum(float(v) for series,date,v in read('us') if series==s and date.startswith(str(k)))
        print(s,t,'simple %',round(100*(total(t)/total(t-1)-1),3))
