"""IQRA Batch 12 regression: IDs 56–60."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["মৃত অবস্থা → জীবন → মৃত্যু → পুনরায় জীবন → আল্লাহর কাছে প্রত্যাবর্তন","সাতটি","সে পৃথিবীতে অশান্তি সৃষ্টি ও রক্তপাত ঘটাতে পারে","সকল বস্তুর নাম","আপনি যা শিক্ষা দিয়েছেন, তা ছাড়া আমাদের কোনো জ্ঞান নেই"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(28,33)]
class Batch12Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_60(self): self.assertEqual([q["id"] for q in self.rows[:60]],[f"iqra_02_{i:02d}" for i in range(1,61)])
 def test_batch_questions(self):
  batch=self.rows[55:60];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[55:60]],ANS);self.assertEqual([q["surah"] for q in self.rows[55:60]],REFS)
if __name__=="__main__":unittest.main()
