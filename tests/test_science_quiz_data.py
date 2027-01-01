"""Structural validation for the independent Science quiz bank."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "science-quiz.json"

class ScienceQuizDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(DATA.read_text(encoding="utf-8"))

    def test_order_and_unique_ids(self):
        self.assertEqual([q["id"] for q in self.rows], [f"science_{i:02d}" for i in range(1, 6)])
        self.assertEqual(len({q["id"] for q in self.rows}), 5)

    def test_four_unique_options_and_explanations(self):
        for q in self.rows:
            self.assertEqual(len(q["options"]), 4)
            self.assertEqual(len(set(q["options"])), 4)
            self.assertIn(q["correct"], q["options"])
            self.assertTrue(q["category"].strip())
            self.assertTrue(q["trap_reason"].strip())
            self.assertTrue(q["trick"].strip())

    def test_owner_approved_feature_allocation(self):
        allocation = (ROOT / "docs" / "batches" / "B019.md").read_text(encoding="utf-8")
        self.assertIn("DAI-0903 (origin Batch: B019)", allocation)
        self.assertIn("DAI-0903-WP01", allocation)
