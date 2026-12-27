import unittest
from pathlib import Path
class Core(unittest.TestCase):
    def test_exists(self):
        self.assertTrue(Path(__file__).with_name('analysis.py').exists())
    def test_motion(self):
        import analysis as a
        self.assertEqual(a.move(2,7),'cross_out')
        self.assertEqual(a.move(4,7),'from_mid')
        self.assertEqual(a.move(2,6),'cross_equal')
        self.assertEqual(a.major([2,2,5],2,5),'already')
        self.assertEqual(a.major([2,5],2,5),'none')
    def test_multisource(self):
        import analysis as a
        self.assertEqual(a.candidates({'one'},[{'one','two'},{'two'}]),{'two':[0,1]})
        self.assertEqual(a.candidates({'one'},[{'one'}]),{})
        self.assertIsNone(a.div(0,0))
    def test_quality(self):
        import analysis as a
        self.assertIsNone(a.quality([1,1],[1,1])['kappa'])
        self.assertAlmostEqual(a.quality([1,1,0],[0,1,0])['positive'],2/3)
    def test_prior(self):
        import analysis as a
        self.assertEqual(a.motion_count({'a':{'direction':-1},'b':{'direction':0}},2),[1,0,1,2])
