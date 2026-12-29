# Weak-topic and chapter performance insights

**Requirement ID:** LS-REQ-16
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

The app identifies topics and chapters where a student is struggling and suggests what to revise next.

## Acceptance criteria

- [ ] Aggregate a student's eligible attempts by chapter/topic using stable content taxonomy.
- [ ] Show sample size and a transparent performance measure; avoid strong conclusions from too few answers.
- [ ] Identify low-performing topics and link directly to relevant questions/notes for revision.
- [ ] Update insights when new attempts are recorded and allow students to understand how the insight was calculated.

## Current repository baseline

The current Demo has per-attempt scoring and answer review; longitudinal chapter-level diagnostics are not documented.

## Dependencies and safety gates

Requires reliable class/subject/chapter tagging, sufficient attempt history, account-scoped analytics and careful wording so estimates are not presented as definitive ability judgments.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
