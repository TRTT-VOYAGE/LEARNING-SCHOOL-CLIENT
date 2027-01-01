"""Shared structural validation for the English quiz bank."""
import json
import unittest
from pathlib import Path
DATA=Path(__file__).resolve().parents[1]/"data"/"english-quiz.json"
class EnglishQuizDataTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads(DATA.read_text(encoding="utf-8"))
 def test_order_and_unique_ids(self):
  self.assertEqual([q["id"] for q in self.rows],[f"english_{i:02d}" for i in range(1,16)])
  self.assertEqual(len({q["id"] for q in self.rows}),15)
 def test_all_questions_have_four_unique_options_and_explanations(self):
  for q in self.rows:
   self.assertEqual(len(q["options"]),4);self.assertEqual(len(set(q["options"])),4);self.assertIn(q["correct"],q["options"]);self.assertTrue(q["trap_reason"].strip());self.assertTrue(q["trick"].strip())
if __name__=="__main__":unittest.main()
