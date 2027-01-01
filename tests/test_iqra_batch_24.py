"""Source-verified IQRA Batch 24: questions 116-120."""
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class IQRA24Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads((ROOT/"data/iqra-batches/024.json").read_text(encoding="utf-8")); cls.manifest=json.loads((ROOT/"data/iqra-batches/index.json").read_text(encoding="utf-8"))
 def test_exact_five_and_sequential_ids(self): self.assertEqual(len(self.rows),5); self.assertEqual([q["id"] for q in self.rows],["iqra_02_116","iqra_02_117","iqra_02_118","iqra_02_119","iqra_02_120"])
 def test_source_verified(self):
  for q in self.rows:
   with self.subTest(id=q["id"]):
    self.assertIs(q["verified"],True); self.assertTrue(q["verified_at"]); self.assertTrue(q["source_url"].startswith("https://quran.com/bn/al-baqarah/")); self.assertIn("Quran.com",q["source_translation"]); self.assertTrue(q["source_url"].endswith("/"+q["surah"].split(":")[1].rstrip(")")))
 def test_mcq_integrity(self):
  for q in self.rows:
   self.assertEqual(len(q["options"]),4); self.assertEqual(len(set(q["options"])),4); self.assertIn(q["correct"],q["options"]); self.assertTrue(q["trap_reason"].strip()); self.assertTrue(q["trick"].strip())
 def test_manifest_entry(self):
  x=[x for x in self.manifest["batches"] if x["batch"]==24]; self.assertEqual(len(x),1); self.assertEqual(x[0]["path"],"data/iqra-batches/024.json"); self.assertEqual((x[0]["first_id"],x[0]["last_id"]),(116,120))
if __name__=="__main__": unittest.main()
