import itertools
import json
from pathlib import Path
import re
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]
review = runpy.run_path(str(ROOT / "scripts/field_review.py"))["review"]


class FieldReviewTest(unittest.TestCase):
    def setUp(self):
        doc = (ROOT / "references/field-review.md").read_text(encoding="utf-8")
        self.f, self.m = map(json.loads, re.findall(r"```json\n(.*?)\n```", doc, re.S))

    def test_full_field_and_missing(self):
        a = review("form", self.f)
        self.f["active"].reverse()
        self.assertEqual(a, review("form", self.f))
        self.assertEqual([r["no"] for r in a["runners"]], [1, 2, 4])
        self.assertIsNone(a["runners"][0]["near_g1_rate"])
        r = a["runners"][-1]
        self.assertEqual((r["near_g1_hits"], r["long_g1_n"], r["closing"]), (1, 1, 1))
        self.assertAlmostEqual(r["gain"], 7/11)

    def test_prior_picks_and_future_data_fail(self):
        for key in ("prior", "picks", "tickets", "odds", "result", "favorite"):
            with self.assertRaises(ValueError):
                review("form", {**self.f, key: [1, 2]})
        for invalid in ({"date": "2024-05-12"}, {"race": "example"}, {"no": 3},
                        {"last_turn": 13}, {"final600_rank": 0}, {"gap_s": -1},
                        {"old_rank": 1}):
            with self.assertRaises(ValueError):
                review("form", {**self.f, "history": [{**self.f["history"][0], **invalid}]})

    def test_windows_and_missing_measurements(self):
        start = self.f["history"][0]
        self.f["history"] = [dict(start, race=str(i), date=f"2024-03-0{i}",
                                  gap_s=None if i==5 else i, final600_rank=None)
                             for i in range(1, 6)] + [dict(start, race="other", surface="dirt")]
        result = review("form", self.f)
        self.f["history"].reverse()
        self.assertEqual(result, review("form", self.f))
        r = result["runners"][-1]
        self.assertEqual((r["gap_s"], r["gap_s_n"], r["long_g1_n"]), (3, 3, 5))
        self.assertIsNone(r["closing"])

    def test_partial_market_and_disagreement(self):
        orders = [[*k, i+1] for i,k in enumerate(itertools.permutations([1, 2, 4]))]
        result = review("market", dict(self.m, model_orders=orders))
        self.assertEqual(result["skew_seconds"], 60)
        self.assertEqual(result["orders"][0]["rank_difference"], 1)
        self.assertEqual(result["runners"][2]["best_observed_by_slot"], [None, 1, None])
        self.assertTrue(review("market", dict(self.m, orders=orders, complete=True))["complete"])

    def test_no_stale_field_or_leakage(self):
        for invalid in ({"phase": "final"}, {"complete": True}, {"active": [1, 2, 3]},
                        {"order_at": self.m["post"]}, {"cutoff": self.m["post"]},
                        {"orders": self.m["orders"]*2}, {"orders": [[1, 1, 4, 1]]},
                        {"model_orders": self.m["orders"]}, {"win": [[1, 1], [2, 2]]}):
            with self.assertRaises(ValueError):
                review("market", {**self.m, **invalid})


if __name__ == "__main__":
    unittest.main()
