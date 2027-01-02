import json
import unittest

from iqra_translation import fetch_bengali_translation, translation_url


class FakeResponse:
    status = 200

    def __init__(self, payload):
        self.payload = json.dumps(payload, ensure_ascii=False).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        return False

    def read(self):
        return self.payload


class RuntimeTranslationTests(unittest.TestCase):
    def test_url_uses_legacy_verse_endpoint(self):
        self.assertEqual(
            translation_url(1, 1),
            "https://quranenc.com/api/v1/translation/aya/bengali_zakaria/1/1",
        )

    def test_returns_exact_translation_and_attribution_without_persisting(self):
        original = "রহমান, রহীম [১] আল্লাহ্‌র নামে [২]"
        payload = {"result": {
            "id": "1", "sura": "1", "aya": "1",
            "arabic_text": "Arabic field ignored",
            "translation": original,
            "footnotes": "source footnotes",
        }}
        seen = {}

        def opener(request, timeout):
            seen["url"] = request.full_url
            seen["timeout"] = timeout
            return FakeResponse(payload)

        result = fetch_bengali_translation(1, 1, opener=opener)
        self.assertEqual(seen["url"], "https://quranenc.com/api/v1/translation/aya/bengali_zakaria/1/1")
        self.assertEqual(result["translation"], original)
        self.assertEqual(result["footnotes"], "source footnotes")
        self.assertEqual(result["version"], "1.1.1")
        self.assertEqual(result["verse_key"], "001:001")

    def test_rejects_mismatched_coordinates(self):
        payload = {"result": {"sura": "1", "aya": "2", "translation": "বাংলা", "footnotes": ""}}
        with self.assertRaisesRegex(ValueError, "coordinates"):
            fetch_bengali_translation(1, 1, opener=lambda request, timeout: FakeResponse(payload))

    def test_rejects_empty_translation(self):
        payload = {"result": {"sura": "1", "aya": "1", "translation": "  ", "footnotes": ""}}
        with self.assertRaisesRegex(ValueError, "empty translation"):
            fetch_bengali_translation(1, 1, opener=lambda request, timeout: FakeResponse(payload))

    def test_rejects_out_of_range_ayah_before_network(self):
        called = []
        with self.assertRaises(ValueError):
            fetch_bengali_translation(1, 8, opener=lambda request, timeout: called.append(True))
        self.assertEqual(called, [])


if __name__ == "__main__":
    unittest.main()
