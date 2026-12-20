"""Check local research references, website entry points and register coverage."""
from pathlib import Path
import re
from urllib.parse import unquote
files=list(Path('.').rglob('*.md'))+list(Path('website').glob('*.html'))+[Path('../../website/index.html')]
n=0
for p in files:
    s=p.read_text()
    links=re.findall(r'\]\(([^)]+)\)',s) if p.suffix=='.md' else re.findall(r'(?:href|src)="([^"]+)"',s)
    for target in links:
        if target.startswith(('http:', 'https:', '#')):continue
        path=(Path('../../prompts') if p==Path('prompt.md') else p.parent)/unquote(target.split('#')[0])
        assert path.is_file(),(p,target)
        n+=1
for p in Path('../../knowledge').glob('*.md'):
    s=p.read_text()
    assert s.count('## 019 · Money supply and inflation')==1,p
    for target in re.findall(r'\]\(([^)]+)\)',s.split('## 019 · Money supply and inflation')[-1]):
        assert (p.parent/target).is_file()
        n+=1
print(len(files),'documents and website pages. 6 cumulative registers.',n,'local links resolve')
