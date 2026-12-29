"""Independent recomputation from released summary tables, not from the cache."""
import unittest
import numpy as np
import pandas as pd
from exposure import PATHS,T,OLD,HERE
from draw import fig4,fig5,fig6

def read(name):
    return pd.read_csv(T/(name+'.csv'))

class Reconcile(unittest.TestCase):
    def test_baseline(self):
        v=read('exp_nine')
        v=v[v.horizon==60]
        self.assertEqual(v.stance.nunique(),9)
        self.assertEqual((v.n.sum(),v.move.sum(),v.inward.sum()),(1440000,29137,12757))
        old=pd.read_csv(OLD/'tables/core_joint.csv')
        for k in ['n','G','E']:
            np.testing.assert_allclose(v.groupby('stance')[k].sum(),old.groupby('stance')[k].sum(),atol=1e-8)
        raw=read('exp_margin')
        for i in read('exp_baseline').itertuples(index=False,name=None):
            z=raw[raw.kind==dict(opposite='O',two_sides='T',milder='M')[i[1]]]
            if str(i[0])=='26':z=z[z.x.isin([2,6])]
            self.assertEqual(tuple(z[['n','move','in']].sum()),i[2:])
        self.assertTrue(raw[raw.kind=='M'].x.isin([1,2,6,7]).all())
        self.assertEqual(raw[raw.x.isin([3,5])]['in'].sum(),0)

    def test_direct(self):
        keys=['panel','starts','spec','arms','mode','kind']
        rates=read('exp_rates')
        allrates=rates[rates.level=='all'].set_index(keys).sort_index()
        runs=pd.concat([read('exp_run_'+mode) for mode in ('raw','std','overlap')])
        self.assertFalse(runs.duplicated(keys+['group']).any())
        cols=['n','move',*PATHS,'D','G','E','cell']
        np.testing.assert_allclose(runs.groupby(keys)[cols].sum(),allrates[cols],atol=1e-8)
        np.testing.assert_allclose(runs[PATHS].sum(axis=1),runs.n,atol=1e-7)
        np.testing.assert_allclose(runs.G-runs.E,runs.D,atol=1e-7)
        np.testing.assert_allclose((runs.in_cond*runs.move_k).fillna(0),runs.in_k.fillna(0),atol=1e-7)
        self.assertTrue(runs[runs.move==0].in_cond.isna().all())
        raw=read('exp_loss')
        a=raw[raw.depth==4].set_index(['arms','kind']).sort_index()
        b=allrates.loc[('common',26,'base')].xs('std',level='mode')
        np.testing.assert_allclose(a[['n','move','in']],b[['n','move','in']])
        bal=read('exp_balance')
        std=bal[bal['mode']=='std']
        for k in ['x','stage','slots','sources','n','cell']:
            self.assertLess(std.groupby(keys[:4])[k].std().max(),1e-8)

    def test_difference(self):
        t=read('exp_difference')
        np.testing.assert_allclose((t.opportunity+t.destination).dropna(),t.loc[t.destination.notna(),'in_k'],atol=1e-7)
        z=read('exp_run_diff')
        s=read('exp_sign')
        keys=['panel','starts','spec','arms','mode','pair']
        for col in s.metric.unique():
            a=s[s.metric==col].set_index(keys).sort_index()
            b=z.groupby(keys)[col].agg(['count','mean','min','max'])
            np.testing.assert_allclose(a[['valid','mean','minimum','maximum']],b,atol=1e-7)
            self.assertTrue((a.positive+a.negative+a.ties==a.valid).all())

    def test_join(self):
        a=read('arg_paths')
        a=a[(a.version=='v1')&(a.reference=='pre')].set_index('path')
        b=read('bg_paths')
        b=b[(b.cohort=='design')&(b.pool=='global')&(b.target=='reverse')].set_index('path')
        for i,k in [(0,'hit'),(1,'clean')]:
            d=b[b.history==i]
            for path in set(PATHS)-{'stay','from_mid'}:
                self.assertEqual(a.loc[path,k],d.loc[path,'hits'])
                self.assertEqual(a.loc[path,'shown'],d.loc[path,'n'])
        self.assertEqual(a.n.sum(),1440000)
        self.assertEqual(a.shown.sum(),650484)

    def test_figures(self):
        for i,fn in enumerate([fig4,fig5,fig6],4):
            self.assertEqual((HERE/'figures'/f'fig{i}.svg').read_text(encoding='utf8'),fn())
