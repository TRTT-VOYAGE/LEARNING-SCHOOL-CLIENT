🔥🦅👑💎🤖🦅🔥
# DAI-0902-WP03 — IQRA Batch 4 (IQRA-16–IQRA-20)

- **Batch ID:** B019
- **Slot ID:** DAI-0902 (origin Batch: B019)
- **Work Package ID:** DAI-0902-WP03
- **PR ID:** B019-S003-P001
- **Parent:** PR #225 — DAI-0902-WP02 (IQRA-11–15), merged into main.
- **Target:** main
- **Outcome:** Extend the Al-Baqarah quiz from 15 to 20 MCQs.
- **Risk:** Low; static educational JSON and validation-only test/workflow updates.

## Source boundary
- The existing IQRA progress record covers Al-Baqarah 2:1–101. This batch uses only five cited verses within that recorded range: 2:37, 2:38, 2:45, 2:60 and 2:67.
- Bengali translation reference: Taisirul Quran, Quran.com:
  - https://quran.com/bn/al-baqarah/37-38
  - https://quran.com/bn/al-baqarah/45
  - https://quran.com/bn/al-baqarah/60
  - https://quran.com/bn/al-baqarah/67
- Questions are concise study prompts based on the cited verse text. No tafsir, fatwa, additional historical claim, Arabic quotation or claim about verses outside these references is added.
- The verse range is not extended beyond Al-Baqarah 2:1–101.

## Scope
- Append exactly five records, IDs `iqra_02_16`–`iqra_02_20`, to `data/iqra-quiz.json`.
- Preserve all existing records `iqra_02_01`–`iqra_02_15`.
- Update the shared IQRA dataset test expectation from 15 to 20 in this same PR.
- Add Batch 4 regression coverage for IDs, references, four unique options and answer membership.
- Extend the IQRA workflow to discover both Batch 3 and Batch 4 regression files.

## Non-goals
No edits to earlier question wording, tafsir/fatwa, Arabic source text, verse-progress coverage, other quiz datasets, application UI, backend, production/runtime activation or deployment.

## Acceptance criteria
1. Exactly 20 ordered, unique IDs: `iqra_02_01`–`iqra_02_20`.
2. Exactly five new questions, each with four unique options and one correct answer included in those options.
3. New references are exactly 2:37, 2:38, 2:45, 2:60 and 2:67.
4. Existing 15 questions remain unchanged.
5. The shared dataset count/ID test expects 20 and the IQRA workflow runs Batch 3 and Batch 4 regression tests.
6. Exact-head CI is green before reporting PASS; no test or check is weakened or skipped.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
