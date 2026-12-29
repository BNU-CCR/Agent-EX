"""Controlled replay: sealed 240 matched pairs, unseen sets and distinct A3.1 cards."""
import gzip
import json
import sys
from pathlib import Path
from hashlib import sha256

import pandas as pd

from sem import ac, cut, direction, emit, extract, move, sha
from placebo import pools, get_post
from sensitivity import excess as score


def check_bundle(group, levels, pool, j, receiver):
    if (len(set(group)) != len(group) or any(
            key not in pool or key[0] == receiver or key[1] >= j for key in group)
            or [pool[key][0] for key in group] != levels):
        raise ValueError("Invalid control: timing, exposure, duplicates or slot mismatch")


def summary(d):
    means = d.groupby('run')[['actual', 'fake']].mean()
    delta = means.actual - means.fake
    return dict(n=len(d), runs=len(means), actual=means.actual.mean(), fake=means.fake.mean(),
                delta=delta.mean(), pooled_actual=d.actual.mean(), pooled_fake=d.fake.mean(),
                pooled_delta=(d.actual-d.fake).mean(), positive=(delta>1e-12).sum(),
                negative=(delta < -1e-12).sum(), tie=(delta.abs()<=1e-12).sum())


def replace(v):
    return bool(v['before'] and v['after'] and v.get('new_argument') == v['after'])


def legacy(w, rows):
    by = {(e['meta']['card'],e['meta']['tag']): e['meta']
          for e in map(json.loads,(w/'segments.jsonl').read_bytes().splitlines())}
    assert len(by)==144 and len({e['pair'] for e in rows})==36
    out=[]
    for e in rows:
        a,b = [by[e['card'],tag] for tag in 'AB']
        strict = bool(e['claims'])
        assert strict == a['strict'] == b['strict'] == (e['codes']['C1_confirmed_joint']=='True')
        assert all(c['detail']['after_quote'] in e['a'] for c in e['claims'])
        new = e['after'].keys() - e['before'].keys()
        hit = bool(new & set().union(*e['posts']))
        row = dict(n=1, strict=int(strict), claims=len(e['claims']), rule=int(hit),
                   recovered=int(hit and strict), held=a['held'], c4=a['c4'],
                   direct=sum(c['trace']=='direct_match' for c in e['claims']),
                   paraphrase=sum(c['trace']=='clear_paraphrase' for c in e['claims']),
                   sources_gt1=sum(int(c['source_n'])>1 for c in e['claims']),
                   c2=int(e['codes']['C2_confirmed_joint']=='True'),
                   c2_joint=int(e['codes']['C2_joint']=='True'))
        for k in ['retained','paraphrased','reweighted','coexist','connector','replace']:
            x,y=[int(replace(s) if k=='replace' else s.get(k,0)>0) for s in [a,b]]
            row.update({k+'_A':x, k+'_B':y, k+'_both':x*y})
        out.append(dict(role=e['role'], path=move(e['x'],e['y']), **row))
    df=pd.DataFrame(out)
    assert (df.strict.sum(),df.claims.sum(),df.recovered.sum())==(25,39,11)
    metrics=list(row)
    results=[]
    for scope,g in [('all',df),('strict',df[df.strict==1])]:
        for axis in ['role','path']:
            for key,d in g.groupby(axis):
                results.append(dict(scope=scope,axis=axis,key=key,**d[metrics].sum().to_dict()))
    emit(pd.DataFrame(results),'legacy')


def evaluate(z, e, item, sealed):
    j,u,t=e['o'],e['u'],e['topic']
    event=z['events'][j]
    assert all(e[k]==event[k] for k in ['u','x','y','b','a'])
    real=list(map(tuple,item['real']))
    assert real==[(s['u'],s['o']) for s in event['f']] and real
    levels=[s['x'] for s in event['f']]
    for k,s in zip(real,event['f']):
        assert get_post(z,k,u)[:2]==(s['x'],s['t'])
    pool,_,info=pools(z,j)
    assert info==item['info']
    bundles=[list(map(tuple,g)) for g in item['global']['bundles']]
    assert len({frozenset(g) for g in bundles})==len(bundles)
    relaxed=item['global']['level']==1
    for g in bundles:
        check_bundle(g,levels,pool,j,u)
        if not relaxed:
            assert all((a[0]==b[0])==(c[0]==d[0]) for a,c in zip(real,g) for b,d in zip(real,g))
    texts=[[s['t'] for s in event['f']]]+[[pool[k][1] for k in g] for g in bundles]
    base=sealed['primary']
    assert all(base[k]==e[k] for k in ['before','after'])
    assert set(base['new'])==e['after'].keys()-e['before'].keys()
    x,y=e['x'],e['y']
    A,C=ac(x,y,levels)
    path=move(x,y)
    stratum={'fill':'fill','strong':'target','cross':'target'}.get(e['stratum'],'random')
    meta=dict(run=z['run'], pair=e['pair'], model=e['model'], topic=t, seed=e['seed'],
              cell=e['cell'][4:], stratum=stratum, path=path, A=A, C=C, groups=len(bundles),
              relaxed=int(relaxed), length=.8<=len(e['a'])/max(1,len(e['b']))<=1.2,
              covered=bool(e['before'] and e['after']))
    for mode in ['primary','strict','context']:
        if mode!='primary' and path!='in':
            continue
        def code(s):
            info=extract(t,s,mode=='strict')
            return {k:v for k,v in info.items() if k in cut(s,t)} if mode=='context' else info
        if mode=='context':
            b,a=code(e['b']),code(e['a'])
        else:
            b,a=sealed[mode]['before'],sealed[mode]['after']
        real_codes,*fake_codes=[[code(s) for s in g] for g in texts]
        if mode=='primary':
            assert real_codes==e['posts']
        actual=set().union(*real_codes)
        virtual=[set().union(*g) for g in fake_codes]
        dirs={v['direction'] for s in real_codes for k,v in s.items() if k not in b}
        for target in ['any','reverse','post_side']:
            if target=='post_side' and not path.startswith('cross'):
                continue
            if target=='reverse' and x==4:
                continue
            ref=y if target=='post_side' else x
            support=direction(b,ref)[0]&direction(a,ref)[0]
            new=a.keys()-b.keys()
            if target!='any':
                new &= direction(a,ref)[1]
            for history in [0,1]:
                old=set(e['prior']) if history else set()
                value=score(new,actual,virtual,old)
                if value is None:
                    continue
                yield dict(**meta,mode=mode,target=target,history=history,
                           actual=value[0],fake=value[1],new=int(bool(new-old)),
                           keep=int(bool(support)),coexist=int(bool(value[0] and support)),
                           mixed={1,-1}<=dirs,opportunity=any(d*(ref-4)<0 for d in dirs))


def aggregate(df):
    results=[]
    pairs=[]
    for (target,h),allrows in df.groupby(['target','history']):
        base=allrows[allrows['mode']=='primary']
        def collect(d,scope,key='all'):
            if d.empty:
                return
            results.append(dict(target=target,history=h,scope=scope,key=key,
                                hits=d.actual.sum(),groups=d.groups.sum(),new=d.new.sum(),
                                keep=d.keep.sum(),coexist=d.coexist.sum(),relaxed=d.relaxed.sum(),
                                **summary(d)))
        collect(base,'total')
        for path,g in base.groupby('path'):
            collect(g,'path',path)
            for s,d in g.groupby('stratum'):
                collect(d,'draw_'+s,path)
        for s,d in base.groupby('stratum'):
            collect(d,'draw_'+s)
        if target=='post_side':
            continue
        B=base[base.path=='in']
        for k in ['length','covered','mixed','opportunity']:
            collect(B[B[k]],'in',k)
        for m in ['context','strict']:
            collect(allrows[allrows['mode']==m],'in',m)
        for label,keys in [('six',['model','topic']),('seed',['seed']),('cell',['cell'])]:
            for k,g in B.groupby(keys):
                collect(g,label,'/'.join(map(str,k)))
        stay=base[base.path=='stay'].set_index('pair',verify_integrity=True)
        for label,d in [('B',B),('AB',B[B.A]),('ABC',B[B.A&B.C])]:
            if d.empty:
                continue
            g=d.set_index('pair',verify_integrity=True)
            s=stay.loc[g.index]
            assert g.run.equals(s.run)
            collect(g,'paired',label)
            collect(s,'paired',label+'_stay')
            contrast=g[['actual','fake']]-s[['actual','fake']]
            pairs.append(dict(target=target,history=h,scope=label,
                              **summary(contrast.assign(run=g.run))))
    emit(pd.DataFrame(results),'sample')
    emit(pd.DataFrame(pairs),'pairs')


def build(w):
    files=['pairs.jsonl','coded.jsonl','segments.jsonl','placebo_new.json']
    sig={k:sha(w/k) for k in files}
    assert sig['placebo_new.json']=='613e719214ec09ab310c796d558586ab449473e8802f02a2eea29b311597b63d'
    bundles=sorted(w.glob('placebo_sets_*.json'))
    sig['sets_sorted_sha256']=sha256(''.join(sha(p) for p in bundles).encode()).hexdigest()
    choices={d['run']:d['rows'] for d in (json.loads(p.read_bytes()) for p in bundles)}
    sealed=json.loads((w/'placebo_new.json').read_bytes())
    cards=list(map(json.loads,(w/'coded.jsonl').read_bytes().splitlines()))
    assert len(cards)==len({(e['run'],e['o']) for e in cards})==552
    legacy(w,[e for e in cards if e['sample']=='legacy'])
    data={(e['run'],e['o']):e for e in cards if e['sample']=='fresh'}
    pairs=list(map(json.loads,(w/'pairs.jsonl').read_bytes().splitlines()))
    assert len(data)==480 and len(pairs)==240 and len(choices)==len(bundles)==48
    for i,p in enumerate(pairs):
        c,s=[data[p['run'],p[role]] for role in ['change','stay']]
        assert c['pair']==s['pair']==i and c['stratum']==s['stratum']==p['slot']
        assert c['x']==s['x']==s['y'] and c['x']!=c['y'] and len(c['feed'])==len(s['feed'])
        assert all((c['o']<k)==(s['o']<k) for k in [5000,15000])
    out=[]
    for p in sorted((w/'runs').glob('*B[12].json.gz')):
        assert sha(p)==(w/(p.name[:-8]+'.sha256')).read_text().strip()
        z=json.loads(gzip.decompress(p.read_bytes()))
        run=z['run']
        for i,item in choices.pop(run).items():
            e=data.pop((run,int(i)))
            out.extend(evaluate(z,e,item,sealed[run][i]))
    assert not data and not choices
    df=pd.DataFrame(out)
    base=df[(df['mode']=='primary')&(df.target=='any')&(df.history==0)]
    assert len(base)==480 and base.groups.sum()==9576 and base.actual.sum()==69
    assert abs(summary(base)['delta']-.07453869)<1e-8
    aggregate(df)
    emit(pd.DataFrame([sig]),'seals')


if __name__=='__main__':
    assert __debug__
    build(Path(sys.argv[1]))
