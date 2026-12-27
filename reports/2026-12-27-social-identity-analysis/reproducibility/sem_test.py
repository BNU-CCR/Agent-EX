"""Independent public checks + synthetic edge cases, no private text."""
import csv
from pathlib import Path
import unittest
import sem_identity as sem


def load(name):
    with (Path(__file__).parents[1] / 'tables' / f'sem_{name}.csv').open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


class Identity(unittest.TestCase):
    def test_ties_are_not_two_cases(self):
        self.assertEqual(sem.category(['same', 'other', 'other']), 'both')
        self.assertEqual(sem.category(['other', 'other']), 'other')
        self.assertEqual(sem.category(['same', 'same']), 'same')
        self.assertEqual(sem.category(['same', None]), 'unknown')
        self.assertEqual(sem.category([]), 'unknown')

    def test_missing(self):
        self.assertEqual(sem.ratio(0, 0), 'NA')
        self.assertEqual(sem.ratio(0, 2), 0)

    def test_explicit_labels(self):
        self.assertTrue(sem.label('Blue'))
        self.assertTrue(sem.label('绿组'))
        self.assertFalse(sem.label('绿色食品'))


class Aggregate(unittest.TestCase):
    def test_matched_directions(self):
        pairs = load('pairs')
        total = pairs[0]
        self.assertEqual(int(total['pairs']),36)
        self.assertEqual(int(total['more'])+int(total['less'])+int(total['equal']),36)
        for level in {v['level'] for v in pairs}:
            for key in ('more','less','equal','run_authors','run_posts','delta_same_slots'):
                self.assertEqual(sum(int(x[key]) for x in pairs if x['level']==level),int(total[key]))
        change,stay = [x for x in load('composition') if x['level']=='role']
        self.assertEqual(int(total['delta_same_slots']),int(change['slots_same'])-int(stay['slots_same']))
        self.assertLessEqual(int(total['run_posts']),178)
        self.assertLessEqual(int(total['run_authors']),132)

    def test_split(self):
        rows = load('composition')
        total = next(x for x in rows if x['level'] == 'all')
        for key, n in dict(cards=72, slots=178, strict_cards=25, claims=39,
                           direct=23, multi_author=5, multi_slot=11).items():
            self.assertEqual(int(total[key]), n)
        for x in rows:
            n = int(x['claims'])
            self.assertEqual(sum(int(x[k]) for k in ('same','other','both','unknown')), n)
            self.assertEqual(x['same_fraction'] == 'NA', not n)
            if n:
                self.assertAlmostEqual(float(x['same_fraction']), int(x['same'])/n, places=6)
        for level in {x['level'] for x in rows}:
            for key in ('cards','slots','strict_cards','claims','same','other','both','unknown'):
                self.assertEqual(sum(int(x[key]) for x in rows if x['level']==level), int(total[key]))

    def test_reasons(self):
        rows = [x for x in load('reasons') if x['identity']=='all']
        self.assertEqual(sum(int(x['cards']) for x in rows), 72)
        self.assertEqual(sum(int(x['retained']) for x in rows if x['role']=='stay'),17)
        self.assertEqual(sum(int(x['C2_strict']) for x in rows),2)
        self.assertEqual(sum(int(x['C4_joint']) for x in rows),8)
        self.assertEqual(sum(int(x['C5_joint']) for x in rows),36)

    def test_chains(self):
        rows = load('onward')
        for k, n in dict(chains=7, claims=13, explicit_new=2, new_chains=1,
                         absent=8, already_present=2, related_not_uptake=1).items():
            self.assertEqual(sum(int(x[k]) for x in rows),n)


if __name__ == '__main__':
    unittest.main()
