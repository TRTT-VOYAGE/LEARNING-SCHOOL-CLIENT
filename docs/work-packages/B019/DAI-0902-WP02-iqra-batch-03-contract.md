🔥🦅👑💎🤖🦅🔥

# DAI-0902-WP02 — IQRA Batch 3 (IQRA-11–IQRA-15)

- **Batch ID:** B019
- **Slot ID:** DAI-0902 (origin Batch: B019)
- **Work Package ID:** DAI-0902-WP02
- **Parent:** DAI-0902-WP01; permanent Mother PR #53 is reference-only and remains unchanged.
- **Target:** main
- **Outcome:** Extend the existing Al-Baqarah quiz from 10 to 15 MCQs.
- **Source:** Human Owner's supplied IQRA Batch 3 questions.
- **Risk:** Low; static educational JSON and validation-only test extension.

## Content verification / correction
- IQRA-12 follows the exact requested first-ruku range, Al-Baqarah 2:1–7. This range describes two groups: muttaqin (2:2–5) and disbelievers (2:6–7). The munafiq discussion begins at 2:8; therefore the alternative “three groups in 2:1–7” is not used.
- IQRA-15 says Adam (AS) is the first prophet discussed in the earth-khalifah announcement at 2:30; wording is “স্থাপনের কথা” rather than claiming the verse narrates a chronological sending event.
- Learning prompts are study aids, not tafsir or fatwa. No Arabic quotation or invented verse text is added.

## Scope
- Append IDs iqra_02_11–iqra_02_15 to data/iqra-quiz.json.
- Keep iqra_02_01–iqra_02_10 unchanged.
- Add a dedicated data regression test and include it in the IQRA validation workflow.

## Non-goals
No tafsir, fatwa, new Arabic quotation, external source import, backend, account, learner history, production/runtime activation or unrelated IQRA reading-plan changes.

## Acceptance criteria
1. Exactly 15 unique IDs in order iqra_02_01–iqra_02_15.
2. Each record has a valid Al-Baqarah reference, four unique options and correct answer membership.
3. IQRA-12's 2:1–7 scope maps to two groups only.
4. Existing ten records remain unchanged.
5. IQRA dataset test and existing IQRA workflow pass.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
