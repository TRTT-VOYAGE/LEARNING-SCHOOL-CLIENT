"""IQRA Batch 17 regression: IDs 81–85."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"iqra-quiz.json"
ANS=["কিতাব ও ফুরকান","স্রষ্টার কাছে তাওবা করতে","আল্লাহকে প্রকাশ্যে না দেখা পর্যন্ত তারা বিশ্বাস করবে না","যাতে তারা কৃতজ্ঞতা প্রকাশ করে","মান্না ও সালওয়া"]
REFS=[f"Al-Baqarah (2:{n})" for n in range(53,58)]
class Batch17Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_85(self): self.assertEqual([q["id"] for q in self.rows[:85]],[f"iqra_02_{i:02d}" for i in range(1,86)])
 def test_batch_questions(self):
  batch=self.rows[80:85];self.assertEqual(len(batch),5)
  for q in batch:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_answer_key_and_references(self): self.assertEqual([q["correct"] for q in self.rows[80:85]],ANS);self.assertEqual([q["surah"] for q in self.rows[80:85]],REFS)
if __name__=="__main__":unittest.main()
