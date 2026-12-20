"""Read-only tracked-text inventory. Supply the upstream checkout."""
import sys,subprocess,re,hashlib,collections
from pathlib import Path
base=Path(sys.argv[1])
def git(*args):
    return subprocess.check_output(['git','--no-optional-locks',*args],cwd=base).decode().strip()
print(git('rev-parse','HEAD'),git('status','--short','-b'))
groups=['sovereign|government|inflation|budget deficit|stock.flow|liabilit|transversality|fiscal|exchange rate|discount|present value|taxation|ponzi|dynamic|bond|borrowing|central bank|treasury|banking|monetary|settlement|denominat|\\bdebt\\b|\\bdefault(s|ed)?\\b','money|cash|accounting|bank|currency|financial|payment|credit|loan','resource|feasib|admissib|budget|sequence|plan|time|existence|constraint','known issue|sorry|admit|open problem']
paths=[f for f in git('ls-files').splitlines() if f.endswith(('.md','.lean','.txt','.toml','.json','.tex','.yaml','.yml','.py'))]
print(len(paths),collections.Counter(Path(f).suffix for f in paths))
for i,g in enumerate(groups):
    print('GROUP',i,g)
    for f in paths:
        rows=(base/f).read_text(errors='replace').splitlines()
        hits=[str(j) for j,s in enumerate(rows,1) if re.search(g,s,re.I)]
        if hits: print(f,','.join(hits))
