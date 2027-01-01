"""IQRA Batch 16 regression: IDs 76–80."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["কেউ অন্য কারও উপকারে আসতে পারবে না; সুপারিশ, ক্ষতিপূরণ বা সাহায্যও পাওয়া যাবে না","তাদের পুত্রসন্তান হত্যা করত এবং নারীদের জীবিত রাখত","সাগর বিভক্ত করা হয়েছিল; তাদের উদ্ধার করা হয় এবং ফেরাউনের লোকেরা ডুবে যায়","চল্লিশ রাত","তাদের ক্ষমা করেছিলেন, যাতে তারা কৃতজ্ঞ হয়"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(48,53)]
class Batch16Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_80(self): self.assertEqual([q["id"] for q in self.rows[:80]],[f"iqra_02_{i:02d}" for i in range(1,81)])
 def test_batch_questions(self):
  batch=self.rows[75:80];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[75:80]],ANS);self.assertEqual([q["surah"] for q in self.rows[75:80]],REFS)
if __name__=="__main__":unittest.main()
