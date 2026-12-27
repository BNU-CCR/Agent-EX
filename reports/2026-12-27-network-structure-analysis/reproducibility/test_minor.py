"""Small examples independent of controlled data."""
import unittest

import numpy as np
import pandas as pd

import minor as m


class TestMinor(unittest.TestCase):
    def test_tie(self):
        r = m.rounds(np.array([[1,2,4,5,7],[5,2,4,6,7],[1,2,4,5,7]]))
        self.assertEqual(r.minor_side.tolist(), [0,-1,0])
        self.assertTrue(np.isnan(r.minority[0]))
        self.assertEqual(r.minority[1], .2)
        self.assertEqual(r.low_return[2], 1)
        self.assertEqual(r.high_in[1], 1)

    def test_leaveout_public_and_pre(self):
        a = np.array([0,1,0,2])
        start = np.array([1,5,4])
        y = np.array([4,1,5,2])
        adj = ~np.eye(3,dtype=bool)
        private = m.local(a,start,y,np.ones(4,bool),adj)
        public = m.local(a,start,y,np.array([0,1,1,1],bool),adj)
        np.testing.assert_array_equal(private, [[0,1,1],[0,2,0],[1,1,0],[1,0,1]])
        np.testing.assert_array_equal(public[1],[1,1,0])

    def test_majority(self):
        votes=np.array([[2,1,1],[2,2,0],[0,0,0],[1,0,3]])
        side=np.full(4,-1)
        np.testing.assert_array_equal(m.classify(votes,side,'strict',1),[3,3,4,1])
        np.testing.assert_array_equal(m.classify(votes,side,'relative',1),[0,3,4,1])
        np.testing.assert_array_equal(m.classify(votes,side,'relative',5),[4]*4)

    def test_authors(self):
        raw, balanced=m.feed_votes(2,np.array([0,0,0,1]),np.array([1,1,2,2]),np.array([7,5,1,4]))
        np.testing.assert_array_equal(raw,[[1,0,2],[0,1,0]])
        np.testing.assert_allclose(balanced,[[1,0,1],[0,1,0]])

    def test_censor(self):
        a=np.array([0,1,0,0,1,0])
        x=np.array([1,2,3,4,2,1])
        y=np.array([3,2,4,1,2,1])
        r=m.follow(a,x,y)
        np.testing.assert_array_equal(r['next_n'],[1,1,1,1,0,0])
        self.assertEqual(r['next_same'][0],0)
        self.assertEqual(r['next_same'][2],1)
        self.assertEqual(r['continuous_3_n'].sum(),1)
        self.assertEqual(r['continuous_3_same'].sum(),0)
        self.assertEqual(r['risk_1'][2],0)
        self.assertEqual(r['exit_1'][0],1)

    def test_overlap(self):
        labels=np.array([0,1,1,0,0])
        keys=pd.DataFrame(dict(x=[1,1,1,2,2]))
        d=m.balance(labels,keys,dict(z=np.array([1,1,0,0,1])))
        self.assertEqual(d['matched'],1)
        self.assertAlmostEqual(d['diff_z'],.5)

    def test_flows(self):
        a=np.array([0,2,0,1,0,2])
        x=np.array([1,4,4,6,1,5])
        y=np.array([4,5,1,7,5,4])
        init=np.array([1,6,4])
        g,d=m.flows(init,a,x,y)
        np.testing.assert_array_equal(g,[0,-1,-1,-1,-1,-1])
        self.assertEqual(d['low_return'],1)
        self.assertEqual(d['cross'],1)
        self.assertEqual(d['high_from_mid'],1)
        self.assertEqual(d['low_continuous'],0)

    def test_graph(self):
        adj,blocks=m.graph(4,((0,1),(1,2),(2,3),(0,3)))
        self.assertEqual(adj.sum(),8)
        self.assertFalse(np.diag(blocks).any())

    def test_aggregate(self):
        stats=m.aggregate(np.array([0,0,1]),{'n':np.ones(3,int),'now_global':np.array([0,1,1]),'now_local':np.array([1,0,0])})
        self.assertEqual(stats[0]['n'],2)
        self.assertEqual(stats[1]['now_local'],1)
        self.assertEqual(stats[-1]['n'],0)
        self.assertTrue(np.isnan(stats[3]['now_local']))

    def test_spells(self):
        snaps=np.array([[1,2,4,5,7],[1,5,4,6,7],[1,5,4,6,7],[1,2,4,5,7]])
        r=m.spells(snaps)
        self.assertEqual(r['episodes'],1)
        self.assertEqual(r['side_exits'],0)
        self.assertEqual(r['relabels'],1)
        self.assertEqual(r['person_rounds'],2)

    def test_pairs(self):
        import minor_summary as ms
        z=pd.DataFrame([dict(model='Qwen',topic_key='retirement',matched_seed=20261201,horizon=60,
                             cell_id='SIS-A0-B'+str(i),n=i) for i in [2,1]])
        p=ms.pair(z)
        self.assertEqual(p.n.iloc[0],1)
        self.assertEqual(p.identity.iloc[0],'A0')
        with self.assertRaises(ValueError):
            ms.pair(z.iloc[:1])

    def test_future_only(self):
        import minor_check as mc
        a=np.array([0,1,0,0,1,0])
        x=np.array([1,2,3,4,2,1])
        y=np.array([3,2,4,1,2,1])
        z=mc.future(a,x,y)
        # A neutral-to-low entry is not a low-side survivor.
        np.testing.assert_array_equal(z['future_n'],[1,1,0,0,0,0])
        np.testing.assert_array_equal(z['future_same'],[0,1,0,0,0,0])

    def test_null(self):
        import minor_check as mc
        # 2 others on side out of 3; degree 2, strict majority requires both.
        self.assertAlmostEqual(mc.expected(4,2,3),1/3)
