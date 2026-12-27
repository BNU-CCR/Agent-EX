"""Public checks; pass BENCH_EVIDENCE for the additional archive test."""
import os
from pathlib import Path
import unittest

import bench


class BenchmarkTests(unittest.TestCase):
    def test_exact_stratification(self):
        strata = [[0]*5 for _ in range(5)] + [[0, 0, 0, 0, 1]]
        self.assertEqual(bench.exact_interval(strata), (0.0, 3/30))
        with self.assertRaises(ValueError):
            bench.exact_interval(strata[:5])

    def test_public_strata(self):
        import csv
        with bench.table("strata").open(encoding="utf-8") as f:
            records = list(csv.DictReader(f))
        self.assertEqual(sum(int(r["cases"]) for r in records), 60)
        with bench.table("movement").open(encoding="utf-8") as f:
            observed = list(csv.DictReader(f))
        self.assertEqual(sum(int(r["n"]) for r in observed), 480)
        self.assertEqual(sum(int(r["n"]) for r in observed if r["source"] in ("2","3")
                             and r["stage"] == "B" and r["post"] == "5" and r["group"] == "other"), 23)

    def test_same_vs_other_not_movement(self):
        self.assertEqual(bench.shift(3, 5), -1)
        self.assertEqual(bench.shift(2, 1), 1)
        self.assertEqual(bench.shift(6, 3), -1)
        self.assertEqual(bench.shift(6, 6), 2)
        self.assertEqual(bench.shift(3, 2), 0)

    def test_joint_rule(self):
        self.assertFalse(bench.passed(1, .1, 17))
        self.assertFalse(bench.passed(1, 0, 18))
        self.assertFalse(bench.passed(0, .1, 18))
        self.assertTrue(bench.passed(1, .1, 18))

    def test_stratified_bootstrap(self):
        fixed = [[x]*5 for x in range(6)]
        self.assertEqual(bench.interval(fixed), [2.5, 2.5])
        with self.assertRaises(ValueError):
            bench.interval(fixed[:-1])
        fixed[-1].pop()
        with self.assertRaises(ValueError):
            bench.interval(fixed)

    def test_public_tables(self):
        bench.check_public()

    @unittest.skipUnless(os.getenv("BENCH_EVIDENCE"), "controlled data required")
    def test_recompute_archives(self):
        tables = bench.reconstruct(Path(os.environ["BENCH_EVIDENCE"]))
        self.assertEqual(len(tables["distribution"]), 12)
        for key, records in tables.items():
            self.assertEqual(bench.serialize(records), bench.table(key).read_bytes())


if __name__ == "__main__":
    unittest.main()
