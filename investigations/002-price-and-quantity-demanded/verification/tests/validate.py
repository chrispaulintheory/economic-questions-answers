"""Validate the extracted package without compiling Lean or touching the network."""
from pathlib import Path
import re,sys,subprocess,os
root=Path(__file__).resolve().parents[2]
os.chdir(root)
assert __debug__
subprocess.run([sys.executable,'-B','verification/python/status.py'],check=True)
links=0
for f in [*root.rglob('*.md'),root/'website/index.html']:
    s=f.read_text()
    pattern=r'(?:href|src)="([^"]+)"' if f.suffix=='.html' else r'\]\(([^)]+)\)'
    for ref in re.findall(pattern,s):
        if ref.startswith(('https:','http:','#')):continue
        target=(f.parent/ref.split('#')[0]).resolve()
        assert target.is_relative_to(root) and target.exists(),(f,ref)
        links+=1
for name in ('consumer-choice','mathematical','logical','economic','empirical','revealed-preference'):
    assert Path(f'audits/{name}-audit.md').is_file()
names=set(re.findall(r'^theorem (\w+)',Path('verification/lean/Demand.lean').read_text(),re.M))
log=Path('verification/logs/lean.log').read_text()
assert len(names)==26 and names==set(re.findall(r"'Investigation002\.(\w+)'",log))
assert Path('verification/logs/browser.log').read_text().count('passed-98')==2
assert 'Passed 2418 cases' in Path('verification/logs/replay.log').read_text()
assert Path('audits/repository-statements.md').read_text().count('### [')==224
for f in root.rglob('*'):
    if f.is_file() and not {'__pycache__','.DS_Store'}&set(f.parts):
        assert f.stat().st_size and str(f.relative_to(root)) in Path('manifest.md').read_text(),f
print('Local references',links,'and manifest, theorem names, inventory and logs checked')
