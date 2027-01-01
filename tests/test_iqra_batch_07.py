"""IQRA Batch 7 regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
IDS=[f"iqra_02_{i:02d}" for i in range(1,36)]
ANS=[
    "মৃতদের জীবিত করেন",
    "মিথ্যা আকাঙ্ক্ষা ও ধারণার ওপর",
    "যারা সামান্য মূল্য লাভ করতে চায়",
    "গণনাকৃত কয়েক দিন",
    "একে অন্যের রক্তপাত ও স্বজনদের বহিষ্কার"
]
REFS=[
    "Al-Baqarah (2:73)",
    "Al-Baqarah (2:78)",
    "Al-Baqarah (2:79)",
    "Al-Baqarah (2:80)",
    "Al-Baqarah (2:84)"
]
class Batch7Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_ids(self): self.assertEqual([q["id"] for q in self.rows[:35]],IDS)
 def test_five_questions(self):
  batch=self.rows[30:35]; self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4); self.assertEqual(len(set(q["options"])),4); self.assertIn(q["correct"],q["options"]); self.assertTrue(q["question"].strip()); self.assertTrue(q["trap_reason"].strip()); self.assertTrue(q["trick"].strip())
 def test_answer_key(self):
  batch=self.rows[30:35]; self.assertEqual([q["correct"] for q in batch],ANS); self.assertEqual([q["surah"] for q in batch],REFS)
if __name__=="__main__": unittest.main()
