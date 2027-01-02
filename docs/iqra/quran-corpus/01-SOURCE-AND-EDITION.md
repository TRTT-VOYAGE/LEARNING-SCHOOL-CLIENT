# QURAN-001 — Source and Edition Lock

**Decision state: SOURCE/EDITION APPROVED BY HUMAN OWNER on 2027-01-02.**
**Corpus import: BLOCKED until byte-exact publisher artifacts are captured and independently SHA-256 verified.**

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
- The GitHub Actions runner downloads this exact pinned URL twice per run, computes SHA-256 and byte size independently, and requires identical hashes and sizes. Runtime evidence (source URL, all parameters, version, UTC timestamp, filenames, byte sizes, hashes, and comparison result) is uploaded as `iqra-source-integrity-evidence`. Until a successful runner result is read back on this PR head, the checksum remains **NOT VERIFIED**.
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
- The runner queries QuranEnc's official Bengali translation list endpoint `https://quranenc.com/api/v1/translations/list/bn?localization=bn`, selects only key `bengali_zakaria`, and requires publisher-reported version `1.1.1`. It records the publisher-provided `database_url`, last-update metadata, retrieval timestamp, exact URL, byte size, and SHA-256. The runner downloads the same official database URL twice and requires identical bytes. If the version is not exactly `1.1.1`, the database URL is absent, or the two downloads differ, the result is **BLOCKED**. This API exposes a dynamic database URL; the runtime evidence records its exact resolved value.
- Maintain an update-check procedure. Any later publisher version must be reviewed and versioned; do not silently replace the pinned version. The runner intentionally fails closed if the API no longer reports V1.1.1.
- Treat this as a translation of the meanings, not as the Arabic Quran itself. Keep it separate from the Arabic master text.
- The publisher itself cautions that a translation cannot fully convey the meanings of the Quran and cannot be assumed error-free. Human review remains necessary.

## 3. Proposed corpus layout

Source artifacts are downloaded only into the ephemeral GitHub Actions runner workspace for byte-integrity verification. No source text or translation payload is committed to this repository by this PR. The workflow uploads only the JSON evidence file; the raw downloads are discarded with the runner. Any future derived/clean text must live in a separate derived layer, cite the immutable source artifact hash, and must never overwrite or be represented as the original source.

## 4. Owner approval gate

Before corpus import, the Owner must approve:

- [x] Tanzil Uthmani Version 1.1 approved by Owner; exact export URL and all four selected options (ON) pinned above.
- [x] QuranEnc Bengali Translation — Abu Bakr Zakaria, V1.1.1 approved by Owner.
- [x] Acceptance of Tanzil's no-modification requirement and attribution notice.
- [x] Acceptance of QuranEnc's no-modification, attribution, versioning, notification, and update conditions.
- [ ] The public repository's intended distribution and the ongoing obligation to monitor source updates.

If either source's terms change, conflict with the intended distribution, or cannot be met, stop that source import and seek a different explicitly permitted edition. Do not infer permission from an API being publicly reachable.

## 5. Owner approval and retrieval checkpoint

- Owner approval: Arabic Tanzil Uthmani v1.1 — APPROVED (2027-01-02).
- Owner approval: QuranEnc Bengali Translation — Abu Bakr Zakaria v1.1.1 — APPROVED (2027-01-02).
- Browser extraction is explicitly excluded. `.github/workflows/iqra-source-integrity.yml` invokes `scripts/verify_iqra_source_integrity.py` on GitHub-hosted runners and performs two independent downloads per publisher, then compares SHA-256 and byte size.
- Tanzil exact URL and query parameters are pinned above. QuranEnc's official translations-list API is used to resolve the publisher's exact V1.1.1 `database_url`; the resolved URL is recorded in run evidence. No third-party mirror is permitted.
- Runner evidence is an Actions artifact, not committed Quran text. A mismatch, missing file, unavailable URL, or version mismatch yields BLOCKED and a failing check.
- No Quran ayah records, parsed corpus, or translation content have been imported.

## 6. Verification boundary

- Source-page facts and publisher terms are provenance evidence, not proof that a downloaded file matches the source.
- A SHA-256 checksum proves identity of the captured bytes, not Quranic correctness.
- Structural checks can detect missing, duplicate, or malformed records; they cannot certify semantic correctness, translation quality, tafsir, fiqh, or theological interpretation.
- `VERIFIED` in the workflow means only that the official publisher version matched the pinned version and two independent downloads of each exact URL produced identical SHA-256 hashes and byte sizes. It does not certify Quranic correctness or grant any new republication permission. No ayah is marked `verified=true` by this workflow.

## 7. References reviewed

- Tanzil download and version page: https://tanzil.net/download/
- Tanzil text licence and terms: https://tanzil.net/docs/Text_License
- QuranEnc Bengali translation page: https://quranenc.com/bn/browse/bengali_zakaria
- QuranEnc re-publication terms and API notes: https://quranenc.com/en/home/about/terms-and-conditions

**Current status:** source editions and terms approved; Tanzil options pinned (all four ON); runner workflow implemented; runtime source hashes remain NOT VERIFIED until the new exact-head Actions run succeeds; no raw source payload committed; no ayah content imported; corpus import BLOCKED until both source checks report VERIFIED.
