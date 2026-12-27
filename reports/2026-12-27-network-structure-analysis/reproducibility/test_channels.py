import unittest
import numpy as np
from channels import classify,instant
class Channels(unittest.TestCase):
    def test_sign(self):
        tags=classify(np.array([1,2,5,5,4,3,3]),np.array([2,1,5,2,6,4,np.nan]))
        self.assertEqual(list(tags),['milder','stronger','equal','other_side','start_mid','mid','empty'])

    def test_private_before(self):
        ed=np.array([[0,1],[1,2]])
        out=instant(np.array([1,2,3]),ed,[0,1,2],[1,2,3],[5,7,4])
        np.testing.assert_allclose(out,[2,4,7])
