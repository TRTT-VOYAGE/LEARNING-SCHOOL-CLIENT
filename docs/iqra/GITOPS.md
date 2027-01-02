# IQRA GitOps Operating Contract

**Status:** Active Owner-authorized operating contract.
**Scope:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only.

## Authority and safety
- Human Owner controls goals, scope, priorities, and authorization. The Owner has delegated eligible non-Mother IQRA PR merges to DIAMOND KING / ChatGPT GPT-6.
- AI may merge an eligible non-Mother IQRA PR only after verifying the exact current head SHA, all required CI checks SUCCESS, mergeability, changed-file scope, provenance/licensing, security/privacy, and review-thread state. Never self-approve, bypass or weaken protections, or merge pending, skipped, cancelled, stale, failing, conflicted, or otherwise unverified work.
- Mother PR #53 is permanently outside this delegation: do not edit, comment on, retarget, close, ready, or merge it. It remains OPEN / DRAFT / UNMERGED and Owner-controlled.
- A PR being open, a CI pass, or a register entry is not proof that a person read, understood, or applied an ayah.
- No theological interpretation, tafsir, or fatwa is certified by this engineering workflow. No deployment, release, publication, workflow dispatch, or repository-settings change is authorized by merge delegation.

## Branch and PR contract
- Each ayah record remains a separate canonical file: `data/iqra-ayahs/SSS-AAA.json`.
- Default: one PR contains one complete Surah. Short Surahs may be grouped in one PR when each included Surah is complete. Partial-Surah imports are not allowed.
- Growth stages are measured in Surahs, not PR count: **1 → 2 → 4 → 8 → 16**. The current authorized stage ceiling is **4 Surahs**. A later stage requires a fresh Owner instruction.
- New ayah records always start with `verification.verified=false`; no quiz questions are created until the relevant ayahs have been human-reviewed and approved.
- Every PR states its parent/stage, complete Surah scope, source edition, changed paths, tests, exact head SHA and evidence.
- Each record must include canonical coordinates, unchanged Arabic source text, source edition/version, text hash, cross-check reference, and runtime translation metadata.
- A bad PR is not silently repaired in place after review: record the defect, close it unmerged when appropriate, and submit a separate correction PR.

## CI and promotion
- Every PR must have successful checks on its exact current head SHA. Pending, skipped, cancelled, stale, failed or unavailable checks are not green.
- CI verifies that new content consists of complete Surah(s), with a maximum of four Surahs at this stage; all new records are unverified and contain no quiz questions.
- CI validates structure, canonical verse keys, source hashes, Surah/Ayah bounds, unique IDs, runtime translation metadata and optional quiz answer keys when present.
- Verification promotion may change only the `verification` object and must include a human reviewer, date, and evidence document. AI/CI/source retrieval cannot substitute for human review.
- Merge delegation applies only to eligible non-Mother IQRA PRs. The AI must report exact-head CI evidence and post-merge main read-back evidence.

## Handover
A new Chat must read, in order: `IQRA.md`, this contract, `docs/iqra/IQRA-HANDOVER.md`, `data/iqra-master-register.json`, `data/surahs.json`, the validator and its tests, then inspect live PRs and exact-head CI. Never infer status from an old chat or stale register.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
