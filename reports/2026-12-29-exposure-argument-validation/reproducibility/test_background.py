"""Synthetic checks, no archive required."""
import unittest

import background as bg


class Background(unittest.TestCase):
    def test_controlled_no_overwrite(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as work:
            out=Path(work)/'sealed'
            out.write_bytes(b'original')
            self.assertRaises(FileExistsError,bg.store,out,{'new':1})
            self.assertEqual(out.read_bytes(),b'original')

    def test_public(self):
        import background_tables as bt
        bt.verify()

    def test_same_support(self):
        import pandas as pd
        import background_tables as bt
        g=pd.DataFrame(dict(run=[1,1,2],x=[2,2,3],w=[2,1,3],actual=[1,0,0],fake=[.25,.5,0]))
        a,b=g.iloc[::2],g.iloc[1:2]
        z=bt.compare(a,b,['run','x'],['actual','fake'])
        self.assertEqual((z['layers'],z['left_n'],z['right_n'],z['runs']),(1,1,1,1))
        self.assertEqual(z['diff'],1.25)
        self.assertEqual(z['positive'],1)
        self.assertNotIn('diff',bt.compare(a.iloc[1:],b,['run','x'],['actual','fake']))

    def test_population(self):
        import pandas as pd
        import background_tables as bt
        d=pd.DataFrame(dict(path=['in','in','in'],x=[2,2,2],old=[1,0,0],weight=[1,1,1],
                            eligible=[1,1,1],run=[1,2,2],groups=[1,0,2],relaxed=[0,0,1],
                            covered=[1,0,0],keep=[1,0,0],lost=[0,0,1],reverse0=[1]*3,
                            reverse0a=[1,None,1],reverse0f=[.5,None,0]))
        g=bt.score(d,'reverse0')
        r=bt.summary(g)
        self.assertEqual((r['selected'],r['n'],r['hits'],r['relaxed']),(3,2,2,1))
        self.assertEqual(r['retained_hit'],.5)
        self.assertEqual(r['lost_fake'],0)
        self.assertEqual(r['delta'],.75)
        self.assertEqual(bt.summary(g[g.path=='stay'])['n'],0)

    def test_weights(self):
        import background_tables as bt
        import pandas as pd
        g=pd.DataFrame(dict(run=[0,0,1],w=[3,1,2],actual=[1,0,0],fake=[.5,0,.75]))
        s=bt.stats(g,['actual','fake'])
        self.assertEqual(s['actual'],.375)
        self.assertEqual(s['pooled_actual'],.5)
        self.assertEqual(s['delta'],-.1875)
        self.assertEqual(s['positive'],1)
        self.assertEqual(s['negative'],1)
        self.assertNotIn('delta',bt.stats(g.iloc[:0],['actual','fake']))

    def test_match(self):
        import background_tables as bt
        import pandas as pd
        g=pd.DataFrame(dict(run=[0,0,0,1],x=[1]*4,w=[3,2,1,5],tag=[0,1,1,0]))
        p,q,n=bt.align(g[g.tag==0],g[g.tag==1],['run','x'])
        self.assertEqual(n,1)
        self.assertEqual(p.w.sum(),q.w.sum())
        self.assertEqual(p.w.sum(),3)
        self.assertEqual(len(p),1)

    def test_fast_controls(self):
        import random
        rng = random.Random(42)
        for n in range(1,5):
            for j in range(15):
                posts = {(rng.randrange(4),i):(rng.randrange(2), "a"*i, bool(i%2)) for i in range(13)}
                real = list(posts)[:n]
                self.assertEqual(bg.fast(real,posts,13,j),bg.controls(real,posts,13,j))

    def test_draw(self):
        def event(x, y):
            return dict(x=x, y=y, f=[dict(x=7)])
        events = [event(2,3), event(2,2), event(2,2), event(2,2), event(1,1)]
        sample, counts = bg.draw(events, {1}, "test")
        self.assertEqual(len(sample), 3)
        self.assertEqual(sample[0], (True, 1))
        self.assertEqual(sample[1], (True, 1))
        self.assertEqual(sum(t[1] for t in sample.values()), 4)
        self.assertEqual(counts[0]['stay']+counts[1]['stay'], 4)

    def test_levels(self):
        self.assertEqual(bg.kind(2, [4,5]), 'neutral_in')
        self.assertEqual(bg.kind(4, [1,6]), 'two_sides')
        self.assertEqual(bg.kind(1, [2,3]), 'milder')
        self.assertEqual(bg.kind(2, [5,6]), 'opposite')

    def test_forbidden(self):
        k = ('a',1)
        self.assertTrue(bg.valid(k, 'b', 2, set()))
        self.assertFalse(bg.valid(k, 'a', 2, set()))
        self.assertFalse(bg.valid(k, 'b', 1, set()))
        self.assertFalse(bg.valid(k, 'b', 0, set()))
        self.assertFalse(bg.valid(k, 'b', 2, {k}))

    def test_author(self):
        real = [('a',1), ('a',2)]
        posts = {('a',1):(1,'a',False), ('a',2):(2,'b',False),
                 ('b',3):(1,'c',False), ('c',4):(2,'d',False)}
        self.assertEqual(bg.controls(real,posts,5,'s')[1],1)
        posts['c',0]=(1,'d',False)
        self.assertEqual(bg.controls(real,posts,5,'s')[1],0)

    def test_history(self):
        self.assertEqual(bg.hits({'a','b'}, {'a'}, [{'a'}, {'b'}], {'a'}), (0,.5))
        self.assertEqual(bg.hits(set(), {'a'}, [{'b'}], set()), (0,0))
        self.assertIsNone(bg.hits({'a'}, {'a'}, [], set()))

    def test_replay(self):
        z = dict(run="unit", topic="retirement", groups=dict(a=0,b=0,c=1),
                 initial=dict(a=[2,'u'], b=[6,'x'], c=[6,'y']),
                 edges=[('a','b')], events=[
                     dict(x=2,y=3,u='a',f=[dict(u='b',o=-1,x=6,t='x',id=0)],p=True,b='u',a='v')])
        result, counts, _ = bg.replay(z, {})
        self.assertEqual(result[0]['global']['groups'],1)
        self.assertEqual(result[0]['neighbor']['groups'],0)
        self.assertEqual(result[0]['global']['reverse1'],[0,0])
        self.assertEqual(counts[0]['change'],1)
        z['events'][0]['f'][0]['o'] = 0
        self.assertRaises(AssertionError,bg.replay,z,{})
