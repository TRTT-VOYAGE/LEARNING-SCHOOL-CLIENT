🔥🦅👑💎🤖🦅🔥

# DAI-1001-WP01 — TRTT-BONDU-QUIZ Website Experience

- **Batch:** B021 — Education / Practice & study sessions
- **Feature:** DAI-1001 (origin Batch: B021)
- **PR ID:** B021-S001-P001 · **CHAIN:** PR-23
- **Dependencies:** DAI-0901-WP01 and DAI-0902-WP01.
- **Parent:** Mother PR #53 (permanent reference only)
- **Status:** Specified; implementation belongs to its bounded Child PR.

## User outcome
A learner can choose Math Trap or IQRA quiz, answer one MCQ at a time, and immediately understand whether the choice is correct.

## Scope
A responsive, accessible static page loads both local JSON datasets, displays one question and four options, gives immediate red/green feedback, and reveals `trap_reason` and `trick`. It distinguishes the correct choice from an incorrect choice and allows moving to the next question.

## Non-goals
No sign-in, server grading, leaderboards, payment, remote analytics, backend, production exam security or external script dependency.

## Acceptance criteria
1. Both datasets load from local JSON paths.
2. Each visible question has exactly four keyboard-operable choices.
3. Correct selection receives green feedback; incorrect selection receives red feedback and identifies the correct option.
4. Feedback shows supplied `trap_reason` and `trick` without rewriting them.
5. Loading, fetch failure, empty and end states are accessible.
6. No learner response is sent to a server.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
