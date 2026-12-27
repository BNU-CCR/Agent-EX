import unittest
from pathlib import Path

class Restore(unittest.TestCase):
    def test_reader_exists(self):
        self.assertTrue(Path(__file__).with_name('restore.py').exists())
    def test_order_and_actor(self):
        from restore import check_post
        e=dict(u='A',p=True,y=2,a='ok')
        p=dict(u='A',x=2,t='ok',o=0)
        check_post([e],p,'B')
        for k,v in [('o',1),('u','B'),('t','bad'),('x',1)]:
            with self.assertRaises(ValueError):
                check_post([e],p|{k:v},'B')
    def test_cross_run(self):
        from restore import validate
        with self.assertRaises(ValueError):
            validate(dict(run='one'),dict(run_id='other'))
