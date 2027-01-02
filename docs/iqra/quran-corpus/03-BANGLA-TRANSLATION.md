# QURAN-003 — Bengali Translation Layer Contract

## Purpose
Define a separately versioned Bengali translation layer linked to stable Arabic verse IDs.

## Separation rule
Bengali translation is explanatory translation data, not the Arabic source text. It must never overwrite, normalize or substitute for the Arabic core.

## Required record fields
- `verse_id`: stable `SSS:AAA` key.
- `language`: `bn`.
- `translation_text`: exact text from the approved translation edition.
- `translator`, `publisher`, `edition`, `source_id`.
- `source_sha256`: checksum of the retrieved source artifact.

## Integrity requirements
- Every translation record maps to exactly one existing Arabic verse ID.
- Missing and duplicate mappings fail validation.
- Translation edition changes are versioned; historical text is not silently overwritten.
- Redistribution must comply with the translation's licence/permission terms.

## Current status
Translation and redistribution permission: NOT APPROVED. No Bengali translation text is included yet. Import remains blocked until QURAN-001 approval.
