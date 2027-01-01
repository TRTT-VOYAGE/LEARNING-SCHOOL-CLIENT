"""IQRA Batch 8 regression: IDs 36–40."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=[
    "তারা আল্লাহ ও আখিরাতের প্রতি ঈমান এনেছে",
    "আল্লাহ ও মুমিনদের; বাস্তবে নিজেদের",
    "অন্তরে ব্যাধি আছে",
    "আমরা তো সংশোধনকারী",
    "তারাই ফাসাদ সৃষ্টিকারী, কিন্তু তা বোঝে না"
]
REFS=[
    "Al-Baqarah (2:8)",
    "Al-Baqarah (2:9)",
    "Al-Baqarah (2:10)",
    "Al-Baqarah (2:11)",
    "Al-Baqarah (2:12)"
]
class Batch8Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_40(self): self.assertEqual([q["id"] for q in self.rows[:40]],[f"iqra_02_{i:02d}" for i in range(1,41)])
 def test_batch_questions(self):
  rows=self.rows[35:40];self.assertEqual(len(rows),5)
  for q in rows:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[35:40]],ANS);self.assertEqual([q["surah"] for q in self.rows[35:40]],REFS)
if __name__=="__main__":unittest.main()
