"""Supplementary exact checks for the report, including negative cases."""
from fractions import Fraction as F
from itertools import product
def roots(d,s):return [p for p,(x,y) in enumerate(zip(d,s),1) if x==y]
assert roots([1]*3,[1,2,3])==[1] and not roots([4]*3,[1,2,3])
assert roots([2]*3,[1,1,2])==[3]
assert roots([1]*3,[1,2,2])==[1]
assert roots([1,2,3],[1,2,3])==[1,2,3]
assert 10-5==5 and 14-9==5 and 14-10==10-6==4
assert {1}&{1} and not {2,3}&{1} and {2}&{2}
assert [c+m for c in [3,4,5] for m in [1,2,3]]==[4,5,6,5,6,7,6,7,8]
assert [8+F(36,q) for q in [6,12]]==[14,11]
assert [a-q for a,q in [(20,6),(23,12)]]==[14,11]
assert [6*q-(10*q-q*q) for q in [0,2,5]]==[0,-4,5]
assert [F(b*7,a-b*7) for a,b in [(12,1),(22,2)]]==[F(7,5),F(14,8)]
assert [F(a+b*c,2*b) for a,b,c in [(12,1,2),(22,2,2)]]==[7,F(13,2)]
for a,b,c,p,q,w in [(12,1,2,7,5,25),(14,1,2,8,6,36),(24,2,2,7,10,50),(22,2,2,F(13,2),9,F(81,2))]:
    assert a-b*p==q and p*q-c*q==w
assert [F(14-h,2) for h in [0,4,6]]==[7,5,4]
assert F(3,2)*4==6
assert [14-x+4 for x in [4,6,8]]==[14,12,10]
assert 14-8==6 and 14-10==4 and 5+4==9
assert [y+2*(9-y) for y in [5,13]]==[13,5]
assert [g-f for f,g in zip([1,2,3],[3,3,4])]==[2,1,1]
# Enumerate all nonempty quantity sets on two ticks to test the relational result.
sets=[set(i for i in range(3) if m>>i&1) for m in range(1,8)]
n=0
for dl,dh,sl,sh in product(sets,repeat=4):
    if min(dl)>=max(dh) and max(sl)<=min(sh) and max(dh)>min(sh):
        n+=1
        assert not dl&sl
assert n
print('Additional checks passed including',n,'relational comparisons.')
