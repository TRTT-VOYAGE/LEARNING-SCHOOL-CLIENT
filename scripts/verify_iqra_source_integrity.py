#!/usr/bin/env python3
"""Verify official Quran sources through repeated byte-exact runner downloads.

Raw publisher payloads are held only in a temporary directory. The only
persisted output is a provenance/hash evidence JSON file.
"""
from __future__ import annotations

import hashlib
import json
import pathlib
import re
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urlparse

TANZIL_URL = (
    "https://tanzil.net/pub/download/index.php"
    "?quranType=uthmani&outType=txt-2&marks=true&sajdah=true"
    "&rub=true&tatweel=true&agree=true"
)
QURANENC_DASHBOARD_URL = "https://quranenc.com/dashboard/"
QURANENC_API_TEMPLATE = (
    "https://quranenc.com/api/v1/translation/sura/bengali_zakaria/{sura}"
)
QURANENC_KEY = "bengali_zakaria"
QURANENC_VERSION = "1.1.1"
QURANENC_RELEASE_DATE = "2021-05-22"
EVIDENCE_PATH = pathlib.Path("iqra-source-evidence/source-integrity.json")
HEADERS = {"User-Agent": "TRTT-IQRA-Source-Integrity/1.0"}

class DashboardRows(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.row = None
        self.cell = None

    def handle_starttag(self, tag, attrs):
        if tag.lower() == "tr":
            self.row = []
        elif tag.lower() in ("td", "th") and self.row is not None:
            self.cell = []

    def handle_data(self, data):
        if self.cell is not None:
            self.cell.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in ("td", "th") and self.cell is not None:
            self.row.append(" ".join(" ".join(self.cell).split()))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.rows.append(self.row)
            self.row = None
            self.cell = None

def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")

def fetch(url: str, destination: pathlib.Path) -> dict:
    request = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(request, timeout=90) as response:
        status = getattr(response, "status", 200)
        if status != 200:
            raise RuntimeError(f"HTTP {status} for {url}")
        final_url = response.geturl()
        filename = response.headers.get_filename()
        data = response.read()
    if not data:
        raise RuntimeError(f"Empty download from {url}")
    destination.write_bytes(data)
    return {
        "requested_url": url,
        "final_url": final_url,
        "filename": filename or pathlib.Path(urlparse(final_url).path).name or destination.name,
        "byte_size": len(data),
        "sha256": hashlib.sha256(data).hexdigest(),
    }

def parse_dashboard_row(raw: bytes) -> list[str]:
    parser = DashboardRows()
    parser.feed(raw.decode("utf-8", errors="replace"))
    for row in parser.rows:
        joined = " | ".join(row)
        if QURANENC_KEY in joined:
            return row
    # Fail-closed fallback for a markup layout change; keep the exact row context.
    html = raw.decode("utf-8", errors="replace")
    at = html.find(QURANENC_KEY)
    if at >= 0:
        context = re.sub(r"\s+", " ", html[max(0, at - 1500):at + 3500])
        if QURANENC_VERSION in context and QURANENC_RELEASE_DATE in context:
            return [context]
    raise RuntimeError(f"QuranEnc dashboard has no row for {QURANENC_KEY}")

def quranenc_metadata(directory: pathlib.Path) -> dict:
    first = fetch(QURANENC_DASHBOARD_URL, directory / "quranenc-dashboard-1.html")
    second = fetch(QURANENC_DASHBOARD_URL, directory / "quranenc-dashboard-2.html")
    row_first = parse_dashboard_row(
        (directory / "quranenc-dashboard-1.html").read_bytes()
    )
    row_second = parse_dashboard_row(
        (directory / "quranenc-dashboard-2.html").read_bytes()
    )
    row_first_text = " | ".join(row_first)
    row_second_text = " | ".join(row_second)
    for row_text in (row_first_text, row_second_text):
        if QURANENC_VERSION not in row_text or QURANENC_RELEASE_DATE not in row_text:
            raise RuntimeError(
                f"QuranEnc dashboard row does not confirm {QURANENC_VERSION}/{QURANENC_RELEASE_DATE}: {row_text}"
            )
    return {
        "publisher": "QuranEnc.com",
        "translator": "Abu Bakr Zakaria",
        "translation_key": QURANENC_KEY,
        "version": QURANENC_VERSION,
        "release_date": QURANENC_RELEASE_DATE,
        "metadata_url": QURANENC_DASHBOARD_URL,
        "metadata_row_download_1": row_first,
        "metadata_row_download_2": row_second,
        "metadata_download_1": first,
        "metadata_download_2": second,
        "metadata_version_identity_match": True,
        "metadata_note": "Dashboard page contains dynamic counters; compare the exact key/version/release-date row, not whole-page bytes.",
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

def verify_quranenc_surah(sura: int, directory: pathlib.Path) -> dict:
    url = QURANENC_API_TEMPLATE.format(sura=sura)
    return {
        "sura": sura,
        "url": url,
        **compare_downloads(url, directory, f"quranenc-bengali-zakaria-sura-{sura:03d}"),
    }

def main() -> int:
    EVIDENCE_PATH.parent.mkdir(parents=True, exist_ok=True)
    evidence = {
        "schema": "trtt-iqra-source-integrity/v1",
        "run_timestamp_utc": utc_now(),
        "verification_method": "two independent direct HTTPS downloads per pinned source URL; byte-level SHA-256 and size comparison",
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

            quranenc = quranenc_metadata(work)
            quranenc["api_endpoint_template"] = QURANENC_API_TEMPLATE
            quranenc["surah_count_expected"] = 114
            quranenc["surah_downloads"] = []
            evidence["sources"]["quranenc_bengali_zakaria"] = quranenc

            # Each official API response is retained byte-for-byte in the
            # ephemeral runner only; all 114 surah URLs are fetched twice.
            with ThreadPoolExecutor(max_workers=6) as pool:
                results = list(pool.map(
                    lambda sura: verify_quranenc_surah(sura, work),
                    range(1, 115),
                ))
            quranenc["surah_downloads"] = results
            quranenc["surah_count_verified"] = len(results)
            quranenc["total_download_bytes_per_pass"] = sum(
                item["download_1"]["byte_size"] for item in results
            )
            manifest = "".join(
                f'{item["sura"]}:{item["download_1"]["byte_size"]}:'
                f'{item["download_1"]["sha256"]}\n'
                for item in results
            ).encode("utf-8")
            quranenc["ordered_surah_hash_manifest_sha256"] = hashlib.sha256(manifest).hexdigest()
            quranenc["status"] = (
                "VERIFIED"
                if len(results) == 114 and all(item["status"] == "VERIFIED" for item in results)
                else "BLOCKED"
            )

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
