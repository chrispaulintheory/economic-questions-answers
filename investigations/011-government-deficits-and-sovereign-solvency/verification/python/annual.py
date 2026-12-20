"""Separate gross rollover, primary needs, service and issue by FY. Partial boundary years."""
import csv
from collections import defaultdict
def read(path):return list(csv.DictReader(open(path)))
fields='due primary service gross issue created'.split()
with open('data/annual-scenarios.csv','w') as stream:
 w=csv.writer(stream);w.writerow(['case','FY','months']+fields)
 for name in ['scheduled','central','fast','cap','money','flight','defend']:
    groups=defaultdict(list)
    for r in read('models/forecast-scenarios/'+name+'.csv'):
        y,m,d=map(int,r['date'].split('-'))
        groups[y+(m>9)].append(r)
    for fy,rows in groups.items():
        vals=[sum(float(x[k]) for x in rows) for k in fields]
        m,p,i,n,s,h=vals
        assert abs(n-s-h)<1e-7 and abs(m+p+i-n)<1e-7
        w.writerow([name,fy,len(rows)]+vals)
        if name=='central':print(fy,len(rows),*[round(v,2) for v in vals])
print('rounding and teaching checks',100+5,100+6,round(100*.02/(1-102/105),6))
print('implied interest wedges Greece and Argentina',9-2.3,6.8-1.4)
print('terminal conversion',100/80-1,'near-date outside',10389.958-1673.475)
print('CBO FY16 extension share',414/19110)
