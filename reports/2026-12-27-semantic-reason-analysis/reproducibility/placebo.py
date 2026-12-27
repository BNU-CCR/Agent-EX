"""Offline matched sample. Only aggregate tables leave the controlled directory."""
import csv
import gzip
import json
import random
import sys
from collections import Counter, defaultdict, namedtuple
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEED = 20261227
AXES = ('model','topic','seed','cell')
Row = namedtuple("Row","i u x y phase kind stances authors stable chars post_chars")


def rows(run, excluded):
    cohort = []
    stable = Counter()
    for i, e in enumerate(run['events']):
        x, y, u, f = e['x'], e['y'], e['u'], e['f']
        kind = ("stay" if x == y else "cross" if (x-4)*(y-4)<0 else "center" if x==4
                else "strong" if abs(y-4)>abs(x-4) else "in")
        if i not in excluded and f:
            cohort.append(Row(i,u,x,y,int(i>=5000)+int(i>=15000),kind,
                              tuple(sorted(p['x'] for p in f)),len({p['u'] for p in f}),
                              min(stable[u],5),len(e['b']),sum(len(p.get('t','')) for p in f)))
        stable[u] = stable[u]+1 if kind == "stay" else 0
    return cohort


def index(records):
    stays = defaultdict(list)
    for r in records:
        if r.kind == 'stay':
            stays[r.phase,r.x,len(r.stances)].append(r)
    return stays


def count(records):
    stays = index(records)
    out = {(n,k):dict(change=0,support=0) for n in range(3)
           for k in ('cross','strong','in','center')}
    for r in records:
        if r.kind != 'stay':
            row = out[r.phase,r.kind]
            row['change'] += 1
            row['support'] += bool(stays[r.phase,r.x,len(r.stances)])
    return out


def distance(r,s):
    dr = abs(r.i//500-s.i//500)
    exact = r.stances == s.stances
    authors = r.authors == s.authors
    band = (0 if dr<=2 and exact and authors else 1 if dr<=2 and exact else
            2 if exact and authors else 3 if exact else 4 if dr<=2 else 5)
    penalty = (abs(r.stable-s.stable)/5 + abs(r.chars-s.chars)/80 +
               abs(r.post_chars-s.post_chars)/(80*len(r.stances)) +
               abs(r.i-s.i)/1000 + abs(r.authors-s.authors))
    return band,sum(abs(a-b) for a,b in zip(r.stances,s.stances)),penalty,r.u!=s.u


def sample(records, seed):
    rng = random.Random(seed)
    stays = index(records)
    possible = [r for r in records if r.kind!='stay' and stays[r.phase,r.x,len(r.stances)]]
    rng.shuffle(possible)
    used = set()
    matches = []
    slots = [('early',lambda r:r.phase==0),('middle',lambda r:r.phase==1),
             ('late',lambda r:r.phase==2),('strong',lambda r:r.kind=='strong'),
             ('cross',lambda r:r.kind=='cross')]
    for slot, condition in slots:
        for targeted in (True,False):
            for r in possible:
                if r.i in used or (targeted and not condition(r)):
                    continue
                options = [s for s in stays[r.phase,r.x,len(r.stances)] if s.i not in used]
                if options:
                    rng.shuffle(options)
                    s = min(options,key=lambda s:distance(r,s))
                    used.update([r.i,s.i])
                    matches.append((slot if targeted else 'fill',r,s))
                    break
            else:
                continue
            break
    return matches


def draw(d,tags,records,pairs,diagnostics):
    matches = sample(records,str(SEED)+'|'+d['run'])
    metrics = Counter(dict(n=len(matches),same_receiver=0,exact=0,authors_equal=0,
                           round_gap=0,stable_gap=0,before_gap=0,feed_gap=0,slots=0))
    for slot,c,s in matches:
        pairs.append(dict(run=d['run'],change=c.i,stay=s.i,slot=slot))
        metrics.update(dict(same_receiver=int(c.u==s.u),exact=int(c.stances==s.stances),
                            authors_equal=int(c.authors==s.authors),round_gap=abs(c.i//500-s.i//500),
                            stable_gap=abs(c.stable-s.stable),before_gap=abs(c.chars-s.chars),
                            feed_gap=abs(c.post_chars-s.post_chars),slots=len(c.stances)))
    kinds = Counter(r.kind for _,r,_ in matches)
    bands = Counter(distance(r,s)[0] for _,r,s in matches)
    diagnostics.append(dict(**tags,**metrics,
                            **{k:kinds[k] for k in ('in','strong','cross','center')},
                            **{'band'+str(k):bands[k] for k in range(6)},
                            **{'phase'+str(k):sum(r.phase==k for _,r,_ in matches) for k in range(3)},
                            **{'slot_'+k:sum(slot==k for slot,_,_ in matches)
                               for k in ('early','middle','late','strong','cross','fill')}))



def write(name, rows):
    path = ROOT/'tables'/('placebo_'+name+'.csv')
    path.parent.mkdir(exist_ok=True)
    with path.open('w',encoding='utf-8-sig',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def runs(work):
    paths = sorted((work/'runs').glob('*.json.gz'))
    seen, keys = set(), set()
    for path in paths:
        if 'B0' in path.name:
            continue
        with gzip.open(path,'rt',encoding='utf-8') as f:
            d = json.load(f)
        tags = {k:d[k] for k in AXES}
        key = tuple(tags.values())
        assert len(d['events']) == 30000 and d['run'] not in seen and key not in keys
        assert d['cell'].endswith(('B1','B2'))
        seen.add(d['run'])
        keys.add(key)
        yield d,tags
    assert len(keys)==48


def pools(d, idx):
    """Post identity is (author, publication ordinal) within a single run."""
    u = d['events'][idx]['u']
    peers = {b if a == u else a for a,b in d['edges'] if u in (a,b)}
    groups = d['groups']
    same = lambda v: groups[v] == groups[u]
    cursor = -2
    seen, ids = set(), set()
    pool = {(v,-1):(x,t,same(v)) for v,(x,t) in d['initial'].items() if v!=u}
    own = 1
    for i in range(idx+1):
        e = d['events'][i]
        if e['u']==u:
            for p in e['f']:
                key = p['u'],p['o']
                assert p['id'] not in ids and key not in seen and key in pool and p['o']<i
                assert p['u'] in peers and p['o']>cursor
                ids.add(p['id'])
                seen.add(key)
            if i<idx:
                cursor = i
        elif e['p']:
            pool[e['u'],i] = (e['y'],e['a'],same(e['u']))
        if i<idx and e['p'] and e['u']==u:
            own += 1
    for key in seen:
        del pool[key]
    eligible = {k:v for k,v in pool.items() if k[0] in peers and k[1]>cursor}
    return pool,eligible,dict(own=own,seen=len(seen),pool=len(pool),neighbors=len(eligible))


def controls(real, posts, idx, seed):
    """Top 20 unique bundles. Exhaustive ordered DFS with a monotone cost bound."""
    rng = random.Random(seed)
    def stage(o):
        return -1 if o<0 else int(o>=5000)+int(o>=15000)
    def cost(r,k):
        _,t,g = posts[r]
        _,v,h = posts[k]
        return (abs(r[1]-k[1])/500 + abs(len(t)-len(v))/60 + .5*(g!=h)
                + .5*(stage(r[1])!=stage(k[1])) + rng.random()*.35)
    pool = [k for k in posts if k not in real and k[1]<idx]
    options = {r:sorted((cost(r,k),k) for k in pool if posts[k][0]==posts[r][0]) for r in real}
    if any(not v for v in options.values()):
        return [],None
    targets = sorted(real,key=lambda r:len(options[r]))
    for level in (0,1):
        best = {}
        def visit(j,score,chosen,authors):
            if j==len(targets):
                key = tuple(sorted(chosen))
                if key not in best or best[key][0]>score:
                    best[key] = (score,tuple(chosen[targets.index(r)] for r in real))
                if len(best)>20:
                    del best[max(best,key=best.get)]
                return
            r = targets[j]
            for delta,k in options[r]:
                if len(best)==20 and score+delta>=max(best.values())[0]:
                    break
                if k in chosen:
                    continue
                if level == 0:
                    if r[0] in authors and authors[r[0]]!=k[0]:
                        continue
                    if r[0] not in authors and k[0] in authors.values():
                        continue
                visit(j+1,score+delta,chosen+[k],{**authors,r[0]:k[0]})
        visit(0,0,[],{})
        if best:
            return [v for _,v in sorted(best.values())],level
    return [],None


def measure(new, exposed, direct):
    hits = new & exposed
    return int(bool(hits)),len(hits),len(hits)/len(new) if new else None,len(hits&direct) if new else None



def grams(t,k):
    s = ''.join(c for c in t.casefold() if c.isalnum())
    return {s[i:i+k] for i in range(len(s)-k+1)}


def close(a,b):
    x,y = grams(a,3),grams(b,3)
    return a==b or bool(x|y) and len(x&y)>=.8*len(x|y)


def reduce_runs(rows):
    from statistics import mean
    a,b = (mean(float(r[k]) for r in rows) for k in ('real','virtual'))
    diff = [float(r['real'])-float(r['virtual']) for r in rows]
    return dict(runs=len(rows),n=sum(int(r['n']) for r in rows),real=a,virtual=b,diff=a-b,
                pos=sum(x>1e-10 for x in diff),neg=sum(x< -1e-10 for x in diff),
                zero=sum(abs(x)<=1e-10 for x in diff),lo=min(diff),hi=max(diff))


def summarize(data):
    if not data:
        return None
    n = sum(t[0] for t in data)
    a,b = [sum(t[j] for t in data)/n for j in [1,2]]
    return dict(n=n,real=a,virtual=b,diff=a-b)



def one_group(bundle, codes, texts, before, after, post_reason, common):
    new = after.keys()-before.keys()
    exposed = set().union(*(codes[k].keys() for k in bundle))
    def fragment(t,info):
        return grams(t[info['start']:info['end']],8)
    direct = {c for c in new&exposed if any(c in codes[k] and
              fragment(post_reason,after[c])&fragment(texts[k],codes[k][c]) for k in bundle)}
    any_hit,hits,_,_ = measure(new,exposed,direct)
    return dict(any=any_hit,hits=hits,opp=len(exposed-before.keys()),
                direct=len(direct),other=hits-len(direct),common=len(new&exposed&common),
                rare=len(new&exposed-common))


def keys(work):
    ids = defaultdict(dict)
    for line in (work/'pairs.jsonl').read_text(encoding='utf8').splitlines():
        obj = json.loads(line)
        for side in ('change','stay'):
            rid,i = obj['run'],obj[side]
            assert i not in ids[rid]
            ids[rid][i] = dict(slot=obj['slot'],side=side)
    assert len(ids)==48
    return ids


def freeze(work):
    from claims import extract
    from hashlib import sha256
    selected = keys(work)
    saved = {}
    for d,tags in runs(work):
        rid = d['run']
        out = saved[rid] = {}
        for i,meta in selected[rid].items():
            e = d['events'][i]
            record = out[i] = dict(**meta)
            for strict in (False,True):
                b,a = [extract(d['topic'],e[k],strict=strict) for k in ('b','a')]
                record['strict' if strict else 'primary'] = dict(before=b,after=a,new=sorted(a.keys()-b.keys()))
    payload = json.dumps(saved,ensure_ascii=False,sort_keys=True).encode()
    path = work/'placebo_new.json'
    path.write_bytes(payload)
    print("Frozen:",sum(map(len,saved.values())),sha256(payload).hexdigest())


def get_post(d,key,receiver):
    u,o = key
    if o == -1:
        x,t = d['initial'][u]
    else:
        e = d['events'][o]
        assert e['p'] and e['u']==u
        x,t = e['y'],e['a']
    return x,t,d['groups'][u]==d['groups'][receiver]


def generate(work):
    selected = json.loads((work/'placebo_new.json').read_text(encoding='utf8'))
    for d,tags in runs(work):
        rid = d['run']
        dest = work/('placebo_sets_'+'-'.join(str(v) for v in tags.values())+'.json')
        if dest.exists():
            prev = json.loads(dest.read_text(encoding='utf8'))
            assert prev['run']==rid and prev['rows'].keys()==selected[rid].keys()
            continue
        rows = {}
        for event in selected[rid]:
            idx = int(event)
            e = d['events'][idx]
            full,near,info = pools(d,idx)
            real = [(p['u'],p['o']) for p in e['f']]
            assert len(set(real))==len(real)
            signed = {k:get_post(d,k,e['u']) for k in real}
            assert all(signed[k][:2]==(p['x'],p['t']) for k,p in zip(real,e['f']))
            item = rows[event] = dict(real=real,info=info)
            for name,pool in [('global',full),('neighbor',near)]:
                bundles,level = controls(real,{**signed,**pool},idx,
                                         '|'.join([str(SEED),rid,event,name]))
                item[name] = dict(bundles=bundles,level=level)
                assert all(set(group)<=pool.keys() and len(group)==len(set(group))==len(real)
                           for group in bundles)
        dest.write_text(json.dumps(dict(run=rid,rows=rows)),encoding='utf8')
        print('Matched:',*tags.values(),flush=True)



def metrics(out,names,real,fakes,nnew,ncommon):
    if not fakes:
        return
    from statistics import mean
    for name in names:
        def add(suffix,k,n):
            if n:
                out[name+suffix].append((n,real[k],mean(g[k] for g in fakes)))
        add('','any',1)
        if name in ('primary','test','strict','change','stay','random','targeted'):
            add('_with_new','any',int(nnew>0))
            add('_count','hits',1)
            add('_items','hits',nnew)
            add('_common','common',ncommon)
            add('_rare','rare',nnew-ncommon)
            add('_direct','direct',nnew)
            add('_other','other',nnew)
            add('_opportunities','opp',1)


def diagnostics(record,posts,real,bundles,idx):
    from statistics import mean
    record['groups'] += len(bundles)
    if not bundles:
        record['missing'] += 1
        record['missing_slots'] += len(real)
        record['missing_round'] += idx//500+1
        return
    record['matched'] += 1
    record['complete'] += len(bundles)==20
    record['slots'] += len(real)
    def mean_age(g):
        return mean((idx-k[1])/500 for k in g)
    def mean_size(g):
        return mean(len(posts[k][1]) for k in g)
    def same(g):
        return mean(posts[k][2] for k in g)
    def authors(g):
        return len({k[0] for k in g})
    for k,fn in [('age',mean_age),('chars',mean_size),('same',same),('authors',authors)]:
        record[k+'_real'] += fn(real)
        record[k+'_virtual'] += mean(fn(g) for g in bundles)
        record[k+'_abs'] += mean(abs(fn(g)-fn(real)) for g in bundles)


def totals():
    fields = ('groups matched missing missing_slots missing_round complete slots relaxed '
              'own seen pool neighbors candidate_events with_new nnew positive negative tie '
              'without_new missing_change missing_with_new change near_removed opportunity_groups '
              'same_text_removed')
    counter = Counter({k:0 for k in fields.split()})
    for k in ['age','chars','same','authors']:
        counter.update({k+s:0 for s in ('_real','_virtual','_abs')})
    return counter


def score(work):
    from claims import extract
    selected = json.loads((work/'placebo_new.json').read_text(encoding='utf8'))
    data,balance = [],[]
    for d,tags in runs(work):
        rid = d['run']
        path = work/('placebo_sets_'+'-'.join(str(v) for v in tags.values())+'.json')
        linked = json.loads(path.read_text(encoding='utf8'))
        assert linked['run']==rid and linked['rows'].keys()==selected[rid].keys()
        groups = {}
        records = {}
        for event,item in linked['rows'].items():
            real = tuple(map(tuple,item['real']))
            u = d['events'][int(event)]['u']
            for name in ['global','neighbor']:
                bundles = [tuple(map(tuple,g)) for g in item[name]['bundles']]
                groups[event,name] = real,bundles,item[name]['level']
                for bundle in [real]+bundles:
                    for k in bundle:
                        records[event,k] = get_post(d,k,u)
        texts = sorted({v[1] for v in records.values()} | {v[1] for v in d['initial'].values()})
        random.Random(str(SEED)+'|blind|'+rid).shuffle(texts)
        scores = defaultdict(list)
        diag = {k:totals() for k in ('global','neighbor')}
        kept = []
        for method in ('primary','strict'):
            blind = {t:extract(d['topic'],t,strict=method=='strict') for t in texts}
            freq = Counter(k for _,t in d['initial'].values() for k in blind[t])
            common = {k for k,v in freq.items() if v>=50}
            for (event,name),(real,bundles,level) in groups.items():
                if method=='strict' and name!='global':
                    continue
                idx = int(event)
                e = d['events'][idx]
                meta = selected[rid][event]
                frozen = meta[method]
                new = set(frozen['new'])
                nnew,ncommon = len(new),len(new&common)
                allsets = [real]+bundles
                posts = {k:records[event,k] for g in allsets for k in g}
                ts = {k:post[1] for k,post in posts.items()}
                codes = {k:blind[t] for k,t in ts.items()}
                a,*vs = [one_group(g,codes,ts,frozen['before'],frozen['after'],e['a'],common)
                         for g in allsets]
                kept.append(dict(i=idx,pool=name,method=method,nnew=nnew,real=a,fakes=vs,
                                 keys_by_source=[{str(k):codes[k] for k in g} for g in allsets]))
                if method=='strict':
                    metrics(scores,['strict'],a,vs,nnew,ncommon)
                    continue
                q = diag[name]
                info = linked['rows'][event]['info']
                q.update(info)
                q['candidate_events'] += info['pool' if name=='global' else 'neighbors']>0
                q['relaxed'] += level==1
                q['change'] += meta['side']=='change'
                diagnostics(q,posts,real,bundles,idx)
                if not vs:
                    q['missing_change'] += meta['side']=='change'
                    q['missing_with_new'] += bool(nnew)
                    continue
                q['with_new'] += bool(nnew)
                q['without_new'] += not nnew
                q['nnew'] += nnew
                delta = a['any']*len(vs)-sum(v['any'] for v in vs)
                q['positive' if delta>0 else 'negative' if delta<0 else 'tie'] += 1
                if name=='neighbor':
                    metrics(scores,['neighbor'],a,vs,nnew,ncommon)
                    continue
                strata = ['primary',meta['side'],'slot_'+meta['slot'],
                          'phase'+str(int(idx>=5000)+int(idx>=15000))]
                if meta['slot'] in ('early','middle','late'):
                    strata.append('random')
                elif meta['slot']!='fill':
                    strata.append('targeted')
                if level==0:
                    strata.append('authors_exact')
                metrics(scores,strata,a,vs,nnew,ncommon)
                equal = [v for v in vs if v['opp']==a['opp']]
                q['opportunity_groups'] += len(equal)
                metrics(scores,['opportunity'],a,equal,nnew,ncommon)
                unique = [v for v,g in zip(vs,bundles) if not any(close(ts[k],ts[r]) for k in g for r in real)]
                q['near_removed'] += len(vs)-len(unique)
                q['same_text_removed'] += sum(any(ts[k]==ts[r] for k in g for r in real) for g in bundles)
                metrics(scores,['dedup'],a,unique,nnew,ncommon)
        for key,vals in scores.items():
            data.append(dict(**tags,metric=key,**summarize(vals)))
        for key,q in diag.items():
            balance.append(dict(**tags,universe=key,**q))
        with gzip.open(work/(path.stem.replace('sets','score')+'.json.gz'),'wt',encoding='utf8') as f:
            json.dump(kept,f)
    write('balance',balance)
    write('run',data)
    aggregate()



def figure(rows):
    labels = {'all':'全部事件','retirement':'延迟退休','genai-net-job-loss':'AI 净就业',
              'gm-market-support':'转基因准入','change':'改档','stay':'维持',
              'random':'分期随机','targeted':'方向定向','opportunity':'机会数相同',
              'dedup':'去近重复','strict':'严格规则'}
    plotted = []
    for row in rows:
        if row['metric']=='primary' and row['axis'] in ('all','model','topic','seed'):
            plotted.append((row['value'],row))
        if row['axis']=='all' and row['metric'] in labels:
            plotted.append((row['metric'],row))
    order = ['all','change','stay','random','targeted','Qwen','Gemma','retirement',
             'gm-market-support','genai-net-job-loss','20261201','20261202','opportunity','dedup','strict']
    plotted.sort(key=lambda item:order.index(item[0]) if item[0] in order else len(order))
    h = len(plotted)*45+204
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="980" height="{h}" viewBox="0 0 980 {h}">',
           '<rect width="100%" height="100%" fill="#fff"/>',
           '<g font-family="Microsoft YaHei, Noto Sans CJK SC, sans-serif" fill="#172f43">']
    def text(x,y,v,size=16,color='#172f43',anchor='start'):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{v}</text>')
    text(26,42,'新增命题与展示对应：真实展示和未见历史帖',25)
    text(26,77,'每事件至少一项命中；先对虚拟组取均值，再按事件、运行依次等权。',16)
    for x,label,color in [(130,'事件数','#172f43'),(689,'真实 %','#156c68'),(798,'背景 %','#9c4d29'),(929,'差（百分点）','#172f43')]:
        text(x+60 if x==130 else x,115,label,15,color,'end')
    limit = max(10,int(max(max(r['real'],r['virtual']) for _,r in plotted)*10+1)*10)
    for tick in range(0,limit+1,10):
        x = 235+365*tick/limit
        text(x,115,str(tick)+'%',13,'#54697c','middle')
        svg.append(f'<path d="M{x} 122 V{h-74}" stroke="#d4e0e6"/>')
    for j,(k,r) in enumerate(plotted):
        y = 148+45*j
        text(26,y+5,labels.get(k,k))
        text(190,y+5,r['n'],16,anchor='end')
        x1,x2 = (235+365*r[m]*100/limit for m in ('real','virtual'))
        svg.append(f'<path d="M{x1} {y} H{x2}" stroke="#a3b6c3" stroke-width="4"/>')
        for x,t,c,kx in [(x1,'real','#156c68',689),(x2,'virtual','#9c4d29',798)]:
            svg.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}" stroke="#fff"/>')
            text(kx,y+5,f"{r[t]*100:.1f}",16,c,'end')
        text(929,y+5,f"{r['diff']*100:+.1f}",16,anchor='end')
    text(26,h-33,'同一事件内配对。未识别到新增的事件双边计零；背景命中不是采纳；两枚图种子。',15)
    return '\n'.join(svg+['</g></svg>',''])


def aggregate():
    with (ROOT/'tables/placebo_run.csv').open(encoding='utf-8-sig') as f:
        data = list(csv.DictReader(f))
    groups = defaultdict(list)
    for row in data:
        groups[row['metric'],'all','all'].append(row)
        if row['metric'] in ('primary','change','stay','random','targeted','opportunity','strict','dedup'):
            for axis in AXES:
                groups[row['metric'],axis,row[axis]].append(row)
            groups[row['metric'],'model_topic',row['model']+'_'+row['topic']].append(row)
            groups[row['metric'],'identity',row['cell'].split('-')[1]].append(row)
            groups[row['metric'],'network',row['cell'].split('-')[2]].append(row)
    out = []
    for (metric,axis,value),rows in groups.items():
        out.append(dict(metric=metric,axis=axis,value=value,**reduce_runs(rows)))
    write('summary',out)
    path = ROOT/'figures/placebo.svg'
    path.parent.mkdir(exist_ok=True)
    path.write_text(figure(out),encoding='utf-8',newline='\n')
    print(next(r for r in out if r['metric']=='primary' and r['axis']=='all'))



def opposite(a,b):
    return (a.x==b.x and a.stances==b.stances and a.phase==b.phase and
            (a.y-a.x)*(b.y-b.x)<0 and abs(a.i//500-b.i//500)<=2)


def competing(e):
    directions = {v['direction'] for doc in e['posts'] for k,v in doc.items()
                  if k not in e['before'] and v['use']=='assert'}
    return {-1,1}<=directions


def contrast(work):
    eligible = defaultdict(dict)
    old = defaultdict(set)
    for e in map(json.loads,(work/'coded.jsonl').read_text(encoding='utf8').splitlines()):
        if e['sample']=='fresh':
            eligible[e['run']][e['o']] = e
        else:
            old[e['run']].add(e['o'])
    matched = keys(work)
    output = []
    for d,tags in runs(work):
        rid = d['run']
        coded = eligible[rid]
        assert coded.keys()==matched[rid].keys()
        records = rows(d,old[rid])
        index = {r.i:r for r in records}
        changes = [r for r in records if r.kind!='stay']
        def hit(e):
            return bool((e['after'].keys()-e['before'].keys()) & set().union(*e['posts']))
        record = dict(exact_pairs=0,exact_change=0,exact_stay=0,exact_both=0,
                      opposite=0,competitive_stay=0,competitive_stay_hit=0,
                      competitive_change=0,competitive_change_hit=0)
        for i,e in coded.items():
            r = index[i]
            if competing(e):
                key = 'competitive_'+e['role']
                record[key] += 1
                record[key+'_hit'] += hit(e)
            if e['role']!='change':
                continue
            record['opposite'] += any(opposite(r,t) for t in changes)
            other = next(v for v in coded.values() if v['pair']==e['pair'] and v['role']=='stay')
            if r.stances==index[other['o']].stances:
                record['exact_pairs'] += 1
                record['exact_change'] += hit(e)
                record['exact_stay'] += hit(other)
                record['exact_both'] += hit(e) and hit(other)
        output.append(dict(**tags,**record))
    write('contrast',output)
    print({k:sum(r[k] for r in output) for k in record})



def main(mode,work,old):
    exclude = defaultdict(set)
    for row in map(json.loads, old.read_text(encoding='utf-8-sig').splitlines()):
        exclude[row['run']].add(int(row['ordinal']))
    hit = 0
    census, pairs, diagnostics = [], [], []
    for d,tags in runs(work):
        excluded = exclude[d['run']]
        hit += len(excluded)
        records = rows(d,excluded)
        for (phase,kind), vals in count(records).items():
            census.append(dict(**tags,phase=phase,kind=kind,**vals))
        if mode == 'draw':
            draw(d,tags,records,pairs,diagnostics)
    assert sum(map(len,exclude.values()))==72
    print("Old cards excluded on panel:",hit)
    if mode == 'census':
        write('support',census)
        for phase in range(3):
            for k in ('cross','strong','in','center'):
                v = [r['support'] for r in census if r['phase']==phase and r['kind']==k]
                print(phase,k,sum(v),sum(bool(i) for i in v))
    elif mode == 'draw':
        write('sample',diagnostics)
        print("Pairs:",len(pairs),Counter(r['slot'] for r in pairs))
        (work/'pairs.jsonl').write_text(''.join(json.dumps(r)+'\n' for r in pairs),encoding='utf-8')
    else:
        raise ValueError("census or draw")


if __name__ == '__main__':
    if sys.argv[1] in ('census','draw'):
        main(sys.argv[1],Path(sys.argv[2]),Path(sys.argv[3]))
    elif sys.argv[1]=='freeze':
        freeze(Path(sys.argv[2]))
    elif sys.argv[1]=='generate':
        generate(Path(sys.argv[2]))
    elif sys.argv[1]=='score':
        score(Path(sys.argv[2]))
    elif sys.argv[1]=='contrast':
        contrast(Path(sys.argv[2]))
    elif sys.argv[1]=='aggregate':
        aggregate()
