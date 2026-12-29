"""R8 B4. The work tree receives only aggregate tables."""
import gzip
import json
import random
import sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
R7 = ROOT.parent / '2026-12-29-social-influence-analysis'
sys.path.insert(0, str(R7 / 'reproducibility'))
from sem import direction, extract, move, sha
from placebo import controls, grams, pools
from sensitivity import excess as hits

SEED = 20261229


def fast(real, posts, idx, seed):
    """RQ4 score and RNG; visit repeated authors first, index by author, prune by remaining cost."""
    rng = random.Random(seed)
    stage = lambda i: -1 if i<0 else int(i>=5000)+int(i>=15000)
    pool = defaultdict(list)
    for k,(x,t,g) in posts.items():
        if k not in real and k[1]<idx:
            pool[x].append((k,len(t),g,stage(k[1])))
    opts, lookup, freq = {},{},defaultdict(int)
    for r in real:
        x,t,g = posts[r]
        freq[r[0]]+=1
        n,st = len(t),stage(r[1])
        opts[r] = sorted((abs(r[1]-k[1])/500+abs(n-m)/60+.5*(g!=h)+.5*(st!=s)
                          +rng.random()*.35,k) for k,m,h,s in pool[x])
        if not opts[r]:
            return [],None
    for r in real:
        if freq[r[0]]>1:
            lookup[r]=defaultdict(list)
            for p in opts[r]:
                lookup[r][p[1][0]].append(p)
    for level in (0,1):
        order = sorted(real,key=lambda r:(0 if level else -freq[r[0]],len(opts[r])))
        remaining = [sum(opts[k][0][0] for k in order[j+1:]) for j in range(len(real))]
        best, ceiling = {}, float('inf')
        def visit(j,score,taken,authors):
            nonlocal ceiling
            if j==len(order):
                key = tuple(sorted(taken))
                if key not in best or score<best[key][0]:
                    best[key]=(score,tuple(taken[order.index(r)] for r in real))
                    if len(best)>20:
                        del best[max(best,key=best.get)]
                    if len(best)==20:
                        ceiling=max(best.values())[0]
                return
            r = order[j]
            tied = not level and r[0] in authors
            choices = lookup[r].get(authors[r[0]],()) if tied else opts[r]
            for delta,k in choices:
                if score+delta+remaining[j]>ceiling+1e-10:
                    break
                if k in taken or (not level and not tied and k[0] in authors.values()):
                    continue
                visit(j+1,score+delta,taken+[k],{**authors,r[0]:k[0]})
        visit(0,0,[],{})
        if best:
            return [v for _,v in sorted(best.values())],level
    return [],None


def kind(x, xs):
    lo, hi = min(xs), max(xs)
    if lo == x == hi:
        return 'same'
    if lo < 4 < hi:
        return 'two_sides'
    if lo == 4 or hi == 4:
        return 'neutral_in'
    if x == 4:
        return 'start_neutral'
    if (lo-4)*(x-4) < 0:
        return 'opposite'
    if min(abs(hi-4), abs(lo-4)) > abs(x-4):
        return 'stronger'
    if max(abs(hi-4), abs(lo-4)) < abs(x-4):
        return 'milder'
    return 'same_side_mix'


def stratum(i, e):
    xs = [p['x'] for p in e['f']]
    return dict(x=e['x'], stage=int(i>=5000)+int(i>=15000),
                slots=len(xs), exposure=kind(e['x'], xs))


def draw(events, old, run):
    rng = random.Random(f'{SEED}|{run}')
    strata = defaultdict(lambda: ([], [], []))
    for i, e in enumerate(events):
        if e['f']:
            tag = tuple(stratum(i,e).items())
            strata[tag][0 if e['x']!=e['y'] else 1 if i in old else 2].append(i)
    counts, sample = [], {}
    for tag, (changes, keep, extra) in sorted(strata.items()):
        n = min(len(changes),len(extra))
        chosen = rng.sample(extra,n)
        counts.append(dict(tag, change=len(changes), stay=len(keep)+len(extra), old=len(keep), draw=n))
        sample.update({i:(bool(changes),1) for i in changes+keep})
        sample.update({i:(True,len(extra)/n) for i in chosen})
    assert old <= sample.keys()
    return sample, counts


def valid(key,u,i,seen):
    return key[0]!=u and key[1]<i and key not in seen


def replay(z, old):
    events = z['events']
    sample, counts = draw(events,set(old),z['run'])
    links = defaultdict(set)
    for u,v in z['edges']:
        links[u].add(v)
        links[v].add(u)
    groups = z['groups']
    posts, by_level, by_user = {}, defaultdict(list), defaultdict(list)
    def publish(k,x,t):
        assert k not in posts
        posts[k] = x,t
        by_level[x].append(k)
        by_user[k[0]].append(k)
    for v,(x,t) in z['initial'].items():
        publish((v,-1),x,t)
    last = defaultdict(lambda:-2)
    seen, history = defaultdict(set), defaultdict(set)
    previous = dict(z['initial'])

    @lru_cache(None)
    def code(t):
        return extract(z['topic'],t)

    @lru_cache(None)
    def tri(t):
        return grams(t,3)
    def close(a,b):
        if a==b:
            return True
        x,y = tri(a),tri(b)
        return bool(x and y) and len(x&y)*9 >= 4*(len(x)+len(y))

    def bundle(keys):
        return set().union(*(code(posts[k][1]) for k in keys))
    def describe(keys, codes):
        return [(i*len(keys)-sum(k[1] for k in keys))/len(keys),
                sum(len(posts[k][1]) for k in keys),len(codes-b.keys())]
    locked = sha256()
    fixed = []
    for e in events:
        b,a = code(e['b']), code(e['a'])
        fixed.append((b,a))
        locked.update(json.dumps([sorted(b), sorted(a), sorted(a.keys()-b.keys())]).encode()+b'\n')
    result = []
    for i,e in enumerate(events):
        u, x, y = e['u'], e['x'], e['y']
        assert list(previous[u])==[x,e['b']]
        previous[u] = y,e['a']
        b,a = fixed[i]
        real = []
        for slot in e['f']:
            k = slot['u'],slot['o']
            assert valid(k,u,i,seen[u]) and k[0] in links[u] and k[1]>last[u]
            assert posts[k]==(slot['x'],slot['t'])
            real.append(k)
            seen[u].add(k)
        actual = bundle(real)
        if i in sample:
            eligible, weight = sample[i]
            levels = [posts[k][0] for k in real]
            support = direction(b,x)[0]
            kept = support & a.keys()
            new = a.keys() - b.keys()
            targets = {'any':new}
            if x!=4:
                targets['reverse'] = new & direction(a,x)[1]
            event = dict(i=i, old=int(i in old), eligible=int(eligible), weight=weight,
                         path=move(x,y), authors=len({k[0] for k in real}), **stratum(i,e),
                         levels=''.join(map(str,sorted(levels))), length=len(e['b']),
                         covered=int(bool(a and b)), keep=int(bool(kept)), lost=int(bool(support and not kept)),
                         actual_info=describe(real,actual))
            for target,items in targets.items():
                for h in (0,1):
                    event[target+str(h)] = int(bool(items-history[u] if h else items))
            if i in old:
                assert real==list(map(tuple,old[i]['real']))
                full,local,info = pools(z,i)
                assert info==old[i]['info']
            for pool in ['global','neighbor']:
                def signed(k):
                    return (*posts[k],groups[k[0]]==groups[u])
                source = (k for v in sorted(links[u]) for k in by_user[v] if k[1]>last[u]) if pool=='neighbor' else (
                    k for val in sorted(set(levels)) for k in by_level[val])
                stock = {k:signed(k) for k in source if valid(k,u,i,seen[u]) and posts[k][0] in levels}
                if i in old:
                    original = full if pool=='global' else local
                    assert stock=={k:v for k,v in original.items() if v[0] in levels}
                    sets = [list(map(tuple,g)) for g in old[i][pool]['bundles']]
                    level = old[i][pool]['level']
                else:
                    seed = f"{SEED}|{z['run']}|{i}|{pool}"
                    sets,level = fast(real,{**stock,**{k:signed(k) for k in real}},i,seed)
                assert len(sets)==len({frozenset(g) for g in sets})<=20
                record = event[pool] = dict(groups=len(sets), relaxed=int(level==1), stock=len(stock))
                if not sets:
                    assert level is None
                    continue
                assert level in (0,1)
                fake, distinct, values = [],[],[]
                for keys in sets:
                    assert set(keys)<=stock.keys() and len(set(keys))==len(real)
                    assert [posts[k][0] for k in keys]==levels
                    assert level or all((p[0]==q[0])==(r[0]==s[0])
                                        for p,r in zip(real,keys) for q,s in zip(real,keys))
                    codes = bundle(keys)
                    fake.append(codes)
                    values.append(describe(keys,codes))
                    if not any(close(posts[k][1],posts[r][1]) for k in keys for r in real):
                        distinct.append(codes)
                record.update(fake_info=[sum(v)/len(v) for v in zip(*values)],
                              distinct=len(distinct), sets=sets)
                for target,items in targets.items():
                    for h in (0,1):
                        prior = history[u] if h else set()
                        record[target+str(h)] = list(hits(items,actual,fake,prior))
                        if pool=='global' and distinct:
                            record['unique_'+target+str(h)] = list(hits(items,actual,distinct,prior))
            result.append(event)
        history[u].update(b.keys()|a.keys()|actual)
        last[u]=i
        if e['p']:
            publish((u,i),y,e['a'])
    tri.cache_clear()
    code.cache_clear()
    return result,counts,locked.hexdigest()


def store(target,data):
    blob=gzip.compress(json.dumps(data,separators=(',',':')).encode(),compresslevel=2,mtime=0)
    with target.open('xb') as out:
        out.write(blob)


def worker(p):
    work = p.parent.parent
    assert sha(p)==(work/(p.name[:-8]+'.sha256')).read_text().strip()
    z = json.loads(gzip.decompress(p.read_bytes()))
    source = work/('placebo_sets_'+p.name[:-8]+'.json')
    obj = json.loads(source.read_bytes())
    assert obj['run']==z['run'] and len(z['events'])==30000
    rows,counts,seal = replay(z,{int(k):v for k,v in obj['rows'].items()})
    target = work/'r8-bg'/p.name
    data = dict(rows=rows,counts=counts,seal=seal,
                **{k:z[k] for k in ('run','model','topic','seed','cell')})
    store(target,data)
    return len(rows)


def build(work,workers):
    (work/'r8-bg').mkdir(exist_ok=True)
    if any((work/'r8-bg').iterdir()):
        raise FileExistsError('Use an empty controlled output directory for replay.')
    inputs = sorted((work/'runs').glob('*B[12].json.gz'))
    assert len(inputs)==48
    with ProcessPoolExecutor(workers) as pool:
        for j,n in enumerate(pool.map(worker,inputs),1):
            print(j,n,flush=True)


if __name__=='__main__':
    assert __debug__
    build(Path(sys.argv[1]),int(sys.argv[2]))
