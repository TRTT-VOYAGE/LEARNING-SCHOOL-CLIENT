"""Fail-closed validator for IQRA ayah records and runtime translation metadata."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT / "data/surahs.json"
RECORDS = ROOT / "data/iqra-ayahs"
RUNTIME_API = "https://quranenc.com/api/v1/translation/aya/bengali_zakaria/{surah_number}/{ayah_number}"


def load_catalogue(path=CAT):
    payload = json.loads(path.read_text(encoding="utf-8"))
    rows = payload.get("surahs")
    if payload.get("total_surahs") != 114 or not isinstance(rows, list) or len(rows) != 114:
        raise ValueError("catalogue must contain exactly 114 Surahs")
    out = {}
    for row in rows:
        number, count = row.get("number"), row.get("ayah_count")
        if type(number) is not int or type(count) is not int or not 1 <= number <= 114 or count < 1 or number in out:
            raise ValueError("invalid or duplicate Surah metadata")
        out[number] = count
    if set(out) != set(range(1, 115)):
        raise ValueError("Surah numbers must be contiguous 1..114")
    return out


def _validate_question(question, errors):
    if not isinstance(question, dict):
        errors.append("question must be an object")
        return
    options = question.get("options")
    correct = question.get("correct_option")
    if not isinstance(question.get("prompt"), str) or not question["prompt"].strip():
        errors.append("question.prompt must be non-empty")
    if not isinstance(options, list) or len(options) != 4 or not all(isinstance(item, str) and item.strip() for item in options):
        errors.append("question.options must contain exactly four non-empty strings")
    elif len(set(options)) != 4:
        errors.append("question.options must be unique")
    if not isinstance(options, list) or correct not in options:
        errors.append("question.correct_option must exactly match one option")


def validate_record(record, expected_surah=None, expected_ayah=None, catalogue=None):
    errors = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    cat = catalogue or load_catalogue()
    required = (
        "schema_version", "id", "verse_key", "surah_number", "ayah_number",
        "source", "text_arabic", "translation", "verification",
    )
    for key in required:
        if key not in record:
            errors.append("missing required field: " + key)
    if errors:
        return errors

    if record["schema_version"] != 1:
        errors.append("schema_version must equal 1")
    surah, ayah = record["surah_number"], record["ayah_number"]
    valid_coordinates = (
        type(surah) is int and surah in cat
        and type(ayah) is int and 1 <= ayah <= cat.get(surah, 0)
    )
    if not valid_coordinates:
        errors.append("Surah/Ayah coordinates are outside the approved catalogue")
    else:
        expected_key = f"{surah:03d}:{ayah:03d}"
        expected_id = f"iqra-{surah:03d}-{ayah:03d}"
        if record["verse_key"] != expected_key:
            errors.append(f"verse_key must equal {expected_key}")
        if record["id"] != expected_id:
            errors.append(f"id must equal {expected_id}")
        if expected_surah is not None and surah != expected_surah:
            errors.append("record Surah does not match filename")
        if expected_ayah is not None and ayah != expected_ayah:
            errors.append("record ayah does not match filename")

    source = record["source"]
    source_fields = ("edition", "url", "reference", "text_sha256")
    if not isinstance(source, dict) or not all(isinstance(source.get(key), str) and source[key].strip() for key in source_fields):
        errors.append("source must include edition, url, reference and text_sha256")
    else:
        if not re.fullmatch(r"[0-9a-f]{64}", source["text_sha256"]):
            errors.append("source.text_sha256 must be a lowercase SHA-256 hex digest")
        if valid_coordinates and source["reference"] != f"{surah:03d}:{ayah:03d}":
            errors.append("source.reference must equal the canonical SSS:AAA key")
        artifact_hash = source.get("artifact_sha256")
        if artifact_hash is not None and (not isinstance(artifact_hash, str) or not re.fullmatch(r"[0-9a-f]{64}", artifact_hash)):
            errors.append("source.artifact_sha256 must be a lowercase SHA-256 hex digest")

    if not isinstance(record["text_arabic"], str) or not record["text_arabic"].strip():
        errors.append("text_arabic must be non-empty")

    translation = record["translation"]
    runtime_fields = ("language", "publisher", "translator", "version", "translation_key", "api_url_template")
    if not isinstance(translation, dict):
        errors.append("translation must be an object")
    elif translation.get("mode") == "runtime":
        if not all(isinstance(translation.get(key), str) and translation[key].strip() for key in runtime_fields):
            errors.append("runtime translation must include language, publisher, translator, version, translation_key and api_url_template")
        if translation.get("language") != "bn":
            errors.append("runtime translation language must be bn")
        if translation.get("publisher") != "QuranEnc.com":
            errors.append("runtime translation publisher must be QuranEnc.com")
        if translation.get("translation_key") != "bengali_zakaria":
            errors.append("runtime translation key must be bengali_zakaria")
        if translation.get("api_url_template") != RUNTIME_API:
            errors.append("runtime translation API template is not the approved verse endpoint")
        if "text" in translation or "translation_text" in translation:
            errors.append("runtime translation text must not be stored in the repository")
    elif isinstance(translation, dict) and "text" in translation:
        if not all(isinstance(translation.get(key), str) and translation[key].strip() for key in ("language", "edition", "text")):
            errors.append("inline translation must include language, edition and text")
    else:
        errors.append("translation.mode must be runtime or a valid legacy inline translation")

    if "question" in record:
        _validate_question(record["question"], errors)

    verification = record["verification"]
    if not isinstance(verification, dict) or type(verification.get("verified")) is not bool:
        errors.append("verification.verified must be a boolean")
    elif verification["verified"] and not all(
        isinstance(verification.get(key), str) and verification[key].strip()
        for key in ("reviewed_by", "reviewed_at", "evidence_url")
    ):
        errors.append("verified=true requires reviewer, timestamp and evidence_url")

    return errors


def validate_directory(directory=RECORDS, catalogue_path=CAT):
    catalogue = load_catalogue(catalogue_path)
    errors, ids, verse_keys = [], set(), set()
    if not directory.exists():
        return []
    for path in sorted(directory.glob("*.json")):
        match = re.fullmatch(r"(\d{3})-(\d{3})\.json", path.name)
        if not match:
            errors.append(f"{path}: filename must be SSS-AAA.json")
            continue
        surah, ayah = map(int, match.groups())
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
            continue
        errors.extend(f"{path}: {error}" for error in validate_record(record, surah, ayah, catalogue))
        if isinstance(record, dict):
            record_id = record.get("id")
            key = record.get("verse_key")
            if isinstance(record_id, str):
                if record_id in ids:
                    errors.append(f"{path}: duplicate record id {record_id}")
                ids.add(record_id)
            if isinstance(key, str):
                if key in verse_keys:
                    errors.append(f"{path}: duplicate verse key {key}")
                verse_keys.add(key)
    return errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--records", type=Path, default=RECORDS)
    parser.add_argument("--catalogue", type=Path, default=CAT)
    args = parser.parse_args()
    errors = validate_directory(args.records, args.catalogue)
    if errors:
        print("FAIL: IQRA ayah validation")
        print("\n".join("- " + error for error in errors))
        return 1
    print("PASS: IQRA ayah records satisfy schema, provenance, runtime translation and verification rules")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
