"""Run at the investigation root after testing. Check the prompt of any previous archive before replacing it."""
from pathlib import Path
import zipfile,hashlib
root=Path.cwd()
assert root.name=='011-government-deficits-and-sovereign-solvency'
archive=root.parent/(root.name+'.zip')
def files():
    return sorted(p for p in root.rglob('*') if p.is_file() and not set(p.parts)&{'.lake','__pycache__','.git','node_modules'} and p.name!='.DS_Store' and p.suffix not in ('.zip','.pyc','.olean'))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
(root/'SHA256SUMS').write_text(''.join(sha(p)+'  '+p.relative_to(root).as_posix()+'\n' for p in files() if p.name!='SHA256SUMS'))
if archive.exists():
    with zipfile.ZipFile(archive) as z:
        assert z.read(root.name+'/original-prompt.txt')==(root/'original-prompt.txt').read_bytes()
temp=archive.with_suffix('.zip.new')
with zipfile.ZipFile(temp,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in files():z.write(p,p.relative_to(root.parent))
with zipfile.ZipFile(temp) as z:
    assert z.testzip() is None
    assert len(z.namelist())==len(files())
    assert all(z.read(p.relative_to(root.parent).as_posix())==p.read_bytes() for p in files())
temp.replace(archive)
print('Verified',len(files()),'files',archive,archive.stat().st_size,'bytes',sha(archive))
