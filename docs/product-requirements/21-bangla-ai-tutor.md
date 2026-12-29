# Bangla AI tutor and explanations

**Requirement ID:** LS-REQ-21
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can ask questions in Bangla and receive clear, step-by-step explanations from an AI tutor.

## Acceptance criteria

- [ ] Accept Bangla questions and support mixed Bangla-English educational terms.
- [ ] Explain concepts step by step at the selected class/level, with examples where useful.
- [ ] Ground answers in approved learning materials when available and show sources/references.
- [ ] Clearly communicate uncertainty, avoid inventing facts or answer keys, and offer a way to report incorrect explanations.
- [ ] Apply age-appropriate safety and privacy controls; do not expose one student's personal learning data to another.

## Current repository baseline

The current Android Demo has a local question bank and answer explanations; a conversational AI tutor is not documented as implemented.

## Dependencies and safety gates

Requires Owner-approved AI provider/model, backend mediation, prompt and content safety policy, cost/rate limits, privacy/data-retention rules and evaluation against trusted Bangla educational examples. No student data or external AI service is connected by this PR.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
