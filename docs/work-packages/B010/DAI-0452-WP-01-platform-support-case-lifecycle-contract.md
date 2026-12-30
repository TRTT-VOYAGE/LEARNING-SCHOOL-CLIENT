🔥🦅👑💎🤖🦅🔥

# B010 · DAI-0452 · WP-01 — Platform Support Case Lifecycle Contract

> **Status:** Proposal for Owner / product / support-operations / security / privacy review; documentation-only.
> **Batch:** B010 — Platform Admin & Support Console.
> **Feature:** DAI-0452 — Platform Support Case Lifecycle.
> **Parent ledger:** Permanent Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).
> **Related contracts:** B002 tenant lifecycle; B003 roles and authorization; B007 notifications; B008 audit and platform activity; B010 DAI-0451 privileged support sessions.
> **Target:** `main`
> **Operating seal:** 🔥🦅👑💎🤖🦅🔥

## 1. Bounded outcome

Define a consistent, tenant-aware lifecycle for platform support cases from intake through triage, investigation, resolution and closure. The case is the durable record of the customer's support request, decisions, communications and outcome. It is not itself an authorization grant to inspect or modify tenant data.

This WP establishes:
- a stable case identity and tenant/submitter context;
- required intake and classification metadata;
- explicit case states and permitted transitions;
- assignment, escalation and requester collaboration expectations;
- resolution, closure, reopening and duplicate-linkage rules;
- privacy, security, retention and audit boundaries;
- acceptance scenarios for a future implementation.

The separate DAI-0451 WP-01 governs privileged support-session access. A support case may justify requesting such a session, but opening or assigning a case never grants access or impersonation authority.

## 2. Scope and non-goals

Included:
- support-case identity and relationship to tenant, requester and affected service;
- intake channels as abstract sources, without selecting vendors;
- classification, severity/impact and urgency metadata;
- state machine, ownership, assignment and escalation;
- requester-visible status and communication history;
- resolution, closure, reopening and duplicate/related-case linkage;
- case-level access control and sensitive-data minimization;
- B007 notification and B008 audit integration boundaries;
- synthetic test cases and implementation gates.

Excluded:
- privileged tenant access or impersonation mechanics (DAI-0451);
- general platform role/permission definitions (B003);
- general audit-event catalogue or retention policy (B008);
- notification delivery, templates or preference semantics (B007);
- vendor/help-desk selection, SLA commitments, staffing or support hours;
- production support application, APIs, database, admin UI or deployment;
- collecting, importing or exposing real customer/student data;
- defining contractual response-time promises, legal retention periods or jurisdictional obligations without Owner and qualified review.

## 3. Case identity and intake contract

Every case must receive an immutable, unique case identifier and record:
- tenant or platform-level scope;
- authenticated requester identity, or a clearly marked unauthenticated intake source where anonymous intake is explicitly allowed;
- requester contact/response channel appropriate to the approved product policy;
- creation timestamp and source channel;
- concise subject and structured problem description;
- affected product/module and environment category, where known;
- issue category and impact/urgency classification;
- current owner/queue and current state;
- links to related incidents, duplicate cases or prior cases, where applicable;
- data-sensitivity classification and any handling restriction;
- current policy/schema version needed to interpret the case record.

The case record must distinguish the person reporting the issue, the person affected, the tenant owner and the support operator. These roles may be the same person but must not be conflated by assumption.

Intake validation must reject malformed identifiers and enforce tenant association server-side. The system must not trust a tenant ID, user ID, role or case priority supplied only by an untrusted client.

## 4. Classification and prioritization

Classification must use explicit, documented dimensions rather than an opaque free-text priority:
- **Category:** product defect, account/access, configuration, billing inquiry, security/privacy concern, how-to request, service availability, or another Owner-approved category.
- **Impact:** affected scope and functional consequence, expressed through a documented scale.
- **Urgency:** time sensitivity and whether a safe workaround exists.
- **Severity:** derived only through a published mapping of impact and urgency, if the Owner approves such a model.
- **Security/privacy flag:** routes the case to the separately approved restricted-handling process; it does not expose sensitive details to ordinary queues.

Do not invent numeric priority thresholds, SLA timers, response guarantees or escalation deadlines. Those require support-capacity evidence and Owner approval. A case reporter's requested priority may be captured as context but must not automatically override the approved classification.

Security incidents, suspected account compromise, privacy requests and potential data exposure must be flagged for the designated specialist workflow. This support-case contract does not replace incident response or legal/privacy request procedures.

## 5. Case lifecycle and transitions

Proposed states:

`NEW → TRIAGED → ASSIGNED → IN_PROGRESS → WAITING_FOR_REQUESTER / WAITING_FOR_INTERNAL / RESOLVED → CLOSED`

Additional states:
- `DUPLICATE`: linked to a canonical case; preserve its own identity and history.
- `CANCELLED`: requester withdrew the request or the case was created in error under an approved policy.
- `REOPENED`: a closed/resolved case is returned to active handling with a recorded reason.
- `ESCALATED`: escalation marker or state overlay with a destination and rationale; it must not erase the underlying lifecycle state.
- `RESTRICTED`: access-controlled handling for sensitive security/privacy cases; not a substitute for the case's operational state.

Transition rules:
1. NEW may enter TRIAGED only after required intake fields and tenant scope are validated.
2. TRIAGED may enter ASSIGNED when an eligible queue or owner accepts responsibility.
3. ASSIGNED may enter IN_PROGRESS when investigation begins and ownership is explicit.
4. IN_PROGRESS may enter either WAITING state only with a reason and a clear next-action owner.
5. WAITING_FOR_REQUESTER returns to IN_PROGRESS when the requester responds or the case is otherwise legitimately advanced.
6. WAITING_FOR_INTERNAL returns to IN_PROGRESS when the named internal dependency is resolved or the next action is accepted.
7. IN_PROGRESS may enter RESOLVED only with a documented outcome, resolution category and requester-safe summary.
8. RESOLVED may enter CLOSED under the approved closure policy; closure must preserve the resolution record.
9. CLOSED may enter REOPENED only with a reason and linkage to the prior resolution; reopening must preserve prior events and ownership history.
10. A duplicate case must link to a canonical case and retain requester communication and traceability; it must not silently disappear.
11. Every transition records actor, timestamp, reason and prior/new state. Invalid transitions are denied.

The exact closure waiting period and auto-close behavior remain Owner/product decisions; no timer is prescribed here.

## 6. Ownership, assignment and escalation

- Every active case has one accountable owner or explicitly named queue.
- Assignment changes record previous owner, new owner, actor, timestamp and reason.
- A case cannot be silently orphaned when an operator becomes inactive or loses eligibility; reassignment must be explicit.
- Escalation records the destination, rationale, urgency and handoff acknowledgement.
- Restricted security/privacy cases must be visible only to authorized specialist roles and approved reviewers.
- Tenant-facing users must not see internal-only notes, security triage details or privileged access evidence.
- Support operators may request a DAI-0451 support session when justified, but the case itself does not authorize that session.
- A case may be resolved without tenant data access; use the least intrusive available diagnostic path.

Queue capacity, staffing, operating hours and service-level targets require separate operational planning and approval.

## 7. Requester communication and collaboration

The case history must distinguish:
- requester-visible messages;
- internal support notes;
- automated status events;
- restricted security/privacy annotations.

Requirements:
- Never expose internal notes or restricted annotations through requester APIs or notifications.
- Preserve message author, timestamp, audience and edit/correction history.
- Corrections must be additive or versioned; do not silently rewrite material already relied upon.
- Requesters must receive a clear status and next action when the case is waiting on them, subject to approved notification preferences.
- Notification delivery is delegated to B007; this WP defines only the case event and audience intent.
- Avoid including credentials, tokens, full payment details, sensitive student records or unnecessary personal data in case descriptions and messages.
- Provide a safe path to request additional information without encouraging users to send secrets or unrestricted data exports.

Communication retention, attachment policy, supported channels and customer visibility rules require separate product/privacy approval.

## 8. Resolution, closure and related cases

A resolution record should include:
- concise requester-safe outcome;
- resolution category;
- whether a workaround or permanent fix was provided;
- linked product defect, incident, change or knowledge article where applicable;
- any remaining limitation or follow-up owner;
- resolution actor and timestamp.

A case must not be marked resolved solely because it was assigned, escalated, duplicated or left waiting. Closing a case must preserve its state history and linked evidence. Reopening must not erase the previous resolution.

Related/duplicate cases must retain independent identifiers and traceability. Linking cases must not grant access to another tenant's case or reveal its private contents. Cross-tenant aggregation, if ever required for platform-wide incident analysis, must use an approved, privacy-preserving process.

## 9. Security, privacy and audit boundaries

- Enforce tenant and case-level authorization server-side on every read, write, search, export and attachment operation.
- Default to least-privileged visibility; platform-wide support access is not implied by the existence of a case.
- Separate requester-visible content, internal notes and restricted annotations at the data and API boundary.
- Validate and safely handle all user-submitted text and attachments; do not execute or trust embedded content.
- Apply approved malware scanning and file-type/size controls before any future attachment is made available to operators.
- Minimize sensitive data and redact secrets before they enter the case record where feasible.
- Record case creation, reads of restricted records, state changes, assignment, escalation, export, attachment access and closure in a manner consistent with B008.
- Do not copy full sensitive payloads into audit events.
- Apply the approved retention, deletion, legal-hold and data-subject request policies; this WP does not invent retention periods.
- Prevent a requester or operator from modifying audit history or erasing prior state transitions.

## 10. Acceptance criteria

- [ ] Every case has an immutable identifier, tenant scope, requester context, source and creation timestamp.
- [ ] Reporter, affected person, tenant owner and support operator are represented as distinct roles.
- [ ] Intake validation and all case reads/writes enforce tenant and case authorization server-side.
- [ ] Category, impact, urgency and severity semantics are explicit and versioned.
- [ ] State transitions are defined, validated and recorded with actor, timestamp and reason.
- [ ] Every active case has an accountable owner or named queue.
- [ ] Escalation, waiting states, duplicate linkage, resolution, closure and reopening preserve traceability.
- [ ] Requester-visible messages, internal notes and restricted annotations are separated by access boundary.
- [ ] B007 receives only the approved notification event/audience intent; delivery semantics remain B007-owned.
- [ ] B008 audit evidence records case lifecycle and restricted access without duplicating sensitive payloads.
- [ ] A support case never grants privileged tenant access; DAI-0451 authorization remains independent.
- [ ] Synthetic tests cover cross-tenant access, invalid transitions, unauthorized note visibility, duplicate linkage, reassignment, closure/reopen and sensitive-data leakage.
- [ ] No numeric SLA, retention period, production system, vendor, real customer data, API, database, UI or deployment is invented or implemented.

## 11. Dependencies and implementation gates

Dependencies:
- B002 for tenant and account identity;
- B003 for case access and operator eligibility;
- B007 for notification events and requester preferences;
- B008 for audit/activity evidence;
- DAI-0451 WP-01 for any separately requested privileged support session;
- Owner-approved support taxonomy, restricted-case policy, customer communication rules and retention/privacy policy.

Before implementation, Owner/product/support-operations/security/privacy reviewers must approve intake channels, allowed requester types, category/impact taxonomy, severity mapping, assignment model, escalation path, closure/reopen behavior, attachment policy, requester visibility, notification events, retention and restricted-case access. Operational SLA commitments require a separate capacity-backed decision.

## 12. Provenance and implementation boundary

Original AI-assisted documentation prepared for this repository. No third-party code, copied support policy text, real customer/student data, secrets, credentials or production configuration are included.

This proposal changes documentation only. It does not create a support case service, ingest customer data, provide support access, send notifications, change permissions, or deploy software.

**Status remains proposal-only pending Owner, product, support-operations, security and privacy review.**

🔥🦅👑💎🤖🦅🔥
