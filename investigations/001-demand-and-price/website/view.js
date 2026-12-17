'use strict';
const el=id=>document.getElementById(id),nav=document.querySelector('nav'),svg=document.querySelector('svg');
const colors=['#b04418','#006660','#5a54ac','#98527b'];
let active=0,values=[];
function plot(series,dots=[]){
 const points=Object.values(series).flat().concat(dots),xMax=Math.max(...points.map(p=>p[0])),yMax=Math.max(1,...points.map(p=>p[1])),yMin=Math.min(0,...points.map(p=>p[1]));
 const X=x=>56+445*x/xMax,Y=y=>222-200*(y-yMin)/(yMax-yMin);
 let body='';
 for(let i=0;i<=4;i++){
   const x=i*xMax/4,y=yMin+i*(yMax-yMin)/4;
   body+='<path stroke="#dbe3df" d="M56 '+Y(y)+'H501"/><text x="49" y="'+(Y(y)+4)+'" text-anchor="end">'+num(y)+'</text><text x="'+X(x)+'" y="241" text-anchor="middle">'+num(x)+'</text>';
 }
 body+='<text x="56" y="14">'+labs[active][5]+'</text><text x="278" y="263" text-anchor="middle">'+labs[active][4]+'</text>';
 el('legend').innerHTML=Object.keys(series).map((name,i)=>'<span style="border-color:'+colors[i]+'">'+name+'</span>').join('');
 Object.values(series).forEach((points,i)=>{body+='<polyline fill="none" stroke="'+colors[i]+'" stroke-width="3" points="'+points.map(([x,y])=>X(x)+','+Y(y)).join(' ')+'"/>'});
 for(const [x,y] of dots)body+='<circle cx="'+X(x)+'" cy="'+Y(y)+'" r="5.5" fill="#132e32" stroke="white" stroke-width="2"/>';
 svg.innerHTML=body;
 svg.setAttribute('aria-label',labs[active][1]+' '+el('metrics').textContent+' '+el('reading').textContent);
}
function update(){
 const [data,names,series,note,dots]=labs[active][9](values);
 el('reading').textContent=note;
 el('metrics').innerHTML=data.map((v,i)=>'<span>'+names[i]+' <b>'+num(v)+'</b> </span>').join('');
 plot(series,dots);
}
function display(j){
 active=j;
 const [,question,inst,controls,,,formula,limit,proof]=labs[j];
 [...nav.children].forEach((b,i)=>b.setAttribute('aria-pressed',String(i===j)));
 el('title').textContent=question;
 el('instruction').textContent=inst;
 el('formula').textContent=formula;
 el('limit').textContent=limit;
 el('proof').innerHTML='<a href="experiments.js">Model code</a> · <a href="../verification/python/check.py">Independent checks</a> · <a href="../audits/mathematical-audit.md">Derivation</a> · <a href="../'+(proof.includes('-')?proof.startsWith('ASM')?'assumptions-register.md':'knowledge-register.md':'verification/lean/Price.lean')+'">'+proof+'</a>';
 values=controls.map(c=>c[1]);el('controls').replaceChildren();
 controls.forEach(([name,value,min,max,step],i)=>{
 const l=document.createElement('label'),out=document.createElement('output'),select=Array.isArray(min),c=document.createElement(select?'select':'input');
 l.textContent=name;c.setAttribute('aria-label',name);
 if(select)min.forEach((s,i)=>c.add(new Option(s,i)));
 else {Object.assign(c,{type:'range',min,max,step});out.value=value;l.append(out)}
 c.value=value;l.append(c);el('controls').append(l);
 c.oninput=()=>{out.value=c.value;values[i]=Number(c.value);update()};
 });
 update();
}
labs.forEach(([name],i)=>{const b=document.createElement('button');b.textContent=String.fromCharCode(65+i)+' · '+name;b.onclick=()=>display(i);nav.append(b)});
el('reset').onclick=()=>display(active);
display(0);
