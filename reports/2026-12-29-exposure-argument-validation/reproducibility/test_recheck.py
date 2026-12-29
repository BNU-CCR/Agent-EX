import unittest
from recheck import direct
class Recount(unittest.TestCase):
    def test_opportunities(self):
        # order: n, moved, moderated
        self.assertEqual(direct({'O':[4,4,2],'T':[2,1,1]},'TO'),{'O':[2,2,1],'T':[2,1,1]})
        self.assertFalse(direct({'T':[2,1,1]},'TO'))
