# BATCH-004 — Stage 8 Merge Evidence

- **PR:** [#286](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/286)
- **Branch:** `iqra/stage-008-eight-surahs-runner-20270102`
- **Exact PR head:** `246549daedde12f60e9cae5cc6b571ff304c5f40`
- **Base before merge:** `f8b610c97375ac164bfcb407cb812f49ef890b94`
- **Merged at:** 2027-01-02T09:10:21Z
- **Merge commit / main read-back:** `207bd72f6e14cf34aeebf2aa13209dd9ddf446d9`
- **Exact-head checks:** 13/13 SUCCESS; mergeable true; review threads 0. No formal approval is claimed.

## Runner source gate

- Tanzil Uthmani 1.1 pinned URL: `https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&tatweel=true&agree=true`
- Expected SHA-256: `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`
- Actual SHA-256: `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`
- Download size: 1,396,684 bytes.
- GitHub Actions run: `53276333369`; artifact ID: `18456314987`; artifact digest: `sha256:9b7eea444c3dd211929fdd10774419166eacc46c6b41fd09457b3f86c65fdf0`.
- Result: VERIFIED; 57 records generated and written. Raw source was not committed.

## Complete Surah read-back

| Surah | Ayahs | Read-back |
|---|---:|---|
| An-Nas (114) | 6 | PASS |
| Al-Masad (111) | 5 | PASS |
| Al-Kafirun (109) | 6 | PASS |
| Al-Ma'un (107) | 7 | PASS |
| Al-Fil (105) | 5 | PASS |
| Al-Humazah (104) | 9 | PASS |
| At-Takathur (102) | 8 | PASS |
| Al-Qari'ah (101) | 11 | PASS |
| **Total** | **57** | **PASS** |

Main tree contains exactly 57 new files in the eight authorized Surah groups. Sample records from all eight Surahs were read back: canonical IDs/verse keys, pinned artifact hash present, `verification.verified=false`, and no question fields. Exact-head headless validation and IQRA learning-record validation passed.

## Verification boundary and accounting

- All 57 imported records remain unverified; no quiz questions were created.
- Master register after reconciliation: 86 merged ayahs, 7 human-verified ayahs, 6,150 remaining ayahs.
- Mother PR #53 remains OPEN / DRAFT / UNMERGED and was not changed.

**BISMILLAH FIRST. TRUTH ALWAYS. GITHUB PROVES.**
