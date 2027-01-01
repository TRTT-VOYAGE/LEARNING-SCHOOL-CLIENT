"""IQRA Batch 10 regression: IDs 46–50."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=[
    "বধির, মূক ও অন্ধ",
    "অন্ধকার, বজ্রধ্বনি ও বিদ্যুৎ",
    "আলোতে চলত, অন্ধকারে থেমে যেত",
    "তাদের প্রতিপালকের, যিনি তাদের ও পূর্ববর্তীদের সৃষ্টি করেছেন",
    "ফলমূল, জীবিকা হিসেবে"
]
REFS=[
    "Al-Baqarah (2:18)",
    "Al-Baqarah (2:19)",
    "Al-Baqarah (2:20)",
    "Al-Baqarah (2:21)",
    "Al-Baqarah (2:22)"
]
class Batch10Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_50(self): self.assertEqual([q["id"] for q in self.rows[:50]],[f"iqra_02_{i:02d}" for i in range(1,51)])
 def test_batch_questions(self):
  rows=self.rows[45:50];self.assertEqual(len(rows),5)
  for q in rows:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[45:50]],ANS);self.assertEqual([q["surah"] for q in self.rows[45:50]],REFS)
if __name__=="__main__":unittest.main()
