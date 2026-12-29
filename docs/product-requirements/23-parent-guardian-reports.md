# Parent and guardian progress reports

**Requirement ID:** LS-REQ-23
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

A verified parent or guardian can view an authorized child's learning progress and performance reports.

## Acceptance criteria

- [ ] Provide a separate parent/guardian role and verified child-to-guardian linking/consent process.
- [ ] Show appropriate summaries such as study activity, completed exams, scores and topic progress without exposing unnecessary data.
- [ ] Clearly identify report date range and data freshness; handle missing data without misleading conclusions.
- [ ] Allow guardians to manage notification/report preferences and revoke access where permitted.
- [ ] Keep each guardian restricted to only the child accounts they are authorized to view.

## Current repository baseline

A parent/guardian portal or child-progress sharing workflow is not documented in the current Android Demo milestones.

## Dependencies and safety gates

Requires Owner-approved safeguarding, guardian identity/relationship verification, child/guardian consent and applicable privacy/legal review, role-based authorization and audit logging. Do not expose minors' data through public links or unverified accounts.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
