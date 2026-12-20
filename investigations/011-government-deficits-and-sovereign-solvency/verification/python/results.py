"""Exact arithmetic for supporting results, boundary tests and educational fixtures."""
from fractions import Fraction as Q
from itertools import product
def ratetest(b,a,d,n):
    x=b
    for t in range(1,n+1):
        x=a*x+d
        assert x==(b+t*d if a==1 else a**t*b+d*(1-a**t)/(1-a))
    return x
for b,a,d in product([0,Q(1,2),2],[Q(0),Q(1,2),Q(1),Q(11,10)],[-1,0,Q(1,40)]):
    ratetest(b,a,d,80)
print('36 exact affine cases through 80 including signed net balances')
for t in range(100):
    b=2**t;income=2*b
    assert 2*b/(2*income)==.5 and 2*b-b>0
    assert Q(1,2**(t+1))>0
y=1000;b=500
for _ in range(80):
    nxt=y*Q(105,100)
    d=Q(1,42)*nxt
    assert (b+d)/nxt==Q(1,2)
    b+=d;y=nxt
print('5 percent real growth, stable half, 80 exact steps')
for n in (0,1,5,60):
    b=Q(17);disc=Q(1);pv=Q(0)
    for t in range(n):
        R=Q(101+t%5,100);s=Q((t%5)-1)
        b=R*b-s;disc/=R;pv+=disc*s
    assert b*disc+pv==17
print('PV residual with variable rates for 0,1,5,60 dates')
assert 100<105<100+6
assert 20+60+20==100 and 20+72<100
assert 80<90<=100
print('tax gap, control, impaired asset OK')
for G,W in product((-10,0,10),repeat=2):assert G+W+(-G-W)==0
for demand,cap in [(110,120),(110,100),(110,80)]:
    output=min(cap,demand);price=Q(demand,output)
    assert price*output==demand
    print('nominal demand capacity output price',demand,cap,output,price)
for s in [Q(1,5),Q(1,2),Q(1)]:
    Y=(100+50-(1-s)*20)/s
    cut=(100+20-(1-s)*20)/s
    assert Y-cut==30/s
    print('closed demand saving propensity, income, balanced',s,Y,cut)
print('FX price 1 to 2, importer dollars 100, imported kits',100//1,100//2)
assert 100//2*Q(4,5)==40
for cap in [0,1,40,80,100]:
    for cash in range(101):
        for due in range(101):
            assert (cash+cap>=due)==(max(0,due-cash)<=cap)
print('51005 attainable draw edge tests')
