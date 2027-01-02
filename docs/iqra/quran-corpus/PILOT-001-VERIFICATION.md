# IQRA Pilot 001 — Surah Al-Fatihah Source Verification

**Date:** 2027-01-02  
**Scope:** `001:001`–`001:007` only  
**State:** Source text cross-check PASS; QuranEnc runtime endpoints PASS; human review pending.

## Arabic source

- Publisher: Tanzil Project.
- Edition: Uthmani 1.1.
- Exact approved download URL: https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&tatweel=true&agree=true
- Source artifact SHA-256 (two identical downloads): `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`.
- Source artifact size: 1,396,684 bytes (from the verified source-integrity evidence).
- Independent comparison endpoint: `https://api.quran.com/api/v4/verses/by_chapter/1?fields=text_uthmani&per_page=10`.
- Result: all seven Tanzil verse strings matched Quran.com Uthmani strings exactly.

| Verse key | Per-verse UTF-8 SHA-256 | Cross-check |
|---|---|---|
| 001:001 | `1ad501ee473ec3953c6d669513e2ae2550ad333577aef0f156926b52f6972b61` | EXACT MATCH |
| 001:002 | `463f13295bc7d90e0ea221942d7b39359a137da8686420b58f63d0774eebda09` | EXACT MATCH |
| 001:003 | `29fdcd850fbbaf0e4b6bb93077b4fb2c6cdbcc2d8d1826a3b8f24131bc7621c5` | EXACT MATCH |
| 001:004 | `f19e0a517a68a043e08be6066abc107fff347f785c2ec1efe8b7364663923ee2` | EXACT MATCH |
| 001:005 | `c44ba775d0ba7689a0d97e83a27cd9b5d917cb569f98013518018b591b42c015` | EXACT MATCH |
| 001:006 | `e257cf2a178fab0948da4af9d74b8b6152ba03a5d8c0e7179f46203cd3864c39` | EXACT MATCH |
| 001:007 | `4a564d7b057f073d907a3faad63bd2b01eeee4c509d505e5ecf03ec803397eea` | EXACT MATCH |

## Bengali runtime source

- Publisher: QuranEnc.com.
- Translator: Abu Bakr Zakaria.
- Version: 1.1.1.
- Legacy key: `bengali_zakaria`.
- Endpoint template: `https://quranenc.com/api/v1/translation/aya/bengali_zakaria/{surah_number}/{ayah_number}`.
- Live results: HTTP 200 for `001:001`–`001:007`; each response returned matching Surah/Ayah coordinates and non-empty Arabic, translation and footnotes fields.
- No Bengali translation payload is stored in this repository. Runtime code returns the publisher, translator, version and source URL with the unchanged translation text.

## Verification boundary

- All seven record objects have `verification.verified: false`.
- Source equality, SHA-256 and API tests do not constitute human source review.
- Human Owner must review the source records before any `verified=true` transition.
- The one-time seven-record pilot does not authorize any other bundled ayah PR.
- Mother PR #53 remains untouched, OPEN / DRAFT / UNMERGED.


## Append-only project evidence

The PR lifecycle record is appended to `LOOP-STATE.md` and `docs/PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md`. This is documentation-only evidence; the Arabic source strings and their per-verse SHA-256 values are unchanged. Implementation head before the ledger checkpoint: `e5f666a3374369db8d0a8d3a4bdc13ba6fb02216`.
