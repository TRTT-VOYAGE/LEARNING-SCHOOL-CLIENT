🔥🦅👑💎🤖🦅🔥
# DAI-0902-WP04 — IQRA Batch 5 (IQRA-21–IQRA-25)

- **Batch ID:** B019
- **Slot ID:** DAI-0902 (origin Batch: B019)
- **Work Package ID:** DAI-0902-WP04
- **PR ID:** B019-S004-P001
- **Parent:** PR #233 — DAI-0902-WP03 (IQRA-16–20), merged into main.
- **Target:** main
- **Outcome:** Extend the Al-Baqarah quiz from 20 to 25 MCQs.
- **Risk:** Low; static educational JSON and validation-only test updates.

## Source boundary
- This batch uses only Al-Baqarah 2:87, 2:89, 2:95, 2:97 and 2:101.
- Bengali translation source: Taisirul Quran on Quran.com:
  - https://quran.com/bn/al-baqarah/87
  - https://quran.com/es/al-baqarah/89/translations/bn-taisirul-quran
  - https://quran.com/bn/al-baqarah/95-189
  - https://quran.com/bn/al-baqarah/97
  - https://quran.com/id/al-baqarah/101/translations/bn-taisirul-quran
- Prompts test only explicit wording of the cited verses. No tafsir, hadith, fatwa, historical context beyond the verses, or claim about other ayat is added.
- Existing recorded study range remains Al-Baqarah 2:1–101; this batch does not extend it.

## Scope
- Append exactly five records, IDs `iqra_02_21`–`iqra_02_25`, to `data/iqra-quiz.json`.
- Preserve all existing records `iqra_02_01`–`iqra_02_20`.
- Update the shared IQRA dataset test expectation from 20 to 25 in this same PR.
- Preserve Batch 4's historical 20-ID regression boundary and add Batch 5 regression coverage.
- Existing workflow pattern `test_iqra_batch_*.py` discovers Batch 3, Batch 4 and Batch 5 tests; no workflow change is required.

## Non-goals
No edits to earlier question wording, tafsir/fatwa, Arabic source text, verse-progress coverage, other quiz datasets, application UI, backend, production/runtime activation or deployment.

## Acceptance criteria
1. Exactly 25 ordered, unique IDs: `iqra_02_01`–`iqra_02_25`.
2. Exactly five new questions, each with four unique options and one correct answer included in those options.
3. New references are exactly 2:87, 2:89, 2:95, 2:97 and 2:101.
4. Existing 20 records remain unchanged.
5. The shared dataset count/ID test expects 25; Batch 4 continues checking its first 20 IDs; Batch 5 independently checks all 25 IDs and its five answer/reference pairs.
6. Exact-head CI is green before reporting PASS; no test or check is weakened or skipped.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
