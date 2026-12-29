import unittest
from xml.etree import ElementTree as ET
from charts import plots, verify

class Graphs(unittest.TestCase):
    def test_reassignment_against_independent_reader(self):
        from charts import K,read
        import numpy as np
        a=read('perm_runs')
        a=a[(a.variant=='main')&(a.metric=='closer')].copy()
        a['A']=a.cell.str[5].astype(int)
        a['network']=a.cell.str[-2:]
        a=a.rename(columns={'topic':'topic_key','seed':'matched_seed'}).set_index(K).sort_index()
        b=read('compare_runs')
        b=b[(b['view']=='common60')&(b.network!='B0')].set_index(K).sort_index()
        self.assertTrue(a.index.equals(b.index))
        np.testing.assert_array_equal(a.hits,b.closer)
        np.testing.assert_array_equal(a.n,b.shown_move)
        np.testing.assert_allclose(a.expected*a.n,b.exact,atol=1e-8,rtol=0)

    def test_quadrants(self):
        from charts import read,K
        import numpy as np
        a=read('core_run')
        for k in ['n','moves','G','E','D']:
            b=a.pivot(index=K,columns='part',values=k)
            for group in [['AB','only_A','only_B','neither'],['ABC','not_ABC']]:
                np.testing.assert_allclose(b[group].sum(axis=1),b['all'],atol=1e-8,rtol=0)

    def test_join(self):
        verify()

    def test_labels(self):
        figs=plots()
        for key,words in [('fig4',['95.62','59.15','8.64','4.58']),('fig5',['8,449','49.74','49.65','58.19'])]:
            text=' '.join(ET.fromstring(figs[key]).itertext())
            for w in words:
                self.assertIn(w,text)
