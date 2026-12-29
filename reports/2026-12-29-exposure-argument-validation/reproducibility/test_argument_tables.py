"""Aggregate and common-support tests on synthetic data."""
import sys
import unittest
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
try:
    import argument_tables as t
except ModuleNotFoundError as exc:
    if exc.name != "argument_tables":
        raise
    t = None
sys.path.pop(0)


class Tables(unittest.TestCase):
    def test_public_reconciliation(self):
        self.assertTrue(hasattr(t,"audit"))
        t.audit()

    def test_contact_paths(self):
        self.assertTrue(hasattr(t, "comparisons"))
        rows = []
        for x,k,s,path in [(2,"T",2,"in"),(2,"M",2,"in"),(2,"O",2,"in"),
                           (2,"O",2,"cross_in"),(7,"T",2,"in"),(7,"O",2,"in")]:
            row = dict.fromkeys(t.COLUMNS, 1)
            row.update(dict.fromkeys(t.KEY, "example"))
            rows.append(dict(row, x=x, contact=k, stage=1, slots=s, authors=1, length=0, path=path))
        table = pd.DataFrame(t.comparisons(pd.DataFrame(rows), False))
        self.assertEqual(table[table.pool=="T-O-M"].n.sum(), 3)
        self.assertEqual(table[(table.pool=="in-cross")&(table.fixed=="all")].n.sum(), 2)
        self.assertEqual(table[(table.pool=="in-cross")&(table.fixed=="T")].n.sum(), 0)

    def test_common_support(self):
        self.assertTrue(hasattr(t, "balance"))
        df = pd.DataFrame(dict(x=[2,2,6,6,1], path=["in","stay","in","stay","stay"],
                               n=[5,10,8,2,1], keep=[1,4,8,0,1]))
        result = t.balance(df, ["x"], "path", ["in","stay"], ["n","keep"])
        self.assertEqual(result["in"]["keep"], 3)
        self.assertEqual(result["stay"]["keep"], 2)
        self.assertEqual(result["stay"]["n"], 7)
        self.assertEqual(result["stay"]["raw"], 13)
        self.assertEqual(result["stay"]["overlap"], 12)
        self.assertEqual(result["stay"]["strata"], 2)
        self.assertAlmostEqual(result["stay"]["ess"], 49/4.5)
        no = t.balance(df, ["x"], "path", ["in","out"], ["n","keep"])
        self.assertEqual(no["in"]["n"], 0)
        self.assertTrue(pd.isna(no["in"]["keep"]))

    def test_code_counts(self):
        self.assertTrue(hasattr(t, "check"))
        a = t.a
        z = a.measure((1,0,0), (3,0,0), [(2,"A")], 0, 0, 1, 1, 2, True)
        df = pd.DataFrame([z]).astype(int)
        t.check(df)
        df["unseen"] = 0
        with self.assertRaises(AssertionError):
            t.check(df)


if __name__ == "__main__":
    unittest.main()
