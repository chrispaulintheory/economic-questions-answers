"""Use a private temporary profile, embedding the local page into a test harness."""
from pathlib import Path
import html,sys,subprocess,tempfile
site=Path(__file__).resolve().parents[2]/'website'
test="""<script>
try {
let count=0
function verify(){
 if(document.documentElement.scrollWidth>innerWidth+1)throw Error('overflow '+$('lesson').value)
 if(/NaN|undefined|Infinity/.test($('result').innerText+$('timeline').innerText))throw Error('numbers')
 if(!$('result').querySelector('table')||!$('plot').querySelector('svg'))throw Error('render')
 if([...document.querySelectorAll('input,select,textarea')].some(el=>!el.labels.length))throw Error('labels')
 count++
}
if(!$('later').hidden)throw Error('outcome exposed')
for(let option of $('lesson').options){
 $('lesson').value=option.value;startLesson();verify()
 for(let el of $('controls').querySelectorAll('input,select')){
  let old=el.value;el.value=el.max||el.options.length-1;el.dispatchEvent(new Event('input',{bubbles:true}));verify();el.value=old
 }
 $('again').click()
}
for(let el of $('settings').querySelectorAll('input,select')){
 let prior=el.value
 for(let v of el.options?[...el.options].map(x=>x.value):[el.min,el.max,prior]){
   el.value=v;el.dispatchEvent(new Event('input',{bubbles:true}));verify()
 }
 el.value=prior
}
$('restore').click();$('opinion').value='unsure';$('reveal').click()
if($('later').hidden||!$('note').textContent.includes('unsure'))throw Error('reveal')
document.body.dataset.result='PASS '+count+' checks at inner width '+innerWidth
}catch(e){document.body.dataset.result='FAIL '+e.message}
if(parent!==window)parent.postMessage(document.body.dataset.result,"*");
</script>"""
with tempfile.TemporaryDirectory() as tmp:
    page=Path(tmp)/'test.html'
    page.write_text((site/'index.html').read_text().replace('<head>','<head><base href="'+site.as_uri()+'/">').replace('</body>',test+'</body>'))
    def chrome(width,*args):
        return subprocess.run([sys.argv[1],'--headless','--disable-background-networking','--no-first-run','--disable-sync','--user-data-dir='+tmp+'/profile','--window-size='+str(width)+',1200',*args,page.as_uri()],capture_output=True,timeout=100,check=True).stdout.decode()
    original=page.read_text()
    for width in [390,1230]:
        # Chrome enforces a minimum outer width on some systems.
        if width==390:
            page.write_text('<!doctype html><body><script>onmessage=e=>document.body.dataset.result=e.data</script><iframe width="390" height="1200" srcdoc="'+html.escape(original)+'"></iframe></body>')
        else:page.write_text(original)
        out=chrome(width,'--dump-dom')
        assert 'data-result="' in out,out[-300:]
        result=out.split('data-result="')[1].split('"')[0]
        print(width,result,flush=True)
        assert result.startswith('PASS') and result.endswith('width '+str(width))
