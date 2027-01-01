# QURAN-002 — Arabic Core Corpus Contract

## Purpose
Specify the canonical data shape and integrity rules for the Arabic Quran text.

## Data identity
- Stable verse key: `SSS:AAA` (three-digit Surah and Ayah numbers).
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
Schema contract only. No Arabic verse text is included yet. Import remains blocked until QURAN-001 source and licence approval.
