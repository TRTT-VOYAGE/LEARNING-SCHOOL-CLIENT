# Leaderboard and student rankings

**Requirement ID:** LS-REQ-15
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can see their rank and compare scores with other eligible participants.

## Acceptance criteria

- [ ] Show ranking based on a published scoring and tie-break policy.
- [ ] Define ranking scope (exam, class, subject, cohort or all users) and time window.
- [ ] Use display names or privacy-safe identifiers; do not expose email, phone or private profile data.
- [ ] Prevent unsubmitted, invalid or duplicate attempts from affecting ranking and explain when results update.

## Current repository baseline

A shared leaderboard is not documented among the current Android Demo milestones.

## Dependencies and safety gates

Requires server-verified attempts, anti-abuse rules, consent/privacy policy and Owner-approved ranking scope. Avoid public exposure of minors' identities.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
