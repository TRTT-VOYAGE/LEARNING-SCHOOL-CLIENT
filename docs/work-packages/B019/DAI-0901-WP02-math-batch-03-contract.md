🔥🦅👑💎🤖🦅🔥

# DAI-0901-WP02 — Math Batch 3 (MATH-21–MATH-30)

- **Batch ID:** B019
- **Slot ID:** DAI-0901 (origin Batch: B019)
- **Work Package ID:** DAI-0901-WP02
- **Parent:** DAI-0901-WP01 / existing TRTT-BONDU-QUIZ math dataset; permanent Mother PR #53 is reference only and remains unchanged.
- **Target:** main
- **Outcome:** Extend the existing local Math Trap question bank from 20 to 30 stable MCQs.
- **Idea origin:** Owner-supplied Batch 3 payload; no independent third-party question bank is used.
- **Risk:** Low; static educational JSON and validation-only test/workflow extension.

## Scope
- Append IDs math_21 through math_30 to data/math-trap.json without changing math_01–math_20.
- Preserve the supplied question intent, option order and correct answers.
- Add short Bengali reasoning and practical calculation steps.
- Extend validation to require 30 unique IDs and verify the ten new answer keys.

## Non-goals
No backend, account, learner analytics, server storage, payment, deployment, external data import, IQRA changes or production/runtime activation.

## Acceptance criteria
1. Exactly 30 unique IDs in order math_01–math_30.
2. Each question has four unique options and correct is one of them.
3. Math-21–30 answer keys are 3000 taka; 4% decrease; 150 m; 14; 26; 6 days; 42; 30 cm²; 4; 29 days.
4. Existing math_01–math_20 records remain unchanged.
5. JSON and unit tests pass; the Math Trap validation workflow runs on this dataset.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
