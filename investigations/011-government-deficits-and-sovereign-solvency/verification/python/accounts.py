"""Bilateral instrument ledger. Stocks nonnegative. Each line holder asset = issuer liability."""
from collections import Counter
import csv,json
T,C,B='Treasury','Central bank','Bank'
H,F,N,A,X='Household','Firm','Fund','Overseas investor','Foreign authority'
actors=[T,C,B,H,F,N,A,X]
start={(T,C,'TGA'):40,(B,C,'reserves'):400,(C,T,'bond'):200,(C,B,'advance'):240,
       (B,F,'loan'):140,(B,T,'bond'):60,(H,T,'bond'):30,(X,C,'official balance'):50,
       (X,A,'foreign credit'):20,(A,X,'foreign currency'):20}
for h in [H,F,N,A]:start[h,B,'deposit']=80
def nfa(book):
    v=Counter()
    for (a,b,i),x in book.items():
        assert x>=0 and a!=b
        v[a]+=x; v[b]-=x
    assert sum(v.values())==0
    return v
def snapshot(case,step,book):
    n=nfa(book)
    for who in actors:
        assets=sum(v for (a,b,k),v in book.items() if a==who)
        liabilities=sum(v for (a,b,k),v in book.items() if b==who)
        assert assets-liabilities==n[who]
        bal.writerow([case,step,who,assets,liabilities,n[who]])
    outer=Counter()
    for (a,b,i),x in book.items():
        u='Public' if a in (T,C) else a
        v='Public' if b in (T,C) else b
        if u!=v:outer[u,v,i]+=x
        led.writerow([case,step,a,b,i,x])
    assert nfa(outer)['Public']==n[T]+n[C]
    for key,x in outer.items():con.writerow([case,step,*key,x])
root='models/balance-sheets/'
def writer(name,h):
    out=csv.writer(open(root+name+'.csv','w'));out.writerow(h.split());return out
led=writer('stocks','case step holder issuer instrument face')
con=writer('consolidated','case step holder issuer instrument face')
bal=writer('sheets','case step entity assets liabilities nfa')
flows=writer('journal','case step holder issuer instrument change')
def run(case,steps):
    book=Counter(start); snapshot(case,'open',book)
    for name,post,income in steps:
        old=nfa(book)
        for key,x in post.items():
            book[key]+=x
            flows.writerow([case,name,*key,x])
        new=nfa(book)
        assert all(new[a]-old[a]==income.get(a,0) for a in actors)
        snapshot(case,name,book)
        print(case,name,'TGA',book[T,C,'TGA'],'reserves',book[B,C,'reserves'],'private+foreign NFA',-new[T]-new[C])
def issue(h,v):
    post={(T,C,'TGA'):v,(h,T,'bond'):v}
    if h==X:post[X,C,'official balance']=-v
    elif h!=C:
        post[B,C,'reserves']=-v
        if h!=B:post[h,B,'deposit']=-v
    return ('primary',post,{})
def pay(h,v,name):
    post={(T,C,'TGA'):-v,(B,C,'reserves'):v,(h,B,'deposit'):v}
    if name=='redeem':
        post[h,T,'bond']=-v
        return name,post,{}
    return name,post,{T:-v,h:v}
for h in [H,F,N,B,A,X,C]:
    run(h,[issue(h,30),pay(F,50,'purchase'),pay(H,-10,'tax'),pay(H,2,'coupon')])
run('roll',[issue(N,30),pay(H,30,'redeem')])
run('OMO',[('secondary',{(H,T,'bond'):-20,(C,T,'bond'):20,(B,C,'reserves'):20,(H,B,'deposit'):20},{})])
run('bank funding',[('loan',{(C,B,'advance'):40,(B,C,'reserves'):40},{}),
    ('deposit creation',{(B,F,'loan'):40,(F,B,'deposit'):40},{}),issue(F,40)])
run('money',[('advance',{(C,T,'credit'):60,(T,C,'TGA'):60},{}),pay(H,100,'transfer'),
    ('interest on reserves',{(B,C,'reserves'):3},{B:3,C:-3})])
run('earnings',[('internal coupon',{(T,C,'TGA'):-5},{T:-5,C:5}),('remit',{(T,C,'TGA'):5},{C:-5,T:5})])
# Initial/closing NFA and sector balances, asset stocks held as claims on public (negative = loan).
s=writer('sectors','rule period gov domestic foreign domesticStock foreignStock')
for rule in (-5,0,5):
    domestic,foreign=100,50
    for t in range(1,13):
        ext=2 if t<6 else -1
        priv=-ext-rule
        domestic+=priv;foreign+=ext
        assert domestic+foreign==150-t*rule and min(domestic,foreign)>=0
        s.writerow([rule,t,rule,priv,ext,domestic,foreign])
print('12 transaction branches, sector stocks verified')
