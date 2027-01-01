"""IQRA Batch 15 regression: IDs 71–75."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["নামায কায়িম করা, যাকাত দেওয়া এবং রুকূকারীদের সঙ্গে রুকূ করা","নিজে না মেনে অন্যদের সৎকাজের নির্দেশ দেওয়া","ধৈর্য ও সালাতের মাধ্যমে","তারা তাদের প্রতিপালকের সঙ্গে সাক্ষাৎ করবে এবং তাঁর কাছেই ফিরে যাবে","তাদের প্রতি আল্লাহর অনুগ্রহ"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(43,48)]
class Batch15Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_75(self): self.assertEqual([q["id"] for q in self.rows[:75]],[f"iqra_02_{i:02d}" for i in range(1,76)])
 def test_batch_questions(self):
  batch=self.rows[70:75];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[70:75]],ANS);self.assertEqual([q["surah"] for q in self.rows[70:75]],REFS)
if __name__=="__main__":unittest.main()
