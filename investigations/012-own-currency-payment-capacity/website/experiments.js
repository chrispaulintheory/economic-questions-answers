'use strict';
const calc={
 A(b,p,l){const need=Math.max(p-b,0);return [need,Math.max(need-l,0),b+l>=p]},
 C(rule,yes,bid){return [rule===2||(rule===1&&!!yes),!!bid]},
 D(t,g,first){
   const noon=t<0||(first&&t===0);
   const paid=noon?0:g>0&&t<=g?g:null;
   return [paid,paid===null?100:0]
 },
 F(b,x,y,dx,dy,priority){
   const a=x<=b+40*dx,c=y<=b+40*dy;
   const both=x+y<=b+40*Math.max(dx,dy)&&a&&c;
   return [a,c,both,+(a&&(both||!priority||!c)),+(c&&(both||priority||!a))]
 }
};
if(typeof module!=='undefined')module.exports=calc;
if(typeof document!=='undefined'){
const q=s=>document.querySelector(s),txt=el=>q(el).textContent;
const bookNames={T:'Treasury',C:'Central bank',P:'Public sector',B:'Commercial bank',S:'Supplier',H:'Saver'};
const names=['Missing 80','Follow the money','Authority','Deadline','Consolidation','Two creditors','Evidence'];
const labels=['Advance','Tax collection','Sale to bank','Sale to saver','Partial sale','Late sale','Outage','No funds'];
const routes=['advance','tax','bank','saver','partial','late','outage','none'];
const yn=['No','Yes'];
const math='mathematical-audit',books='accounting-audit';
const lessons=[
['How much is missing?','Set credit to 79, then 80. The automatic instruction uses only what is needed.',
 [['Opening cash',20,0,200],['Invoice',100,0,200],['Available credit',79,0,200]],
 'Minimum = max(0, bill − cash). If funds fall short there is no partial payment. All credit amounts up to the limit are usable immediately. At 20 + 80 the 100 bill clears. At 20 + 79 it stays open.',math],
['What changes on each balance sheet?','Choose a funding source. Advance one event at a time. The left side of each arrow shows the position just before the event.',
 [['Route',0,labels],['Event',0,0,4]],
 'Assets = liabilities + net worth. A bond is a promise to pay later. Transit is money the bank still owes Treasury. After a saver sale and full payment, reserves are 220 and the saver holds 80 of bonds. No new income at settlement.',books],
['Who controls the next move?','Change the lending rule and the two responses. The power to issue unlimited bank reserves stays fixed.',
 [['Fiscal advance',0,['Forbidden','Needs consent','Binding on request']],['Central bank volunteers',1,yn],['Market offers 80',0,yn]],
 'The Treasury requests 80. A binding line or permission plus consent works. Otherwise only a timely bid works. Try forbidden with no market offer, then add consent under a discretionary rule. All transfers here are timely and authorized.',math],
['When can the bank credit the supplier?','Slide the 80 auction proceeds across noon. All amounts are final when posted. Compare two orders at noon.',
 [['Receipt, minutes from noon',1,-5,5],['Grace in minutes',0,0,5],['Tie at noon',1,['Instruction first','Receipt first']]],
 'The operator tries at noon and, if allowed, once more at grace expiry after receipts. Closing cash = 20 + 80 − payments. A receipt one minute late fails without grace. With two minutes of grace it clears at 12:02. A cure can still be late relative to the original due time.',math],
['Does grouping the accounts change the rules?','Switch reporting boundaries. Then change the authority to draw. Compare the positions after the funding decision, before the payment.',
 [['Reporting view',0,['Separate','Consolidated']],['Advance authorized',0,yn]],
 'Offset public assets and liabilities held against each other. The 80 draw disappears within the combined accounts. Public liabilities remain 300 at this stage either way. The operator still checks Treasury cash.',books],
['Who can be paid together?','Both claims are indivisible. A receipt of 40 arrives at 12:01 before payments. Reserve funds for the priority claim if feasible, then fit the other if possible.',
 [['Cash',100,0,160,20],['A amount',60,20,100,20],['B amount',60,20,100,20],['A due',0,['Noon','12:01']],['B due',0,['Noon','12:01']],['Priority',0,['A first','B first']]],
 'At each deadline the cumulative paid amount cannot exceed cash plus usable receipts. With 100 and two 60 bills at noon, either fits alone. Move one due time to 12:01 and both fit. No rollover or partial payment.',math],
['Can you tell why the supplier waited?','Both suppliers report the same miss. Reveal one record at a time. Leave the file unresolved until you have enough evidence.',
 [['Case',0,['Harbor','Orchard']],['Records revealed',0,0,4]],
 'A missing payment does not prove a missing route. Both cases have functioning banks and a valid invoice. Harbor could use 80. Orchard has a certified complete menu with no usable funds beyond 20. Partial records leave the cause open. These are invented teaching cases.','semantic-audit']
];
let index=0,v=[];
const table=(cap,h,rows)=>'<table><caption>'+cap+'</caption><thead><tr>'+h.map(c=>'<th scope="col">'+c+'</th>').join('')+'</tr></thead><tbody>'+rows.map(r=>'<tr>'+r.map((c,i)=>i?'<td>'+c+'</td>':'<th scope="row">'+c+'</th>').join('')+'</tr>').join('')+'</tbody></table>';
const big=(s,b=true)=>'<strong class="big '+(b?'good':'bad')+'">'+s+'</strong>';
const p=s=>'<p>'+s+'</p>', ok=b=>b?'Yes':'No';
const clock=n=>n<0?'11:'+(60+n):'12:0'+n;
function items(o){return Object.entries(o).filter(([k,n])=>n).map(([k,n])=>k+' '+n).join(', ')||'—'}
function balance(old,now){
 return table('Balance sheets • units',['Holder','Assets','Liabilities','Net worth'],Object.keys(now).map(k=>{
   const change=side=>{
     const a=items(old[k][side]),b=items(now[k][side]);return a===b?a:a+' → '+b
   };
   return [bookNames[k],change('assets'),change('liabilities'),now[k].W]
 }))
}
function render(){
 let s='';
 if(index===0){
  const [b,bill,l]=v,[need,gap,paid]=calc.A(...v);
  s=big(paid?'Claim discharged':'Still owed '+bill,paid);
  const pct=n=>100*n/(bill||1)+'%';
  s+='<div class="bar" aria-hidden="true"><i style="width:'+pct(Math.min(b,bill))+'"></i><b style="width:'+pct(Math.min(need,l))+'"></b><em style="width:'+pct(gap)+'"></em></div>';
  s+=p('Cash toward bill '+Math.min(b,bill)+' · Credit usable toward gap '+Math.min(need,l)+' · Uncovered '+gap);
  s+=table('Funding test',['Item','Units'],[['Minimum extra',need],['Total available',b+l],['Shortfall',gap],['Actual draw',paid?need:0],['Supplier receives',paid?bill:0]])
 }else if(index===1){
  const rows=ledger[routes[v[0]]],r=rows[v[1]],z=r.claims;
  s=big(r.time+' · '+r.action,z.invoice===0||r.time<'12:00')+p('Invoice open '+z.invoice+' · New Treasury borrowing '+(z.advance+z['bank bond']+z['saver bond'])+' · Accessible supplier deposit '+z['supplier deposit']);
  s+=balance(rows[Math.max(v[1]-1,0)].books,r.books);
  const entry=a=>a.map(([k,n])=>k+' '+n).join(', ')||'—';
  s+=table('This entry',['Unit','Debit','Credit'],Object.keys(r.books).map(k=>[bookNames[k],entry(r.dr[k]),entry(r.cr[k])]))
 }else if(index===2){
  const [draw,bid]=calc.C(...v);
  s=big(draw||bid?'A route is open':'Only 20 reachable',draw||bid);
  s+=table('Two routes for the same 80',['Decision','Result'],[['Central bank',v[0]===0?'Cannot credit Treasury':v[0]===2?'Must honor request':draw?'Approves':'Declines'],['Market bidders',bid?'Accept bond for 80':'No timely offer'],['Treasury',draw?'Draw 80':bid?'Issue bond':'No funding step left'],['Bank',draw||bid?'Credit supplier 100':'No payment']]);
  s+=p(draw&&bid?'Either route works alone. Use just one.':draw||bid?'There is no second route in this menu.':'Changing the law is a separate experiment.')
 }else if(index===3){
  const [t,g,first]=v,[when,cash]=calc.D(...v);
  const events=[[t,first?0:2,'Auction settles',80],[0,1,'Noon run',0]];
  if(g&&when!==0)events.push([g,3,'Last retry',0]);
  let bal=20;
  s=big(when===null?'No credit by cut-off':'Credited at '+clock(when),when!==null);
  s+=table('100 committed · deadline '+clock(g),['Time','Event','Cash after'],[[clock(-6),'Opening',20],...events.sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(([at,ord,label,n])=>{
    bal+=n;
    if(!n){if(when===at){bal-=100;label+=' · paid'}else label+=' · rejected'}
    return [clock(at),label,bal]
  })]);
  s+=p('Day receipts 80 · Closing cash '+cash+' · Still owed '+(when===null?100:0))
 }else if(index===4){
  const [united,auth]=v,r=ledger.advance[auth],key=united?'public':'books';
  s=big(auth?'Payment can proceed':'Payment blocked',auth)+p('Underlying Treasury cash '+r.claims.cash+'. '+(united?'Eliminated':'Shown separately')+' within government — cash '+r.claims.cash+' and advance '+r.claims.advance+'.');
  s+=balance(ledger.advance[0][key],r[key])
 }else if(index===5){
  const [b,x,y,dx,dy,priority]=v,[a,c,both,m,n]=calc.F(...v);
  s=big(both?'Both can be paid':'Joint funding falls short',both);
  s+=table('Same funding pool',['Claim','Alone?','Priority plan'],[['A · '+x,ok(a),m?'Pay at '+clock(dx):'Delayed'],['B · '+y,ok(c),n?'Pay at '+clock(dy):'Delayed']]);
  s+=table('Test all claims together',['By','Due','Available','Gap'],[0,1].map(d=>{const need=x*(dx<=d)+y*(dy<=d),cap=b+40*d;return [clock(d),need,cap,Math.max(0,need-cap)]}));
  s+=p('At equal times, process '+(priority?'B':'A')+' first if included. Delayed claims have no guaranteed later payment.')
 }else {
  const [which,level]=v;
  const clues=['No deposit at noon.','The opening cash record shows 20.','Payment is authorized. A central bank line is lawful if offered.',which?'The line was declined. Other routes have not yet been checked.':'A binding offer of 80 was ready at 11:30.',which?'A valid instruction was rejected for funds. Complete records exclude every other timely source.':'Treasury withheld the request and the instruction despite the usable offer.'];
  s=big(level<3||which&&level<4?'Unresolved':which?'Funding unavailable':level===3?'An unused route existed':'Payment withheld',!which&&level>=3);
  s+='<ol>'+clues.slice(0,level+1).map(a=>'<li>'+a+'</li>').join('')+'</ol>'
 }
 q('#out').innerHTML=s;
 v.forEach((n,i)=>{const e=q('#c'+i);e.value=n;if(e.type==='range')q('#v'+i).textContent=n});
 if(q('#next')){q('#next').disabled=v[1]>=+q('#c1').max;q('#prev').disabled=!v[1]}
}
function show(j){
 index=j;
 const [title,todo,defs,rule,ref]=lessons[j];
 v=defs.map(x=>x[1]);
 document.querySelectorAll('nav button').forEach((b,i)=>b.setAttribute('aria-pressed',i===j));
 q('h2').textContent=title;q('#todo').textContent=todo;
 q('#controls').innerHTML=defs.map(([label,n,min,max,step],i)=>{
   let select=Array.isArray(min);
   return '<label for="c'+i+'">'+label+(select?'':'<output id="v'+i+'"></output>')+'</label>'+(select?'<select id="c'+i+'">'+min.map((x,k)=>'<option value="'+k+'">'+x+'</option>').join('')+'</select>':'<input type="range" id="c'+i+'" min="'+min+'" max="'+max+'" step="'+(step||1)+'">')
 }).join('');
 if(j===1||j===6){
   q('#controls').insertAdjacentHTML('beforeend','<div class="actions"><button id="prev">Back</button><button id="next">'+(j===1?'Next event':'Reveal record')+'</button></div>');
   q('#prev').onclick=()=>{v[1]--;render()};q('#next').onclick=()=>{v[1]++;render()}
 }
 defs.forEach((_,i)=>q('#c'+i).oninput=e=>{
   v[i]=+e.target.value;
   if(!i&&(j===1||j===6)){v[1]=0;if(j===1)q('#c1').max=ledger[routes[v[0]]].length-1}
   render()
 });
 q('#rule').innerHTML='<small>Assumptions and check</small>'+p(rule)+'<a href="../audits/'+ref+'.md">Model and limits</a> · <a href="../verification/tests/site.cjs">Test cases</a> · <a href="../knowledge-register.md">Findings</a>';
 render()
}
q('nav').innerHTML=names.map((s,i)=>'<button>'+String.fromCharCode(65+i)+' · '+s+'</button>').join('');
document.querySelectorAll('nav button').forEach((b,i)=>b.onclick=()=>show(i));
q('#reset').onclick=()=>show(index);
document.querySelectorAll('#predict button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('#predict button').forEach(el=>el.setAttribute('aria-pressed',b===el));
 q('#answer').textContent='Both outcomes are possible. Can Treasury obtain 80 and complete the credit in time? Try the rules below.';
 q('#lessons').hidden=false;show(0)
});
}
