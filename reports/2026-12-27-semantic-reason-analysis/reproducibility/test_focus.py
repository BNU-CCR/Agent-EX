import unittest
class Focus(unittest.TestCase):
    def test_buckets(self):
        from focus import score
        self.assertEqual(score({'p':1,'a':-1,'u':0},6),[1,1,1/3])
        self.assertEqual(score({},2),[0,0,None])
