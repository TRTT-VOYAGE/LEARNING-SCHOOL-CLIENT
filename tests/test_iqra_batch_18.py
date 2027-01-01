"""Source-verified IQRA Batch 18: questions 86-90."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/iqra-batches/018.json"
MANIFEST = ROOT / "data/iqra-batches/index.json"
EXPECTED_IDS = ["iqra_02_86","iqra_02_87","iqra_02_88","iqra_02_89","iqra_02_90"]

class IQRA18Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = json.loads(DATA.read_text(encoding="utf-8"))
        cls.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_exactly_five_sequential_questions(self):
        self.assertEqual(len(self.rows), 5)
        self.assertEqual([q["id"] for q in self.rows], EXPECTED_IDS)

    def test_each_question_is_source_verified(self):
        for q in self.rows:
            with self.subTest(question=q["id"]):
                self.assertIs(q["verified"], True)
                self.assertTrue(q["verified_at"])
                self.assertTrue(q["source_url"].startswith("https://quran.com/bn/al-baqarah/"))
                self.assertIn("Quran.com", q["source_translation"])
                verse = int(q["surah"].split(":")[1].rstrip(")"))
                self.assertTrue(q["source_url"].endswith("/" + str(verse)))

    def test_mcq_structure_and_answer_key(self):
        for q in self.rows:
            with self.subTest(question=q["id"]):
                self.assertTrue(q["question"].strip())
                self.assertEqual(len(q["options"]), 4)
                self.assertEqual(len(set(q["options"])), 4)
                self.assertIn(q["correct"], q["options"])
                self.assertTrue(q["trap_reason"].strip())
                self.assertTrue(q["trick"].strip())

    def test_manifest_registers_this_separate_file(self):
        entries = [x for x in self.manifest["batches"] if x["batch"] == 18]
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0]["path"], "data/iqra-batches/018.json")
        self.assertEqual(entries[0]["first_id"], 86)
        self.assertEqual(entries[0]["last_id"], 90)

if __name__ == "__main__":
    unittest.main()
