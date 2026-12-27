import unittest
class Alignment(unittest.TestCase):
    def test_bound(self):
        from alignment import positions
        self.assertEqual(positions('abab','ab'),[0,2])
        self.assertRaises(ValueError,positions,'ab','cd')
    def test_ambiguous(self):
        from alignment import anchor
        self.assertEqual(anchor('甲帮助就业，乙减少岗位','乙减少岗位','甲帮助就业'),False)
        self.assertTrue(anchor('甲乙丙丁戊己','甲乙丙丁戊','乙丙丁戊己'))
