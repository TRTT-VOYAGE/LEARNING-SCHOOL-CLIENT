"""Validate the Owner-supplied TRTT-BONDU-QUIZ Math Trap JSON dataset."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "math-trap-questions.json"
EXPECTED_IDS = [f"math_{number:02d}" for number in range(1, 11)]
EXPECTED_ANSWERS = ["110", "110", "100", "1100", "1110", "748", "7225", "720", "11", "90"]


class MathTrapDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = json.loads(DATA.read_text(encoding="utf-8"))

    def test_exact_ten_stable_ids_and_order(self):
        self.assertEqual([q["id"] for q in self.questions], EXPECTED_IDS)

    def test_each_question_has_four_options_and_correct_answer(self):
        for question in self.questions:
            self.assertEqual(len(question["options"]), 4, question["id"])
            self.assertEqual(len(set(question["options"])), 4, question["id"])
            self.assertIn(question["correct"], question["options"], question["id"])
            for field in ("category", "question", "trap_reason", "trick"):
                self.assertTrue(question[field].strip(), f'{question["id"]}: {field}')

    def test_correct_answers_match_owner_supplied_key(self):
        self.assertEqual([q["correct"] for q in self.questions], EXPECTED_ANSWERS)

    def test_only_approved_plain_language_math_01_trick_is_present(self):
        self.assertEqual(
            self.questions[0]["trick"],
            "৪০ + ৬০ = ১০০, আর ৪ + ৬ = ১০; তাই মোট ১০০ + ১০ = ১১০।",
        )

if __name__ == "__main__":
    unittest.main()
