import unittest
from scripts.validate_iqra_ayahs import validate_record
def fixture():
 return {"schema_version":1,"id":"iqra-001-001","surah_number":1,"ayah_number":1,
 "source":{"edition":"Owner-approved Quran edition (pin before first ayah PR)","url":"https://quran.com/1/1","reference":"1:1","text_sha256":"a"*64},
 "text_arabic":"بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ",
 "translation":{"language":"bn","edition":"Owner-approved Bengali translation (pin before first ayah PR)","text":"fixture"},
 "question":{"prompt":"Fixture prompt","options":["A","B","C","D"],"correct_option":"A"},
 "verification":{"verified":False,"reviewed_by":"","reviewed_at":"","evidence_url":""}}
class ValidatorTests(unittest.TestCase):
 def test_valid_unverified_record(self):self.assertEqual(validate_record(fixture()),[])
 def test_rejects_bad_fixture_with_answer_key_mismatch(self):
  r=fixture();r["question"]["correct_option"]="EXPLANATION TEXT, NOT AN OPTION"
  self.assertIn("question.correct_option must exactly match one option",validate_record(r))
 def test_rejects_duplicate_options(self):
  r=fixture();r["question"]["options"]=["A","A","C","D"];self.assertIn("question.options must be unique",validate_record(r))
 def test_rejects_out_of_range_ayah(self):
  r=fixture();r["ayah_number"]=8;r["id"]="iqra-001-008";self.assertIn("ayah_number is outside the selected Surah range",validate_record(r))
 def test_rejects_verified_without_evidence(self):
  r=fixture();r["verification"]["verified"]=True;self.assertIn("verified=true requires reviewer, timestamp and evidence_url",validate_record(r))
if __name__=="__main__":unittest.main()
