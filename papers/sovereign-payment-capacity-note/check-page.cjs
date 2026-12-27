// Run from the repository root with playwright-core and Chrome installed.
const {chromium} = require('playwright-core');
const fs = require('fs'), assert = require('assert').strict;
const {pathToFileURL, fileURLToPath} = require('url');
const file = 'docs/questions/sovereign-payment-capacity/index.html';
(async () => {
  const browser = await chromium.launch({channel:'chrome', headless:true});
  try {
    console.log('Chrome', browser.version());
    for (const width of [390,1280]) {
      const page = await browser.newPage({viewport:{width,height:844}});
      const errors = [];
      page.on('pageerror', e => errors.push(e.message));
      page.on('console', m => { if (m.type()==='error') errors.push(m.text()); });
      await page.goto(pathToFileURL(file).href);
      const click = selector => page.locator(selector).click({timeout:3000});
      const read = id => page.locator('#'+id).textContent();
      const size = async () => assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width);
      await size();
      for (const href of await page.locator('a').evaluateAll(as => as.map(a=>a.getAttribute('href')))) {
        if (href.startsWith('#')) assert.equal(await page.locator(href).count(),1,href);
        else if (!href.startsWith('http')) {
          const path=fileURLToPath(new URL(href,page.url()));
          assert(fs.existsSync(path.endsWith('/')?path+'index.html':path),href);
        }
      }
      for(const [id,ok] of Object.entries({us2011:true,usFallback:true,omt:true,lateCongress:false,greece:false})) {
        await click('[data-preset="'+id+'"]');
        assert.equal(await read('main-status')==='Payment cleared',ok);
        assert.match(await read('bal-check'),/true/);
      }
      await click('#dealersActive');
      for (const x of [79,80]) {
        await page.locator('#r0').evaluate((el,x)=>{el.value=x;el.dispatchEvent(new Event('input'))},x);
        assert.equal(await read('main-status')==='Payment cleared',x===80);
        assert.match(await read('bal-check'),/true/);
      }
      await click('#reset-main');
      assert.equal(await read('r0-val'),'0');
      await click('#remove-tax');
      assert.deepEqual(await Promise.all(['timing-sale-min','timing-no-min'].map(read)),['85','80']);
      for (const [i,n] of [0,9,28,44,56].entries()){
        await click('#stress-buttons button:nth-child('+(i+1)+')');
        assert.equal(await read('stress-count'),String(n));
      }
      await click('#proof summary');
      await size();
      assert.equal(await page.locator('pre code').textContent(),fs.readFileSync('CurrencyIssuerVsUser.lean','utf8').trim());
      const count = await page.evaluate(()=>{
        let count=0;
        for(let mask=0;mask<32;mask++) for(const cash of [0,20,100]) for(const bill of [0,100])
        for(const r0 of [0,40,79,80,100]) for(const cap of [0,40,80]) {
          const [canReserves,dealersActive,homeConsent,externalVeto,externalConsent]=[1,2,4,8,16].map(x=>!!(mask&x));
          const r=simulateRegime({cash,bill,r0,cap,canReserves,dealersActive,homeConsent,externalVeto,externalConsent});
          const room=cash+(dealersActive?(canReserves?Infinity:r0):0)+(homeConsent&&(!externalVeto||externalConsent)?cap:0);
          if(!r.balanced||r.paid!==(bill<=room)) throw Error(JSON.stringify(r));
          count++;
        }
        return count;
      });
      assert.deepEqual(errors,[]);
      console.log(width,'px, presets, controls, local links, Lean text,',count,'ledger cases OK');
      await page.close();
    }
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
