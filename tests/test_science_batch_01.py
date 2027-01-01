"""Science Quiz Batch 1 answer-key regression."""
import json
import unittest
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "science-quiz.json"
ANS = ["ক্লোরোপ্লাস্ট","H₂O","মঙ্গল","নিউটন","৪টি"]

class ScienceBatch01Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(DATA.read_text(encoding="utf-8"))

    def test_batch_01_answer_key(self):
        self.assertEqual([q["correct"] for q in self.rows], ANS)

if __name__ == "__main__":
    unittest.main()
