import unittest, math
import pandas as pd
import numpy as np
import exposure as a

class ATests(unittest.TestCase):
    def test_origin(self):
        self.assertEqual(a.classify(4,[3,4,5]),'T')
        self.assertEqual(a.classify(6,[3,4]),'neutral_in')
        self.assertEqual(a.classify(6,[5]),'M')
        self.assertEqual(a.classify(2,[5]),'O')
        self.assertEqual(a.classify(2,[]),'empty')

    def test_structure(self):
        z=a.feasible()
        for x,b in z.groupby('x'):
            self.assertFalse(set(b[b.kind=='M'].distance)&set(b[b.kind=='O'].distance))
            if x in (3,4,5):
                self.assertFalse((b.kind=='M').any())
        self.assertFalse((z[z.kind=='T'].slots<2).any())

    def test_weights(self):
        v=pd.DataFrame({'x':[2,2,2,2,6],'kind':list('OTTTT'),'y':[1,3,2,4,5]})
        d=a.match(v,['x'],'TO')
        np.testing.assert_allclose(d.w,[1,1/3,1/3,1/3,0])
        self.assertAlmostEqual((d.w*(d.x==2)).sum(),2)
        self.assertTrue((a.match(v,['x'],'TOM').w==0).all())
        np.testing.assert_allclose(d.w,a.match(v.assign(y=7),['x'],'TO').w)

    def test_mix(self):
        p=a.decompose(.3,.8,.2,.9)
        np.testing.assert_allclose(p,[.085,-.025])
        self.assertTrue(all(math.isnan(i) for i in a.decompose(0,np.nan,.1,.9)))

    def test_poster(self):
        self.assertEqual(a.signature([('a',2),('a',6),('b',6)]),(True,21))
        self.assertEqual(a.signature([('a',2),('b',6)]),(False,11))
