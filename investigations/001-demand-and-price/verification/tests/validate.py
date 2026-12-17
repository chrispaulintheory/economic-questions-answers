"""Audit saved final reports and local paths. Historical failures are separate."""
from pathlib import Path
import re,sys,json,subprocess,zipfile
d=Path(__file__).resolve().parents[2]
for file in ['Price','Upstream']:
    s=(d/'verification/lean'/f'{file}.lean').read_text()
    assert not re.search(r'\b(sorry|admit|axiom|sorryAx)\b',s)
    names=re.findall(r'^#print axioms (\S+)',s,re.M)
    if file=='Price':assert names==['Price.'+n for n in re.findall(r'^theorem (\w+)',s,re.M)]
    for log in [('lean' if file=='Price' else 'upstream'),'replay']:
        out=(d/'verification/logs'/f'{log}.log').read_text()
        assert 'sorryAx' not in out and 'error:' not in out
        for n in names:
            result=re.findall("'"+re.escape(n)+r"' depends on axioms: \[([^\]]+)\]",out)
            assert len(result)==1 and set(map(str.strip,result[0].split(',')))<={'Classical.choice','Quot.sound','propext'},n
    print(file,len(names),'reports with standard axioms only')
for f in d.rglob('*'):
    if f.suffix not in ('.md','.html'):continue
    s=f.read_text()
    for ref in re.findall(r'\]\(([^)]+)\)',s)+re.findall(r'(?:href|src)="([^"]+)"',s):
        if ref.startswith(('https://','#')):continue
        assert (f.parent/ref.split('#')[0]).is_file(),(f,ref)
print('All static local links resolve')
if '--zip' in sys.argv:
    with zipfile.ZipFile(d.with_suffix('.zip')) as z:
        assert z.testzip() is None
        files={str(p.relative_to(d.parent)):p for p in d.rglob('*') if p.is_file()}
        assert set(z.namelist())==set(files)
        assert all(z.read(n)==p.read_bytes() for n,p in files.items())
        print(len(files),'files verified byte for byte')
