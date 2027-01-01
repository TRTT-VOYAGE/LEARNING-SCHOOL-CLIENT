"""Regression coverage for IQRA Batch 4 (Al-Baqarah questions 16–20)."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "iqra-quiz.json"
EXPECTED_IDS = [f"iqra_02_{number:02d}" for number in range(1, 21)]
EXPECTED_BATCH_04_ANSWERS = [
    "আল্লাহ তাঁর তাওবা কবুল করেন",
    "তাদের কোনো ভয় থাকবে না এবং তারা চিন্তিতও হবে না",
    "ধৈর্য ও সালাতের মাধ্যমে",
    "বারোটি",
    "একটি গাভী যবেহ করার নির্দেশ",
]
EXPECTED_BATCH_04_REFERENCES = [
    "Al-Baqarah (2:37)",
    "Al-Baqarah (2:38)",
    "Al-Baqarah (2:45)",
    "Al-Baqarah (2:60)",
    "Al-Baqarah (2:67)",
]


class IqraBatch04DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = json.loads(DATA.read_text(encoding="utf-8"))

    def test_first_twenty_ids_and_order(self):
        self.assertEqual([q["id"] for q in self.questions[:20]], EXPECTED_IDS)

    def test_batch_04_has_five_questions_and_four_unique_options_each(self):
        batch = self.questions[15:20]
        self.assertEqual(len(batch), 5)
        for q in batch:
            with self.subTest(question=q["id"]):
                self.assertEqual(len(q["options"]), 4)
                self.assertEqual(len(set(q["options"])), 4)
                self.assertIn(q["correct"], q["options"])
                self.assertTrue(q["question"].strip())
                self.assertTrue(q["trap_reason"].strip())
                self.assertTrue(q["trick"].strip())

    def test_batch_04_answer_key_and_verse_references(self):
        batch = self.questions[15:20]
        self.assertEqual([q["correct"] for q in batch], EXPECTED_BATCH_04_ANSWERS)
        self.assertEqual([q["surah"] for q in batch], EXPECTED_BATCH_04_REFERENCES)


if __name__ == "__main__":
    unittest.main()
