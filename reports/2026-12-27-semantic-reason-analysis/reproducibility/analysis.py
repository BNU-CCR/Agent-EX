"""Local only: build a sealed sample, code texts separately, join after extraction."""
from collections import Counter,defaultdict
import sys,re,random,json,gzip
from pathlib import Path
import networkx as nx
import pandas as pd
from claims import extract,SOC,BOOK
from restore import sha
HERE=Path(__file__).resolve().parents[1]
T=HERE/'tables'

def div(a,b): return a/b if b else None
def quality(a,b):
    assert len(a)==len(b)
    n=len(a);x=sum(a);y=sum(b);z=sum(i and j for i,j in zip(a,b))
    obs=n-x-y+2*z;exp=x*y+(n-x)*(n-y)
    return dict(n=n,both=z,a_only=x-z,b_only=y-z,neither=n-x-y+z,positive=div(2*z,x+y),
                agreement=div(obs,n),kappa=div(obs*n-exp,n*n-exp) if min(x,y,n-x,n-y)>=3 else None)
def move(x,y):
    if x==y:return 'stay'
    if x==4:return 'from_mid'
    if y==4:return 'to_mid'
    return ('cross_' if (x-4)*(y-4)<0 else '')+('equal' if abs(x-4)==abs(y-4) else 'in' if abs(x-4)>abs(y-4) else 'out')
def major(levels,x,y,weights=None):
    c=Counter()
    for i,t in enumerate(levels):c[t]+=weights[i] if weights else 1
    if not c or 2*max(c.values())<=sum(c.values())+1e-8:return 'none'
    m=c.most_common(1)[0][0]
    return 'already' if x==m else 'still' if x==y else 'toward' if abs(y-m)<abs(x-m) else 'away' if abs(y-m)>abs(x-m) else 'equal'
def candidates(before,posts):
    return {k:[j for j,s in enumerate(posts) if k in s] for k in sorted(set().union(*posts)-set(before))}
def motion_count(units,x):
    c=Counter((x-4)*v['direction'] for v in units.values())
    return [sum(n for t,n in c.items() if t>0),sum(n for t,n in c.items() if t<0),c[0],len(units)]
def save(path,items):
    with path.open('x',encoding='utf8') as g:
        for item in items:print(json.dumps(item,ensure_ascii=False),file=g)
    print(path.name,sha(path))
def prepare(w,root):
    sys.path.insert(0,str(HERE.parent/'2026-12-27-social-identity-analysis/reproducibility'))
    import sem_identity as old
    cards=old.build(root)
    by=defaultdict(dict)
    for c in cards:by[c['run']][c['ordinal']]=('legacy',c['pair'],c['role'],'original',c['card_id'])
    for j,p in enumerate(map(json.loads,(w/'pairs.jsonl').read_bytes().splitlines())):
        for role in ['change','stay']:
            o=p[role];assert o not in by[p['run']]
            by[p['run']][o]=('fresh',j,role,p['slot'],'')
    data=[]
    for path in sorted((w/'runs').glob('*.json.gz')):
        assert sha(path)==(w/(path.name[:-8]+'.sha256')).read_text().strip()
        z=json.load(gzip.open(path));run=z['run']
        if run not in by:continue
        G=nx.Graph();G.add_nodes_from(sorted(z['initial']));G.add_edges_from(sorted(tuple(sorted(e)) for e in z['edges']))
        cm={u:j for j,group in enumerate(nx.community.louvain_communities(G,seed=20261210)) for u in group}
        hist=defaultdict(set);grp=z['groups'];m=sum(v[0] for v in z['initial'].values())
        for o,e in enumerate(z['events']):
            u=e['u'];x=e['x'];y=e['y']
            if o in by[run]:
                sample,pair,role,slot,cid=by[run][o]
                assert (x!=y)==(role=='change') and e['f']
                dv=(y*y-x*x)/500-((m+y-x)**2-m*m)/250000
                data.append(dict(sample=sample,pair=pair,role=role,stratum=slot,card=cid,run=run,o=o,u=u,dv=dv,x=x,y=y,b=e['b'],a=e['a'],feed=[v|dict(ingroup=grp[v['u']]==grp[u],inside=cm[u]==cm[v['u']]) for v in e['f']],model=z['model'],topic=z['topic'],seed=z['seed'],cell=z['cell'],history=sorted(hist[u])))
            hist[u].add(e['b']);hist[u].add(e['a']);hist[u].update(s['t'] for s in e['f']);m+=y-x
    assert len(data)==552
    rng=random.Random(20261227)
    for stage in ['reasons','posts','history']:
        docs=[(e['topic'],txt) for e in data for txt in ([e['a'],e['b']] if stage=='reasons' else [s['t'] for s in e['feed']] if stage=='posts' else e['history'])]
        rng.shuffle(docs)
        coded={(t,s):extract(t,s) for t,s in docs}
        save(w/(stage+'_lock.jsonl'),([t,s,v] for (t,s),v in coded.items()))
        for e in data:
            t=e['topic']
            if stage=='reasons':e.update(before=coded[t,e['b']],after=coded[t,e['a']])
            elif stage=='posts':e.update(posts=[coded[t,s['t']] for s in e['feed']])
            else:e.update(prior=sorted(set().union(*(coded[t,s] for s in e.pop('history')))))
    for c in cards:
        a=next(e for e in data if e['card']==c['card_id'])
        assert a['b']==c['text']['before_reason'] and a['a']==c['text']['after_reason']
        assert [s['t'] for s in a['feed']]==[s['text'] for s in c['text']['feed']]
        a.update(claims=c['claims'],codes=c['codes'])
    save(w/'coded.jsonl',data)
if __name__=='__main__':prepare(*map(Path,sys.argv[1:]))
