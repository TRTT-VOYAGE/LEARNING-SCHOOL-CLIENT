# LS-REQ-26 — Student profile and learning preferences

**Product:** DIAMOND AI Platform / Learning School  
**Batch:** B001 — Identity & account foundation  
**Proposed feature:** DAI-0002 — Student profile and learning preferences  
**Status:** Proposed for Human Owner review; not approved for implementation  
**Dependency:** DAI-0001-WP-01 — Provider-Neutral Identity Contract

## User outcome

An authenticated student can view a minimal profile associated with their own stable identity and manage only the profile and learning-preference fields explicitly approved for the product.

## Current baseline

The browser prototype contains a sample student profile and demo data. Those values are illustrative only; they do not prove account authentication, server-side ownership, persistence or real student-data isolation.

## Proposed behavior for review

- Display the current student's profile only after identity has been validated by the approved authentication boundary.
- Present a clearly defined set of editable profile and learning-preference fields.
- Save changes through an approved server/API contract; browser-local state is not an authoritative profile store.
- Show loading, read-only, save-success, validation-error, network-error and retry states.
- Preserve the last confirmed server value when a save fails.
- Prevent a student from reading or changing another student's profile by changing a client-side identifier or request parameter.

## Candidate field catalogue — not yet approved

| Candidate field | Proposed handling | Decision |
|---|---|---|
| Display name | Optional display label; not a legal identity claim | Owner review required |
| Preferred language | Resource/locale preference | Owner review required |
| Time zone | IANA time-zone identifier for display and scheduling | Owner review required |
| Accessibility preferences | Minimum user-selected presentation preferences | Owner review required |
| Avatar or uploaded image | Excluded from this first scope; requires separate privacy/storage review | Not included |

Email address, phone number, password, authentication factors, recovery secrets, date of birth, guardian details, role, permissions and legal identity attributes are explicitly excluded from this proposed field set.

## Acceptance criteria

- [ ] The feature remains a proposal until the Human Owner reviews and approves its field catalogue and user-visible behavior.
- [ ] The profile is linked to the stable opaque subject defined by DAI-0001-WP-01; it is not keyed by a mutable display name or email.
- [ ] Every profile read and write is authorized server-side for the validated current identity.
- [ ] Cross-account read/write attempts are denied and covered by negative tests before implementation can be approved.
- [ ] The approved field list is minimal, documented and localized without exposing unnecessary personal data.
- [ ] Save failures, validation errors, network failures and session expiry have explicit behavior.
- [ ] No real student data, credentials, tokens or secrets are used in development tests.
- [ ] Child-data, guardian/consent, retention, deletion and launch-jurisdiction privacy implications are reviewed before real-user use.

## Dependencies and decision gates

1. Owner review of this proposed feature and field catalogue.
2. Completion/approval of the DAI-0001 identity and session contract.
3. Approved student/guardian/admin role and authorization model.
4. Threat model and privacy/data-flow review.
5. Approved API contract and synthetic-account test plan before implementation.

## Explicit non-goals

- No login, registration, password reset, social sign-in or identity-provider selection.
- No production authentication, API, database, backend or external-service integration.
- No changes to the root `index.html`, browser prototype, Android runtime or demo data.
- No real student records, avatar uploads, payments, guardian workspace or admin impersonation.
- No claim of production readiness, compliance or live account isolation.

---

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
