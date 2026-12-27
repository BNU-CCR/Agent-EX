import unittest
class P(unittest.TestCase):
    def test_support(self):
        from population import measures
        x=measures(3,5,{'a':-1},{'b':1})
        self.assertEqual((x['prior_delta'],x['post_delta'],x['swap']),(-1,1,1))
        x=measures(4,5,{},{'b':1})
        self.assertNotIn('prior_delta',x)
        self.assertEqual(x['post_up'],1)
