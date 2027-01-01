"""Validate the full 30-question Math Trap dataset, including Batch 3."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "math-trap.json"
EXPECTED_IDS = [f"math_{number:02d}" for number in range(1, 31)]
EXPECTED_BATCH_03 = [
    "৩,০০০ টাকা", "৪% কমবে", "১৫০ মিটার", "১৪", "২৬",
    "৬ দিনে", "৪২", "৩০ বর্গসেমি", "৪", "২৯ দিনে",
]

class MathBatch03Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = json.loads(DATA.read_text(encoding="utf-8"))

    def test_exact_ids_and_order(self):
        self.assertEqual([q["id"] for q in self.questions[:30]], EXPECTED_IDS)

    def test_four_unique_options_and_answer_membership(self):
        for q in self.questions:
            with self.subTest(question=q["id"]):
                self.assertEqual(len(q["options"]), 4)
                self.assertEqual(len(set(q["options"])), 4)
                self.assertIn(q["correct"], q["options"])

    def test_batch_03_answer_key(self):
        self.assertEqual(
            [q["correct"] for q in self.questions[20:30]],
            EXPECTED_BATCH_03,
        )

    def test_required_explanation_fields(self):
        for q in self.questions:
            with self.subTest(question=q["id"]):
                for field in ("category", "question", "trap_reason", "trick"):
                    self.assertTrue(q[field].strip())

if __name__ == "__main__":
    unittest.main()
