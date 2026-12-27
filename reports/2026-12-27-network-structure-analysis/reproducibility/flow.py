"""Run with -B. Only aggregate sufficient statistics leave the source reader."""
import sys,json
from pathlib import Path
from collections import defaultdict
import numpy as np
import pandas as pd
import networkx as nx
from scipy.special import entr
T=Path(__file__).resolve().parents[1]/'tables'
OLD=T.parents[1]/'2026-12-27-social-identity-analysis'
sys.path.insert(0,str(OLD/'reproducibility'))
import micro as m
import group_analysis as ga

KEY=['model','topic_key','matched_seed','horizon','A','common']
def save(name,frame):
    T.mkdir(exist_ok=True)
    frame.to_csv(T/(name+'.csv'),index=False,lineterminator='\n',float_format='%.12g')

def metrics(counts):
    p=counts/counts.sum(axis=1)[:,None]
    k=p.shape[1]//2
    z=np.arange(-k,k+1)/k
    mu=p@z
    lo=p[:,:k].sum(1)
    hi=p[:,k+1:].sum(1)
    return pd.DataFrame(dict(mean=mu,var=p@(z*z)-mu**2,ext=p@abs(z),entropy=entr(p).sum(1)/np.log(len(z)),
                             end=p[:,0]+p[:,-1],low=lo,high=hi,neutral=p[:,k],gap=abs(lo-hi),
                             smaller=np.minimum(lo,hi),larger=np.maximum(lo,hi),mode=p.max(1)))

def delta(x,y,a):
    n=len(a)
    v=np.sign(y-4)-np.sign(x-4)
    g=np.sign(a-4).sum()+v.cumsum()
    return pd.DataFrame(dict(dv=m.account(x,y,a),gap=(abs(g)-abs(g-v))/n,dmean=(y-x)/n,
                             dext=(abs(y-4)-abs(x-4))/n,dend=((abs(y-4)==3)*1-(abs(x-4)==3)*1)/n))

def degree_null(a,ed):
    d=np.bincount(ed.ravel())
    expect=np.zeros(len(a))
    for (i,j),n in zip(*np.unique(np.sort(d[ed],axis=1),axis=0,return_counts=True)):
        def h(k):
            return (a[:,d==k,None]==np.arange(1,8)).sum(1)
        u,v=h(i),h(j)
        expect+=n*(u*(v-int(i==j))).sum(1)/(u.sum(1)*(v.sum(1)-int(i==j)))
    return expect/len(ed)

def kind(x,lo,hi):
    return np.select([lo==0,(lo==x)&(hi==x),(lo<4)&(hi>4),(lo==4)|(hi==4),x==4,
                      (lo-4)*(x-4)<0,np.minimum(abs(lo-4),abs(hi-4))>abs(x-4),
                      np.maximum(abs(lo-4),abs(hi-4))<abs(x-4)],
                     ['empty','same','two_sides','neutral_in','start_neutral','opposite',
                      'stronger','milder'],'same_side_mix')

def jaccard(bags,edges):
    v=[len(bags[i]&bags[j])/len(bags[i]|bags[j]) for i,j in edges if bags[i] or bags[j]]
    return (np.mean(v) if v else np.nan,len(v))

def replay(e,init,ed):
    a=np.array([init[i] for i in sorted(init)])
    x=e.x.to_numpy()
    y=e.y.to_numpy()
    h=len(e)//500
    delta_fields=delta(x,y,a)
    np.testing.assert_allclose(e.dv,delta_fields.dv)
    for c in delta_fields:
        e[c]=delta_fields[c]
    ix={s:j for j,s in enumerate(sorted(init))}
    z=ga.replay(e.rename(columns={'x':'before','y':'after'}),ix,a,h)
    counts=(z[:,:,None]==np.arange(1,8)).sum(1)
    r=metrics(counts)
    r['sweep']=r.index
    r['position']=4+3*r['mean']
    r['variance']=r['var']*9
    r['extremity']=3*r.ext
    r['entropy_nat']=r.entropy*np.log(7)
    r['msd']=r.variance+(r.position-4)**2
    r['offset_sq']=(r.position-4)**2
    for i,b in enumerate(counts.T,1):
        r['n'+str(i)]=b
    for k,c in zip(delta_fields,['variance','gap','position','extremity','end']):
        np.testing.assert_allclose(r[c].diff().iloc[1:],e[k].to_numpy().reshape(h,500).sum(1),atol=1e-12)
    if len(ed):
        r['equal']=(z[:,ed[:,0]]==z[:,ed[:,1]]).mean(1)
        r['excess']=r.equal-(counts*(counts-1)).sum(1)/(500*499)
        r['degree_excess']=r.equal-degree_null(z,ed)
    return r

def annotate(e,f,init,ed,graph):
    ix={s:j for j,s in enumerate(sorted(init))}
    n=len(e)
    x=e.x.to_numpy()
    y=e.y.to_numpy()
    u=f.receiver_agent_id.map(ix).to_numpy()
    v=f.source_agent_id.map(ix).to_numpy()
    i=f.ordinal.to_numpy()
    t=f.source_stance.to_numpy()
    def sums(w):
        return np.bincount(i,weights=w,minlength=n)
    comm,g,ov=graph
    assert all(s in g[j] for j,s in zip(u,v))
    f['u'],f['v']=u,v
    f['phase']=e.phase.to_numpy()[i]
    prior=f.groupby(['u','v']).cumcount()-f.groupby(['ordinal','v']).cumcount()
    e['old_slots']=sums(prior>0)
    e['cross_comm']=sums(comm[u]!=comm[v])
    e['same_side']=sums((t-4)*(x[i]-4)>0)
    e['opp_slots']=sums((t-4)*(x[i]-4)<0)
    e['mid_slots']=sums(t==4)
    e['mild_slots']=sums(abs(t-4)<=1)
    e['dist_sum']=sums(abs(t-x[i]))
    e['overlap_slots']=sums(ov[u,v]>0)
    den=e.slots.replace(0,np.nan)
    e['community']=np.select([e.slots==0,e.cross_comm==0,e.cross_comm==e.slots],['empty','within','outside'],'mixed')
    e['overlap_bin']=np.select([e.slots==0,e.overlap_slots*2>=e.slots],['empty','high'],'low')
    lo=np.full(n,8)
    hi=np.zeros(n,int)
    np.minimum.at(lo,i,t)
    np.maximum.at(hi,i,t)
    lo[hi==0]=0
    e['stance']=kind(x,lo,hi)
    e['neutral_in']=(e.mid_slots>0)*1
    e['intensify']=((y-x)*(x-4)>0)*1
    e['outer']=(abs(y-4)>abs(x-4))*1
    e['inner']=(abs(y-4)<abs(x-4))*1
    e['exact_any']=(sums(y[i]==t)>0)*e.move
    e['compromise']=((lo<y)&(y<hi))*e.move
    e['outside']=((lo>x)|(hi<x))*1
    e['distance_to_feed']=e.mean_distance
    e['near_avg']=(((x-e.target).abs()>(y-e.target).abs()))*1

    e['identity_mix']=(e.source=='both')*1
    e['community_mix']=(e.community=='mixed')*1
    e['stance_mix']=((hi>lo)&(lo>0))*1
    e['diversity']=np.select([e.slots==0,e.sources==1],['empty','one'],'many')
    e['history']=np.select([e.slots==0,e.old_slots==0,e.old_slots==e.slots],['empty','new','familiar'],'both')
    e['familiarity']=np.select([e.slots==0,e.prior_bin==0,e.prior_bin==1],['empty','0','1-3'],'4+')
    e['position_mix']=np.select([e.slots==0,hi==lo],['empty','single'],'several')
    e['prior_move']=np.minimum(2,e.groupby('agent_id').move.cumsum()-e.move)
    ct=f.groupby(['ordinal','v']).size()
    ords=ct.index.get_level_values(0)
    p=ct.to_numpy()/den.to_numpy()[ords]
    e['hhi']=pd.Series(p*p,index=ords).groupby(level=0).sum().reindex(e.index)
    e['sentropy']=pd.Series(entr(p),index=ords).groupby(level=0).sum().reindex(e.index)
    # Fraction of private neighbours at the same bin immediately before activation.
    cur=np.array([init[s] for s in sorted(init)])
    ns=np.zeros((500,8),int)
    np.add.at(ns,(ed[:,0],cur[ed[:,1]]),1)
    np.add.at(ns,(ed[:,1],cur[ed[:,0]]),1)
    eq=np.zeros(n,int)
    for j,(b,l,r) in enumerate(zip(e.agent_id.map(ix),x,y)):
        eq[j]=(2*ns[b,l]>=len(g[b]))
        if l!=r:
            for a in g[b]:
                ns[a,l]-=1
                ns[a,r]+=1
    e['local']=eq
    e['ext0']=abs(x-4)
    e['contract']=-e.dv.clip(upper=0)
    e['expand']=e.dv.clip(lower=0)
    e['addr']=np.maximum(e.dext,0)
    e['relieve']=np.maximum(-e.dext,0)
    e['inward_step']=e.inner*e.step
    e['jump']=np.where(e.step>=2,'large',np.where(e.step==1,'unit','none'))
    e['dv_per_1k']=-1000*e.dv

def overlap(f,ed,non):
    result=[]
    for phase,chunk in f.groupby('phase'):
        row=dict(phase=phase)
        for name,c in [('author','v'),('post','post_id'),('bin','source_stance')]:
            bags=[set() for _ in range(500)]
            for i,j in zip(chunk.u,chunk[c]):
                bags[i].add(j)
            for label,pairs in [('edge',ed),('non',non)]:
                row[name+'_'+label],row[label+'_n']=jaccard(bags,pairs)
        result.append(row)
    return pd.DataFrame(result)

def graph(ed,seed):
    a=nx.Graph()
    a.add_nodes_from(range(500))
    a.add_edges_from(ed.tolist())
    label=np.zeros(500,int)
    for j,s in enumerate(nx.community.louvain_communities(a,seed=20261210)):
        label[list(s)]=j
    g=[set(a[j]) for j in range(500)]
    ov=np.zeros((500,500),int)
    for u,v in ed:
        ov[u,v]=ov[v,u]=len(g[u]&g[v])
    other=np.array(sorted(nx.non_edges(a)))
    non=other[np.random.default_rng(seed).choice(len(other),len(ed),replace=False)]
    return (label,g,ov),non

OUT=['move','step','toward','away','near_avg','cross','exact_any','compromise','outer','inner','intensify',
     'contract','expand','dv','dext','dend','dmean','gap','addr','relieve','slots','sources','ext0','dist_sum','mild_slots','opposite']
def tab(e,d):
    y=e.groupby(d,observed=True)
    return y[['one']+OUT].sum().reset_index()

def exposure(e,d):
    z=e.assign(active=(e.slots>0)*1,nmove=e.move*(e.slots>0),dmove=e.move*e.dissent,
               equal_slots=e.slots-e.other,new_slots=e.slots-e.old_slots,ages=e.age*e.slots)
    g=z.groupby(d)
    h=g[['one','active','slots','sources','equal_slots','same_side','mid_slots','opp_slots','ages',
         'old_slots','new_slots','familiar','repeat','cross_comm','overlap_slots','dist_sum','dissent','opposite',
         'move','nmove','dmove','step','toward','away','cross','dv','contract','expand','dext','dend','dmean','gap']].sum()
    for a,b,c in [('active','one','feed_rate'),('move','one','rate'),('nmove','active','given_feed'),
                  ('dmove','dissent','given_dissent'),('step','move','step_given_change'),
                  ('toward','active','approach'),('away','active','farther')]:
        h[c]=h[a]/h[b].replace(0,np.nan)
    return h.join(g[['hhi','sentropy','age','mean_distance']].mean()).reset_index()

def compare(x,y,target):
    keys=['phase','x','slots','sources','profile']
    history=keys+['prior_bin','age_bin','act_bin','prior_move','repeat','local']
    if target=='network':
        levels={'core':keys,'history':history,'broad':['phase','x','slots','sources']}
    else:
        levels={'nonempty':['one'],'size':['slots'],'authors':['slots','sources'],
                'start':['slots','sources','x'],'profile':keys[1:],'phase':keys,
                'phase_no_target':['slots','sources','x','phase']}
    rows=[]
    for spec,k in levels.items():
        if target=='stance_mix' and 'profile' in k:
            continue
        for metric in (['move','dv_per_1k','outer','toward'] if target=='network' else ['dv_per_1k','move']):
            z=m.split(x.assign(move=x[metric]),y.assign(move=y[metric]),k)
            rows.append(dict(spec=spec,metric=metric,contrast=target,**z))
    return pd.DataFrame(rows)

def process(e,f,edges,init,info):
    g,non=info
    annotate(e,f,init,edges,g)
    yield 'contacts',overlap(f,edges,non)
    yield 'sweep',exposure(e,'sweep')
    yield 'phase',exposure(e,'phase')
    yield 'run',exposure(e.assign(run=1),'run')
    for c in ['source','stance','community','position_mix','diversity','overlap_bin','history','familiarity','jump','neutral_in']:
        yield 'path',tab(e,c).rename(columns={c:'category'}).assign(axis=c)
    yield 'direction',tab(e,['stance','diversity'])
    yield 'transitions',tab(e[e.move==1],['x','y'])
    for c in ['identity_mix','community_mix','stance_mix']:
        a=e[e.slots>0]
        yield 'mix',compare(a[a[c]==0],a[a[c]==1],c)
        yield 'composition',tab(a,[c,'phase']).rename(columns={c:'mixed'}).assign(axis=c)

def main(root):
    inv,read=m.load(root)
    files={(run,h):(p,pin,slots) for p,pin,run,h,slots in ga.sources(root)}
    data=defaultdict(list)
    cache={}
    def put(name,z,k):
        data[name].append(z.assign(**k))
    for count,(kk,block) in enumerate(inv.groupby(m.KEY[:-1])):
        ev={}
        k=dict(zip(m.KEY,kk))|dict(common=int(block.paired_D.min()))
        assert len(block)==6 and block.paired_D.nunique()==1
        for t in block.sort_values('cell_id').itertuples():
            w=k|dict(A=int(t.cell_id[5]),network=t.network)
            e,group,init=read(t)
            d,pins,n=files[t.run_id,t.horizon]
            j=json.loads(m.pins(d/'initial.json',pins['initial.json']).read_bytes())
            ix={s:i for i,s in enumerate(sorted(init))}
            ed=np.array(sorted(tuple(sorted((ix[a],ix[b]))) for a,b in j.get('edges',j.get('exposure_edges'))),int)
            put('round',replay(e,init,ed),w)
            if not len(ed):
                assert t.network=='B0'
                continue
            f=pd.read_csv(m.pins(d/'feed.csv.gz',pins['feed.csv.gz'])).sort_values(['ordinal','display_slot'])
            assert n==len(f)
            key=ed.tobytes()
            if key not in cache:
                cache[key]=graph(ed,t.matched_seed)
            for name,z in process(e,f,ed,init,cache[key]):
                put(name,z,w)
            ev[w['A'],t.network]=e
        for a in [0,1]:
            x,y=[ev[a,b] for b in ['B1','B2']]
            assert x.agent_id.equals(y.agent_id)
            put('split',compare(x,y,'network'),k|dict(A=a))
        for b in ['B1','B2']:
            x,y=[ev[a,b] for a in [0,1]]
            x,y=[s[(s.pure==1)&(s.dissent==1)] for s in [x,y]]
            for spec,keys in [('base',[]),('local',['local']),('history',['local','prior_move','prior_bin','age_bin','act_bin'])]:
                z=m.four(x,y,['phase','x','target','slots','sources']+keys,'toward')
                put('identity',pd.DataFrame([z]),k|dict(network=b,spec=spec))
        print(count+1,'/ 23',flush=True)
    assert len(cache)==20
    for name,tables in data.items():
        save('flow_'+name,pd.concat(tables,ignore_index=True))

if __name__=='__main__':
    main(Path(sys.argv[1]))
