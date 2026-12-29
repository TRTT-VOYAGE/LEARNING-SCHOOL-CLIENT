# Teacher panel and teacher-submitted questions

**Requirement ID:** LS-REQ-18
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Authorized teachers can use a separate panel to create and submit questions for the learning bank.

## Acceptance criteria

- [ ] Provide role-based teacher access distinct from student accounts.
- [ ] Allow teachers to draft questions with options, correct answer, explanation and class/subject/chapter metadata.
- [ ] Support draft, submit-for-review, approve/reject and revision history before student publication.
- [ ] Record author/editor attribution and prevent unauthorized edits or publication.

## Current repository baseline

The current demo mentions Student/Admin navigation prototypes; no verified teacher authoring, moderation or publication workflow is documented.

## Dependencies and safety gates

Requires approved role/permission model, teacher verification, moderation policy, audit trail and server-side authorization. A teacher UI alone must never grant publishing rights.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
