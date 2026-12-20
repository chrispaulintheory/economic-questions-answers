"""Exact pinned source, no spreadsheet software needed."""
from pathlib import Path
import sys,zipfile,hashlib,xml.etree.ElementTree as ET,csv
source=Path(sys.argv[1])
if hashlib.sha256(source.read_bytes()).hexdigest()!='5ed273650bed7d5c50cfdd04a28d2515856ae8786be52b8916af20af91cd2500':
    raise ValueError("wrong vintage")
z=zipfile.ZipFile(source)
strings=[''.join(i.itertext()) for i in ET.fromstring(z.read('xl/sharedStrings.xml'))]
def rows(n):
    for _,r in ET.iterparse(z.open('xl/worksheets/sheet%d.xml'%n)):
        if r.tag.endswith('}row'):
            row={}
            for c in r.findall('{*}c'):
                v=c.findtext('{*}v')
                if v: row[c.get('r').rstrip('0123456789')]=strings[int(v)] if c.get('t')=='s' else v
            yield int(r.get('r')),row
            r.clear()
if '--inspect' in sys.argv:
    for n in (1,2):
        for i,r in rows(n):
            if i<=10 or (i%100==0 and i<2000):print(n,i,str(r)[:175])
    quit()
from decimal import Decimal
counts=[]
missing=[]
for i,r in rows(1):
    if i==1:
        assert r["BQ"]=="2024p"
        r["BQ"]="2024"
        years={k:int(v) for k,v in r.items() if v.isdigit() and 1960<=int(v)<=2024}
        assert len(years)==65
    if 'B' in r and r['B'].isdigit():
        name=r['C'].strip()
    if ''.join(r.get('C','').lower().split())=='-lcdebt' and i>60:
        yes=[]
        for k,y in years.items():
            try: x=Decimal(r.get(k,''))
            except ArithmeticError:
                missing.append((i,k))
                continue
            if x>0:yes.append(y)
        counts.append((i,name,yes))
print('LC rows',len(counts),'positive rows',sum(bool(a) for _,_,a in counts),'blank or nonnumeric cells',len(missing))
for i,name,a in counts:
    if a: print(i,name,','.join(map(str,a)))
