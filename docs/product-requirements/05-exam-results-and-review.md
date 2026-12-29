# Exam result and answer review

**Requirement ID:** LS-REQ-05
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

After an exam, students can understand their score and review mistakes against the correct answers.

## Acceptance criteria

- [ ] Show score, percentage, correct, incorrect and unanswered totals.
- [ ] For every question, show the student's selected answer, the correct answer and the explanation.
- [ ] Clearly label correct and incorrect responses without relying on color alone.
- [ ] Keep the result associated with the relevant exam attempt and student account.

## Current repository baseline

The Android demo README already documents score, percentage, correct/wrong/unanswered counts, elapsed time and per-question explanations.

## Dependencies and safety gates

Persistent account-linked result history depends on the approved account and data-storage contracts.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
