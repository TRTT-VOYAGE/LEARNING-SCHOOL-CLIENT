import hashlib,json,unittest,tempfile
from pathlib import Path
from scripts.extract_iqra_stage_8 import EXPECTED_SHA256,SourceHashMismatch,build_records,parse_tanzil_rows,validate_catalogue,verify_source_bytes
class Stage8ExtractorTests(unittest.TestCase):
 def test_hash_gate_rejects_mismatch(self):
  with self.assertRaises(SourceHashMismatch):verify_source_bytes(b"not the pinned Tanzil artifact")
 def test_parser_skips_comments_and_non_numbered_basmala_rows(self):
  raw=b"# Tanzil notice\n101|0|NON_NUMBERED_BASMALA\n101|1|ARABIC_ONE\n101|2|ARABIC_TWO\n"
  self.assertEqual(parse_tanzil_rows(raw,{101:("Al-Qari'ah",2)})[101],{1:"ARABIC_ONE",2:"ARABIC_TWO"})
 def test_catalogue_must_match_requested_surah_identity_and_count(self):
  with tempfile.TemporaryDirectory() as tmp:
   p=Path(tmp)/'surahs.json';p.write_text(json.dumps({'surahs':[{'number':101,'name':\"Al-Qari'ah\",'ayah_count':11}]}),encoding='utf-8')
   validate_catalogue(p,{101:(\"Al-Qari'ah\",11)})
   p.write_text(json.dumps({'surahs':[{'number':101,'name':\"Al-Qari'ah\",'ayah_count':10}]}),encoding='utf-8')
   with self.assertRaisesRegex(ValueError,'catalogue mismatch'):validate_catalogue(p,{101:(\"Al-Qari'ah\",11)})
 def test_parser_rejects_duplicate_rows(self):
  with self.assertRaisesRegex(ValueError,"Duplicate Tanzil row"):parse_tanzil_rows(b"101|1|FIRST\n101|1|DUPLICATE\n",{101:("Al-Qari'ah",1)})
 def test_build_records_requires_complete_surah(self):
  with self.assertRaisesRegex(ValueError,"Incomplete Surah"):build_records(b"101|1|ARABIC_ONE\n",{101:("Al-Qari'ah",2)})
 def test_record_is_unverified_and_hashes_exact_text(self):
  r=json.loads(build_records(b"101|1|ARABIC_ONE\n",{101:("Al-Qari'ah",1)})["101-001.json"])
  self.assertFalse(r["verification"]["verified"]);self.assertEqual(r["source"]["artifact_sha256"],EXPECTED_SHA256)
  self.assertEqual(r["source"]["text_sha256"],hashlib.sha256(b"ARABIC_ONE").hexdigest());self.assertNotIn("question",r);self.assertNotIn("questions",r)
if __name__=="__main__":unittest.main()
