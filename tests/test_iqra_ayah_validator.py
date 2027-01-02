import json
import tempfile
import unittest
from pathlib import Path

from scripts.validate_iqra_ayahs import validate_record, validate_directory


def fixture():
    return {
        "schema_version": 1,
        "id": "iqra-001-001",
        "verse_key": "001:001",
        "surah_number": 1,
        "ayah_number": 1,
        "source": {
            "edition": "Tanzil Quran Text (Uthmani) 1.1",
            "url": "https://tanzil.net/download/",
            "reference": "001:001",
            "text_sha256": "a" * 64,
            "artifact_sha256": "b" * 64,
        },
        "text_arabic": "بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ",
        "translation": {
            "mode": "runtime",
            "language": "bn",
            "publisher": "QuranEnc.com",
            "translator": "Abu Bakr Zakaria",
            "version": "1.1.1",
            "translation_key": "bengali_zakaria",
            "api_url_template": "https://quranenc.com/api/v1/translation/aya/bengali_zakaria/{surah_number}/{ayah_number}",
        },
        "verification": {"verified": False, "reviewed_by": "", "reviewed_at": "", "evidence_url": ""},
    }


class ValidatorTests(unittest.TestCase):
    def test_valid_runtime_only_unverified_record(self):
        self.assertEqual(validate_record(fixture()), [])

    def test_rejects_noncanonical_verse_key(self):
        record = fixture()
        record["verse_key"] = "1:1"
        self.assertIn("verse_key must equal 001:001", validate_record(record))

    def test_rejects_runtime_translation_payload_in_repository(self):
        record = fixture()
        record["translation"]["text"] = "বাংলা অনুবাদ"
        self.assertIn("runtime translation text must not be stored in the repository", validate_record(record))

    def test_rejects_wrong_runtime_api_key(self):
        record = fixture()
        record["translation"]["translation_key"] = "another_key"
        self.assertIn("runtime translation key must be bengali_zakaria", validate_record(record))

    def test_rejects_bad_fixture_with_answer_key_mismatch(self):
        record = fixture()
        record["question"] = {
            "prompt": "Fixture prompt",
            "options": ["A", "B", "C", "D"],
            "correct_option": "EXPLANATION TEXT, NOT AN OPTION",
        }
        self.assertIn("question.correct_option must exactly match one option", validate_record(record))

    def test_rejects_duplicate_options(self):
        record = fixture()
        record["question"] = {
            "prompt": "Fixture prompt",
            "options": ["A", "A", "C", "D"],
            "correct_option": "A",
        }
        self.assertIn("question.options must be unique", validate_record(record))

    def test_rejects_out_of_range_ayah(self):
        record = fixture()
        record["ayah_number"] = 8
        record["verse_key"] = "001:008"
        record["id"] = "iqra-001-008"
        self.assertIn("Surah/Ayah coordinates are outside the approved catalogue", validate_record(record))

    def test_rejects_verified_without_human_review_evidence(self):
        record = fixture()
        record["verification"]["verified"] = True
        self.assertIn("verified=true requires reviewer, timestamp and evidence_url", validate_record(record))

    def test_directory_rejects_duplicate_verse_keys(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            first = fixture()
            second = fixture()
            second["id"] = "iqra-001-002"
            second["ayah_number"] = 2
            second["verse_key"] = "001:001"
            (directory / "001-001.json").write_text(json.dumps(first), encoding="utf-8")
            (directory / "001-002.json").write_text(json.dumps(second), encoding="utf-8")
            errors = validate_directory(directory)
            self.assertTrue(any("duplicate verse key" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
