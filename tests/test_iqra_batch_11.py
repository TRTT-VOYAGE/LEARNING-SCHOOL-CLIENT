"""IQRA Batch 11 regression: IDs 51–55."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["এর অনুরূপ একটি সূরা এনে দিতে","মানুষ ও পাথর","নিচে নদী প্রবাহিত জান্নাতসমূহ","মশা অথবা তার চেয়েও ক্ষুদ্র কিছু","যারা অঙ্গীকার ভঙ্গ করে, সম্পর্ক ছিন্ন করে ও পৃথিবীতে অশান্তি সৃষ্টি করে"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(23,28)]
class Batch11Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_55(self): self.assertEqual([q["id"] for q in self.rows[:55]],[f"iqra_02_{i:02d}" for i in range(1,56)])
 def test_batch_questions(self):
  batch=self.rows[50:55];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[50:55]],ANS);self.assertEqual([q["surah"] for q in self.rows[50:55]],REFS)
if __name__=="__main__":unittest.main()
