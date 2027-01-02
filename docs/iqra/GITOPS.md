# IQRA GitOps Operating Contract

**Status:** Foundation proposal for Owner review. **Owner merges all IQRA PRs.**
**Scope:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only.

## Authority and safety
- Human Owner controls scope, review and merge. The AI may prepare branches, commits, tests and PRs; it must not merge, self-approve, bypass checks, change repository settings, or write to `main`.
- Mother PR #53 is permanently outside this work: do not edit, comment on, retarget, close, ready, or merge it.
- A PR being open, a CI pass, or a register entry is not proof that a person read, understood, or applied an ayah.
- No theological interpretation, tafsir, or fatwa is certified by this engineering workflow.

## Branch and PR contract
- Foundation branches: `iqra/foundation-a-gitops`, `iqra/foundation-b-validator`, `iqra/foundation-c-master-register`.
- Later ayah branches: `iqra/ayah-SSS-AAA` (three-digit Surah and ayah).
- Default: one ayah record per PR; one record file: `data/iqra-ayahs/SSS-AAA.json`. One-time Owner-authorized pilot exception: exactly seven Al-Fatihah records `001:001`–`001:007` may be submitted together in the first pilot PR only. The CI gate requires the new pilot-authorization marker and exact seven-file set. After this pilot, one ayah per PR resumes; no other multi-ayah PR is allowed.
- Every PR states its parent/stage, Surah:ayah, source edition, changed paths, tests, exact head SHA and evidence.
- Foundation PRs are reviewed/merged in order A → B → C. No ayah PR begins until all three foundations are merged and their main-branch read-back is green.
- Later growth stages are exactly 1, 2, 4, 8, 16, 32, 64 ayah PRs. A stage is a ceiling, not a quota. Stop at 64; a later stage requires a fresh Owner instruction.
- Each ayah PR must be independently reviewable and have one ayah only. A bad PR is not silently repaired in place after review: record the defect, close it unmerged when appropriate, and submit a separate correction PR.

## CI and promotion
- Every PR must have successful checks on its exact current head SHA. Pending, skipped, cancelled, stale, failed or unavailable checks are not green.
- CI validates structure, canonical verse keys, source hashes, Surah/Ayah bounds, unique IDs, runtime translation metadata and optional quiz answer keys when present.
- Negative fixtures must prove malformed data is rejected. A passing test that asserts rejection is evidence of a working fail-closed validator; it does not mean the invalid fixture passed validation.
- CI cannot prove semantic correctness of an interpretation. Each ayah stays `verified=false` until a human reviewer checks the cited source and answer.
- The Owner alone decides whether to merge. No automatic merge, deployment, release, publication, workflow dispatch, or repository-settings change is authorized.

## Handover
A new Chat must read, in order: `IQRA.md`, this contract, `docs/iqra/IQRA-HANDOVER.md`, `data/iqra-master-register.json`, `data/surahs.json`, the validator and its tests, then inspect live PRs and exact-head CI. Never infer status from an old chat or stale register.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
