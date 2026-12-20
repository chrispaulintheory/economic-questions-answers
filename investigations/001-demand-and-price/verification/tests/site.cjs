'use strict';
const assert=require('node:assert/strict'),labs=require('../../website/experiments.js'),cases=require('./examples.json');
for(const [i,x,expected] of cases){
 const actual=labs[i][9](x)[0];
 assert.equal(actual.length,expected.length);
 actual.forEach((a,j)=>assert(Math.abs(a-expected[j])<1e-9,JSON.stringify([i,x,a,j,expected[j]])));
}
console.log('Passed',cases.length,'independent comparisons, absolute tolerance 1e-9');
for(const [i,lab] of labs.entries()){
 let count=0;
 function test(args){
  const ctrl=lab[3][args.length];
  if(ctrl){
   const [,v,a,b,d]=ctrl;
   const values=Array.isArray(a)?a.map((_,j)=>j):Array.from({length:1+Math.round((b-a)/d)},(_,j)=>a+j*d);
   for(const x of values)test([...args,x]);
   return;
  }
  const [m,n,series,note,dots=[]]=lab[9](args);
  assert(m.length===n.length&&note.length);
  assert([...m,...Object.values(series).flat(2),...dots.flat()].every(Number.isFinite));
  if(i===4){
   const [a,b,c]=args;
   for(let t=20;t<=90;t++){
    const p=t/10;
    assert((p-c)*Math.max(0,a-b*p)<=m[4]+1e-9);
    assert(Math.max(0,a-b*p)-12+p>=m[5]-1e-9);
   }
  }
  count++;
 }
 test([]);console.log(lab[0],count,'control combinations OK');
}
