import unittest
import numpy as np
import pandas as pd
import compare as c


class Compare(unittest.TestCase):
    def test_signed_is_not_closer(self):
        rows = c.score(np.array([1,-1,0,2]), np.array([2,-2,1,1]),
                       np.array([1.5,-1.2,1,np.nan]), 2)
        self.assertEqual(rows.forward.tolist(), [1,1,0,0])
        self.assertEqual(rows.approach.tolist(), [0,0,1,0])
        self.assertEqual(rows.over.tolist(), [1,1,0,0])
        self.assertEqual(rows.equal_move.tolist(), [1,0,0,0])
        self.assertEqual(rows.signed.tolist(), [1,1,0,-1])

    def test_window_multiple_idle_and_empty(self):
        # Two people, two windows. Person 0 changes twice and returns.
        e = pd.DataFrame(dict(i=[0]*10+[1]*10, y=[2,1]+[1]*8+[4]*10,
                              slots=[1,2]+[0]*18, sums=[5,4]+[0]*18))
        w = c.windows(e, np.array([1,4]))
        self.assertEqual(len(w),4)
        self.assertEqual(w.acts.tolist(), [10,0,0,10])
        self.assertEqual(w.slots.tolist(), [3,0,0,0])
        self.assertEqual(w.target[0], 3)
        self.assertTrue(w.target[1:].isna().all())
        self.assertTrue((w.x==w.y).all())

    def test_equal_author(self):
        f = pd.DataFrame(dict(ordinal=[0,0,0],source_agent_id=[0,0,1],
                              source_stance=[1,3,7]))
        self.assertEqual(c.author(f).iloc[0],4.5)

    def test_exact_background(self):
        e = pd.DataFrame(dict(x=[2,2,2],y=[3,2,1],slots=[1,1,1],
                              sources=[1,1,1],target=[3,1,1],ordinal=[0,1,5000]))
        self.assertEqual(c.expected(e),1.5)

    def test_public(self):
        c.check()

    def test_equal_run_and_pool_differ(self):
        r=pd.DataFrame(dict(g=[10,90],ab_g=[6,27],abc_g=[5,18],
                            shown_move=[2,10],closer=[1,8],exact=[.5,5]))
        q=c.summary(r)
        self.assertAlmostEqual(q['ab_pool'],.33)
        self.assertAlmostEqual(q['ab_equal'],.45)
        self.assertEqual(q['ab_majority'],1)
        self.assertAlmostEqual(q['gap_equal_pp'],27.5)
        self.assertAlmostEqual(q['gap_pool_pp'],350/12)
        self.assertEqual(q['positive_runs'],2)

    def test_intersection(self):
        e=pd.DataFrame(dict(x=[2,2,2,4],y=[3,1,4,3],slots=[1,0,2,2],sums=[6,0,8,8],
                            sources=[1,0,2,2],ordinal=range(4),dv=[-.2,.1,-.3,-.1],
                            stance=['opposite','empty','two_sides','two_sides']))
        e['target']=e.sums/e.slots
        r=c.metrics(e)
        self.assertEqual((r['ab'],r['abc'],r['closer'],r['shown_move']),(1,1,2,3))
        self.assertAlmostEqual(r['abc_g'],.2)
        self.assertAlmostEqual(r['g'],.6)
        self.assertAlmostEqual(r['d'],.5)

    def test_prefix_changes(self):
        e=pd.DataFrame(dict(ordinal=[0],agent_id=['a'],x=[1],y=[3],published=[True]))
        f=pd.DataFrame(dict(ordinal=[0],display_slot=[0],source_stance=[5]))
        self.assertNotEqual(c.signature(e,f),c.signature(e,f.assign(display_slot=1)))
        self.assertNotEqual(c.signature(e,f),c.signature(e.assign(x=2),f))
