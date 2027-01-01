"""IQRA Batch 13 regression: IDs 61–65."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["ফেরেশতাদেরকে বস্তুগুলোর নাম জানাতে","ইবলীস","নির্দিষ্ট গাছটির নিকটবর্তী হওয়া","শয়তান","কিছু বাণী"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(33,38)]
class Batch13Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_65(self): self.assertEqual([q["id"] for q in self.rows[:65]],[f"iqra_02_{i:02d}" for i in range(1,66)])
 def test_batch_questions(self):
  batch=self.rows[60:65];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[60:65]],ANS);self.assertEqual([q["surah"] for q in self.rows[60:65]],REFS)
if __name__=="__main__":unittest.main()
