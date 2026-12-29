"""Rebuild the two report tables from published aggregates (Python 3.9+)."""
import argparse
import csv
import io
from collections import Counter, defaultdict
from math import isclose
from pathlib import Path

HERE = Path(__file__).resolve().parent
R7 = HERE.parent / '2026-12-29-social-influence-analysis' / 'tables'
R8 = HERE.parent / '2026-12-29-exposure-argument-validation' / 'tables'
NET = HERE.parent / '2026-12-27-network-structure-analysis' / 'tables'


def rows(path, **filters):
    with path.open(encoding='utf-8-sig', newline='') as f:
        for r in csv.DictReader(f):
            if all(r[k] == v for k, v in filters.items()):
                yield r


def run(r):
    return '|'.join(r[k] for k in ('model', 'topic_key', 'matched_seed', 'A', 'network'))


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def identity():
    core = list(rows(R7 / 'core_run.csv', part='all'))
    keys = {run(r) for r in core}
    check(len(core) == len(keys) == 48, 'run keys')
    paths = defaultdict(Counter)
    for r in rows(NET / 'flow_transitions.csv', common='1', horizon='60'):
        if r['network'] not in ('B1', 'B2'):
            continue
        x, y = int(r['x']) - 4, int(r['y']) - 4
        check(x != y, 'transition includes stay')
        kind = ('from_mid' if x == 0 else 'to_mid' if y == 0 else 'cross' if x*y < 0
                else 'inward' if abs(x) > abs(y) else 'stronger')
        c = paths[run(r)]
        c[kind] += int(r['move'])
        c['moves'] += int(r['move'])
        c['G'] += float(r['contract'])
        c['D'] += float(r['contract']) - float(r['expand'])
        if kind == 'inward':
            c['G_in'] += float(r['contract'])
    check(set(paths) == keys, 'transition coverage')
    summary = []
    for a in ('0', '1'):
        group = [r for r in core if r['A'] == a]
        check(len(group) == 24, 'identity coverage')
        total = Counter()
        majority = 0
        for r in group:
            c = paths[run(r)]
            for k, source in [('moves','moves'), ('inward','moves_B'), ('G','G'),
                              ('D','D'), ('G_in','G_B')]:
                check(isclose(c[k], float(r[source]), abs_tol=1e-9), (run(r), k))
            majority += c['G_in'] > c['G']/2
            total.update(c)
        counts = ['moves', 'inward', 'stronger', 'to_mid', 'cross', 'from_mid']
        summary.append(dict(A=a, runs=len(group), **{k: total[k] for k in counts},
                            G=f"{total['G']:.6f}", G_in=f"{total['G_in']:.6f}",
                            mean_D=f"{total['D']/len(group):.9f}",
                            inward_G_pct=f"{100*total['G_in']/total['G']:.6f}",
                            majority_runs=majority))
    for k in ('moves', 'inward', 'mean_D'):
        print(k, 'relative decrease %.2f%%' % (100*(1-float(summary[1][k])/float(summary[0][k]))))
    return keys, summary


def exits(keys):
    spec = dict(panel='common', starts='26', spec='base', arms='TO', mode='std')
    diff = list(rows(R8/'exp_run_diff.csv', **spec, pair='TO', level='run'))
    check(len(diff) == 48 and {r['group'] for r in diff} == keys, 'T/O run coverage')
    # Inputs per 1,000 opportunities. Negative values mean fewer T exits.
    delta = [float(r['to_mid_k'])+float(r['cross_k']) for r in diff]
    print('T < O, equal, T > O:', sum(d < -1e-8 for d in delta),
          sum(abs(d) <= 1e-8 for d in delta), sum(d > 1e-8 for d in delta))
    rates = defaultdict(dict)
    for r in rows(R8/'exp_rates.csv', **spec):
        if r['level'] in ('all', 'A', 'network', 'model_topic'):
            pair = rates[r['level'], r['group']]
            check(r['kind'] not in pair, 'duplicated rate')
            pair[r['kind']] = r
    out = []
    for r in rows(R8/'exp_difference.csv', **spec, pair='TO'):
        key = r['level'], r['group']
        if key not in rates:
            continue
        pair = rates.pop(key)
        check(pair['T']['n'] == pair['O']['n'], key)
        record = dict(level=key[0], group=key[1], weight_each=pair['T']['n'])
        for arm in ('O', 'T'):
            v = pair[arm]
            for k in ('move', 'in', 'to_mid', 'cross'):
                record[arm+'_'+k+'_pct'] = float(v[k+'_k'])/10
            record[arm+'_exit_pct'] = record[arm+'_to_mid_pct'] + record[arm+'_cross_pct']
            record[arm+'_in_given_move_pct'] = float(v['in_cond'])*100
        change = record['T_exit_pct'] - record['O_exit_pct']
        check(isclose(change, (float(r['cross_k']) + float(r['to_mid_k']))/10,
                      abs_tol=1e-7), key)
        record['T_minus_O_exit_pp'] = change
        out.append({k: f'{v:.6f}' if isinstance(v, float) else v for k, v in record.items()})
    check(not rates and len(out) == 11, 'missing subgroup')
    print('model-topic groups with fewer T exits:',
          sum(r['level']=='model_topic' and float(r['T_minus_O_exit_pp']) < 0 for r in out))
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='regenerate CSVs')
    args = parser.parse_args()
    keys, a = identity()
    for name, data in [('identity_paths.csv', a), ('exposure_exits.csv', exits(keys))]:
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)
        path = HERE / name
        if args.write:
            path.write_bytes(buf.getvalue().encode())
        check(path.read_text(encoding='utf-8') == buf.getvalue(), name)
        print(name, 'OK')


if __name__ == '__main__':
    main()
