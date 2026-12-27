"""Follow-up robustness prompted by population table; not prespecified."""
from sensitivity import *
def score(units,x):
    b=sum((x-4)*v<0 for v in units.values())
    return [b,sum((x-4)*v>0 for v in units.values()),div(b,len(units))]
def compute(p):
    assert sha(p)==(p.parent.parent/(p.name[:-8]+'.sha256')).read_text().strip()
    z=json.load(gzip.open(p));t=z['topic'];stats=defaultdict(Counter)
    for e in z['events']:
        x=e['x'];m=move(x,e['y'])
        if m not in ('in','out'):continue
        def code(s,variant):
            units=extract(t,s,variant=='strict')
            return {k:r['direction'] for k,r in units.items() if variant!='context' or k in cut(s,t)}
        for v in ['base','strict','context']:
            b=code(e['b'],v);a=code(e['a'],v)
            before,s,r=score(b,x);after,q,h=score(a,x)
            st=stats[m,v];st.update(n=1,reverse=after-before,support=q-s,share_n=int(r is not None and h is not None),
                share=h-r if h is not None and r is not None else 0,reverse_up=int(after>before),reverse_down=int(after<before),
                both_up=int(after>before and q>s),replacement=int(after>before and q<s),same_support=int(after>before and q==s))
    return [dict(model=z['model'],topic=t,seed=z['seed'],cell=z['cell'][4:],motion=m,variant=v,**s) for (m,v),s in stats.items()]
def summary(g):
    rows=[]
    for (m,v),h in g.groupby(['motion','variant']):
        h=h.copy()
        h['network']=h.cell.str[-2:]
        for selection,d in [('social',h[h.network!='B0']),('solo',h[h.network=='B0'])]:
            for key,name,u in split(d,['all','model','topic','seed','cell']):
                rec=dict(pool=selection,motion=m,variant=v,axis=key,group=name,runs=len(u),n=u.n.sum(),share_events=u.share_n.sum())
                for c in ['reverse','support','share']:
                    den=u.share_n if c=='share' else u.n
                    a=u[c]/den.replace(0,float('nan'))
                    rec.update({c:a.mean(),c+'_n':a.count(),c+'_positive':sum(a>0),c+'_negative':sum(a<0),c+'_pooled':div(u[c].sum(),den.sum())})
                for c in ['reverse_up','reverse_down','both_up','replacement','same_support']:rec[c]=u[c].sum()
                if len(u):rows.append(rec)
    return rows
if __name__=='__main__':
    if len(sys.argv)>1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(5) as pool:
            export('focus_run',[r for g in pool.map(compute,sorted((Path(sys.argv[1])/'runs').glob('*.json.gz'))) for r in g])
    export('focus',summary(pd.read_csv(T/'focus_run.csv')))
