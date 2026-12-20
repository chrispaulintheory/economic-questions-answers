"""Generate independent oracle data for the browser. Run without -O."""
import json,math,sys
from fractions import Fraction as F
from pathlib import Path
from itertools import product,permutations
from check import opt,staple
if not __debug__: raise RuntimeError("Assertions must be enabled")
root=Path(__file__).resolve().parents[2]
def rp(rows):
    # Independently enumerate all simple cycles. Each row is p, m, x, with y the residual.
    obs=[(p,m,x,m-p*x) for p,m,x in rows]
    assert all(min(x,y)>=0 and p>0 for p,m,x,y in obs)
    slack=[[m-p*a-b for _,_,a,b in obs] for p,m,_,_ in obs]
    W=S=G=True
    for n in range(2,len(obs)+1):
        for path in permutations(range(len(obs)),n):
            edges=[slack[i][j] for i,j in zip(path,path[1:]+path[:1])]
            if min(edges)<0: continue
            if max(edges)>0:G=False
            if len({obs[i][2:] for i in path})>1:
                S=False
                if n==2:W=False
    return [W,S,G]
A=[(2,18,4),(3,18,5)]
assert rp(A)==[True]*3
# Two independent exact concave rationalizations make different predictions.
V=[(F(1,5),F(1,10),F(-4,5)),(F(3,2),F(1,2),-9)]
for p,m,x in A:
    # V is capped by the matching plane everywhere affordable and attains that cap.
    terms=[a*x+b*(m-p*x)+c for a,b,c in V]
    assert min(terms)==terms[p-2] and opt(p,m,staple)[0]==x
print("Third-budget predictions",opt(F(5,2),18,V),opt(F(5,2),18,staple))
assert opt(F(5,2),18,V)[0]==F(10,3) and opt(F(5,2),18,staple)[0]==F(40,9)
# Smooth first-order derivative signs and local decomposition checked with finite differences.
def smooth(p,m,C):
    return (C-m+math.log((8-2*p)/(p-1)))/(7-p)
for C in [20,38]:
    dx=.00001
    for p in [2,2.25,2.5,2.75,3]:
        x=smooth(p,18,C)
        assert 0<x<18/p
        dp=(smooth(p+dx,18,C)-smooth(p-dx,18,C))/(2*dx)
        dm=(smooth(p,18+dx,C)-smooth(p,18-dx,C))/(2*dx)
        assert abs(dp-(x-1/(4-p)-1/(p-1))/(7-p))<1e-8 and abs(dm+1/(7-p))<1e-8
        assert (dp>0)==(C==38) and dp+x*dm<0
print('Smooth price and income derivatives checked to 1e-8')
# Example with relative price rising vs both others.
assert [sum(i*j for i,j in zip(p,z)) for p in [(1,2,10/100),(2,.2,.19)] for z in [(1,0,15),(2,1,0)]]==[2.5,4.,4.85,4.2]
# Discrete Giffen menu and cross-cost tie example.
menu=[(0,0),(4,10),(5,3)]
assert [max((min(8*x+2*y-38,x+y),x) for x,y in menu if p*x+y<=18)[1] for p in [2,3,4]]==[4,5,0]
assert [max(F(38-m,4),0) if m>=F(114,7) else F(m,3) for m in (12,15,18,22,40)]==[4,5,5,4,0]
# CV, EV and ordinary area for product demand at 18.
cv=math.sqrt(486)-18
ev=18-math.sqrt(216)
area=9*math.log(1.5)
assert ev<area<cv
print('Loss EV, ordinary integral, CV',ev,area,cv)
# Nonlinear money schedules, accounting & adjustment.
assert [4+max(0, 10-3*t) for t in (2,3)]==[8,5]
assert [F(18+8*(p-2),2*p) for p in (2,3)]==[F(9,2),F(13,3)]
assert [F(18+12*(p-2),2*p) for p in (2,3)]==[F(9,2),5]
assert [F(4+p*2,2*p) for p in (2,3)]==[2,F(5,3)]
assert [F(18,2*p)+i for p,i in [(2,0),(3,2),(3,0)]]==[F(9,2),5,3]
assert 2+0-2==0 and 10-10==0 and (10-10)+(10-10)==0
assert min(10,10)==min(100,10)==10
assert [F(7)-2*(-1)**i for i in range(3)]==[5,9,5]
# Strict demand gain and lower clearing price with constant supply 5.
for C,price in [(38,3),(39,F(14,5))]:
    assert F(C-18,7-price)==5
    for k in range(40,61):
        p=F(k,20)
        x=opt(p,18,[(8,2,-C),(1,1,0)])[0]
        assert x==(C-18)/(7-p)
print('001 link: fixed supply 5, clearing prices 3 and 14/5')
# Store fixtures as inputs plus numeric expected fields.
cases=[]
def add(i,a,*expected):
    cases.append([i,a,[float(j) for j in expected]])
for p,m,r in product([2,3,4],[16,18,22],[1,2]):
    add('A',[p,m,r,1,1],F(m,2*p))
    add('A',[p,m,r,2,0],F(m,4)*F(2,p)**2*r)
    add('B',[p,m,r,4,6],F(m,2),F(m,p),F(m,r),int(4*p+6*r<=m))
    for t in range(5):
        # Maximize independently on the spending line via derivative bisection.
        if t in (0,1,2):
            def marginal(x):
                y=(m-p*x)/r
                return [0.4/x-.6*p/(r*y),1/math.sqrt(x)-p/(r*math.sqrt(y)),4/(1+x)-p/r][t]
            lo,hi=0,m/p
            for _ in range(48):
                z=(lo+hi)/2
                if marginal(z)>0:lo=z
                else:hi=z
            x=(lo+hi)/2
        elif t==3:x=m/(p+r)
        else:x=1+.4*(m-p-r)/p
        add('C',[p,m,r,4,t],x,(m-p*x)/r)
    target=F(m*m,8)
    h=math.sqrt(target/p)
    add('D',[p,m],F(m,4),F(m,2*p),h,F(m,2*p)+(p-2)*F(m,8*p),2*p*h-m,(p-2)*F(m,4))
for m,k in product(range(16,23),range(40,61)):
    p=F(k,20)
    b=opt(p,m,staple)
    a=opt(2,m,staple)
    protected=opt(p,m+(p-2)*a[0],staple)
    add('F',[float(p),m],a[0],b[0],b[1],b[2],protected[0]-a[0],b[0]-protected[0])
for p,m in product([2,3],[12,15,18,22,26]):
    add('E',[p,m,0],F(m,2*p),F(m+1,2*p))
    add('E',[p,m,1],opt(p,m,staple)[0],opt(p,m+1,staple)[0])
    add('E',[p,m,2],min(m/p,smooth(p,m,30)),min((m+1)/p,smooth(p,m+1,30)))
for p in range(1,11):
    for t in range(4):
        # one ticket, commitment, fixed requirement, and affordability-limited packs
        vals=[[int(p<=6),int(p<6)],[1,1],[2,2],[20//p,20//p]][t]
        add('G',[p,t],*vals)
for a,b,c in product(range(10),range(7),range(9)):
    rows=[(2,18,a),(3,18,b),(1,8,c)]
    add('H',[a,b,c,8],*rp(rows))
for a,b,c in product(range(10),range(7),range(19)):
    rows=[(2,18,a),(3,18,b),(1,18,c)]
    add('H',[a,b,c,18],*rp(rows))
for p,q,f,v,s in product([2,3,5],[1,4],[1,5],[1,5],[0,2]):
    add('I',[p,q,f,v,s],int(q>p),int(f+s>p+1),int(v>p+1))
for i,ab in enumerate([(4,5),(4,4),(1,1),(4.5,5),(1,0),(0,1),(4.5,3)]):add('J',[i],*ab)
for p in range(2,6):
    for t in range(6):
        add('K',[p,t],p,10-p if t<2 else p+6)
if '--emit' in sys.argv:
    (root/'verification/tests/fixtures.json').write_text(json.dumps(cases,separators=(',',':'))+'\n')
else:assert json.loads((root/'verification/tests/fixtures.json').read_text())==cases
print(len(cases),'reference cases incl.',sum(i=='H' for i,_,_ in cases),'rationality screens')
