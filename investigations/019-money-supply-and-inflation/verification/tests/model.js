const fs=require('fs'), assert=require('assert'), simulate=require('../../website/model.js');
const rows=fs.readFileSync(process.argv[2],'utf8').trim().split('\n');
let n=0;
for (const row of rows){
  const [settings,expected]=JSON.parse(row);
  const actual=simulate(settings);
  assert.strictEqual(actual.length,9);
  expected.forEach((r,i)=>{
    assert.deepStrictEqual(Object.keys(r).sort(),Object.keys(actual[i]).sort());
    for(const key of Object.keys(r)){
      assert(Math.abs(r[key]-actual[i][key])<1e-9,JSON.stringify([settings,i,key,r[key],actual[i][key]]));
      n++;
    }
  });
}
console.log(rows.length,'paths,',n,'fields within 1e-9 of exact Python journal');
