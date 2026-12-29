# Previous-year board and BCS questions by year

**Requirement ID:** LS-REQ-13
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can browse previous-year board and BCS questions grouped and filtered by exam year.

## Acceptance criteria

- [ ] Separate board-exam and BCS question collections and label the exam/source clearly.
- [ ] Allow filtering by year and, where known, class/subject/chapter or BCS exam stage.
- [ ] Preserve question, options, correct answer and explanation metadata where verified.
- [ ] Show provenance, year/source verification and rights status; distinguish official past papers from community-contributed or reconstructed questions.

## Current repository baseline

The current Android Demo question bank contains illustrative questions; no verified year-indexed board/BCS past-paper corpus is documented as imported.

## Dependencies and safety gates

Requires an Owner-approved source list, rights/provenance checks, year taxonomy and validation of answer keys before ingestion. Do not scrape or import past papers under this requirements-only PR.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
