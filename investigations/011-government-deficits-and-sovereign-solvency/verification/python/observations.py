"""Optional retrieval and offline validation of historical daily yield files."""
import sys,subprocess,csv,datetime,pathlib
from concurrent.futures import ThreadPoolExecutor
def one(year):
    path=pathlib.Path(sys.argv[1])/f'{year}.csv'
    url=f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv'
    subprocess.run(['curl','-fsSL','--max-time','180',url,'-o',path],check=True)
    rates={}
    for r in csv.DictReader(path.open(encoding='utf-8-sig')):
        d=datetime.datetime.strptime(r['Date'],'%m/%d/%Y').date().isoformat()
        if '2011-12-19'<=d<'2017-01-20':rates[d]=float(r['10 Yr'])
    return rates
if len(sys.argv)>1:
    with ThreadPoolExecutor(5) as pool:parts=list(pool.map(one,range(2011,2018)))
    with open('data/yields.csv','w') as stream:
        w=csv.writer(stream);w.writerow(['date','par10'])
        for d in parts:w.writerows(sorted(d.items()))
a={r['date']:float(r['par10']) for r in csv.DictReader(open('data/yields.csv'))}
for start in ('2011-12-19','2012-11-06','2013-01-20','2012','2013','2014','2015','2016','2017'):
    p=[v for d,v in a.items() if (d>=start if len(start)>4 else d.startswith(start))]
    print(start,len(p),min(p),max(p),p[-1],sum(p)/len(p))
    assert max(p)<5.82
assert a['2011-12-19']==1.82 and len([d for d in a if d>='2013-01-20'])==1000
