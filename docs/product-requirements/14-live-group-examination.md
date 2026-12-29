# Live group examination

**Requirement ID:** LS-REQ-14
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can join a scheduled live exam and take it at the same time as other participants.

## Acceptance criteria

- [ ] Provide a scheduled exam lobby with clear start time, duration and participant eligibility.
- [ ] Synchronize exam start/deadline against an authoritative server clock rather than trusting device time.
- [ ] Handle late join, reconnect, duplicate submissions and temporary network loss without duplicate attempts or unfair extra time.
- [ ] Define whether questions/order are randomized and when answers/results become visible.

## Current repository baseline

The current Android Demo documents an individual timed MCQ exam; a concurrent multi-user live exam is not documented.

## Dependencies and safety gates

Requires an approved backend/realtime architecture, load and abuse testing, server-side scoring/submission rules, privacy controls and operational monitoring.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
