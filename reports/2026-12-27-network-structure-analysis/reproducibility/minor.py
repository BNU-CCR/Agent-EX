"""Event-time reconstruction; no event identifiers or texts in outputs."""
import argparse
import json
import sys
from functools import lru_cache
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent/'2026-12-27-social-identity-analysis'/'reproducibility'))
from group_analysis import checked, replay, require, sources

KEY=['model','topic_key','matched_seed','horizon','cell_id']
STATUS=['support','oppose','neutral','tie','empty']


def rounds(x):
    t,n=x.shape
    side=np.sign(x-4)
    low=(side<0).mean(1)
    high=(side>0).mean(1)
    s=np.sign(low-high).astype(int)
    d=dict(sweep=np.arange(t),low=low,neutral=(side==0).mean(1),high=high,
           dominant=np.where(s,np.maximum(low,high),np.nan),
           minority=np.where(s,np.minimum(low,high),np.nan),
           minor_side=s,gap=np.abs(low-high),strict_side=np.where(np.maximum(low,high)>.5,-s,0))
    for k,b in [('low',side<0),('high',side>0),('mid',side==0)]+[('bin'+str(i),x==i) for i in range(1,8)]:
        prev=np.vstack((b[:1],b[:-1]))
        seen=np.maximum.accumulate(prev,axis=0)
        d[k+'_n']=b.sum(1)
        d[k+'_original']=(b & b[0]).sum(1)
        d[k+'_continuous']=np.minimum.accumulate(b,axis=0).sum(1)
        d[k+'_in']=(b & ~prev).sum(1)
        d[k+'_out']=(~b & prev).sum(1)
        d[k+'_return']=(b & ~prev & seen).sum(1)
        require(np.array_equal(np.diff(b.sum(1)),(d[k+'_in']-d[k+'_out'])[1:]),'stock balance')
    return pd.DataFrame(d)


def local(a,start,y,write,adj):
    """As-of join on actor × event order, requesting only observations strictly before event."""
    require(not np.diag(adj).any(),'self included')
    n=len(start)
    w=len(a)+1
    ids=np.r_[np.arange(n)*w,a[write]*w+1+np.flatnonzero(write)]
    order=np.argsort(ids)
    vals=np.sign(np.r_[start,y[write]][order]-4)+1
    degree=adj.sum(1)
    r=np.repeat(np.arange(len(a)),degree[a])
    offsets=np.arange(len(r))-np.repeat(np.cumsum(degree[a])-degree[a],degree[a])
    col=adj.nonzero()[1][(degree.cumsum()-degree)[a[r]]+offsets]
    votes=vals[np.searchsorted(ids[order],col*w+r,side='right')-1]
    return np.bincount(3*r+votes,minlength=3*len(a)).reshape(-1,3)


def classify(votes,side,rule,limit):
    total=votes.sum(1)
    top=votes.argmax(1)-1
    v=votes.max(1)
    known=(v>total/2+1e-9 if rule=='strict' else
           (np.abs(votes-v[:,None])<1e-9).sum(1)==1)
    return np.select([total<limit-1e-9,~known,top==side,top==-side],[4,3,0,1],default=2)


def feed_votes(n,j,authors,stance):
    _,back,freq=np.unique(j*(authors.max()+1)+authors,return_inverse=True,return_counts=True)
    bins=3*j+np.sign(stance-4)+1
    return [np.bincount(bins,weights=w,minlength=3*n).reshape(n,3) for w in (None,1/freq[back])]


def follow(a,x,y):
    """First exit, activation clock; no extrapolation beyond observed last activation."""
    order=np.argsort(a,kind='stable')
    d={}
    side=np.sign(x-4)
    alive=np.ones(len(a),bool)
    for k in range(4):
        nxt=np.empty_like(a)
        nxt[order]=np.roll(order,-k)
        obs=(nxt>=np.arange(len(a)))&(a[nxt]==a)
        same=obs&(np.sign(y[nxt]-4)==side)
        d[f'risk_{k}']=alive&obs
        d[f'exit_{k}']=alive&obs&~same
        alive &= same
        if k<=1:
            key=['now','next'][k]
            d[key+'_n']=obs
            d[key+'_same']=same
            d[key+'_exact']=obs&(y[nxt]==x)
            d[key+'_global']=obs&(side*(y[nxt]-x)<0)
            d[key+'_local']=obs&(side*(y[nxt]-x)>0)
            if k==1:
                d['next_global_step']=obs&(side*(y[nxt]-y)<0)
                d['next_local_step']=obs&(side*(y[nxt]-y)>0)
        if k==3:
            d['continuous_3_n']=obs
            d['continuous_3_same']=alive
            d['after3_same']=same
    return d

@lru_cache(maxsize=20)
def graph(n,edges):
    g=nx.Graph()
    g.add_nodes_from(range(n))
    g.add_edges_from(edges)
    require(g.number_of_edges()==len(edges) and nx.is_connected(g),'bad edge list')
    cs=nx.community.louvain_communities(g,seed=20261210,resolution=1)
    labels=np.empty(n,int)
    for k,c in enumerate(cs):
        labels[list(c)]=k
    blocks=labels[:,None]==labels
    np.fill_diagonal(blocks,False)
    return nx.to_numpy_array(g,dtype=bool),blocks


def flows(init,a,x,y):
    u,v=np.sign(x-4),np.sign(y-4)
    diff=np.sign(init-4).sum()+np.cumsum(v-u)-(v-u)
    s=-np.sign(diff)
    d=dict(n=len(x),ties=(s==0).sum(),changes=(x!=y).sum(),cross=(u*v<0).sum(),mid=(u==0).sum(),
           risk=((u==s)&(s!=0)).sum(),near_tie=(abs(diff)<=.02*len(init)).sum(),
           into_minor=((s!=0)&(u!=s)&(v==s)).sum(),out_minor=((s!=0)&(u==s)&(v!=s)).sum(),
           nonminor_risk=((s!=0)&(u!=s)).sum())
    for side,key in [(-1,'low'),(1,'high')]:
        entering=(u!=side)&(v==side)
        leaving=(u==side)&(v!=side)
        start=np.sign(init-4)==side
        ever=start.copy()
        ever[a[entering]]=True
        lost=np.bincount(a[leaving],minlength=len(init))>0
        d.update({key+'_'+k:z for k,z in dict(risk=(u==side).sum(),enter=entering.sum(),
                  leave=leaving.sum(),net=entering.sum()-leaving.sum(),from_mid=(entering&(u==0)).sum(),
                  continuous=(start&~lost).sum(),ever=ever.sum(),
                  return_count=entering.sum()-(ever.sum()-start.sum())).items()})
        d[key+'_return']=d.pop(key+'_return_count')
    return s,d


def inputs(root):
    inv=pd.read_csv(checked(root/'2026-12-10/phase1-results-analysis/tables/run_inventory.csv',
                           'f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165'))
    inv=inv.set_index(['run_id','horizon'],drop=False).to_dict('index')
    hist={}
    for path,pins,run,h,count in sources(root):
        meta=inv.pop((run,h))
        if meta['cell_id'].endswith('B0'):
            continue
        key={k:meta[k] for k in KEY}
        def file(name):
            return checked(path/name,pins[name])
        z=json.loads(file('initial.json').read_bytes())
        ix={a:i for i,a in enumerate(sorted(z['initial_stances']))}
        init=np.array([z['initial_stances'][a] for a in ix])
        pub=np.array([z.get('initial_public',z['initial_stances'])[a] for a in ix])
        edges=tuple(sorted(tuple(sorted((ix[l],ix[r]))) for l,r in z.get('edges',z.get('exposure_edges'))))
        adj,blocks=graph(len(ix),edges)
        e=pd.read_csv(file('events.csv.gz')).rename(columns={'from_stance':'before','to_stance':'after'})
        snaps=replay(e,ix,init,h)
        check=json.loads(file('snapshots.json').read_bytes())
        for r in check if isinstance(check,list) else check['snapshots']:
            np.testing.assert_array_equal(snaps[r['next_event_ordinal']//500],[r['private'][a] for a in ix])
        require(hist.setdefault(run,snaps[:31].tobytes())==snaps[:31].tobytes(),'prefix disagreement')
        a=e.agent_id.map(ix).to_numpy()
        y=e.after.to_numpy()
        write=e.published.to_numpy(bool)
        f=pd.read_csv(file('feed.csv.gz'),usecols=['ordinal','receiver_agent_id','source_agent_id','source_stance','publication_ordinal'])
        j=f.ordinal.to_numpy()
        b=f.source_agent_id.map(ix).to_numpy()
        t=f.source_stance.to_numpy()
        k=f.publication_ordinal.notna().to_numpy()
        p=f.publication_ordinal[k].to_numpy(int)
        require(len(f)==count and (j>=0).all() and (a[j]==f.receiver_agent_id.map(ix)).all()
                and adj[a[j],b].all() and (p==f.publication_ordinal[k]).all() and (p>=0).all()
                and (p<j[k]).all() and (a[p]==b[k]).all() and write[p].all()
                and (y[p]==t[k]).all() and (pub[b[~k]]==t[~k]).all(),'feed receipt')
        yield key,snaps,adj,blocks,a,e.before.to_numpy(),y,write,pub,feed_votes(len(e),j,b,t)
    require(not inv and len(hist)==80,'coverage')



def balance(labels,keys,metrics):
    """Within-view exact overlap weights; exclude non-sides and ties."""
    use=labels<2
    z=keys.assign(group=labels,n=1,**metrics).loc[use]
    c=z.groupby([*keys,'group'],observed=True)[['n',*metrics]].sum()
    p,q=[c.loc[c.index.get_level_values(-1)==i].droplevel(-1) for i in [0,1]]
    w=np.minimum(p.n,q.n).dropna()
    d=dict(support=int((labels==0).sum()),oppose=int((labels==1).sum()),matched=int(w.sum()))
    for name in metrics:
        diff=(p[name]/p.n-q[name]/q.n).reindex(w.index)
        d['diff_'+name]=np.average(diff,weights=w) if len(w) else np.nan
    return d

def spells(snaps):
    side=np.sign(snaps-4)
    flag=(side==-np.sign(side.sum(1))[:,None])&(side!=0)
    change=side[:-1]!=side[1:]
    ended=flag[:-1]&(~flag[1:]|change)
    starts=flag[1:]&(~flag[:-1]|change)
    require(not flag[0].any() and starts.sum()==ended.sum()+flag[-1].sum(),'spell accounting')
    return dict(episodes=starts.sum(),side_exits=(ended&change).sum(),relabels=(ended&~change).sum(),
                censored=flag[-1].sum(),person_rounds=flag.sum(),
                returns=starts.sum()-flag.any(0).sum())


def aggregate(labels,counts):
    totals={k:np.bincount(labels,v,minlength=5).astype(int) for k,v in counts.items()}
    for k in list(totals):
        if '_local' in k:
            totals[k][1]=totals[k.replace('_local','_global')][1]
            totals[k]=totals[k].astype(float)
            totals[k][2:]=np.nan
    return [{k:z[i] for k,z in totals.items()}|dict(status=v) for i,v in enumerate(STATUS)]


def process(key,snaps,adj,blocks,a,x,y,write,pub,feed,out):
    init=snaps[0]
    h,n=len(snaps)-1,len(init)
    s,d=flows(init,a,x,y)
    u=np.sign(x-4)
    risk=(s!=0)&(u==s)
    r=rounds(snaps)
    for k in ('low','high'):
        require(d[k+'_net']==r[k+'_n'].iloc[-1]-r[k+'_n'].iloc[0],'event balance')
    out['round'].append(r.assign(**key)[KEY+list(r)])
    out['flows'].append(key|d|spells(snaps))
    v=np.flatnonzero(risk)
    t=v//n+1
    side=s[v]
    f=follow(a,x,y)
    counts={k:z[v].astype(int) for k,z in f.items()}
    counts['n']=np.ones(len(v),int)
    for l in (1,3):
        ok=t+l<=h
        counts[f'round{l}_n']=ok.astype(int)
        counts[f'round{l}_same']=(ok&(np.sign(snaps[np.minimum(t+l,h),a[v]]-4)==side)).astype(int)
    write_all=np.ones(len(a),bool)
    contexts=dict(private=local(a,init,y,write_all,adj),public=local(a,pub,y,write,adj),
                  community=local(a,init,y,write_all,blocks),slots=feed[0],authors=feed[1])
    by=pd.Series(a)
    act=by.groupby(by).cumcount()
    last=act.where(x!=y).groupby(by).shift().groupby(by).ffill().fillna(-1)
    stable=(act-last-1).to_numpy()
    slots=feed[0].sum(1)[v]
    authors=np.rint(feed[1].sum(1)[v]).astype(int)
    strata=pd.DataFrame(dict(bin=x[v],phase=(t-1)//10,stable=np.digitize(stable[v],[1,4,11]),
            acts=np.digitize(act.to_numpy()[v],[3,10,30,60]),slots=slots,authors=authors))
    valid=counts['next_n'].astype(bool)
    far=np.abs((np.sign(init-4).sum()+np.cumsum(np.sign(y-4)-u)-(np.sign(y-4)-u))[v])>.02*n
    byround=pd.DataFrame(dict(sweep=t,n=1,now_same=counts['now_same'],next_n=counts['next_n'],next_same=counts['next_same'],
                            slots=slots,authors=authors,clear=far.astype(int)))
    for context,votes in contexts.items():
        vv=votes[v]
        isfeed=context in ('slots','authors')
        for rule in ('strict','relative'):
            for cutoff in ([1,2,3] if isfeed else [1]):
                z=classify(vv,side,rule,cutoff)
                k=key|dict(context=context,rule=rule,min_n=cutoff)
                for row in aggregate(z,counts):
                    out['support'].append(k|row)
                if cutoff!=1 or rule!='strict':
                    continue
                byround[context+'_support']=(z==0).astype(int)
                byround[context+'_oppose']=(z==1).astype(int)
                byround[context+'_seen']=(vv[np.arange(len(v)),-side+1]>0).astype(int)
                byround[context+'_empty']=(z==4).astype(int)
                for label,mask in [('raw',valid),('controlled',valid),('clear',valid&far)]:
                    fields=strata.loc[mask].reset_index(drop=True)
                    if label=='raw':
                        fields=pd.DataFrame(dict(one=np.ones(mask.sum(),int)))
                    results={c:counts[c][mask] for c in ['now_same','next_same','next_global_step']}
                    out['match'].append(key|dict(context=context,design=label)|balance(z[mask],fields,results))
    br=byround.groupby('sweep').sum().reindex(np.arange(1,h+1),fill_value=0).reset_index()
    out['local'].append(br.assign(**key)[KEY+list(br)])


def main(root,target):
    out={k:[] for k in ('round','flows','support','match','local')}
    for i,row in enumerate(inputs(root),1):
        process(*row,out)
        if i%10==0:
            print(i,flush=True)
    require(i==92 and graph.cache_info().misses==20,'view/graph count')
    target.mkdir(exist_ok=True,parents=True)
    for name,rows in out.items():
        df=pd.concat(rows,ignore_index=True) if isinstance(rows[0],pd.DataFrame) else pd.DataFrame(rows)
        print(name,len(df),flush=True)
        df.to_csv(target/f'minor_{name}.csv',index=False,lineterminator='\n',float_format='%.12g')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('--out',type=Path,default=ROOT/'tables')
    args=parser.parse_args()
    main(args.root,args.out)
