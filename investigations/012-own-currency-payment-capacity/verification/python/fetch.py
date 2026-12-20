"""Fetch external public inputs into a caller-provided scratch directory."""
from pathlib import Path
import sys,subprocess
inputs={
'ways.csv':'https://www.bankofengland.co.uk/boeapps/database/_iadb-fromshowcolumns.asp?csv.x=yes&Datefrom=01/Jan/2020&Dateto=31/Dec/2020&SeriesCodes=RPWB72A&CSVF=TN&UsingCodes=Y&VPD=Y&VFD=N',
'data.xlsx':'https://www.bankofcanada.ca/wp-content/uploads/2025/10/BoC-BoE-Database-2025.xlsx',
'dts.json':'https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/public_debt_transactions?filter=record_date:eq:2023-07-11',
'cash.json':'https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/dts/operating_cash_balance?filter=record_date:eq:2023-06-01'}
for name,url in inputs.items():
    print(name,url,flush=True)
    subprocess.run(['curl','--max-time','40','-fsSL',url,'-o',str(Path(sys.argv[1])/name)],check=True)
for year in range(2011,2018):
    url=f'https://home.treasury.gov/resource-center/data-chart-center/interest-rates/daily-treasury-rates.csv/{year}/all?type=daily_treasury_yield_curve&field_tdr_date_value={year}&page&_format=csv'
    subprocess.run(['curl','--max-time','40','-fsSL',url,'-o',str(Path(sys.argv[1])/f'{year}.csv')],check=True)
subprocess.run(['curl','--max-time','40','-fsSL',inputs['ways.csv'].replace('01/Jan/2020','01/Sep/2008').replace('31/Dec/2020','31/Mar/2009'),'-o',str(Path(sys.argv[1])/'earlier.csv')],check=True)
