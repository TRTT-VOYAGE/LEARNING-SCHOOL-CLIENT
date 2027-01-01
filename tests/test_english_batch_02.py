"""English Quiz Batch 2 answer-key regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
ANS=["children","The bridge was built in 1990.","contract","were","Neither of the answers is correct."]
class EnglishBatch02Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_10(self): self.assertEqual([q["id"] for q in self.rows[:10]],[f"english_{i:02d}" for i in range(1,11)])
 def test_batch_02_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[5:10]],ANS)
if __name__=="__main__":unittest.main()
