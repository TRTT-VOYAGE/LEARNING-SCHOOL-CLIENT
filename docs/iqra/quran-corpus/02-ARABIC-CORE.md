# QURAN-002 — Arabic Core Corpus Contract

## Purpose
Specify the canonical data shape and integrity rules for the Arabic Quran text.

## Data identity
- Stable verse key: `SSS:AAA` (three-digit Surah and Ayah numbers), stored in `verse_key` and kept consistent with the `SSS-AAA.json` filename.
- Surah metadata must be checked against an approved 114-Surah register.
- Verse order is canonical and immutable within a pinned source edition.

## Required record fields
- `surah`: integer 1–114.
- `ayah`: positive integer within the approved Surah count.
- `text_ar`: non-empty Arabic source text, preserved byte-for-byte after source normalization policy is approved.
- `source_id`, `source_version`, `source_sha256`: provenance fields.

## Integrity requirements
- Exactly one record per expected Surah/Ayah key.
- No missing, duplicate, extra or reordered verse keys.
- Per-Surah and corpus totals must match the pinned source metadata.
- File and source checksums must be reproducible.

## Current status
The one-time Owner-authorized pilot adds seven unchanged Tanzil Uthmani 1.1 records for `001:001`–`001:007`. The full source notice and source-artifact hash are retained. All seven records remain unverified pending Human Owner review.
