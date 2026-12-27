"""Post hoc, check accumulation outside the matched sample on all private updates."""
from claims import extract
from analysis import move,T,sha
from collections import Counter,defaultdict
from pathlib import Path
from functools import lru_cache
import gzip,json,sys
import pandas as pd

def measures(x,y,b,a):
    r=dict(n=1,covered=int(bool(b and a)),before=len(b),after=len(a),swap=int(a.keys()!=b.keys() and len(a)==len(b)),
           new=len(a.keys()-b.keys()),lost=len(b.keys()-a.keys()),keep=len(b.keys()&a.keys()))
    for ref,s in [('prior',x),('post',y)]:
        if s==4:continue
        i=sum(d*(s-4)>0 for d in b.values());j=sum(d*(s-4)>0 for d in a.values())
        r.update({ref+'_'+k:v for k,v in dict(n=1,b=i,a=j,delta=j-i,up=int(j>i),down=int(j<i),flat=int(j==i),
           opp_b=sum(d*(s-4)<0 for d in b.values()),opp_a=sum(d*(s-4)<0 for d in a.values())).items()})
    return r

def make(p):
    assert sha(p)==(p.parent.parent/(p.name[:-8]+'.sha256')).read_text().strip()
    z=json.load(gzip.open(p));t=z['topic'];table=defaultdict(Counter)
    @lru_cache(maxsize=50000)
    def get(s):return {k:v['direction'] for k,v in info(t,s).items()}
    for e in z['events']:
        x,y=e['x'],e['y'];b,a=get(e['b']),get(e['a'])
        r=measures(x,y,b,a);m=move(x,y)
        r.update(limited_b=sum(v['direction']==0 or v['hedged'] or v['conditional'] for v in info(t,e['b']).values()),
                 limited_a=sum(v['direction']==0 or v['hedged'] or v['conditional'] for v in info(t,e['a']).values()))
        table[m,'all'].update(r)
        if .8<=len(e['a'])/max(len(e['b']),1)<=1.2:table[m,'length'].update(r)
        if b and a:table[m,'covered'].update(r)
        if y>x>4:table['positive_out','all'].update(r)
    assert sum(c['n'] for (k,s),c in table.items() if k!='positive_out' and s=='all')==30000
    info.cache_clear()
    return [dict(model=z['model'],topic=t,seed=z['seed'],cell=z['cell'][4:],motion=m,subset=s,**v) for (m,s),v in sorted(table.items())]
info=lru_cache(maxsize=50000)(extract)

def roll(g):
    g=g.copy()
    out=[]
    for label,h in [('social',g[~g.cell.str.endswith('B0')]),('solo',g[g.cell.str.endswith('B0')])]:
        for axis in ['all','model','topic','seed','cell']:
            for (m,s,k),a in h.assign(key='all' if axis=='all' else h[axis]).groupby(['motion','subset','key']):
                r=dict(pool=label,axis=axis,value=k,motion=m,subset=s,runs=len(a),events=a.n.sum(),coverage=(a.covered/a.n).mean())
                for c in ['before','after','swap','new','lost','keep','limited_b','limited_a']:r[c]=(a[c]/a.n).mean()
                for ref in ['prior','post']:
                    n=a[ref+'_n'];d=a[ref+'_delta']
                    r[ref+'_n']=n.sum();r[ref+'_runs']=n.count()
                    for j in ['b','a','opp_b','opp_a','delta','up','down','flat']:
                        key=ref+'_'+j;r[key]=(a[key]/n).mean()
                        if j in ['up','down','flat']:r[key+'_count']=a[key].sum(min_count=1)
                    r[ref+'_pos_runs']=(d>0).sum();r[ref+'_neg_runs']=(d<0).sum()
                out.append(r)
    return pd.DataFrame(out)

if __name__=='__main__':
    if len(sys.argv)>1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(6) as pool:
            data=pd.DataFrame([r for group in pool.map(make,sorted((Path(sys.argv[1])/'runs').glob('*.json.gz'))) for r in group])
        assert data.loc[(data.subset=='all')&(data.motion!='positive_out'),'n'].sum()==2160000
        data.to_csv(T/'population_run.csv',index=False,lineterminator='\n')
    else:data=pd.read_csv(T/'population_run.csv')
    roll(data).to_csv(T/'population.csv',index=False,lineterminator='\n',float_format='%.9g')
