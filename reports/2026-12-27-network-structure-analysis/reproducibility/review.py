"""Public replication; --root additionally checks Piao author counts. No model calls."""
import argparse
import numpy as np
import pandas as pd
from pathlib import Path
from flow import T,OLD,KEY,metrics,m,save
E=OLD.parent/'2026-12-10-phase1-round2/evidence'
def read(n):
    return pd.read_csv(T/(n+'.csv'))

def close(a,b):
    np.testing.assert_allclose(a,b,atol=1e-9,rtol=1e-8,equal_nan=True)

def bridge(n1,n2,d1,d2):
    return (n2-n1)*(d1+d2)/2,(d2-d1)*(n1+n2)/2

def stats(x):
    y=x.dropna()
    return dict(n=len(y),avg=y.mean(),median=y.median(),minimum=y.min(),maximum=y.max(),
                up=sum(y>1e-9),down=sum(y< -1e-9))

def arms(t,keys=KEY,first='B1',last='B2'):
    def arm(b):
        return t[t.network==b].set_index(keys,verify_integrity=True).sort_index()
    l,r=arm(first),arm(last)
    assert len(l)>0 and l.index.equals(r.index)
    return l,r

def pair(t,cols,keys=KEY,first='B1',last='B2'):
    l,r=arms(t,keys,first,last)
    return (r[cols]-l[cols]).reset_index()

def piao(root):
    f=pd.read_csv(E/'piao_fig1_trajectory.csv')
    q=pd.read_csv(E/'piao_s14_vector_digitized.csv')
    bins=f[[f'state_{i}_count' for i in range(-2,3)]].to_numpy()
    if root:
        table=pd.read_csv(m.pins(root/'2026-12-10/phase1-results-analysis/literature/piao_fig1_source.csv',
                                '01f2448030eb3cdd88c0a5a4ee3a2931211ce191ef0136ec153e3b6dd4031e0d'))
        orig=table.pivot(index=['topic','epoch'],columns='state',values='count')
        assert len(orig)==len(f)==123
        close(orig.reindex(f.set_index(['topic','epoch']).index).values,bins)
    a=metrics(bins)
    b=metrics(q[['p_k_minus_2','p_k_minus_1','p_k_0','p_k_plus_1','p_k_plus_2']].values)
    close(a[['mean','var','ext','entropy','end']],f[['mean','variance','extremity','normalized_entropy','endpoint_share']])
    close(b[['mean','var','ext','entropy','end']],q[['mean_x','population_var_x','mean_abs_x','normalized_shannon_h','endpoint_total_p']])
    return pd.concat([a.assign(series=f.topic,time=f.epoch,source='Fig1'),
                      b.assign(series=q.condition,time=q.figure_time,source='S14')],ignore_index=True)

def assemble():
    z=read('flow_round')
    z['cell_id']='SIS-A'+z.A.astype(str)+'-'+z.network
    keys=['model','topic_key','matched_seed','cell_id','horizon','sweep']
    def joined(d,s,cols):
        return d.merge(s[keys+cols],on=keys,how='left',validate='1:1')
    z=joined(z,pd.read_csv(OLD/'tables/group_round.csv'),['total','excess','equal'])
    assert len(z)==6618
    close(z.variance,z.total)
    for c in ['excess','equal']:
        close(z[c+'_x'],z[c+'_y'])
        z[c]=z[c+'_x']
    z=joined(z,read('comm_round'),['within','between','ratio','between_excess','between_adj','cross_slots','community_side_adj','identity_side_adj'])
    z=joined(z,read('minor_round'),['gap','low','high'])
    social=z.network!='B0'
    for c in ['gap','low','high']:
        close(z.loc[social,c+'_x'],z.loc[social,c+'_y'])
        z[c]=z[c+'_x']
    close(z.variance[social],(z.within+z.between)[social])
    assert len(z[social])==4412
    return z

def endpoint(z):
    e=z[z.sweep==z.horizon].copy()
    a=read('flow_run')
    o=pd.read_csv(OLD/'tables/micro_run.csv')
    a['opp_share']=a.opp_slots/a.slots
    a['same_share']=a.same_side/a.slots
    a['dissent_rate']=a.dissent/a.one
    a['cross_share']=a.cross_comm/a.slots
    a['variance_per_move']=a.dv/a.move
    k=KEY+['network']
    c=read('flow_contacts').groupby(k).mean(numeric_only=True).reset_index()
    s=e.drop(columns=['gap_x','gap_y']).merge(a,on=k,validate='1:1').merge(c,on=k,validate='1:1').merge(
        o[k+['ever','twice','path','moves','first_rmst_round','net','rate','variance']],on=k,validate='1:1',suffixes=('','_old'))
    assert len(s)==92
    close(s.rate,s.rate_old)
    close(s.variance,s.variance_old)
    close(s.move,s.moves)
    close(s.dv+4,s.variance)
    ph=read('flow_phase')
    sums=['dv','dext','gap','dmean','dend','move','one','slots','cross_comm']
    for n in ['phase','sweep']:
        close(read('flow_'+n).groupby(k)[sums].sum(),a.set_index(k).sort_index()[sums])
    path=read('flow_path')
    for _,g in path.groupby('axis'):
        close(g.groupby(k)[sums[:-1]].sum(),a.set_index(k).sort_index()[sums[:-1]])
    close(read('flow_sweep').sort_values(k+['sweep']).cross_comm,
          z[(z.network!='B0')&(z.sweep>0)].sort_values(k+['sweep']).cross_slots)
    close(z[(z.network!='B0')&(z.sweep>0)].sort_values(k+['sweep']).variance.values.reshape(-1),
          4+read('flow_sweep').sort_values(k+['sweep']).groupby(k).dv.cumsum().values)
    old=pd.read_csv(E/'network_pair_endpoint_summary.csv')
    for row in old[(old.metric=='excess_degree')&(old.layer=='private_state')&(old.panel=='D')].itertuples():
        b=s[(s.common==1)&(s.topic_key==row.topic_key)&(s.model==row.model)]
        close(pair(b,['degree_excess']).degree_excess.mean(),row.mean_delta)
    keep=['position','variance','extremity','entropy_nat','msd','offset_sq','end','gap_x','smaller','larger',
          'equal','excess','degree_excess','within','between','between_adj','ratio','community_side_adj',
          'identity_side_adj','ever','path','net','twice','first_rmst_round','rate','feed_rate','dissent_rate',
          'given_feed','given_dissent','step_given_change','approach','farther','opp_share','same_share',
          'cross_share','move','variance_per_move','author_edge','post_edge','bin_edge','author_non','post_non','bin_non']
    p=pair(s,keep).rename(columns={'gap_x':'side_gap'})
    l,r=arms(s)
    cn,cd=bridge(l.move,r.move,l.variance_per_move,r.variance_per_move)
    p['count_term'],p['unit_term']=cn.values,cd.values
    close(p.variance,p.count_term+p.unit_term)
    close(p.variance,p.msd-p.offset_sq)
    close(p.variance,p.within+p.between)
    return p

def summaries(p):
    out=[]
    for name,t in [('common',p[p.common==1]),('primary',p[p.horizon==30]),
                    ('extended',p[(p.horizon==60)&(p.model=='Qwen')&(p.topic_key=='retirement')])]:
        assert len(t)==dict(common=24,primary=20,extended=6)[name]
        for c in p.columns.difference(KEY):
            row=dict(panel=name,metric=c,**stats(t[c]))
            if name=='primary':
                u=t.groupby('matched_seed')[c].mean().values
                draws=np.random.default_rng(20261227).choice(u,(10000,len(u))).mean(1)
                row['lo'],row['hi']=np.quantile(draws,[.025,.975])
            out.append(row)
    return pd.DataFrame(out)

def macro(z):
    cols=['mean','var','ext','entropy','end','gap','smaller','larger','mode','low','neutral','high']
    keys=KEY+['network']
    b=z[z.sweep==z.horizon].set_index(keys)[cols].sort_index()
    a=z[z.sweep==0].set_index(keys)[cols].sort_index()
    out=[(b-a).reset_index().assign(contrast='final-initial')]
    for l,r in [('B0','B1'),('B0','B2'),('B1','B2')]:
        out.append(pair(b.reset_index(),cols,KEY,l,r).assign(contrast=r+'-'+l,network=r))
    return pd.concat(out,ignore_index=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path)
    parser.add_argument('--build',action='store_true')
    arg=parser.parse_args()
    z=assemble()
    p=endpoint(z)
    for name,df in [('piao',piao(arg.root)),('macro',macro(z)),('paired',p),('summary',summaries(p))]:
        if arg.build:
            save(name,df)
        else:
            pd.testing.assert_frame_equal(read(name),df,check_dtype=False,atol=1e-9,rtol=1e-8)
    print('Verified 6618 boundaries, 46 network contrasts, 138 views, 163 published time points.')

if __name__=='__main__':
    main()
