# Mistake notebook

**Requirement ID:** LS-REQ-08
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Incorrectly answered questions are collected into a personal notebook for later revision.

## Acceptance criteria

- [ ] Add an eligible question to the student's mistake notebook after an incorrect response.
- [ ] Show the question, correct answer, explanation and the date/context of the mistake.
- [ ] Allow the student to revisit and practice saved mistakes; repeated mistakes remain traceable without creating uncontrolled duplicates.
- [ ] Keep the notebook private to the signed-in student and define a clear remove/resolve action.

## Current repository baseline

A persistent mistake notebook is not listed among the current Android demo milestones.

## Dependencies and safety gates

Requires stable question IDs and account-scoped storage. Define whether a later correct answer resolves or merely records the mistake.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
