import unittest
class Sensitivity(unittest.TestCase):
    def test_hist(self):
        from sensitivity import excess
        self.assertEqual(excess({'a','b'},{'a'},[{'a'},{'b'}],{'a'}),(0,.5))
        self.assertIsNone(excess({'a'},{'a'},[],set()))
    def test_coverage(self):
        from sensitivity import cut
        self.assertEqual(cut('不代表能够创造新岗位','genai-net-job-loss'),set())
        self.assertIn('create',cut('未来会创造新岗位','genai-net-job-loss'))
