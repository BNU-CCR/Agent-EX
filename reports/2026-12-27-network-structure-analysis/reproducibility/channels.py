"""Contrast mean private neighbours, actual displayed slots and equal-author signals."""
from flow import *
from review import close

def instant(a,edges,ids,x,y):
    nb=[[] for _ in a]
    for i,j in edges:
        nb[i].append(j)
        nb[j].append(i)
    d=np.array([len(l) for l in nb])
    sums=np.array([a[l].sum() for l in nb])
    res=np.empty(len(ids))
    for o,(i,u,v) in enumerate(zip(ids,x,y,strict=True)):
        res[o]=sums[i]/d[i]
        if u!=v:
            for j in nb[i]:
                sums[j]+=v-u
    return res

def classify(x,t):
    return np.select([np.isnan(t),x==4,t==4,(x-4)*(t-4)<0,t==x,abs(t-4)>abs(x-4)],
                     ['empty','start_mid','mid','other_side','equal','stronger'],'milder')

def main(root):
    inv,_=m.load(root)
    reg=inv.set_index(['run_id','horizon'])
    rows=defaultdict(list)
    for d,pins,run,h,n in ga.sources(root):
        if not n:
            continue
        b=reg.loc[(run,h)]
        k=dict(model=b.model,topic_key=b.topic_key,matched_seed=b.matched_seed,horizon=h,
               A=int(b.cell_id[5]),network=b.network,common=b.paired_D)
        j=json.loads(m.pins(d/'initial.json',pins['initial.json']).read_bytes())
        e=pd.read_csv(m.pins(d/'events.csv.gz',pins['events.csv.gz'])).rename(
            columns=dict(before='x',after='y',from_stance='x',to_stance='y'))
        f=pd.read_csv(m.pins(d/'feed.csv.gz',pins['feed.csv.gz']))
        ix={a:i for i,a in enumerate(sorted(j['initial_stances']))}
        a=np.array([j['initial_stances'][s] for s in ix])
        ed=np.array([(ix[u],ix[v]) for u,v in j.get('edges',j.get('exposure_edges'))])
        x,y=e.x.values,e.y.values
        i=e.agent_id.map(ix).values
        c=instant(a,ed,i,x,y)
        g=f.groupby('ordinal')
        t=g.source_stance.mean().reindex(e.index).values
        s=f.groupby(['ordinal','source_agent_id']).source_stance.mean().groupby(level=0).mean().reindex(e.index).values
        np.testing.assert_array_equal(e.ordinal,e.index)
        assert n==len(f)
        step=(y-x)*np.sign(x-4)
        z=delta(x,y,a)
        z['phase']=e.ordinal//5000+1
        z['n']=1
        z['moved']=(x!=y)*1
        z['forward']=(step>0)*1
        z['back']=(step<0)*1
        z['signed']=step
        z['step']=abs(x-y)
        z['outer']=(abs(y-4)>abs(x-4))*1
        z['inner']=(abs(y-4)<abs(x-4))*1
        z['cross']=((x-4)*(y-4)<0)*1
        z['same_target']=((t==y)&(x!=y))*1
        z['large']=(z.step>=2)*1
        z['origin']=x
        z['dest']=y
        z['num']=g.size().reindex(e.index,fill_value=0)
        z['authors']=g.source_agent_id.nunique().reindex(e.index,fill_value=0)
        z['type']=np.where(z.authors>=2,'multiple','one')
        z['profile']=((f.source_stance-4)*np.sign(x[f.ordinal]-4)>0).groupby(f.ordinal).min().reindex(e.index,fill_value=False)*1

        cols='n moved forward back signed step outer inner cross dv dext'.split()
        for label,level in [('private',c),('slot',t),('author',s)]:
            z['category']=classify(x,np.round(level,10))
            z['approach']=(abs(x-level)>abs(y-level)+1e-10)*1
            z['depart']=(abs(x-level)<abs(y-level)-1e-10)*1
            z['adopt_mean']=(np.isclose(y,level)&(x!=y))*1
            u=z.groupby('category')[cols+['approach','depart','adopt_mean']].sum()
            rows['m5'].append(u.reset_index().assign(**k,channel=label))
        z['stage']=np.where(z.phase==1,'early','later')
        rows['jumps'].append(z.groupby(['stage','large'])[cols].sum().reset_index().assign(**k))
        rows['bins'].append(z.groupby(['origin'])[cols].sum().reset_index().assign(**k))
        z['mean']=np.nan_to_num(t,nan=0).round(8)
        z['multi']=(g.source_stance.nunique().reindex(e.index,fill_value=0)>1)*1
        z['move']= -1000*z.dv
        fed=z[z.num>0]
        u=m.split(fed[fed.multi==0],fed[fed.multi==1],['phase','origin','num','authors','mean'])
        rows['matched'].append(pd.DataFrame([dict(**k,contrast='mixed_stance_equal_mean',**u)]))
        z['strong']=classify(x,t)=='stronger'
        only=z[(z.profile==1)&z.strong].copy()
        only['move']=only.forward
        for spec,keys in [('start',['origin','phase','mean']),('slots',['origin','phase','mean','num'])]:
            u=m.split(only[only.authors==1],only[only.authors>1],keys)
            rows['matched'].append(pd.DataFrame([dict(**k,contrast='multiple_'+spec,**u)]))
    for name,parts in rows.items():
        df=pd.concat(parts,ignore_index=True)
        save('signal_'+name,df)
    print(len(rows['bins']),'social views processed')

if __name__=='__main__':
    main(Path(sys.argv[1]))
