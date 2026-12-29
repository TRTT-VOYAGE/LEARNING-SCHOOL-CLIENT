# Question bank, correct answers and explanations

**Requirement ID:** LS-REQ-03
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

The question bank presents questions with answer options, the correct answer and a useful explanation.

## Acceptance criteria

- [ ] Questions are discoverable within the selected class, subject and chapter where configured.
- [ ] Each MCQ has a stable question ID, prompt, options, correct-answer reference and explanation.
- [ ] Answer reveal clearly distinguishes the correct option and explains why it is correct.
- [ ] Content source, attribution, licence and review status are tracked before any external question content is imported.

## Current repository baseline

The Android demo README documents illustrative questions with answer reveal and short explanations for BCS, Bank and Primary.

## Dependencies and safety gates

Do not import third-party question banks or real learner content without explicit Owner approval for source, paths, sample and scope.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
