import unittest
import core as c

class Numeric(unittest.TestCase):
    def test_slot(self):
        p=dict(o=0,u=1,id='test',x=3,t='z')
        ev=[dict(u=1,y=3,a='z',p=True)]
        c.posts([p],2,1,ev,{}, {1})
        for f,t in [([p,p],1),([p],0)]:
            with self.assertRaises(ValueError):
                c.posts(f,2,t,ev,{}, {1})

    def test_targets(self):
        self.assertEqual(c.target(2,3,0,0),'empty')
        self.assertEqual(c.target(2,4,1,3),'over_equal')
        self.assertEqual(c.target(2,5,1,3),'over_far')
        self.assertEqual(c.target(2,5,1,4),'over_near')
        self.assertEqual(c.target(2,2,1,3),'stay')
        self.assertEqual(c.target(4,5,1,4),'depart')
        self.assertEqual(c.target(4,6,1,3),'away')

    def test_paths(self):
        self.assertEqual(c.path(1,5),'cross_in')
        self.assertEqual(c.path(4,4),'stay')
        self.assertEqual(c.path(2,4),'to_mid')
        self.assertEqual(c.path(4,5),'from_mid')
        self.assertEqual(c.path(2,6),'cross_equal')
        self.assertEqual(c.path(2,3),'in')

    def test_exact(self):
        self.assertEqual(c.change(2,4,1998),1996)
        self.assertEqual(c.change(4,2,2000),-1996)
        self.assertEqual(c.change(4,4,1501),0)

    def test_opportunity(self):
        self.assertEqual(c.balance(0,2),0)
        self.assertEqual(c.balance(20,2),2)

    def test_missing_joint(self):
        self.assertIn(('empty','stay','empty'),c.support())
        self.assertNotIn(('same','stay','hit'),c.support())
