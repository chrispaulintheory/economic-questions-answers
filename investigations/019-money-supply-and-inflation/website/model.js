// End-of-week changes. Compare with the separate Python posting journal.
function simulate({op, who, c, spare, pricing, repeat, use, stock}) {
  const b = {T_cash:200,T_bill:-920,C_cash:-200,C_reserve:-80,C_bill:280,
    B_reserve:80,B_bill:160,B_deposit:-280,B_loan:80,
    A_deposit:120,H_deposit:120,A_loan:-40,H_loan:-40,A_bill:160,H_bill:160,
    F_inventory:stock,F_bill:160,F_deposit:40};
  const history=[];
  function close(flows) {
    const state={...b,...flows,base:b.B_reserve,money:-b.B_deposit};
    for(const name of 'TCBAHF') state[name+'_worth']=Object.keys(b)
      .filter(k=>k.startsWith(name+'_')).reduce((a,k)=>a+b[k],0);
    state.private=state.money+state.A_bill+state.H_bill+state.F_bill-b.B_loan+state.B_worth;
    history.push(state);
  }
  close({price:1,inflation:0,spent:8,output:8,orders:8,sold:8,repay:0,unfilled:0});
  for(let t=1;t<=8;t++) {
    const x=(repeat||t===1)?4:0;
    const received=['seller','loan','transfer'].includes(op)?x:0;
    const want=received*c/100;
    const asset=use==='asset'?received-want:0;
    const repay=(use==='debt'?received-want:0)+(op==='loan' && t>=3 && (repeat||t===3)?4:0);
    const order=op==='purchase'?x:0;
    const orders=8+want+order;
    const available=8+spare+b.F_inventory-(op==='supply'&&x?2:0);
    const prev=history[t-1].price;
    const price=pricing==='queue'?1:Math.max(pricing==='hold'?prev:1,orders/available);
    const spent=Math.min(orders,available*price);
    const fill=spent/orders;
    const sold=spent/price;
    const output=Math.max(0,sold-b.F_inventory);
    b.F_inventory+=output-sold;
    // Wages 4 each. Each household's $1 tax and rebate cancel.
    for(const i of ['A','H']) b[i+'_deposit']+=4*(1-fill);
    b[who+'_deposit']+=received-want*fill-repay-asset;
    b.F_deposit+=spent+asset-8;
    const fiscal=order*fill+(op==='transfer'?x:0);
    const purchase=['seller','bank'].includes(op)?x:0;
    b.T_cash-=fiscal;
    b.C_cash+=fiscal;
    b.C_bill+=purchase;
    b.B_bill-=op==='bank'?x:0;
    b[who+'_bill']+=asset-(op==='seller'?x:0);
    b.F_bill-=asset;
    b.B_reserve+=purchase+fiscal;
    b.C_reserve=-b.B_reserve;
    const credit=(op==='loan'?x:0)-repay;
    b.B_loan+=credit;
    b[who+'_loan']-=credit;
    b.B_deposit=-(b.A_deposit+b.H_deposit+b.F_deposit);
    close({price,inflation:100*(price/prev-1),spent,output,orders,sold,repay,unfilled:orders-spent});
  }
  return history;
}
if(typeof module!=='undefined') module.exports=simulate;
