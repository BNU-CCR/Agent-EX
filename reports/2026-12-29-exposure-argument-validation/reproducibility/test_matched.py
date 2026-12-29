import unittest
import pandas as pd
import numpy as np
from matched import rates, subset, pool
class Checks(unittest.TestCase):
    def test_missing(self):
        d=pd.DataFrame(dict(n=[5,0,4],move=[0,0,2],G=[1,0,2],G_in=[1,0,1],D=[0,0,1],step=[0,0,3],**{'in':[0,0,1]}))
        t=rates(d)
        self.assertTrue(np.isnan(t.in_cond[0]) and np.isnan(t.in_k[1]))
        self.assertEqual(t.in_cond[2]*t.move_k[2],t.in_k[2])
    def test_window(self):
        d=pd.DataFrame(dict(x=[2,6,2,1,4],kind=list('TOTMT'),slots=[2,1,3,2,3],mid=[0,0,1,0,0]))
        self.assertEqual(subset(d,'26','TO','no4').index.tolist(),[0])
    def test_cells(self):
        d=pd.DataFrame(dict(side=[1,1,2,2,2],kind=list('TOMTO')))
        u=pool(d,['side'],'TOM')
        self.assertEqual(u.w.sum(),3)
        self.assertEqual(u.cell.sum(),5)
