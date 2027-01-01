"""English Quiz Batch 5 answer-key regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
ANS=["than","is","Each of the players has a jersey.","adverse","at"]
class EnglishBatch05Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_25(self): self.assertEqual([q["id"] for q in self.rows[:25]],[f"english_{i:02d}" for i in range(1,26)])
 def test_batch_05_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[20:25]],ANS)
if __name__=="__main__":unittest.main()
