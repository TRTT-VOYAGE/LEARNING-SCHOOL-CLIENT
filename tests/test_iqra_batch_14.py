"""IQRA Batch 14 regression: IDs 66–70."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["তাদের কোনো ভয় থাকবে না এবং তারা দুঃখিতও হবে না","তারা জাহান্নামের অধিবাসী হবে","আল্লাহর অনুগ্রহ","তা বিশ্বাস করতে, কারণ তা তাদের কাছে থাকা কিতাবের সত্যতা সমর্থন করে","সত্যকে মিথ্যার সঙ্গে মেশানো ও জেনে-শুনে সত্য গোপন করা"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(38,43)]
class Batch14Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_70(self): self.assertEqual([q["id"] for q in self.rows[:70]],[f"iqra_02_{i:02d}" for i in range(1,71)])
 def test_batch_questions(self):
  batch=self.rows[65:70];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[65:70]],ANS);self.assertEqual([q["surah"] for q in self.rows[65:70]],REFS)
if __name__=="__main__":unittest.main()
