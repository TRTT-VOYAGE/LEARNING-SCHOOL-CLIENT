"""Regression coverage for IQRA Batch 5 (Al-Baqarah questions 21–25)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "iqra-quiz.json"
EXPECTED_IDS = [f"iqra_02_{number:02d}" for number in range(1, 26)]
EXPECTED_BATCH_05_ANSWERS = [
    "রূহুল কুদুস দ্বারা",
    "তা অবিশ্বাস করেছিল",
    "তাদের কৃতকর্ম",
    "জিবরাঈল",
    "তা নিজেদের পেছনে ফেলে দিয়েছিল",
]
EXPECTED_BATCH_05_REFERENCES = [
    "Al-Baqarah (2:87)",
    "Al-Baqarah (2:89)",
    "Al-Baqarah (2:95)",
    "Al-Baqarah (2:97)",
    "Al-Baqarah (2:101)",
]

class IqraBatch05DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = json.loads(DATA.read_text(encoding="utf-8"))

    def test_exact_twenty_five_ids_and_order(self):
        self.assertEqual([q["id"] for q in self.questions[:25]], EXPECTED_IDS)

    def test_batch_05_has_five_questions_and_four_unique_options_each(self):
        batch = self.questions[20:25]
        self.assertEqual(len(batch), 5)
        for q in batch:
            with self.subTest(question=q["id"]):
                self.assertEqual(len(q["options"]), 4)
                self.assertEqual(len(set(q["options"])), 4)
                self.assertIn(q["correct"], q["options"])
                self.assertTrue(q["question"].strip())
                self.assertTrue(q["trap_reason"].strip())
                self.assertTrue(q["trick"].strip())

    def test_batch_05_answer_key_and_verse_references(self):
        batch = self.questions[20:25]
        self.assertEqual([q["correct"] for q in batch], EXPECTED_BATCH_05_ANSWERS)
        self.assertEqual([q["surah"] for q in batch], EXPECTED_BATCH_05_REFERENCES)

if __name__ == "__main__":
    unittest.main()
