"""Generate the checked statement inventory from a separate source export."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1]).resolve()
dest=Path(__file__).resolve().parents[2]
groups={
'Rubinstein.Lecture05.ConsumerProblem':[119,343,580],
'Rubinstein.Lecture05.DemandFunction':[549,580],
'Rubinstein.Lecture05.LawOfDemand':[170],
'Rubinstein.Lecture06.Technology':[148,277],
'Rubinstein.Lecture06.SupplyFunction':[164,180,217,224,351],
'Rubinstein.Lecture06.SupplyProperties':[199,494,565,622],
'Exams.MIT14121.MonopolyOutput':[34],
'Exams.MIT14121.IncreasingDifferences':[22,103],
'Exams.MIT14121.DemandElasticity':[104,138,157,178,195,217,254,280,349]}
terms=['demand','supply','market[ -]?clearing','(partial|general|competitive) equilibrium','excess demand','comparative statics','increasing[ _]?differences','elasticity','profit','utility maxim','monopol','price.tak','production','cost','returns to scale','capacity','equilibrium','price adjustment','tâtonnement','auction','rationing','stability']
files={p.relative_to(root):p.read_text() for d in ['book','exams','papers'] for p in (root/d/'lean').rglob('*.lean')}
print(len(files),'Lean files')
for term in terms:
 print(term,':',', '.join(sorted(p.stem for p,t in files.items() if re.search(term,t,re.I))) or 'no text hit')
out=['import '+m for m in groups]+['']
for module,locations in groups.items():
 path=Path('book' if module.startswith('R') else 'exams')/'lean'/Path(*module.split('.')).with_suffix('.lean')
 lines=files[path].splitlines()
 ns=next(l.split()[1] for l in lines if l.startswith('namespace '))
 out+=['-- '+str(path),'-- '+', '.join(l for l in lines if l.startswith('import '))]
 for i in locations:
  name=ns+'.'+re.match(r'(?:noncomputable )?(?:theorem|lemma|def) (\w+)',lines[i-1])[1]
  out+=['-- L'+str(i),'#check @'+name,'#print axioms '+name]
  if 'def ' in lines[i-1]:out+=['#print '+name]
(dest/'verification/lean/Upstream.lean').write_text('\n'.join(out)+'\n')
