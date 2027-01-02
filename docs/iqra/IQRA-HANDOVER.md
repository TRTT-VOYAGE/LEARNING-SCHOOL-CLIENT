# IQRA — New Chat Handover

## Read first
1. `IQRA.md` — initiative intent and boundaries.
2. `docs/iqra/GITOPS.md` — branch, PR, CI, merge and growth law.
3. `data/iqra-master-register.json` — 114-Surah ayah inventory and current counters.
4. `data/surahs.json` — pinned repository metadata source record.
5. `.github/workflows/iqra-headless-validation.yml`, `scripts/validate_iqra_ayahs.py`, `tests/test_iqra_ayah_validator.py`, `iqra_translation.py`, and `tests/test_iqra_translation.py`.
6. Inspect GitHub main SHA, open PRs, changed files, exact PR head SHAs, and workflow runs before acting.

## Current foundation sequence
- A — GitOps contract and this handover.
- B — fail-closed ayah validator and negative fixture proof.
- C — 114-Surah Master Register and consistency tests.
- Owner merges A → B → C. AI does not merge.
- No ayah PR before all three are merged and read back from main.

## Ayah PR protocol
- Default: one PR = exactly one ayah. One-time Owner-authorized pilot exception: exactly seven Al-Fatihah records `001:001`–`001:007` in one PR, gated by the newly added pilot-authorization marker. After this pilot, one ayah per PR resumes.
- Path: `data/iqra-ayahs/SSS-AAA.json`.
- Initial status is `verified=false`; never promote it automatically.
- Record exact source edition, source URL, canonical `SSS:AAA` key, Arabic text hash and runtime translation metadata. Do not store Bengali translation payloads in the repository. A source URL alone does not establish semantic correctness.
- Keep ambiguous or unreviewed content out of the verified count.
- Update the master register only from merged, reviewed ayah records; do not count open PRs or legacy quiz questions as verified ayahs.
- Growth caps: 1 → 2 → 4 → 8 → 16 → 32 → 64. Do not exceed the current stage.

## Truth boundary
The assistant must not claim to have memorized, read, understood, or verified the entire Quran. Use versioned source data, source hashes, tests and human review. Code validation checks deterministic structure; it cannot certify tafsir, fiqh or theological interpretation.

## Permanent exclusion
Mother PR #53 remains untouched and Owner-controlled. Do not comment, edit, retarget, close, ready or merge it.
