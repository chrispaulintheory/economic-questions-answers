const assert=require('node:assert/strict');
const {calculate}=require('../../website/experiments.js');
const cases=require('./fixtures.json'),counts={};
for (const [id,input,want] of cases){
 const got=calculate(id,input);
 assert.equal(got.length,want.length);
 got.forEach((x,i)=>assert.ok(Math.abs(x-want[i])<1e-9,JSON.stringify({id,input,want,got})));
 counts[id]=(counts[id]||0)+1;
}
assert.equal(Object.keys(counts).length,11);
console.log('Passed',cases.length,'cases',counts);
