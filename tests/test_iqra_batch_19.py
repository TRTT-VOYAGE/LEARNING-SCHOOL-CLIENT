"""Source-verified IQRA Batch 19: questions 91-95."""
import json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
class IQRA19Tests(unittest.TestCase):
 @classmethod
 def setUpClass(cls): cls.rows=json.loads((ROOT/"data/iqra-batches/019.json").read_text(encoding="utf-8")); cls.manifest=json.loads((ROOT/"data/iqra-batches/index.json").read_text(encoding="utf-8"))
 def test_exact_five_and_sequential_ids(self): self.assertEqual(len(self.rows),5); self.assertEqual([q["id"] for q in self.rows],["iqra_02_91","iqra_02_92","iqra_02_93","iqra_02_94","iqra_02_95"])
 def test_source_verified(self):
  for q in self.rows:
   with self.subTest(id=q["id"]):
    self.assertIs(q["verified"],True); self.assertTrue(q["verified_at"]); self.assertTrue(q["source_url"].startswith("https://quran.com/bn/al-baqarah/")); self.assertIn("Quran.com",q["source_translation"]); self.assertTrue(q["source_url"].endswith("/"+q["surah"].split(":")[1].rstrip(")")))
 def test_mcq_integrity(self):
  for q in self.rows:
   self.assertEqual(len(q["options"]),4); self.assertEqual(len(set(q["options"])),4); self.assertIn(q["correct"],q["options"]); self.assertTrue(q["trap_reason"].strip()); self.assertTrue(q["trick"].strip())
 def test_manifest_entry(self):
  x=[x for x in self.manifest["batches"] if x["batch"]==19]; self.assertEqual(len(x),1); self.assertEqual(x[0]["path"],"data/iqra-batches/019.json"); self.assertEqual((x[0]["first_id"],x[0]["last_id"]),(91,95))
if __name__=="__main__": unittest.main()
