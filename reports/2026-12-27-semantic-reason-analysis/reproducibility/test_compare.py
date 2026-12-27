import unittest
class Logic(unittest.TestCase):
    def test_prior(self):
        from compare import side
        self.assertEqual(side(1,2),'opposite')
        self.assertEqual(side(-1,4),'mid')
    def test_juxtapose(self):
        from compare import bridge
        self.assertFalse(bridge('甲和乙',0,2))
        self.assertTrue(bridge('甲但更要乙',0,4))
    def test_lock(self):
        from compare import treatment
        self.assertEqual(treatment(None),'undetected')
        self.assertEqual(treatment(dict(use='rebut',conditional=True)),'rebut')
    def test_no_return(self):
        from human import check
        self.assertRaises(ValueError,check,[],{'01'})
