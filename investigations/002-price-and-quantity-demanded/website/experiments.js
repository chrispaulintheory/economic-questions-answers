'use strict';
const clamp=(v,m)=>Math.max(0,Math.min(m,v));
function income(p,m,t){
 return [m/(2*p),clamp((38-m)/(7-p),m/p),clamp((30-m+Math.log((8-2*p)/(p-1)))/(7-p),m/p)][t];
}
function revealed([a,b,c,m]){
 const rows=[[2,18,a],[3,18,b],[1,m,c]].map(([p,w,x])=>[p,w,x,w-p*x]);
 const slack=rows.map(([p,w])=>rows.map(([,,x,y])=>w-p*x-y));
 const path=slack.map(row=>row.map(v=>v>=0));
 for(let k=0;k<3;k++)for(let i=0;i<3;i++)for(let j=0;j<3;j++)path[i][j] ||= path[i][k]&&path[k][j];
 const bad=[[],[],[]],edges=[];
 rows.forEach(([,,x,y],i)=>rows.forEach(([,,u,v],j)=>{
  const edge=(i+1)+'→'+(j+1), diff=x!==u||y!==v;
  if(i!==j&&slack[i][j]>=0)edges.push(edge+(slack[i][j]>0?'*':''));
  if(i<j&&diff&&slack[i][j]>=0&&slack[j][i]>=0)bad[0].push(edge);
  if(i<j&&diff&&path[i][j]&&path[j][i])bad[1].push(edge);
  if(path[i][j]&&slack[j][i]>0)bad[2].push(edge);
 }));
 return {rows,bad,edges,slack};
}
const scenarios=[[4,5],[4,4],[1,1],[4.5,5],[1,0],[0,1],[4.5,3]];
function calculate(i,a){
 const [p,m,r,k,t]=a;
 switch(i){
 case 'A':return [t?m/(2*p):m/4*(2/p)**k*r];
 case 'B':return [m/2,m/p,m/r,+(p*k+r*t<=m)];
 case 'C':{
  const x=[k*m/(10*p),m*r/(p*(p+r)),clamp(4*r/p-1,m/p),m/(p+r),1+k*(m-p-r)/(10*p)][t];
  return [x,(m-p*x)/r];
 }
 case 'D':{const h=m/Math.sqrt(8*p);return [m/4,m/(2*p),h,(m+(p-2)*m/4)/(2*p),2*p*h-m,(p-2)*m/4]}
 case 'E':return [income(p,m,r),income(p,m+1,r)];
 case 'F':{const x=income(p,m,1),y=m-p*x,o=income(2,m,1);return [o,x,y,Math.min(8*x+2*y-38,x+y),0,x-o]}
 case 'G':return [[+(p<=6),+(p<6)],[1,1],[2,2],[Math.floor(20/p),Math.floor(20/p)]][m];
 case 'H':return revealed(a).bad.map(b=>+!b.length);
 case 'I':return [+(m>p),+(r+t>p+1),+(k>p+1)];
 case 'J':return scenarios[p];
 case 'K':return [p,m<2?10-p:p+6];
 }
}
if(typeof module!=='undefined')module.exports={calculate,revealed};
if(typeof document!=='undefined'){
const P=['Price p',3,2,5,.05],M=['Income m',18,16,26],R=['Other price r',1,1,3,.1],small=['Price p',3,2,3,.05];
const lessons={
 A:['Demand','Who put the slope in the curve?','Change the price, then switch rules. Try changing responsiveness or the price of an alternative.',[P,M,R,['Responsiveness e',1,0,3,.1],['Rule',0,['Assumed curve','Optimal choice']]],'Assumed x = (m/4)(2/p)ᵉ r. Optimal x = m/(2p) maximizes xy with px + ry ≤ m.','Choosing e ≥ 0 builds in the sign. The assumed schedule can even exceed the budget. Only the first rule uses e and r for x. The product buyer always spends half on x.','consumer-choice'],
 B:['Budget','Which baskets can you still afford?','Move the test basket. The shaded triangles include every affordable basket at the two prices.',[P,M,R,['Test x',4,0,13],['Test y',6,0,26]],'Compare 2x + ry ≤ m with px + ry ≤ m for nonnegative goods. The corners are the maximum amounts bought alone.','With the other terms held fixed, the new triangle fits inside the old one. A budget alone cannot select a point.','mathematical'],
 C:['Choice','Which basket ranks highest?','Switch rankings. Change the share for product or subsistence preferences. The dotted curves trace equal scores.',[P,M,R,['Share in tenths',5,1,9],['Ranking',0,['Cobb–Douglas','Square roots','Quasilinear','Matched pairs','Subsistence']]],'Old price 2. Spend m on px + ry. Maximize the score shown below. Only compare scores within a ranking.','A higher price can change the best mix or leave a corner unchanged. Matched pairs move together. The subsistence model reserves one of each good first.','consumer-choice'],
 D:['Compensation','How much would restore the old standard?','Compare cash held fixed, money for the same score and money to buy the old basket.',[P,M],'Maximize xy at r = 1. Hicks restores xy = m²/8. Slutsky restores the ability to buy the original basket.','The two transfers can differ because the buyer can substitute. First move to the protected amount, then withdraw the transfer. Their sum is the total change.','mathematical'],
 E:['Income','Does another dollar buy more x?','Move income across the whole range. Watch for a switch from normal to inferior, then try a price change.',[small,['Income m',18,12,26],['Ranking',1,['Product','Staple','Smooth C = 30']]],'With r = 1 plot x against m. Use m/(2p), (38−m)/(7−p), or (30−m+ln((8−2p)/(p−1)))/(7−p), clipped to the budget.','Inferior means buying less as income rises at this price. At low income the buyer can hit the all-staple corner. Inferiority alone gives no price sign.','mathematical'],
 F:['Giffen','Why buy more when money gets tight?','Start at 18. Compare the old staple purchase at 2 with the new purchase. Try 16 for a corner.',[small,['Income m',18,16,22]],'Rank by min(8x + 2y − 38, x + y). Spend exactly m. The optimum is the crossing (38−m)/(7−p) or the affordable limit, whichever is lower.','The old basket remains cheapest for its score. Removing compensation can push spending toward x. Lean proves the interval at 18. Exact optimization checks every slider pair. This establishes possibility only.','mathematical'],
 G:['Thresholds','When will a purchase stay the same?','Move the integer price across a threshold. Compare both tie choices.',[['Price p',6,1,10],['Rule',0,['One ticket','Commitment','Requirement','Whole packs']]],'Cash 20. A ticket pays 6 in value. A contract fixes one unit. A requirement fixes two. A pack buyer maximizes whole packs.','A flat stretch defeats strict decline. At a tie two quantities are optimal. Commitments and requirements are imposed here.','consumer-choice'],
 H:['Consistency','Can one ranking fit these choices?','Choose x for each visit. Remaining funds buy y. To force a violation try x₂ = 6 and x₃ = 0 with budget 8.',[['Visit 1 · p 2',4,0,9],['Visit 2 · p 3',5,0,6],['Visit 3 · p 1',4,0,18],['Third budget',0,['8','18']]],'An arrow points to another affordable choice. A star marks strict slack. WARP rules out mutual affordability of different choices. SARP rules out cycles across different baskets. GARP forbids a reachable basket with a strictly affordable return.','GARP decides finite rationalizability here under positive linear prices, exhaustion and local nonsatiation. A pass allows ties and leaves future predictions open.','revealed-preference'],
 I:['Signals','What if price carries news?','Try changing price alone, then adjust perceived quality, future prices or resale beliefs.',[['Price p',3,1,8],['Quality value q',4,0,10],['Future price f',3,0,10],['Resale value v',2,0,10],['Scarcity premium s',1,0,5]],'Separate one-unit decisions with ample cash. Buy for use if q > p, store if f + s > p + 1, speculate if v > p + 1. Carrying costs one. Ties go to zero.','Higher price alone never creates a buy here. Revised beliefs can reverse the comparison. These thresholds illustrate possible motives.','economic'],
 J:['Assumptions','Which change breaks the conclusion?','Compare each pair at prices 2 and 3. Switch the condition being tested.',[['Comparison',0,['Staple · cash','Staple · protected','Fixed target · pairs','Changing income','Two minimizers','Changing valuation','Product · cash']]],'Each case has its own premises, given below. The two points are selected quantities.','Read the comparison within its own model. A weak inequality allows equality.','logical'],
 K:['Causality','What could have generated the sales?','Choose an observed price, then change the mechanism while watching the highlighted point.',[['Observed price p',4,2,5],['Mechanism',0,['Along demand','Supply shift','Demand shift','Income','Expectations','Quality']]],'At trial price z the displayed demand and supply meet at p. The first two accounts trace the same falling data. The last four trace the same rising data.','An observed price and quantity alone cannot tell which conditions moved. Demand is downward in z in every constructed market.','empirical']
};
const $=id=>document.getElementById(id),fmt=x=>String(+x.toFixed(3)),pair=(x,y)=>'('+fmt(x)+', '+fmt(y)+')';
const colors=['#55628a','#087568','#a74623','#754884'];
const sample=(l,h,f,n=100)=>Array.from({length:n+1},(_,j)=>{const x=l+(h-l)*j/n;return [x,f(x)]});
function graph(xlabel,ylabel,lines,dots=[],shade=false){
 const pts=lines.flatMap(l=>l[1]).concat(dots);
 const w=Math.max(1,...pts.map(x=>x[0]))*1.05,h=Math.max(1,...pts.map(x=>x[1]))*1.07;
 const X=x=>55+x*440/w,Y=y=>248-y*205/h;
 let html='<svg viewBox="0 0 520 300" role="img" aria-label="'+ylabel+' versus '+xlabel+'"><text x="55" y="20">'+ylabel+'</text><text x="270" y="294" text-anchor="middle">'+xlabel+'</text>';
 for(let j=0;j<=4;j++){
  const x=w*j/4,y=h*j/4;
  html+='<path stroke="#dce6df" d="M55 '+Y(y)+'H495 M'+X(x)+' 43V248"/><text x="48" text-anchor="end" y="'+(Y(y)+5)+'">'+(+y.toFixed(1))+'</text><text text-anchor="middle" x="'+X(x)+'" y="269">'+(+x.toFixed(1))+'</text>';
 }
 let legend='';
 lines.forEach(([name,data,dash],j)=>{
  const c=colors[j],points=data.map(([x,y])=>X(x)+','+Y(y)).join(' ');
  if(shade)html+='<polygon fill="'+c+'" opacity=".13" points="55,248 '+points+'"/>';
  html+='<polyline fill="none" stroke="'+c+'" stroke-width="3" stroke-dasharray="'+(dash?'5 5':'none')+'" points="'+points+'"/>';
  legend+='<span style="color:'+c+'">'+name+'</span>';
 });
 for(const [x,y] of dots)html+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="5" fill="#182d31" stroke="white" stroke-width="1.5"/>';

 document.querySelector('.plot').innerHTML=html+'</svg>'+legend;
}
let current;
function render(){
 const i=current,inputs=[...$('controls').querySelectorAll('input,select')];
 let a=inputs.map(c=>{if(c.tagName==='INPUT')$(c.id+'v').value=c.value;return +c.value});
 if(i==='H'){a[3]=a[3]?18:8;inputs[2].max=a[3];a[2]=+inputs[2].value;$('c2v').value=a[2]}
 const [p,m,r,k,t]=a,[x,y,z,u,v,w]=calculate(i,a);
 let data=[],note='',set=(...l)=>data=l;
 const budget=price=>[[0,m/r],[m/price,0]];
 const old=calculate(i,[2,...a.slice(1)]);
 switch(i){
 case 'A':
 graph('Price','Units',[['Schedule',sample(2,5,b=>calculate(i,[b,...a.slice(1)])[0])]],[[p,x]]);
 set(['Quantity',x],['Spending on x',p*x],['Within budget',p*x<=m?'Yes':'No']);break;
 case 'B':
 graph('First good','Second good',[['Old',budget(2)],['New',budget(p)]],[[k,t]],true);
 set(['Old x maximum',x],['New x maximum',y],['Both y maxima',z],['Old basket cost',2*k+r*t],['New basket cost',p*k+r*t],['Affordable now',u?'Yes':'No']);note='The dot was '+(2*k+r*t<=m?'affordable':'unaffordable')+' at 2.';break;
 case 'C':{
 const d=k/10,score=(b,c)=>[b**d*c**(1-d),Math.sqrt(b)+Math.sqrt(c),4*Math.log(1+b)+c,Math.min(b,c),(b-1)**d*(c-1)**(1-d)][t];
 function curve(level){
  if(t===3)return [[level,m/r],[level,level],[m/2,level]];
  return sample(0,m/2,b=>[ (level/b**d)**(1/(1-d)),Math.sqrt(b)>level?-1:(level-Math.sqrt(b))**2,level-4*Math.log(1+b),0,b<=1?Infinity:1+(level/(b-1)**d)**(1/(1-d))][t],400).filter(([b,c])=>c>=0&&c<=1.3*m/r);
 }
 const l=score(...old),h=score(x,y);
 graph('First good','Second good',[['Old',budget(2)],['New',budget(p)],['Old score',curve(l),true],['New score',curve(h),true]],[old,[x,y]]);
 set(['Old choice',pair(...old)],['New choice',pair(x,y)],['Old score',l],['New score',h],['Change in x',x-old[0]],['Expenditure',p*x+r*y]);
 note=['xᵃ y¹⁻ᵃ','√x + √y','4 ln(1+x) + y','min(x,y)','(x−1)ᵃ (y−1)¹⁻ᵃ'][t]+'. Share a = '+d+' where applicable. Budget '+p+'x + '+r+'y = '+m+'.';break}
 case 'D':{
 const pts=[[x,m/2],[y,m/2],[z,p*z],[u,p*u]];
 graph('First good','Second good',pts.map((b,j)=>[['Old','Cash','Hicks','Slutsky'][j],[[0,2*b[1]],[2*b[0],0]]]),pts);
 set(...pts.map((b,j)=>[['Old','Cash','Hicks','Slutsky'][j],pair(...b)]),['Hicks transfer',v],['Slutsky transfer',w],['Hicks substitution',z-x],['Hicks income',y-z],['Slutsky substitution',u-x],['Slutsky income',y-u],['Total Δx',y-x]);break}
 case 'E':
 graph('Income','First good',[['Price 2',sample(12,27,b=>income(2,b,r))],['Selected price',sample(12,27,b=>income(p,b,r))]],[[m,x],[m+1,y]]);
 set(['At m',pair(x,m-p*x)],['At m + 1',pair(y,m+1-p*y)],['Income Δx',y-x],['Price Δx from 2',x-old[0]],['Over this dollar',y>x?'Normal':y<x?'Inferior':'Flat']);break;
 case 'F':
 graph('Price','First good',[['Cash choice',sample(2,3,b=>income(b,m,1))],['Affordable limit',sample(2,3,b=>m/b)],['Protected',[[2,x],[3,x]],true]],[[2,x],[p,y]]);
 set(['Old at 2',pair(x,m-2*x)],['New at '+p,pair(y,z)],['Old score',m-x],['New score',u],['Both transfers',(p-2)*x],['Substitution',v],['Income effect',w],['Total Δx',y-x]);note='Budgets 2x + y ≤ '+m+' and '+p+'x + y ≤ '+m+'. The same increasing, concave ranking gives unique choices.';break;
 case 'G':{
 let step=[];
 for(let b=1;b<=10;b++){const q=calculate(i,[b,m])[0];step.push([b,q],[Math.min(b+1,10),q])}
 graph('Integer price','Units',[['High selection',step]],[[p,x],[p,y]]);
 set(['High selection',x],['Low selection',y],['Cost at high',p*x]);note=['Buy below 6, either at 6, skip above 6.','One throughout 1–10.','Two throughout 1–10.','For n packs the interval is 20/(n+1) < p ≤ 20/n.'][m];break}
 case 'H':{
 const {rows,bad,edges,slack}=revealed(a);
 graph('First good','Second good',rows.map(([price,b],j)=>['Visit '+(j+1),[[0,b],[b/price,0]]]),rows.map(b=>b.slice(2)));
 set(...bad.map((b,j)=>[['WARP','SARP','GARP'][j],b.length?'Fail '+b.join(', '):'Pass']),['Afriat rationalizable',z?'Yes':'No'],...rows.map((b,j)=>['Visit '+(j+1),pair(...b.slice(2))]));
 note='Direct arrows excluding self: '+(edges.join(', ')||'none')+'. Money left pricing baskets 1, 2, 3 at each visit (negative means unaffordable): '+slack.map(b=>'['+b.join(', ')+']').join(' · ')+'.';break}
 case 'I':
 graph('Current price','Net value',[['Use',[[1,m],[8,m]]],['Storage',[[1,r+t-1],[8,r+t-1]]],['Resale',[[1,k-1],[8,k-1]]]].map(([name,pts])=>[name,pts.map(([b,l])=>[b,Math.max(0,l)])]),[[p,p]]);
 set(['Buy for use',x],['Buy to store',y],['Buy for resale',z]);note='The dot shows the current price against the three net valuations. Negative values are plotted at zero.';break;
 case 'J':
 graph('Price','First good',[['Selected pair',[[2,x],[3,y]],true]],[[2,x],[3,y]]);
 set(['Old units',x],['New units',y],['Weak fall',y<=x?'Yes':'No'],['Strict fall',y<x?'Yes':'No']);
 note=['Stable staple ranking, income 18. Staple purchases rise despite a smaller budget set.','Same ranking, cash 18 → 22 protects the old bundle.','Cheapest x,y ≥ 1 at positive prices. Uniqueness cannot force strict decline.','Product utility and cash 18 → 30. The fixed-income premise fails.','Cost menu (1,0) or (0,2). Choose the first at the tie. Selecting the other initially would give equality.','A ticket changes value from 1 to 5. The ranking changes.','Product utility and cash 18. Both optimal baskets are unique.'][p];break;
 case 'K':{
 const b=m<2?10:6+2*p,c=m<2?10-2*p:6;
 graph('Trial price z','Units',[['Demand',sample(2,5,h=>b-h)],['Supply',sample(2,5,h=>h+c)],['Observed path',sample(2,5,h=>calculate(i,[h,m])[1]),true]],[[x,y]]);
 set(['Price',x],['Sales',y],['Demand',b+' − z'],['Supply','z + '+c]);
 note=['Hold demand fixed and read sales at the quoted price.','Changing the supply intercept moves the intersection along the same demand.','An independent taste change shifts the intercept.','Let income above a baseline be 2p in these observations.','Let expected future savings add 2p to willingness to pay.','Let improved quality add 2p to willingness to pay.'][m];break}
 }
 $('metrics').innerHTML=data.map(([name,val])=>'<div>'+name+'<strong>'+(typeof val==='number'?fmt(val):val)+'</strong></div>').join('');
 $('why').textContent=note+' '+lessons[i][5];
}
function select(i){
 current=i;const [,question,todo,controls,rule,,ref]=lessons[i];
 document.querySelectorAll('nav button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.id===i));
 $('question').textContent=question;$('todo').textContent=todo;$('rule').textContent=rule;$('ref').href='../audits/'+ref+'-audit.md';
 $('controls').innerHTML=controls.map(([name,value,l,h,s=1],j)=>{
 const id='c'+j,options=Array.isArray(l);
 return '<label for="'+id+'">'+name+(options?'':'<output id="'+id+'v"></output>')+'</label>'+(options?'<select id="'+id+'">'+l.map((opt,k)=>'<option value="'+k+'" '+(k===value?'selected':'')+'>'+opt+'</option>').join('')+'</select>':'<input type="range" id="'+id+'" min="'+l+'" max="'+h+'" step="'+s+'" value="'+value+'">');
 }).join('');render();
}
for(const [id,[title]] of Object.entries(lessons)){
 const b=document.createElement('button');b.dataset.id=id;b.textContent=id+' · '+title;b.onclick=()=>select(id);document.querySelector('nav').append(b);
}
$('controls').oninput=render;$('reset').onclick=()=>select(current);select('A');
}
