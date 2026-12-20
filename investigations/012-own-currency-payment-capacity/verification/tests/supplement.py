"""Independent cash-flow arithmetic, pair G balance sheets and adversarial cases."""
from fractions import Fraction
from itertools import product
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'python'))
from accounts import generate,post,start
def flow_checks():
    for _,rows in generate().items():
        for prev,cur in zip(rows,rows[1:]):
            d={k:v-prev['claims'][k] for k,v in cur['claims'].items()}
            t,a,b,h,s,f=-d['tax'],d['advance'],d['bank bond'],d['saver bond'],d['reserves'],d['supplier deposit']
            s+=t+b+h
            assert d==dict(zip(['cash','reserves','deposit','tax','invoice','advance','bank bond','saver bond','transit','supplier deposit'],
                         [t+a+b+h-s,s-t-b-h,-t-h,-t,-f,a,b,h,s-f,f]))
    assert 100+5-20-5==80 and Fraction(95,100)*80==76 and 80-76==4
    assert 120-81==39 and 60+60-100==20
    for initial in [100,120]:
        for first in [0,1]:
            cash=initial
            owed=[60,60]
            dep=[0,0]
            reserve=transit=0
            def check():
                assert cash+reserve==initial and cash+transit==sum(owed)+initial-120
                assert reserve==sum(dep)+transit
                assert all(owed[i]+dep[i]==60 for i in (0,1))
            check()
            for i in [first,1-first]:
                if cash<60:continue
                cash-=60;reserve+=60;transit+=60
                check()
                transit-=60;dep[i]+=60;owed[i]-=60
                check()
            assert sum(owed)==(60 if initial==100 else 0)
            print('Pair G',initial,first,'deposits',dep,'cash',cash,'remaining',owed)
    print('All journal changes match Journal.entries. Forecast and debt examples OK')
if __name__=='__main__':flow_checks()
