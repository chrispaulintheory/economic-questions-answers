"""Create a portable source archive beside the investigation. No caches."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
import hashlib
d=Path(__file__).resolve().parents[2]
z=d.with_suffix('.zip')
def include(p):
    return (p.is_file() and not p.is_symlink() and p.name!='.DS_Store'
            and not set(p.relative_to(d).parts)&{'.lake','.git','__pycache__','node_modules'}
            and p.suffix not in {'.olean','.ilean','.pyc','.zip'})
with ZipFile(z,'w',compression=ZIP_DEFLATED) as out:
    for p in sorted(d.rglob('*')):
        if include(p):
            info=ZipInfo(p.relative_to(d.parent).as_posix(),(2026,12,17,0,0,0))
            info.external_attr=0o100644<<16
            out.writestr(info,p.read_bytes(),compress_type=ZIP_DEFLATED)
print(hashlib.sha256(z.read_bytes()).hexdigest(),z.name)
