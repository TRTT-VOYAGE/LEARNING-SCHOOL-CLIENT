# Search that returns answers, not just links

**Requirement ID:** LS-REQ-06
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

A student types a question or topic and receives relevant question-bank matches with the answer and explanation surfaced.

## Acceptance criteria

- [ ] Accept Bangla and English search text and tolerate common spelling variations where feasible.
- [ ] Search approved local question-bank content first and show matching question, correct answer and explanation.
- [ ] Clearly distinguish verified question-bank answers from external reference results; show source attribution for external material.
- [ ] Provide useful empty, loading, offline and error states; never fabricate an answer when no grounded result exists.

## Current repository baseline

Earlier search-engine work is tracked separately in the repository's open search PR chain; this requirement defines the student-facing answer-first behavior and does not merge or modify that work.

## Dependencies and safety gates

Search indexing and any external source/API require separate provenance, licence, privacy and Owner approval.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
