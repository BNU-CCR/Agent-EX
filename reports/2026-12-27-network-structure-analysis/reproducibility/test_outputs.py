from pathlib import Path
import xml.etree.ElementTree as xml
import unittest
from review import *
class Published(unittest.TestCase):
    def test_figures(self):
        a=T.parent/'figures'
        self.assertEqual(len(list(a.glob('*.svg'))),10)
        for i in a.glob('*.svg'):
            self.assertTrue(xml.parse(i).getroot().tag.endswith('svg'))
            self.assertEqual(i.with_suffix('.png').read_bytes()[:4],b'\x89PNG')
    def test_sign(self):
        a=read('signal_m5')
        z=read('flow_run').set_index(KEY+['network']).sort_index()
        for _,d in a.groupby('channel'):
            g=d.groupby(KEY+['network']).sum(numeric_only=True)
            close(g[['n','moved','dv','dext','cross']],z[['one','move','dv','dext','cross']])
            self.assertTrue((g.forward<=g.outer).all())
        for s in ['signal_jumps','signal_bins']:
            g=read(s).groupby(KEY+['network']).sum(numeric_only=True)
            close(g[['n','moved','dv','dext']],z[['one','move','dv','dext']])
    def test_cross(self):
        a=read('flow_run')
        b=pair(a.assign(cross_slot=a.opp_slots/a.slots),['cross_slot','hhi'])
        c=pd.read_csv(E/'exposure_paired_b2_minus_b1.csv')
        c['A']=c.identity.str[-1].astype(int)
        k=KEY[:-1]
        close(b.set_index(k).sort_index()[['cross_slot','hhi']],c.set_index(k).sort_index()[['cross_slot','mean_source_hhi_fed_event']])
    def test_balance(self):
        for n in ['flow_mix','flow_split','signal_matched']:
            x=read(n)
            close(x.raw,x.response+x.composition+x.residual)
            self.assertTrue((x.keep0<=x.n0).all() and (x.keep1<=x.n1).all())
