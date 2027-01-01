"""IQRA Batch 9 regression: IDs 41–45."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=[
    "ঈমানদারদের",
    "আমরা ঈমান এনেছি",
    "তাদের অবাধ্যতা/সীমালঙ্ঘনে বিভ্রান্তের মতো ঘুরে বেড়ানো",
    "হিদায়াতের বিনিময়ে গোমরাহী",
    "আগুন"
]
REFS=[
    "Al-Baqarah (2:13)",
    "Al-Baqarah (2:14)",
    "Al-Baqarah (2:15)",
    "Al-Baqarah (2:16)",
    "Al-Baqarah (2:17)"
]
class Batch9Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_45(self): self.assertEqual([q["id"] for q in self.rows[:45]],[f"iqra_02_{i:02d}" for i in range(1,46)])
 def test_batch_questions(self):
  rows=self.rows[40:45];self.assertEqual(len(rows),5)
  for q in rows:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[40:45]],ANS);self.assertEqual([q["surah"] for q in self.rows[40:45]],REFS)
if __name__=="__main__":unittest.main()
