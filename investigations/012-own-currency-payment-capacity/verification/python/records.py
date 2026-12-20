from pathlib import Path
import sys,csv,json,hashlib,datetime
p=Path(sys.argv[1])
for name in ['ways.csv','cash.json','dts.json','data.xlsx']:
    print(name,hashlib.sha256((p/name).read_bytes()).hexdigest())
series=list(csv.DictReader((p/'ways.csv').open()))
assert len(series)==53
for i,x in enumerate(series):
    assert x['DATE']==(datetime.date(2020,1,1)+datetime.timedelta(weeks=i)).strftime('%d %b %Y')
    assert int(x['RPWB72A'])==370
print('RPWB72A, weekly GBP million',len(series),series[0],series[-1],'all 370')
cash=json.loads((p/'cash.json').read_text())['data']
assert all(x['record_date']=='2023-06-01' for x in cash)
a,b,c,d=[int(x['open_today_bal']) for x in cash]
assert a+b-c==d==22892
print('DTS I USD million 2023-06-01',a,'+',b,'-',c,'=',d)
debt=json.loads((p/'dts.json').read_text())['data']
assert [x['transaction_today_amt'] for x in debt if x['record_date']=='2023-07-11' and x['transaction_type']=='Redemptions' and x['security_type']=='Bills']==['133486']
print('DTS IIIA Bills redeemed USD million 133486 on July 11')
from decimal import Decimal
rates={}
for year in range(2011,2018):
    name=str(year)+'.csv'
    print(name,hashlib.sha256((p/name).read_bytes()).hexdigest())
    for row in csv.DictReader((p/name).open(encoding='utf-8-sig')):
        day=datetime.datetime.strptime(row['Date'],'%m/%d/%Y').date().isoformat()
        assert day not in rates
        rates[day]=Decimal(row['10 Yr'])
term={d:r for d,r in rates.items() if '2013-01-20'<=d<'2017-01-20'}
print('10-year par yield percent, 2011-12-19',rates['2011-12-19'])
print('Second term through Jan 19 2017, observations',len(term),'min',min(term.values()),'max',max(term.values()),'last',term[max(term)])
early=list(csv.DictReader((p/'earlier.csv').open()))
assert len(early)==30
print('earlier.csv',hashlib.sha256((p/'earlier.csv').read_bytes()).hexdigest())
for i,r in enumerate(early):
    assert r['DATE']==(datetime.date(2008,9,3)+datetime.timedelta(weeks=i)).strftime('%d %b %Y')
    if i==0 or early[i-1]['RPWB72A']!=r['RPWB72A']:print(r)
assert max(int(x['RPWB72A']) for x in early)==19892
assert int(early[-1]['RPWB72A'])==4142
# Preserve the exact Treasury subset used in the historical comparison.
out=Path(__file__).resolve().parents[2]/'cases/treasury-yields.csv'
keep={'2011-12-19':rates['2011-12-19'],**term}
rendered='date,ten_year_par_percent\n'+''.join(f'{d},{keep[d]}\n' for d in sorted(keep))
if '--emit' in sys.argv:out.write_bytes(rendered.encode())
assert out.read_bytes()==rendered.encode()
