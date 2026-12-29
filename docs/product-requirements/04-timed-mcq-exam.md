# Timed MCQ examination

**Requirement ID:** LS-REQ-04
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can take an MCQ exam against a visible time limit.

## Acceptance criteria

- [ ] Show the exam duration and a continuously updating remaining-time indicator.
- [ ] Persist the exam deadline and selected answers across ordinary screen changes and supported Activity recreation.
- [ ] Submit or auto-finish safely when time expires, without double-scoring.
- [ ] Make unanswered questions explicit in the final result.

## Current repository baseline

The Android demo already documents a 10-question, 10-minute timed exam and deadline-based countdown.

## Dependencies and safety gates

Exam rules such as navigation policy, negative marking, randomization and auto-submit behavior require product confirmation before implementation.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
