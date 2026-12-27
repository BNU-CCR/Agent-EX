from compare import *
from placebo import get_post
from functools import lru_cache
def excess(new,real,fakes,prior):
    if not fakes:return None
    k=new-prior
    return int(bool(k&real)),sum(bool(k&s) for s in fakes)/len(fakes)

@lru_cache(maxsize=60000)
def cut(t,topic):
    return {k for k,s in extract(topic,t).items() if s['use']=='assert' and not re.search('不代表|不意味|否认|未必|并非|不能|不应|反对|不一定|不赞同|不再|无法|难以|是否|不会|不是|没有|并不|不支持|不认同',t[max(0,s['start']-10):s['end']])}

def rebuild(w):
    data={(e['run'],e['o']):e for e in map(json.loads,(w/'coded.jsonl').read_bytes().splitlines()) if e['sample']=='fresh'}
    choices={z['run']:z['rows'] for z in (json.loads(p.read_bytes()) for p in w.glob('placebo_sets_*.json'))}
    out=[]
    for p in sorted((w/'runs').glob('*B[12].json.gz')):
        assert sha(p)==(w/(p.name[:-8]+'.sha256')).read_text().strip()
        z=json.load(gzip.open(p));run=z['run'];t=z['topic']
        @lru_cache(None)
        def common(s):return set(extract(t,s))
        for j,r in choices[run].items():
            e=data.pop((run,int(j)));groups=[r['real']]+r['global']['bundles']
            assert all(o<int(j) for g in groups for u,o in g)
            assert r['real']==[[s['u'],s['o']] for s in e['feed']]
            posts=[[get_post(z,tuple(s),e['u'])[1] for s in group] for group in groups]
            for mode in ['basic','exclude_history','positive_context','no_old_or_ambiguous']:
                alt=mode in ['positive_context','no_old_or_ambiguous']
                old=set(e['prior']) if mode in ['exclude_history','no_old_or_ambiguous'] else set()
                new=(cut(e['a'],t) if alt else set(e['after']))-set(e['before'])
                actual,*control=[set().union(*(cut(s,t) if alt else common(s) for s in group)) for group in posts]
                delta=excess(new,actual,control,old)
                if delta is not None:
                    out.append(dict(mode=mode,model=e['model'],topic=t,seed=e['seed'],role=e['role'],motion=move(e['x'],e['y']),run=run,real=delta[0],fake=delta[1],diff=delta[0]-delta[1]))
    assert not data
    rows=[]
    for mode,g in pd.DataFrame(out).groupby('mode'):
        for k,key,u in split(g,['all','model','topic','seed','role','motion']):
            a=u.groupby('run')[['real','fake','diff']].mean()
            rows.append(dict(mode=mode,axis=k,key=key,n=len(u),runs=len(a),hits=u.real.sum(),real=a.real.mean(),background=a.fake.mean(),delta=a['diff'].mean(),positive=sum(a['diff']>0),negative=sum(a['diff']<0)))
    assert rows[0]['n']==480 and rows[0]['hits']==69
    export('history',rows)
if __name__=='__main__':rebuild(Path(sys.argv[1]))
