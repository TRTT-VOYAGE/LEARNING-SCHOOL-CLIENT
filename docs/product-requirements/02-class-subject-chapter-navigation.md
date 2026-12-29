# Class → subject → chapter question navigation

**Requirement ID:** LS-REQ-02
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can browse learning questions through a hierarchy of class, subject and chapter.

## Acceptance criteria

- [ ] Selecting a class shows only its configured subjects.
- [ ] Selecting a subject shows its chapters.
- [ ] Selecting a chapter opens the relevant question list.
- [ ] Empty, unavailable and loading states are clear; navigation preserves the selected hierarchy.

## Current repository baseline

The Android demo currently exposes BCS, Bank and Primary category filters; class/subject/chapter hierarchy is not documented as implemented.

## Dependencies and safety gates

Needs an Owner-approved curriculum taxonomy and stable class/subject/chapter identifiers before content import or backend integration.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
