"""IQRA Batch 6 regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
IDS=[f"iqra_02_{i:02d}" for i in range(1,31)]
ANS=[
    "তারা যা গোপন করছিল",
    "আল্লাহ যা প্রকাশ করেছেন তা মুমিনদের জানানো নিয়ে",
    "শাস্তি লঘু করা হবে না এবং সাহায্যও পাবে না",
    "আল্লাহর অনুগ্রহ যাঁর ওপর চান নাযিল করেন—এ কারণে হিংসা",
    "ফাসিকরা"
]
REFS=[
    "Al-Baqarah (2:72)",
    "Al-Baqarah (2:76)",
    "Al-Baqarah (2:86)",
    "Al-Baqarah (2:90)",
    "Al-Baqarah (2:99)"
]
class Batch6Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_ids(self): self.assertEqual([q["id"] for q in self.rows[:30]],IDS)
 def test_five_questions(self):
  batch=self.rows[25:30]; self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4); self.assertEqual(len(set(q["options"])),4); self.assertIn(q["correct"],q["options"]); self.assertTrue(q["question"].strip()); self.assertTrue(q["trap_reason"].strip()); self.assertTrue(q["trick"].strip())
 def test_answer_key(self):
  batch=self.rows[25:30]; self.assertEqual([q["correct"] for q in batch],ANS); self.assertEqual([q["surah"] for q in batch],REFS)
if __name__=="__main__": unittest.main()
