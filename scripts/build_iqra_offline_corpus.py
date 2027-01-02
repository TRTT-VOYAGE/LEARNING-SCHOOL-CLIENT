#!/usr/bin/env python3
"""Build a read-only offline reader index from the exact pinned Tanzil source."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from typing import Any

EXPECTED_SHA256 = "22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc"
EXPECTED_BYTES = 1_396_684
EXPECTED_SURAHS = 114
EXPECTED_AYAHS = 6_236
BASMALA = "بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ"
BASMALA_FIRST_WORDS = {"بِسْمِ", "بِّسْمِ"}
BASMALA_REMAINING_WORDS = ("ٱللَّهِ", "ٱلرَّحْمَـٰنِ", "ٱلرَّحِيمِ")
SOURCE_URL = ("https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2"
              "&marks=true&sajdah=true&rub=true&tatweel=true&agree=true")

def build_corpus(source_path: Path, surah_metadata_path: Path, output_path: Path) -> dict[str, Any]:
    raw = source_path.read_bytes()
    actual_hash = hashlib.sha256(raw).hexdigest()
    if len(raw) != EXPECTED_BYTES or actual_hash != EXPECTED_SHA256:
        raise ValueError(f"BLOCKED: pinned Tanzil bytes mismatch; bytes={len(raw)} sha256={actual_hash}")
    metadata = json.loads(surah_metadata_path.read_text(encoding="utf-8"))
    surahs_meta = metadata.get("surahs", [])
    if metadata.get("total_surahs") != EXPECTED_SURAHS or len(surahs_meta) != EXPECTED_SURAHS:
        raise ValueError("BLOCKED: Surah metadata must contain exactly 114 entries")
    expected_counts = {int(item["number"]): int(item["ayah_count"]) for item in surahs_meta}
    if set(expected_counts) != set(range(1, 115)) or sum(expected_counts.values()) != EXPECTED_AYAHS:
        raise ValueError("BLOCKED: Surah metadata numbering/counts are invalid")
    rows = {number: [] for number in range(1, 115)}
    for line_number, line in enumerate(raw.decode("utf-8").splitlines(), start=1):
        if not line or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) != 3:
            raise ValueError(f"BLOCKED: malformed Tanzil row at line {line_number}")
        surah_number, ayah_number, text = int(parts[0]), int(parts[1]), parts[2]
        if surah_number not in rows or not text or ayah_number != len(rows[surah_number]) + 1:
            raise ValueError(f"BLOCKED: invalid/non-sequential Tanzil row at line {line_number}")
        rows[surah_number].append({
            "verse_key": f"{surah_number:03d}:{ayah_number:03d}",
            "ayah_number": ayah_number,
            "text_arabic": text,
            "display_text_arabic": text,
            "verification": {"verified": False},
        })
    if sum(map(len, rows.values())) != EXPECTED_AYAHS:
        raise ValueError(f"BLOCKED: expected 6,236 source ayahs, got {sum(map(len, rows.values()))}")
    names = {int(item["number"]): str(item["name"]) for item in surahs_meta}
    result_surahs = []
    for number in range(1, 115):
        verses = rows[number]
        if len(verses) != expected_counts[number]:
            raise ValueError(f"BLOCKED: Surah {number} count {len(verses)} != metadata {expected_counts[number]}")
        basmala = None
        if number not in (1, 9):
            first_text = verses[0]["text_arabic"]
            parts = first_text.split(" ", 4)
            if (len(parts) != 5 or parts[0] not in BASMALA_FIRST_WORDS
                    or tuple(parts[1:4]) != BASMALA_REMAINING_WORDS or not parts[4]):
                raise ValueError(f"BLOCKED: Surah {number} missing a recognized verbatim Basmala prefix")
            basmala = " ".join(parts[:4])
            verses[0]["display_text_arabic"] = parts[4]
            if not verses[0]["display_text_arabic"]:
                raise ValueError(f"BLOCKED: Surah {number} first ayah became empty after display split")
        result_surahs.append({
            "number": number, "name": names[number], "ayah_count": len(verses),
            "basmala_arabic": basmala, "verses": verses,
        })
    if rows[1][0]["text_arabic"] != BASMALA or rows[1][0]["display_text_arabic"] != BASMALA:
        raise ValueError("BLOCKED: Al-Fatihah 1:1 must remain the Basmala ayah")
    if result_surahs[8]["basmala_arabic"] is not None:
        raise ValueError("BLOCKED: At-Tawbah (Surah 9) must not display an opening Basmala")
    result = {
        "schema_version": 1,
        "source": {"publisher": "Tanzil Project", "edition": "Tanzil Quran Text (Uthmani), Version 1.1",
                   "url": SOURCE_URL, "sha256": actual_hash, "byte_size": len(raw), "text_is_verbatim": True},
        "total_surahs": EXPECTED_SURAHS, "total_ayahs": EXPECTED_AYAHS,
        "verification": {"verified": False,
                         "note": "Offline availability and structural checks are not human Quran-text verification."},
        "surahs": result_surahs,
    }
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(result, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return result

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    result = build_corpus(root / "docs/iqra/source-evidence/20270102/tanzil-uthmani-v1.1.txt",
                          root / "data/surahs.json", root / "dist/iqra-reader.json")
    print(f"PASS: Tanzil {result['source']['sha256']} · {result['total_surahs']} Surahs · {result['total_ayahs']} ayahs")
