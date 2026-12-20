"""Independent rational transaction engine. Signed positions by sector and instrument."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
import csv, json, sys
from pathlib import Path
actors='T C B A H F'.split()  # H is household B on screen
def run(op='none',who='A',c=100,spare=0,pricing='hold',repeat=False,use='save',stock=0,journal=None):
    pos={i:defaultdict(Q) for i in actors}
    net=defaultdict(Q)
    week=0
    def post(label,*legs):
        for i,item,x in legs:
            pos[i][item]+=x
        for i in actors:
            assert sum(pos[i].values())==net[i], (label,i,pos[i],net[i])
        for item in 'cash reserve bill deposit loan'.split():
            assert sum(pos[i][item] for i in actors)==0
        assert sum(net.values())==pos['F']['inventory']
        for i in actors:
            for item,x in pos[i].items():
                assert x<=0 if (i,item) in liabilities else x>=0
        if journal is not None:
            for i,item,x in legs:
                journal.append([op,week,label,i,item,str(x),str(pos[i][item]),str(net[i])])
    liabilities={('T','bill'),('C','cash'),('C','reserve'),('B','deposit'),('A','loan'),('H','loan')}
    def pair(i,j,item,x):
        return [(i,item,Q(x)),(j,item,Q(-x))]
    opening=pair('T','C','cash',200)+pair('B','C','reserve',80)
    for i in 'CBAHF': opening+=pair(i,'T','bill',280 if i=='C' else 160)
    for i in 'AHF': opening+=pair(i,'B','deposit',40 if i=='F' else 120)
    for i in 'AH': opening+=pair('B',i,'loan',40)
    opening+=[('F','inventory',Q(stock))]
    for i,k,x in opening: net[i]+=x
    post('open',*opening)
    def income(label,i,j,x):
        net[i]-=x
        net[j]+=x
        def funds(a,v):
            if a=='T':return pair('T','C','cash',v)+pair('C','B','reserve',v)
            return pair(a,'B','deposit',v)
        post(label,*funds(i,-x),*funds(j,x))
    def lend(label,v):
        post(label,*pair('B',who,'loan',v),*pair(who,'B','deposit',v))
    def state():
        ret={i+'_'+item:pos[i][item] for i in actors for item in ['bill','deposit','loan','cash','reserve','inventory'] if pos[i][item] or item=='inventory' and i=='F'}
        ret.update({i+'_worth':net[i] for i in actors})
        return dict(ret,base=pos['B']['reserve'],money=-pos['B']['deposit'],
                    private=sum(net[i] for i in 'BAHF')-pos['F']['inventory'])
    price=Q(1)
    rows=[dict(state(),price=1,inflation=0,orders=8,spent=8,output=8,sold=8,unfilled=0,repay=0)]
    due=defaultdict(Q)
    for week in range(1,9):
        for i in 'AH':
            income('wage','F',i,4)
            income('tax',i,'T',1)
            income('rebate','T',i,1)
        pay=due[week]
        if pay: lend('maturity',-pay)
        x=Q(4 if repeat or week==1 else 0)
        extra=Q(0)
        if op in ('bank','seller') and x:
            seller='B' if op=='bank' else who
            legs=pair('C',seller,'bill',x)+pair('B','C','reserve',x)
            if seller!='B': legs+=pair(who,'B','deposit',x)
            post('resale',*legs)
        if op=='transfer' and x: income('grant','T',who,x)
        if op=='loan' and x:
            lend('new loan',x)
            due[week+2]=x
        if op in ('transfer','seller','loan') and x:
            extra=x*Q(c,100)
            rem=x-extra
            if use=='debt' and rem:
                lend('prepay legacy',-rem)
                pay+=rem
            if use=='asset' and rem:
                post('buy old bill',*pair(who,'F','bill',rem),*pair('F',who,'deposit',rem))
        orders={'A':Q(4),'H':Q(4),'T':x if op=='purchase' else Q(0)}
        orders[who]+=extra
        assert all(v<=pos[i]['cash' if i=='T' else 'deposit'] for i,v in orders.items())
        demand=sum(orders.values())
        inv=pos['F']['inventory']
        cap=8+spare-(2 if op=='supply' and x else 0)
        offer=cap+inv
        old=price
        price=max({'hold':old,'reset':1,'queue':1}[pricing],demand/offer) if pricing!='queue' else Q(1)
        sold=min(offer,demand/price)
        made=max(Q(0),sold-inv)
        assert made<=cap
        for label,v in [('produce',made),('deliver',-sold)]:
            net['F']+=v
            post(label,('F','inventory',v))
        spent=0
        for i,v in orders.items():
            sale=v/demand*price*sold
            assert 0<=sale<=v
            if sale: income('goods',i,'F',sale)
            spent+=sale
        assert price*sold==spent
        row=dict(state(),price=price,inflation=100*(price/old-1),orders=demand,spent=spent,
                 output=made,sold=sold,unfilled=demand-spent,repay=pay)
        assert row['private']==720 + (200-row['T_cash'])
        rows.append(row)
    return rows

if __name__=='__main__':
    names=['none','bank','seller','transfer','loan','purchase','supply']
    journal=[]
    for op in names:
        r=run(op,journal=journal)
        print(op,'week 1',*(f'{k}={r[1][k]}' for k in ('money','base','private','orders','spent','sold','output','price','inflation')),'week 3 deposits',r[3]['money'])
    with open('data/journal.csv','w',newline='') as f:
        csv.writer(f,lineterminator='\n').writerows([['case','week','event','sector','position','delta','close','worth_after_event']]+journal)
    assert run('transfer',spare=4)[1]['price']==1 and run('transfer',spare=4)[1]['output']==12
    assert run('transfer',stock=4)[1]['price']==1 and run('transfer',stock=4)[1]['output']==8
    assert run('transfer',pricing='queue')[1]['unfilled']==4
    assert run('transfer',c=0,use='debt')[1]['money']==280
    assert run('transfer',c=0,use='asset')[1]['money']==284
    assert run('loan')[3]['money']==280 and run('loan')[2]['money']==284
    assert [r['price'] for r in run('transfer')]==[1]+[Q(3,2)]*8
    assert run('supply')[1]['price']==Q(4,3)
    assert run('bank',repeat=True)[8]['base']==112
    assert run('seller')[1]['money']==284
    assert run('transfer',repeat=True)[8]['price']==Q(3,2)
    fields=['op','who','c','spare','pricing','repeat','use','stock']
    with open(sys.argv[1],'w') as out:
        count=0
        for args in product(names,['A','H'],[0,35,100],[0,2,6],['hold','reset','queue'],[False,True],['save','asset','debt'],[0,3]):
            if args[0] not in ['seller','loan','transfer'] and (args[1]!='A' or args[2]!=100 or args[6]!='save'):continue
            rows=run(*args)
            count+=1
            print(json.dumps([dict(zip(fields,args)),rows],default=float,separators=(',',':')),file=out)
    print(count,'paths with balanced positions at every posting and nonnegative stocks')
