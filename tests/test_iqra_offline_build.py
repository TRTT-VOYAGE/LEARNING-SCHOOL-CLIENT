from __future__ import annotations
import json, tempfile, unittest, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_iqra_offline_corpus import BASMALA, EXPECTED_AYAHS, EXPECTED_SHA256, build_corpus

class OfflineCorpusBuildTests(unittest.TestCase):
    def build(self, output):
        return build_corpus(ROOT / "docs/iqra/source-evidence/20270102/tanzil-uthmani-v1.1.txt",
                            ROOT / "data/surahs.json", output)
    def test_builds_all_114_surahs_and_6236_ayahs_from_pinned_tanzil_bytes(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "iqra-reader.json"
            corpus = self.build(output)
            loaded = json.loads(output.read_text(encoding="utf-8"))
        self.assertEqual(corpus["source"]["sha256"], EXPECTED_SHA256)
        self.assertEqual(corpus["total_surahs"], 114)
        self.assertEqual(corpus["total_ayahs"], EXPECTED_AYAHS)
        self.assertEqual(len(loaded["surahs"]), 114)
        self.assertEqual(sum(s["ayah_count"] for s in loaded["surahs"]), 6236)
        self.assertFalse(loaded["verification"]["verified"])
        self.assertTrue(all(not verse["verification"]["verified"] for surah in loaded["surahs"] for verse in surah["verses"]))
    def test_basmala_is_separate_except_fatiha_and_tawbah(self):
        with tempfile.TemporaryDirectory() as temp:
            corpus = self.build(Path(temp) / "reader.json")
        surahs = {s["number"]: s for s in corpus["surahs"]}
        self.assertIsNone(surahs[1]["basmala_arabic"])
        self.assertEqual(surahs[1]["verses"][0]["display_text_arabic"], BASMALA)
        self.assertEqual(surahs[2]["basmala_arabic"], BASMALA)
        self.assertNotIn(BASMALA, surahs[2]["verses"][0]["display_text_arabic"])
        self.assertIsNone(surahs[9]["basmala_arabic"])
        self.assertEqual(surahs[95]["basmala_arabic"], "بِّسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ")
        self.assertEqual(surahs[95]["verses"][0]["display_text_arabic"], "وَٱلتِّينِ وَٱلزَّيْتُونِ")
        self.assertEqual(surahs[114]["basmala_arabic"], BASMALA)
    def test_raw_tanzil_verse_text_is_preserved_verbatim(self):
        raw = {}
        for line in (ROOT / "docs/iqra/source-evidence/20270102/tanzil-uthmani-v1.1.txt").read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#"):
                continue
            surah, ayah, text = line.split("|", 2)
            raw[(int(surah), int(ayah))] = text
        with tempfile.TemporaryDirectory() as temp:
            corpus = self.build(Path(temp) / "reader.json")
        for surah in corpus["surahs"]:
            for verse in surah["verses"]:
                self.assertEqual(verse["text_arabic"], raw[(surah["number"], verse["ayah_number"])])

if __name__ == "__main__":
    unittest.main()
