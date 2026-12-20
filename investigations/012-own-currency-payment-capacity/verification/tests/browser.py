"""Exercise the actual HTML in a temporary Chrome profile including archive runs."""
from pathlib import Path
import html,sys,subprocess,tempfile
site=Path(__file__).resolve().parents[2]/'website'
test="""<script>
try{
const get=s=>document.querySelector(s),all=s=>[...document.querySelectorAll(s)];
let count=0;
function check(ok,msg){if(!ok)throw Error(msg)}
const out=()=>get('#out').innerText;
function verify(){
 check(!/NaN|undefined|Infinity/.test(out())&&out().length>25,'output');
 check(document.documentElement.scrollWidth<=innerWidth+1,'overflow '+get('h2').innerText);
 check(!all('input,select').some(e=>!e.labels.length),'labels');
 count++;
}
function set(i,n){
 const el=get('#c'+i);el.value=n;el.dispatchEvent(new Event('input',{bubbles:true}));verify()
}
check(get('#lessons').hidden,'prediction');
for(const b of all('#predict button')){b.click();verify()}
check(all('nav button').length===7,'tabs');
all('nav button').forEach((b,j)=>{
 b.click(); verify();const start=out();
 all('input,select').forEach((e,i)=>{
   for(const val of (e.options?[...e.options].map(o=>o.value):[e.min,e.max]))set(i,val)
 });
 get('#reset').click();check(out()===start,'reset '+j);
 if(j===0){check(start.includes('Still owed'),'bound');set(2,80);check(out().includes('discharged'),'success')}
 if(j===1||j===6){
   for(let i=0;i<(j===1?8:2);i++){
     set(0,i);
     while(!get('#next').disabled){get('#next').click();verify()}
     if(j===6)check(out().includes(i?'unavailable':'withheld'),'evidence');
     else check(out().includes(i<4?'Invoice open 0':'Invoice open 100'),'journal');
     get('#prev').click();verify()
   }
 }
 if(j===2){set(0,1);check(out().includes('route is open'),'permission')}
 if(j===3){set(1,2);check(out().includes('Credited at 12:02'),'grace')}
 if(j===4){set(0,1);check(out().includes('blocked'),'preserve rule');set(1,1);check(out().includes('proceed'),'funding')}
 if(j===5){set(4,1);check(out().includes('Both can'),'prefix')}
});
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
    if len(sys.argv)>2:
        page.write_text(page.read_text().replace(test,"<script>document.querySelector('#predict button').click()</script>"))
        chrome(1230,'--screenshot='+str(Path(sys.argv[2]).resolve()))
