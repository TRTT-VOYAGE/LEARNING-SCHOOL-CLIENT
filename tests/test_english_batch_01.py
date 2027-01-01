"""English Quiz Batch 1 answer-key regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
ANS=["goes","wrote","quick","an","in"]
class EnglishBatch01Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_batch_01_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[:5]],ANS)
if __name__=="__main__":unittest.main()
