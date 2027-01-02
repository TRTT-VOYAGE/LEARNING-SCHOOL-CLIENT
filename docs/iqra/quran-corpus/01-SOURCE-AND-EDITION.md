# QURAN-001 — Source and Edition Lock

**Decision state: SOURCE/EDITION APPROVED BY HUMAN OWNER on 2027-01-02.**
**Pilot corpus import: AUTHORIZED for Surah Al-Fatihah `001:001`–`001:007` only. Source integrity and seven-ayah cross-check are VERIFIED; all other corpus imports remain separately gated.**

## 1. Arabic master text — recommended candidate

| Field | Proposed value |
|---|---|
| Source / publisher | Tanzil Project |
| Text | Tanzil Quran Text — Uthmani |
| Version | 1.1 |
| Official download page | https://tanzil.net/download/ |
| Official text terms | https://tanzil.net/docs/Text_License |
| Release information | Official download page identifies Version 1.1 as the latest release and says it was published in February 2021. |
| Licence label | Creative Commons Attribution 3.0, with Tanzil's additional stated terms of use |
| Redistribution | Verbatim copying/distribution permitted under the source terms; **changing the Quran text is expressly prohibited**. |
| Required attribution | Preserve the complete Tanzil copyright/licence notice in every verbatim copy; identify Tanzil Project as source and link to https://tanzil.net/. |
| Update monitoring | Follow Tanzil updates and mailing-list notices for critical text updates. |

### Handling rule

- Owner approval recorded: Tanzil Project, Uthmani Version 1.1. Owner-selected export options (all ON): pause marks, sajdah signs, rub-el-hizb signs, and tatweel below superscript alefs. Exact pinned GET URL: `https://tanzil.net/pub/download/index.php?quranType=uthmani&outType=txt-2&marks=true&sajdah=true&rub=true&tatweel=true&agree=true`. Parameter map: `quranType=uthmani`; `outType=txt-2`; `marks=true` (pause marks ON); `sajdah=true` (sajdah signs ON); `rub=true` (rub-el-hizb ON); `tatweel=true` (tatweel ON); `agree=true` (terms accepted).
- Preserve the downloaded source text byte-for-byte; do not normalize Unicode, punctuation, diacritics, verse markers, whitespace, or orthography in the redistributed source artifact.
- Keep any parsed index, Surah/Ayah mapping, validation report, and application-specific metadata in separate files. Never rewrite the source text to fit an internal schema.
- The GitHub Actions runner downloads this exact pinned URL twice per run, computes SHA-256 and byte size independently, and requires identical hashes and sizes. Runtime evidence (source URL, all parameters, version, UTC timestamp, filenames, byte sizes, hashes, and comparison result) is uploaded as `iqra-source-integrity-evidence`. Exact-head runner proof: run `53223216688` on head `7eee4d4bd0d8fa34adebf2dc548a9314fb559107` returned **VERIFIED** for both downloads. Hashes and full per-Surah evidence are recorded in `source-integrity-summary.json` and the linked Actions artifact. Every subsequent PR head reruns this gate.
- The raw Tanzil payload is never normalized or transformed. Tanzil terms permit verbatim copies/distribution only; any later repository copy must preserve the full copyright/licence notice and attribution/link. This PR stores no raw source artifact.
- A future validator may inspect a read-only in-memory representation, but it must not emit a modified replacement of the Tanzil text.

## 2. Bengali meaning translation — recommended candidate

| Field | Proposed value |
|---|---|
| Publisher / source | Encyclopedia of the Noble Qur'an (QuranEnc.com) |
| Translation title | Bengali Translation — Abu Bakr Zakaria |
| Translator | Dr. Abu Bakr Muhammad Zakaria |
| Translation key | `bengali_zakaria` |
| Version | V1.1.1 |
| Last update shown by publisher | 2021-05-22 |
| Official Bengali page | https://quranenc.com/bn/browse/bengali_zakaria |
| Publisher terms | https://quranenc.com/en/home/about/terms-and-conditions |
| API documentation | https://quranenc.com/en/home/developers |

### Re-publication terms recorded from QuranEnc

QuranEnc states that translation content may be downloaded and re-published subject to these conditions:

1. Do not modify, add to, or delete content.
2. Clearly identify the publisher and source as QuranEnc.com.
3. State the translation version when re-publishing.
4. Notify the source of any note made about the translation.
5. Keep the re-published translation updated to the latest version issued by QuranEnc.
6. Do not display it with inappropriate advertisements.

**Licence classification:** QuranEnc's page states these re-publication terms; it does not identify this translation with a standard SPDX or Creative Commons licence. Do not label it CC BY, CC BY-SA, public domain, or unrestricted. Re-publication is allowed only subject to the publisher's stated conditions.

### Handling rule

- Preserve the translation wording exactly; do not edit, normalize, paraphrase, or silently correct it.
- The official QuranEnc dashboard `https://quranenc.com/dashboard/` records `bengali_zakaria` as version `1.1.1`, release/update date `2021-05-22`. The runner downloads the dashboard twice and confirms the same exact key/version/date identity in both responses; dashboard counters are dynamic, so whole-page byte equality is not required. It downloads all 114 official per-Surah API URLs using the pinned template `https://quranenc.com/api/v1/translation/sura/bengali_zakaria/{sura_number}` twice each; every response is hashed as raw bytes. The evidence records each exact URL, byte size, SHA-256, comparison, and an ordered manifest hash. The current translations-list API omits this inactive legacy key, so the runner uses the publisher's dashboard for version identity and the publisher's documented per-Surah API for source bytes. Any missing row, version/date mismatch, unavailable Surah, or differing download yields **BLOCKED**.
- Maintain an update-check procedure. Any later publisher version must be reviewed and versioned; do not silently replace the pinned version. The runner intentionally fails closed if the official dashboard no longer confirms V1.1.1 / 2021-05-22.
- Treat this as a translation of the meanings, not as the Arabic Quran itself. Keep it separate from the Arabic master text.
- The publisher itself cautions that a translation cannot fully convey the meanings of the Quran and cannot be assumed error-free. Human review remains necessary.

## 3. Proposed corpus layout

The full raw Tanzil source artifact and any Bengali translation payload are not committed. The seven exact Arabic verse strings are stored as separate per-ayah records in `data/iqra-ayahs/`, each linked to the immutable source artifact hash and its own UTF-8 text hash; the required notice is stored alongside them. The workflow downloads the full publisher artifacts only in the ephemeral GitHub Actions runner, uploads hash evidence, and discards the raw downloads. No Arabic string is normalized or rewritten.

## 4. Owner approval gate

Before corpus import, the Owner must approve:

- [x] Tanzil Uthmani Version 1.1 approved by Owner; exact export URL and all four selected options (ON) pinned above.
- [x] QuranEnc Bengali Translation — Abu Bakr Zakaria, V1.1.1 approved by Owner.
- [x] Acceptance of Tanzil's no-modification requirement and attribution notice.
- [x] Acceptance of QuranEnc's no-modification, attribution, versioning, notification, and update conditions.
- [x] Owner explicitly authorized verbatim public-repository storage for this seven-ayah pilot on 2027-01-02; the complete required notice is in `data/iqra-ayahs/TANZIL-NOTICE.md`.
- [x] Update-monitoring obligation accepted: CI re-downloads the pinned source and records hashes; before any later expansion, re-check the official Tanzil release/update page. CI hash consistency alone does not prove that the pinned version is still the latest.

If either source's terms change, conflict with the intended distribution, or cannot be met, stop that source import and seek a different explicitly permitted edition. Do not infer permission from an API being publicly reachable.

## 5. Owner approval and retrieval checkpoint

- Owner approval: Arabic Tanzil Uthmani v1.1 — APPROVED (2027-01-02).
- Owner approval: QuranEnc Bengali Translation — Abu Bakr Zakaria v1.1.1 — APPROVED (2027-01-02).
- Browser extraction is explicitly excluded. The existing base-registered `.github/workflows/iqra-validation.yml` invokes `scripts/verify_iqra_source_integrity.py` on GitHub-hosted runners, then uploads evidence without source text.
- Tanzil exact URL and query parameters are pinned above. QuranEnc's dashboard row pins V1.1.1 / 2021-05-22; the documented per-Surah API URL template is pinned above and each of 114 Surahs is downloaded twice. No third-party mirror is permitted.
- Runner evidence is an Actions artifact, not committed Quran text. First successful proof: run `53223216688`, timestamp `2027-01-02T00:30:48Z`; artifact ID `18435380545`. Hash-only summary is committed as `source-integrity-summary.json`. A mismatch, missing file, unavailable URL, or version mismatch yields BLOCKED and a failing check.
- At the source-lock checkpoint, no Quran ayah records or translation payloads had been imported. The later one-time pilot stores only seven unchanged Arabic records; no Bengali translation text is stored.

## 6. Verification boundary

- Source-page facts and publisher terms are provenance evidence, not proof that a downloaded file matches the source.
- A SHA-256 checksum proves identity of the captured bytes, not Quranic correctness.
- Structural checks can detect missing, duplicate, or malformed records; they cannot certify semantic correctness, translation quality, tafsir, fiqh, or theological interpretation.
- `VERIFIED` in the workflow means only that the official publisher version matched the pinned version and two independent downloads of each exact URL produced identical SHA-256 hashes and byte sizes. It does not certify Quranic correctness or grant any new republication permission. No ayah is marked `verified=true` by this workflow.

## 7. References reviewed

- Tanzil download and version page: https://tanzil.net/download/
- Tanzil text licence and terms: https://tanzil.net/docs/Text_License
- QuranEnc Bengali translation page: https://quranenc.com/bn/browse/bengali_zakaria
- QuranEnc official translation dashboard: https://quranenc.com/dashboard/
- QuranEnc re-publication terms and API notes: https://quranenc.com/en/home/about/terms-and-conditions
- QuranEnc official API documentation: https://quranenc.com/bn/home/api

**Current status:** both official source checks returned VERIFIED on exact head `7eee4d4bd0d8fa34adebf2dc548a9314fb559107`; Tanzil SHA-256 `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc` (1,396,684 bytes); QuranEnc V1.1.1 / 2021-05-22, all 114 Surah endpoints downloaded twice, 30,607,538 bytes per pass, ordered manifest SHA-256 `a532b251aec1fbe8e0201bc96e35df356de9e673fb99079e3d95868a3a2cc458`. Hash-only summary and full Actions evidence are recorded; no raw source payload committed; no derived text or ayah content imported. Every later head reruns the gate.


## 6. Owner-authorized seven-ayah pilot — 2027-01-02

- Only `001:001` through `001:007` are imported, verbatim, as separate JSON records keyed by `SSS:AAA`.
- The full Tanzil copyright/licence notice is preserved in `data/iqra-ayahs/TANZIL-NOTICE.md`; source URL and SHA-256 provenance are recorded in every record.
- No normalization, punctuation change, diacritic change, whitespace change, transliteration, or translation is applied to the Arabic strings.
- Bengali translation text is not stored. It is fetched on demand from the live QuranEnc verse API, with publisher/translator/version attribution metadata returned to the caller.
- The API terms still apply to display: preserve translation wording, name QuranEnc.com, show version 1.1.1, notify QuranEnc of remarks, monitor updates, and avoid inappropriate ads.
- All seven records remain `verification.verified: false` until Human Owner source review. Source comparison and CI do not substitute for that human review.


## 8. Owner-authorized Stage 8 extraction — 2027-01-02

- The Human Owner authorized eight complete Surahs (101, 102, 104, 105, 107, 109, 111, 114), exactly 57 ayahs.
- GitHub Actions downloads only the exact pinned URL from §1 and requires SHA-256 `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc` before parsing. No ayah extraction or record writing occurs on mismatch.
- The runner parses `surah|ayah|text` rows from the verified txt-2 bytes, ignores comments and non-numbered opening basmala rows, verifies all eight Surahs are complete against `data/surahs.json`, then writes 57 canonical JSON records. The raw source is not committed; only hash/extraction evidence is uploaded.
- Every new record starts `verification.verified=false`, with runtime QuranEnc metadata only. No quiz questions are created. Human review remains mandatory.


### Stage 8 runner and merge result

The Owner-authorized Stage 8 extraction matched the pinned source SHA-256 exactly (`22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`; 1,396,684 bytes). GitHub Actions run `53276333369` generated and wrote 57 complete ayah records. PR #286 merged at `207bd72f6e14cf34aeebf2aa13209dd9ddf446d9`; `main` read-back confirms all 57 records. The raw source download was not committed. All 57 records remain `verified=false`; no quiz questions were created.
