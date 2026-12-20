"""Extract historical panels from official releases. Without a directory, check saved panels."""
import sys,json,csv,pathlib,zipfile,xml.etree.ElementTree as ET,datetime as dt,subprocess
from sheets import read
def export(name,header,rows):
    with open('data/'+name+'.csv','w') as out:
        w=csv.writer(out);w.writerow(header.split());w.writerows(rows)
def panel(name):return list(csv.DictReader(open('data/'+name+'.csv')))
if len(sys.argv)>1:
    d=pathlib.Path(sys.argv[1])
    for line in open('data/retrospective-urls.txt'):
        k,url=line.split()
        if not (d/k).exists():subprocess.run(['curl','-fsSL','--max-time','180',url,'-o',d/k],check=True)
    def js(k):return json.load(open(d/k))
    def api(k):
        a=js(k);assert len(a['data'])==a['meta']['total-count']
        return a['data']
    gross={r['record_date']:r for r in api('debt')}
    export('stocks','date public gross',((day,r['debt_held_public_amt'],r['tot_pub_debt_out_amt']) for day,r in sorted(gross.items())))
    fields='auction_date cusip original_security_term security_term high_yield offering_amt total_accepted soma_accepted bid_to_cover_ratio'
    export('sales',fields,([r[key] for key in fields.split()] for r in api('au') if r['inflation_index_security']=='No' and r['floating_rate']=='No'))
    z=zipfile.ZipFile(d/'fed')
    series=ET.fromstring(z.read('H10_data.xml')).find(".//{*}Series[@SERIES_NAME='JRXWTFB_N.B']")
    export('dollar','date broad',((r.get('TIME_PERIOD'),r.get('OBS_VALUE')) for r in series.findall('{*}Obs') if '2011-12-19'<=r.get('TIME_PERIOD')<'2017-01-20' and r.get('OBS_STATUS')=='A'))
    def monthly(k):
        return {r['year']+'-'+r['period'][1:]:r['value'] for r in js(k)['Results']['series'][0]['data'] if r['period']!='M13'}
    prices,unemp,jobs=map(monthly,('prices','unemp','jobs'))
    export('labor','month cpi u payroll',((s,prices[s],unemp[s],jobs[s]) for s in sorted(prices)))
    net=list(read(d/'net2'));interest=next(r for r in net if r['A']=='Total, Net Interest')
    service={net[2][k]:float(v)/1000 for k,v in interest.items() if k!='A'}
    growth={r['date']:r['value'] for r in js('macro')[1]}
    export('actual','year deficit net_interest growth',((r['A'],-float(r['D'])/1000,service[r['A']],growth[r['A']]) for r in read(d/'his2') if r.get('A') in growth))
    export('failures','date cert',((r['data']['FAILDATE'],r['data']['CERT']) for r in js('bank')['data']))
print('failure dates',len(panel('failures')))
a=panel('sales')
print('nominal note sales',len(a),'min coverage',min(float(r['bid_to_cover_ratio']) for r in a))
a=[r for r in a if r['original_security_term']=='10-Year']
print('ten-year',len(a),'max stop',max(float(r['high_yield']) for r in a),'minimum accepted net SOMA / offered',min((float(r['total_accepted'])-float(r['soma_accepted']))/float(r['offering_amt']) for r in a))
print('months',len({r['auction_date'][:7] for r in a}))
s=panel('stocks')
for r in [s[0]]+[max((x for x in s if x['date']<=str(y)+'-09-30'),key=lambda x:x['date']) for y in range(2012,2017)]+[s[-1]]:
    print(r['date'],*[round(float(r[k])/1e9,3) for k in ('public','gross')])
p=panel('labor'); assert len(p)==72
change=lambda a,b:100*(float(b)/float(a)-1)
print('max monthly CPI yoy',max(change(a['cpi'],b['cpi']) for a,b in zip(p,p[12:])))
for r in panel('actual'):
    i=next(j for j,x in enumerate(p) if x['month']==r['year']+'-12')
    print(r,p[i],round(change(p[i-12]['cpi'],p[i]['cpi']),3) if i>=12 else '')
v={dt.date.fromisoformat(r['date']):float(r['broad']) for r in panel('dollar')}
pairs=[(change(v[t-dt.timedelta(days=j)],v[t]),str(t)) for t in v for j in (364,365,366) if t-dt.timedelta(days=j) in v]
print('dollar',len(v),min(v),max(v),min(pairs),max(pairs))
assert len(a)>=60 and len(v)>1200 and len(s)>1200
print('last full day',s[-2])
print('FY16 public and net interest misses',float(s[[r['date'] for r in s].index('2016-09-30')]['public'])/1e9-12840,float(panel('actual')[-1]['net_interest'])-407)
print('monthly comparison at first sample after warning')
for year in range(2012,2018):
    d=str(year)+'-01-19'
    rate=max((r for r in panel('yields') if r['date']<=d),key=lambda x:x['date'])
    print(d,rate,*[round(float(next(r for r in csv.DictReader(open('models/forecast-scenarios/'+case+'.csv')) if r['date']==d)['yield10']),2) for case in ('elastic','central','fast','cap','flight')])
print('first crossing actual 3',next(r for r in panel('yields') if float(r['par10'])>=3))
assert all(float(r['high_yield'])<5.82 and float(r['total_accepted'])-float(r['soma_accepted'])>=float(r['offering_amt']) for r in a)
