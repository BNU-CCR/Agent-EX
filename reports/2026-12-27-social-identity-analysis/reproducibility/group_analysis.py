"""Offline, exploratory group analysis. Never loads message text or opens databases."""
import argparse
import hashlib
import json
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd

KEY = ['model', 'topic_key', 'matched_seed', 'cell_id', 'horizon']
META = KEY + ['panel', 'paired_D']
METRICS = ['total', 'within', 'between', 'ratio', 'gap', 'tv', 'gap_excess', 'tv_excess']
P = 1999
ROOT = Path(__file__).resolve().parents[1] / 'tables'


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def relabel(initial, seed, n=P):
    rng = np.random.default_rng([20261227, int(seed)])
    out = np.empty((n, len(initial)), dtype=np.int8)
    for val in np.unique(initial):
        idx = np.flatnonzero(initial == val)
        require(len(idx) % 2 == 0, 'Unbalanced initialization')
        half = len(idx)//2
        block = np.tile([1, -1], (n, half))
        out[:, idx] = rng.permuted(block, axis=1)
    return out


def benchmark(d, key, obs, null):
    d[key] = obs
    d[key+'_null_mean'] = null.mean(axis=0)
    d[key+'_null_q95'] = np.quantile(null, .95, axis=0, method='higher')
    d[key+'_excess'] = obs - d[key+'_null_mean']
    d[key+'_tail'] = (1 + (null >= obs - 1e-12).sum(axis=0))/(len(null)+1)


def decompose(x, mask, null):
    n = x.shape[1]
    require((abs(mask) == 1).all() and mask.sum() == 0, 'Exact Blue/Green balance required')
    onehot = x[:, :, None] == np.arange(1, 8)
    t = {}
    for name, sign in [('Blue', 1), ('Green', -1)]:
        sub = x[:, mask == sign]
        counts = onehot[:, mask == sign].sum(axis=1)
        p = counts / sub.shape[1]
        t[name] = dict(n=sub.shape[1], mean=sub.mean(1), variance=sub.var(1),
                       extremity=abs(sub-4).mean(1), entropy=-(p*np.log(np.where(p > 0, p, 1))).sum(1),
                       low=p[:, :3].sum(1), neutral=p[:, 3], high=p[:, 4:].sum(1),
                       **{f'n{i+1}': c for i, c in enumerate(counts.T)})
    d = dict(total=x.var(1), within=(t['Blue']['variance']+t['Green']['variance'])/2)
    # Rows are balanced signs. Pairwise gap = 2*abs(sign @ opinions)/N.
    signs = np.vstack([mask, null]).astype(np.float32)
    gaps = np.abs(signs @ x.T.astype(np.float32)).astype(float)*2/n
    bins = onehot.transpose(1, 0, 2).reshape(n, -1)
    tv = np.abs(signs @ bins.astype(np.float32)).reshape(len(signs), len(x), 7).sum(2).astype(float)/n
    for key, v in [('gap', gaps), ('tv', tv), ('between', gaps**2/4)]:
        benchmark(d, key, v[0], v[1:])
    d['ratio'] = np.divide(d['between'], d['total'], out=np.full(len(x), np.nan), where=d['total'] > 0)
    np.testing.assert_allclose(d['within'] + d['between'], d['total'], atol=1e-12, rtol=0)
    return d, t


def edge_stats(x, mask, edges):
    u, v = edges.T
    same = mask[u] == mask[v]
    delta = abs(x[:, u] - x[:, v])
    d = {}
    for key, keep in [('same', same), ('other', ~same)]:
        require(keep.any(), 'empty edge subset')
        d[key+'_edges'] = keep.sum()
        d[key+'_edge_equal'] = (delta[:, keep] == 0).mean(1)
        d[key+'_edge_abs'] = delta[:, keep].mean(1)
    n = x.shape[1]
    counts = (x[:, :, None] == np.arange(1, 8)).sum(1)
    d['equal'] = (delta == 0).mean(1)
    d['excess'] = d['equal'] - (counts*(counts-1)).sum(1)/(n*(n-1))
    return d


def replay(events, ix, init, horizon):
    n = len(ix)
    x = np.empty((1+horizon, n), dtype=int)
    x[0] = state = np.asarray(init).copy()
    require(np.array_equal(events.ordinal, np.arange(horizon*n)), 'event ordinal')
    for o, a, before, after in zip(events.ordinal, events.agent_id.map(ix), events.before, events.after, strict=True):
        require(state[a] == before and 1 <= after <= 7, 'event chain')
        state[a] = after
        if (o+1) % n == 0:
            x[(o+1)//n] = state
    return x


def contacts(feed, ix, mask, h, edges):
    n = len(ix)
    adj = np.zeros((n, n), bool)
    if len(edges):
        u, v = edges.T
        adj[u,v] = adj[v,u] = True
    ss = np.zeros(h+1, int)
    oo = ss.copy()
    if len(feed):
        a, b = (feed[k+'_agent_id'].map(ix).to_numpy() for k in ['receiver','source'])
        require(adj[a,b].all() and feed.ordinal.between(0, n*h-1).all(), 'contact not on graph')
        same = mask[a] == mask[b]
        t = feed.ordinal.to_numpy()//n + 1
        ss = np.bincount(t[same], minlength=h+1)
        oo = np.bincount(t[~same], minlength=h+1)
    return dict(same_slots=ss, other_slots=oo)


def checked(p, expected):
    with p.open('rb') as f:
        require(hashlib.file_digest(f, 'sha256').hexdigest() == expected, 'source SHA256')
    return p


def sources(root):
    q = root / '2026-11-01/ica-rq2-rq3-v1'
    g = root / '2026-10-31/p1-gemma-replication-v1/gemma-public-results-20261107-v1'
    qpin = checked(q / 'analysis-v1/tables/AGGREGATE_VERIFICATION.json',
                   '0f85aa0ba59671ef27b8d40c17eacb44e5bb54fee1602a20467bca5cc9fe8201')
    gpin = checked(g / 'FILE_MANIFEST.json',
                   'fbcc61a419ff74cf6618ff96b58fff19a123da1cb52aca8f54fef6ecedcc91fd')
    for r in json.loads(qpin.read_bytes())['sources']:
        m = r['meta']
        d = q / 'canonical' / m['topic_key'] / str(m['matched_seed']) / m['cell_id'] / f"T{m['horizon']}"
        require(r['all_events_successful'] and r['historical_public_feed_validated'], 'Qwen receipt')
        yield d, r['signature']['inputs'], m['run_id'], m['horizon'], r['n_feed_slots']
    members = json.loads(gpin.read_bytes())['members']
    for i in sorted((g / 'numeric').glob('*/initial.json')):
        d = i.parent
        pins = {k:members[(d/k).relative_to(g).as_posix()]['sha256']
                for k in ('initial.json', 'events.csv.gz', 'feed.csv.gz', 'verification.json', 'snapshots.json')}
        ver = json.loads(checked(d/'verification.json', pins['verification.json']).read_bytes())
        require(ver['passed'], 'Gemma receipt')
        yield d, pins, ver['run_id'], 60, ver['selected_feed_rows']


def graph_summary(edges, signs):
    graph = nx.Graph()
    graph.add_nodes_from(range(signs.shape[1]))
    graph.add_edges_from(edges.tolist())
    require(len(edges) == graph.number_of_edges() and not nx.number_of_selfloops(graph), 'simple graph')
    out = dict(clustering=nx.average_clustering(graph))
    for algo, comm in [
        ('greedy', nx.community.greedy_modularity_communities(graph)),
        ('louvain', nx.community.louvain_communities(graph, seed=20261210))]:
        out[algo+'_k'] = len(comm)
        v = overlap(signs, [list(c) for c in comm])
        benchmark(out, algo+'_v2', v[0], v[1:])
    return out



def overlap(signs, communities):
    # Cramer's V squared for balanced binary group vs. network community
    return sum(signs[:, c].sum(1).astype(float)**2/len(c) for c in communities)/signs.shape[1]


def contrasts(c):
    d = {f'A1-A0:B{b}': c[f'A1-B{b}'] - c[f'A0-B{b}'] for b in range(3)}
    d.update({f'B2-B1:A{a}': c[f'A{a}-B2'] - c[f'A{a}-B1'] for a in range(2)})
    d['A1-A0:B2-B1'] = d['A1-A0:B2'] - d['A1-A0:B1']
    return d


def collect(root):
    phase = root / '2026-12-10/phase1-results-analysis'
    inv = pd.read_csv(checked(phase / 'tables/run_inventory.csv',
                       'f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165'))
    reg = inv.set_index(['run_id','horizon'], drop=False).to_dict('index')
    masks, graphs, rows, trajectories, graphrows, histories = {}, {}, [], [], [], {}
    for idx, (d, pins, run, h, nslots) in enumerate(sources(root), 1):
        files = {k:checked(d/k, pins[k]) for k in ('initial.json','events.csv.gz','feed.csv.gz','snapshots.json')}
        meta = reg.pop((run, h))
        fields = {k:meta[k] for k in META}
        j = json.loads(files['initial.json'].read_bytes())
        m = j.get('meta', j)
        seed = int(m['matched_seed'])
        require((m['run_id'], m['cell_id'], seed, m['topic_key'].replace('retirement-policy-support','retirement')) ==
                (run, meta['cell_id'], meta['matched_seed'], meta['topic_key']), 'initial identity')
        st = j['initial_stances']
        group = j.get('groups', j.get('memberships'))
        ix = {a:i for i,a in enumerate(sorted(st))}
        init = np.array([st[a] for a in ix])
        mask = np.array([{'blue': 1, 'green': -1}[group[a].lower()] for a in ix])
        require(len(ix) == meta['N'] == 500 and set(group) == set(ix) and
                all(mask[init == b].sum() == 0 for b in range(1,8)), 'initial group size')
        if seed not in masks:
            masks[seed] = (ix, init, mask, relabel(init, seed))
        ids, first, labels, null = masks[seed]
        require(ids == ix and np.array_equal(first, init) and np.array_equal(labels, mask), 'matched assignment')
        events = pd.read_csv(files['events.csv.gz'], usecols=lambda k: k in
                             ['ordinal','agent_id','before','after','from_stance','to_stance'])
        x = replay(events.rename(columns={'from_stance':'before','to_stance':'after'}), ix, init, h)
        snaps = json.loads(files['snapshots.json'].read_bytes())
        for snap in snaps if isinstance(snaps, list) else snaps['snapshots']:
            np.testing.assert_array_equal(x[snap['next_event_ordinal']//500], [snap['private'][a] for a in ix])
        prefix = x[:31].tobytes()
        require(histories.setdefault(run, prefix) == prefix, 'prefix mismatch')
        z, t = decompose(x, mask, null)
        for key in METRICS:
            z[key+'_d0'] = z[key] - z[key][0]
            z[key+'_d30'] = np.where(np.arange(h+1) >= 30, z[key] - z[key][30], np.nan)
        edge = np.array(sorted(tuple(sorted((ix[a],ix[b]))) for a,b in j.get('edges', j.get('exposure_edges'))))
        feed = pd.read_csv(files['feed.csv.gz'], usecols=['ordinal','receiver_agent_id','source_agent_id'])
        require(len(feed) == nslots and bool(len(edge)) == (not meta['cell_id'].endswith('B0')), 'slot receipt')
        z.update(contacts(feed, ix, mask, h, edge))
        if len(edge):
            z.update(edge_stats(x, mask, edge))
            k = seed, meta['cell_id'][-2:]
            if k not in graphs:
                stat = graph_summary(edge, np.vstack([mask,null]))
                graphs[k] = edge
                graphrows.append(dict(matched_seed=seed, network=k[1], **stat))
            np.testing.assert_array_equal(graphs[k], edge)
        common = fields | dict(sweep=np.arange(h+1))
        rows.append(pd.DataFrame(common | z))
        for label, vals in t.items():
            trajectories.append(pd.DataFrame(common | dict(group=label) | vals))
        if idx % 12 == 0:
            print(idx, 'run views', flush=True)
    require(not reg and len(histories) == 120 and len(graphrows) == 20, 'source coverage')
    rounds = pd.concat(rows, ignore_index=True)
    traj = pd.concat(trajectories, ignore_index=True)
    for source, checks in [(phase / 'tables/distribution_trajectories.csv.gz', {'total':'variance'}),
                            (phase / 'round2/network/data/network_round.csv.gz', {'equal':'observed','excess':'excess_global'})]:
        ref = pd.read_csv(source).query("layer == 'private_state'")
        sub = rounds if 'total' in checks else rounds[rounds.equal.notna()]
        joined = sub.merge(ref, on=KEY+['sweep'], validate='1:1')
        require(len(joined) == len(sub) == len(ref), 'reference coverage')
        for a,b in checks.items():
            np.testing.assert_allclose(joined[a], joined[b], rtol=0, atol=1e-12)
    return rounds, traj, pd.DataFrame(graphrows)


def adjust(r,t):
    # Benchmark against every distinct unordered pair in each same/other category.
    keys = META + ['sweep']
    counts = [f'n{i}' for i in range(1,8)]
    a,b = (t[t.group == k].set_index(keys)[counts].reindex(r.set_index(keys).index).to_numpy()
           for k in ('Blue','Green'))
    baseline = (a*(a-1)+b*(b-1)).sum(1)/(2*250*249) - (a*b).sum(1)/250**2
    raw = r.same_edge_equal-r.other_edge_equal
    return r.assign(local_equal=raw, local_adjusted=raw-baseline,
                    local_abs=r.other_edge_abs-r.same_edge_abs)


def pair(rounds):
    keys = [k for k in META if k != 'cell_id'] + ['sweep']
    cols = METRICS + ['equal','excess','same_edge_equal','other_edge_equal','same_slots','other_slots',
                      'local_equal','local_adjusted','local_abs']
    items = []
    for k, batch in rounds.groupby(keys):
        values = {r[4:]:v for r,v in batch.set_index('cell_id')[cols].iterrows()}
        for label, delta in contrasts(values).items():
            items.append(dict(zip(keys,k)) | dict(contrast=label) | delta.to_dict())
    return pd.DataFrame(items)


def audit(r, t, g):
    require(len(r) == 6618 and len(t) == 13236 and len(g) == 20, 'coverage')
    keys = META + ['sweep']
    require(not r.duplicated(keys).any() and (t.n == 250).all(), 'unique group rows')
    counts = [f'n{i}' for i in range(1,8)]
    a, b = (t[t.group == k].set_index(keys)[counts].sort_index().to_numpy() for k in ('Blue','Green'))
    x = r.set_index(keys).sort_index()
    np.testing.assert_allclose((a+b).sum(1),500)
    scale = np.arange(1,8)
    variance = lambda c: c @ scale**2 / c.sum(1) - (c @ scale / c.sum(1))**2
    np.testing.assert_allclose(variance(a+b), x.total, atol=1e-10)
    np.testing.assert_allclose((variance(a)+variance(b))/2, x.within, atol=1e-10)
    np.testing.assert_allclose(abs((a-b) @ scale)/250, x.gap, atol=1e-10)
    np.testing.assert_allclose(abs(a-b).sum(1)/500, x.tv, atol=1e-10)
    np.testing.assert_allclose(x.gap**2/4, x.between, atol=1e-10)
    np.testing.assert_allclose(x.within+x.between, x.total, atol=1e-10)
    np.testing.assert_allclose(x.between/x.total, x.ratio, atol=1e-10)
    social = r[r.paired_D.eq(1) & r.sweep.eq(60) & r.equal.notna()]
    require(len(social) == 48 and r[r.horizon.eq(30) & r.sweep.eq(30)].shape[0] == 60, 'subpanels')
    print('Verified',len(x),'boundaries;',len(g),'distinct graphs.', flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--evidence', type=Path, help='controlled evidence root (omit to audit public tables)')
    parser.add_argument('--output', type=Path, default=ROOT)
    args = parser.parse_args()
    files = [args.output/f'group_{k}.csv' for k in ['round','trajectory','network','paired']]
    if args.evidence:
        args.output.mkdir(exist_ok=True, parents=True)
        r,t,g = collect(args.evidence)
        audit(r,t,g)
        for frame, path in zip([r,t,g,pair(adjust(r,t))], files, strict=True):
            frame.to_csv(path, index=False, float_format='%.13g', lineterminator='\n')
    r,t,g,p = (pd.read_csv(path) for path in files)
    audit(r,t,g)
    pd.testing.assert_frame_equal(pair(adjust(r,t)), p, check_dtype=False, atol=1e-10, rtol=0)
    print('Verified all',len(p),'paired contrast rows.')


if __name__ == '__main__':
    main()
