"""Synthetic examples only."""
import unittest
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location("arg_replay", Path(__file__).with_name("argument.py"))
module = importlib.util.module_from_spec(spec)
if spec.origin and Path(spec.origin).exists():
    spec.loader.exec_module(module)


class Changes(unittest.TestCase):
    def test_replay(self):
        self.assertTrue(hasattr(module, "replay"))
        z = dict(topic="genai-net-job-loss", groups={"a":"A","b":"B"}, initial={"a":[2,""],"b":[6,""]},
                 events=[dict(x=2,y=5,u="a",b="",a="",f=[dict(x=6,t="",u="b",o=-1)])])
        frame = module.pd.DataFrame(module.replay(z), columns=module.META + module.METRICS)
        self.assertEqual(len(frame), 12)
        self.assertEqual(frame["neither"].sum(), 12)
        z["events"][0]["f"][0]["o"] = 1
        with self.assertRaises(AssertionError):
            module.replay(z)

    def metric(self, b, a, feed=(), wrote=0, seen=0, side=1):
        self.assertTrue(hasattr(module, "measure"), "need argument.measure")
        return module.measure((b, b & 2, 0), (a, a & 2, 0), feed, wrote, seen,
                              side, 1, 30, True)

    def test_flat_replacement(self):
        m = self.metric(1, 2)
        for name in ("flat_swap", "replace", "turn", "reverse_up", "limit_up"):
            self.assertTrue(m[name], name)
        self.assertEqual(m["added_codes"], 1)
        self.assertFalse(m["new_keep"])

    def test_history_before_event_per_code(self):
        m = self.metric(1, 31, [(30,"A"),(2,"A"),(2,"B")], 12, 6)
        for name in ("seen_only","wrote_only","both","unseen","new_keep","clean_keep","authors_multi"):
            self.assertEqual(m[name], 1, name)
        self.assertFalse(m["turn"])

    def test_cross_reference_cannot_create_new_codes(self):
        for side in (-1, 0, 1):
            m = self.metric(3, 3, [(2,"A")], side=side)
            self.assertFalse(m["new"])
            self.assertEqual(m["ref"], bool(side))
            self.assertEqual(m["keep"], bool(side))

    def test_no_detection_not_retention(self):
        m = self.metric(0, 0)
        self.assertTrue(m["neither"])
        for col in ("covered","reword","replace","keep","new"):
            self.assertFalse(m[col])

    def test_classification_priority(self):
        self.assertTrue(hasattr(module, "kind"))
        for x, levels, expected in [(4,[3,4,5],"T"), (2,[3,3],"M"), (2,[5],"O"),
                                    (2,[4,5],"neutral_in"), (5,[],"empty")]:
            self.assertEqual(module.kind(x, levels), expected)


if __name__ == "__main__":
    unittest.main()
