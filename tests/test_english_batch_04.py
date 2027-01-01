"""English Quiz Batch 4 answer-key regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
ANS=["are","had started","Kind and generous","would have passed","hearing"]
class EnglishBatch04Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_20(self): self.assertEqual([q["id"] for q in self.rows[:20]],[f"english_{i:02d}" for i in range(1,21)])
 def test_batch_04_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[15:20]],ANS)
if __name__=="__main__":unittest.main()
