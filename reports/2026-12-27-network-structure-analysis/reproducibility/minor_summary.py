"""Rebuild run diagnostics and paired contrasts from public counts."""
from pathlib import Path
import argparse

import numpy as np
import pandas as pd

K=['model','topic_key','matched_seed','horizon','cell_id']
DEFAULT=Path(__file__).resolve().parents[1]/'tables'


def pair(df):
    q=df.rename(columns={'cell_id':'identity'}).copy()
    q['network']=q.identity.str[-2:]
    q.identity=q.identity.str[-5:-3]
    q=q.set_index(K[:-1]+['identity','network'])
    if q.index.has_duplicates or set(q.index.get_level_values(-1))!={'B1','B2'}:
        raise ValueError('invalid pairs')
    a,b=[q.xs(k,level='network').sort_index() for k in ['B1','B2']]
    if not a.index.equals(b.index):
        raise ValueError('unpaired network')
    return (b-a).reset_index()


def build(folder):
    def read(name):
        return pd.read_csv(folder/f'minor_{name}.csv')
    f=read('flows').set_index(K).sort_index()
    s=read('support')
    l=read('local').groupby(K).sum()
    r=read('round')
    m=read('match')
    end=r[r.horizon==r.sweep].set_index(K).sort_index()
    pd.testing.assert_index_equal(f.index,end.index)
    size=s.groupby(K+['context','rule','min_n']).n.sum()
    np.testing.assert_array_equal(size.to_numpy(),np.repeat(f.risk.to_numpy(),18))
    np.testing.assert_array_equal(f.risk,l.n)
    np.testing.assert_array_equal(f.censored,np.rint(end.minority*500))
    np.testing.assert_array_equal(f.episodes,f.side_exits+f.relabels+f.censored)
    assert len(f)==92 and len(s)==8280 and len(m)==1380 and len(r)==4412
    z=end[['low','neutral','high','dominant','minority','gap']].copy()
    z['change']=f.changes/f.n
    z['cross']=f.cross/f.n
    z['in_count']=f.into_minor
    z['out_count']=f.out_minor
    z['in_rate']=f.into_minor/f.nonminor_risk
    z['out_rate']=f.out_minor/f.risk
    z['person_share']=f.person_rounds/f.n
    z['mean_observed_duration']=f.person_rounds/f.episodes
    z['clear_frac']=l.clear/f.risk
    for side in ['low','high']:
        for k in ['enter','leave','net','return']:
            z[side+'_'+k]=f[side+'_'+k]
        z[side+'_continuous']=f[side+'_continuous']/214
        z[side+'_init']=end[side+'_original']/214
        z[side+'_from_mid']=f[side+'_from_mid']/f.mid
    for i in range(1,8):
        b='bin'+str(i)
        z[b+'_init']=end[b+'_original']/(70 if i in (2,6) else 72)
    for c in sorted(s.context.unique()):
        for k in ['support','oppose','seen','empty']:
            z[c+'_'+k]=l[c+'_'+k]/f.risk
        b=s[(s.context==c)&(s.min_n==1)&(s.rule=='strict')].groupby(K).sum(numeric_only=True)
        if c=='slots':
            z['next_rate']=b.next_same/b.next_n
            z['keep_3']=b.continuous_3_same/b.continuous_3_n
            z['round_3']=b.round3_same/b.round3_n
        for label in ['support','oppose']:
            v=s[(s.context==c)&(s.min_n==1)&(s.rule=='strict')&(s.status==label)].set_index(K)
            np.testing.assert_array_equal(v.n.sort_index(),l[c+'_'+label])
            z[c+'_'+label+'_next']=v.next_same/v.next_n
        u=m[(m.context==c)&(m.design=='controlled')].set_index(K)
        z[c+'_adjusted_next']=u.diff_next_same
    for c in ['slots','authors']:
        for rule in ['relative','strict']:
            for k in [1,2,3]:
                v=s[(s.context==c)&(s.min_n==k)&(s.rule==rule)].set_index(K+['status'])
                z[f'{c}_{rule}_{k}']=v.xs('support',level='status').n/(f.risk-v.xs('empty',level='status').n)
    for name,df in [('run',z.reset_index()),('pair',pair(z.reset_index()))]:
        df.to_csv(folder/f'minor_{name}.csv',index=False,lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,default=DEFAULT)
    build(p.parse_args().out)
