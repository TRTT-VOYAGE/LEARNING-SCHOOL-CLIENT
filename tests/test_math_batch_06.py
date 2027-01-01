"""Math Batch 6 regression: IDs 51–60."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"math-trap.json"
ANS=["৭","৫০ বর্গসেমি","৫৪০°","৬০ কিমি/ঘণ্টা","৪২","১২০","৯০০ টাকা","৩৬","২ ঘণ্টা","১,৫৪০ ঘনসেমি"]
class MathBatch06Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_60(self): self.assertEqual([q["id"] for q in self.rows[:60]],[f"math_{i:02d}" for i in range(1,61)])
 def test_batch_06_options_and_fields(self):
  for q in self.rows[50:60]:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["category"].strip());self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_batch_06_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[50:60]],ANS)
if __name__=="__main__":unittest.main()
