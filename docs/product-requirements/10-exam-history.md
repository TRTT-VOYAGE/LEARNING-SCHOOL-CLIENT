# Exam history

**Requirement ID:** LS-REQ-10
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can inspect their previous exam attempts and open each attempt's result.

## Acceptance criteria

- [ ] List previous attempts with exam name, date, score and completion status.
- [ ] Open an attempt to review its answers, corrections and explanations.
- [ ] Order history consistently and handle empty history clearly.
- [ ] Keep history private to the relevant student account.

## Current repository baseline

The Android demo has a result screen for the current attempt; persistent previous-attempt history is not listed in its current milestones.

## Dependencies and safety gates

Requires account-scoped persistence and a retention policy for exam attempts.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
