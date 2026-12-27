"""Checks with artificial counts, not experimental records."""
import unittest
import numpy as np

import group_analysis as g


class GroupTest(unittest.TestCase):
    def test_composition_adjustment(self):
        t = g.pd.DataFrame(dict(group=['Blue','Green'], **{
            f'n{i}':[250 if i==1 else 0, 250 if i==7 else 0] for i in range(1, 8)},
            **{k:[1,1] for k in g.META+['sweep']}))
        r = g.pd.DataFrame(dict(same_edge_equal=[1],other_edge_equal=[0],
                               same_edge_abs=[0],other_edge_abs=[6],
                               **{k:[1] for k in g.META+['sweep']}))
        out = g.adjust(r,t)
        self.assertEqual(out.local_equal[0],1)
        self.assertEqual(out.local_adjusted[0],0)
        self.assertEqual(out.local_abs[0],6)

    def test_serial_replay(self):
        src = g.pd.DataFrame(dict(ordinal=[0,1,2,3], agent_id=['a','a','a','b'],
                                  before=[1,2,5,7], after=[2,5,6,7]))
        x = g.replay(src, {'a':0,'b':1}, [1,7], 2)
        np.testing.assert_equal(x, [[1,7],[5,7],[6,7]])
        src.loc[1, 'before'] = 3
        with self.assertRaises(ValueError):
            g.replay(src, {'a':0,'b':1}, [1,7], 2)

    def test_slot_count(self):
        feed = g.pd.DataFrame(dict(ordinal=[0,0,2], receiver_agent_id=['b','b','c'],
                                   source_agent_id=['a','a','b']))
        d = g.contacts(feed, {'a':0,'b':1,'c':2}, np.array([1,1,-1]), 1,
                       np.array([[0,1],[1,2]]))
        np.testing.assert_equal(d['same_slots'], [0,2])
        np.testing.assert_equal(d['other_slots'], [0,1])

    def test_null_preserves_each_initial_bin(self):
        initial = np.array([1, 1, 1, 1, 7, 7])
        masks = g.relabel(initial, 21, 29)
        np.testing.assert_equal(masks, g.relabel(initial, 21, 29))
        self.assertEqual(masks.shape, (29, 6))
        for i in [1, 7]:
            np.testing.assert_equal(masks[:, initial == i].sum(1), 0)
        with self.assertRaises(ValueError):
            g.relabel(initial[:-1], 21, 29)

    def test_groups_exchangeable(self):
        x = np.array([[1, 7, 1, 7], [1, 3, 5, 7], [4, 4, 4, 4]])
        mask = np.array([1, 1, -1, -1])
        null = np.array([[1, -1, 1, -1], [-1, 1, -1, 1]])
        d, t = g.decompose(x, mask, null)
        for col in ['within', 'between', 'gap', 'ratio', 'tv']:
            np.testing.assert_allclose(d[col], g.decompose(x, -mask, null)[0][col])
        np.testing.assert_allclose(d['gap'], [0, 4, 0])
        np.testing.assert_allclose(d['between'], [0, 4, 0])
        np.testing.assert_allclose(d['within'], [9, 1, 0])
        np.testing.assert_allclose(d['tv'], [0, 1, 0])
        np.testing.assert_allclose(d['ratio'], [0, .8, np.nan])
        np.testing.assert_allclose(d['gap_null_mean'], [6, 2, 0])
        np.testing.assert_allclose(t['Blue']['neutral'], [0, 0, 1])
        np.testing.assert_allclose(t['Blue']['entropy'], [np.log(2), np.log(2), 0])

    def test_network_and_slots_different_denominators(self):
        x = np.array([[1, 1, 7, 7], [1, 3, 5, 7]])
        mask = np.array([1, 1, -1, -1])
        edges = np.array([[0,1],[1,2],[2,3]])
        d = g.edge_stats(x, mask, edges)
        np.testing.assert_allclose(d['same_edge_equal'], [1,0])
        np.testing.assert_allclose(d['other_edge_abs'], [6,2])
        np.testing.assert_allclose(d['excess'], [1/3,0])
        np.testing.assert_allclose(g.overlap(np.stack([mask, -mask]), [[0,1],[2,3]]), [1,1])
        np.testing.assert_allclose(g.overlap(mask[None,:], [[0,2],[1,3]]), [0])

    def test_paired_contrasts(self):
        d = g.contrasts({'A0-B1': 5, 'A1-B1': 7, 'A0-B2': 2, 'A1-B2': 1, 'A0-B0': 3, 'A1-B0': 4})
        self.assertEqual(d['A1-A0:B1'], 2)
        self.assertEqual(d['B2-B1:A1'], -6)
        self.assertEqual(d['A1-A0:B2-B1'], -3)


if __name__ == '__main__':
    unittest.main()
