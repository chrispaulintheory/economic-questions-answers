from pathlib import Path
import re,sys
root=Path(__file__).resolve().parents[2]
v=root/'verification'
def inspect(path):
    log=path.read_text()
    assert 'error:' not in log
    rows={n:(a.strip().replace('\n',' ') or 'none') for n,a in re.findall(r"^'([^']+)' (?:depends on axioms: \[([^\]]+)\]|does not depend on any axioms)",log,re.M)}
    for val in rows.values():
        assert set(re.split(', *',val))<={'none','sorryAx','Classical.choice','propext','Quot.sound'},val
    return rows
rows=inspect(v/'logs/inventory.log')
assert len(rows)==224 and sum('sorryAx' in a for a in rows.values())==6
out=['# Dependency check by declaration','Each row corresponds to a declaration in the [source appendix](repository-statements.md). Open means a direct or inherited placeholder. Checked means the printed axiom list is empty or standard. These labels do not assess the economic translation.','| Declaration | Status | Dependencies |','|---|---|---|']
for n,a in rows.items():
    out.append(f"| `{n}` | {'Open' if 'sorryAx' in a else 'Checked'} | {a} |")
s='\n'.join(out)+'\n'
file=root/'audits/axioms.md'
if '--emit' in sys.argv:file.write_text(s)
else:assert file.read_text()==s
for name,k in [('lean',30),('prior',21)]:
    a=inspect(v/f'logs/{name}.log')
    assert len(a)==k and all('sorryAx' not in v for v in a.values())
    print(name,len(a),'clean checks')
print('224 inventoried, 218 without placeholders, 6 open')
