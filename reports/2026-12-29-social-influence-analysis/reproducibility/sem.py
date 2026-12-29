"""P1-1: offline RQ4 path tables. No text or event identifiers exported."""
import gzip
import json
import sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OLD = ROOT.parent / '2026-12-27-semantic-reason-analysis'
T = ROOT / 'tables'
KEY = ['model', 'topic', 'seed', 'cell']
sys.path.insert(0, str(OLD / 'reproducibility'))
from claims import extract
from analysis import move
from sensitivity import cut
from restore import sha


def ac(x, y, levels):
    if not levels:
        return False, False
    lo, hi = min(levels), max(levels)
    a = lo < 4 < hi or (lo > 4 > x or hi < 4 < x)
    n, s = len(levels), sum(levels)
    return a, abs(n*y-s) < abs(n*x-s)


def direction(info, x):
    return ({k for k, v in info.items() if (x-4)*v['direction'] > 0},
            {k for k, v in info.items() if (x-4)*v['direction'] < 0},
            {k for k, v in info.items() if not v['direction'] or v['conditional'] or v['hedged']})


def measure(before, after, posts, wrote, seen, c, ref):
    support, reverse, _ = before
    kept = support & after[0]
    new = after[1] - reverse
    candidates = set().union(*posts)
    match = new & candidates
    clean = match - wrote - seen
    g, e = max(0, c), max(0, -c)
    r = dict(n=1, ref=ref, G=g, E=e, D=c, keep=bool(kept), all_keep=bool(support) and kept == support,
             new=bool(new), hit=bool(match), multi_codes=len(match), clean=bool(clean),
             with_keep=bool(kept and match), new_keep=bool(kept and new), clean_keep=bool(kept and clean),
             seen=bool(match & seen), written=bool(match & wrote), co_seen_written=bool(match & seen & wrote),
             multislot=any(sum(k in p for p in posts) > 1 for k in match),
             G_hit=g*bool(match), E_hit=e*bool(match), D_hit=c*bool(match),
             G_clean=g*bool(clean), E_clean=e*bool(clean), D_clean=c*bool(clean))
    for i, label in enumerate(('support_', 'reverse_', 'limit_')):
        b, a = before[i], after[i]
        active = ref or i == 2
        r.update({label + k: v for k, v in dict(b=len(b), a=len(a), up=len(a)>len(b),
                  down=len(a)<len(b), flat=active and len(a)==len(b),
                  swap=len(a)==len(b) and a!=b, pre=bool(b), post=bool(a)).items()})
    r['up_keep'] = r['reverse_up'] and bool(kept)
    r['up_flat'] = r['reverse_up'] and r['support_flat']
    r['up_flat_keep'] = r['up_flat'] and bool(kept)
    r['up_clean'] = r['reverse_up'] and bool(clean)
    r['up_hit'] = r['reverse_up'] and bool(match)
    return r


def emit(df, name):
    T.mkdir(exist_ok=True)
    df.to_csv(T / ('sem_' + name + '.csv'), index=False, lineterminator='\n', float_format='%.12g')


def run(p):
    assert sha(p) == (p.parent.parent/(p.name[:-8]+'.sha256')).read_text().strip()
    z = json.loads(gzip.decompress(p.read_bytes()))
    assert len(z['events']) == 30000 and len(z['initial']) == 500
    topic = z['topic']
    table = defaultdict(Counter)
    total = sum(v[0] for v in z['initial'].values())
    wrote, seen = defaultdict(set), defaultdict(set)
    locked = sha256()

    @lru_cache(None)
    def code(s, mode='base'):
        info = extract(topic, s, mode == 'strict')
        return {k:v for k,v in info.items() if k in cut(s, topic)} if mode == 'context' else info

    # Freeze per-text differences before any feed/path linkage. Strict is used for B only.
    fixed = []
    for event in z['events']:
        b, a = code(event['b']), code(event['a'])
        new = sorted(a.keys() - b.keys())
        locked.update(json.dumps([sorted(b), sorted(a), new]).encode() + b'\n')
        fixed.append((b, a))

    for event, (b, a) in zip(z['events'], fixed):
        u, x, y = event['u'], event['x'], event['y']
        motion = move(x, y)
        c = ((total+y-x)**2 - total**2) - (y*y - x*x)*500
        total += y-x
        feed = event['f']
        A, C = ac(x, y, [s['x'] for s in feed])
        posts = [code(s['t']) for s in feed]

        def update(mode, ref, before, after, slots):
            r = measure(direction(before, ref), direction(after, ref), slots, wrote[u], seen[u],
                        c, int(ref != 4))
            pool = set().union(*slots) - before.keys()
            dirs = {v['direction'] for s in slots for k, v in s.items() if k in pool}
            r.update(pre=bool(before), post=bool(after), covered=bool(before and after),
                     shown=bool(slots), coded_feed=any(slots), mixed={1, -1} <= dirs,
                     opportunity=any(d*(ref-4) < 0 for d in dirs))
            table[motion, mode, A, C].update(r)
            if mode == 'base' and motion == 'in':
                if .8 <= len(event['a']) / max(1, len(event['b'])) <= 1.2:
                    table[motion, 'length', A, C].update(r)
                for label in ['covered', 'mixed', 'opportunity']:
                    if r[label]:
                        table[motion, label, A, C].update(r)

        update('base', x, b, a, posts)
        if motion.startswith('cross'):
            update('post_side', y, b, a, posts)
        if motion == 'in':
            for m in ['strict', 'context']:
                update(m, x, code(event['b'], m), code(event['a'], m), [code(s['t'], m) for s in feed])
        wrote[u].update(b.keys() | a.keys())
        for slot in posts:
            seen[u].update(slot)
    cut.cache_clear()
    code.cache_clear()
    meta = dict(model=z['model'], topic=topic, seed=z['seed'], cell=z['cell'][4:])
    rows = [dict(**meta, path=path, subset=mode, A=int(A), C=int(C), **r)
            for (path, mode, A, C), r in sorted(table.items())]
    return rows, dict(**meta, sealed=sha(p), codes=locked.hexdigest())


def build(w, workers):
    files = sorted((w/'runs').glob('*B[12].json.gz'))
    assert len(files) == 48
    with ProcessPoolExecutor(workers) as pool:
        raw, signatures = zip(*pool.map(run, files))
    df = pd.DataFrame([row for group in raw for row in group])
    df = df.astype({k:int for k in df.columns[8:]})
    for col in df.columns:
        if col.startswith(('G', 'E', 'D')):
            df[col] /= 250000
    main = df[df.subset == 'base']
    assert main.n.sum() == 1440000 and main.shown.sum() == 650484
    assert main.loc[main.path == 'in', 'reverse_up'].sum() == 1518
    emit(df, 'paths')
    emit(pd.DataFrame(signatures), 'inputs')


if __name__ == '__main__':
    assert __debug__
    build(Path(sys.argv[1]), int(sys.argv[2]))
