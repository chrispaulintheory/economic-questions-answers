"use strict";
const simulate = require("../website/model.js");
const assert = require("assert").strict;
const settings = {initial:100,weekly:0,start:13,limit:0,credit:false};
assert.deepEqual(simulate(settings).stop,{week:13,transfer:0,mature:100,gross:100,issue:0,gap:100});
assert.equal(simulate({...settings,limit:99}).stop.gap,1);
assert.equal(simulate({...settings,credit:true}).rows[13].draw,100);
assert.equal(simulate({...settings,credit:true,start:0}).rows[13].mature,0);
assert.equal(simulate({...settings,start:40}).rows[39].issue,100);
let n = 0;
for(const initial of [0,1,100,10000]) for(const weekly of [0,1,7,10000])
for(const start of [0,1,12,13,14,26,39,40]) for(const limit of [0,1,99,100,101,50000])
for(const credit of [true,false]) {
  const {rows,stop} = simulate({initial,weekly,start,limit,credit});
  // Reconstruct by maturity cohort. Once a shortfall is moved to
  // advances it is removed permanently from this cohort.
  const q = Array(13).fill(0);
  let total = 0;
  for (const row of rows) {
    const i = row.week % 13;
    const cost = weekly + (row.week === 0 ? initial : 0);
    assert.equal(row.mature,q[i]);
    q[i] += cost;
    const cap = row.week < start ? Infinity : limit;
    const short = Math.max(0,q[i]-cap);
    assert(credit || !short);
    q[i] -= short;
    total += cost;
    assert.equal(row.draw,short);
    assert.equal(row.issue,q[i]);
    assert.equal(row.stock,q.reduce((a,b)=>a+b,0));
    assert.equal(row.advances,total-row.stock);
    assert.equal(row.paid,total);
  }
  if(stop) {
    assert(!credit && stop.week===rows.length && stop.week>=start);
    assert.equal(stop.gap,q[stop.week%13]+weekly+(stop.week===0?initial:0)-limit);
    assert(stop.gap>0);
  } else assert.equal(rows.length,40);
  n++;
}
console.log(n,"interactive cases and five maturity checks passed");
