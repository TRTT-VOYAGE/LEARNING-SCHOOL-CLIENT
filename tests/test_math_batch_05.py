"""Math Batch 5 regression: IDs 41–50."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"math-trap.json"
ANS=["৪০০ টাকা","৯২০ টাকা","৩০","২০%","৩৬","১৫৪ বর্গসেমি","৯","৩/৫","২০","৬৪"]
class MathBatch05Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_50(self): self.assertEqual([q["id"] for q in self.rows[:50]],[f"math_{i:02d}" for i in range(1,51)])
 def test_batch_05_options_and_fields(self):
  for q in self.rows[40:50]:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["category"].strip());self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_batch_05_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[40:50]],ANS)
if __name__=="__main__":unittest.main()
