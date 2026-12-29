"""R8 B4 aggregate outputs. All identities and linkage keys stay in memory."""
import gzip
import json
import sys
from hashlib import sha256
from pathlib import Path
import numpy as np
import pandas as pd

from background import ROOT, R7, sha

PATHS = ['stay','in','to_mid','out','cross_in','cross_equal','cross_out','from_mid']
TYPES = ['opposite','two_sides','milder']
T = ROOT/'tables'
METRICS = ['actual','fake','covered','new','keep','lost','retained_hit','retained_fake','lost_hit','lost_fake']
AXES = ['model','topic','seed','cell']


def save(name,rows):
    df = pd.DataFrame(rows)
    assert not {'i','run','u','sets','levels'} & set(df.columns)
    df.to_csv(T/f'bg_{name}.csv',index=False,float_format='%.12g',lineterminator='\n')


def means(g,cols):
    return g[cols].mul(g.w,axis=0).groupby(g.run).sum().div(g.groupby('run').w.sum(),axis=0)


def stats(g,cols=METRICS):
    out = dict(n=len(g),mass=g.w.sum(),runs=g.run.nunique())
    if not len(g):
        return out
    m = means(g,cols)
    d = m.actual-m.fake
    pooled = np.average(g[cols],axis=0,weights=g.w)
    out.update(m.mean().to_dict())
    out.update({'pooled_'+k:v for k,v in zip(cols,pooled)})
    out.update(delta=d.mean(),pooled_delta=out['pooled_actual']-out['pooled_fake'],
               positive=(d>1e-10).sum(),negative=(d < -1e-10).sum(),tie=(d.abs()<=1e-10).sum(),
               low=d.min(),high=d.max(),ess=out['mass']**2/g.w.pow(2).sum())
    return out


def align(a,b,keys):
    mass = pd.concat([g.groupby(keys).w.sum().rename(k) for k,g in enumerate((a,b))],axis=1).dropna()
    common = mass.min(axis=1)
    def side(g,k):
        d = g.join((common/mass[k]).rename('scale'),on=keys,how='inner')
        d['w'] = d.w*d.scale
        assert np.isclose(d.w.sum(),common.sum())
        return d
    return side(a,0),side(b,1),len(mass)


def score(d,col):
    g = d[d.x!=4].copy() if col.startswith('reverse') else d.copy()
    g['actual'],g['fake'],g['new'] = g[col+'a'],g[col+'f'],g[col]
    g['w'] = g.weight
    for tag,key in [('retained','keep'),('lost','lost')]:
        g[tag+'_hit'] = g[key]*g.actual
        g[tag+'_fake'] = g[key]*g.fake
    assert g.actual.isna().equals(g.groups.eq(0)) and g.fake.isna().equals(g.groups.eq(0))
    return g


def summary(g):
    d=g[g.groups>0]
    return dict(selected=len(g),selected_mass=g.w.sum(),groups=d.groups.sum(),relaxed=d.relaxed.sum(),
                hits=d.actual.sum(),retained_hits=d.retained_hit.sum(),lost_hits=d.lost_hit.sum(),
                **stats(d))


def read(w):
    base = pd.read_csv(R7/'tables/sem_inputs.csv').set_index(AXES,verify_integrity=True)
    seals = pd.read_csv(R7/'tables/sem_seals.csv').iloc[0]
    assert sha(w/'pairs.jsonl')==seals['pairs.jsonl']
    assert sha256(''.join(sha(p) for p in sorted(w.glob('placebo_sets_*.json'))).encode()).hexdigest()==seals.sets_sorted_sha256
    old = {(r['run'],r[key]) for r in map(json.loads,(w/'pairs.jsonl').read_bytes().splitlines())
           for key in ['change','stay']}
    assert len(old)==480
    rows, counts, hashes = [],[],[]
    for p in sorted((w/'r8-bg').glob('*.json.gz')):
        z = json.loads(gzip.decompress(p.read_bytes()))
        z['cell']=z['cell'][4:]
        tag = {k:z[k] for k in AXES}
        ref = base.loc[tuple(tag.values())]
        assert ref.codes==z['seal'] and ref.sealed==sha(w/'runs'/p.name)
        hashes.append(dict(**tag,controlled_sha256=sha(p)))
        run=z['run']
        counts.extend(dict(run=run,**c) for c in z['counts'])
        for r in z['rows']:
            if r['old']:
                old.remove((run,r['i']))
            a = dict(run=run,**tag,**{k:v for k,v in r.items() if k not in ('global','neighbor','actual_info')})
            for pool in ('global','neighbor','unique'):
                b=r['neighbor' if pool=='neighbor' else 'global']
                n=b.get('distinct',0) if pool=='unique' else b['groups']
                f=dict(**a,pool=pool,groups=n,relaxed=b['relaxed'],stock=b['stock'],
                       near=b['groups']-b.get('distinct',0),full=int(n==20))
                for k,v,t in zip(('age','chars','candidates'),r['actual_info'],b.get('fake_info',[None]*3)):
                    f[k]=v
                    f[k+'_bg']=t
                for key in ['any0','any1','reverse0','reverse1']:
                    k=('unique_' if pool=='unique' else '')+key
                    f[key+'a'],f[key+'f']=b.get(k,[None,None])
                rows.append(f)
    df=pd.DataFrame(rows)
    assert not old and len(hashes)==df.run.nunique()==48
    assert not df.duplicated(['run','i','pool']).any()
    c=pd.DataFrame(counts)
    g=df[df.pool=='global']
    assert c.change.sum()==(g.path!='stay').sum()==28689 and c.stay.sum()==621795
    assert (g.path=='stay').sum()==c.old.sum()+c.draw.sum()
    assert np.isclose(g[g.eligible==1].weight.sum(), c.change.sum()+c[c.change>0].stay.sum())
    c['supported']=c.change.gt(0).astype(int)
    c['layers']=1
    c['with_stay']=c.stay.gt(0).astype(int)
    c['unpaired']=c.change*c.stay.eq(0)
    save('sampling',c.groupby(['x','stage','slots','exposure','supported'])[
        ['change','stay','old','draw','layers','with_stay','unpaired']].sum().reset_index())
    save('inputs',hashes)
    return df


def paths(d):
    yield 'all',d
    yield 'cross',d[d.path.str.startswith('cross')]
    pieces=dict(list(d.groupby('path')))
    for path in PATHS:
        yield path,pieces.get(path,d.iloc[:0])


def main_tables(df):
    rows, balance, runs, splits = [],[],[],[]
    for pool,d in df.groupby('pool'):
        if pool!='unique':
            for path,p in paths(d):
                valid=p[p.groups>0]
                cols=['age','age_bg','chars','chars_bg','candidates','candidates_bg']
                balance.append(dict(pool=pool,path=path,selected=len(p),stock=p.stock.sum(),
                                    n=len(valid),groups=p.groups.sum(),near=p.near.sum(),full=p.full.sum(),
                                    relaxed=p.relaxed.sum(),**valid[cols].mean().to_dict()))
        for target in ['reverse','any']:
            for h in (0,1):
                g=score(d,target+str(h))
                for label,group in [('design',g[g.eligible==1]),('old',g[g.old==1]),
                                    ('increment',g[g.old==0]),('union',g)]:
                    if pool=='unique' and label!='design':
                        continue
                    if label!='design':
                        group=group.assign(w=1.)
                    tag=dict(cohort=label,pool=pool,target=target,history=h)
                    for path,p in paths(group):
                        rows.append(dict(**tag,path=path,**summary(p)))
                        if label!='design' or pool!='global':
                            continue
                        a=p[p.groups>0]
                        if a.empty:
                            continue
                        num=a[METRICS].mul(a.w,axis=0)
                        num['mass']=a.w
                        num['n']=1
                        num['hits']=a.actual
                        frame=num.groupby([a[c] for c in AXES]).sum().reset_index()
                        frame[METRICS]=frame[METRICS].div(frame.mass,axis=0)
                        frame['delta']=frame.actual-frame.fake
                        runs.extend(dict(path=path,target=target,history=h,**r) for r in frame.to_dict('records'))
                        if target=='reverse':
                            for keys in [['model','topic'],['seed']]:
                                for key,s in frame.groupby(keys):
                                    splits.append(dict(path=path,history=h,axis='_'.join(keys),
                                        value='/'.join(map(str,key)),runs=len(s),n=s.n.sum(),
                                        **s[METRICS+['delta']].mean().to_dict()))
    save('paths',rows)
    save('balance',balance)
    save('runs',runs)
    save('splits',splits)


def compare(a,b,keys,cols=METRICS):
    p,q,n=align(a,b,keys)
    out=dict(layers=n,left_eligible=len(a),right_eligible=len(b),left_n=len(p),
             right_n=len(q),runs=p.run.nunique(),mass=p.w.sum())
    if not n:
        return out
    diffs=[]
    for label,g in [('left_',p),('right_',q)]:
        m=means(g,cols)
        out.update({label+k:v for k,v in m.mean().items()})
        for k,v in zip(cols,np.average(g[cols],weights=g.w,axis=0)):
            out[label+'pooled_'+k]=v
        diffs.append(m.actual-m.fake)
        out[label+'delta']=diffs[-1].mean()
        out[label+'ess']=g.w.sum()**2/g.w.pow(2).sum()
    assert diffs[0].index.equals(diffs[1].index)
    d=diffs[0]-diffs[1]
    return dict(**out,diff=d.mean(),pooled_diff=(out['left_pooled_actual']-out['left_pooled_fake'])-
                (out['right_pooled_actual']-out['right_pooled_fake']),positive=(d>1e-10).sum(),
                negative=(d < -1e-10).sum(),tie=(d.abs()<=1e-10).sum())


def contrasts(df):
    d=df[(df.pool=='global')&(df.eligible==1)].copy()
    d['bin']=d.length//40
    outcomes, within, across=[],[],[]
    for target in ('reverse','any'):
        for h in (0,1):
            g=score(d,target+str(h))
            assert g.groups.gt(0).all()
            tag=dict(target=target,history=h)
            for kind in ['all',*TYPES]:
                r=g if kind=='all' else g[g.exposure==kind]
                by=dict(paths(r))
                for key,s in by.items():
                    if kind!='all':
                        outcomes.append(dict(**tag,exposure=kind,path=key,**summary(s)))
                    if key in ('all','in','from_mid'):
                        continue
                    keys=['run','x','stage','slots','exposure']
                    for limit in ['base','authors','levels','bin']:
                        if limit!='base':
                            keys.append(limit)
                        within.append(dict(**tag,exposure=kind,right=key,limit=limit,
                                           **compare(by['in'],s,keys)))
            for path,p in paths(g[(g.x!=4)&(g.slots>=2)]):
                if path in ('all','from_mid'):
                    continue
                for scope,s in [('2_6',p[p.x.isin([2,6])]),('nonmid',p)]:
                    for left,right in [('two_sides','opposite'),('two_sides','milder'),('opposite','milder')]:
                        pair=compare(s[s.exposure==left],s[s.exposure==right],
                                     ['run','x','stage','slots','authors'])
                        across.append(dict(**tag,path=path,scope=scope,left=left,right=right,**pair))
    save('exposure',outcomes)
    save('within',within)
    save('across',across)


def verify():
    """Check released totals from disjoint bins, legacy tables and run rates."""
    load=lambda n: pd.read_csv(T/f'bg_{n}.csv')
    paths,runs=load('paths'),load('runs')
    ref=pd.read_csv(R7/'tables/sem_sample.csv')
    old=paths[(paths.cohort=='old')&(paths.pool=='global')]
    for row in ref[ref.scope.isin(['total','path'])&ref.target.isin(['reverse','any'])].itertuples():
        g=old[(old.path==row.key)&(old.target==row.target)&(old.history==row.history)]
        assert len(g)==1
        for k in ['n','runs','groups','hits','actual','fake','delta','pooled_delta','relaxed','positive','negative','tie']:
            assert abs(g.iloc[0][k]-getattr(row,k))<1e-9
    for _,g in paths.groupby(['pool','path','target','history']):
        if len(g)==1:
            assert g.pool.iloc[0]=='unique'
            continue
        for col in ['n','hits','groups','selected','relaxed','retained_hits','lost_hits']:
            v=g.set_index('cohort')[col]
            assert v.old+v.increment==v.union
    assert (paths.n<=paths.selected).all() and (paths.groups<=20*paths.n).all()
    assert paths.delta.isna().equals(paths.n.eq(0))
    census=load('sampling')
    assert census.change.sum()+census.stay.sum()==650484
    assert census.unpaired.sum()==1692
    design=paths[(paths.cohort=='design')&(paths.pool=='global')]
    allrows=design[(design.path=='all')&(design.target=='any')].iloc[0]
    covered=census[census.supported==1]
    assert allrows.n==covered.change.sum()+covered.old.sum()+covered.draw.sum()
    assert allrows.mass==covered.change.sum()+covered.stay.sum()
    assert len(load('inputs').drop_duplicates(AXES))==48
    for r in design[design.n>0].itertuples():
        d=runs[(runs.target==r.target)&(runs.history==r.history)&(runs.path==r.path)]
        assert len(d)==r.runs and d.n.sum()==r.n and d.hits.sum()==r.hits
        assert not d.duplicated(AXES).any()
        for col in METRICS+['delta']:
            assert abs(d[col].mean()-getattr(r,col))<1e-9
            assert abs(np.average(d[col],weights=d.mass)-getattr(r,'pooled_'+col))<1e-9
    for name in ['within','across']:
        g=load(name)
        assert g['diff'].isna().equals(g.layers.eq(0))
        d=g[g.layers>0]
        assert np.allclose(d.left_actual-d.left_fake-d.right_actual+d.right_fake,d['diff'])
        assert (d.positive+d.negative+d.tie==d.runs).all()
        if name=='within':
            assert (d.mass<=d.left_n+1e-9).all()
    for r in load('exposure').itertuples():
        if r.n:
            assert abs(r.actual-r.fake-r.delta)<1e-9


if __name__=='__main__':
    assert __debug__
    if len(sys.argv)>1:
        data=read(Path(sys.argv[1]))
        main_tables(data)
        contrasts(data)
    verify()
