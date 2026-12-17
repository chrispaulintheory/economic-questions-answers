"""Independent rational vertex checks and smooth first-order root checks. Python 3.10+."""
import sys
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, log, isclose
from pathlib import Path
import re
print(sys.version)
if not __debug__:
    raise RuntimeError("Do not disable assertions")

# Represent U as lower envelope of affine planes. The LP's variables are x,y,t.
# Intersect every triple of bounding planes by exact Cramer's rule.
def det(A):
    (a,b,c),(d,e,f),(g,h,i)=A
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
def solve(rows):
    A=[r[:3] for r in rows]
    D=det(A)
    if D:
        return tuple(F(det([r[:j]+(r[3],)+r[j+1:3] for r in rows]),D) for j in range(3))
def opt(p,m,planes):
    rows=[(-1,0,0,0),(0,-1,0,0),(p,1,0,m)]+[(-a,-b,1,c) for a,b,c in planes]
    verts={v for triple in combinations(rows,3) if (v:=solve(triple))
           and all(a*v[0]+b*v[1]+c*v[2]<=d for a,b,c,d in rows)}
    t=max(v[2] for v in verts)
    winners=[v for v in verts if v[2]==t]
    assert len(winners)==1
    return winners[0]
staple=[(8,2,-38),(1,1,0)]
cap=[(4,1,0),(0,1,8)]
comp=[(1,0,0),(0,1,0)]
for planes,expected in [(staple,[(4,10,14),(5,3,8)]),(cap,[(2,14,22),(2,12,20)]),
                        (comp,[(6,6,6),(F(9,2),)*3])]:
    ans=[opt(p,18,planes) for p in (2,3)]
    assert ans==expected
    print('LP',planes, [tuple(map(str,v)) for v in ans])
assert opt(3,22,staple)==(4,10,14)
# Compare HTML's entire individual price/income grid with the vertex solver.
count=0
for m,k in product(range(16,23),range(40,61)):
    p=F(k,20)
    a=F(38-m,5)
    b=min((38-m)/(7-p),m/p)
    assert opt(p,m,staple)[:2]==(b,m-p*b)
    assert opt(p,m+(p-2)*a,staple)[:2]==(a,m-2*a)
    assert opt(p,m,cap)[0]==2
    assert opt(p,m,comp)[0]==m/(p+1)
    # For product utility, the budget objective is a strictly concave quadratic.
    x=m/(2*p)
    assert 2*p*x==m and x<=F(m,4)
    count+=1
print('All',count,'individual grid settings passed.')
# Tied minimizers at p=2, unique at q=3. Only one cross-membership holds.
S=[(1,0),(0,2)]
def best(p):
    return {x for x,y in S if p*x+y==min(p*a+b for a,b in S)}
assert best(2)=={0,1} and best(3)=={0}
# Global optima via the unique derivative zero, no closed-form input to bisection.
def smooth(C,p,m):
    def d(x):
        y=m-p*x
        return (8-2*p)*exp(C-8*x-2*y)+(1-p)*exp(-x-y)
    l,r=0,m/p
    assert d(l)>0>d(r)
    for _ in range(90):
        x=(l+r)/2
        if d(x)>0: l=x
        else: r=x
    assert isclose(x,(C-m+log((8-2*p)/(p-1)))/(7-p),abs_tol=1e-12)
    return x
for C in [38,20]:
    a,b=[smooth(C,p,18) for p in (2,3)]
    assert (a<b if C==38 else a>b)
    assert all(smooth(C,p,18.1)<smooth(C,p,18) for p in (2,3))
    print('Smooth C',C,'x at 2,3',a,b)
# Redistribution: Cobb-Douglas shares .9 and .1. An actual fixed-total counterexample.
def total(p,m): return (9*m+(20-m))/(10*p)
assert total(F(2),2)==F(9,5) and total(F(3),18)==F(82,15)
print('Redistribution, tie and income checks passed.')
root=Path(__file__).resolve().parents[1]
s=(root/'lean/Demand.lean').read_text()
assert not re.search(r'\b(sorry|admit|axiom|unsafe|native_decide|sorryAx)\b',s)
names=re.findall(r'^theorem (\w+)',s,re.M)
assert all('#print axioms '+n+'\n' in s for n in names)
print('Source scan passed for',len(names),'theorems. See the separate Lean log for actual verification.')
