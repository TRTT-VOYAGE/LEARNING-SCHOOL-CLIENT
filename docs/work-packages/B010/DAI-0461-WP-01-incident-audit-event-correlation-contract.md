🔥🦅👑💎🤖🦅🔥

# B010 · DAI-0461 · WP-01 — Incident Audit Event Catalogue & Correlation Contract

> **Status:** Proposal for Owner / platform-operations / security / privacy / domain-owner review; documentation-only.
> **Parent loop:** DAI-0454 WP-01 / PR #95 — Platform Incident Lifecycle.
> **Related work:** #96 command/handoff; #97 communications; #98 corrective action; #99 evidence provenance; #100 impact assessment; #101 recovery validation.
> **Authoritative baseline:** B008 / DAI-0351 audit & platform activity; B003 / DAI-0101 authorization matrix.
> **Permanent ledger:** Mother PR #53 — permanently OPEN / DRAFT / UNMERGED.
> **Target:** main.

## 1. Loop discovered and gap

Incident event → authorized domain action → audit event → correlation across command, evidence, communication, recovery and corrective work → authorized investigation → verified correction/source acknowledgement → refreshed incident and operational history.

DAI-0454 requires append-only history for incident declaration, classification, assignment, escalation, mitigation, recovery, resolution, review and closure. B008 defines the general audit envelope and candidate event taxonomy. The incident contracts #96–#101 create more detailed command, communication, evidence, impact and recovery decisions. A distinct incident-specific mapping is still needed so each material transition and decision has a stable event meaning, actor/tenant/resource attribution, policy context and cross-record correlation without duplicating B008's general audit platform.

## 2. Bounded outcome

Define an incident-specific event catalogue and correlation contract that maps material lifecycle/decision events to the B008 audit envelope and links related records without turning incident notes into an unrestricted audit payload store.

Included:
- event families and stable namespaced event identifiers;
- event trigger and authoritative producer for each family;
- actor, incident, tenant/resource, source, policy and correlation references;
- mapping between incident, command, evidence, communication, impact, recovery and corrective-action records;
- correction, duplicate, late-event and out-of-order semantics;
- access, minimization and audit-of-audit expectations;
- synthetic validation cases.

Excluded:
- production event bus, audit database, logging pipeline, SIEM or search implementation;
- enabling every candidate event in B008;
- full request/response bodies, secrets, raw personal data or restricted evidence payloads;
- selecting retention periods, cryptographic methods or audit vendors;
- replacing B008's general audit envelope or B003 authorization decisions;
- claims of legal compliance or tamper-proof storage.

## 3. Incident event families

The future catalogue should consider the following event families. Each event must receive an owner, purpose, classification, trigger definition and approved access policy before runtime enablement.

| Family | Example event meaning | Authoritative producer |
|---|---|---|
| Intake and declaration | Incident reported, validated, declared, rejected or linked as duplicate | Incident lifecycle |
| Classification and impact | Impact assessment created, reviewed, corrected or superseded | Impact assessment |
| Command and ownership | Lead assigned/accepted, decision recorded, handoff accepted/declined | Command/handoff |
| Evidence | Evidence referenced, captured, integrity-checked, restricted, invalidated or superseded | Evidence source/custodian |
| Communication | Update drafted, approved, withheld, routed, corrected or delivery reconciled | Incident communications / B007 adapter |
| Mitigation and recovery | Mitigation recorded, criterion evaluated, recovery validated, resolution approved or reopened | Incident/recovery owner |
| Corrective action | Finding/action accepted, deferred, implemented, verified, closed or reopened | Corrective-action owner |
| Source feedback | Source-domain acknowledgement, authoritative version changed, recurrence observed | Owning domain |

The catalogue is a discovery set, not authorization to log every event. Low-value reads and sensitive payload details are excluded unless separately justified and approved.

## 4. Canonical incident audit mapping

Every enabled event should map to B008's versioned audit envelope, including where applicable:
- stable audit event ID, event type and schema version;
- source incident ID and typed resource reference;
- authoritative actor/service identity and role/policy reference;
- tenant scope derived from trusted server context;
- source component/domain and source record/version;
- action and explicit outcome (success, denied, failed, indeterminate);
- occurred-at and recorded-at timestamps;
- correlation ID and causation/parent-event reference;
- data classification and minimum necessary reason code;
- linked record IDs/versions for command, evidence, assessment, update, recovery and action.

Client-supplied actor, tenant, role, outcome or policy values are not trusted. Do not copy raw evidence, message bodies, credentials, personal data or arbitrary free text into the audit envelope.

## 5. Correlation and lineage rules

1. Preserve each domain record's own stable identity and version; correlation links do not merge records.
2. Use a shared incident correlation reference plus typed record references to connect work across domains.
3. Distinguish causation from temporal association; do not infer one event caused another merely because timestamps are close.
4. Corrections and supersessions create linked events and preserve prior decision context.
5. Duplicate ingestion is idempotently recognized without silently dropping evidence of a source retry where that retry is material.
6. Late/out-of-order events preserve source occurrence time and audit recorded time separately.
7. A missing audit event is an observable integrity/coverage gap, not proof the underlying action did not occur.
8. Source domains remain authoritative for their own records; B010 cannot rewrite source history.

## 6. Access, privacy and integrity boundaries

- Apply B003-approved server-side authorization and B008 audit-read/export controls; this contract grants no role or permission.
- Restrict cross-tenant correlation and sensitive incident references to explicitly approved specialist access.
- Audit access to restricted incident evidence and privileged event exports under the applicable approved policy.
- Keep event metadata privacy-minimized; precise location, device identifiers, contact details and message content are not default fields.
- Integrity verification, retention, deletion, backup and legal-hold behavior remain B008/Owner policy decisions.
- If actor, tenant, source or policy context is ambiguous, reject or quarantine according to approved event risk; never guess.

## 7. Failure and edge cases

Synthetic tests must cover: missing actor attribution; forged tenant context; duplicate event delivery; late/out-of-order command handoff; correction after a communication was delivered; event referencing a superseded evidence version; incident ID collision across tenants; unauthorized cross-tenant correlation; missing audit acceptance for a high-risk transition; partial event publication; and source record unavailable during correlation.

## 8. Acceptance criteria

- [ ] Every enabled incident event has a stable name, owner, purpose, trigger and classification.
- [ ] Incident lifecycle and decision events map to the B008 audit envelope.
- [ ] Actor, tenant and policy context come from trusted authorization sources.
- [ ] Command, evidence, impact, communication, recovery and corrective-action records retain independent identities.
- [ ] Correlation distinguishes causation, association and supersession.
- [ ] Duplicate, late and out-of-order events have explicit handling.
- [ ] Missing audit coverage is observable and never represented as proof of no action.
- [ ] Restricted cross-tenant access and audit export remain separately authorized.
- [ ] Payloads, secrets and unnecessary personal data are excluded.
- [ ] Synthetic tests cover attribution, tenant isolation, correction, duplication and missing audit evidence.
- [ ] No event bus, storage implementation, retention constant, vendor or legal claim is invented.

## 9. Dependencies and implementation gates

Dependencies: B008 / DAI-0351 audit contract; B003 / DAI-0101 authorization proposal; DAI-0454 lifecycle; #96 command; #97 communications; #98 corrective actions; #99 evidence provenance; #100 impact assessment; #101 recovery validation.

Before runtime implementation, Owner/domain owners/security/privacy must approve the event catalogue, event ownership, high-risk transition coverage, correlation policy, access matrix, data classification and retention/integrity design.

## 10. Provenance and boundary

Original AI-assisted documentation for this repository. No third-party policy text, real incident data, personal data, secrets or production configuration included. Documentation proposal only; no event collection, audit storage, cross-tenant search or production integration is created.

**Status:** proposal-only pending Owner and specialist review.

🔥🦅👑💎🤖🦅🔥