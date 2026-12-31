"""Check that recommendations stay within the evidence from the seven-band study."""
import json
import unittest
from unittest.mock import patch

import plumaplot as pp


class Recommendations(unittest.TestCase):
    def test_measured_heatmaps_only(self):
        rows = pp.recommend(limit=1000)
        self.assertEqual(rows[:5], pp.recommend())
        self.assertEqual([r["id"] for r in rows[:2]], ["FP150", "FP080"])
        self.assertNotIn("FP061", {r["id"] for r in rows})  # Large gap, two lightness drops.
        self.assertEqual(rows, sorted(rows, key=lambda r: (-r["min_gap"], r["max_cv_pct"], r["id"])))
        self.assertEqual(json.loads(json.dumps(rows, allow_nan=False)), rows)
        for row in rows:
            self.assertEqual(row["max_drops"], 0)
            self.assertEqual(row["colors"], 7)
            self.assertEqual(pp.info(row["key"])["id"], row["id"])
            self.assertEqual(pp.palette(row["key"], row["colors"]), pp.palette(row["id"]))

    def test_strict_mode_reports_the_benchmark_with_limits(self):
        rows = pp.recommend(plot="heatmap", colors=7, colorblind_safe=True)
        self.assertEqual([r["id"] for r in rows], ["FP150", "FP080", "FP138"])
        self.assertEqual(rows[0]["min_gap"], 18.06845)
        self.assertEqual(rows[0]["gap_view"], "tritan")
        self.assertEqual(pp.recommend(colorblind_safe=True, limit=1), rows[:1])
        for row in rows:
            self.assertTrue(row["lead_and_order"])
            self.assertIn("No accessibility guarantee", row["caveat"])

    def test_unknown_or_stale_results_are_skipped(self):
        with patch.object(pp, "info", side_effect=KeyError):
            self.assertEqual(pp.recommend(), [])
        with patch.object(pp, "info", return_value={"id": "FP080", "english": "Stale name"}):
            self.assertEqual(pp.recommend(), [])

    def test_unsupported_use_is_rejected(self):
        for kwargs in ({"plot": "scatter"}, {"colors": 5}, {"colors": 33},
                       {"colors": 7.0}, {"colors": None}, {"limit": 0}, {"limit": True}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                pp.recommend(**kwargs)
        with self.assertRaises(TypeError):
            pp.recommend(colorblind_safe="False")
