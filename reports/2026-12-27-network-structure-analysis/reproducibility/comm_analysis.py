"""Offline graph and community diagnostics."""
import argparse
import json
import sys
from pathlib import Path

import networkx as nx
import numpy as np
import pandas as pd
from scipy.sparse.csgraph import shortest_path

BASE = Path(__file__).resolve().parents[1]
OLD = BASE.parent / '2026-12-27-social-identity-analysis'
sys.path.insert(0, str(OLD / 'reproducibility'))
from group_analysis import META, checked, sources, require, replay, contacts

SEED = 20261210
MAIN = ('louvain', 1.0)


def divide(num, den):
    return np.divide(num, den, out=np.full(np.broadcast_shapes(np.shape(num), np.shape(den)), np.nan),
                     where=np.asarray(den) > 0)


def design(g):
    return (np.unique(g)[:, None] == g).astype(float)


def components(x, g, strata):
    """Exact E[B] from finite population sums sampled without replacement within each stratum."""
    n = len(g)
    z, w = design(g), design(strata)
    size, ns = z.sum(1), w.sum(1)
    counts = z @ w.T
    centered = x - x.mean(1, keepdims=True)
    means = centered @ z.T / size
    between = means**2 @ size / n
    within = ((centered - means @ z)**2).mean(1)
    total = x.var(1)
    np.testing.assert_allclose(within + between, total, atol=1e-12, rtol=0)
    mu = centered @ w.T / ns
    sig2 = ((centered - mu @ w)**2) @ w.T / ns
    correction = counts * (ns-counts) / np.maximum(ns-1, 1)
    cond = ((mu @ counts.T)**2 + sig2 @ correction.T) @ (1/size) / n
    null = total * (len(size)-1) / (n-1)
    return dict(total=total, within=within, between=between, ratio=divide(between, total),
                between_null=null, between_excess=between-null, between_cond=cond, between_adj=between-cond)


def v2(y, groups, strata):
    """Each Pearson column contributes between variance of an indicator divided by its margin."""
    obs, cond = np.zeros((2, len(y)))
    k = np.zeros(len(y))
    for label in np.unique(y):
        vals = y == label
        p = vals.mean(1)
        c = components(vals, groups, strata)
        k += p > 0
        obs += c['between'] / np.where(p > 0, p, 1)
        cond += c['between_cond'] / np.where(p > 0, p, 1)
    r = np.minimum(k-1, len(np.unique(groups))-1)
    return divide(obs, r), divide(cond, r)


def permutations(x, g, seed, draws=999):
    rng = np.random.default_rng([20261227, int(seed), 61])
    size = design(g).sum(1).astype(int)
    starts = np.cumsum(np.r_[0, size[:-1]])
    perm = rng.permuted(np.tile(np.arange(len(g)), (draws, 1)), axis=1)
    v = []
    for y in x:
        means = np.add.reduceat(y[perm], starts, axis=1)/size
        v.append(((means-y.mean())**2) @ size / len(g))
    return dict(perm_mean=np.mean(v, axis=1), perm_q95=np.quantile(v, .95, axis=1, method='higher'))


def crossing(o, a, b, g, h):
    t = np.asarray(o)//len(g)+1
    slots = np.bincount(t, minlength=h+1)
    cross = np.bincount(t[g[a] != g[b]], minlength=h+1)
    return dict(slots=slots, cross_slots=cross, cross_share=divide(cross, slots))


def local(x, edges):
    u, v = edges.T
    d = abs(x[:, u] - x[:, v])
    n = x.shape[1]
    count = (x[:, :, None] == np.arange(1, 8)).sum(1)
    same = (d == 0).mean(1)
    return dict(pairs=len(u), same=same, distance=d.mean(1),
                excess=same-(count*(count-1)).sum(1)/(n*(n-1)))


def identity_edge_expected(strata, edges, mask):
    """Probability of same identity if labels are permuted within initial bin x degree."""
    _, s = np.unique(strata, return_inverse=True)
    n = np.bincount(s)
    blue = np.bincount(s, weights=mask==1)
    green = n-blue
    i, j = s[edges.T]
    same = i == j
    return (blue[i]*(blue[j]-same) + green[i]*(green[j]-same))/(n[i]*(n[j]-same))


def distribution(x, g):
    z = design(g)
    size = z.sum(1)
    p = np.stack([(x == b) @ z.T for b in range(1, 8)], axis=2) / size[None, :, None]
    mu = x @ z.T / size
    weights = size / len(g)
    i, j = np.triu_indices(len(z), 1)
    w = size[i]*size[j]
    w /= w.sum()
    directions = np.sign(mu-4)
    def stable(sign):
        return np.array([np.nan if t<11 else (directions[11:t+1] == sign).all(0) @ weights
                         for t in range(len(x))])
    low, high = stable(-1), stable(1)
    tv = abs(p[:, i] - p[:, j]).sum(2)/2
    return dict(pair_gap=abs(mu[:, i] - mu[:, j]) @ w,
                pair_tv=tv @ w, modal=p.max(2) @ weights,
                entropy=-(p*np.log(np.where(p > 0, p, 1))).sum(2) @ weights,
                low_mass=(mu < 4) @ weights, neutral_mass=(mu == 4) @ weights, high_mass=(mu > 4) @ weights,
                mu_min=mu.min(1), mu_max=mu.max(1), mu_median=np.median(mu, axis=1),
                stable10=np.array([np.nan if t < 10 else
                    ((directions[t] != 0) & (directions[t-9:t+1] == directions[t]).all(0)) @ weights
                    for t in range(len(x))]),
                stable11=low+high, stable_low11=low, stable_high11=high)


def read(root):
    phase = root / '2026-12-10/phase1-results-analysis'
    reg = pd.read_csv(checked(phase / 'tables/run_inventory.csv',
        'f3353367f30a7d3f17225e828efb03327393a38736d86a74fe0454bef0f42165'))
    reg = reg.set_index(['run_id','horizon'], drop=False).to_dict('index')
    runs, graphs, initials, histories = [], {}, {}, {}
    for d, pins, run, h, nslots in sources(root):
        meta = reg.pop((run, h))
        if meta['cell_id'].endswith('B0'):
            continue
        fields = {k:meta[k] for k in META}
        files = {k:checked(d/k, pins[k]) for k in ('initial.json','events.csv.gz','feed.csv.gz','snapshots.json')}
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
        state = (tuple(ix), tuple(init), tuple(mask))
        require(len(ix) == 500 and initials.setdefault(seed, state) == state, 'matched assignment')
        events = pd.read_csv(files['events.csv.gz'], usecols=lambda k: k in
                             ['ordinal','agent_id','before','after','from_stance','to_stance'])
        x = replay(events.rename(columns={'from_stance':'before','to_stance':'after'}), ix, init, h)
        snaps = json.loads(files['snapshots.json'].read_bytes())
        for snap in snaps if isinstance(snaps, list) else snaps['snapshots']:
            np.testing.assert_array_equal(x[snap['next_event_ordinal']//500], [snap['private'][a] for a in ix])
        prefix = x[:31].tobytes()
        require(histories.setdefault(run, prefix) == prefix, 'prefix mismatch')
        edges = np.array(sorted(tuple(sorted((ix[a],ix[b]))) for a,b in j.get('edges', j.get('exposure_edges'))))
        feed = pd.read_csv(files['feed.csv.gz'], usecols=['ordinal','receiver_agent_id','source_agent_id'])
        require(len(feed) == nslots, 'slot receipt')
        contacts(feed, ix, mask, h, edges)
        key = seed, meta['cell_id'][-2:]
        np.testing.assert_array_equal(graphs.setdefault(key, edges), edges)
        runs.append((fields,key,x,mask,feed.ordinal.to_numpy(),
                     feed.receiver_agent_id.map(ix).to_numpy(), feed.source_agent_id.map(ix).to_numpy()))
    require(not reg and len(runs) == 92 and len(histories) == 80 and
            len(graphs) == len({v.tobytes() for v in graphs.values()}) == 20, 'coverage')
    return runs, graphs


def partition(graph, algo, res):
    if algo == 'louvain':
        groups = nx.community.louvain_communities(graph, resolution=res, seed=SEED)
    else:
        groups = nx.community.greedy_modularity_communities(graph, resolution=res)
    require(nx.community.is_partition(graph, groups), 'partition')
    labels = np.empty(len(graph), int)
    for i, members in enumerate(sorted(tuple(sorted(c)) for c in groups)):
        labels[list(members)] = i
    return labels, nx.community.modularity(graph, groups, resolution=res)


def save(name, frame):
    path = BASE / 'tables'
    path.mkdir(exist_ok=True)
    frame.to_csv(path / ('comm_'+name+'.csv'), index=False, float_format='%.12g', lineterminator='\n')
    print(name, len(frame), flush=True)


def graph_map(graphs):
    info = {}
    for key, edges in graphs.items():
        net = nx.Graph()
        net.add_nodes_from(range(500))
        net.add_edges_from(edges.tolist())
        require(net.number_of_edges() == len(edges) and not nx.number_of_selfloops(net)
                and nx.is_connected(net), 'graph')
        deg = np.array([net.degree(i) for i in range(500)])
        g, mod = partition(net, *MAIN)
        info[key] = net, deg, g, mod
    for seed, _ in info:
        np.testing.assert_array_equal(info[seed, 'B1'][1], info[seed, 'B2'][1])
    return info


def main_round(runs, graphs, info):
    out = []
    for f,key,x,mask,o,a,b in runs:
        net, deg, g, mod = info[key]
        strata = x[0]*(deg.max()+1)+deg
        d = components(x, g, strata)
        d.update(distribution(x, g))
        d.update(permutations(x, g, key[0]))
        d.update(crossing(o, a, b, g, f['horizon']))
        for label, group in [('community', g), ('identity', mask)]:
            obs, cond = v2(np.sign(x-4), group, strata)
            d[label+'_side_v2'] = obs
            d[label+'_side_cond'] = cond
            d[label+'_side_adj'] = obs-cond
        u,v = graphs[key].T
        eq = mask[u] == mask[v]
        sim = x[:, u] == x[:, v]
        d['identity_equal'] = eq.mean()
        d['opinion_equal'] = sim.mean(1)
        d['local_gap'] = sim[:, eq].mean(1)-sim[:, ~eq].mean(1)
        expected = identity_edge_expected(strata, graphs[key], mask)
        d['edge_identity_cond'] = expected.mean()
        d['local_cov_adj'] = ((sim-sim.mean(1, keepdims=True))*(eq-expected)).mean(1)
        d['local_gap_adj'] = d['local_cov_adj'] / eq.var()
        out.append(pd.DataFrame(f | dict(sweep=np.arange(len(x))) | d))
    frame = pd.concat(out, ignore_index=True)
    old = pd.read_csv(OLD / 'tables/group_round.csv')
    ref = frame.merge(old, on=META+['sweep'], suffixes=('', '_old'), validate='1:1')
    require(len(ref) == len(frame) == 4412, 'round coverage')
    np.testing.assert_allclose(ref.total, ref.total_old, atol=1e-11, rtol=0)
    np.testing.assert_allclose(ref.opinion_equal, ref.equal, atol=1e-11, rtol=0)
    np.testing.assert_array_equal(ref.slots, ref.same_slots+ref.other_slots)
    save('round', frame)


def levels(info, graphs, runs):
    parts, specs, localsets, details = {}, [], {}, []
    for key, (graph, deg, g, mod) in info.items():
        seed, network = key
        f, _, x, mask, *_ = next(r for r in runs if r[1] == key)
        strata = x[0]*(deg.max()+1)+deg
        edges = graphs[key]
        u,v = edges.T
        for algo in ['louvain', 'greedy']:
            for resolution in [.5, 1., 1.5, 2.]:
                labels, quality = partition(graph, algo, resolution)
                if (algo, resolution) == MAIN:
                    np.testing.assert_array_equal(labels, g)
                parts[key,algo,resolution] = labels
                c, cond = v2(mask[None, :], labels, strata)
                counts = sorted(np.bincount(labels).tolist(), reverse=True)
                specs.append(dict(matched_seed=seed, network=network, algorithm=algo, resolution=resolution,
                                 rng=str(SEED) if algo=='louvain' else '', groups=len(counts),
                                 sizes='|'.join(map(str, counts)), modularity=quality,
                                 cross_edges=int((labels[u]!=labels[v]).sum()),
                                 cross_edge_share=(labels[u]!=labels[v]).mean(),
                                 identity_v2=c.item(), identity_cond=cond.item(), identity_adj=(c-cond).item()))
        adj = nx.to_numpy_array(graph)
        dist = shortest_path(adj, directed=False, unweighted=True, method='D')
        two = np.argwhere(np.triu(dist==2, 1))
        span = abs(np.arange(500)[:,None]-np.arange(500))
        ring = np.minimum(span,500-span)
        localsets[key] = dict(hop1=edges, hop2=two,
                             **{f'ring{r}':np.argwhere(np.triu((ring<=r),1)) for r in [2,5,10,25]})
        common = (adj[u]*adj[v]).sum(1)
        other = graphs[seed, 'B2' if network=='B1' else 'B1']
        overlap = int(adj[tuple(other.T)].sum())
        require(overlap < len(edges), 'identical graph pair')
        details.append(dict(matched_seed=seed, network=network, nodes=len(deg), edges=len(edges),
                            paired_degrees=int((deg==info[seed, 'B2' if network=='B1' else 'B1'][1]).sum()),
                            degree_count='|'.join(f'{k}:{v}' for k,v in enumerate(np.bincount(deg)) if v),
                            connected=int(nx.is_connected(graph)), clustering=nx.average_clustering(graph),
                            transitivity=nx.transitivity(graph), diameter=int(dist.max()),
                            mean_path=dist.sum()/500/499, shared_edges=overlap,
                            common_neighbors=common.mean(), jaccard_ex_endpoints=(common/(deg[u]+deg[v]-2-common)).mean(),
                            ring2_share=(ring[u,v]<=2).mean(),
                            views=sum(k==key for f,k,*_ in runs)))
    specs = pd.DataFrame(specs)
    old = pd.read_csv(OLD / 'tables/group_network.csv')
    check = specs.query("algorithm=='louvain' and resolution==1").merge(old, on=['matched_seed','network'])
    require(len(check)==20, 'old graph count')
    np.testing.assert_allclose(check.identity_v2, check.louvain_v2, atol=1e-11, rtol=0)
    save('partition', specs)
    save('network', pd.DataFrame(details))
    return parts, localsets


def margin_check(x, g, margin):
    z = design(g)
    size = z.sum(1)
    offset = (x[11:]-4) @ z.T
    low = (offset < -margin*size).all(0) @ size / len(g)
    high = (offset > margin*size).all(0) @ size / len(g)
    return dict(margin=margin, low=low, high=high, smaller=min(low, high), both=int(min(low, high)>0))


def sensitivity(root, runs, graphs, info):
    parts, localsets = levels(info, graphs, runs)
    rows, local_rows, stable = [], [], []
    for f,key,x,mask,o,a,b in runs:
        deg = info[key][1]
        strata = x[0]*(deg.max()+1)+deg
        base = f | dict(sweep=np.arange(len(x)))
        for (k, algo, resolution), labels in parts.items():
            if k != key:
                continue
            data = components(x,labels,strata)
            rows.append(pd.DataFrame(base | dict(algorithm=algo, resolution=resolution) | data))
            for margin in [0, .25, .5]:
                stable.append(f | dict(algorithm=algo, resolution=resolution) | margin_check(x,labels,margin))
        opposite = key[0], 'B1' if key[1]=='B2' else 'B2'
        data = components(x,info[opposite][2],strata)
        rows.append(pd.DataFrame(base | dict(algorithm='project_other', resolution=1.) | data))
        for scale, edges in localsets[key].items():
            local_rows.append(pd.DataFrame(base | dict(scale=scale) | local(x,edges)))
    data = pd.concat(rows, ignore_index=True)
    old = pd.read_csv(root/'2026-12-10/phase1-results-analysis/round2/network/data/community_round.csv.gz')
    old = old[old.layer == 'private_state']
    ref = data.merge(old, on=[k for k in META if k not in ('panel','paired_D')]+['sweep','algorithm','resolution'],
                     validate='1:1')
    require(len(ref) == len(old) == 4412*8, 'sensitivity coverage')
    for src,col in [('between','between_variance'),('within','within_variance'),
                    ('between_null','global_relabel_expected_between_variance')]:
        np.testing.assert_allclose(ref[src], ref[col], atol=1e-11, rtol=0)
    save('sensitivity', data)
    save('local', pd.concat(local_rows, ignore_index=True))
    save('stability', pd.DataFrame(stable))


def scope(frame):
    return dict(D=frame[frame.paired_D==1], A=frame[frame.horizon==30],
                Q3=frame[(frame.model=='Qwen') & (frame.topic_key=='retirement') & (frame.horizon==60)])


def summarize():
    """All contrasts can be reconstructed from the public aggregate tables."""
    from scipy.stats import t
    tables = BASE / 'tables'
    results = []
    keys = ['model','topic_key','matched_seed']
    r = pd.read_csv(tables/'comm_round.csv')
    s = pd.read_csv(tables/'comm_sensitivity.csv')
    loc = pd.read_csv(tables/'comm_local.csv')
    require(len(s)==39708 and len(r)==4412 and len(loc)==26472, 'public rows')
    for df in (r, s):
        np.testing.assert_allclose(df.total, df.within+df.between, atol=2e-10, rtol=0)
        np.testing.assert_allclose(df.between_adj, df.between-df.between_cond, atol=2e-10, rtol=0)
    base = r.groupby(META, sort=False)
    r['within_change'] = r.within-base.within.transform('first')
    r['between_change'] = r.between-base.between.transform('first')
    r['all_cross_share'] = base.cross_slots.transform('sum')/base.slots.transform('sum')
    r['stable_smaller'] = np.minimum(r.stable_low11, r.stable_high11)
    r['both_stable'] = (r.stable_smaller>0).astype(int)
    common = ['total','within','between','between_excess','between_adj','ratio']
    metrics = common + ['between_change','within_change','pair_gap','pair_tv','modal','entropy',
                        'stable10','stable11','stable_smaller','both_stable','community_side_v2',
                        'community_side_adj','identity_side_v2','identity_side_adj','local_gap',
                        'local_gap_adj','all_cross_share']
    for df, cols, spec in [(r,metrics,[]), (s,common,['algorithm','resolution']),
                           (loc,['same','excess','distance'],['scale'])]:
        endpoint = df[df.sweep == df.horizon].copy()
        endpoint['a'] = endpoint.cell_id.str[-4]
        endpoint['b'] = endpoint.cell_id.str[-1]
        batches = endpoint.groupby(spec) if spec else [(('primary',), endpoint)]
        for fit, sub in batches:
            name = '_'.join(map(str, fit))
            for panel, block in scope(sub).items():
                for axis,other,left,right in [('b','a','1','2'), ('a','b','0','1')]:
                    if spec and axis=='a':
                        continue
                    data = block.set_index(keys+[other])
                    low = data[data[axis]==left][cols]
                    high = data[data[axis]==right][cols].reindex(low.index)
                    diff = high-low
                    require(len(diff)=={'D':24,'A':20,'Q3':6}[panel] and not diff.isna().any().any()
                            and diff.index.is_unique, 'paired endpoint')
                    seed = diff.groupby(level='matched_seed').mean()
                    ci = seed.sem()*t.ppf(.975,len(seed)-1) if panel=='A' else seed.mean()*np.nan
                    for col in cols:
                        z = diff[col]
                        results.append(dict(scope=panel,fit=name,contrast='B2-B1' if axis=='b' else 'A1-A0',
                            metric=col, pairs=len(z), seeds=len(seed), low_condition=low[col].mean(),
                            high_condition=high[col].mean(), delta=z.mean(), median=z.median(),
                            minimum=z.min(), maximum=z.max(), positive=(z>1e-10).sum(),
                            negative=(z< -1e-10).sum(), seed_t_low=z.mean()-ci[col], seed_t_high=z.mean()+ci[col]))
    save('summary', pd.DataFrame(results))


if __name__ == '__main__':
    arg = argparse.ArgumentParser()
    arg.add_argument('--root', type=Path, help='controlled evidence root; omit for aggregate-only summary')
    opts = arg.parse_args()
    if opts.root:
        runs, graphs = read(opts.root)
        info = graph_map(graphs)
        main_round(runs, graphs, info)
        sensitivity(opts.root, runs, graphs, info)
    summarize()
