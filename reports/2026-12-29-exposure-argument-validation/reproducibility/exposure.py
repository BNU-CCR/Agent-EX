"""R8 exposure replay. Restricted cache: never release event-level files."""
import sys, itertools
from collections import Counter, defaultdict
from pathlib import Path
from functools import lru_cache
import pandas as pd
import numpy as np

HERE=Path(__file__).resolve().parents[1]
T=HERE/'tables'
OLD=HERE.parent/'2026-12-29-social-influence-analysis'
sys.path.insert(0,str(OLD/'reproducibility'))
import core as c
import compare
LOOK=c.kinds()
import channels as ch
K=c.K
PATHS='stay in out to_mid cross_in cross_equal cross_out from_mid'.split()
STATS=['n','move',*PATHS,'cross','toward','closer','step','G','E','D','G_in']
COV=['x','stage','slots','sources','stable','dist','room','age','signed','distance','mean_dist','sd']

def save(tag,z):
    T.mkdir(exist_ok=True)
    z.to_csv(T/('exp_'+tag+'.csv'),index=False,lineterminator='\n',float_format='%.12g')

def classify(x,q):
    k=LOOK[x,min(q,default=0),max(q,default=0)]
    return {'opposite':'O','two_sides':'T','milder':'M'}.get(k,k)

def signature(pairs):
    authors=Counter(a for a,v in pairs)
    code=int(''.join(map(str,sorted(authors.values(),reverse=True))))
    return bool({a for a,v in pairs if v<4}&{a for a,v in pairs if v>4}),code

@lru_cache(None)
def metrics(x,values):
    n=len(values)
    delta=sum(values)/n-x
    return (delta,abs(delta),sum(abs(i-x) for i in values)/n,float(np.std(values)))

def feasible():
    out=[]
    for x,n in itertools.product(range(1,8),range(1,5)):
        for q in itertools.combinations_with_replacement(range(1,8),n):
            k=classify(x,q)
            if k in 'OTM':
                out.append([x,n,k,*metrics(x,q)])
    return pd.DataFrame(out,columns=['x','slots','kind','signed','distance','mean_dist','sd'])

def match(v,keys,arms):
    counts=v.groupby(keys+['kind'],sort=False).size().unstack('kind',fill_value=0).reindex(columns=list(arms),fill_value=0)
    mass=counts.min(axis=1)
    ix=pd.MultiIndex.from_frame(v[keys]) if len(keys)>1 else v[keys[0]]
    w=mass.reindex(ix).to_numpy()/v.groupby(keys+['kind'],sort=False).kind.transform('size').to_numpy()
    return v.assign(w=w)

def decompose(p,q,p0,q0):
    if not np.isfinite(q+q0):return (np.nan,np.nan)
    return ((p-p0)*(q+q0)/2,(q-q0)*(p+p0)/2)

def verify_prior():
    old=lambda name:pd.read_csv(OLD/'tables'/('core_'+name+'.csv'))
    triples=[]
    for name,frame,counts in [
        ('all',old('joint'),[(90185,9857,3477),(77155,6045,4972),(20925,1976,1965)]),
        ('26',old('start_stage').query('start==2'),[(12459,3388,2335),(12628,2145,2000),(13150,1107,1106)])]:
        for k,triple in zip(['opposite','two_sides','milder'],counts):
            b=frame[frame.stance==k]
            nums=(b.n.sum(),b.moves.sum(),b[b.path=='in'].n.sum())
            assert nums==triple
            triples.append([name,k,*nums])
    save('baseline',pd.DataFrame(triples,columns=['start','kind','n','move','in']))

def unit(e,f,init):
    slots=defaultdict(list)
    for o,u,s,t in zip(f.ordinal,f.source_agent_id,f.source_stance,f.publication_ordinal.fillna(-1).astype(int)):
        slots[o].append((u,s,t))
    out=[]
    prior=Counter()
    total=int(init.sum())
    for i,u,x,y,k,dv in zip(e.ordinal,e.i,e.x,e.y,e.stance,e.dv):
        stable=min(5,prior[u])
        prior[u]=prior[u]+1 if x==y else 0
        s=total
        total+=y-x
        if k not in ('opposite','two_sides','milder'):continue
        posts=slots[i]
        n=len(posts)
        q=tuple(sorted(t[1] for t in posts))
        a=classify(x,q)
        assert a in 'OTM'
        crossed,pat=signature([(v,l) for v,l,o in posts])
        age=sum(i-j for v,l,j in posts)/n
        g=c.change(x,y,s)/250000
        assert abs(g+dv)<1e-9
        out.append([a,x,1+int(i>=5000)+int(i>=15000),i//500+1,n,len(str(pat)),stable,
                    abs(500*x-s)/499,max(c.change(x,j,s) for j in range(1,8))/250000,
                    age,pat,int(crossed),int(4 in q),*metrics(x,q),c.path(x,y),abs(y-x),
                    int((y-x)*(sum(q)-x*n)>0),int(c.target(x,y,n,sum(q)) in c.NEAR),g])
    return pd.DataFrame(out,columns=('kind x stage ten slots sources stable dist room age pattern mixed_author mid '
                                     'signed distance mean_dist sd path step toward closer D').split())

def build(root,cache):
    verify_prior()
    assert not cache.resolve().is_relative_to(HERE.parents[1])
    cache.mkdir(parents=True,exist_ok=False)
    reg=ch.m.load(root)[0].set_index(['run_id','horizon'])
    ledger=[]
    seals=[]
    signs={}
    for d,pins,run,h,n in ch.ga.sources(root):
        b=reg.loc[run,h]
        if b.network=='B0' or not (b.paired_D or (h==30 and b.model=='Qwen' and b.topic_key=='retirement')):continue
        key=dict(model=b.model,topic_key=b.topic_key,matched_seed=b.matched_seed,A=int(b.cell_id[5]),network=b.network)
        e,f,init,_=compare.read(ch,d,pins,h,n)
        if b.model=='Qwen' and b.topic_key=='retirement' and b.matched_seed<=20261202:
            signs.setdefault(tuple(key.values()),{})[h]=compare.signature(e,f)
        p=unit(e,f,init)
        assert len(p)==sum(e.stance.isin(['opposite','two_sides','milder']))
        p.assign(**key,horizon=h).to_csv(cache/f'counts{len(seals)}.csv.gz',index=False)
        seals.append(dict(**key,horizon=h,**{s.split('.')[0]:pins[s] for s in ('initial.json','events.csv.gz','feed.csv.gz')}))
        e['inward']=((e.x-4)*(e.y-4)>0)&((e.x-4).abs()>(e.y-4).abs())
        e['G']=(-e.dv).clip(lower=0)
        e['E']=e.dv.clip(lower=0)
        ledger.append(e.groupby('stance',as_index=False).agg(n=('x','size'),move=('x',lambda a:(a!=e.y.loc[a.index]).sum()),
                        inward=('inward','sum'),G=('G','sum'),E=('E','sum')).assign(**key,horizon=h))
        if len(seals)%20==0:print('checked',len(seals),flush=True)
    assert len(seals)==88 and len(signs)==8 and all(s[60]==s[30] for s in signs.values())
    df=pd.concat(ledger)
    old=pd.read_csv(OLD/'tables/core_joint.csv')
    for z in [df,old]:
        if 'moves' in z:z['move']=z.moves
    a=df[df.horizon==60].groupby(K+['stance'])[['n','move','G','E']].sum()
    b=old.groupby(K+['stance'])[['n','move','G','E']].sum()
    np.testing.assert_allclose(a.reindex(b.index,fill_value=0),b,atol=1e-9,rtol=0)
    assert a.n.sum()==1440000
    save('inputs',pd.DataFrame(seals))
    save('nine',df)

if __name__=='__main__':
    assert __debug__
    build(Path(sys.argv[1]),Path(sys.argv[2]))
