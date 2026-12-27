"""Synthetic safety checks + public aggregate verification."""
import unittest
from pathlib import Path
import csv
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))

def data(name):
    with (HERE.parent/"tables"/f"redisplay_{name}.csv").open(encoding="utf8") as f:
        return list(csv.DictReader(f))


class Replay(unittest.TestCase):
    def test_recursion(self):
        import redisplay as rd
        self.assertTrue(hasattr(rd,"trace"))
        text="大部分人支持全面标识"
        d=dict(proposition=text,after_quote=text,sources=[dict(quote=text,slot=1)])
        seq=[]
        for i,u in enumerate("abcd"):
            seq.append(dict(u=u,x=4,y=5,b="",a=text,p=i<3,
                            f=[dict(id=str(i),o=i-1,u=chr(ord(u)-1),x=5,t=text)]))
        run=dict(events=seq,run="r",groups={u:1 for u in "abcd"},topic="gm-market-support")
        c=dict(run="r",o=1,claims=[dict(detail=d)],**{k:seq[1][k] for k in ("u","x","y","b","a")})
        rows,delays=rd.trace(run,run["groups"],[c],dict(identity="A0"))
        self.assertEqual([r["depth"] for r in rows],[1,2])
        self.assertEqual(rd.summarize(rows)["now"],1)
        self.assertFalse(delays)

    def test_delay_group(self):
        import redisplay as rd
        self.assertTrue(hasattr(rd,"delay_summary"))
        row=dict(r="r",root=2,activations=[(5,"match")],pubs=[5],matches=[5],continuous=[5])
        g=rd.delay_summary([row,row|dict(matches=[],continuous=[])])
        self.assertEqual((g["cards"],g["claims"],g["any_cards"],g["any_claims"]),(1,2,1,1))
    def test_semantic_alignment(self):
        import redisplay as rd
        self.assertTrue(hasattr(rd,"judge"))
        prop=dict(proposition="多数人赞成标注",after_quote="大部分人支持标识",sources=[])
        decide=rd.judge("gm-market-support",prop)
        self.assertEqual(decide("多数人赞成标注"),"match")
        self.assertNotEqual(decide("多数人不支持标注"),"match")
        self.assertNotEqual(decide("产品标注有必要"),"match")
        self.assertEqual(decide("有人提到大部分人支持标识"),"response")
        self.assertEqual(decide("我不同意大部分人支持标识这一说法"),"rebuttal")

    def test_delay_censor(self):
        import redisplay as rd
        self.assertTrue(hasattr(rd,"persistence"))
        seq=[dict(u="a",p=False,a="x"),dict(u="b",p=True,a="x"),
             dict(u="a",p=True,a="y"),dict(u="a",p=True,a="x")]
        detail=rd.persistence(seq,0,lambda t:"match" if t=="x" else "absent")
        self.assertEqual((detail["pubs"],detail["matches"],detail["continuous"]),([2,3],[3],[]))
        self.assertEqual(rd.persistence(seq,3,lambda t:"match")["pubs"],[])
    def test_exists(self):
        self.assertTrue((HERE/"redisplay.py").exists())

    def test_run_time_author(self):
        from redisplay import check_link
        run=dict(run="A",events=[dict(u="b",p=True,y=5,a="Y"),dict(u="a")])
        slot=dict(u="b",o=0,x=5,t="Y")
        check_link(run,"A",1,slot)
        for name, slot2 in [("B",slot),("A",slot|dict(o=1)),("A",slot|dict(o=-2)),
                            ("A",slot|dict(u="a")),("A",slot|dict(t="X"))]:
            with self.assertRaises(ValueError):
                check_link(run,name,1,slot2)

    def test_slots(self):
        from redisplay import slots
        seq=[dict(u="a",x=1,f=[dict(u="b",x=4), dict(u="c",x=7)]),
             dict(u="b",x=5,f=[dict(u="a",x=6)])]
        ans=slots(seq,dict(a=0,b=0,c=1))
        self.assertEqual([ans[k] for k in ["inside_mid","outside_cross","inside_same"]],[1]*3)
        self.assertEqual(ans["inside_cross"],0)

    def test_multiple_sources(self):
        from redisplay import sources
        self.assertEqual(sources([dict(t="a"),dict(t="c"),dict(t="a")],lambda t:t=="a"),[1,3])

    def test_prior(self):
        from redisplay import status
        self.assertEqual(status("match","match"),"prior")
        self.assertEqual(status("absent","match"),"new")
        self.assertEqual(status("uncertain","match"),"uncertain")
        self.assertEqual(status("absent","rebuttal"),"rebuttal")
        self.assertEqual(status("absent","response"),"response")
        self.assertEqual(status("absent","absent"),"absent")

    def test_dedup(self):
        from redisplay import summarize
        self.assertEqual(summarize([])["new_rate"],"")
        row=dict(r=1,u=1,i=1,post=0,claim=1,status="new",opportunities=0,
                 now=False,later=False,multi=True,exact=True)
        ans=summarize([row,row|dict(post=2),row|dict(claim=2)])
        self.assertEqual((ans["slots"],ans["items"],ans["new"],ans["new_events"]),(2,2,2,1))
        both=summarize([row,row|dict(claim=2,status="absent"),row|dict(r=2)])
        self.assertEqual(both.get("run_mean"),.75)
        self.assertEqual(both["new_rate"],2/3)
        self.assertEqual(summarize([])["run_mean"],"")


class Public(unittest.TestCase):
    def test_conservation(self):
        records=data("slots")
        self.assertEqual(len(records),48)
        self.assertEqual(len({tuple(r[k] for k in ("model","topic","seed","identity","network"))
                              for r in records}),48)
        for r in records:
            self.assertEqual(sum(int(r[k]) for k in r if k.startswith(("inside_","outside_"))),int(r["slots"]))
        for net,n in [("B1",649236),("B2",653112)]:
            self.assertEqual(sum(int(r["slots"]) for r in records if r["network"]==net),n)
        x=next(r for r in data("panel") if r["level"]=="all" and r["network"]=="B2")
        inner=int(x["inside_cross"])
        all_cross=inner+int(x["outside_cross"])
        self.assertEqual(round(100*float(x["lower_bound"]),1),61.2)
        self.assertAlmostEqual(inner/all_cross,float(x["pooled"]),places=8)

    def test_figure_and_document(self):
        from redisplay import figure
        groups={r["key"]:r for r in data("chain") if r["level"]=="phase"}
        for key,n in zip(("first","later","all","external"),(7,15,22,3)):
            r=groups[key]
            self.assertEqual(int(r["slots"]),n)
            self.assertEqual(sum(int(r[k]) for k in ("prior","absent","new","uncertain","response","rebuttal")),int(r["items"]))
        self.assertEqual(int(groups["first"]["items"]),13)
        self.assertEqual(int(groups["external"]["posts"]),2)
        self.assertEqual([int(groups[k]["new"]) for k in ("first","later","all","external","forward")],[2,0,2,0,0])
        self.assertEqual([int(groups["forward"][k]) for k in ("posts","slots","items")],[1,4,8])
        self.assertEqual(int(groups["first"]["new_events"]),1)
        delays=data("delay")
        total=next(r for r in delays if r["level"]=="all")
        self.assertEqual([int(total[k]) for k in ["cards","claims"]],[18,26])
        self.assertEqual(figure(data("chain"),delays),
                         (HERE.parent/"figures"/"redisplay.svg").read_text(encoding="utf8"))
        report=(HERE.parent/"redisplay.md").read_text(encoding="utf8")
        self.assertIn(f'{groups["all"]["new"]}/{groups["all"]["items"]}',report)
        self.assertIn(f'{total["any_cards"]}/18',report)
        import xml.etree.ElementTree as ET
        svg=ET.fromstring(figure(data("chain"),delays))
        for box in svg.findall(".//{*}rect"):
            if "rx" in box.attrib:
                self.assertLess(int(box.get("x"))+int(box.get("width")),910)


if __name__=="__main__":
    unittest.main()
