import unittest
import pandas as pd
from rollup import audit, stats, ratios, measures

class Checks(unittest.TestCase):
    def test_model_overlap(self):
        from rollup import common_mass
        self.assertEqual(common_mass([4,9,2,7]),2)
        self.assertEqual(common_mass([8,1,3]),0)
    def test_audit(self):
        a=pd.DataFrame(dict(id=[1],n=[4]))
        self.assertEqual(audit(a,a,['id'],['n']),0)
        with self.assertRaises(ValueError): audit(a,a.assign(n=5),['id'],['n'])
        with self.assertRaises(ValueError): audit(a,a.assign(id=2),['id'],['n'])

    def test_missing(self):
        a=pd.DataFrame(dict(n=[1],moves=[0],g=[0],e=[0],steps=[0]))
        b=stats(a)
        self.assertTrue(pd.isna(b.c_move.iloc[0]))
        self.assertEqual(b.D.iloc[0],0)
        self.assertTrue(pd.isna(ratios(b.G,b.D).iloc[0]))

    def test_union(self):
        a=pd.DataFrame(dict(stance=['opposite','two_sides','empty'],path=['in','from_mid','stay'],
                            target=['near','hit','empty'],x=[2,4,2]))
        z=measures(a)
        self.assertEqual(z['ABC'].sum(),1)
        self.assertEqual(z['A'].sum(),2)
        self.assertEqual(z['neither'].sum(),1)
