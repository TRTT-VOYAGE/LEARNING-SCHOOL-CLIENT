#!/usr/bin/env python3
"""Download official Quran source artifacts twice and compare byte-level SHA-256.

No source payload is committed. Only a JSON evidence report is emitted.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import tempfile
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

TANZIL_URL = (
    "https://tanzil.net/pub/download/index.php"
    "?quranType=uthmani&outType=txt-2&marks=true&sajdah=true"
    "&rub=true&tatweel=true&agree=true"
)
QURANENC_LIST_URL = (
    "https://quranenc.com/api/v1/translations/list?localization=bn"
)
QURANENC_KEY = "bengali_zakaria"
QURANENC_VERSION = "1.1.1"
EVIDENCE_PATH = pathlib.Path("iqra-source-evidence/source-integrity.json")
HEADERS = {"User-Agent": "TRTT-IQRA-Source-Integrity/1.0"}

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

def fetch(url: str, destination: pathlib.Path) -> dict:
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=90) as response:
        status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(f"HTTP {status} for {url}")
        final_url = response.geturl()
        content_disposition_name = response.headers.get_filename()
        data = response.read()
    if not data:
        raise RuntimeError(f"Empty download from {url}")
    destination.write_bytes(data)
    return {
        "requested_url": url,
        "final_url": final_url,
        "filename": content_disposition_name or pathlib.Path(urlparse(final_url).path).name or destination.name,
        "byte_size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }

def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={**HEADERS, "Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=45) as response:
        if getattr(response, "status", 200) != 200:
            raise RuntimeError(f"HTTP {response.status} for metadata URL {url}")
        return json.loads(response.read().decode("utf-8"))

def quranenc_metadata() -> dict:
    payload = fetch_json(QURANENC_LIST_URL)
    translations = payload.get("translations", payload.get("data", []))
    if isinstance(translations, dict):
        translations = list(translations.values())
    if not isinstance(translations, list):
        raise RuntimeError(f"Unexpected QuranEnc list response shape: keys={list(payload)[:20]}")
    matches = [
        item for item in translations
        if isinstance(item, dict)
        and item.get("key", item.get("translation_key")) == QURANENC_KEY
    ]
    if len(matches) != 1:
        sample = [
            {k: item.get(k) for k in ("key", "translation_key", "version", "title")}
            for item in translations[:8] if isinstance(item, dict)
        ]
        raise RuntimeError(
            f"Expected exactly one {QURANENC_KEY} record; found {len(matches)}; "
            f"response_keys={list(payload)[:20]}; sample={sample}"
        )
    item = matches[0]
    version = str(item.get("version", "")).strip()
    if version != QURANENC_VERSION:
        raise RuntimeError(
            f"QuranEnc version mismatch: expected {QURANENC_VERSION}, got {version or 'missing'}"
        )
    database_url = item.get("database_url")
    if not isinstance(database_url, str) or not database_url.startswith("https://"):
        raise RuntimeError("QuranEnc did not provide an HTTPS database_url for this version")
    return {
        "metadata_url": QURANENC_LIST_URL,
        "translation_key": QURANENC_KEY,
        "version": version,
        "last_update": item.get("last_update"),
        "title": item.get("title"),
        "database_url": database_url,
    }

def compare_downloads(url: str, directory: pathlib.Path, stem: str) -> dict:
    first = fetch(url, directory / f"{stem}-first.bin")
    second = fetch(url, directory / f"{stem}-second.bin")
    same_hash = first["sha256"] == second["sha256"]
    same_size = first["byte_size"] == second["byte_size"]
    return {
        "download_1": first,
        "download_2": second,
        "sha256_match": same_hash,
        "byte_size_match": same_size,
        "status": "VERIFIED" if same_hash and same_size else "BLOCKED",
    }

def main() -> int:
    EVIDENCE_PATH.parent.mkdir(parents=True, exist_ok=True)
    evidence = {
        "schema": "trtt-iqra-source-integrity/v1",
        "run_timestamp_utc": utc_now(),
        "verification_method": "two independent direct HTTPS downloads per pinned publisher URL; byte-level SHA-256 and size comparison",
        "browser_extraction_used": False,
        "raw_source_artifacts_committed": False,
        "derived_text_generated": False,
        "sources": {},
        "overall_status": "BLOCKED",
    }
    try:
        with tempfile.TemporaryDirectory(prefix="iqra-source-") as temp:
            work = pathlib.Path(temp)
            evidence["sources"]["tanzil_uthmani"] = {
                "publisher": "Tanzil Project",
                "edition": "Uthmani",
                "version": "1.1",
                "url": TANZIL_URL,
                "url_parameters": {
                    "quranType": "uthmani",
                    "outType": "txt-2",
                    "marks": "true (pause marks ON)",
                    "sajdah": "true (sajdah signs ON)",
                    "rub": "true (rub-el-hizb signs ON)",
                    "tatweel": "true (tatweel ON)",
                    "agree": "true (terms accepted)",
                },
                **compare_downloads(TANZIL_URL, work, "tanzil-uthmani-v1.1"),
            }

            try:
                qmeta_first = quranenc_metadata()
                qmeta_second = quranenc_metadata()
                if qmeta_first["version"] != qmeta_second["version"]:
                    raise RuntimeError("QuranEnc version changed between metadata reads")
                if qmeta_first["database_url"] != qmeta_second["database_url"]:
                    raise RuntimeError("QuranEnc database_url changed between metadata reads")
                qurl = qmeta_first["database_url"]
                evidence["sources"]["quranenc_bengali_zakaria"] = {
                    "publisher": "QuranEnc.com",
                    "translator": "Abu Bakr Zakaria",
                    "version": qmeta_first["version"],
                    "translation_key": QURANENC_KEY,
                    "metadata_url": QURANENC_LIST_URL,
                    "metadata_last_update": qmeta_first.get("last_update"),
                    "title": qmeta_first.get("title"),
                    "url": qurl,
                    **compare_downloads(qurl, work, "quranenc-bengali-zakaria-v1.1.1"),
                }
            except Exception as metadata_error:
                probe_url = (
                    f"https://quranenc.com/api/v1/translation/sura/{QURANENC_KEY}/1"
                )
                blocked = {
                    "publisher": "QuranEnc.com",
                    "translator": "Abu Bakr Zakaria",
                    "translation_key": QURANENC_KEY,
                    "expected_version": QURANENC_VERSION,
                    "metadata_url": QURANENC_LIST_URL,
                    "version": "NOT CONFIRMED",
                    "url": probe_url,
                    "status": "BLOCKED",
                    "reason": str(metadata_error),
                }
                try:
                    blocked["api_probe_downloads"] = compare_downloads(
                        probe_url, work, "quranenc-bengali-zakaria-sura-001-probe"
                    )
                    blocked["api_probe_status"] = blocked["api_probe_downloads"]["status"]
                except Exception as probe_error:
                    blocked["api_probe_error"] = f"{type(probe_error).__name__}: {probe_error}"
                evidence["sources"]["quranenc_bengali_zakaria"] = blocked

        statuses = [item["status"] for item in evidence["sources"].values()]
        evidence["overall_status"] = (
            "VERIFIED" if statuses == ["VERIFIED", "VERIFIED"] else "BLOCKED"
        )
    except Exception as exc:
        evidence["error"] = f"{type(exc).__name__}: {exc}"
        evidence["overall_status"] = "BLOCKED"
    evidence["completed_timestamp_utc"] = utc_now()
    EVIDENCE_PATH.write_text(
        json.dumps(evidence, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(evidence, ensure_ascii=False, indent=2))
    return 0 if evidence["overall_status"] == "VERIFIED" else 1

if __name__ == "__main__":
    raise SystemExit(main())
