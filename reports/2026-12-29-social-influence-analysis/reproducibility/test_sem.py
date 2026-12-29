import unittest
import sem


class TestReason(unittest.TestCase):
    def test_weights(self):
        from sem_sample import summary
        df = sem.pd.DataFrame(dict(run=['a','b','b'], actual=[1,0,0], fake=[0,.5,0]))
        r = summary(df)
        self.assertEqual((r['runs'], r['positive'], r['negative']), (2, 1, 1))
        self.assertEqual(r['delta'], .375)
        self.assertAlmostEqual(r['pooled_delta'], 1/6)

    def test_legacy(self):
        from sem_sample import replace
        self.assertTrue(replace({'before': 1, 'after': 2, 'new_argument': 2}))
        self.assertFalse(replace({'before': 2, 'after': 2, 'new_argument': 1, 'paraphrased': 1}))

    def test_figure(self):
        import sem_plot
        self.assertEqual(sem_plot.render(), (sem.ROOT/'figures/fig6.svg').read_text(encoding='utf8'))

    def test_leaks(self):
        from sem_sample import check_bundle
        pool = {('u', 2): (1, None, None), ('v', 3): (7, None, None)}
        check_bundle([('u', 2), ('v', 3)], [1, 7], pool, 4, 'w')
        for event, receiver, missing in [(3, 'w', {}), (4, 'v', {}), (4, 'w', {('u', 2): 1})]:
            eligible = {k:v for k,v in pool.items() if k not in missing}
            with self.assertRaises(ValueError):
                check_bundle([('u', 2), ('v', 3)], [1, 7], eligible, event, receiver)

    def test_both_sides_exclude_history(self):
        from sem_sample import score
        self.assertEqual(score({'x'}, {'x'}, [{'x'}, set()], {'x'}), (0, 0))
        self.assertEqual(score({'x'}, {'x'}, [{'x'}, set()], set()), (1, .5))
        self.assertEqual(score(set(), {'x'}, [{'x'}], set()), (0, 0))
        self.assertIsNone(score({'x'}, {'x'}, [], set()))

    def test_overlap_and_replacement(self):
        r = sem.measure(({'k'}, {'x'}, set()), ({'k'}, {'y'}, {'y'}), [{'y'}, {'y'}],
                        {'k'}, {'y'}, 7, 1)
        self.assertEqual((r['reverse_flat'], r['reverse_swap'], r['new'], r['hit'],
                          r['multislot'], r['with_keep'], r['clean']), (1, 1, 1, 1, 1, 1, 0))
        self.assertEqual(r['co_seen_written'], 0)
        self.assertEqual(r['limit_up'], 1)
        self.assertEqual(r['G_hit'], 7)

    def test_mid_empty(self):
        none = (set(), set(), set())
        r = sem.measure(none, none, [], set(), set(), -3, 0)
        self.assertEqual((r['ref'], r['reverse_flat'], r['limit_flat'], r['E']), (0, 0, 1, 3))

    def test_cross(self):
        self.assertEqual(sem.move(6, 3), 'cross_in')
        self.assertEqual(sem.ac(4, 5, [2, 7]), (True, False))
        self.assertEqual(sem.ac(2, 3, [4, 7]), (False, True))
        self.assertEqual(sem.ac(2, 3, []), (False, False))
        self.assertEqual(sem.ac(2, 3, [5, 5]), (True, True))
