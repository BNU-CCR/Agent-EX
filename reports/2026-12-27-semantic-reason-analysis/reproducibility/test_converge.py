"""Synthetic tests: no archive needed."""
import unittest
from xml.etree import ElementTree as ET
import numpy as np
import pandas as pd
import converge as c


class Convergence(unittest.TestCase):
    def test_snapshots_do_not_backfill_or_count_returns_as_stable(self):
        item = dict(initial={'a':[4,'x'], 'b':[5,'y']}, events=[
            dict(u='a', x=4, b='x', y=5, a='z'),
            dict(u='a', x=5, b='z', y=4, a='w'),
            dict(u='b', x=5, b='y', y=6, a='future'),
            dict(u='b', x=6, b='future', y=6, a='last')])
        s = c.snapshots(item, (0,1,2))
        self.assertEqual(s[1].texts, ('w','y'))
        self.assertEqual(s[0].texts, ('x','y'))
        np.testing.assert_array_equal(s[1].moves, [2,0])
        np.testing.assert_array_equal(s[1].active, [2,0])
        item['events'][1]['b'] = 'future'
        with self.assertRaises(ValueError):
            c.snapshots(item, (0,1,2))

    def test_pairs_empty_edges_and_equalized_claims(self):
        snap = c.State(np.array([2,2,5,5]), ('x','x ','y','z'), np.zeros(4), np.ones(4))
        stats, cells, raw = c.measure(snap, [{'a','b'},{'b','c'},set(),set()], {(0,1)})
        self.assertEqual(stats['valid'], 5)
        self.assertEqual(stats['both_nonempty'], 1)
        self.assertAlmostEqual(stats['j'], 1/15)
        self.assertAlmostEqual(stats['edge_j'], 1/3)
        self.assertEqual(stats['nonedge_j'], 0)
        self.assertAlmostEqual(stats['same_diversity'], 2/3)
        self.assertAlmostEqual(stats['exact'], 1/6)
        self.assertAlmostEqual(stats['claim_h'], 1.5)
        self.assertEqual(stats['one_each'], .25)
        self.assertEqual(cells['stance'][2,5]['valid'], 4)
        self.assertEqual(cells['side'][1,3]['valid'], 4)
        self.assertEqual(cells['stance_both'][2,5]['valid'], 0)
        self.assertEqual(cells['side_both'][1,1]['valid'], 1)
        self.assertTrue(np.isnan(cells['stance'][5,5]['j']))
        self.assertTrue(np.isnan(c.subset_j(raw, np.array([0,0,1,1],bool))[1]))
        z = c.measure(snap, [set()]*4, set())[0]
        self.assertTrue(np.isnan(z['j']) and np.isnan(z['claim_h']))

    def test_support_excludes_every_network_if_sparse_in_one(self):
        r = {(1,1):dict(pairs=45, valid=40, small_n=10, j=.1),
             (1,2):dict(pairs=100, valid=90, small_n=10, j=.9)}
        s = {(1,1):dict(pairs=45, valid=39, small_n=10, j=.3),
             (1,2):dict(pairs=100, valid=29, small_n=10, j=.55)}
        values, kept, count = c.standard([r,r,r], [r,s,r,r,r,r])
        np.testing.assert_allclose(values, [.1,.3,.1,.1,.1,.1])
        self.assertAlmostEqual(kept,45/145)
        self.assertEqual(count,1)
        np.testing.assert_allclose(c.support_mean([r,r,r], [r,s]), [.1,.3])
        self.assertTrue(np.isnan(c.standard([r], [s], same=False)[0][0]))

    def test_classes(self):
        args = dict(d_variance=-1,d_stance_h=-.5,min_nonempty=.7,stance_coverage=.6,
                    end_same_diversity=.8,end_claim_h=2)
        for d, dh, expected in [(.02,-1,'concentrate'),(-.02,1,'disperse'),
                                (.001,.01,'diverse'),(.02,1,'uncertain')]:
            self.assertEqual(c.evidence(dict(args,d_j=d,d_stance_j=d,d_claim_h=dh)), expected)
        self.assertEqual(c.evidence(dict(args,d_j=.1,d_stance_j=.1,d_claim_h=-1,stance_coverage=.1)), 'uncertain')

    def test_duplicate_run_fails(self):
        with self.assertRaises(ValueError):
            c.unique_add({'r'}, 'r')

    def test_figures_count_and_values(self):
        import converge_plot as cp
        cases = [dict(version='main',topic=t,model=m,identity=a,seed=s,net=n)
                 for t,m,a,s,n in c.product(cp.TOPICS,cp.MODELS,['A0','A1'],[20261201,20261202],c.NETWORKS)]
        s = pd.DataFrame([case|dict(round=r,j=.07,variance=1.5) for case in cases for r in c.TIMES])
        d = pd.DataFrame([case|dict(start=0,end=60,d_j=.01,d_stance_j=-.02,d_variance=-1.2)
                          for case in cases])
        dots = ET.fromstring(cp.pairs(d)).findall('.//{*}circle')
        self.assertEqual(len(dots),72*3)
        self.assertEqual(sum(float(dot.attrib['data-value'])==-.02 for dot in dots),72)
        paths = ET.fromstring(cp.traces(s)).findall('.//{*}polyline')
        self.assertEqual(len(paths),36)
        self.assertEqual(paths[0].attrib['data-values'],'1.5 1.5 1.5 1.5')

    def test_aggregate_replay(self):
        a = c.State(np.full(12,2), ('a',)*12, np.zeros(12), np.zeros(12))
        b = c.State(np.full(12,2), ('a',)*6+('b',)*6, np.zeros(12), np.ones(12))
        records = c.records()
        for net in ('B0','B1','B2'):
            snapshots = {0:a,10:a,30:a,60:b if net=='B1' else a}
            c.collect(records,dict(model='M',topic='T',seed=1,identity='A0',net=net),
                      snapshots,set(),lambda topic,t,strict:{t:1})
        snap, detail, track = [pd.DataFrame(records[k]) for k in ('snapshots','strata','tracking')]
        self.assertEqual(len(snap),24)
        changes, contrasts = c.aggregate(snap,detail,track)
        self.assertEqual(len(changes),24)
        self.assertEqual(len(contrasts),24)
        z = contrasts.query("contrast=='B2-B1' and end==60 and start==0")
        self.assertEqual(len(z),2)
        for key in ['d_j','d_stance_j','d_same_j','d_length_j','d_stable_j','d_exact']:
            np.testing.assert_allclose(z[key], 36/66)
        np.testing.assert_allclose(z.d_variance,0)
        self.assertEqual(changes.query("net=='B1' and end==60").own_exact.mean(), .5)
        self.assertEqual(len(c.alignment({'a':a,'b':b})),1)
        self.assertEqual(c.alignment({'a':a,'b':b})[0]['same_reason'],6)
        np.testing.assert_allclose(z.d_support_j, z.d_stance_j)
        np.testing.assert_allclose(z.d_stance_both_j, z.d_stance_j)
        np.testing.assert_allclose(z.d_side_both_j, z.d_side_j)
        self.assertEqual(len(c.summary(contrasts)),24)


if __name__ == '__main__':
    unittest.main()
