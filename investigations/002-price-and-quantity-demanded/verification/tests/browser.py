"""Exercise the local site's actual controls in a fresh temporary browser profile."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys
root=Path(__file__).resolve().parents[2]
site=root/'website'
script="""<script>
let calls=0;
function valid(){
 if(!document.querySelector('polyline') || /NaN|Infinity|undefined/.test(document.querySelector('.plot').innerHTML))throw Error('bad numbers');
 if(document.body.scrollWidth>innerWidth+2)throw Error('horizontal overflow');
 calls++;
}
if(document.querySelectorAll('nav button').length!==11)throw Error('lesson count');
for(const button of document.querySelectorAll('nav button')){
 button.click();
 valid();
 if(button.getAttribute('aria-pressed')!=='true')throw Error('unselected');
 const start=document.querySelector('#metrics').textContent;
 for(const c of document.querySelectorAll('input,select')){
  for(const v of (c.tagName==='SELECT'?[...c.options].map(o=>o.value):[c.min,c.max])){
   c.value=v;c.dispatchEvent(new Event('input',{bubbles:true}));valid();
  }
 }
 document.getElementById('reset').click();
 if(start!==document.querySelector('#metrics').textContent)throw Error('reset');
}
document.body.dataset.result='passed-'+calls;
</script>"""
with TemporaryDirectory() as tmp:
    f=Path(tmp)/'check.html'
    f.write_text((site/'index.html').read_text().replace('<head>','<head><base href="'+site.as_uri()+'/">').replace('</body>',script+'</body>'))
    for width in [390,1230]:
        out=subprocess.run([sys.argv[1],'--headless','--no-first-run','--disable-background-networking','--disable-sync','--user-data-dir='+tmp+'/profile','--window-size='+str(width)+',1200','--dump-dom',f.as_uri()],capture_output=True,check=True,timeout=60).stdout.decode()
        assert 'data-result="passed-' in out,out[-300:]
        print('Viewport',width,out.split('data-result="')[1].split('"')[0],'chart and layout checks, eleven selections and resets OK')
