"""Fetch QuranEnc Bengali meaning at runtime; translation text is never persisted here."""
import json
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
CATALOGUE_PATH = ROOT / "data" / "surahs.json"
TRANSLATION_KEY = "bengali_zakaria"
TRANSLATION_VERSION = "1.1.1"
PUBLISHER = "QuranEnc.com"
TRANSLATOR = "Abu Bakr Zakaria"
API_URL_TEMPLATE = "https://quranenc.com/api/v1/translation/aya/bengali_zakaria/{surah_number}/{ayah_number}"


def _validate_coordinates(surah_number, ayah_number):
    if type(surah_number) is not int or type(ayah_number) is not int:
        raise ValueError("Surah and Ayah numbers must be integers")
    catalogue = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8"))
    rows = {row["number"]: row["ayah_count"] for row in catalogue["surahs"]}
    if surah_number not in rows or not 1 <= ayah_number <= rows[surah_number]:
        raise ValueError("Surah/Ayah coordinates are outside the approved catalogue")


def translation_url(surah_number, ayah_number):
    _validate_coordinates(surah_number, ayah_number)
    return API_URL_TEMPLATE.format(surah_number=surah_number, ayah_number=ayah_number)


def fetch_bengali_translation(surah_number, ayah_number, opener=None, timeout=20):
    """Return one unchanged QuranEnc translation and attribution metadata."""
    url = translation_url(surah_number, ayah_number)
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "TRTT-IQRA-Runtime/1.0"})
    open_url = opener or urlopen
    try:
        with open_url(request, timeout=timeout) as response:
            status = getattr(response, "status", 200)
            if status != 200:
                raise RuntimeError(f"QuranEnc returned HTTP {status}")
            payload = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError) as exc:
        raise RuntimeError(f"QuranEnc request failed: {exc}") from exc

    record = payload.get("result") if isinstance(payload, dict) else None
    if not isinstance(record, dict):
        raise ValueError("QuranEnc response must contain one result object")
    if str(record.get("sura")) != str(surah_number) or str(record.get("aya")) != str(ayah_number):
        raise ValueError("QuranEnc response coordinates do not match the requested verse")
    translation = record.get("translation")
    if not isinstance(translation, str) or not translation.strip():
        raise ValueError("QuranEnc returned an empty translation")
    footnotes = record.get("footnotes", "")
    if footnotes is not None and not isinstance(footnotes, str):
        raise ValueError("QuranEnc footnotes must be text")

    return {
        "verse_key": f"{surah_number:03d}:{ayah_number:03d}",
        "language": "bn",
        "translation": translation,
        "footnotes": footnotes or "",
        "publisher": PUBLISHER,
        "translator": TRANSLATOR,
        "version": TRANSLATION_VERSION,
        "translation_key": TRANSLATION_KEY,
        "source_url": url,
        "attribution": "Bengali Translation — Abu Bakr Zakaria, version 1.1.1; source: QuranEnc.com",
    }
