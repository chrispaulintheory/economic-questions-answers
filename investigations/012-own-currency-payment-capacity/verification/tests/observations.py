"""Recheck compact evidence in the portable package without downloading raw files."""
from pathlib import Path
from decimal import Decimal
import csv,re
base=Path(__file__).resolve().parents[2]
assert __debug__
rows=list(csv.DictReader((base/'cases/treasury-yields.csv').open()))
assert len(set(r['date'] for r in rows))==len(rows)==1001
assert rows[0]=={'date':'2011-12-19','ten_year_par_percent':'1.82'}
rates=[Decimal(x['ten_year_par_percent']) for x in rows[1:]]
assert all('2013-01-20'<=x['date']<'2017-01-20' for x in rows[1:])
assert (min(rates),max(rates),rates[-1])==tuple(map(Decimal,['1.37','3.04','2.47']))
print('F5',len(rates),'observations, low/high/last',min(rates),max(rates),rates[-1])
screen=(base/'verification/logs/screen.log').read_text().splitlines()[1:]
byrow={int(x.split()[0]):x for x in screen}
assert len(byrow)==len(screen)==44 and 'Ethiopia 2024' in byrow[450]
assert [k for k,v in byrow.items() if '2024' in v]==[119,450]
assert byrow[491].endswith('1979,1982,2022,2023')
print('D1 positive rows',len(byrow),'2024 row IDs 119,450. Ghana dates agree.')
