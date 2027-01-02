# QURAN-004 — Quran Corpus Integrity Validation

## Purpose
Specify deterministic checks for imported Arabic and Bengali corpus artifacts.

## Required checks
1. Validate JSON/schema types and required provenance fields.
2. Validate every Surah/Ayah key against the approved 114-Surah metadata.
3. Detect missing, duplicate, extra and out-of-order Arabic records.
4. Verify source artifact and generated-file SHA-256 values.
5. Verify Bengali translation records map one-to-one to valid Arabic verse IDs.
6. Reject unapproved source versions and missing licence/attribution metadata.
7. Include deliberately invalid fixtures proving each critical failure path.

## Important boundary
Passing structural and checksum tests proves consistency with the pinned input artifact; it does not independently prove that the input is the correct Quran edition or that a translation is semantically accurate. Source review and human approval remain required.

## Current status
The executable validator now checks canonical `SSS:AAA` keys, source hashes, runtime-only Bengali metadata, optional quiz fields, verification evidence and duplicate/missing records. Regression tests cover the seven-record pilot and malformed-answer-key negative fixture. Exact-head CI must pass before Owner review.
