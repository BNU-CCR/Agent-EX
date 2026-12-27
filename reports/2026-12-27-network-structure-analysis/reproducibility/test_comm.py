"""Tiny exhaustive checks independent of the protected data."""
import itertools
import unittest
import numpy as np
import comm_analysis as ca


class TestComm(unittest.TestCase):
    def setUp(self):
        self.grp = np.array([0, 0, 1, 1, 1])
        self.strata = np.array([0, 1, 0, 1, 0])
        self.x = np.array([[1, 2, 5, 6, 7], [4]*5])

    def test_exact(self):
        obs = ca.components(self.x, self.grp, self.strata)
        np.testing.assert_allclose(obs['within'], [.5, 0])
        self.assertTrue(np.isnan(obs['ratio'][1]))
        for name, s in [('between_null', np.zeros(5)), ('between_cond', self.strata)]:
            vals = []
            for ix in itertools.permutations(range(5)):
                if np.array_equal(s[list(ix)], s):
                    y = self.x[0, list(ix)]
                    vals.append(np.mean([(y[self.grp == i].mean()-y.mean())**2 for i in self.grp]))
            self.assertAlmostEqual(obs[name][0], np.mean(vals))

    def test_v2(self):
        a = np.array([0, 1, 2, 2, 2])
        v, cond = ca.v2(a[None, :], a, self.strata)
        self.assertAlmostEqual(v.item(), 1)
        self.assertTrue(0 < cond.item() < 1)
        self.assertAlmostEqual(ca.v2(a[None, :], a, np.arange(5))[1].item(), 1)

    def test_distribution(self):
        d = ca.distribution(self.x, self.grp)
        np.testing.assert_allclose(d['pair_tv'], [1., 0.])
        np.testing.assert_allclose(d['pair_gap'], [4.5, 0.])
        np.testing.assert_allclose(d['modal'], [.4, 1])
        np.testing.assert_allclose(d['neutral_mass'], [0, 1])

    def test_cross(self):
        d = ca.crossing([0, 1, 6], [0, 0, 1], [1, 2, 3], self.grp, 2)
        np.testing.assert_array_equal(d['cross_slots'], [0, 1, 1])
        np.testing.assert_allclose(d['cross_share'], [np.nan, .5, 1.])

    def test_local(self):
        d = ca.local(self.x, np.array([[0, 1], [1, 2], [2, 3], [3, 4]]))
        np.testing.assert_allclose(d['same'], [0, 1])
        np.testing.assert_allclose(d['distance'], [1.5, 0])

    def test_perm(self):
        p = ca.permutations(self.x, self.grp, 1, 1000)
        self.assertAlmostEqual(p['perm_mean'][0], self.x[0].var()/4, delta=.12)
        self.assertEqual(p['perm_q95'][1], 0)

    def test_edge_conditional(self):
        edges = np.array([[0, 2], [1, 2], [2, 3], [3, 4]])
        mask = np.array([1, -1, -1, 1, 1])
        observed = ca.identity_edge_expected(self.strata, edges, mask)
        same = []
        for ix in itertools.permutations(range(5)):
            if np.array_equal(self.strata[list(ix)], self.strata):
                u, v = edges.T
                y = mask[list(ix)]
                same.append(y[u] == y[v])
        np.testing.assert_allclose(observed, np.mean(same, axis=0))

    def test_stable(self):
        x = np.tile([6, 5, 3, 3, 3], (14, 1))
        x[12, 0] = 3
        d = ca.distribution(x, self.grp)
        self.assertAlmostEqual(d['stable_low11'][-1], .6)
        self.assertAlmostEqual(d['stable_high11'][-1], 0)
        self.assertAlmostEqual(d['stable_high11'][11], .4)
        self.assertAlmostEqual(d['stable11'][12], .6)

    def test_strict_margin(self):
        x = np.tile([5, 4, 3, 4, 4], (14, 1))
        d = ca.margin_check(x, self.grp, .25)
        self.assertAlmostEqual(d['smaller'], .4)
        self.assertEqual(d['both'], 1)
        self.assertEqual(ca.margin_check(x, self.grp, .5)['both'], 0)
        x[12] = 4
        self.assertEqual(ca.margin_check(x, self.grp, 0)['both'], 0)
