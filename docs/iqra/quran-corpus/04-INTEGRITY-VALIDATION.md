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
Validation specification only. Executable validator and fixtures will be added in a follow-up commit to this PR after the data schemas and approved source contract are available.
