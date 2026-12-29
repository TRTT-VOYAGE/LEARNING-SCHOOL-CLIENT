# Daily study reminder notifications

**Requirement ID:** LS-REQ-12
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can receive a daily reminder to return to study.

## Acceptance criteria

- [ ] Ask for notification permission at an appropriate point and respect denial.
- [ ] Allow the student to enable/disable reminders and choose a preferred local time.
- [ ] Deliver no more than the configured daily reminder and respect device time zone and quiet-hour settings.
- [ ] Do not send marketing or account-specific sensitive information in notification text.

## Current repository baseline

Daily reminders and notification scheduling are not listed among the current Android demo milestones.

## Dependencies and safety gates

Requires notification permission UX, scheduling strategy, time-zone behavior and a clear opt-out.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
