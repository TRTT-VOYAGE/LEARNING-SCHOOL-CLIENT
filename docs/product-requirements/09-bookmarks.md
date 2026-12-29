# Bookmark questions

**Requirement ID:** LS-REQ-09
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can save and revisit questions they want to study again.

## Acceptance criteria

- [ ] Add or remove a bookmark from a question view and question list.
- [ ] Provide a dedicated bookmark list with access to the original question and explanation.
- [ ] Prevent duplicate bookmarks for the same student and question.
- [ ] Keep bookmarks account-scoped when authentication is introduced.

## Current repository baseline

Bookmarks are not listed among the current Android demo milestones.

## Dependencies and safety gates

Requires stable question IDs and a defined local/offline and account-sync policy.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
