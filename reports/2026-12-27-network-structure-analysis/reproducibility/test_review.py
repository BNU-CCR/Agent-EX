import unittest
import numpy as np
import pandas as pd
import review as a

class Checks(unittest.TestCase):
    def test_bridge(self):
        c,d=a.bridge(8,5,-.2,-.25)
        self.assertAlmostEqual(c+d,.35)
        self.assertLess(d,0)

    def test_bounds(self):
        x=pd.Series([1.,0.,-1.,1.,1.])
        z=a.stats(x)
        self.assertEqual(z['up'],3)
        self.assertEqual(z['down'],1)
        self.assertEqual(z['median'],1.)
        self.assertEqual(z['minimum'],-1)

    def test_pairs(self):
        keys=dict(model='Q',topic_key='g',A=1,horizon=60,matched_seed=1,common=1)
        d=pd.DataFrame([dict(keys,network='B1',val=1),dict(keys,network='B2',val=2)])
        self.assertEqual(a.pair(d,['val']).val.item(),1)
        with self.assertRaises(AssertionError):
            a.pair(d.iloc[1:],['val'])
