"""Exercise the actual HTML in an isolated local headless browser profile."""
import html, subprocess, tempfile, sys, shutil
from pathlib import Path
site=Path('website')
test="""<script>
try{
 const check=(v,m)=>{if(!v)throw Error(m)};
 const set=(id,v)=>{el(id).value=v;el(id).dispatchEvent(new Event('input',{bubbles:true}))};
 const shown=()=>[...document.querySelectorAll('#metrics b')].map(x=>x.textContent).join(' ');
 check(shown()==='$1.50 50% $284 $84 $12 8',shown());
 check(el('sheets').rows.length===7 && el('weeks').rows.length===10,'tables');
 set('op','bank');check(shown()==='$1.00 0% $280 $84 $8 8' && el('recipient').hidden,'bank');
 el('repeat').click();set('week',8);check(shown().includes('$112'),'repeat');
 el('controls').reset();
 set('op','loan');set('week',3);check(shown().includes('$280'),'maturity');
 set('week',1);set('who','H');check(el('c').value==='25','recipient');
 set('spare',4);check(shown().includes('$1.00 0%'),'capacity');
 set('spare',0);set('pricing','queue');check(el('story').textContent.includes('unfilled'),'ration');
 set('op','supply');set('pricing','reset');check(shown().includes('33.33%'),'shock');
 set('metric','money');check(document.querySelectorAll('polyline').length===2,'chart');
 check([...document.querySelectorAll('select,input')].every(x=>x.labels.length),'labels');
 check(document.documentElement.scrollWidth<=innerWidth+1,'overflow');
 document.body.dataset.result='PASS '+innerWidth;
}catch(e){document.body.dataset.result='FAIL '+e.message}
if(parent!==window)parent.postMessage(document.body.dataset.result,'*')
</script>"""
with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    for f in site.iterdir():
        if f.is_file():shutil.copy(f,folder/f.name)
    page=folder/'index.html'
    code=page.read_text().replace('</body>',test+'</body>')
    for width in (1230,390):
        page.write_text(code if width==1230 else '<!doctype html><body><script>onmessage=e=>document.body.dataset.result=e.data</script><iframe width="390" height="1000" srcdoc="'+html.escape(code,quote=True)+'"></iframe></body>')
        res=subprocess.run([sys.argv[1],'--headless','--disable-background-networking','--no-first-run','--disable-sync','--user-data-dir='+tmp+'/profile','--window-size=1230,1000','--dump-dom',page.as_uri()],check=True,capture_output=True,timeout=150,text=True).stdout
        result=res.split('data-result="',1)[1].split('"')[0]
        print(result,flush=True)
        assert result=='PASS '+str(width)
