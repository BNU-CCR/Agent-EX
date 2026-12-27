import unittest
import numpy as np
import pandas as pd
import flow as f

class TestFlow(unittest.TestCase):
    def test_non_linear(self):
        a=np.array([3,3,5,4])
        x=np.array([3,3,5]); y=np.array([5,4,1])
        v=f.delta(x,y,a)
        self.assertEqual(list(v.gap),[0,.25,-.5])
        self.assertAlmostEqual(v.dv.sum(),np.var([5,4,1,4])-np.var(a))
        self.assertAlmostEqual(v.dend.sum(),.25)

    def test_opposing(self):
        self.assertEqual(list(f.kind(np.array([2,5,2,5,4,3,3,3]),np.array([1,4,6,5,3,0,2,1]),np.array([1,7,6,5,5,0,3,5]))),
          ['stronger','neutral_in','opposite','same','two_sides','empty','same_side_mix','two_sides'])

    def test_degree(self):
        a=np.array([[1,1,2,2],[1,2,2,2]])
        ed=np.array([[0,1],[1,2],[2,3]])
        self.assertTrue(np.allclose(f.degree_null(a,ed),[1/3,2/3]))

    def test_counts(self):
        z=f.metrics(np.array([[1,0,2,0,1],[0,0,4,0,0]]))
        self.assertAlmostEqual(z['ext'][0],.5)
        self.assertAlmostEqual(z['gap'][1],0)
        self.assertEqual(z['var'][0],.5)
        self.assertEqual(z['entropy'][1],0)

    def test_shared(self):
        self.assertAlmostEqual(f.jaccard([{2,3},{3,4},set()],np.array([[0,1],[1,2]]))[0],1/6)
