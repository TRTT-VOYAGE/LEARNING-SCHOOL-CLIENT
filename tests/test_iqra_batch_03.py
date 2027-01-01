"""Validate the Al-Baqarah IQRA quiz dataset through Batch 3."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "iqra-quiz.json"
EXPECTED_IDS = [f"iqra_02_{number:02d}" for number in range(1, 16)]
EXPECTED_NEW_ANSWERS = [
    "সূরা আল-বাকারা (২৮৬ আয়াত)",
    "২টি — মুত্তাকি/মুমিন ও কাফির",
    "সূরা আল-বাকারা, ২৫৫ নং আয়াত",
    "মুত্তাকিদের (আল্লাহভীরুদের) জন্য",
    "হযরত আদম (আ.)",
]

class IqraBatch03DataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = json.loads(DATA.read_text(encoding="utf-8"))

    def test_exact_ids_and_order(self):
        self.assertEqual([q["id"] for q in self.questions[:15]], EXPECTED_IDS)

    def test_options_and_references(self):
        for q in self.questions:
            with self.subTest(question=q["id"]):
                self.assertTrue(q["surah"].strip())
                self.assertEqual(len(q["options"]), 4)
                self.assertEqual(len(set(q["options"])), 4)
                self.assertIn(q["correct"], q["options"])
                self.assertTrue(q["trap_reason"].strip())
                self.assertTrue(q["trick"].strip())

    def test_batch_03_answer_key(self):
        self.assertEqual(
            [q["correct"] for q in self.questions[10:15]],
            EXPECTED_NEW_ANSWERS,
        )

    def test_first_ruku_scope_is_two_groups(self):
        q = self.questions[11]
        self.assertEqual(q["surah"], "Al-Baqarah (2:1–7)")
        self.assertEqual(q["correct"], "২টি — মুত্তাকি/মুমিন ও কাফির")
        self.assertIn("৮ নম্বর আয়াত থেকে", q["trap_reason"])

if __name__ == "__main__":
    unittest.main()
