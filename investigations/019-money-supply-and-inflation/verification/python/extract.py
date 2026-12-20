"""Optional refresh. Use a separate output directory to keep the original vintage."""
import csv, re, sys, json, subprocess, hashlib
from pathlib import Path
from datetime import datetime, timezone
cache, out = map(Path,sys.argv[1:])
for d in (cache,out): d.mkdir(exist_ok=True,parents=True)
meta = {}
def get(key,url):
    path=cache/key
    if not path.exists():
        subprocess.run(['curl','--http1.1','--retry','2','-fsSL',url,'-o',str(path)],check=True)
    raw=path.read_bytes()
    meta[key]=dict(url=url,sha256=hashlib.sha256(raw).hexdigest(),
                   retrievedUTC=datetime.fromtimestamp(path.stat().st_mtime,timezone.utc).date().isoformat())
    return raw.decode()
def save(name,rows):
    with (out/name).open('w',newline='') as f: csv.writer(f,lineterminator='\n').writerows(rows)
us=[('series','date','value')]
for s in 'M2SL CURRSL BOGMBASE BOGMBBM DEMDEPSL CPIAUCSL CPIENGSL PCEPI GDP GDPC1 GDPDEF TCU MTSDS133FMS'.split():
    t=get(s,'https://fred.stlouisfed.org/data/'+s+'.txt')
    info=re.findall('<td>([^<>]*)</td>',t)
    assert info[1]==s
    meta[s]['fields']=info[:9]
    pairs=re.findall(r'<th scope="row" class="pe-5">([0-9-]+)</th>\s*<td class="pe-5">\s*([-0-9.]+)</td>',t)
    assert len(pairs)>450 or (s.startswith('GDP') and len(pairs)>300), (s,len(pairs))
    us.extend((s,d,v) for d,v in pairs if '1959'<=d<'2025' and v!='.')
save('us.csv',us)
root='https://api.worldbank.org/v2/country'
countries={r['id']:r['name'] for r in json.loads(get('country',root+'?format=json&per_page=400'))[1]
           if r['region']['value']!='Aggregates'}
world={}
ids=['FM.LBL.BMNY.ZG','FP.CPI.TOTL.ZG','NY.GDP.MKTP.KD.ZG']
for i,(k,s) in enumerate(zip(['m2','p','y'],ids)):
    h,rs=json.loads(get(k,root+'/all/indicator/'+s+'?format=json&per_page='+('20000' if i==0 else '25000')))
    assert h['pages']==1 and rs[0]['indicator']['id']==s
    meta[k].update(h)
    for r in rs:
        c,t=r['countryiso3code'],int(r['date'])
        if c in countries and 1960<=t<=2024 and r['value'] is not None:
            world.setdefault((c,t),[None]*3)[i]=r['value']
save('world.csv',[['code','economy','year',*ids]]+[[c,countries[c],t,*vals] for (c,t),vals in sorted(world.items())])
(out/'vintage.json').write_text(json.dumps(meta,indent=2)+'\n')
print(len(us)-1,len(world),len(countries))
