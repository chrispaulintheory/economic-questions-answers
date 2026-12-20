from concurrent.futures import ThreadPoolExecutor
import sys,subprocess,pathlib,hashlib
def get(line):
    key,url=line.split()
    path=pathlib.Path(sys.argv[1])/key
    if not path.exists():
        temp=path.with_suffix('.part')
        if subprocess.call(['curl','-sSfL','--max-time','240',url,'-o',temp]):
            temp.unlink(missing_ok=True)
            return key+' unavailable'
        temp.replace(path)
    b=path.read_bytes()
    if b.startswith(b'%PDF'):subprocess.run(['pdftotext','-layout',path,str(path)+'.txt'])
    return f'{key} {len(b)} {b[:10]!r} '+hashlib.sha256(b).hexdigest()
for row in ThreadPoolExecutor(8).map(get,open('data/retrieval.tsv')):print(row,flush=True)
