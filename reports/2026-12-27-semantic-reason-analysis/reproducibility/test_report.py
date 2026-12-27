import unittest
from pathlib import Path
import pandas as pd
R=Path(__file__).resolve().parents[1]
def table(s):return pd.read_csv(R/'tables'/(s+'.csv'))
class Report(unittest.TestCase):
    def test_conservation(self):
        r=table('regression')
        self.assertEqual(len(r),23)
        self.assertTrue((r.baseline==r.replayed).all())
        g=table('population_run')
        d=g[(g.subset=='all')&(g.motion!='positive_out')]
        self.assertEqual(len(d.groupby(['model','topic','seed','cell'])),72)
        self.assertTrue((d.groupby(['model','topic','seed','cell']).n.sum()==30000).all())
        self.assertTrue((d.after-d.before==d.new-d.lost).all())
    def test_fig(self):
        from chart import render
        self.assertEqual(render(),(R/'figures/direction.svg').read_text(encoding='utf8'))
    def test_text(self):
        h=table('history')
        t=(R/'README.md').read_text(encoding='utf8')
        for row in h[(h.axis=='all')&h['mode'].isin(['basic','exclude_history'])].itertuples():
            self.assertIn(f'{row.delta*100:.2f}',t)
        self.assertEqual(h.iloc[0].hits,69)
        self.assertEqual(table('sealed39').n.sum(),39)
        d=table('direction_base')
        self.assertEqual(d[d['sample']=='fresh'].events.sum(),480)
        self.assertEqual(d[d['sample']=='fresh'].matched.sum(),79)
    def test_candidates(self):
        d=table('opportunity')
        self.assertTrue((d.hits==d['assert']+d.qualified+d.mention+d.rebut).all())
        self.assertTrue((d.units==d.hits+d.undetected+d.unknown).all())
    def test_counts(self):
        from population import roll
        r=roll(table('population_run'))
        pd.testing.assert_frame_equal(r.astype({'value':str}),table('population'),check_dtype=False,rtol=1e-7)
