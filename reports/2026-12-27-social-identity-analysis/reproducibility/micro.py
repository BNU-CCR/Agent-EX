"""Replay accepted six-cell numeric views; write only run aggregates outside private scratch."""
import hashlib
import json
import sys
from pathlib import Path
from collections import defaultdict
import numpy as np
import pandas as pd

KEY=['model','topic_key','matched_seed','horizon','network']
NA=np.nan

def survival(time,event,limit):
    risk=np.bincount(time,minlength=limit+1)[::-1].cumsum()[::-1][1:limit+1]
    d=np.bincount(time,weights=event,minlength=limit+1)[1:limit+1]
    return np.cumprod(1-d/np.where(risk,risk,NA))

def effects(x,y,t):
    delta=abs(x-t)-abs(y-t)
    return pd.DataFrame(dict(toward=(delta>0)*1,away=(delta<0)*1,hit=((x!=t)&(y==t))*1,gain=delta))

def split(u,v,keys):
    def pivot(w,s):
        return w.groupby(keys).move.agg(['size','mean']).rename(columns={'size':'n'+s,'mean':'r'+s})
    a=pivot(u,'0').join(pivot(v,'1'),how='inner')
    p,q=a.n0/len(u),a.n1/len(v)
    r,s=a.r0,a.r1
    mix=((q-p)*(s+r)/2).sum()
    resp=((q+p)*(s-r)/2).sum()
    gap=v.move.mean()-u.move.mean()
    rest=(v.move.sum()-sum(a.r1*a.n1))/len(v)-(u.move.sum()-sum(a.r0*a.n0))/len(u)
    assert abs(mix+resp+rest-gap)<1e-10
    norm=lambda w:np.average(s-r,weights=w) if len(w) else NA
    return dict(raw=gap,n0=len(u),n1=len(v),keep0=a.n0.sum(),keep1=a.n1.sum(),
                strata=len(a),coverage0=p.sum(),coverage1=q.sum(),composition=mix,response=resp,
                residual=rest,standardized_delta=norm(p+q),weight0=norm(p),weight1=norm(q),
                overlap=norm(np.minimum(p,q)))

def four(u,v,keys,metric):
    cells={str(i)+'_'+s:w[w.source==s] for i,w in enumerate([u,v]) for s in ['in','out']}
    data={k:len(b) for k,b in cells.items()}
    stats={k:b.groupby(keys)[metric].agg(['size','mean']) for k,b in cells.items()}
    a=pd.concat(stats,axis=1,join='inner')
    counts=a.xs('size',level=1,axis=1)
    w=counts.min(axis=1)
    rr=a.xs('mean',level=1,axis=1)
    rates={k:np.average(rr[k],weights=w) if len(a) else NA for k in cells}
    pooled=counts.sum(axis=1)
    def did(z):
        return z['1_in']-z['1_out']-z['0_in']+z['0_out']
    return dict(strata=len(w),min_mass=w.sum(),**{'n'+k:v for k,v in data.items()},
                **{'kept'+k:v for k,v in counts.sum().items()},**{'rate'+k:v for k,v in rates.items()},
                delta_in=rates['1_in']-rates['0_in'],delta_out=rates['1_out']-rates['0_out'],
                contrast0=rates['0_in']-rates['0_out'],contrast1=rates['1_in']-rates['1_out'],
                did=did(rates),did_pooled=np.average(did(rr),weights=pooled) if len(a) else NA)

def pins(file,sha):
    with file.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest()==sha,file.name
    return file

def load(v):
    q=v/'2026-11-01/ica-rq2-rq3-v1'
    g=v/'2026-10-31/p1-gemma-replication-v1/gemma-public-results-20261107-v1'
    qr=json.loads(pins(q/'analysis-v1/tables/AGGREGATE_VERIFICATION.json','0f85aa0ba59671ef27b8d40c17eacb44e5bb54fee1602a20467bca5cc9fe8201').read_bytes())
    gr=json.loads(pins(g/'FILE_MANIFEST.json','fbcc61a419ff74cf6618ff96b58fff19a123da1cb52aca8f54fef6ecedcc91fd').read_bytes())['members']
    qm={(s['meta']['run_id'],int(s['meta']['horizon'])):s['signature']['inputs'] for s in qr['sources']}
    inv=pd.read_csv(pins(v/'2026-12-10/phase1-results-analysis/tables/run_inventory.csv','f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165'))
    inv['network']=inv.cell_id.str[-2:]
    assert len(inv)==138
    def read(t):
        gem=t.model=='Gemma'
        d=g/'numeric'/t.run_id if gem else q/'canonical'/t.topic_key/str(t.matched_seed)/t.cell_id/f'T{t.horizon}'
        def file(n):
            h=gr[(d/n).relative_to(g).as_posix()]['sha256'] if gem else qm[t.run_id,t.horizon][n]
            return pins(d/n,h)
        z=json.loads(file('initial.json').read_bytes())
        groups={k:a.lower() for k,a in z['memberships' if gem else 'groups'].items()}
        initial=z['initial_stances']
        assert set(groups)==set(initial) and sorted(pd.Series(groups).value_counts())==[250,250]
        e=pd.read_csv(file('events.csv.gz')).rename(columns={'from_stance':'x','to_stance':'y','before':'x','after':'y'})
        f=pd.read_csv(file('feed.csv.gz'))
        assert len(e)==t.horizon*500 and np.array_equal(e.ordinal,e.index)
        assert set(e.agent_id)<=groups.keys() and e.x.between(1,7).all() and e.y.between(1,7).all()
        if gem: assert (e.group.str.lower()==e.agent_id.map(groups)).all()
        assert (e.groupby('agent_id').y.shift().fillna(e.agent_id.map(initial))==e.x).all()
        return events(e,f,groups,initial,z.get('initial_public',initial)),groups,initial
    return inv,read

def account(x,y,initial):
    n=len(initial)
    d=y-x
    before=sum(initial)+d.cumsum()-d
    return ((y*y-x*x)*n-2*before*d-d*d)/(n*n)

def events(e,f,g,init,pub):
    n=len(e)
    e=e.copy()
    e['sweep']=e.ordinal//500+1
    e['phase']=(e.sweep-1)//10+1
    e['act']=e.groupby('agent_id').cumcount()+1
    x=e.x.to_numpy()
    y=e.y.to_numpy()
    e['dv']=account(x,y,list(init.values()))
    e['move']=(x!=y)*1
    e['step']=abs(x-y)
    e['cross']=((x-4)*(y-4)<0)*1
    e['flag']=e.reason_changed.astype(int)
    e['one']=1
    # Context immediately before each update: private mass on the recipient's bin.
    cur=np.bincount(list(init.values()),minlength=8)
    pop=np.empty(n,dtype=int)
    for i,(a,b) in enumerate(zip(x,y)):
        pop[i]=cur[a]
        cur[a]-=1
        cur[b]+=1
    e['stock_bin']=pop//100
    e['variance_end']=np.var(np.repeat(np.arange(8),cur))
    e['act_bin']=np.digitize(e.act,[3,10,30,60])
    e['slots']=0
    e['source']='empty'
    e['family']='empty'
    e['kind']='empty'
    for k in ('sources','same_n','dissent','opposite','repeat','familiar','age_bin','profile','pure','other','prior_bin'):
        e[k]=0
    for k in ('mean_distance','age','same_share','other_share','per_source_gain','source_toward','source_away','source_hit','target','dominant'):
        e[k]=NA

    e['initial_only']=0
    if len(f):
        f=f.sort_values(['ordinal','display_slot'])
        j=f.ordinal.to_numpy()
        a=f.source_agent_id
        b=f.receiver_agent_id
        o=f.publication_ordinal
        t=f.source_stance.to_numpy()
        assert (b.to_numpy()==e.agent_id.to_numpy()[j]).all() and (b!=a).all()
        assert set(a)<=g.keys() and (f.groupby('ordinal').cumcount()==f.display_slot).all()
        assert f.display_slot.max()<4 and f.source_stance.between(1,7).all()
        h=o.notna()
        p=o[h].astype(int)
        assert (p==o[h]).all() and (p>=0).all() and (p<f.ordinal[h]).all()
        assert (a[h].to_numpy()==e.agent_id.to_numpy()[p]).all() and e.published.to_numpy()[p].all()
        assert (y[p]==t[h]).all() and (a[~h].map(pub)==t[~h]).all()
        assert not f[['post_id','source_agent_id','source_stance','publication_ordinal']].drop_duplicates().post_id.duplicated().any()
        same=a.map(g)==b.map(g)
        f['same']=same*1
        f['opp']=((x[j]-4)*(t-4)<0)*1
        f['diff']=(x[j]!=t)*1
        f['mid']=((x[j]==4)|(t==4))*1
        f['dist']=abs(x[j]-t)
        f['age']=(j-o.fillna(-1))/500
        f['prior']=f.groupby(['receiver_agent_id','source_agent_id']).cumcount()-f.groupby(['ordinal','source_agent_id']).cumcount()
        f['gain']=f.dist-abs(y[j]-t)
        f['toward']=(f.gain>0)*1
        f['away']=(f.gain<0)*1
        f['hit']=((y[j]==t)&(x[j]!=t))*1
        f['initial']=o.isna()*1
        grp=f.groupby('ordinal')
        e.attrs['schedule']=hashlib.sha256(pd.util.hash_pandas_object(f[['ordinal','display_slot','source_agent_id','publication_ordinal']],index=False).values.tobytes()).hexdigest()
        eo=grp.initial.min()
        e.loc[eo.index,'initial_only']=eo
        z=grp.agg(slots=('same','size'),same_n=('same','sum'),other=('diff','sum'),opposite=('opp','max'),
                  mean_distance=('dist','mean'),age=('age','mean'),sources=('source_agent_id','nunique'),
                  targets=('source_stance','nunique'),target=('source_stance','mean'),mid=('mid','max'),prior=('prior','max'))
        z['source']=np.select([z.same_n==z.slots,z.same_n==0],['in','out'],'both')
        z['same_share']=z.same_n/z.slots
        z['other_share']=z.other/z.slots
        z['pure']=(z.targets==1)*1
        z['family']=np.where(z.pure==1,'pure','multiple')
        z['kind']=np.select([z.other==0,z.opposite==1,z.mid==1],['same','opposite','mid'],'same_side_diff')
        z['dissent']=(z.other>0)*1
        z['repeat']=(z.sources<z.slots)*1
        z['familiar']=(z.prior>0)*1
        z['prior_bin']=np.digitize(z.prior,[1,4])
        z['age_bin']=np.digitize(z.age,[1,3])
        z['profile']=pd.Series(8**(t-1),index=j).groupby(level=0).sum()
        counts=grp.source_stance.value_counts().unstack(fill_value=0)
        z['dominant']=counts.idxmax(axis=1).where(counts.max(axis=1)*2>z.slots)
        for k in set(z.columns)&set(e.columns):
            e.loc[z.index,k]=z[k]
        av=f.groupby(['ordinal','source_agent_id'])[['gain','toward','away','hit']].mean().groupby(level=0).mean()
        e.loc[av.index,['per_source_gain','source_toward','source_away','source_hit']]=av.to_numpy()
    ret=e.join(effects(x,y,e.target.to_numpy())).join(effects(x,y,e.dominant.to_numpy()).add_prefix('dom_'))
    ret.attrs.update(e.attrs)
    return ret

def twins(u,v,s,first):
    def take(b):
        z=b[(b.source==s)&(b.pure==1)&(b.dissent==1)]
        return z[(z.act==1)&(z.initial_only==1)] if first else z
    a,b=take(u),take(v)
    idx=a.index.intersection(b.index)
    idx=idx[(u.x[idx]==v.x[idx])&(u.profile[idx]==v.profile[idx])]
    ans=dict(n0=len(a),n1=len(b),retained=len(idx))
    for field in ('toward','move'):
        x,y=u[field][idx],v[field][idx]
        ans.update({field+'_0':x.mean(),field+'_1':y.mean(),field+'_delta':(y-x).mean(),
                    field+'_only0':int((x>y).sum()),field+'_only1':int((x<y).sum())})
    return ans

def avg(z):
    return np.mean(z) if len(z) else NA

def actors(e,init,h):
    ids=list(init)
    actor=e.groupby('agent_id')
    act=actor.size().reindex(ids,fill_value=0)
    moves=e[e.move==1].copy()
    changes=moves.groupby('agent_id')
    ct=changes.size().reindex(ids,fill_value=0)
    m=ct>0
    first=changes.first().reindex(ids)
    r=first.sweep.fillna(h).to_numpy(int)
    a=first.act.fillna(act).to_numpy(int)
    rs=survival(r,m,h)
    ac=survival(a,m,20)
    gaps=changes.act.diff().dropna()
    gaps_r=changes.sweep.diff().dropna()
    direction=np.sign(moves.y-moves.x)
    rev=(direction*direction.groupby(moves.agent_id).shift()<0).sum()
    net=(actor.y.last().reindex(ids).fillna(pd.Series(init))-pd.Series(init)).abs()
    alive=act>0
    local=pd.DataFrame(dict(activations=act,moves=ct,first_activation_or_censor=a,
                 first_sweep_or_censor=r,observed=m,net=net,path=actor.step.sum().reindex(ids,fill_value=0)))
    out=dict(activated=alive.sum(),active_low=act.min(),active_high=act.max(),moves_agent=ct.mean(),ever=m.mean(),
             never=1-m.mean(),twice=(ct>=2).mean(),extra=(ct-m.astype(int)).mean(),
             agent_rate=(ct/act.where(alive)).mean(),first_mean_observed=first.sweep.mean(),
             no_move_act10=ac[9],no_move_act20=ac[-1],no_move_r10=rs[9],
             first_rmst_round=1+sum(rs[:-1]),first_rmst_act20=1+sum(ac[:-1]),
             gaps=len(gaps),gap_act=gaps.mean(),gap_sweep=gaps_r.mean(),
             spell_act_with_edges=len(e)/(500+ct.sum()),reversals_agent=rev/500,
             return_initial=((net==0)&m).mean(),path=e.step.sum()/500,net=net.mean(),
             backtrack=(e.step.sum()-net.sum())/1000,step_given_change=moves.step.mean())
    assert len(gaps)==ct.sum()-m.sum() and np.isclose(rs[-1],1-m.mean())
    return out,local,rs,ac

def detail(e):
    return dict(events=len(e),moves=e.move.sum(),rate=e.move.mean(),stay=1-e.move.mean(),step=e.step.mean(),
        strict_cross=e.cross.mean(),reason_flag=e.flag.mean(),
        slots=e.slots.sum(),dose=e.slots.mean(),empty=(e.slots==0).mean(),dissent=e.dissent.mean(),
        opposite=e.opposite.mean(),distance=e.mean_distance.mean(),age=e.age.mean(),
        same_slots=e.same_n.sum(),other_stance_slots=e.other.sum(),
        repeated=e.loc[e.slots>0,'repeat'].mean(),familiar=e.loc[e.slots>0,'familiar'].mean(),
        slot_in=e.same_n.sum()/e.slots.sum() if e.slots.sum() else NA)

def collect(e,k,out,init,private):
    h=k['horizon']
    summary,local,rs,ac=actors(e,init,h)
    local.to_csv(private/('_'.join(map(str,k.values()))+'.csv'))
    out['run'].append(k|detail(e)|summary|dict(variance=e.variance_end.iat[0]))
    for label,sub in [('all',e),('shown',e[e.slots>0]),('dissent',e[e.dissent==1]),('cross_side',e[e.opposite==1]),('empty',e[e.slots==0])]:
        out['opportunity'].append(k|dict(context=label)|detail(sub))
    for dim in ['phase','sweep']:
        for j,b in e.groupby(dim):
            out[dim].append(k|{dim:j}|detail(b)| (dict(no_move_sweep=rs[j-1],no_move_act=ac[j-1] if j<=20 else NA) if dim=='sweep' else {}))
    assert abs(np.var(list(init.values()))+e.dv.sum()-e.variance_end.iloc[0])<1e-10
    for (s,j),b in e.groupby(['source','phase']):
        out['variance_path'].append(k|dict(source=s,phase=j,events=len(b),moves=b.move.sum(),
            decrease=(b.dv<0).sum(),increase=(b.dv>0).sum(),
            contraction=-b.dv.clip(upper=0).sum(),expansion=b.dv.clip(lower=0).sum(),net=b.dv.sum()))
    for (s,f,c),b in e.groupby(['source','family','kind']):
        z=b[b.dominant.notna()]
        valid=b[b.slots>0]
        out['exposure'].append(k|dict(source=s,family=f,kind=c)|detail(b)|
              {a:valid[a].mean() for a in ['toward','away','hit','gain','per_source_gain','source_toward','source_away','source_hit']}|
              dict(majority=len(z))|{a:z[a].mean() for a in ['dom_toward','dom_away','dom_hit','dom_gain']})
    for s in ['in','out','both']:
        b=e[e.source==s]
        for label,z in [('all',b),('pure_diff',b[(b.pure==1)&(b.dissent==1)]),('single_diff',b[(b.sources==1)&(b.pure==1)&(b.dissent==1)])]:
            out['source'].append(k|dict(source=s,context=label)|detail(z)|
                {a:z[a].mean() for a in ['toward','away','gain','hit']})

def compare(u,v,k,out):
    for name,keys in [('broad',['phase','x','slots','dissent','opposite']),
                ('profile',['phase','x','profile','sources','same_n']),
                ('history',['phase','x','profile','sources','same_n','prior_bin','age_bin','act_bin','stock_bin'])]:
        out['decomposition'].append(k|dict(spec=name)|split(u,v,keys))
    n0,n1=u.move.sum(),v.move.sum()
    if n0 and n1:
        m0,m1=u.dv.sum()/n0,v.dv.sum()/n1
        count=(n1-n0)*(m1+m0)/2
        size=(m1-m0)*(n1+n0)/2
        assert abs(count+size-v.variance_end.iloc[0]+u.variance_end.iloc[0])<1e-10
        out['variance_bridge'].append(k|dict(moves0=n0,moves1=n1,dv_per_move0=m0,dv_per_move1=m1,
                 count_component=count,per_move_component=size,total=count+size))
    if k['network']=='B0': return
    assert u.attrs['schedule']==v.attrs['schedule']
    for s in ['in','out']:
        for first in [False,True]:
            out['twins'].append(k|dict(source=s,initial_first=int(first))|twins(u,v,s,first))
    u=u[(u.pure==1)&(u.dissent==1)]
    v=v[(v.pure==1)&(v.dissent==1)]
    for name,keys in [('raw',['one']),('profile',['phase','x','target','slots','sources']),
              ('history',['phase','x','target','slots','sources','prior_bin','age_bin','act_bin'])]:
        for metric in ('toward','move','away','gain','hit','step','cross'):
            out['selectivity'].append(k|dict(spec=name,metric=metric)|four(u,v,keys,metric))

def main(v,private,outdir):
    inv,read=load(v)
    out=defaultdict(list)
    private.mkdir(exist_ok=False)
    outdir.mkdir(exist_ok=True)
    for i,(kk,pair) in enumerate(inv.groupby(KEY)):
        k=dict(zip(KEY,kk))|dict(common=int(pair.paired_D.min()))
        assert len(pair)==2 and pair.paired_D.nunique()==1
        panels=[]
        for a,t in enumerate(pair.sort_values('cell_id').itertuples()):
            assert t.cell_id==f'SIS-A{a}-{t.network}'
            e,g,initial=read(t)
            assert (e.slots.sum()==0)==(t.network=='B0')
            if a:
                assert (g,initial)==orig
                assert np.array_equal(panels[0].agent_id,e.agent_id)
            else:
                orig=g,initial
            collect(e,k|dict(A=a),out,initial,private)
            panels.append(e)
        compare(*panels,k,out)
        if i%5==0: print(i+1,flush=True)
    for name,rows in out.items():
        pd.DataFrame(rows).to_csv(outdir/f'micro_{name}.csv',index=False,float_format='%.12g',lineterminator='\n')
if __name__=='__main__':
    main(*map(Path,sys.argv[1:]))
