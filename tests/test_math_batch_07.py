"""Math Batch 7 regression: IDs 61–70."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"math-trap.json"
ANS=["৩৬","৩৬","১২","২৪ টাকা","৬০০ টাকা","১০০ টাকা","১৮","৩০০ মিটার","২ ঘণ্টা","১২৫ ঘনসেমি"]
class MathBatch07Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_70(self): self.assertEqual([q["id"] for q in self.rows[:70]],[f"math_{i:02d}" for i in range(1,71)])
 def test_batch_07_options_and_fields(self):
  for q in self.rows[60:70]:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["category"].strip());self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_batch_07_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[60:70]],ANS)
if __name__=="__main__":unittest.main()
