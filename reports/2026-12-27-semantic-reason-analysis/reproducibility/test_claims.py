import unittest
from pathlib import Path
class Units(unittest.TestCase):
    def test_defined(self):
        self.assertTrue(Path(__file__).with_name('claims.py').is_file())
    def test_direction(self):
        from claims import extract
        q='genai-net-job-loss'
        a=extract(q,'人工智能也会带来新的就业机会。')
        b=extract(q,'技术会创造新岗位。')
        self.assertIn('create',a.keys()&b.keys())
        self.assertNotIn('create',extract(q,'技术不会创造新岗位。'))
        self.assertNotIn('create',extract(q,'岗位。创造机遇。'))
        self.assertNotIn('create',extract(q,'是否创造新岗位仍难以确定。'))
        self.assertEqual(a['create']['direction'],-1)
    def test_units(self):
        from claims import extract
        a=extract('gm-market-support','消费者有选择权，消费者有选择权。')
        self.assertEqual(len(a),1)
        self.assertFalse(extract('retirement','退休年龄，退休年龄。'))
        self.assertTrue(extract('retirement','有利于缓解养老金压力。'))
