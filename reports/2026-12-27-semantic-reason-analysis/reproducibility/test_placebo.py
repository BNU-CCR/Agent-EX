"""Synthetic input only; no model calls or archive dependency."""
import unittest
import placebo as p


def fixture():
    return dict(run="test", model="m", topic="t", cell="A0B1", seed=1,
                events=[dict(u=str(i), x=3, y=y, b="before", f=[dict(u="u", x=x)])
                        for i,(x,y) in enumerate([(1,2),(2,3),(1,3),(5,4),(6,5),(6,3)])])


class Pairs(unittest.TestCase):
    def test_exclusion_and_no_reuse(self):
        records = p.rows(fixture(), {0})
        self.assertNotIn(0, [r.i for r in records])
        pairs = p.sample(records, 1)
        self.assertEqual(len(pairs), 2)
        self.assertEqual(len({r.i for _,c,s in pairs for r in (c,s)}), 4)

    def test_exact_first(self):
        first, second, third, *_ = p.rows(fixture(), set())
        self.assertLess(p.distance(first,third), p.distance(first,second))

    def test_support(self):
        row = p.count(p.rows(fixture(), set()))
        self.assertEqual(row[(0,'cross')]['support'],1)
        self.assertEqual(row[(0,'in')]['change'],1)


class Virtual(unittest.TestCase):
    def test_history_boundaries(self):
        d = dict(initial={u:[4,"a"] for u in "abcde"},
                 edges=[["a",u] for u in "bc"], groups={u:"g" for u in "abcde"},
                 events=[dict(u="a",f=[dict(u="b",o=-1,id="b")],p=False),
                         dict(u="c",y=4,a="a",p=True),
                         dict(u="a",f=[dict(u="c",o=1,id="c")],p=True,y=4,a="a"),
                         dict(u="e",p=True,y=5,a="a")])
        pool, eligible, info = p.pools(d,2)
        self.assertEqual(set(pool),{("c",-1),("d",-1),("e",-1)})
        self.assertEqual(eligible,{})
        self.assertEqual(info["seen"],2)

    def test_no_controls(self):
        real = [("a",-1)]
        posts = {real[0]:(5,"a",True),("b",-1):(6,"b",True)}
        self.assertEqual(p.controls(real,posts,10,1),([],None))

    def test_unique_groups(self):
        real = [("a",-1),("b",-1)]
        posts = {(u,-1):(5,"a",True) for u in "abcde"}
        choices,level = p.controls(real,posts,10,1)
        self.assertEqual(len(choices),3)
        self.assertEqual(level,0)
        self.assertFalse(any(set(real)&set(c) for c in choices))

    def test_repeated_authors(self):
        real = [("a",-1),("a",1)]
        posts = {(u,o):(5,"a",True) for u in "abc" for o in (-1,1)}
        choices,level = p.controls(real,posts,10,1)
        self.assertEqual(len(choices),2)
        self.assertEqual(level,0)
        self.assertTrue(all(g[0][0]==g[1][0] for g in choices))

    def test_empty_new(self):
        self.assertEqual(p.measure(set(),set(),set()),(0,0,None,None))



class Summary(unittest.TestCase):
    def test_distinct(self):
        self.assertFalse(p.close("ABCdefgh. yyyy", "abcdefghxx"))
        self.assertTrue(p.close("abcdefgh","abcdefgh"))
        self.assertFalse(p.close("abc","xyz"))

    def test_equal_run(self):
        rows = [dict(real=1,virtual=1,n=400),dict(real=0,virtual=1,n=1)]
        r = p.reduce_runs(rows)
        self.assertEqual((r["real"],r["virtual"],r["diff"]),(0.5,1,-0.5))
        self.assertEqual((r["zero"],r["neg"]),(1,1))

    def test_no_new_denominator(self):
        self.assertEqual(p.summarize([]),None)

    def test_same_keys(self):
        self.assertEqual(p.measure({"a","b"},{"a","c"},{"a"}),(1,1,.5,1))



class Scoring(unittest.TestCase):
    def test_unseen_and_true(self):
        a = {("a",1):{"x":{"start":0,"end":12}},("b",1):{"y":{"start":0,"end":1}}}
        texts = {("a",1):"abcdefghijkl",("b",1):"z"}
        out = p.one_group([("a",1)],a,texts,{},a["a",1],"abcdefghijkl",set())
        self.assertEqual((out["any"],out["hits"],out["direct"],out["rare"]),(1,1,1,1))
        out = p.one_group([("b",1)],a,texts,{},a["a",1],"abcdefghijkl",set())
        self.assertEqual((out["any"],out["hits"],out["direct"],out["rare"]),(0,0,0,0))

    def test_prior_suppresses_hit(self):
        a = {("a",1):{"x":{"start":0,"end":12}}}
        texts = {("a",1):"abcdefghijkl"}
        out = p.one_group([("a",1)],a,texts,a["a",1],a["a",1],"abcdefghijkl",set())
        self.assertEqual((out["opp"],out["any"]),(0,0))

    def test_zero_opportunities(self):
        self.assertEqual(p.summarize([(1,0,0),(1,1,.25)])['diff'],.375)



class Rolling(unittest.TestCase):
    def test_same_denominator_and_no_group(self):
        from collections import defaultdict
        real = dict(any=1,hits=1,opp=2,rare=1,common=0,direct=1,other=0)
        fake = dict(any=0,hits=0,opp=3,rare=0,common=0,direct=0,other=0)
        out = defaultdict(list)
        p.metrics(out,['test'],real,[fake,real],2,0)
        p.metrics(out,['test'],real,[],2,0)
        self.assertEqual(out['test'],[(1,1,.5)])
        self.assertEqual(out['test_items'],[(2,1,.5)])
        self.assertEqual(out['test_common'],[])
        self.assertEqual(out['test_rare'],[(2,1,.5)])

    def test_exact_count_limit(self):
        real = [("a",-1),("b",-1)]
        posts = {(u,-1):(5,"a",True) for u in "abcdefghijklmnop"}
        choices,level = p.controls(real,posts,10,1)
        self.assertEqual(len({tuple(sorted(g)) for g in choices}),20)



class Publication(unittest.TestCase):
    def test_plot_values(self):
        cols = dict(real=.425,virtual=.126,diff=.299,n=100,runs=1)
        rows = [dict(**cols,metric='primary',axis='all',value='all')]
        svg = p.figure(rows)
        for value in ('42.5','12.6','+29.9'):
            self.assertIn(value,svg)

    def test_negative(self):
        rows = [dict(real=0,virtual=.125,diff=-.125,n=30,runs=2,
                     metric='primary',axis='all',value='all')]
        self.assertIn('-12.5',p.figure(rows))



class Contrast(unittest.TestCase):
    def test_opposite_sign(self):
        records = p.rows(fixture(),set())
        a,b = records[0],records[3]
        self.assertFalse(p.opposite(a,b))
        self.assertTrue(p.opposite(a,b._replace(stances=a.stances)))
        self.assertFalse(p.opposite(a,a))

    def test_ignore_seen(self):
        e = dict(posts=[{"a":dict(direction=1,use='assert'),"b":dict(direction=-1,use='assert')}],
                 before={"a":{}},after={})
        self.assertFalse(p.competing(e))
        e['before'].clear()
        self.assertTrue(p.competing(e))



class Evidence(unittest.TestCase):
    def test_category_order(self):
        cols = dict(real=.425,virtual=.126,diff=.299,n=100,runs=1)
        rows = [dict(**cols,metric=m,axis='all',value='all') for m in ('stay','primary','change')]
        svg = p.figure(rows)
        self.assertLess(svg.index('全部事件'),svg.index('改档'))
        self.assertLess(svg.index('改档'),svg.index('维持'))

    def test_public_balance(self):
        from pathlib import Path
        import csv
        import xml.etree.ElementTree as et
        root = Path(__file__).resolve().parents[1]
        def read(name):
            with (root/('tables/placebo_'+name+'.csv')).open(encoding='utf-8-sig') as f:
                return list(csv.DictReader(f))
        panel = [r for r in read('run') if r['metric']=='primary']
        matched = [r for r in read('balance') if r['universe']=='global']
        row = p.reduce_runs(panel)
        self.assertEqual((row['runs'],row['n']),(48,480))
        self.assertEqual(sum(int(r['groups']) for r in matched),9576)
        self.assertEqual(sum(int(r['matched']) for r in matched),480)
        self.assertEqual(sum(int(r['nnew']) for r in matched),105)
        svg = et.parse(root/'figures/placebo.svg')
        text = list(svg.getroot().itertext())
        self.assertIn(f"{row['diff']*100:+.1f}",text)
        self.assertIn(f"{row['virtual']*100:.1f}",text)
        self.assertIn(f"{row['real']*100:.1f}",text)
        report = (root/'placebo.md').read_text(encoding='utf8')
        self.assertIn(f"{row['diff']*100:+.2f}",report)
        self.assertIn(f"{row['real']*100:.2f}%",report)
        self.assertIn(f"{row['virtual']*100:.2f}%",report)



if __name__ == "__main__":
    unittest.main()
