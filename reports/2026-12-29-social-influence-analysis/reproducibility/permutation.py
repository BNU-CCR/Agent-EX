"""Offline whole-feed reassignment. Requires the restricted common-panel runs."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict, namedtuple
from pathlib import Path

import numpy as np

SEED, REPS = 20261229, 1000
METRICS = ('toward', 'closer', 'equal', 'over')
PHASES = ('R1-10', 'R11-30', 'R31-60')
Batch = namedtuple('Batch', 'i u x y phase stable slots sources mean author')
KEYS = ('model', 'topic', 'seed', 'cell')


def score(x, y, target):
    a, b = 12*x-target, 12*y-target
    return ((x-y)*a > 0, abs(b) < abs(a), abs(b) == abs(a), a*b < 0)


def events(run):
    history = Counter()
    state = {u: item[0] for u,item in run['initial'].items()}
    for i, e in enumerate(run['events']):
        u, x, y, feed = e['u'], e['x'], e['y'], e['f']
        assert state[u] == x and 1 <= y <= 7 and len(feed) <= 4
        state[u] = y
        sums, counts = Counter(), Counter()
        for post in feed:
            v, k, t = post['u'], post['o'], post['x']
            assert u != v and -1 <= k < i and 1 <= t <= 7
            if k == -1:
                assert run['initial'][v][0] == t
            else:
                prev = run['events'][k]
                assert prev['p'] and prev['u'] == v and prev['y'] == t
            sums[v] += t
            counts[v] += 1
        n, a = len(feed), len(counts)
        # With <=4 slots all denominators n and a*counts[v] divide 12.
        mean = sum(sums.values())*12//n if n else None
        author = sum(sums[v]*(12//(a*counts[v])) for v in counts) if a else None
        yield Batch(i, u, x, y, int(i >= 5000)+int(i >= 15000),
                    min(5, history[u]), n, frozenset(counts), mean, author)
        history[u] = 0 if y != x else history[u]+1


class Totals:
    def __init__(self, mc=False):
        self.n = self.base = 0
        self.actual = np.zeros(4, dtype=np.int64)
        self.expect = np.zeros(4)
        self.draws = np.zeros((REPS, 4), dtype=np.int64) if mc else None
        self.self_draws = np.zeros(REPS, dtype=np.int64) if mc else None
        self.self_expect = 0.

    def add(self, r, counts, author=False):
        self.base += 1
        count = counts.total()
        if count:
            self.n += 1
            self.actual += score(r.x, r.y, r.author if author else r.mean)
            self.expect += background(r, counts)/count

    def merge(self, part):
        self.base += part.base
        self.n += part.n
        self.actual += part.actual
        self.expect += part.expect
        if self.draws is not None:
            self.draws += part.draws
            self.self_draws += part.self_draws
            self.self_expect += part.self_expect


def background(r, counts):
    z = np.zeros(4)
    for value, n in counts.items():
        if n:
            z += np.multiply(score(r.x, r.y, value), n)
    return z


def layers(rows, variant):
    groups = defaultdict(list)
    for r in rows:
        if not r.slots or (variant == 'changed' and r.x == r.y):
            continue
        period = r.i//500 if variant == 'round' else r.phase
        stable = r.stable if variant == 'stable' else None
        groups[period,r.x,r.slots,len(r.sources),stable].append(r)
    return sorted(groups.items())


def randomize(group, rng):
    # One column per recipient event, one row per independent permutation.
    # Only score changed recipients, but permute the whole stratum's indices.
    part = Totals(True)
    values = np.array([r.mean for r in group], dtype=np.int32)
    counts = Counter(map(int, values))
    selected = [i for i,r in enumerate(group) if r.x != r.y]
    if not selected:
        return part
    n = len(group)
    part.self_expect = len(selected)/n
    for j in selected:
        part.add(group[j], counts)
    indices = np.arange(n, dtype=np.int32)
    paired = rng.permuted(np.broadcast_to(indices, (REPS,n)), axis=1)[:,selected]
    part.self_draws[:] = (paired == selected).sum(axis=1)
    target = values[paired]
    x = group[0].x
    y = np.array([group[j].y for j in selected], dtype=np.int32)
    for k, flags in enumerate(score(x, y, target)):
        part.draws[:,k] = flags.sum(axis=1)
    return part


def prior(group, out):
    # A batch first enters the pool AFTER its original recipient's update.
    all_prior = Counter()
    by_source = defaultdict(Counter)
    for r in sorted(group, key=lambda row: row.i):
        if r.x != r.y:
            out.add(r, all_prior-by_source[r.u])
        all_prior[r.mean] += 1
        for v in r.sources:
            by_source[v][r.mean] += 1


def analyze(rows, rng=None, diagnostic=None):
    if rng is None:
        rng = np.random.default_rng(SEED)
    mc = ('main','identifiable','singleton','constant','x26','nonendpoint','endpoint',*PHASES)
    out = {label: Totals(True) for label in mc}
    out.update({label: Totals() for label in ('prior','no_self','author','stable','round','changed')})
    out['changed_identifiable'] = Totals()
    for variant in ('main','stable','round','changed'):
        for key, group in layers(rows, variant):
            means = Counter(r.mean for r in group)
            category = ('singleton' if len(group)==1 else
                        'constant' if len(means)==1 else 'identifiable')
            if diagnostic is not None:
                moved = sum(r.x!=r.y for r in group)
                diagnostic.append(dict(variant=variant, period=key[0]+1, x=key[1],
                                       slots=key[2], authors=key[3], stable=key[4],
                                       batches=len(group), moved=moved, means=len(means),
                                       category=category, self_expected=moved/len(group)))
            if variant != 'main':
                for r in group:
                    if r.x != r.y:
                        out[variant].add(r, means)
                        if variant=='changed' and category=='identifiable':
                            out['changed_identifiable'].add(r,means)
                continue
            r0 = group[0]
            part = randomize(group, rng)
            for label in ('main',category,PHASES[r0.phase],
                          'endpoint' if r0.x in (1,7) else 'nonendpoint'):
                out[label].merge(part)
            if r0.x in (2,6):
                out['x26'].merge(part)
            prior(group, out['prior'])
            authors = Counter(r.author for r in group)
            for r in group:
                if r.x != r.y:
                    out['author'].add(r, authors, True)
                    means[r.mean] -= 1
                    out['no_self'].add(r, means)
                    means[r.mean] += 1
    for label in ('identifiable','singleton','constant','changed_identifiable'):
        out[label].base = out['main'].n
    assert sum(out[label].n for label in PHASES) == out['main'].n
    return out


def b0_match(changes, social, stable):
    def key(r):
        return r.phase, r.x, r.stable if stable else None
    pools = defaultdict(Counter)
    for r in social:
        if r.slots:
            pools[key(r)][r.mean] += 1
    z = Totals()
    for r in changes:
        assert r.x != r.y
        z.base += 1
        counts = pools[key(r)]
        if counts:
            z.n += 1
            z.expect += background(r, counts)/counts.total()
    return z


def b0_variants(changes, social):
    result = dict(matched=b0_match(changes,social,False),stable=b0_match(changes,social,True))
    for name, subset in [('endpoint',(1,7)), ('nonendpoint',(2,3,4,5,6)), ('x26',(2,6))]:
        result[name] = b0_match([r for r in changes if r.x in subset],social,False)
    return result


def drift(initial, rows):
    n, s = len(initial), sum(initial)
    v0 = sum(x*x for x in initial)/n-(s/n)**2
    moves = inward = soften = g = e = endpoint_moves = endpoint_inward = 0
    for r in rows:
        x, y = r.x, r.y
        if x == y:
            continue
        moves += 1
        endpoint_moves += x in (1,7)
        if abs(y-4) < abs(x-4):
            inward += 1
            endpoint_inward += x in (1,7)
            soften += (x-4)*(y-4)>0
        c = n*(x*x-y*y)+(s+y-x)**2-s*s
        g += max(0, c)
        e += max(0,-c)
        s += y-x
    d = (g-e)/n**2
    return dict(events=len(rows), moves=moves, inward=inward, soften=soften,
                endpoint_moves=endpoint_moves, endpoint_inward=endpoint_inward,
                move_rate=moves/len(rows), inward_rate=inward/len(rows),
                inward_given_move=inward/moves if moves else None,
                V0=v0, V60=v0-d, G=g/n**2, E=e/n**2, D=d)


def estimate(parts, attr, weighting):
    if weighting == 'event':
        return sum(getattr(p, attr) for p in parts) / sum(p.n for p in parts)
    return sum(getattr(p, attr)/p.n for p in parts)/len(parts)


def summarize(parts, b0):
    base = sum(p.base for p in parts)
    n = sum(p.n for p in parts)
    good = [p for p in parts if p.n]
    mc = bool(good) and good[0].draws is not None
    both = []
    for w in ('event', 'run'):
        actual = estimate(good,'actual',w) if n and not b0 else [None]*4
        expected = estimate(good,'expect',w) if n else [None]*4
        se = sm = None
        if mc:
            sim = estimate(good,'draws',w)
            se = estimate(good,'self_expect',w)
            sm = estimate(good,'self_draws',w).mean()
        records = []
        for j, metric in enumerate(METRICS):
            rate = actual[j]
            diff = 100*(rate-expected[j]) if rate is not None else None
            mean = lo = hi = error = mc_delta = None
            if mc:
                rates = sim[:,j]
                mean = rates.mean()
                lo, hi = np.quantile(rates,[.025,.975])
                error = rates.std(ddof=1)/np.sqrt(REPS)
                mc_delta = 100*(rate-mean)
            diffs = [100*(p.actual[j]-p.expect[j])/p.n for p in good] if not b0 else []
            records.append(dict(weighting=w,metric=metric,runs=len(good),total_runs=len(parts),
                                base=base,n=n,coverage=n/base if base else None,
                                hits=sum(p.actual[j] for p in good) if not b0 and n else None,
                                actual=rate,expected=expected[j],delta_pp=diff,
                                mc_mean=mean,mc_delta_pp=mc_delta,mcse=error,q025=lo,q975=hi,
                                self_expected=se,self_mc=sm,
                                positive=sum(d>1.e-10 for d in diffs) if diffs else None,
                                negative=sum(d< -1.e-10 for d in diffs) if diffs else None,
                                min_pp=min(diffs, default=None),max_pp=max(diffs, default=None)))
        both.append(records)
    return both


def draw_rows(parts):
    parts = [p for p in parts if p.n]
    data = {}
    for w in ('event','run'):
        for m, column in zip(METRICS, estimate(parts,'draws',w).T):
            data[w+'_'+m] = column
        data[w+'_self'] = estimate(parts,'self_draws',w)
    for k in range(REPS):
        yield dict(draw=k+1, **{label:values[k] for label,values in data.items()})


def strata(diagnostics):
    groups = defaultdict(Counter)
    for z in diagnostics:
        key = z['variant'], z['category'], z['means']
        groups[key].update(dict(layers=1, evaluated_layers=int(z['moved']>0),
                                batches=z['batches'], moved=z['moved'],
                                self_expected=z['self_expected']))
    return [dict(variant=v,category=c,means=m,**counts)
            for (v,c,m),counts in sorted(groups.items())]


def report(panel, b0):
    groups = defaultdict(list)
    runs = []
    for key, result in sorted(panel.items()):
        model, topic, seed, cell = key
        for variant, part in result.items():
            rows = summarize([part], b0)[0]
            runs.extend(dict(**dict(zip(KEYS,key)),variant=variant,**row) for row in rows)
            scopes = ('all', model+'/'+topic, str(seed), cell[4:6], cell[-2:], cell)
            if b0:
                scopes = (cell[-2:], cell, cell[-2:]+'/'+model+'/'+topic,
                          cell[-2:]+'/'+str(seed))
            for scope in scopes:
                groups[scope,variant].append(part)
    summary = []
    for (scope,variant), parts in sorted(groups.items()):
        for records in summarize(parts,b0):
            summary.extend(dict(scope=scope,variant=variant,**row) for row in records)
    return summary, runs


def compute(files):
    if len(files) != 72:
        raise ValueError('Expected 72 common-panel files')
    rng = np.random.Generator(np.random.PCG64(SEED))
    perm, placebo, drift_rows, diagnostic = {}, {}, [], []
    controls = {}
    for path in sorted(files):
        with gzip.open(path,'rb') as f:
            run = json.load(f)
        key = tuple(run[k] for k in KEYS)
        assert path.name == '-'.join(map(str,key))+'.json.gz'
        assert len(run['events']) == 30000 and len(run['initial']) == 500
        rows = list(events(run))
        del run['events']
        if key[-1].endswith('B0'):
            assert not any(r.slots for r in rows)
            initial = [z[0] for z in run['initial'].values()]
            stats = drift(initial,rows)
            drift_rows.append(dict(**dict(zip(KEYS,key)),**stats))
            controls[key] = [r for r in rows if r.x!=r.y]
            continue
        assert key[-1].endswith(('B1','B2'))
        bkey = (*key[:-1],key[-1][:-1]+'0')
        placebo[key] = b0_variants(controls[bkey],rows)
        diagnostics = []
        perm[key] = analyze(rows,rng,diagnostics)
        diagnostic.extend(dict(**dict(zip(KEYS,key)),**d) for d in strata(diagnostics))
        if len(perm)%8==0:
            print('Social runs:',len(perm),flush=True)
    assert len(controls)==24 and len(perm)==48
    main = [o['main'] for o in perm.values()]
    assert sum(z.n for z in main)==28689 and sum(z.actual[1] for z in main)==27433
    assert sum(d['batches'] for d in diagnostic if d['variant']=='main')==650484
    output = dict(b0_drift=drift_rows, layers=diagnostic, draws=list(draw_rows(main)))
    output['summary'], output['runs'] = report(perm,False)
    output['b0_summary'], output['b0_runs'] = report(placebo,True)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work',type=Path,required=True,help='Restricted workspace with runs/')
    parser.add_argument('--out',type=Path,default=Path(__file__).resolve().parents[1]/'tables')
    args = parser.parse_args()
    output = compute(list((args.work/'runs').glob('*.json.gz')))
    args.out.mkdir(exist_ok=True,parents=True)
    for name, records in output.items():
        path = args.out/f'perm_{name}.csv'
        with path.open('w',encoding='utf-8',newline='') as f:
            writer = csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(records)
        print(name, len(records))


if __name__ == '__main__':
    main()
