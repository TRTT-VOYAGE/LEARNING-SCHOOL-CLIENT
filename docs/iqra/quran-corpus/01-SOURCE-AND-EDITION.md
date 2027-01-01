# QURAN-001 — Source and Edition Lock

## Purpose
Define the provenance and approval contract before importing any Quran text.

## Required decisions — NOT YET APPROVED
- Arabic Uthmani or Imla'i script and exact source edition/version.
- Bengali translation title, translator, publisher, edition and permitted redistribution terms.
- Source URLs, retrieval date, licence/attribution, and immutable source checksums.
- Whether orthographic marks, waqf signs, basmala handling and verse numbering follow the selected edition.

## Acceptance criteria
- No Quran text is copied into this PR until the source and licence are reviewed.
- Arabic text and Bengali translation are separately versioned.
- Every imported artifact records provenance and SHA-256.
- Any source or edition change requires an explicit version update and review.
- Copyright and licence terms must permit the intended repository distribution.

## Current status
Source edition: NOT APPROVED. Bengali translation: NOT APPROVED. Corpus import: BLOCKED pending source/licence approval.

This is a substantive source-governance specification, not a claim that the Quran text has been imported or verified.
