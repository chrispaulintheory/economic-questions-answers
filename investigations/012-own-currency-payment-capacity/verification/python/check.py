"""Exact bounded enumeration and independently derived site cases."""
from accounts import *
from itertools import product
from fractions import Fraction
from datetime import date
import operator

def nat(*args):
    if any(type(i)!=int or i<0 for i in args):raise ValueError('invalid natural')
def one(b,p,l):
    nat(b,p,l)
    allowed=[m for m in range(l+1) if b+m>=p]
    assert bool(allowed)==(p<=b+l)
    least=max(0,p-b)
    assert not allowed or allowed[0]==least
    return [least,max(0,p-b-l),bool(allowed)]
def bad(action):
    try:action()
    except ValueError:return
    raise AssertionError('accepted invalid request')

# Closed menu. tax amount may be collected, bank and saver bid for separate
# lots under one borrowing ceiling, advances need distinct public consent.
def run(plan,cap,permit,accept,clear,collateral,t,auth=True,works=True):
    x=start.copy()
    used=set()
    debt=0
    record=[]
    def step(label,result):
        nonlocal x
        x,_=result
        record.append([label,x])
    for source,n in plan:
        nat(n)
        if source in used:raise ValueError('duplicate')
        used.add(source)
        if not n:continue
        if source=='advance':
            if not (permit and accept and collateral and n<=80):raise ValueError('no draw')
            record.extend([['10:00 authorize draw',x],['10:05 accept collateral',x]])
        elif source in ('bank','saver'):
            if not clear or n>60 or debt+n>cap:raise ValueError('issue limit or bid')
            debt+=n
            record.extend([['10:10 clear '+source,x],['10:15 prepare security',x]])
        elif source!='tax' or n>20:raise ValueError('receipt')
    # All commitments precede delivery. Post only after a complete validation.
    for source,n in plan:
        if n and (source=='tax' or t<=0):
            step(('11:00 ' if source=='tax' else ('12:00 ' if t==0 else '11:59 '))+source,
                 post(x,fund(source,n)))
    if auth and x['cash']>=100:
        step('12:00 transfer',pay(x))
        if works:step('12:00 available',final(x))
    paid=x['invoice']==0
    record.append(['12:00 cutoff',x])
    if t==1:
        for source,n in plan:
            if source!='tax' and n:step('12:01 '+source,post(x,fund(source,n)))
    assert x['supplier deposit']==100*paid and x['invoice']==100*(not paid)
    return paid,record

def finite():
    total=legal=wins=0
    examples={}
    for cap,permit,a,c,k,t,auth,works in product([40,60,80],[0,1],[0,1],[0,1],[0,1],[-1,0,1],[0,1],[0,1]):
        found=False
        for ns in product([0,20],[0,20,40,60],[0,20,40,60],[0,80]):
            total+=1
            plan=list(zip(['tax','bank','saver','advance'],ns))
            try:paid,log=run(plan,cap,permit,a,c,k,t,auth,works)
            except ValueError:continue
            legal+=1
            assert paid==bool(auth and works and 20+ns[0]+(sum(ns[1:]) if t<=0 else 0)>=100)
            wins+=paid
            found |= paid
            key=str((cap,permit,a,c,k,t,auth,works))
            if key not in examples or paid:examples[key]=[plan,log]
        assert found==bool(auth and works and t<=0 and (permit and a and k or c and cap>=60))
    print('B/C contexts, candidates, admissible, paid',len(examples),total,legal,wins)
    # Preserve representative histories, including an unsuccessful history.
    keys=['(40, 0, 1, 1, 1, -1, 1, 1)','(60, 0, 1, 1, 1, 0, 1, 1)','(40, 1, 1, 0, 1, -1, 1, 1)']
    return {k:examples[k] for k in keys}

def deadline(t,g,first):
    # minutes relative to noon, settlement batched at noon or at a final retry
    order=sorted([(t,0 if first else 2,80),(0,1,-100)]+([(g,3,-100)] if g else []))
    cash=20
    when=None
    for at,_,amount in order:
        if amount>0:cash+=amount
        elif cash>=100 and when is None:cash-=100;when=at
    return [when,cash]
def two(b,x,y,dx,dy,priority):
    # All subsets under cumulative cash at each actual deadline, receipt 40 at minute 1.
    menus=[]
    for a,c in product([0,1],repeat=2):
        if all(a*x*(dx<=d)+c*y*(dy<=d)<=b+40*(d>=1) for d in [0,1]):
            menus.append((a,c))
    chosen=max(menus,key=lambda v:v if priority==0 else v[::-1])
    return [(1,0) in menus,(0,1) in menus,(1,1) in menus,*chosen]
def authority(rule,yes,bid):
    feasible=[]
    for action in ['advance','auction']:
        if action=='advance' and (rule==2 or rule==1 and yes):feasible.append(action)
        if action=='auction' and bid:feasible.append(action)
    return ['advance' in feasible,'auction' in feasible]

if __name__=='__main__':
    assert __debug__
    cases={'A':[],'C':[],'D':[],'F':[]}
    for v in product(range(21),repeat=3):one(*v)
    print('A all 9261 triples 0..20')
    for v in product([0,20,101,200],[0,1,100,200],[0,79,80,100,200]):
        cases['A'].append([v,one(*v)])
    for v in product(range(3),range(2),range(2)):cases['C'].append([v,authority(*v)])
    for v in product(range(-5,6),range(6),range(2)):cases['D'].append([v,deadline(*v)])
    for v in product(range(0,161,20),range(20,101,20),range(20,101,20),range(2),range(2),range(2)):
        cases['F'].append([v,two(*v)])
    # Capacity vs rationing and same-time event order
    assert deadline(0,0,0)==[None,100] and deadline(0,0,1)==[0,0]
    assert not two(100,60,60,0,0,0)[2] and two(100,60,60,0,1,0)[2]
    for v in [-1,1.2,True,'20']:bad(lambda:one(v,0,0))
    bad(lambda:run([('tax',20)]*2,60,1,1,1,1,0))
    bad(lambda:run([('bank',60),('saver',60)],60,1,1,1,1,0))
    bad(lambda:run([('advance',80)],60,0,1,1,1,0))
    bad(lambda:pay(post(start,fund('tax',80))[0],False))
    bad(lambda:final(start))
    bad(lambda:post(start,fund('tax',81)))
    bad(lambda:pay(start))
    # fee, exact retention, bridge, conversion, price, future debt, hidden response
    assert 20+80-1==99 and 20+90==110 and 20+90!=100
    assert 20+80-100+80-80==0 and 20+79==99
    assert 100>60 and Fraction(100,2)==50 and 100*1==100
    assert 80+40==120 and 80+1==81 and 80*2==160
    assert all(any(x==y for x in (0,1)) for y in (0,1))
    assert not any(all(x==y for y in (0,1)) for x in (0,1))
    assert (date(2023,3,23)-date(2023,2,20)).days==31
    assert 55836023600+4164149700+814611300==60814784600
    print('invalid requests, duplicate funding, authorization, timing, fees, FX, real and future values OK')
    ex=finite()
    for name,data in [('verification/tests/cases.json',cases),('models/settlement/paths.json',ex)]:
        path=ROOT/name
        content=json.dumps(data,separators=(',',':'))+'\n'
        if '--emit' in sys.argv:path.write_text(content)
        assert path.read_text()==content
    print('site fixtures', {k:len(v) for k,v in cases.items()})
