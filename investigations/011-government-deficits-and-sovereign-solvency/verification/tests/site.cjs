const fs=require('fs'),vm=require('vm'),check=require('assert')
const app=vm.runInNewContext(['inputs','forecast','experiments'].map(k=>fs.readFileSync('website/'+k+'.js','utf8')).join('\n')+'\n;({lessons,forecast,compare})')
const cases={central:{},scheduled:{tax:0},elastic:{k:0},small:{k:3},fast:{k:60},cap:{k:60,policy:1},money:{policy:2,k:0},flight:{policy:2,k:0,flight:1},amplify:{k:40},short:{short:.8},safeSlump:{slump:4,shock:-1},safeBase:{slump:4,shock:-1,tax:0},shock:{shock:3},shockBase:{shock:3,tax:0}}
let n=0
for(const [name,params] of Object.entries(cases)){
 let lines=fs.readFileSync('models/forecast-scenarios/'+name+'.csv','utf8').trim().split(/\r?\n/),cols=lines.shift().split(',')
 let p=app.forecast(params)
 check.equal(p.length,61)
 lines.forEach((s,j)=>{
   let row=s.split(',')
   for(let [k,h] of Object.entries({quote:'yield10',b:'bonds',r:'reserves',y:'Y',face:'due',old:'oldPct',cost:'runRate',eff:'eff',loss:'leverageLoss',g:'growth',need:'gross',i:'ior'})){
      check(Math.abs(p[j][k]-Number(row[cols.indexOf(h)]))<1e-7,[name,j,k]);n++
   }
 })
}
console.log(n,'monthly cross-checks with Python and contract ledger')
let expected=['30','230','30','500','60','30','30','5','90','6','670','10','100']
app.lessons.forEach(([name,q,spec,fn],j)=>{
 let def=spec.map(a=>a[3]??a[2]),s=fn(...def)
 check(s.includes('>'+expected[j]+'<'),name+' '+s)
 let count=0
 for(let [idx,a] of spec.entries()){
  for(let v of (Array.isArray(a[1])?a[1].map((_,i)=>i):a.slice(1,3))){
   let inp=def.slice();inp[idx]=v
   let str=fn(...inp)
   check(!/NaN|Infinity|undefined/.test(str),name);count++
  }
 }
 console.log(name,count,'control endpoints')
})
check.deepEqual([...app.compare(20,20,80,10,20,80)],[40,20,30,90,0,0])
for(let policy=0;policy<4;policy++)for(let k of [0,65])for(let shock of [-1,3])for(let slump of [0,4])for(let short of [.1,.8])for(let flight of [0,.6])for(let tax of [0,1]){
 let p=app.forecast({policy,k,shock,slump,short,flight,tax})
 for(let row of p)check([row.b,row.r,row.y,row.cost].every(v=>v>=-1e-6&&Number.isFinite(v)),JSON.stringify({policy,k,shock,slump,short,flight,tax,row}))
}
console.log('256 corner paths, stocks and income finite and nonnegative')
