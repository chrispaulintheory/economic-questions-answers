const el=id=>document.getElementById(id);
const metrics={price:'Unit price',inflation:'Inflation',money:'Deposits',base:'Base',spent:'Spending',output:'Production',orders:'Orders',sold:'Units sold',unfilled:'Unfilled bids',repay:'Debt repaid',F_inventory:'Inventory',private:'Private net claims'};
const accounts={cash:'Treasury cash',reserve:'Reserves',bill:'Bills',deposit:'Deposits',loan:'Loans',inventory:'Stock',worth:'Net worth'};
const actors={T:'Treasury',C:'Fed',B:'Bank',A:'Household A',H:'Household B',F:'Firm'};
const number=x=>Number(x.toFixed(2)).toLocaleString('en-US');
function fmt(k,x){
  if(k==='inflation')return number(x)+'%';
  if(['output','sold','F_inventory','inventory'].includes(k))return number(x);
  return (x<0?'−':'')+'$'+(k==='price'?Math.abs(x).toFixed(2):number(Math.abs(x)));
}
function cell(k,x,y){
  return '<td class="'+(Math.abs(x-y)>1e-9?'changed':'')+'">'+fmt(k,x)+'<span>'+fmt(k,y)+'</span></td>';
}
function table(id,label,fields,entries){
  el(id).innerHTML='<thead><tr><th>'+label+'</th>'+Object.values(fields).map(x=>'<th>'+x+'</th>').join('')+'</tr></thead><tbody>'+entries.join('')+'</tbody>';
}
function plot(run,base,t,k){
  const all=run.concat(base).map(row=>row[k]);
  const hi=Math.max(...all),lo=Math.min(...all);
  const pad=hi===lo?Math.max(1,Math.abs(hi)*.02):(hi-lo)*.14;
  const X=i=>80+60*i, Y=v=>149-130*(v-lo+pad)/(hi-lo+2*pad);
  const traces=[run,base].map((path,i)=>'<polyline fill="none" stroke="'+(i?'#a54725" stroke-dasharray="6 5" stroke-width="2':'#00685f" stroke-width="4')+'" points="'+path.map((r,j)=>X(j)+','+Y(r[k])).join(' ')+'"/>');
  const grid=[lo-pad,(hi+lo)/2,hi+pad].map(v=>'<path d="M80 '+Y(v)+'h480" stroke="#d6dfdc"/><text x="70" y="'+(Y(v)+5)+'" text-anchor="end">'+fmt(k,v)+'</text>');
  const ticks=run.map((r,i)=>'<text x="'+X(i)+'" y="176" text-anchor="middle">'+i+'</text>');
  el('plot').innerHTML='<g font-size="15" fill="#50646a">'+grid.join('')+ticks.join('')+'</g><path d="M'+X(t)+' 10v145" stroke="#637e79"/>'+traces.join('')+'<circle cx="'+X(t)+'" cy="'+Y(run[t][k])+'" r="6" fill="#00685f" stroke="white" stroke-width="2"/>';
}
function draw(){
  const op=el('op').value, t=+el('week').value;
  const settings={op,who:el('who').value,c:+el('c').value,spare:+el('spare').value,pricing:el('pricing').value,repeat:el('repeat').checked,use:el('use').value,stock:+el('stock').value};
  const run=simulate(settings), base=simulate({...settings,op:'none'});
  const a=run[t],b=base[t];
  el('recipient').hidden=!['seller','transfer','loan'].includes(op);
  el('share').textContent=settings.c+'%';
  el('cap').textContent=settings.spare+' units';
  el('inv').textContent=settings.stock+' units';
  el('now').textContent='Week '+t;
  el('date').textContent=t+' of 8';
  el('bookdate').textContent=t?'Close of week '+t:'Opening balances';
  el('headline').textContent=!t?'Both paths start together.':a.price>b.price+1e-9?'The price is '+number((a.price/b.price-1)*100)+'% above baseline.':'The price matches baseline.';
  const reason={bank:'The bank trades a bill for reserves. Buyers receive no extra deposit.',seller:'The seller exchanges a bill for a deposit. The bank gains reserves.',transfer:'Treasury cash becomes a deposit and bank reserves.',purchase:'Treasury bids directly and pays only for deliveries.',loan:'A new deposit comes with an equal debt, due two weeks later.',supply:'The firm loses two units of capacity. No one gets new money.'};
  const event=settings.repeat||t===1;
  el('story').textContent=!t?'Move the week slider to see the first transaction.':(event?reason[op]:'The one-time intervention has ended.')+' '+(a.unfilled>1e-9?fmt('spent',a.unfilled)+' of bids go unfilled.':a.price>1&&Math.abs(a.inflation)<1e-9?'The higher price persists with zero inflation this week.':'Buyers take '+number(a.sold)+' units for '+fmt('spent',a.spent)+'.');
  el('metrics').innerHTML=Object.keys(metrics).slice(0,6).map(k=>'<div>'+metrics[k]+'<b>'+fmt(k,a[k])+'</b>Baseline '+fmt(k,b[k])+'</div>').join('');
  plot(run,base,t,el('metric').value);
  table('sheets','Sector',accounts,Object.keys(actors).map(i=>'<tr><th scope="row">'+actors[i]+'</th>'+Object.keys(accounts).map(k=>cell(k,a[i+'_'+k]||0,b[i+'_'+k]||0)).join('')+'</tr>'));
  table('weeks','Week',metrics,run.map((r,i)=>'<tr class="'+(i===t?'current':'')+'"><th scope="row">'+i+'</th>'+Object.keys(metrics).map(k=>cell(k,r[k],base[i][k])).join('')+'</tr>'));
}
for(const [k,v] of Object.entries(metrics))el('metric').add(new Option(v,k));
el('who').addEventListener('input',()=>el('c').value=el('who').value==='A'?100:25);
document.addEventListener('input',draw);
el('controls').addEventListener('reset',()=>{el('week').value=1;el('metric').value='price';queueMicrotask(draw)});
draw();
