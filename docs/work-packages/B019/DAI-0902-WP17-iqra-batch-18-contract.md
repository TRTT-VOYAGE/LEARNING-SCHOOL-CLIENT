🔥🦅👑💎🤖🦅🔥
# DAI-0902-WP17 — IQRA Batch 18 (86–90)

- Batch ID: B019
- Slot ID: DAI-0902 (origin Batch: B019)
- Work Package ID: DAI-0902-WP17
- PR ID: B019-S020-P001
- Parent: IQRA Batch 17 / PR #257 (merged)
- Target: main
- Surah lane: Al-Baqarah (Surah 2)
- Question IDs: 86–90 (exactly five)
- Ayah coverage: 2:58, 2:59, 2:60, 2:61, 2:62
- Separate data file: `data/iqra-batches/018.json`

## Source and verification
Each question is linked to its exact Quran.com ayah page in the Bengali Quran reading path. The question and answer were checked against the cited ayah; no tafsir inference or unsupported religious ruling is included. Each record is set `verified: true` only after this check. Translation metadata identifies Quran.com Bengali translation (Taisirul Quran where shown).

## Scope
Add exactly five short MCQs in this batch file, its isolated regression test, and the append-only batch manifest entry. Preserve all earlier question files. No edits to Math, English, Science, Vault, Challenge, or Mother #53.

## Acceptance
1. Exactly five questions and sequential IDs 86–90.
2. Four distinct options; correct answer appears in options.
3. Each question has exact Surah/Ayah reference and source URL.
4. Each record has `verified: true` and a verification date.
5. The loader includes this file without changing the prior 85-question legacy source.
6. Exact-head CI passes.

**Human Owner alone merges. Mother #53 remains OPEN / DRAFT / UNMERGED.**
