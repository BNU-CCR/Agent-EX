import itertools
import csv
from pathlib import Path
import unittest

import numpy as np

import permutation as p


def batch(x, y, m, i, author='other'):
    return p.Batch(i, 'self', x, y, 0, 0, 1, frozenset([author]), m*12, m*12)


class PermutationTests(unittest.TestCase):
    def test_tie_over_and_center(self):
        self.assertEqual(p.score(2, 6, 48), (1, 0, 1, 1))
        self.assertEqual(p.score(4, 5, 60), (1, 1, 0, 0))
        self.assertEqual(p.score(4, 3, 48), (0, 0, 0, 0))

    def test_stays_supply_whole_feeds_and_seed(self):
        rows = [batch(2, 3, 3, 0), batch(2, 2, 1, 1), batch(2, 1, 2, 2)]
        s = p.analyze(rows)
        self.assertEqual(s['main'].n, 2)
        self.assertEqual(s['main'].actual[1], 1)
        self.assertAlmostEqual(s['main'].expect[1], 2/3)
        self.assertAlmostEqual(s['changed'].expect[1], .5)
        self.assertAlmostEqual(s['no_self'].expect[1], .5)
        # Compare random totals to an independent complete enumeration.
        totals = [sum(p.score(r.x, r.y, m.mean)[1] for r,m in zip(rows,z) if r.x!=r.y)
                  for z in itertools.permutations(rows)]
        self.assertAlmostEqual(s['main'].draws[:,1].mean(), np.mean(totals), delta=.06)
        np.testing.assert_array_equal(s['main'].draws, p.analyze(rows)['main'].draws)

    def test_degenerate_missing_prior_or_own_posts(self):
        rows = [batch(2, 3, 3, 0, 'self'), batch(2, 1, 3, 1)]
        s = p.analyze(rows)
        self.assertEqual(s['identifiable'].n, 0)
        self.assertEqual(s['constant'].n, 2)
        self.assertEqual(s['prior'].n, 0)
        self.assertEqual(p.analyze(rows[:1])['no_self'].n, 0)
        self.assertEqual(p.analyze(rows[::-1])['singleton'].n, 0)
        self.assertEqual(p.analyze(rows+[batch(2,3,1,2)])['prior'].expect[1], 1)

    def test_empty_and_repeated_author_history(self):
        initial = {'s': [2,''], 'a': [1,''], 'b': [4,'']}
        e = dict(x=2,y=2,u='s',f=[])
        posts = [dict(x=x, u=u, o=-1) for x,u in [(1,'a'), (1,'a'), (4,'b')]]
        r = list(p.events(dict(initial=initial,events=[e, dict(e, f=posts)])))
        self.assertEqual((r[1].mean,r[1].author,r[1].stable), (24,30,1))
        self.assertEqual(p.analyze(r)['main'].n,0)
        with self.assertRaises(AssertionError):
            list(p.events(dict(initial=initial,events=[dict(e,f=[dict(posts[0],o=0)])])))
        with self.assertRaises(AssertionError):
            list(p.events(dict(initial=initial,events=[dict(u='a',x=1,y=1,p=False,f=[]),
                                                       dict(e,f=[dict(posts[0],o=0)])])))

    def test_b0_missing_and_partial_support(self):
        r = [batch(2, 3, 3, 0),batch(4,5,5,1)]
        z = p.b0_match(r, [], False)
        self.assertEqual((z.n,z.base),(0,2))
        self.assertEqual(p.b0_match(r, r[:1], False).expect[1], 1)
        pools = p.b0_variants(r,r[:1])
        self.assertEqual(pools['x26'].n,1)
        self.assertEqual(pools['endpoint'].base,0)
        self.assertEqual(pools['nonendpoint'].base,2)
        self.assertEqual(p.analyze(r)['changed_identifiable'].n,0)
        self.assertEqual(p.analyze(r+[batch(2,1,1,2)])['changed_identifiable'].n,2)

    def test_pooling_and_draws(self):
        a = p.analyze([batch(2,3,3,0)])['main']
        b = p.analyze([batch(2,3,1,i) for i in range(2)])['main']
        pooled, equal = p.summarize([a,b], False)
        self.assertAlmostEqual(pooled[1]['actual'], 1/3)
        self.assertAlmostEqual(equal[1]['q025'], .5)
        blank = p.summarize([p.Totals()], True)[0][1]
        self.assertIsNone(blank['actual'])
        self.assertIsNone(blank['expected'])
        dummy = p.summarize([p.b0_match([batch(2,3,3,0)], [batch(2,3,2,1)], False)], True)[0][1]
        self.assertIsNone(dummy['actual'])
        self.assertEqual(dummy['expected'], 0)
        self.assertIsNone(dummy['delta_pp'])

    def test_b0_drift(self):
        r = [batch(2,3,3,0), batch(5,5,3,1)]
        d = p.drift([2, 5], r)
        self.assertEqual(d['moves'], 1)
        self.assertEqual(d['inward'], 1)
        self.assertEqual(d['soften'], 1)
        self.assertAlmostEqual(d['D'], 1.25)

    def test_strata_aggregate_and_draw_rows(self):
        diagnostic = []
        o = p.analyze([batch(2,3,3,0),batch(2,3,3,1)], diagnostic=diagnostic)
        strata = p.strata(diagnostic)
        self.assertEqual(sum(r['layers'] for r in strata if r['variant']=='main'),1)
        draws = list(p.draw_rows([o['main']]))
        self.assertEqual(len(draws),p.REPS)
        self.assertEqual(draws[0]['event_closer'],1)
        self.assertEqual(draws[0]['run_closer'],1)

    def test_report_and_missing_run(self):
        o = p.analyze([batch(2,3,3,0),batch(2,3,3,1)])
        summary, runs = p.report({('M','T',1,'SIS-A1-B1'):o},False)
        row = next(z for z in summary if z['scope']=='all' and z['variant']=='main'
                   and z['metric']=='closer' and z['weighting']=='event')
        self.assertEqual(row['hits'],2)
        self.assertEqual(runs[0]['cell'],'SIS-A1-B1')
        with self.assertRaises(ValueError):
            p.compute([])

    def test_b0_never_pools_repeated_controls(self):
        panel = {('M','T',1,'SIS-A1-'+b):{'matched':p.Totals()}
                 for b in ('B1','B2')}
        summary, _ = p.report(panel,True)
        self.assertEqual({r['scope'] for r in summary if r['total_runs']==2},set())
        self.assertTrue({'B1','B2'} <= {r['scope'] for r in summary})


def table(name):
    path = Path(__file__).resolve().parents[1]/'tables'/('perm_'+name+'.csv')
    with path.open(encoding='utf-8',newline='') as f:
        return list(csv.DictReader(f))


class PublicPermutationTests(unittest.TestCase):
    def test_main_replay(self):
        summary = table('summary')
        draws = table('draws')
        self.assertEqual([int(d['draw']) for d in draws],list(range(1,1001)))
        runs = [r for r in table('runs') if r['variant']=='main']
        layers = [r for r in table('layers') if r['variant']=='main']
        self.assertEqual(sum(int(r['batches']) for r in layers),650484)
        self.assertEqual(sum(int(r['moved']) for r in layers),28689)
        for m in p.METRICS:
            parts = [r for r in runs if r['metric']==m]
            self.assertEqual(len({tuple(r[k] for k in p.KEYS) for r in parts}),48)
            if m=='closer':
                self.assertEqual(sum(int(r['hits']) for r in parts),27433)
            for w in ('event','run'):
                row, = [r for r in summary if r['scope']=='all' and r['variant']=='main'
                        and r['weighting']==w and r['metric']==m]
                weights = [int(r['n']) if w=='event' else 1 for r in parts]
                for k in ('actual','expected','delta_pp','self_expected','self_mc'):
                    self.assertAlmostEqual(float(row[k]),np.average([float(r[k]) for r in parts],weights=weights))
                vals = np.array([float(d[w+'_'+m]) for d in draws])
                self.assertAlmostEqual(float(row['mc_mean']),vals.mean())
                self.assertAlmostEqual(float(row['mcse']),vals.std(ddof=1)/np.sqrt(len(vals)))
                self.assertLess(abs(float(row['expected'])-vals.mean()),5*float(row['mcse']))
                self.assertAlmostEqual(float(row['q025']),np.quantile(vals,.025))
                self.assertAlmostEqual(float(row['q975']),np.quantile(vals,.975))

    def test_b0_no_actual_feed(self):
        runs = table('b0_drift')
        self.assertEqual(len(runs),24)
        for r in runs:
            self.assertAlmostEqual(float(r['G'])-float(r['E']),float(r['D']))
            self.assertAlmostEqual(float(r['V0'])-float(r['V60']),float(r['D']))
        total = sum(int(r['moves']) for r in runs)
        results = table('b0_summary')
        for r in results:
            self.assertEqual(r['actual'],'')
            self.assertEqual(r['delta_pp'],'')
            if r['scope'] in ('B1','B2') and r['variant']=='matched':
                self.assertEqual(int(r['base']),total)


if __name__ == '__main__':
    unittest.main()
