'use strict';
const num=x=>String(+x.toFixed(3));
const grid=(a,b,n=40)=>Array.from({length:n+1},(_,i)=>a+i*(b-a)/n);
const line=(xs,f)=>xs.map(x=>[x,f(x)]);
const choose=(name,value,options)=>[name,value,options];
const labs=[
['Market clearing','What if buyers want more at every price?','Move the second demand curve. Then make supply less responsive. Each intersection is a price at which plans match.',
 [['Initial demand',10,6,16,1],['New demand',14,6,16,1],['Supply response',1,0,3,.25]],
 'Quantity','Price','D = max(0, a − p), S = mp. For m > 0, p = a/(1 + m). At m = 0 we restrict the paired comparison to the linear branch p ≤ a in each state and select the first zero of demand.',
 'Clearing is imposed. No time path follows. At zero supply the nonnegative extension has many no-trade prices.','localShift',
 ([a,b,m])=>{
 const p=a/(1+m),r=b/(1+m),u=Math.max(a,b),xs=grid(0,u);
 return [[p,r,m*p,m*r],['Old price','New price','Old quantity','New quantity'],
 {'Old demand':line(grid(0,a),x=>a-x),'New demand':line(grid(0,b),x=>b-x),'Supply':line(grid(0,m?Math.min(u,u/m):u),y=>m*y).map(([y,x])=>[x,y])},
 m===0?'No sales. The plotted prices use a first-zero convention.':b>a?'The old price leaves extra orders. Lower prices only widen that gap.':b===a?'No shift. The intersections coincide.':'Demand fell. This reverses the comparison.',[[m*p,p],[m*r,r]]]}],
['Spare capacity','Can more orders leave the price alone?','Begin with six orders. Increase today’s orders and watch when the plant reaches its limit.',
 [['Orders',10,6,16,1],['Capacity',12,6,16,1],['Unit cost',4,1,6,1],['Posted price',4,2,8,1]],
 'Orders','Units','Output = sales = min(orders, capacity). Cost = unit cost × output. Profit = revenue less cost.',
 'Orders are measured at the chosen quote. No stock. Even a loss-making firm must fill feasible orders here.','horizontal',
 ([n,k,c,p])=>{const y=Math.min(n,k);return [[y,y,c*y,p,(p-c)*y],['Output','Sales','Total cost','Quote','Profit'],
 {'Orders':[[0,0],[16,16]],'Output':line(grid(0,16,16),x=>Math.min(k,x))},
 (n>k?'Capacity binds. Some orders go unfilled.':'Orders can be filled at this quote.')+(c===p?' Every feasible quantity breaks even.':c>p?' This contract loses money.':' Each extra unit contributes to profit.'),[[n,y]]]}],
['Stock & shortages','Where do unfilled orders go?','Raise orders above available stock and today’s production. Compare rationing with a one-day auction of available units.',
 [['Orders at quote',14,5,20,1],['Daily capacity',8,4,16,1],['Opening stock',2,0,6,1],['Quote',4,2,8,1]],
 'Orders','Units','Sales = min(n, K + I). Produce min(K,n). Demand at price x is max(0,n + p − x). An upward-only auction raises the quote by the shortfall.',
 'Stock can be sold immediately. With slack, the auction keeps the quote and withholds surplus. Waiting requires a queue rule.','CEX-001-C',
 ([n,k,i,p])=>{const y=Math.min(n,k+i),s=n-y,xs=grid(0,20,20);return [[n,y,s,i+Math.min(k,n)-y,p,p+s],['Demand','Sales','Unmet','Closing stock','Quote','Auction'],
 {'Sales':line(xs,x=>Math.min(x,k+i)),'Unmet':line(xs,x=>Math.max(0,x-k-i))},s?'At the quote, '+s+' orders wait or disappear. Repricing deters that many orders instead.':'Stock and output cover demand. There is no reason to bid up the quote in this rule.',[[n,y]]]}],
['Scale & costs','Does cheaper average output mean cheaper extra units?','Double output. Change the quadratic term to make the next unit more or less expensive.',
 [['Output',6,1,12,1],['Fixed cost',36,0,48,2],['Curvature × 10',0,-1,2,1]],
 'Output','Cost per unit','C = F + 6q + rq²/10. Average = C/q. Marginal = 6 + rq/5. Quote = average + 2.',
 'The cost curve describes production. Passing savings on to buyers is a separate rule. Orders are assumed fulfilled.','CEX-001-D',
 ([q,f,r])=>{const ac=x=>f/x+6+r*x/10,mc=x=>6+r*x/5,xs=grid(1,12,44);return [[q*ac(q),ac(q),mc(q),ac(q)+2],['Total cost','Average','Marginal','Quote'],
 {'Average':line(xs,ac),'Marginal':line(xs,mc),'Quote':line(xs,x=>ac(x)+2)},'Marginal cost '+(r===0?'stays fixed':r>0?'rises':'falls')+'. '+(f?'Spreading fixed cost lowers one part of the average.':'No fixed cost is spread here.'),[[q,ac(q)],[q,mc(q)]]]}],
['Seller’s choice','Could a seller earn more by cutting the price?','Compare the curves with the original best price of 7. Try intercept 14 and slope 1, then 24 and 2, then 22 and 2. Keep cost at 2.',
 [['New intercept',22,10,32,1],['New slope size',2,1,3,.25],['New unit cost',2,1,5,.5]],
 'Price','Profit','Prices 2 to 9. Demand = max(0, A − Bp). Profit = (p − c) × demand. Clip (A/B + c)/2 to the price interval and compare with zero-sales options.',
 'A single seller fills all demand with constant marginal cost. Original demand is 12 − p at cost 2. A negative minimum gain rules out a uniform increase.','allSigns',
 ([a,b,c])=>{const d=x=>Math.max(0,a-b*x),f=x=>(x-c)*d(x),xs=grid(2,9,84);
 let p=Math.min(9,Math.max(2,(a/b+c)/2));if(f(p)<=0)p=9;
 const q=d(p),gain=Math.min(...[2,9,Math.max(2,Math.min(9,a/b))].map(x=>d(x)-12+x));
 return [[p,q,p*q,c*q,f(p),gain],['Best price','Demand sold','Revenue','Cost','Profit','Min. gain'],
 {'Old profit':line(xs,x=>(x-2)*(12-x)),'New profit':line(xs,f)},(gain>0?'Demand rises everywhere. ':'Demand fails the strict test. ')+(q?'The best price '+(p>7?'rises.':p<7?'falls.':'stays at 7.'):'No trade is optimal. Showing the highest tie.')+(c===2?'':' Cost changed too.'),[[7,25],[p,f(p)]]]}],
['Cost plus markup','Who decides whether costs reach the customer?','Move orders first. Then vary unit cost and the cash markup separately. Compare with the initial quote of 6.',
 [['Unit cost',4,1,8,1],['Markup',2,0,6,1],['Orders',12,4,18,1],['Capacity',10,5,18,1]],
 'Unit cost','Quote','Posted price = unit cost + markup. Profit = markup × fulfilled orders.',
 'No fixed costs. Orders are conditional on each quote, with no estimated response to changing it.','ASM-001-M',
 ([c,m,n,k])=>{const y=Math.min(n,k);return [[c+m,y,n-y,c*y,m*y],['Quote','Sales','Unmet','Cost','Profit'],
 {'Base markup':[[1,3],[8,10]],'New markup':[[1,1+m],[8,8+m]]},'Orders alone have no direct effect. Cost and markup changes '+(c+m===6?'leave the quote unchanged.':'move the quote by '+num(c+m-6)+'.'),[[c,c+m]]]}],
['Adjustment','Will a higher clearing price ever be reached?','Start at 5. Compare price adjustment against a plant which keeps its quote at 5 and expands output. Set speed to 1 for a cycle.',
 [['Price speed',1,0,1.1,.05],['Opening stock',4,0,10,1]],
 'Period','Price or units','Price path adds k(14 − 2p) per step. Separate fixed-quote plant starts at output 5, closes half its gap to 9 per step and sells from output and stock. Periods 0 through 6.',
 'Separate paths with separate units. No backlog. Beyond the plot an explosive linear rule can leave the feasible domain.','cycle',
 ([k,i])=>{let p=5,y=5,s=i,u=0;const prices=[],stock=[],output=[];
 for(let t=0;t<=6;t++){if(t){p+=k*(14-2*p);y+=(9-y)/2}
 u+=Math.max(0,9-s-y);s=Math.max(0,s+y-9);prices.push([t,p]);stock.push([t,s]);output.push([t,y])}
 return [[p,y,s,u],['Last price','Last output','Stock left','Total unmet'],
 {'Price':prices,'Target price':[[0,7],[6,7]],'Plant output':output,'Closing stock':stock},
 (k===0?'Price stays at 5.':k===1?'The quote cycles between 5 and 9.':k>1?'The oscillations grow.':'The price converges to 7.')+' In the other model output tends to 9.']}],
['Remove a premise','Which assumption carries the conclusion?','Choose a single change or an alternative model. Compare the prices and read what remains true.',
 [choose('Scenario',0,['Baseline','Allow several quantities','Reverse supply','Allow entry','Reverse demand','Fix the quote','Weaken the shift'])],
 'State (0 old, 1 new)','Price','Baseline D moves from 10 − p to 14 − p with S = p. Each scenario specifies replacements below.',
 'These are exact examples. A change in the direction of a price response does not measure how common it is.','localShift',
 ([j])=>{const [a,b,note]=[
 [5,7,'Both markets clear. Supply rises and new demand falls with price.'],
 [4,4,'At price 4 supply permits 0 to 12. Quantities 6 and 10 both clear. The weak price order survives.'],
 [6,4,'Use S = 16 − 2p and new D = 12 − p. Supply falls faster than demand. The crossings are unstable under positive price feedback.'],
 [5,4,'Supply expands to p + 6. Entry more than offsets four extra units demanded.'],
 [3,2,'On [2, 4], D moves from 2p − 3 to 2p − 2. Supply is p. Both demand schedules rise with price.'],
 [5,5,'The old quote persists. Nine orders compete for five units. Clearing fails.'],
 [2,2,'On ticks 1, 2, 3, demand changes from (3,2,1) to (4,2,1). It rises only at tick 1. Supply equals price.']][j];
 return [[a,b,b-a],['Old price','New price','Change'],{'Selected price':[[0,a],[1,b]]},note,[[0,a],[1,b]]]}],
['Causal evidence','Can identical sales hide different causes?','Increase the size of the observed change. Both markets report the same prices and sales. Compare the hidden order books.',
 [['Observed increase',2,0,3,1]],
 'Observed increase','Units','Market A clears with D = 10 + 2h − p and S = p. B has demand 18 − p, capacity 5 + h and a cost-linked quote 5 + h.',
 'These are constructed alternatives. Records of unfilled orders could distinguish them. Sales and prices alone cannot.','CEX-001-I',
 ([h])=>{const p=5+h;return [[p,p,2*h,0,18-2*p],['Both prices','Both sales','A shift','B shift','B unmet'],
 {'Sales in both':[[0,5],[3,8]],'Orders in B':[[0,13],[3,10]],'Unmet in B':[[0,8],[3,2]]},'A has '+2*h+' additional units demanded at every price. B has no demand shift. More output and a higher quote can occur together in B.',[[h,p]]]}]
];
if(typeof module!=='undefined')module.exports=labs;
