"""Five balance sheets. Each claim has one holder and one obligor.
Use exact quantities. Generate the portable ledger and recorded site examples."""
from pathlib import Path
from copy import deepcopy
import csv,json,sys
ROOT=Path(__file__).resolve().parents[2]
pairs={'cash':'TC','reserves':'BC','deposit':'HB','tax':'TH','invoice':'ST',
       'advance':'CT','bank bond':'BT','saver bond':'HT','transit':'TB','supplier deposit':'SB'}
actors={'T':'Treasury','C':'Central bank','B':'Bank','S':'Supplier','H':'Saver'}
start=dict.fromkeys(pairs,0)
start.update(cash=20,reserves=200,deposit=200,tax=80,invoice=100)
def sheets(x,combined=False):
    def unit(k):
        return 'P' if combined and k in 'TC' else k
    books={unit(k):{'assets':{},'liabilities':{}} for k in actors}
    books[unit('C')]['assets']['bullion']=220
    for name,(a,b) in pairs.items():
        if unit(a)==unit(b): continue
        books[unit(a)]['assets'][name]=x[name]
        books[unit(b)]['liabilities'][name]=x[name]
    for k,z in books.items():
        z['A']=sum(z['assets'].values())
        z['L']=sum(z['liabilities'].values())
        z['W']={'H':120,'S':100}.get(k,0)
        assert z['A']==z['L']+z['W'],(k,x,z)
    assert sum(z['W'] for z in books.values())==220
    return books

def post(state,delta):
    new=state.copy()
    for name,d in delta.items():
        if type(d)!=int or new[name]+d<0: raise ValueError('negative or invalid posting')
        new[name]+=d
    debit={k:[] for k in actors}
    credit=deepcopy(debit)
    for name,d in delta.items():
        if not d:continue
        a,b=pairs[name]
        for k,dr in [(a,d>0),(b,d<0)]:
            (debit if dr else credit)[k].append([name,abs(d)])
    for k in actors:
        assert sum(v for _,v in debit[k])==sum(v for _,v in credit[k])
    before=sheets(state)
    after=sheets(new)
    for k in actors:
        for side,sign in [('assets',1),('liabilities',-1)]:
            for name,x in before[k][side].items():
                adj=sum(v for n,v in debit[k] if n==name)-sum(v for n,v in credit[k] if n==name)
                assert after[k][side][name]==x+sign*adj
        assert before[k]['W']==after[k]['W']
    return new,{'dr':debit,'cr':credit,'books':after,'public':sheets(new,True)}

def fund(route,n):
    if type(n)!=int or n<0:raise ValueError('invalid funding')
    if route=='advance':return {'cash':n,'advance':n}
    d={'cash':n,'reserves':-n}
    if route=='bank':d['bank bond']=n
    elif route in ('tax','saver'):
        d['deposit']=-n
        if route=='tax':d['tax']=-n
        else:d['saver bond']=n
    else:raise ValueError('unrecognized source')
    return d

def pay(x,auth=True):
    if not auth or x['invoice']!=100 or x['transit']: raise ValueError('invalid instruction')
    return post(x,{'cash':-100,'reserves':100,'transit':100})
def final(x):
    return post(x,{'transit':-100,'supplier deposit':100,'invoice':-100})
def generate():
    traces={}
    for route in ('tax','bank','saver','advance','none','late','partial','outage'):
        x=start.copy()
        rows=[]
        def add(t,label,result):
            nonlocal x
            x,snap=result
            rows.append(dict(time=t,action=label,claims=x,**snap))
        add('09:00','Recognized balances',post(x,{}))
        if route in ('tax','bank','saver','advance','outage'):
            add('11:30','Funding final',post(x,fund('advance' if route=='outage' else route,80)))
            add('11:58','Reserves transferred, bank holds funds for Treasury',pay(x))
            if route!='outage':add('11:59','Supplier credited, invoice discharged',final(x))
        else:
            if route=='partial':add('11:30','Only 79 accepted',post(x,fund('bank',79)))
            try:pay(x)
            except ValueError:pass
            else:raise AssertionError('forbidden overdraft')
            add('11:58','Instruction rejected',post(x,{}))
        add('12:00','Deadline',post(x,{}))
        if route=='late':add('12:01','Bank sale settles after deadline',post(x,fund('bank',80)))
        assert (x['invoice']==0)==(route in ('tax','bank','saver','advance'))
        assert x['supplier deposit']+x['invoice']==100
        traces[route]=rows
    return traces
def export(traces):
    out=ROOT/'models/balance-sheets'
    with (out/'journal.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['case','time','event','unit','debit','credit','opening A/L/W','closing assets','closing liabilities','closing A/L/W','change W'])
        for name,rows in traces.items():
            for view in ('books','public'):
                old=rows[0][view]
                for r in rows:
                    for k,z in r[view].items():
                        def journal(side):
                            return ' | '.join(n+' '+str(v) for a in ('TC' if k=='P' else k)
                                for n,v in r[side][a] if k!='P' or n not in ('cash','advance'))
                        def totals(book):return '/'.join(str(book[key]) for key in 'ALW')
                        w.writerow([name,r['time'],r['action'],view+' '+k,journal('dr'),journal('cr'),
                            totals(old[k]),json.dumps(z['assets']),json.dumps(z['liabilities']),totals(z),z['W']-old[k]['W']])
                    old=r[view]
    (ROOT/'website/ledger.js').write_text('const ledger = '+json.dumps(traces,separators=(',',':'))+';\n')
if __name__=='__main__':
    traces=generate()
    if '--emit' in sys.argv:export(traces)
    for k,v in traces.items():print(k,len(v),'snapshots',v[-1]['claims'])
