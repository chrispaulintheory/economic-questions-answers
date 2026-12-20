"""Rebuild TGA, reserve, bond and advance postings from each monthly flow file."""
from collections import Counter
import csv,glob
def ck(a,b):assert abs(a-b)<1e-6,(a,b)
out=csv.writer(open('models/monetary-operations/central-postings.csv','w'))
out.writerow('month step treasuryCash bonds reserves centralClaim privateDeposits treasuryNet centralNet bankNet saverNet'.split())
for fn in sorted(glob.glob('models/forecast-scenarios/*.csv')):
    key=fn.split('/')[-1].split('.')[0]
    if key=='sensitivity':continue
    # Normalized outside book. One private bank, deposit holders own the paper.
    B,R,D,A,K=8716.483,1612.669,1612.669,1612.669,0
    def snap(step):
        wealth=[K-B-A,A-K-R,R-D,D+B]
        ck(sum(wealth),0);ck(R,D)
        assert min(K,B,R,D,A)>-1e-6
        if key=='central':out.writerow([m,step,K,B,R,A,D,*wealth])
        return wealth
    for m,r in enumerate(csv.DictReader(open(fn)),1):
        f=lambda n:float(r[n])
        old=snap('open');ior=R*f('ior')/1200
        # Treasury covers reserve interest. Central bank credits banks who pass through to savers.
        adv=f('created');issue=f('issue');cash=issue*(.99 if key=='discount' else 1)
        if adv>0:
            A+=adv;K+=adv;snap('advance')
        # temporary same-day central-bank settlement loan for the bank if needed
        bridge=max(0,cash-D)
        R+=bridge;D+=bridge
        if bridge:raise AssertionError('requires explicit private bridge')
        R-=cash;D-=cash;K+=cash;B+=issue
        snap('sale')
        for step,z in [('primary',f('primary')),('coupon',f('service')-ior),('retire',f('due')),('reserve interest',ior)]:
            # An intra-month primary surplus can only increase available funds
            K-=z;R+=z;D+=z
            if step=='retire':B-=z
            snap(step)
        if adv<0:A+=adv;K+=adv
        after=snap('close')
        ck(K,0);ck(R,f('reserves'));ck(B,f('bonds'))
        ck(after[-1]-old[-1],f('primary')+f('service')+issue-cash)
    print(key,m,'monthly books closed')
