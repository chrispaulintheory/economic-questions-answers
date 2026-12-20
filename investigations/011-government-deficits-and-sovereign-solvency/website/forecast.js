// Independent monthly implementation. inputs.js contains dated cash flows and reference ratios.
function forecast({tax=1,k=5.3,policy=0,flight=.1,shock=0,slump=0,short=.3}={}){
 const {fiscal,schedule,initial,coupon,ref}=inputs
 let b=initial,r=1612.669,y=15190,book=coupon,e=0,loss=0,old=0,P=[1],FX=[1],real=[1],sales=[],out=[]
 for(let j=0;j<61;j++){
  let fy=2012+Math.floor((j+3)/12),f=fiscal[fy],base=[2.52,3.07,3.9,4,4,4][fy-2012]
  let extra=k*(b/y-ref[j][0])+shock+e+.04*Math.max(0,loss-20),quote=Math.max(.01,base+extra)
  const buy=policy===1&&quote>4
  if(buy)quote=4
  let i=.25+(policy===3?1.5*Math.max(0,e):0),z=flight*Math.max(0,100*(r-1612.669)/y-1)
  let d=z+.4*e-.8*(i-.25),pi=2+.16*d+.18*z+.25*e
  let g=100*(f.gdp/fiscal[fy-1].gdp-1)-2+30*tax*f.extension/f.gdp-.35*Math.max(0,quote-base)-.1*Math.max(0,d)-.25*(i-.25)-.06*Math.max(0,loss-20)-slump
  e=.8*e+.2*(pi-2)
  y*=Math.exp((pi+g)/1200)
  let primary=(f.deficit-f.interest+tax*f.extension+.2*(ref[j][1]-y))/12
  let [face,retire]=schedule[j]
  old+=face
  if(j>=12){face+=sales[j-12].size;retire+=sales[j-12].pay}
  let cost=book+r*i/100,need=primary+cost/12+face,F=(buy||policy>1)?0:Math.max(0,need)
  let pay=F*short*Math.max(.01,i+.35*(quote-base))/100
  sales.push({size:F*short,pay})
  book+=pay+F*(1-short)*quote/100-retire
  let eff=100*cost/(b+r)
  b+=F-face;r+=need-F
  loss=150*(1-(1.0182/(1+quote/100))**5)
  P.push(P[j]*Math.exp(pi/1200));FX.push(FX[j]*Math.exp(d/1200));real.push(real[j]*Math.exp(g/1200))
  let change=a=>j<11?null:100*(a[j+1]/a[j-11]-1)
  out.push({quote,cost,eff,b,r,y,i,need,face,old:100*old/initial,g,pi:change(P),fx:change(FX),real:change(real),loss,
     rule:buy?'Cap':policy===2?'Issue':policy===3?'Defend':'Sale',gap:0,prem:quote-base})
 }
 return out
}
