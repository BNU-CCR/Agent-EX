"""Exact opportunity matching. No post-update variable enters weighting."""
import itertools,sys
import numpy as np
import pandas as pd
from pathlib import Path
from exposure import K,STATS,COV,PATHS,feasible,match,save,decompose
BASE=K+['x','stage','slots','sources']
EXTRA=dict(ten='window',stable='stable',dist='d_bin',room='r_bin',pattern='pattern',age='a_bin',
           signed='s12',distance='abs12',signed_bin='sb',distance_bin='ab')
CUTS=['base','no4','two','split','mixed',*EXTRA]
LABEL=['panel','starts','spec','arms']
COV=COV+['mid','mixed_author','ten']
COLS=STATS+COV+['cell','w2']
def prepare(d):
    assert d.path.isin(PATHS).all()
    d['n']=1
    for p in PATHS:d[p]=1*(d.path==p)
    d['move']=1-d.stay
    d['cross']=d.cross_in+d.cross_out+d.cross_equal
    d['G']=d.D.clip(lower=0)
    d['E']=(-d.D).clip(lower=0)
    d['G_in']=d.G*d['in']
    d['s12']=(12*d.signed).round().astype(int)
    d['abs12']=d.s12.abs()
    d['sb']=d.s12//6
    d['ab']=d.abs12//6
    d['window']=(d.ten-1)//10
    d['d_bin']=(4*d.dist).astype(int)
    d['r_bin']=np.rint(d.room*250000).astype(int)//500
    d['a_bin']=np.searchsorted([500,1500],d.age,side='right')
    return d

def subset(d,starts,arms,spec):
    mask=d.x.isin(list(map(int,starts))) & d.kind.isin(list(arms)) & d.slots.ge(2)
    if spec=='two':mask &= d.slots.eq(2)
    if spec in ['no4','split','mixed']:mask &= d.mid.eq(0)
    if spec in ['split','mixed']:mask &= d.kind.ne('T') | d.mixed_author.eq(int(spec=='mixed'))
    return d.loc[mask].copy()

def pool(d,keys,arms):
    v=match(d,keys,arms)
    v['cell']=(~v.duplicated(keys+['kind'])).astype(int)
    b=v.groupby(keys+['kind'],sort=False).w.sum().unstack(fill_value=0).reindex(columns=list(arms),fill_value=0)
    assert (v.w.between(0,1)).all() and (b.max(axis=1)-b.min(axis=1)).abs().max()<1e-8
    return v

def rates(t):
    z=t.copy()
    for k in ['move',*PATHS,'cross','toward','closer','D','G','E','step']:
        if k in z:
            z[k+'_k']=1000*z[k]/z.n.where(z.n>0)
            if k not in ('stay','move'):z[k+'_cond']=z[k]/z.move.where(z.move>0)
    z['G_share']=z.G_in/z.G.where(z.G>0)
    np.testing.assert_allclose(z.in_k.fillna(0),(z.in_cond*z.move_k).fillna(0),atol=1e-9)
    return z

def groups(v,mode,detail):
    w={'raw':1.,'overlap':(v.w>0)*1.,'std':v.w}[mode]
    z=v[STATS+COV].mul(w,axis=0)
    z['cell']=v.cell if mode=='raw' else v.cell*(v.w>0)
    z['w2']=w**2
    z.index=v.index
    def build(keys,axis):
        y=z.groupby([v.kind]+[v[k].rename('by_'+k) for k in keys],sort=False).sum().reset_index()
        keys=['by_'+k for k in keys]
        y['level']=axis
        y['group']=y[keys].astype(str).agg('|'.join,axis=1) if keys else 'all'
        return y.drop(columns=keys)
    a=[build([],'all'),build(K,'run')]
    if detail:
        for k in ['x','stage','matched_seed','A','network']:a.append(build([k],k))
        a.append(build(['model','topic_key'],'model_topic'))
    t=pd.concat(a,ignore_index=True)
    t['mode']=mode
    t['ess']=t.n**2/t.w2.where(t.w2>0)
    t[COV]=t[COV].div(t.n.where(t.n>0),axis=0)
    return t

def contrasts(z):
    pieces=[]
    for l,r in itertools.combinations('TOM',2):
        keys=LABEL+['mode','level','group']
        a=z[z.kind==l].set_index(keys)
        b=z[z.kind==r].set_index(keys)
        ix=a.index.intersection(b.index,sort=False)
        a,b=a.loc[ix],b.loc[ix]
        d=a[['move_k','in_k','in_cond','D_k','D_cond','cross_k','to_mid_k','out_k','step_cond','G_share']]-b[['move_k','in_k','in_cond','D_k','D_cond','cross_k','to_mid_k','out_k','step_cond','G_share']]
        d['opportunity']=d.move_k*(a.in_cond+b.in_cond)/2
        d['destination']=d.in_cond*(a.move_k+b.move_k)/2
        known=d.opportunity.notna()
        np.testing.assert_allclose((d.opportunity+d.destination)[known],d.in_k[known],atol=1e-8)
        d['left_n']=a.n
        d['right_n']=b.n
        d['pair']=l+r
        pieces.append(d.reset_index())
    return pd.concat(pieces,ignore_index=True)

def signs(d):
    k=LABEL+['pair','mode']
    m=d[d.level=='run'].melt(id_vars=k,value_vars=['in_k','in_cond','move_k','D_k','cross_k','to_mid_k','out_k','opportunity','destination'],var_name='metric')
    m['pos']=m.value>1e-9
    m['neg']=m.value< -1e-9
    m['tie']=m.value.abs()<=1e-9
    return m.groupby(k+['metric'],as_index=False).agg(valid=('value','count'),positive=('pos','sum'),negative=('neg','sum'),ties=('tie','sum'),mean=('value','mean'),minimum=('value','min'),maximum=('value','max'))

def ranges(v):
    f=feasible()
    f['s12']=(f.signed*12).round().astype(int)
    keys=['x','slots','kind','s12']
    def describe(d):
        return d.groupby(keys).agg(n=('signed','size'),signed=('signed','mean'),distance=('distance','mean'),mean_dist=('mean_dist','mean'),sd=('sd','mean'))
    z=describe(f).join(describe(v),rsuffix='_obs',how='outer')
    assert z.n.notna().all()
    z['n_obs']=z.n_obs.fillna(0)
    assert z.n_obs.sum()==len(v)
    assert not set(map(tuple,f.loc[f.kind=='O',['x','distance']].values)) & set(map(tuple,f.loc[f.kind=='M',['x','distance']].values))
    save('ranges',z.reset_index())

def run(cache):
    z=prepare(pd.concat([pd.read_csv(f) for f in sorted(cache.glob('counts*.csv.gz'))],ignore_index=True))
    main=z[z.horizon==60]
    assert len(main)==188265 and len(z[K+['horizon']].drop_duplicates())==88
    assert not main[(main.x.isin([3,5]))&((main.kind=='M')|(main['in']>0))].shape[0]
    assert main[main.x==4].kind.eq('T').all()
    ranges(main)
    c=main.groupby(['kind','x','slots','sources','mid','mixed_author'])[STATS].sum().reset_index()
    save('margin',rates(c))
    rows=[]
    for panel,d in [('common',main),('ret10',z[z.horizon==30]),('ret8',z[(z.horizon==30)&(z.matched_seed>20261202)])]:
        for starts in ['26','17','1267','35']:
            for arms in (['TO'] if starts=='35' else ['TO','TM','OM','TOM']):
                for spec in (CUTS if starts=='26' and panel=='common' else ['base']):
                    if spec in ['signed','distance','signed_bin','distance_bin'] and arms not in ('TO','TM'):continue
                    if 'T' not in arms and spec in ['split','no4','mixed']:continue
                    keys=BASE+([EXTRA[spec]] if spec in EXTRA else [])
                    v=pool(subset(d,starts,arms,spec),keys,arms)
                    for mode in ['raw','overlap','std']:
                        t=groups(v,mode,spec=='base' and panel=='common')
                        t[LABEL]=[panel,starts,spec,arms]
                        rows.append(t)
    a=rates(pd.concat(rows,ignore_index=True))
    t=a[(a['mode']=='std')&(a.level=='all')]
    assert (t.groupby(LABEL).n.std().fillna(0)<1e-8).all()
    for col in BASE[5:]:
        assert (t.groupby(LABEL)[col].std().fillna(0)<1e-8).all()
    d=contrasts(a)
    bal=LABEL+['level','group','mode','kind','cell','n','ess']+COV
    a=a.drop(columns=COV+['w2'])
    save('balance',pd.concat(rows,ignore_index=True).loc[lambda u:u.level=='all',bal])
    save('rates',a[a.level!='run'])
    save('difference',d[d.level!='run'])
    save('run_diff',d[d.level=='run'])
    save('sign',signs(d))
    for mode in ['raw','overlap','std']:
        save('run_'+mode,a[(a.level=='run')&(a['mode']==mode)])
    print('matching validated:',len(a),len(d))

if __name__=='__main__':
    assert __debug__
    run(Path(sys.argv[1]))
