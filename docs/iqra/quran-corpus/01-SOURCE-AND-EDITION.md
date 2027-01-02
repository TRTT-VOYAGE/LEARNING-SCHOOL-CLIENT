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

- Owner approval recorded: Tanzil Project, Uthmani Version 1.1. The export options still need to be recorded as part of the artifact identity before capture.
- Preserve the downloaded source text byte-for-byte; do not normalize Unicode, punctuation, diacritics, verse markers, whitespace, or orthography in the redistributed source artifact.
- Keep any parsed index, Surah/Ayah mapping, validation report, and application-specific metadata in separate files. Never rewrite the source text to fit an internal schema.
- Record the exact download date, selected download options, original filename, byte length, and SHA-256 of the downloaded artifact. The checksum is **NOT VERIFIED**. A browser-rendered extraction of the official download endpoint was inspected, but it is not accepted as a byte-exact downloaded artifact; it was not committed.
- Before download, Owner must confirm the desired Uthmani export options (pause marks, sajdah signs, rub-el-hizb signs, and tatweel options). These options are part of the source-edition identity.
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
- Store the translator, publisher, translation key, version, source URL, retrieval date, and SHA-256 alongside the source artifact.
- Maintain an update-check procedure. Any later publisher version must be reviewed and versioned; do not silently replace the pinned version.
- Treat this as a translation of the meanings, not as the Arabic Quran itself. Keep it separate from the Arabic master text.
- The publisher itself cautions that a translation cannot fully convey the meanings of the Quran and cannot be assumed error-free. Human review remains necessary.

## 3. Proposed corpus layout

The source artifacts must remain separate and unmodified:

- `data/quran/source/tanzil-uthmani-v1.1.txt` — only after exact official download and Owner approval.
- `data/quran/source/quranenc-bengali-zakaria-v1.1.1.json` (or the publisher's exact original export filename/format) — only after exact download and Owner approval.
- `data/quran/source-manifest.json` — provenance, versions, retrieval metadata, options, byte lengths, and SHA-256 values.
- Parsed indexes and validator outputs belong in separate derived files and must never overwrite either source artifact.

The proposed filenames are placeholders, not evidence that these files exist or that the source payloads have been retrieved.

## 4. Owner approval gate

Before corpus import, the Owner must approve:

- [x] Tanzil Uthmani Version 1.1 approved by Owner; exact export options remain to be pinned before capture.
- [x] QuranEnc Bengali Translation — Abu Bakr Zakaria, V1.1.1 approved by Owner.
- [x] Acceptance of Tanzil's no-modification requirement and attribution notice.
- [x] Acceptance of QuranEnc's no-modification, attribution, versioning, notification, and update conditions.
- [ ] The public repository's intended distribution and the ongoing obligation to monitor source updates.

If either source's terms change, conflict with the intended distribution, or cannot be met, stop that source import and seek a different explicitly permitted edition. Do not infer permission from an API being publicly reachable.

## 5. Owner approval and retrieval checkpoint

- Owner approval: Arabic Tanzil Uthmani v1.1 — APPROVED (2027-01-02).
- Owner approval: QuranEnc Bengali Translation — Abu Bakr Zakaria v1.1.1 — APPROVED (2027-01-02).
- Tanzil official download endpoint was reachable through a browser extraction, but that representation is not accepted as the original byte stream. No source artifact or checksum is committed on this evidence.
- QuranEnc official API documentation exposes per-Surah/per-ayah endpoints; a byte-exact V1.1.1 bulk artifact and checksum have not yet been captured. Do not substitute a third-party mirror or a newer/different Bengali translation.
- No Quran ayah records, parsed corpus, or translation content have been imported.

## 6. Verification boundary

- Source-page facts and publisher terms are provenance evidence, not proof that a downloaded file matches the source.
- A SHA-256 checksum proves identity of the captured bytes, not Quranic correctness.
- Structural checks can detect missing, duplicate, or malformed records; they cannot certify semantic correctness, translation quality, tafsir, fiqh, or theological interpretation.
- No source is marked Owner-approved, and no ayah is marked `verified=true`, until the required human review is completed.

## 7. References reviewed

- Tanzil download and version page: https://tanzil.net/download/
- Tanzil text licence and terms: https://tanzil.net/docs/Text_License
- QuranEnc Bengali translation page: https://quranenc.com/bn/browse/bengali_zakaria
- QuranEnc re-publication terms and API notes: https://quranenc.com/en/home/about/terms-and-conditions

**Current status:** both source editions and publisher terms approved by Owner; byte-exact Arabic and Bengali source artifacts NOT YET CAPTURED; SHA-256 NOT VERIFIED; no ayah content imported; corpus import BLOCKED.
