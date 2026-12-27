import unittest
import piao_source as p


class Counts(unittest.TestCase):
    def test_repeat(self):
        rows = [dict(agent_id=u,epoch=i,toward_pro_previous=1,toward_pro_current=y)
                for i,(u,y) in enumerate([('a',2),('a',2),('a',1),('b',0),('c',1)])]
        r = p.stats_for(rows)
        self.assertEqual((r['inc'],r['tie'],r['dec']),(2,2,1))
        self.assertEqual((r['agents'],r['repeats'],r['excess']),(3,1,2))
        self.assertAlmostEqual(r['diff'],.2)
        self.assertAlmostEqual(r['agent_diff'],-1/9)
        self.assertAlmostEqual(r['sem_after'],.3741657386773941)

    def test_author_totals(self):
        self.assertEqual(p.counts([1,0,-1,0]),(1,2,1))
