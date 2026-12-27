"""Public verification. --build regenerates derived tables. --controlled accepts V evidence and audit outputs."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t

T=Path(__file__).resolve().parents[1]/'tables'
OLD=T.parents[1]
B=OLD/'2026-11-01-ica-rq3-communication-structure-v1/tables'
F=OLD/'2026-12-10-phase1-round2'
K=['model','topic_key','matched_seed','horizon','network']
R=K+['A']

def read(n): return pd.read_csv(T/(n+'.csv'))
def join(a,b,k,n):
    z=a.merge(b,on=k,validate='1:1',suffixes=('','_ref'))
    assert len(z)==n,(len(z),n)
    return z

def eq(a,b):
    np.testing.assert_allclose(a,b,atol=1e-10,rtol=0)

def save(x,n):
    if '--build' in sys.argv:
        x.to_csv(T/(n+'.csv'),index=False,float_format='%.12g',lineterminator='\n')
    else:
        pd.testing.assert_frame_equal(read(n),x.reset_index(drop=True),check_dtype=False,atol=1e-10,rtol=0)

def main():
    assert __debug__
    r=read('micro_run')
    assert len(r)==138 and r.events.sum()==3240000 and (r.events==r.horizon*500).all()
    assert len(r[r.common==1])==72 and r.groupby(K[:-1]).size().eq(6).all()
    eq(r.rate,r.moves/r.events)
    eq(r.moves_agent,r.ever+r.extra)
    for name in ['phase','sweep','exposure']:
        b=read('micro_'+name).groupby(R,as_index=False)[['moves','events','slots']].sum()
        z=join(r,b,R,138)
        for c in ['moves','events','slots']: eq(z[c],z[c+'_ref'])
    a=pd.read_csv(F/'reason_matched_run_rates.csv')
    a['network']=a.cell_id.str[-2:]
    a['A']=a.cell_id.str[5].astype(int)
    z=join(r,a.query('stance_changed==1'),R,72)
    eq(z.moves,z.events_ref)
    a=read('group_round').query('sweep==horizon').copy()
    a['network']=a.cell_id.str[-2:]
    a['A']=a.cell_id.str[5].astype(int)
    z=join(r,a,R,138)
    eq(z.variance,z.total)
    eq(z.total,z.within+z.between)
    slots=read('group_round').groupby(['model','topic_key','matched_seed','horizon','cell_id'],as_index=False)[['same_slots','other_slots']].sum()
    slots['network']=slots.cell_id.str[-2:]
    slots['A']=slots.cell_id.str[5].astype(int)
    z=join(r,slots,R,138)
    eq(z.slots,z.same_slots_ref+z.other_slots)
    eq(z.same_slots,z.same_slots_ref)
    panel=r.loc[r.common==1].copy()
    panel['cell_id']='SIS-A'+panel.A.astype(str)+'-'+panel.network
    b=pd.read_csv(F/'evidence/common_panel_endpoint.csv').query("metric=='variance'")
    for name in ['Qwen','Gemma']:
        z=join(panel[panel.model==name],b,['topic_key','matched_seed','cell_id'],36)
        eq(z.variance,z[name.lower()+'_R60'])
    fields='events moves rate variance ever extra first_rmst_round first_rmst_act20 step_given_change path net reversals_agent dissent opposite distance age dose slot_in empty familiar repeated'.split()
    x=join(r[r.A==0],r[r.A==1],K,69)
    d=x[K+['common']].copy()
    for c in fields:
        d[c+'_0']=x[c]
        d[c+'_1']=x[c+'_ref']
        d[c+'_diff']=x[c+'_ref']-x[c]
    d['pp']=100*d.rate_diff
    d['relative_percent']=d.pp/d.rate_0
    save(d,'paired')
    b=read('micro_variance_bridge')
    z=join(d,b,K,69)
    eq(z.variance_diff,z['total'])
    eq(z.total,z.count_component+z.per_move_component)
    a=read('micro_variance_path').groupby(R,as_index=False)[['net','events','moves']].sum()
    z=join(r,a,R,138)
    eq(z.moves,z.moves_ref)
    eq(z.events,z.events_ref)
    eq(z.variance,4+z.net_ref)
    q=pd.read_csv(B/'B3_identity_effects_by_seed.csv.gz').rename(columns={'network_condition':'network'})
    z=join(d.query("model=='Qwen'"),q,K[1:],51)
    for i in '01':
        eq(z['rate_'+i],z['change_event_rate_a'+i])
        eq(z['variance_'+i],z['variance_a'+i])
    ids=K[:-1]+['common']
    rows=[]
    for (a,b) in [('B1','B0'),('B2','B0'),('B2','B1')]:
        z=join(d[d.network==a],d[d.network==b],ids,23)
        row=z[ids].copy()
        row['network']=a if b=='B0' else 'B2_minus_B1'
        for c in ['rate','variance','ever','step_given_change']:
            row[c+'_did']=z[c+'_diff']-z[c+'_diff_ref']
        rows.append(row)
    inter=pd.concat(rows,ignore_index=True)
    save(inter,'interactions')
    b=pd.read_csv(B/'B3_identity_network_interactions.csv.gz').rename(columns={'network_condition':'network'})
    z=join(inter.query("model=='Qwen'"),b,K[1:],51)
    eq(z.rate_did,z.change_event_rate_did)
    eq(z.variance_did,z.variance_did_ref)

    a=read('micro_selectivity')
    eq(a.did,a.delta_in-a.delta_out)
    dec=read('micro_decomposition')
    eq(dec.raw,dec.response+dec.composition+dec.residual)
    h=a.query("metric=='toward' and spec=='profile'")
    results=[]
    for label,dat,col in [('change',d,'rate_diff'),('variance',d,'variance_diff'),('network',inter,'rate_did'),('relative_approach',h,'did')]:
        for subset,mask in [('common',dat.common==1),('retirement30',dat.horizon==30),
                    ('retirement60_all',(dat.topic_key=='retirement')&(dat.model=='Qwen')&(dat.horizon==60))]:
            for (model,network),g in dat[mask].groupby(['model','network']):
                v=g[col].dropna()
                w=t.ppf(.975,9)*v.sem() if len(v)==10 else np.nan
                results.append(dict(metric=label,sample=subset,model=model,network=network,n=len(v),
                            mean=v.mean(),lo=v.min(),hi=v.max(),positive=sum(v>1e-10),negative=sum(v< -1e-10),
                            t_low=v.mean()-w,t_high=v.mean()+w))
    save(pd.DataFrame(results),'panel_summary')
    if '--controlled' in sys.argv:
        root,work=map(Path,sys.argv[-2:])
        labels=pd.concat([pd.read_csv(work/(m+'.csv')) for m in ['Qwen','Gemma']],ignore_index=True)
        save(labels,'text_audit')
        raw=pd.read_csv(root/'2026-11-01/ica-rq2-rq3-v1/analysis-v1/tables/B3_source_conditional_updating.csv.gz',
            usecols=['topic_key','matched_seed','horizon','cell_id','source_group_mix','n_events','n_changed'])
        raw['network']=raw.cell_id.str[-2:]
        raw['A']=raw.cell_id.str[5].astype(int)
        raw['source']=raw.source_group_mix.map(dict(mixed_groups='both',same_group_only='in',other_group_only='out',no_feed='empty'))
        assert raw.source.notna().all()
        cols=R[1:]+['source']
        one=raw.groupby(cols)[['n_events','n_changed']].sum()
        two=read('micro_exposure').query("model=='Qwen'").groupby(cols)[['events','moves']].sum()
        assert one.index.equals(two.index)
        eq(one.values,two.values)
        print('ICA source cells:',len(one))
    labels=read('text_audit')
    labels['network']=labels.cell_id.str[-2:]
    labels['A']=labels.cell_id.str[5].astype(int)
    z=join(r,labels,R,138)
    eq(z.events,z.events_ref)
    eq(z.slots,z.slots_ref)
    assert z[['missing_before','missing_after','missing_posts']].sum().sum()==0
    assert z[z.A==0][['before_label','after_label','feed_label']].sum().sum()==0
    c=d.query("common==1 and network!='B0'")
    sel=h[h.common==1]
    assert (c.pp<0).sum()==21 and (c.groupby(['model','topic_key','network']).pp.mean()<0).sum()==12
    assert (sel.did>0).sum()==24 and (sel.delta_out<0).sum()==24 and (sel.delta_in<0).sum()==18
    assert abs(sel.did.mean()-.021410)<.000001
    assert (c.first_rmst_round_diff>0).sum()==22
    loc=read('group_paired').query("sweep==60 and paired_D==1 and contrast in ['A1-A0:B1','A1-A0:B2']")
    assert len(loc)==24 and (loc.local_equal>0).sum()==22 and (loc.local_adjusted>0).sum()==21
    assert read('sem_composition').iloc[0][['same','other','both','unknown']].tolist()==[24,11,4,0]
    print('138 views verified; 72 reason joins, 51 ICA pairs + 51 contrasts, 69 cue pairs')
    print('common social: negative rate',sum(c.pp<0),'positive relative approach',sum(sel.did>0))
    print('mean pp: in, out, difference',sel[['delta_in','delta_out','did']].mean().values*100)

if __name__=='__main__':
    main()
