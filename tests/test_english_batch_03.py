"""English Quiz Batch 3 answer-key regression."""
import json,unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
ANS=["since","better","He said that he was tired.","successful","who"]
class EnglishBatch03Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_full_order_through_15(self): self.assertEqual([q["id"] for q in self.rows[:15]],[f"english_{i:02d}" for i in range(1,16)])
 def test_batch_03_answer_key(self): self.assertEqual([q["correct"] for q in self.rows[10:15]],ANS)
if __name__=="__main__":unittest.main()
