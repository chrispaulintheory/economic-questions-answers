from pathlib import Path
import re,hashlib,csv
for log in ('initial-freeze','economic-freeze'):
    for line in Path('verification/logs/'+log+'.log').read_text().splitlines():
        if not re.match('[a-f0-9]{64}  ',line):continue
        h,p=line.split('  ',1)
        assert hashlib.sha256(Path(p).read_bytes()).hexdigest()==h,p
print('original evidence, economic and initial assessment checksums OK')
for file in list(Path('.').rglob('*.md'))+[Path('website/index.html')]:
    for ref in re.findall(r'\]\(([^)]+)\)|(?:href|src)="([^"]+)"',file.read_text()):
        href=''.join(ref).split('#')[0]
        if href and not href.startswith(('http','mailto:')):
            assert (file.parent/href).is_file(),(file,href)
print('local reference check OK')
lean=Path('verification/lean/Forecast.lean').read_text()
names=re.findall(r'^theorem (\w+)',lean,re.M)
assert names==re.findall(r'^#print axioms (\w+)',lean,re.M)
audit=Path('verification/logs/lean.log').read_text()
assert len(names)==len(audit.splitlines())==13
for line,name in zip(audit.splitlines(),names):
    assert "'Horizon."+name+"'" in line
    if '[' in line:assert set(line.split('[')[1].split(']')[0].split(', '))<={'propext','Quot.sound','Classical.choice'}
print('13 declarations all printed, standard dependencies only')
for file in ['knowledge-register.md','assumptions-register.md','dependency-register.md','unresolved-questions.md','sources.md','manifest.md','executive-summary.md','011-government-deficits-and-sovereign-solvency.md']:
    assert Path(file).stat().st_size>400,file
for folder in ['forecast-scenarios','balance-sheets','monetary-operations','currency-users','currency-issuers','monetary-unions','debt-dynamics','external-constraints','counterexamples']:
    assert any((Path('models')/folder).glob('*'))
for p in ['semantic-audit','conventional-formulation','household-government-analogy','logical-audit','mathematical-audit','accounting-audit','monetary-operations-audit','institutional-audit','intertemporal-budget-constraint-audit','empirical-audit','epistemic-audit']:
    assert Path('audits/'+p+'.md').stat().st_size>500
for folder,n in [('forecast',6),('case-studies',5)]:assert len(list(Path(folder).glob('*.md')))>=n
print('required documents and model families present')
