import unittest
import pandas as pd
import numpy as np
import micro as m

class Checks(unittest.TestCase):
    def test_account(self):
        x=np.array([1,3,4])
        y=np.array([3,4,4])
        expected=np.diff([np.var(v) for v in ([1,5],[3,5],[4,5],[4,5])])
        np.testing.assert_allclose(m.account(x,y,[1,5]),expected,atol=1e-12)
    def test_paired_slot(self):
        u=pd.DataFrame(dict(x=[1,1,2],profile=[2,3,3],target=[2,3,3],pure=[1]*3,dissent=[1]*3,
                            source=['in']*3,act=[1]*3,initial_only=[1,1,0],toward=[1,0,1],move=[1,0,1]))
        v=u.copy()
        v.loc[0,'toward']=0
        v.loc[1,'x']=2
        a=m.twins(u,v,'in',True)
        assert a['retained']==1 and a['toward_delta']==-1
    def test_right_censor(self):
        a=m.survival(np.array([1,2,2,3]),np.array([1,0,1,0]),3)
        np.testing.assert_allclose(a,[.75,.50,.50])
    def test_distance(self):
        z=m.effects(np.array([2,5,3,2]),np.array([5,4,4,3]),np.array([3,3,3,3]))
        assert z.toward.tolist()==[0,1,0,1]
        assert z.away.tolist()==[1,0,1,0]
        assert z.hit.sum()==1
    def test_symmetry(self):
        u=pd.DataFrame({'x':[1,1,2],'move':[0,1,1]})
        v=pd.DataFrame({'x':[1,3,3],'move':[0,1,0]})
        z=m.split(u,v,['x'])
        self.assertAlmostEqual(z['response'],-.25)
        self.assertAlmostEqual(z['composition'],-1/12)
        self.assertAlmostEqual(z['residual'],0)
        self.assertAlmostEqual(z['standardized_delta'],-.5)
    def test_absent_support(self):
        z=m.split(pd.DataFrame({'x':[1],'move':[0]}),pd.DataFrame({'x':[2],'move':[1]}),['x'])
        self.assertTrue(np.isnan(z['standardized_delta']))
        self.assertEqual(z['residual'],1)
    def test_four(self):
        def frame(n,s):
            return pd.DataFrame({'x':[1]*4,'source':['in','in','out','out'],'move':[n,n,s,s],'toward':[n,n,s,s]})
        z=m.four(frame(1,0),frame(0,1),['x'],'toward')
        self.assertEqual(z['did'],-2)
        self.assertEqual(z['kept0_in'],2)
