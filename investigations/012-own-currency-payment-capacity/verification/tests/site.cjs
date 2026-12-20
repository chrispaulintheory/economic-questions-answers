const assert=require('assert').strict,fs=require('fs'),vm=require('vm')
const calc=require('../../website/experiments.js')
for (const [k,items] of Object.entries(require('./cases.json'))){
 for(const [input,result] of items)assert.deepEqual(calc[k](...input),result,JSON.stringify([k,input]))
 console.log(k,items.length,'exact fixture comparisons')
}
const data=vm.runInNewContext(fs.readFileSync(__dirname+'/../../website/ledger.js','utf8')+'ledger')
assert.equal(Object.keys(data).length,8)
for(const [k,rows] of Object.entries(data)){
 const paid=['bank','tax','advance','saver'].includes(k)
 for (const r of rows){
  for (const view of [r.public,r.books]){
   for(const z of Object.values(view)){
    const sum=v=>Object.values(v).reduce((a,b)=>a+b,0)
    assert.equal(sum(z.assets)-sum(z.liabilities),z.W)
   }
  }
  assert.equal(r.public.P.L,r.books.T.L+r.books.C.L-r.claims.cash-r.claims.advance)
  assert.equal(r.public.P.A,r.books.T.A+r.books.C.A-r.claims.cash-r.claims.advance)
 }
 const r=rows[rows.length-1].claims
 assert.equal(r.invoice,paid?0:100)
 assert.equal(r.reserves,({bank:220,tax:220,saver:220,advance:300,late:120,partial:121,none:200,outage:300})[k])
 assert.equal(r.deposit,k==='tax'||k==='saver'?120:200)
 assert.equal(r.transit,k==='outage'?100:0)
}
console.log('B/E all 8 traces, both boundaries, reserve and supplier controls OK')
