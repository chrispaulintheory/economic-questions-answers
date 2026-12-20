"""Rebuild from archived originals with --offline or download with curl. Usage in README."""
import csv, datetime as dt, hashlib, json, subprocess, sys
from pathlib import Path
from urllib.parse import urlencode,quote

offline = sys.argv[1:] and sys.argv[1] == '--offline'
dest = Path(sys.argv[2] if offline else sys.argv[1])
if offline:
    manifest = {name:(digest,url) for digest,name,url in
                (line.split() for line in Path("fetch.log").read_text().splitlines())}
dest.mkdir(exist_ok=False,parents=True)
base='https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/'
def get(file,url):
    if offline:
        path = Path('inputs') / file
        assert manifest[file] == (hashlib.sha256(path.read_bytes()).hexdigest(),url), file
        return path
    path=dest/file
    subprocess.run(['curl','-fsSL','--max-time','150','--retry','2',url,'-o',str(path)],check=True)
    print(hashlib.sha256(path.read_bytes()).hexdigest(),file,url,flush=True)
    return path
def query(tab,start,end,name,fields=None):
    params=dict(filter='record_date:gte:2011-'+start+',record_date:lte:2011-'+end,sort='record_date')
    if fields:
        params['fields']=fields
    else:
        params['sort']+=',src_line_nbr'
    url=base+tab+'?'+urlencode(params,quote_via=quote)+'&page%5Bsize%5D=10000'
    obj=json.loads(get(name,url).read_text())
    assert len(obj['data'])==obj['meta']['total-count']>0
    return obj['data']
def distinct(rows):
    items=list(rows)
    assert len(dict(items))==len(items)>0
    return dict(items)

balances=query('operating_cash_balance','01-01','12-15','balances.json')
flows=[]
for n,(start,end) in enumerate([('01-01','03-31'),('04-01','06-30'),('07-01','09-30'),('10-01','12-15')]):
    flows.extend(query('deposits_withdrawals_operating_cash',start,end,'flows%d.json'%n,
                       'src_line_nbr,record_date,account_type,transaction_type,transaction_catg,transaction_today_amt'))
account='Federal Reserve Account'
positions=distinct((r['record_date'],(int(r['open_today_bal']),int(r['close_today_bal']))) for r in balances if r['account_type']==account)
def cash(label,kind):
    return distinct((r['record_date'],int(r['transaction_today_amt'])) for r in flows if
                    r['account_type']==account and r['transaction_catg']==label and r['transaction_type']==kind)
issues=cash('Public Debt Cash Issues (Table III-B)','Deposits')
redeem=cash('Public Debt Cash Redemp. (Table III-B)','Withdrawals')
assert positions.keys()==issues.keys()==redeem.keys()
def save(file,header,rows):
    with (dest/file).open('w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
save('daily.csv','date opening closing issues redemptions',
     ([d,*positions[d],issues[d],redeem[d]] for d in sorted(positions)))
for date in ('20110331','20111215'):
    get(date+'.pdf','https://fiscaldata.treasury.gov/static-data/published-reports/dts/DailyTreasuryStatement_'+date+'.pdf')
get('auction.pdf','https://www.treasurydirect.gov/instit/annceresult/press/preanre/2012/R_20111213_3.pdf')
rates={}
for year in range(2013,2018):
    url=f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv'
    with get(f'{year}.csv',url).open(encoding='utf-8-sig') as src:
        for r in csv.DictReader(src):
            date=dt.datetime.strptime(r['Date'],'%m/%d/%Y').date().isoformat()
            if '2013-01-20'<=date<'2017-01-20':
                assert date not in rates
                rates[date]=float(r['10 Yr'])
save('yields.csv','date par10',sorted(rates.items()))
for name in ['daily.csv','yields.csv']:
    if Path(name).is_file():
        same=(dest/name).read_bytes()==Path(name).read_bytes()
        print(name,'same as saved:',same)
        if offline:
            assert same, name
