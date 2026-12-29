"""Independent replay. Run with -B; scratch contains no text or IDs."""
import csv, gzip, hashlib, itertools, json, sys
from pathlib import Path
from collections import defaultdict, Counter
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parents[1]
NET = HERE.parent / '2026-12-27-network-structure-analysis'
T = HERE/'tables'
K = ['model','topic_key','matched_seed','A','network']
J = ['stance','path','target']
M = ['n','moves','steps','g','e','slots','sources']
NEAR = ['near','over_near','hit']
OPP = ['opposite','two_sides']
SCALE = 250000

def require(ok):
    if not ok:
        raise ValueError('replay invariant failed')

def path(x,y):
    if x==y: return 'stay'
    if x==4: return 'from_mid'
    if y==4: return 'to_mid'
    a,b=abs(x-4),abs(y-4)
    return ('cross_' if (x-4)*(y-4)<0 else '')+('in' if b<a else 'out' if b>a else 'equal')

def target(x,y,n,t):
    if not n: return 'empty'
    if x==y: return 'stay'
    a,b=n*x-t,n*y-t
    if a==0: return 'depart'
    if b==0: return 'hit'
    if a*b<0:
        return 'over_'+('near' if abs(a)>abs(b) else 'equal' if abs(a)==abs(b) else 'far')
    return 'near' if abs(a)>abs(b) else 'away'

def change(x,y,s):
    return (x*x-y*y)*500+(s+y-x)**2-s*s

def balance(a,b):
    return min(a,b)

def posts(f,u,i,events,initial,links):
    require(len(f)<=4 and len({p['id'] for p in f})==len(f))
    for p in f:
        v,j=p['u'],p['o']
        require(v in links and v!=u and -1<=j<i)
        if j==-1:
            require(initial[v]==[p['x'],p['t']])
        else:
            src=events[j]
            require(src['p'] and (src['u'],src['y'],src['a'])==(v,p['x'],p['t']))

def kinds():
    sys.path.insert(0,str(NET/'reproducibility'))
    import flow
    keys=[(x,a,b) for x in range(1,8) for a,b in [(0,0),*itertools.combinations_with_replacement(range(1,8),2)]]
    return dict(zip(keys,flow.kind(*np.array(keys).T).tolist()))

def support():
    lookup=kinds()
    cells=set()
    for x,y in itertools.product(range(1,8),repeat=2):
        for n in range(5):
            for v in itertools.combinations_with_replacement(range(1,8),n):
                cells.add((lookup[x,min(v,default=0),max(v,default=0)],path(x,y),target(x,y,n,sum(v))))
    return sorted(cells)

def snapshot(cur):
    a=Counter(x for x,b in cur.values())
    counts=[a[i] for i in range(1,8)]
    s=sum(i*k for i,k in enumerate(counts,1))
    q=sum(i*i*k for i,k in enumerate(counts,1))
    v=500*q-s*s
    ms=500*sum((i-4)**2*k for i,k in enumerate(counts,1))
    require(v==ms-(s-2000)**2)
    return [v/SCALE,ms/SCALE,(s-2000)**2/SCALE,*counts]

def rows(p):
    with gzip.open(p,'rt',encoding='utf8',newline='') as f:
        yield from csv.DictReader(f)

def replay(w,tmp):
    import group_analysis as ga
    inv={r:(d,p,n) for d,p,r,h,n in ga.sources(w.parents[1]) if int(h)==60}
    look=kinds()
    seen=set()
    pins=[]
    for fp in sorted((w/'runs').glob('*.json.gz')):
        with fp.open('rb') as stream:
            digest=hashlib.file_digest(stream,'sha256').hexdigest()
        require(digest==(w/(fp.name[:-8]+'.sha256')).read_text().strip())
        with gzip.open(fp) as stream:
            z=json.load(stream)
        key=[z['model'],z['topic'],z['seed'],int(z['cell'][5]),z['cell'][-2:]]
        require(z['run'] not in seen)
        seen.add(z['run'])
        d,pins0,nfeed=inv[z['run']]
        for name in ('initial.json','events.csv.gz','feed.csv.gz'):
            ga.checked(d/name,pins0[name])
        init=json.loads((d/'initial.json').read_bytes())
        meta=init.get('meta',init)
        topic='retirement-policy-support' if key[:2]==['Gemma','retirement'] else z['topic']
        require((meta['cell_id'],meta['topic_key'],int(meta['matched_seed']),meta['run_id'])==
                (z['cell'],topic,z['seed'],z['run']))
        pins.append(key+[digest,*[pins0[n] for n in ('initial.json','events.csv.gz','feed.csv.gz')]])
        refs=defaultdict(dict)
        for r in rows(d/'feed.csv.gz'):
            l=refs[int(r['ordinal'])]
            j=int(r['display_slot'])
            require(j not in l)
            l[j]=(r['receiver_agent_id'],r['post_id'],r['source_agent_id'],int(r['source_stance']),int(float(r['publication_ordinal'] or -1)))
        require(sum(map(len,refs.values()))==nfeed)
        links=defaultdict(set)
        for a,b in z['edges']:
            links[a].add(b)
            links[b].add(a)
        cur=z['initial'].copy()
        ev=z['events']
        require(len(cur)==500 and len(ev)==30000 and (key[-1]!='B0' or not refs))
        require({u:t[0] for u,t in cur.items()}==init['initial_stances'])
        history=Counter()
        joint=defaultdict(Counter)
        snapshots=[snapshot(cur)+[0]]
        opp=[]
        s=sum(x for x,b in cur.values())
        net=0
        actors=set()
        for i,(r,e) in enumerate(zip(rows(d/'events.csv.gz'),ev,strict=True)):
            u,x,y,f=e['u'],e['x'],e['y'],e['f']
            require([x,e['b']]==cur[u] and 1<=y<=7)
            actors.add(u)
            pre,post=('before','after') if 'before' in r else ('from_stance','to_stance')
            require((int(r['ordinal']),r['agent_id'],int(r[pre]),int(r[post]),r['published'].lower() in ('true','1'))==(i,u,x,y,e['p']))
            posts(f,u,i,ev,z['initial'],links[u])
            require(refs.pop(i,{})=={j:(u,p['id'],p['u'],p['x'],p['o']) for j,p in enumerate(f)})
            vals=[p['x'] for p in f]
            n,t=len(vals),sum(vals)
            authors=len({p['u'] for p in f})
            a,b=min(vals,default=0),max(vals,default=0)
            cl=look[x,a,b]
            tr=target(x,y,n,t)
            c=change(x,y,s)
            net+=c
            sweep=i//500+1
            phase=1+(sweep>10)+(sweep>30)
            k=(sweep,cl,path(x,y),tr,x,y,'empty' if not n else 'one' if authors==1 else 'many')
            v=joint[k]
            v['n']+=1
            v['moves']+=int(x!=y)
            v['steps']+=abs(x-y)
            v['g']+=max(c,0)
            v['e']+=max(-c,0)
            v['slots']+=n
            v['sources']+=authors
            if n and x in (2,6) and abs(t-n*x)==n:
                distance=abs(500*x-s)
                room=max(change(x,l,s) for l in range(1,8))
                opp.append((phase,x,n,authors,min(5,history[u]),4*distance//499,room//500,
                            a==b,'inner' if (t-n*x)*(x-4)<0 else 'outer',int(x!=y),
                            int((y-x)*(t-n*x)>0),int(tr in NEAR),int(tr.startswith('over')),
                            abs(y-x),c/SCALE,int((x-4)*(y-x)>0),int(path(x,y)=='in')))
            history[u]=history[u]+1 if x==y else 0
            s+=y-x
            cur[u]=[y,e['a']]
            if (i+1)%500==0:
                distinct=len(actors)
                actors.clear()
                snap=snapshot(cur)
                require(net==round(SCALE*(snapshots[-1][0]-snap[0])))
                snapshots.append(snap+[distinct])
                net=0
        require(not refs)
        def cache(tag,frame):
            for col,value in zip(K,key):
                frame[col]=value
            frame.to_csv(tmp/(tag+str(len(seen))+'.csv'),index=False,lineterminator='\n')
        cache('joint',pd.DataFrame([(*k,*(v[m] for m in M)) for k,v in joint.items()],
                                   columns=['sweep',*J,'x','y','diversity',*M]))
        cache('round',pd.DataFrame(snapshots,columns=['variance','msd','offset_sq',*[f'n{i}' for i in range(1,8)],'actors']).assign(sweep=range(61)))
        if key[-1]!='B0':
            cache('op',pd.DataFrame(opp,columns='stage x slots authors stable distance room uniform side move toward closer over step c outward inward'.split()))
        if len(seen)%6==0: print('verified',len(seen),flush=True)
    require(len(seen)==72)
    save('input',pd.DataFrame(pins,columns=K+['sealed_sha','initial_sha','event_sha','feed_sha']))

def save(tag,z):
    T.mkdir(exist_ok=True)
    z.to_csv(T/('core_'+tag+'.csv'),index=False,lineterminator='\n',float_format='%.12g')

if __name__=='__main__':
    if sys.flags.optimize: raise RuntimeError('enable checks')
    kinds()
    folder=Path(sys.argv[2])
    require(not folder.resolve().is_relative_to(HERE.parents[1]))
    folder.mkdir(parents=True,exist_ok=False)
    replay(Path(sys.argv[1]),folder)
