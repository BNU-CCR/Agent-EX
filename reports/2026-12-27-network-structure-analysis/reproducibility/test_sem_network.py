"""Offline tests, including published margins. No controlled arguments required."""
import csv
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))


def read(name):
    with (HERE.parent / 'tables' / ('sem_' + name + '.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))


class Logic(unittest.TestCase):
    def test_no_synthetic_triple(self):
        import sem_network as s
        a = s.link(True, False, 2, 5)
        b = s.link(False, True, 2, 6)
        c = s.link(True, True, 2, 4)
        self.assertEqual(c['side'], 'mid')
        self.assertFalse(s.borders([a, b, c])['any_triple'])
        self.assertTrue(s.borders([s.link(True, True, 2, 7)])['all_triple'])
        self.assertEqual(s.borders([a, b, c])['community'], 'both')

    def test_prior_not_within_event(self):
        import sem_network as s
        cards = {3: {'shown': [{'source_agent': 'a'}, {'source_agent': 'b'},
                               {'source_agent': 'b'}]}}
        stats = s.history([(1, 'c', 'a'), (2, 'd', 'b'), (3, 'c', 'a'),
                           (3, 'c', 'b'), (3, 'c', 'b')], cards)
        self.assertEqual([x['prior'] for x in cards[3]['shown']], [True, False, False])
        self.assertEqual(stats['prior_slots'], 1)
        self.assertEqual(stats['within_surplus'], 1)
        self.assertEqual(stats['slots'], 5)

    def test_equal_slot_runs_not_pooled(self):
        import sem_network as s
        d = s.paired([(0.1, 0.4), (0.8, 0.6)])
        self.assertAlmostEqual(d['delta'], .05)
        self.assertEqual((d['higher'], d['lower'], d['equal']), (1, 1, 0))


class Margins(unittest.TestCase):
    def test_composition(self):
        rows = read('sources')
        total = rows[0]
        def values(r):
            return tuple(int(r[k]) for k in ('cards', 'strict', 'claims', 'slots', 'authors'))
        self.assertEqual(values(total), (72, 25, 39, 178, 132))
        self.assertEqual(tuple(int(total[k]) for k in ('inside','outside','both','outside_slots',
                                                       'triple_slots','any_triple')), (30,7,2,38,6,1))
        for r in rows:
            self.assertEqual(sum(int(r[k]) for k in ('inside', 'outside', 'both')), int(r['claims']))
            self.assertLessEqual(int(r['all_triple']), int(r['any_triple']))
        for level in {r['level'] for r in rows}:
            self.assertEqual(tuple(map(sum, zip(*(values(r) for r in rows if r['level'] == level)))), values(total))

    def test_downstream(self):
        rows = read('chains')
        for k, v in dict(chains=7, claims=13, new_chains=1, explicit_new=2, absent=8,
                         already_present=2, related_not_uptake=1).items():
            self.assertEqual(sum(int(r[k]) for r in rows), v)

    def test_full_redisplay_nesting(self):
        rows = read('redisplay')
        self.assertEqual(sum(int(r['chains']) for r in rows), 7)
        self.assertEqual(sum(int(r['claims']) for r in rows), 13)
        for k,v in dict(slots=22, outside_slots=3, outside_chains=2, outside_claims=4).items():
            self.assertEqual(sum(int(r[k]) for r in rows), v)
        for r in rows:
            self.assertTrue(0 <= int(r['outside_slots']) <= int(r['slots']))
            self.assertTrue(0 <= int(r['outside_chains']) <= int(r['chains']))
            self.assertEqual(int(r['outside_first']), 0)
            self.assertGreaterEqual(int(r['slots']), int(r['chains']))

    def test_panel(self):
        import sem_network as s
        published = read('panel')
        self.assertEqual(len([r for r in published if r['key'] == 'all']), 5)
        for r in [x for x in published if x['level'] == 'all']:
            parts = [x for x in published if x['metric']==r['metric'] and x['level']=='block']
            self.assertEqual(len(parts), 24)
            for k in ('B1','B2','delta'):
                self.assertAlmostEqual(sum(float(x[k]) for x in parts)/24, float(r[k]))
            for k in ['higher','lower','equal','B1_numerator','B1_denominator','B2_numerator','B2_denominator']:
                self.assertEqual(sum(int(x[k]) for x in parts), int(r[k]))
        for r in published:
            self.assertEqual(int(r['n']), sum(int(r[k]) for k in ['higher', 'lower', 'equal']))
            for k in ['B1','B2']:
                self.assertGreater(int(r[k+'_denominator']), 0)
                if r['level'] == 'block':
                    self.assertAlmostEqual(int(r[k+'_numerator']) / int(r[k+'_denominator']), float(r[k]))
        rebuilt = s.text_panel()
        self.assertEqual([dict((k, str(v)) for k,v in r.items()) for r in rebuilt],
                         [r for r in published if r['metric'].startswith('nfc_')])


if __name__ == '__main__':
    unittest.main()
