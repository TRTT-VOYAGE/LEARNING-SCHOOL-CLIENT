"""Validate Math Trap IDs 1–40 and Batch 4 answer keys."""
import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"math-trap.json"
ANS=[
    "১,২০০ টাকা",
    "৪২",
    "১/২",
    "৬০ মিটার",
    "১০ লিটার",
    "১২ দিন",
    "৬৬",
    "১২,১০০ টাকা",
    "৬",
    "৬"
]
class MathBatch04Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_ids_and_order(self): self.assertEqual([q["id"] for q in self.rows[:40]],[f"math_{i:02d}" for i in range(1,41)])
 def test_batch_04_options_and_fields(self):
  for q in self.rows[30:40]:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["category"].strip());self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
 def test_batch_04_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[30:40]],ANS)
if __name__=="__main__":unittest.main()
