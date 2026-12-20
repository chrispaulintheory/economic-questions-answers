const $=id=>document.getElementById(id), fmt=(n,d=2)=>n===null?'—':n.toLocaleString('en-US',{maximumFractionDigits:d})
function table(head,rows){
 return '<div class="table"><table><thead><tr>'+head.map(s=>'<th>'+s+'</th>').join('')+'</tr></thead><tbody>'+
 rows.map(row=>'<tr>'+row.map(n=>'<td>'+(typeof n==='number'?fmt(n):n)+'</td>').join('')+'</tr>').join('')+'</tbody></table></div>'
}
function chart(a,b=[],cut=null,end='Jan 2017',start='Jan 2012'){
 const values=a.concat(b,cut).filter(x=>x!==null),lo=Math.min(0,...values),hi=Math.max(lo+1,...values)
 const x=i=>80+i*535/(a.length-1),y=v=>207-(v-lo)*174/(hi-lo)
 const line=(v,c,dash='')=>'<polyline fill="none" stroke="'+c+'" stroke-width="3" stroke-dasharray="'+dash+'" points="'+v.map((n,i)=>n===null?'':x(i)+','+y(n)).join(' ')+'"/>'
 let h='<svg role="img" aria-label="Model paths. Values shown in accompanying table" viewBox="0 0 630 250" fill="#294646" font-size="15">'
 for(let i=0;i<=4;i++){
  let v=lo+i*(hi-lo)/4
  h+='<path stroke="#d9e4df" d="M80 '+y(v)+' H615"/><text x="72" text-anchor="end" y="'+(y(v)+5)+'">'+(Math.abs(v)>9999?v.toExponential(1):fmt(v,1))+'</text>'
 }
 return h+line(a,'#007468')+line(b,'#a36728','6 5')+(cut===null?'':line(a.map(()=>cut),'#af4055','3 5'))+
 '<text x="80" y="237">'+start+'</text><text x="615" text-anchor="end" y="237">'+end+'</text></svg>'
}
function mount(id,spec,draw){
 let box=$(id)
 box.innerHTML=spec.map(([name,low,high,val,step=1],j)=>'<label>'+name+(Array.isArray(low)?
 '<select>'+low.map((n,i)=>'<option value="'+i+'" '+(i===high?'selected':'')+'>'+n+'</option>').join('')+'</select>':
 '<span class="value"></span><input type="range" min="'+low+'" max="'+high+'" step="'+step+'" value="'+val+'">')+'</label>').join('')
 function update(){
  let vals=[...box.querySelectorAll('select,input')].map(el=>{if(el.previousElementSibling)el.previousElementSibling.textContent=el.value;return +el.value})
  draw(...vals)
 }
 box.oninput=update;update()
}
const screens=[['Italy · 7% yield','quote',7],['Yield · 6%','quote',6],['Auction proxy · 7.56%','quote',7.56],['Excess · 4 points','prem',4],['Bank loss · 25% of equity','loss',25],['Inflation · 6% yearly','pi',6],['FX cost · 20% yearly','fx',20],['Nominal funding gap · $bn','gap',0],['Contraction · annual %','real',0]]
function startForecast(){
 mount('settings',[['Event screen',screens.map(a=>a[0]),0],['Financing',['Market','4% cap','Money','Money + rate defense'],0],['Tax extension %',0,100,100,5],['Yield response (bp)',0,65,5.3,.1],['Flight sensitivity',0,.6,.1,.001],['External premium (pp)',-1,3,0,.1],['Growth drag (pp)',0,4,0,.25],['One-year share %',10,80,30,5]],(id,policy,t,k,flight,shock,slump,w)=>{
  let args={policy,tax:t/100,k,flight,shock,slump,short:w/100},p=forecast(args),q=forecast({...args,tax:0})
  let [title,key,cut]=screens[id],a=p.map(r=>r[key]),b=q.map(r=>r[key])
  let margin=v=>v===null?null:key==='real'?v:cut-v
  let hit=a.findIndex(v=>v!==null&&(cut?v>=cut:margin(v)<0))
  let when=j=>new Date(Date.UTC(2012,j,19)).toISOString().slice(0,7)
  $('metric').textContent=title
  $('plot').innerHTML=chart(a,b,cut)
  $('readout').textContent=(hit<0?'Screen not reached':'First monthly screen in '+when(hit))+' · Final margin '+fmt(margin(a[60]))+'. Negative means beyond the boundary. Nominal payments clear throughout.'
  $('timeline').innerHTML=table(['Month','Old due %','10y %','Cost $bn/y','Effective %','Real pace %','Rule','Margin'],[0,8,20,32,44,56,60].map(j=>{
    let r=p[j];return [when(j),r.old,r.quote,r.cost,r.eff,r.g,r.rule,margin(a[j])]
  }))
  $('explain').textContent='Old due is the cumulative share of the opening book that matured. Cost includes reserve interest. Growth is annualized. Rolling measures need twelve months. '+(policy>1?'No new private issues. Yield is a secondary quote. ':'')+(key==='gap'?'Zero means payable even without private bids. This cannot test whether an external rescue was politically chosen. ':'')+'A loss screen alone does not establish systemic distress. Extreme paths are extrapolations.'
  $('settings').dataset.state=JSON.stringify(args)
 })
}
const yn=['No','Yes'],money=(name,val=20,max=150)=>[name,0,max,val],yes=(name,val=1)=>[name,yn,val]
function compare(cash,inc,sp,service,loan,draw){
 const due=sp+service,gap=Math.max(0,due-cash-inc),borrow=Math.min(gap,loan),created=Math.min(gap-borrow,draw)
 return [cash+inc,borrow,created,due,Math.max(0,cash+inc+borrow+created-due),Math.max(0,gap-borrow-created)]
}
const lessons=[
 ['A · Household and issuer','Who can supply the missing balance?',[money('Income'),money('Expense',80),money('Opening funds'),money('Borrowing room'),money('Service',10),money('Issue capacity',80)],
 (i,s,b,l,d,m)=>table(['Entity','Cash + income','Borrow','Issue','Due','End cash','Unpaid'],[['User',...compare(b,i,s,d,l,0)],['Issuer',...compare(b,i,s,d,l,m)]]),'Change issue capacity. Cash is pooled, partial payment allowed. A remaining bill risks default. Figures in common units.'],
 ['B · Spend and tax','What changes on the bank statement?',[money('Spend',50,100),money('Tax',20,100)],
 (s,t)=>table(['Step','TGA','Reserves','Deposit','Private net Δ','Public external Δ'],[['Open',100,200,100,0,0],['Pay',100-s,200+s,100+s,s,s],['Collect',100-s+t,200+s-t,100+s-t,s-t,s-t]]),'Authorized payments in $bn. A TGA asset of Treasury is a liability of its central bank. Reserves and deposits have matching bank entries. See the full journal for counterparties.'],
 ['C · Buy a bond','Does Treasury receive the proceeds?',[['Buyer',['Household','Firm','Bank','Fund','Foreign saver','Central bank'],0],['Venue',['Primary','Secondary'],0],money('Face at par',30,100)],
 (buyer,sec,v)=>{
  const cb=buyer===5,bank=buyer===2,nonbank=!cb&&!bank
  return table(['Changes $bn','TGA','Reserves','Deposits','Bonds'],[['Treasury',sec?0:v,0,0,sec?0:-v],['Central bank',sec?0:-v,cb?(sec?-v:0):(sec?0:v),0,cb?v:0],['Bank',0,cb?(sec?v:0):(sec?0:-v),(nonbank?v:0)-(sec?v:0),bank?v:0],['Nonbank buyer',0,0,nonbank?-v:0,nonbank?v:0],['Prior holder',0,0,sec?v:0,sec?-v:0]])
 },'Signed claims. Negative includes increased liabilities. The prior holder is a distinct saver. Assume sufficient balances and permission. Coupons attach to paper, reserves may also earn interest.'],
 ['D · Persistent deficits','Can nominal debt rise while its ratio falls?',[money('Annual purchases $bn',120,400),money('Revenue $bn',100,400),money('Fixed annual interest $bn',10,50),['Nominal growth %',-3,10,5],money('Initial debt $bn',500,1000)],
 (g,t,i,n,b)=>{
  let d=g+i-t,rows=Array.from({length:11},(_,j)=>[j,b+j*d,100*(b+j*d)/(1000*(1+n/100)**j),j?d:0,j?i:0,j?d:0])
  return chart(rows.map(r=>r[2]),[],null,'10','0')+table(['Year','Net stock','% GDP','Deficit','Interest','Outside balance'],rows)
 },'Hold dollar interest fixed, borrow net at par. Initial GDP $1tn. Negative stock denotes net assets with separate gross obligations. Graph shows the ratio.'],
 ['E · Rates and growth','Does the ratio settle down?',[['Effective rate %',0,10,2,.5],['Growth %',-3,10,5,.5],['Primary deficit % GDP',-5,8,2,.5],['Start % GDP',0,180,60]],
 (i,g,d,b)=>{
  let a=(100+i)/(100+g),vals=[b];while(vals.length<61)vals.push(a*vals.at(-1)+d)
  let msg=a<1?'Converges to '+fmt(d/(1-a))+'%':Math.abs((a-1)*b+d)<1e-10?'Stationary at these inputs':a===1?'Linear drift':'Diverges from the fixed point'
  return msg+chart(vals,[],null,'60','0')+table(['Year','Net stock % GDP'],[0,1,5,10,30,60].map(j=>[j,vals[j]]))
 },'Next ratio = prior × (100 + rate)/(100 + growth) + primary gap in points. Constant rates, signed net claims and no monetary substitution.'],
 ['F · Union and independent issue','What happens when principal falls due?',[money('Revenue',40),money('Spending',50),money('Maturing face',100),money('Market funds',70),money('Support',10),yes('National issue enabled')],
 (t,g,m,b,s,a)=>table(['Regime','Maturing','Gross need','New market','Public issue','Unpaid'],[0,a].map((k,j)=>{let r=compare(s,t,g,m,b,500*k);return [j?'National':'Union',m,Math.max(0,g+m-t),r[1],r[2],r[5]]})),'Support is committed before payment. National issue covers any residual if enabled. Union support in reality is conditional.'],
 ['G · C only, legal constraints','Which permission binds?',[money('Treasury balance',20),money('Bills due',100),money('Market offer',80),money('Statutory room',50),yes('Direct credit allowed',0),yes('Payment approved')],
 (b,p,m,h,c,a)=>{let r=compare(b,0,p,0,Math.min(m,h),c*p);return table(['Technical issue','Authorized','Draw','End TGA','Unpaid'],[['Up to '+p,a?p:0,a?r[2]:0,a?r[4]:b,a?r[5]:p]])},'Comparison C only. Direct credit exempt from modeled cap. No funding actions if the instruction itself is barred.'],
 ['H · Foreign currency','Can reserves buy the required currency?',[money('Foreign share %',50,100),money('Domestic issue',100,300),money('FX reserves',10,100),['Local per foreign',1,5,2,.5],money('Available export FX',10),money('Peg conversions',0,50)],
 (f,m,r,e,x,p)=>{let local=100-f,fx=f+p,available=r+x+Math.max(0,m-local)/e;return table(['Local due','Local gap','FX due','FX available','FX short'],[[local,Math.max(0,local-m),fx,available,Math.max(0,fx-available)]])},'Split a basket of 100 claims into local and foreign units. Domestic payments first. Conversion at the displayed quote assumes willing sellers.'],
 ['I · Real capacity','Can extra spending call forth more goods?',[money('Extra public demand',10,70),money('Initial unemployment %',20,50),money('Plant limit',120,180),money('Bottleneck loss',0,50),money('Response %',100,100),money('Imports available',0,60)],
 (s,u,c,l,r,m)=>{let employed=100-u,supply=Math.max(0,Math.min(c-l,employed+Math.min(u,s*r/100))),q=Math.min(employed+s,supply+m),dom=Math.min(q,supply)
 return table(['Paid','Output','Employed','Imported','Utilization %','Price'],[[s,dom,dom,q-dom,c?100*dom/c:null,q?(employed+s)/q:'No goods']])},'One worker per unit, 100 workers. Base demand equals initial employment. Imports fill gaps. Fixed nominal bids divided by goods determine price. No supply means rationing.'],
 ['J · Three balances','Who holds the offsetting balance?',[['Solve for',['Domestic','Foreign','Government'],0],['First balance',-50,50,-10],['Second balance',-50,50,4]],
 (k,a,b)=>{let v=[a,b];v.splice(k,0,-a-b);return table(['Domestic','Foreign','Government','Sum'],[[...v,0]])},'The two sliders set the remaining columns in displayed order. Surpluses positive. The identity predicts no employment response.'],
 ['K · Recession','What changes if purchases are cut to taxes?',[money('Purchases',50),money('Lump tax',20),money('Autonomous private demand',100,300),['Saving share %',10,100,20,5],money('Extra desired saving',0,100),money('Potential output',800,1200)],
 (g,t,a,z,s,c)=>table(['Policy','Output','Demand gap','Budget','Private net'],[g,t].map((v,j)=>{let y=(a-s+v-(1-z/100)*t)/(z/100);return [j?'Balanced':'Initial',y<0?'Infeasible':Math.min(c,y),y<0?'—':y-c,t-v,v-t]})),'Closed economy. Planned spending = autonomous − extra saving + (1−saving share)(income−tax) + purchases. Negative solution outside domain. Excess demand at capacity requires rationing.'],
 ['L · Exchange institutions','Which change closes the cash gap?',[yes('Enable national route'),yes('Ban direct finance'),money('Common support',5),money('Face offered',90),['Coupon % on old 100',0,15,7],money('Foreign share of principal',0,100),money('FX reserves',10),money('Face cap',100)],
 (issue,ban,s,f,i,fx,r,h)=>table(['Stylized','Net proceeds','Issue','Unpaid local','FX gap'],['US','Greece','Swap'].map((label,j)=>{
  let direct=j===2&&issue&&!ban,support=j===0?0:s,price=direct||support>=20?1:.8,market=price*Math.min(f,h),a=compare(20+support,0,100-fx,i,market,direct?200:0)
  return [label,a[1],a[2],a[5],Math.max(0,fx-r)]
 })),'Common starting bill. US open-market-only proxy with no conditional loan. Greece adds support. Swap permits a new national route. No FX conversion, coupon local. Bids recover to par under direct assurance or assumed support of 20. Prices illustrative.'],
 ['M · Remove assumptions','Which conclusion survives?',[yes('Issue power'),yes('Domestic unit'),yes('Fiscal route'),yes('Final transfer works'),['Goods price',1,5,1],money('Maturing face',80)],
 (i,d,c,t,p,m)=>{let draw=i*d*c*m,due=20+m,paid=t?20+draw:0;return table(['Due','Advance','Paid','Unpaid','Goods purchasable'],[[due,draw,paid,due-paid,paid/p]])},'Start with 20 matching units. No other offers. Removing any required step leaves a gap on positive maturities. A higher price affects goods alone. Issuing principal and repaying it are financing flows, separate from the 20 expense.']
]
function startLesson(){
 let [title,q,spec,fn,text]=lessons[+$('lesson').value]
 $('question').textContent=q;$('reason').textContent=text
 mount('controls',spec,(...args)=>{$('result').innerHTML=fn(...args)})
}
function boot(){
 $('lesson').innerHTML=lessons.map(([s],i)=>'<option value="'+i+'">'+s+'</option>').join('')
 $('restore').onclick=startForecast;$('again').onclick=startLesson;$('lesson').onchange=startLesson
 $('reveal').onclick=()=>{
  $('note').textContent=$('metric').textContent+' · '+($('opinion').value.trim()||'Judgment deferred')+' · '+$('readout').textContent
  $('later').hidden=false
 }
 startForecast();startLesson()
}
if(typeof document!=='undefined')boot()
