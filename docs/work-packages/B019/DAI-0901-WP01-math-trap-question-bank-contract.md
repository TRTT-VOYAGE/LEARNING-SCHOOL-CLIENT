🔥🦅👑💎🤖🦅🔥

# DAI-0901-WP01 — TRTT-BONDU-QUIZ Math Trap Dataset

- **Batch:** B019 — Education / Question bank organization
- **Feature:** DAI-0901 (origin Batch: B019)
- **PR ID:** B019-S001-P001 · **CHAIN:** PR-21
- **Parent:** Mother PR #53 (permanent reference only)
- **Status:** Specified; implementation belongs to its bounded Child PR.

## User outcome
Learners can practise ten short Bangla arithmetic traps with stable IDs, four choices, a correct value, a one-line trap explanation and a practical shortcut.

## Source of truth and provenance
- The ten-question JSON payload supplied by the Human Owner is authoritative. Preserve question text, option order, correct value, `trap_reason` and `trick` exactly, except the single Owner-authorized simplification of `math_01.trick`.
- **Idea origin:** Gemini (as reported by the Owner).
- **Meta AI check:** Owner-reported. No independent verification is claimed.
- No third-party question bank is imported.

## Scope
Create `data/math-trap-questions.json` with exactly ten records, IDs `math_01`–`math_10`. Every record contains `id`, `category`, `question`, `options` (four strings), `correct`, `trap_reason` and `trick`.

## Non-goals
No backend, account, learner analytics, remote persistence, production moderation, external source import or Android source change.

## Acceptance criteria
1. Exactly ten unique records are present in the supplied order.
2. Every record has four options and its `correct` value appears in those options.
3. All owner-supplied text is unchanged except the approved plain-language `math_01.trick` correction.
4. JSON parses and has no duplicate IDs.
5. The dataset is read-only sample content; no learner answer is stored in this PR.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
