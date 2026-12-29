import unittest
import xml.etree.ElementTree as ET
from draw import fig4,fig5
class Figure(unittest.TestCase):
    def test_fig4(self):
        s=fig4()
        ET.fromstring(s)
        for x in ['94.09','66.03','100.00','183.83','180.30']:self.assertIn(x,s)
    def test_fig5(self):
        s=fig5()
        ET.fromstring(s)
        for x in ['209','+87.06','−122.97']:self.assertIn(x,s)
