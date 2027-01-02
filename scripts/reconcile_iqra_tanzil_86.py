#!/usr/bin/env python3
"""Reconcile the 86 imported IQRA ayahs against the already-pinned Tanzil source.

No network request is made here: the one-pass source bytes and manifest are already
preserved on main. The Owner's Basmala boundary is compared as a separate field.
"""
from __future__ import annotations
import datetime
import hashlib
import json
import pathlib
import sys
import unicodedata

SOURCE = pathlib.Path("docs/iqra/source-evidence/20270102/tanzil-uthmani-v1.1.txt")
MANIFEST = pathlib.Path("docs/iqra/source-evidence/20270102/SOURCE-MANIFEST.json")
AYAH_DIR = pathlib.Path("data/iqra-ayahs")
OUT = pathlib.Path("iqra-reconciliation-output")
BASMALA = "بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ"
EXPECTED_SHA = "22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc"
EXPECTED_SIZE = 1396684
EXPECTED_COUNT = 86

def codepoints(text):
    return [
        {"index": i, "char": char, "codepoint": f"U+{ord(char):04X}",
         "name": unicodedata.name(char, "UNNAMED")}
        for i, char in enumerate(text)
    ]

def parse_source(raw):
    rows = {}
    for line_no, line in enumerate(raw.decode("utf-8-sig").splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) != 3:
            raise RuntimeError(f"invalid Tanzil row {line_no}")
        key = (int(parts[0]), int(parts[1]))
        if key in rows or not parts[2]:
            raise RuntimeError(f"duplicate/empty Tanzil row {key}")
        rows[key] = parts[2]
    return rows

def reconstruct_record(surah, ayah, record):
    # Owner-corrected records store Basmala separately; untouched legacy records
    # retain their original complete source line. Compare the reconstructed bytes
    # exactly, without Unicode normalization or text rewriting.
    text = record.get("text_arabic", "")
    basmala = record.get("basmala_arabic", "")
    if basmala:
        if ayah != 1 or surah in (1, 9) or basmala != BASMALA:
            raise RuntimeError(f"invalid separate Basmala field at {surah}:{ayah}")
        return basmala + " " + text, "separate"
    return text, "inline-or-ayah"

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    started = datetime.datetime.now(datetime.timezone.utc).isoformat()
    raw = SOURCE.read_bytes()
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    sha = hashlib.sha256(raw).hexdigest()
    if sha != EXPECTED_SHA or len(raw) != EXPECTED_SIZE:
        raise RuntimeError(f"pinned source hash/size mismatch: {sha}/{len(raw)}")
    if manifest.get("sha256") != EXPECTED_SHA or manifest.get("expected_sha256") != EXPECTED_SHA:
        raise RuntimeError("source manifest SHA does not match the pinned SHA")
    if manifest.get("byte_size") != EXPECTED_SIZE or manifest.get("pinned_hash_match") is not True:
        raise RuntimeError("source manifest size/hash gate failed")

    canonical = parse_source(raw)
    paths = sorted(AYAH_DIR.glob("*.json"))
    if len(paths) != EXPECTED_COUNT:
        raise RuntimeError(f"expected exactly {EXPECTED_COUNT} existing ayah files, found {len(paths)}")

    results = []
    seen = set()
    for path in paths:
        record = json.loads(path.read_text(encoding="utf-8"))
        surah, ayah = int(record["surah_number"]), int(record["ayah_number"])
        key = (surah, ayah)
        if key in seen:
            raise RuntimeError(f"duplicate imported ayah key {surah}:{ayah}")
        seen.add(key)
        source_text = canonical.get(key)
        if source_text is None:
            raise RuntimeError(f"pinned Tanzil source missing {surah}:{ayah}")
        reconstructed, storage_form = reconstruct_record(surah, ayah, record)
        exact_match = reconstructed == source_text
        results.append({
            "path": str(path),
            "verse_key": f"{surah:03d}:{ayah:03d}",
            "match": exact_match,
            "storage_form": storage_form,
            "actual_text_arabic": record.get("text_arabic", ""),
            "actual_basmala_arabic": record.get("basmala_arabic", ""),
            "reconstructed_source_line": reconstructed,
            "canonical_source_line": source_text,
            "reconstructed_codepoints": codepoints(reconstructed),
            "canonical_codepoints": codepoints(source_text)
        })

    mismatches = [row for row in results if not row["match"]]
    report = {
        "schema": "trtt-iqra-86-owner-boundary-reconciliation/v1",
        "started_utc": started,
        "completed_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "status": "PASS" if len(results) == EXPECTED_COUNT and not mismatches else "MISMATCH",
        "source": {
            "publisher": manifest["publisher"],
            "edition": manifest["edition"],
            "source_url": manifest["source_url"],
            "download_count_in_original_evidence": manifest["download_count"],
            "source_reused_from_main": True,
            "byte_size": len(raw),
            "sha256": sha,
            "pinned_hash_match": True
        },
        "comparison_policy": {
            "comparison": "exact reconstructed stored line against Tanzil source line",
            "owner_corrected_records": "Basmala field + one space + text_arabic",
            "legacy_records": "text_arabic compared verbatim as stored",
            "exception": "1:1 where Basmala itself is the Ayah",
            "at_tawbah_opening_basmala": False,
            "unicode_normalization": "NONE; exact codepoint comparison"
        },
        "expected_records": EXPECTED_COUNT,
        "compared": len(results),
        "exact_matches": len(results) - len(mismatches),
        "mismatch_count": len(mismatches),
        "mismatches": [
            {
                "path": row["path"],
                "verse_key": row["verse_key"],
                "storage_form": row["storage_form"],
                "actual_text_arabic": row["actual_text_arabic"],
                "actual_basmala_arabic": row["actual_basmala_arabic"],
                "reconstructed_source_line": row["reconstructed_source_line"],
                "canonical_source_line": row["canonical_source_line"],
                "reconstructed_codepoints": row["reconstructed_codepoints"],
                "canonical_codepoints": row["canonical_codepoints"]
            }
            for row in mismatches
        ],
        "all_results": results,
        "main_modified": False,
        "ayah_records_modified": False,
        "verified_flags_modified": False,
        "staging_performed": False
    }
    output = OUT / "86-AYAH-RECONCILIATION-OWNER-BOUNDARY.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in report.items()
                      if key not in ("all_results", "mismatches")}, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS" else 1

if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"BLOCKED: {type(error).__name__}: {error}", file=sys.stderr)
        raise SystemExit(1)
