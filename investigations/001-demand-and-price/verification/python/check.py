"""Exact independent checks. Run with Python 3.10+ and assertions enabled."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,sys
if not __debug__: raise RuntimeError("Do not disable assertions")
fixtures=[]
def case(i,params,*vals):
    fixtures.append([i,params,list(map(float,vals))])
def roots(d,s):
    return [p for p,(x,y) in enumerate(zip(d,s),1) if x==y]
def up(d): return all(a<=b for a,b in zip(d,d[1:]))
def down(d): return up(d[::-1])
def check_order():
    # Exhaust all quantity schedules on a 3 by 3 lattice, including ties.
    seq=list(product(range(3),repeat=3))
    n=[0]*5
    for d,e,s in product(seq,repeat=3):
        for a,b in product(roots(d,s),roots(e,s)):
            n[0]+=1
            if e[a-1]>s[a-1] and down(e) and up(s):
                assert a<b and s[a-1]<=s[b-1]
                n[1]+=1
            if d[b-1]<s[b-1] and down(d) and up(s):
                assert a<b
                n[2]+=1
            if e[a-1]>=s[a-1] and down(e) and len(set(s))==3 and up(s):
                assert a<=b
                n[3]+=1
            if e[a-1]>s[a-1] and down([x-y for x,y in zip(e,s)]):
                assert a<b
                n[4]+=1
    assert min(n)>0
    print("Lattice comparisons, local, dual, weak, gap:",n)
    assert roots([2,2,2],[1,2,2])==[2,3]
    assert roots([1,1,1],[1,1,2])==[1,2] and roots([2,2,2],[1,1,2])==[3]
    assert roots([1,2,3],[1,2,3])==[1,2,3] and roots([2,3,4],[1,2,3])==[]
    assert roots([3,2,1],[1,2,3])==[2] and roots([4,2,1],[1,2,3])==[2]
    assert roots([5,4,3,2,1],[1,2,3,4,5])==[3]
    assert roots([2,2,4,4,3],[1,2,3,4,5])==[2,4]
    assert roots([2,2,2],[1,2,3])==[2] and roots([3,3,3],[2,3,4])==[2]
    assert roots([2,2,2],[1,2,3])==[2] and roots([3,3,3],[3,4,5])==[1]
    assert roots([2,2,2],[3,2,1])==[2] and roots([3,3,3],[3,2,1])==[1]
    # Strict pointwise shift with unordered roots.
    assert roots([2,1,2,1],[1]*4)==[2,4] and roots([3,2,3,2],[1]*4)==[]
    assert roots([1,0,1,0],[1]*4)==[1,3] and roots([2,1,2,1],[1]*4)==[2,4]
    # Strict global demand shift and no lower root even though D and S both rise.
    assert roots([1,2,3],[1,3,5])==[1] and roots([2,3,4],[1,3,5])==[2]
check_order()
for a,b,m in [(10,14,1),(10,16,3),(10,14,0),(12,12,2)]:
    p,q=F(a,1+m),F(b,1+m)
    assert a-p==m*p and b-q==m*q
    case(0,[a,b,m],p,q,a-p,b-q)
for n,k,c,p in [(10,12,4,4),(15,7,3,6),(6,12,4,7)]:
    y=min(n,k)
    case(1,[n,k,c,p],y,y,c*y,p,(p-c)*y)
for n,k,i,p in [(14,8,2,4),(7,8,2,4),(18,6,0,5)]:
    sale=min(n,k+i)
    stock=i+min(k,n)-sale
    assert stock>=0 and n==sale+max(0,n-k-i)
    case(2,[n,k,i,p],n,sale,n-sale,stock,p,p+n-sale)
for q,f,r in [(6,36,0),(10,10,2),(5,20,-1)]:
    cost=lambda x:f+6*x+F(r,10)*x*x
    # Exact centered difference of the quadratic
    case(3,[q,f,r],cost(q),cost(q)/q,(cost(q+1)-cost(q-1))/2,cost(q)/q+2)
assert F(36,6)+6==12 and F(36,12)+6==9
assert all((5*q-(10*q-q*q))<=50 for q in range(11))
def optimal(A,B,c,lo=2,hi=9):
    # Vertex and both boundaries, cross-checked against a tick grid.
    profit=lambda p:(p-c)*(A-B*p)
    candidates=[F(lo),F(hi)]
    x=F(A+B*c,2*B)
    if lo<=x<=hi:candidates.append(x)
    best=max(candidates,key=profit)
    for j in range(lo*24,hi*24+1):
        u=F(j,24)
        assert profit(u)<=profit(best)
        assert 4*B*profit(u)==(A-B*c)**2-(2*B*u-A-B*c)**2
    return best, A-B*best,profit(best)
for a,b,c in [(12,1,2),(14,1,2),(24,2,2),(22,2,2),(25,1,3),(22,2,4),(30,3,2)]:
    p,q,w=optimal(a,b,c)
    print("Optimum",a,b,c,"price, output, profit",p,q,w)
    case(4,[a,b,c],p,q,p*q,c*q,w,min(a-b*t-(12-t) for t in [2,9]))
assert [optimal(a,b,2)[0] for a,b in [(12,1),(14,1),(24,2),(22,2)]]==[7,8,7,F(13,2)]
assert optimal(22,2,4)[0]==F(15,2)
assert optimal(14,1,2,2,6)[0]==6
def winners(prices,d,c):
    w=[(p-c)*d(p) for p in prices]
    return [p for p,v in zip(prices,w) if v==max(w)]
assert winners(range(2,10),lambda p:22-2*p,2)==[6,7]
assert winners([4,6,8],lambda p:12-p,2)==[6,8]
assert winners([4,6,8],lambda p:24-2*p,2)==[6,8]
assert winners([6,7],lambda p:12-p,2)==[7]
assert winners([6,7],lambda p:23- F(11,5)*p,2)==[6]
assert all(23-F(11,5)*p>12-p for p in [2,9])
# Curved demand 12-p+(9-p)^2/10+1/10. Derivative 14-2p + (9-p)(13-3p)/10 + 1/10
# At p=7 derivative is negative. Check endpoint signs and curvature bound.
der=lambda p: 14-2*p+F((9-p)*(13-3*p)+1,10)
assert der(6)>0>der(7) and -2+F(6*9-40,10)<0
for a in [10,12,14]:
    p=16-a
    assert a-p==16-2*p and 2<=p<=8
assert 14-4==4+6
for c,m,n,k in [(4,2,12,10),(5,1,7,9),(2,0,8,10)]:
    y=min(n,k)
    case(5,[c,m,n,k],c+m,y,n-y,c*y,m*y)
for k in [0,F(1,4),F(1,2),1,F(11,10)]:
    for t in range(7):
        p=7-2*(1-2*k)**t
        assert p+k*(14-2*p)==7-2*(1-2*k)**(t+1)
    for i in [0,4]:
        # Fixed-price branch at p=5, output converges to 9. Total shortfall is geometric.
        case(6,[float(k),i],p,9-F(4,64),max(0,i-8*(1-F(1,128))),max(0,8*(1-F(1,128))-i))
for index,p0,p1 in [(0,5,7),(1,4,4),(2,6,4),(3,5,4),(4,3,2),(5,5,5),(6,2,2)]:
    case(7,[index],p0,p1,p1-p0)
for h in [0,1,2,3]:
    p=5+h
    assert 10+2*h-p==p and min(18-p,5+h)==p
    case(8,[h],p,p,2*h,0,18-2*p)
assert 10-4==6 and 14-4==10 and 10<=12
assert 14-5==9 and 14-9==5
assert 6+2==8 and 14-8==6
assert 2*4+3*2==14 and 2*2+3*4==16
print(len(fixtures),'website reference cases. All assertions passed.')
if '--emit' in sys.argv:
    (Path(__file__).resolve().parents[1]/'tests'/'examples.json').write_text(json.dumps(fixtures,indent=1)+'\n')
