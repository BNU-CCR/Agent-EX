"""RQ4: private-state reconstruction and aggregate measurement; no raw-text output."""
from typing import NamedTuple
from itertools import combinations_with_replacement, combinations, product
from pathlib import Path
import sys
import gzip
import json
import hashlib
import numpy as np
import pandas as pd


class State(NamedTuple):
    stance: np.ndarray
    texts: tuple
    moves: np.ndarray
    active: np.ndarray


def unique_add(seen, key):
    if key in seen:
        raise ValueError('Duplicate trajectory or condition')
    seen.add(key)


def snapshots(item, rounds):
    ids = {u:i for i,u in enumerate(sorted(item['initial']))}
    n = len(ids)
    if len(item['events']) != n * rounds[-1]:
        raise ValueError('Incomplete horizon')
    x = np.array([item['initial'][u][0] for u in ids])
    texts = [item['initial'][u][1] for u in ids]
    if not np.all((x >= 1) & (x <= 7)):
        raise ValueError('Initial stance out of range')
    moves, active = np.zeros(n, int), np.zeros(n, int)
    result, start = {}, 0
    for t in rounds:
        for k in range(start, n*t):
            e = item['events'][k]
            i = ids[e['u']]
            if x[i] != e['x'] or texts[i] != e['b'] or not 1 <= e['y'] <= 7:
                raise ValueError(f'Invalid transition at ordinal {k}')
            moves[i] += int(e['x'] != e['y'])
            active[i] += 1
            x[i], texts[i] = e['y'], e['a']
        result[t] = State(x.copy(), tuple(texts), moves.copy(), active.copy())
        start = n*t
    return result


def entropy(counts):
    counts = counts[counts > 0]
    if not counts.size:
        return np.nan
    p = counts/counts.sum()
    return -(p * np.log2(p)).sum()


def avg(x):
    return x.mean() if x.size else np.nan


def subset_j(raw, keep):
    i, k, j = raw
    values = j[keep[i] & keep[k] & np.isfinite(j)]
    return len(values), avg(values)


def strata(ix, i, k, j, n):
    # Index categories 1..n; retain cells absent from any one snapshot.
    code = np.minimum(ix[i], ix[k]) * (n+1) + np.maximum(ix[i], ix[k])
    ok = np.isfinite(j)
    size = np.bincount(ix, minlength=n+1)
    total, valid, num = [np.bincount(code, weights=w, minlength=(n+1)**2)
                         for w in (None, ok.astype(int), np.nan_to_num(j))]
    res = {}
    for a,b in combinations_with_replacement(range(1,n+1),2):
        h = a*(n+1)+b
        res[a,b] = dict(left_n=size[a], right_n=size[b], small_n=min(size[a],size[b]),
                        pairs=total[h], valid=int(valid[h]),
                        j=num[h]/valid[h] if valid[h] else np.nan)
    return res


def measure(snap, sets, edges):
    x = snap.stance
    n = len(x)
    i,k = np.triu_indices(n, 1)
    same = x[i] == x[k]
    lines = [''.join(t.split()) for t in snap.texts]
    unique, eq = np.unique(lines, return_inverse=True)
    chars = np.array(list(map(len, lines)))
    bycode = {code:p for p,code in enumerate(sorted(set().union(*sets)))}
    inc = np.zeros((n,len(bycode)), dtype=np.int32)
    for r, codes in enumerate(sets):
        for code in codes:
            inc[r,bycode[code]] = 1
    counts = inc.sum(0)
    size = inc.sum(1)
    overlap = (inc @ inc.T)[i,k]
    union = size[i] + size[k] - overlap
    ok = union > 0
    both = (size[i] * size[k]) > 0
    j = np.divide(overlap, union, out=np.full(i.shape,np.nan), where=ok)
    adj = np.zeros((n,n),bool)
    for a,b in edges:
        if a == b:
            raise ValueError('Self edge')
        adj[min(a,b),max(a,b)] = True
    edge = adj[i,k]
    stats = dict(n=n, inactive=(snap.active==0).sum(),
                 variance=x.var(), stance_h=entropy(np.bincount(x)),
                 chars=chars.mean(), unique_text=len(unique), exact=(eq[i]==eq[k]).mean(),
                 claims=counts.sum(), distinct=len(counts), per_person=size.mean(),
                 nonempty=(size>0).sum(), claim_h=entropy(counts),
                 top3=np.sort(counts)[-3:].sum()/counts.sum() if counts.size else np.nan,
                 pairs=len(i), valid=ok.sum(), both_nonempty=both.sum(), j=avg(j[ok]),
                 same_valid=(ok&same).sum(), same_diversity=1-avg(j[ok&same]),
                 cross_j=avg(j[ok&~same]), both_j=avg(j[both]),
                 one_each=avg(overlap[both]/(size[i]*size[k])[both]),
                 edge_valid=(ok&edge).sum() if edges else np.nan,
                 edge_j=avg(j[ok&edge]), nonedge_j=avg(j[ok&~edge]) if edges else np.nan)
    side = 2 + np.sign(x-4)
    detected = np.where(both,j,np.nan)
    cells = dict(stance=strata(x, i,k,j,7), side=strata(side,i,k,j,3),
                 stance_both=strata(x,i,k,detected,7),
                 side_both=strata(side,i,k,detected,3),
                 length=strata(1+np.digitize(chars,[60,100,150]),i,k,j,4))
    return stats, cells, (i,k,j)


def support(initial, cells, same=None):
    weights = {p:sum(r[p]['pairs'] for r in initial)
               for p in initial[0] if same is None or same == (p[0]==p[1])}
    keep = {p:w for p,w in weights.items() if w and
            all(r[p]['valid']>=30 and r[p]['small_n']>=10 for r in cells)}
    return weights, keep


def support_mean(initial, cells):
    _, keep = support(initial,cells)
    return [sum(r[p]['j']*r[p]['valid'] for p in keep)/sum(r[p]['valid'] for p in keep)
            if keep else np.nan for r in cells]


def standard(initial, cells, same=None):
    weights, keep = support(initial,cells,same)
    denom = sum(keep.values())
    values = [sum(w*r[p]['j'] for p,w in keep.items())/denom if denom else np.nan
              for r in cells]
    return values, denom/sum(weights.values()) if sum(weights.values()) else np.nan, len(keep)


def evidence(row):
    if row['d_variance'] >= 0 or row['d_stance_h'] >= 0:
        return 'not_narrowed'
    if not (row['min_nonempty'] >= .5 and row['stance_coverage'] >= .5):
        return 'uncertain'
    j, s, h = row['d_j'], row['d_stance_j'], row['d_claim_h']
    if j >= .01 and s >= .01 and h < 0:
        return 'concentrate'
    if j <= -.01 and s <= -.01 and h > 0:
        return 'disperse'
    if abs(j)<.01 and abs(s)<.01 and row['end_same_diversity']>=.5 and row['end_claim_h']>=1:
        return 'diverse'
    return 'uncertain'


TIMES = (0,10,30,60)
WINDOWS = ((0,10),(10,30),(30,60),(0,60))
NETWORKS = ('B0','B1','B2')
BLOCK = ['model','topic','seed','identity','version']
DELTAS = ('variance','stance_h','j','claim_h','same_diversity','cross_j','top3','chars',
          'exact','per_person','one_each','both_j','nonempty','edge_j','nonedge_j')
TARGET = Path(__file__).resolve().parents[1] / 'tables'


def records():
    return dict(snapshots=[],strata=[],tracking=[],initial=[])


def alignment(initial):
    return [dict(left=a, right=b, n=len(u.texts), same_stance=(u.stance==v.stance).sum(),
                 same_reason=sum(t==s for t,s in zip(u.texts,v.texts)))
            for a,b in combinations(sorted(initial),2) for u,v in [(initial[a],initial[b])]]


def collect(out, key, snaps, edges, extract):
    for strict in (False,True):
        meta = key | dict(version='strict' if strict else 'main')
        raw, sets = {}, {}
        for t,snap in snaps.items():
            sets[t] = [set(extract(meta['topic'],txt,strict=strict)) for txt in snap.texts]
            stats, cells, raw[t] = measure(snap,sets[t],edges)
            fields = meta | dict(round=t)
            out['snapshots'].append(fields | stats)
            for kind, data in cells.items():
                out['strata'].extend(fields | dict(kind=kind,left=a,right=b) | values
                                     for (a,b), values in data.items())
        for start,end in WINDOWS:
            a,b = snaps[start], snaps[end]
            stable = a.moves == b.moves
            s1,j1 = subset_j(raw[start],stable)
            s2,j2 = subset_j(raw[end],stable)
            own = np.array([len(f&g)/len(f|g) for f,g in zip(sets[start],sets[end]) if f or g])
            out['tracking'].append(meta | dict(
                start=start, end=end, stable_n=stable.sum(), not_active=(a.active==b.active).sum(),
                stable_before_pairs=s1, stable_after_pairs=s2, stable_before_j=j1, stable_after_j=j2,
                d_stable_j=j2-j1, own_valid=len(own), own_j=avg(own),
                own_exact=np.mean([u==v for u,v in zip(a.texts,b.texts)])))


def aggregate(snapshots, strata_table, tracking):
    changes, contrasts = [], []
    per_run = snapshots.set_index(BLOCK+['net','round'], verify_integrity=True).to_dict('index')
    selfrows = tracking.set_index(BLOCK+['net','start','end'], verify_integrity=True).to_dict('index')
    strata = {k:frame.set_index(['left','right'],verify_integrity=True).to_dict('index')
              for k,frame in strata_table.groupby(BLOCK+['net','round','kind'])}
    for key in sorted(set(k[:-2] for k in per_run)):
        for start,end in WINDOWS:
            meta = dict(zip(BLOCK,key)) | dict(start=start,end=end)
            rows = {}
            for net in NETWORKS:
                a,b = [per_run[key+(net,t)] for t in (start,end)]
                row = meta | dict(net=net, min_nonempty=min(a['nonempty']/a['n'],b['nonempty']/b['n']),
                                  end_claim_h=b['claim_h'],end_same_diversity=b['same_diversity'])
                row.update(selfrows[key+(net,start,end)])
                row.update({'d_'+m:b[m]-a[m] for m in DELTAS})
                rows[net] = row
            for name,kind,same in [('stance','stance',None),('same','stance',True),
                                   ('stance_both','stance_both',None),
                                   ('side','side',None),('side_both','side_both',None),
                                   ('cross','stance',False),('length','length',None)]:
                r0 = [strata[key+(net,0,kind)] for net in NETWORKS]
                tests = [strata[key+(net,t,kind)] for net in NETWORKS for t in (start,end)]
                values, coverage, count = standard(r0, tests, same=same)
                if name == 'stance':
                    matched = support_mean(r0, tests)
                for i,row in enumerate(rows.values()):
                    if name == 'stance':
                        row['d_support_j'] = matched[2*i+1]-matched[2*i]
                    row[name+'_coverage'] = coverage
                    row[name+'_cells'] = count
                    row['d_'+name+'_j' if name!='cross' else 'd_cross_std_j'] = values[2*i+1]-values[2*i]
            for row in rows.values():
                changes.append(row | dict(evidence=evidence(row)))
            for ref, net in combinations(NETWORKS,2):
                a,b = rows[ref],rows[net]
                contrasts.append(meta | dict(contrast=net+'-'+ref,stance_coverage=a['stance_coverage'])
                                 | {m:b[m]-a[m] for m in a if m.startswith('d_')})
    return pd.DataFrame(changes), pd.DataFrame(contrasts)


def summary(contrasts):
    group = ['model','topic','version','contrast','start','end']
    measures = ['d_variance','d_stance_h','d_j','d_claim_h','d_support_j',
                'd_stance_both_j','d_side_j','d_side_both_j',
                'd_stance_j','d_same_j','d_cross_std_j','d_length_j','d_stable_j','d_both_j','d_one_each']
    rows = []
    for key,frame in contrasts.groupby(group):
        row = dict(zip(group,key)) | dict(blocks=len(frame))
        for name in measures:
            x = frame[name].dropna()
            row[name] = x.mean()
            row[name+'_n'] = x.size
            row[name+'_min'] = x.min()
            row[name+'_max'] = x.max()
            row[name+'_positive'] = (x>1e-12).sum()
            row[name+'_negative'] = (x< -1e-12).sum()
        rows.append(row)
    return pd.DataFrame(rows)


def rebuild(folder):
    from claims import extract
    output = records()
    seen = set()
    base = ('Qwen','Gemma'), ('retirement','genai-net-job-loss','gm-market-support'), (20261201,20261202)
    for model,topic,seed in product(*base):
        initial = {}
        ids = None
        for identity,net in product(('A0','A1'),NETWORKS):
            cell = f'SIS-{identity}-{net}'
            name = f'{model}-{topic}-{seed}-{cell}'
            path = folder/'runs'/(name+'.json.gz')
            with path.open('rb') as fp:
                if hashlib.file_digest(fp,'sha256').hexdigest() != (folder/(name+'.sha256')).read_text().strip():
                    raise ValueError('Run checksum mismatch')
            with gzip.open(path,'rt',encoding='utf8') as fp:
                item = json.load(fp)
            unique_add(seen, item['run'])
            if tuple(item[k] for k in ('model','topic','seed','cell')) != (model,topic,seed,cell):
                raise ValueError('Cross-run linkage')
            local = {u:i for i,u in enumerate(sorted(item['initial']))}
            if len(local) != 500 or (ids is not None and ids != local):
                raise ValueError('Mismatched roster')
            ids = local
            edges = {tuple(sorted((ids[u],ids[v]))) for u,v in item['edges'] or []}
            if len(edges) != (0 if net=='B0' else 1000):
                raise ValueError('Unexpected graph')
            snaps = snapshots(item,TIMES)
            initial[cell] = snaps[0]
            meta = dict(model=model,topic=topic,seed=seed,identity=identity,net=net)
            collect(output,meta,snaps,edges,extract)
            del item
        output['initial'].extend(dict(model=model,topic=topic,seed=seed) | row for row in alignment(initial))
        print('Processed',model,topic,seed,flush=True)
    return {k:pd.DataFrame(v) for k,v in output.items()}


def emit(table, path):
    table.to_csv(path,index=False,lineterminator='\n',encoding='utf-8-sig',float_format='%.14g')


def verify(tables):
    reference = pd.read_csv(TARGET.parents[1]/'2026-12-10-phase1-round2/evidence/common_panel_endpoint.csv')
    ref = reference[reference.metric=='variance'].set_index(['topic_key','matched_seed','cell_id'])
    frames = tables['snapshots']
    if len(frames)!=576 or len(tables['initial'])!=180 or len(tables['tracking'])!=576:
        raise ValueError('Incomplete coverage')
    for row in frames[frames['round']==60].itertuples():
        cell = f'SIS-{row.identity}-{row.net}'
        old = ref.loc[(row.topic,row.seed,cell),row.model.lower()+'_R60']
        np.testing.assert_allclose(row.variance,old,rtol=0,atol=1e-11)
    for key,group in tables['strata'].groupby(BLOCK+['net','round','kind']):
        if group.pairs.sum()!=124750:
            raise ValueError('Missing dyads')


def main(source=None):
    if source:
        tables = rebuild(Path(source))
        verify(tables)
        TARGET.mkdir(parents=True,exist_ok=True)
        for name,table in tables.items():
            emit(table,TARGET/f'converge_{name}.csv')
    tables = {k:pd.read_csv(TARGET/f'converge_{k}.csv') for k in records()}
    verify(tables)
    changes, contrasts = aggregate(tables['snapshots'],tables['strata'],tables['tracking'])
    for key,data in [('changes',changes),('contrasts',contrasts),('summary',summary(contrasts))]:
        if source:
            emit(data,TARGET/f'converge_{key}.csv')
        else:
            archived = pd.read_csv(TARGET/f'converge_{key}.csv')
            pd.testing.assert_frame_equal(data, archived, check_dtype=False, check_exact=False,
                                          atol=1e-11,rtol=1e-11)
    print('Panel checked:',len(changes),'run windows,',len(contrasts),'paired contrasts across two versions')


if __name__=='__main__':
    main(*sys.argv[1:])
