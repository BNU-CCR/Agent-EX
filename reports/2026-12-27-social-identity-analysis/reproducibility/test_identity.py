import unittest
from text_link import marked

class Labels(unittest.TestCase):
    def test_labels(self):
        self.assertEqual([marked(x) for x in ['Blue Group','绿组','greenhouse','政策','蓝色小组']], [True,True,False,False,True])
