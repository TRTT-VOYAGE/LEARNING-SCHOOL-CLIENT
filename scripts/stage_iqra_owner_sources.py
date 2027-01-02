#!/usr/bin/env python3
"""One-pass pinned IQRA source download, Owner-boundary reconciliation, 99-Surah staging."""
from __future__ import annotations
import hashlib, json, pathlib, shutil, urllib.request
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor

TANZIL_URL = "https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&tatweel=true&agree=true"
TANZIL_SHA = "22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc"
TANZIL_SIZE = 1396684
QURANENC = "https://quranenc.com/api/v1/translation/sura/bengali_zakaria/{}"
QURANENC_MANIFEST_SHA = "a532b251aec1fbe8e0201bc96e35df356de9e673fb99079e3d95868a3a2cc458"
BASMALA = "بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ"
OUT = pathlib.Path("iqra-source-staging")
EVIDENCE = pathlib.Path("iqra-source-staging-evidence.json")
REGISTER = pathlib.Path("data/iqra-master-register.json")
AYAH_DIR = pathlib.Path("data/iqra-ayahs")
HEADERS = {"User-Agent": "TRTT-IQRA-Owner-Staging/1.0", "Accept": "application/json,text/plain"}

def get(url):
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=120) as response:
        raw, final = response.read(), response.geturl()
    if not raw:
        raise RuntimeError("empty response: " + url)
    return raw, final

def parse_tanzil(raw):
    rows = {}
    for line_no, line in enumerate(raw.decode("utf-8-sig").splitlines(), 1):
        if not line or line.startswith("#"):
            continue
        parts = line.split("|", 2)
        if len(parts) != 3:
            raise RuntimeError(f"bad Tanzil row {line_no}")
        surah, ayah, text = int(parts[0]), int(parts[1]), parts[2]
        if surah not in rows:
            rows[surah] = {}
        if ayah in rows[surah] or not text:
            raise RuntimeError(f"duplicate/empty Tanzil row {surah}:{ayah}")
        rows[surah][ayah] = text
    return rows

def count_for(register):
    return {int(row["number"]): int(row.get("total_ayahs", row.get("ayah_count", 0)))
            for row in register.get("surahs", [])}

def reconstruct_record(surah, ayah, record):
    # Compare the exact source line with the record's stored representation.
    # Owner-corrected records store Basmala separately; untouched legacy records
    # retain the full original line in text_arabic. Do not silently rewrite either.
    text = record.get("text_arabic", "")
    basmala = record.get("basmala_arabic", "")
    if basmala:
        if ayah != 1 or surah in (1, 9) or basmala != BASMALA:
            raise RuntimeError(f"invalid separate Basmala field at {surah}:{ayah}")
        return basmala + " " + text, "separate"
    return text, "inline-or-ayah"

def main():
    ev = {
        "schema": "trtt-iqra-owner-source-staging/v2",
        "started_utc": datetime.now(timezone.utc).isoformat(),
        "download_policy": "one Tanzil download and one request per QuranEnc Surah endpoint; no retries",
        "basmala_policy": "separate field; exception 1:1 where Basmala is the Ayah",
        "status": "BLOCKED",
        "staged_surah_files": 0,
        "previous_ayahs_checked": 0
    }
    try:
        register = json.loads(REGISTER.read_text(encoding="utf-8"))
        counts = count_for(register)
        old = {n for n in range(1, 115) if any(AYAH_DIR.glob(f"{n:03d}-*.json"))}
        if len(old) != 15:
            raise RuntimeError(f"expected exactly 15 previously imported Surahs, found {len(old)}")
        remaining = set(range(1, 115)) - old
        if len(remaining) != 99:
            raise RuntimeError(f"expected 99 remaining Surahs, found {len(remaining)}")

        # Exactly one complete Tanzil download; verify bytes before parsing.
        tanzil_raw, tanzil_final = get(TANZIL_URL)
        tanzil_sha = hashlib.sha256(tanzil_raw).hexdigest()
        if tanzil_sha != TANZIL_SHA or len(tanzil_raw) != TANZIL_SIZE:
            raise RuntimeError(f"Tanzil pinned hash/size mismatch: {tanzil_sha}/{len(tanzil_raw)}")
        tanzil_rows = parse_tanzil(tanzil_raw)
        if set(tanzil_rows) != set(range(1, 115)):
            raise RuntimeError("Tanzil does not contain exactly 114 Surahs")
        for n in range(1, 115):
            if len(tanzil_rows[n]) != counts[n] or set(tanzil_rows[n]) != set(range(1, counts[n] + 1)):
                raise RuntimeError(f"Tanzil ayah catalogue mismatch in Surah {n}")

        # Exactly one download per QuranEnc Surah endpoint (114 total).
        def qfetch(n):
            raw, final = get(QURANENC.format(n))
            return n, raw, final, len(raw), hashlib.sha256(raw).hexdigest()
        with ThreadPoolExecutor(max_workers=6) as pool:
            qrows = sorted(pool.map(qfetch, range(1, 115)), key=lambda row: row[0])
        manifest = "".join(f"{n}:{size}:{sha}\n" for n, raw, final, size, sha in qrows).encode()
        quranenc_manifest_sha = hashlib.sha256(manifest).hexdigest()
        if quranenc_manifest_sha != QURANENC_MANIFEST_SHA:
            raise RuntimeError(f"QuranEnc pinned ordered manifest mismatch: {quranenc_manifest_sha}")

        # Compare all 86 existing ayahs as separate text + Basmala fields.
        checked = []
        for n in sorted(old):
            for path in sorted(AYAH_DIR.glob(f"{n:03d}-*.json")):
                rec = json.loads(path.read_text(encoding="utf-8"))
                a = int(rec["ayah_number"])
                source_text = tanzil_rows[n].get(a)
                if source_text is None:
                    raise RuntimeError(f"missing Tanzil row {n}:{a}")
                reconstructed, storage_form = reconstruct_record(n, a, rec)
                if reconstructed != source_text:
                    raise RuntimeError(
                        f"EXISTING_RECORD_MISMATCH {path} at {n}:{a}: "
                        f"reconstructed_exact_match={reconstructed == source_text}, "
                        f"storage_form={storage_form}"
                    )
                checked.append(f"{n:03d}:{a:03d}")
        if len(checked) != 86 or len(set(checked)) != 86:
            raise RuntimeError(f"expected 86 unique existing ayahs to reconcile, found {len(checked)}")

        # Stage only the 99 not-yet-imported Surahs. No files for the previous 15.
        shutil.rmtree(OUT, ignore_errors=True)
        OUT.mkdir(parents=True, exist_ok=False)
        for n, raw, final, size, sha in qrows:
            if n not in remaining:
                continue
            payload = json.loads(raw.decode("utf-8"))
            item = {
                "schema": "trtt-iqra-surah-staging/v1",
                "surah_number": n,
                "expected_ayah_count": counts[n],
                "sources": {
                    "tanzil": {"edition": "Uthmani 1.1", "url": TANZIL_URL, "artifact_sha256": tanzil_sha},
                    "quranenc": {
                        "translation_key": "bengali_zakaria", "version": "1.1.1",
                        "release_date": "2021-05-22", "url": final, "byte_size": size, "sha256": sha
                    }
                },
                "ayahs": [{"ayah_number": a, "text_arabic": tanzil_rows[n][a]}
                          for a in range(1, counts[n] + 1)],
                "quranenc_payload": payload,
                "verification": {"verified": False, "owner_review": "PENDING", "merge_authorization": "PENDING"}
            }
            (OUT / f"{n:03d}.json").write_text(
                json.dumps(item, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
        staged_files = sorted(OUT.glob("*.json"))
        staged_numbers = [int(path.stem) for path in staged_files]
        all_staged_verified_false = all(
            json.loads(path.read_text(encoding="utf-8"))["verification"]["verified"] is False
            for path in staged_files
        )
        if not all_staged_verified_false:
            raise RuntimeError("one or more staged Surahs has verified != false")
        if len(staged_files) != 99 or set(staged_numbers) != remaining:
            raise RuntimeError("staging must contain exactly the 99 remaining Surah JSON files")
        if set(staged_numbers) & old:
            raise RuntimeError("previously imported Surah leaked into staging")

        ev.update({
            "status": "PASS",
            "completed_utc": datetime.now(timezone.utc).isoformat(),
            "tanzil": {
                "download_count": 1, "final_url": tanzil_final, "byte_size": len(tanzil_raw),
                "sha256": tanzil_sha, "pinned_match": True
            },
            "quranenc": {
                "download_count": 114, "per_endpoint_download_count": 1, "version": "1.1.1",
                "release_date": "2021-05-22", "ordered_manifest_sha256": quranenc_manifest_sha,
                "pinned_manifest_match": True, "total_bytes": sum(row[3] for row in qrows)
            },
            "previous_surahs_excluded_from_staging": sorted(old),
            "previous_ayahs_checked": len(checked),
            "previous_ayahs_compared": len(checked),
            "previous_ayah_keys": checked,
            "staged_surah_numbers": sorted(remaining),
            "staged_surah_files": len(staged_files),
            "staged_ayahs": sum(counts[n] for n in remaining),
            "verified_flags_all_false": all_staged_verified_false,
            "main_modified": False,
            "mother_53_modified": False
        })
    except Exception as error:
        ev.update({
            "status": "BLOCKED",
            "error": f"{type(error).__name__}: {error}",
            "completed_utc": datetime.now(timezone.utc).isoformat()
        })
        shutil.rmtree(OUT, ignore_errors=True)
    EVIDENCE.write_text(json.dumps(ev, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(ev, ensure_ascii=False, indent=2))
    return 0 if ev["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
