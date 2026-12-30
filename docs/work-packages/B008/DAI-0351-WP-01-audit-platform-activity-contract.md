# B008 · DAI-0351 · WP-01 — Audit & Platform Activity Contract

> **Status:** Proposal for Owner review; documentation-only.
> **Parent ledger:** Permanent Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).
> **Blueprint:** B008 — Audit & platform activity (DAI-0351–DAI-0400).
> **Baseline:** B001–B007 platform contracts and existing repository governance. B007 notification contract PR #84 has merged; its event/policy vocabulary is a related platform baseline, not a prerequisite for this audit contract.

## 1. Purpose and bounded outcome

Define a provider-neutral contract for recording, querying and reviewing security-relevant and business-relevant platform activity. The contract distinguishes an authoritative audit record from a user-facing activity timeline and from operational telemetry.

The goal is traceability: an authorized reviewer should be able to understand what happened, to which resource and tenant, by whom or by which system actor, under which policy context, and with what recorded outcome—without exposing unnecessary personal or confidential data.

This WP-01 is a documentation proposal. It does not create an audit service, logging pipeline, admin console, export job or retention policy.

## 2. Scope

Included:
- event taxonomy and minimum event envelope;
- actor, subject, resource, tenant and correlation attribution;
- immutable/append-only audit-record expectations and correction semantics;
- separation of audit records, activity timeline projections and operational logs;
- authorization, filtering and tenant-isolation boundaries;
- safe export and access-review expectations;
- retention, deletion and legal-hold decision hooks without numeric policy;
- integrity, monitoring, failure handling and testable acceptance criteria.

Excluded:
- production audit storage, event bus, database, API, worker, dashboard or deployment;
- collecting or importing real user/customer records;
- a specific logging, SIEM, analytics, cloud or storage vendor;
- numeric retention periods, legal-hold rules, export formats or service-level guarantees;
- unrestricted administrator visibility, cross-tenant search or silent impersonation;
- claims of legal compliance or certification.

## 3. Record classes and separation of concerns

| Record class | Purpose | Authority |
|---|---|---|
| Audit record | Evidence of a security-relevant or policy-governed action/event. | Authoritative, subject to integrity and access controls. |
| Activity timeline item | Human-readable projection of selected events for a user, tenant or resource. | Derived view; not a substitute for the audit record. |
| Operational telemetry | Diagnostics, performance and service health. | Operational signal; not a complete business/audit history. |
| Domain record/history | Current business object and its approved version/history semantics. | Governed by the owning domain contract. |

An activity timeline may omit low-value or sensitive details for usability, but it must link to the source audit reference where authorized. Operational logs must not be treated as a durable audit trail by default. Audit records must not become a dumping ground for full request/response bodies, secrets or arbitrary personal data.

## 4. Event taxonomy

A future event catalogue should classify events before implementation. Candidate groups include:

- **Identity and session:** sign-in outcome, sign-out, recovery initiation/completion, credential/security setting change.
- **Tenant and membership:** tenant lifecycle transition, invitation, membership change, workspace/branch relationship change.
- **Authorization and administration:** role assignment/removal, permission or policy change, privileged administrative action, access denial.
- **Entitlement and subscription:** approved module/entitlement or subscription state change, where authoritative domain events exist.
- **Data access and export:** sensitive record access where justified, bulk export request/completion, data deletion request/outcome.
- **Configuration and integration:** security-relevant configuration change, integration authorization change, key/secret rotation metadata (never secret values).
- **Platform support:** support case access, approved support intervention and exceptional access review.
- **Audit administration:** audit access, export, policy change, retention/legal-hold action and integrity verification.

This list is a discovery taxonomy, not approval to log every event. Each event type needs an owner, purpose, trigger definition, data classification, expected volume, access policy and retention decision. Avoid recording routine low-value reads unless a documented threat or regulatory requirement justifies it.

## 5. Canonical audit event envelope

A future implementation should define a versioned envelope with the following fields:

| Field | Requirement |
|---|---|
| audit_event_id | Stable unique event identifier, generated once and preserved through ingestion. |
| event_type | Namespaced, versioned event name from the approved catalogue. |
| schema_version | Envelope schema version. |
| occurred_at | Source event time in UTC, with clock-quality assumptions documented. |
| recorded_at | Time the audit subsystem accepted the record, in UTC. |
| tenant_ref | Tenant boundary where applicable; validated against authoritative context. |
| actor | Internal user, service, system or delegated actor reference; never infer identity from display text. |
| subject_ref | Optional user or entity affected by the action. |
| resource_ref | Typed identifier of the affected resource, minimized and access-controlled. |
| action | Normalized verb/action code. |
| outcome | Explicit result such as success, denied, failed or indeterminate. |
| reason_code | Optional stable reason code; avoid copying free-form sensitive explanations. |
| source_ref | Trusted originating service/component identifier and version. |
| correlation_id | Trace reference connecting related events without embedding payloads. |
| policy_ref | Optional policy/rule identifier and version used for the decision. |
| data_classification | Classification of included fields; default to the minimum necessary. |
| integrity_metadata | Storage/chain/signature metadata defined by a separately approved design. |

The envelope must not contain passwords, access tokens, session cookies, API keys, private keys, payment credentials, full message bodies or unrestricted request/response payloads. IP address, device identifiers, user-agent and precise location are not default fields; each requires a documented purpose, minimization, access and retention decision.

## 6. Actor attribution and trust

Actor attribution must distinguish:
- human user acting directly;
- service identity acting autonomously;
- system process or scheduled task;
- delegated action performed on behalf of another actor;
- support or administrative access under an approved workflow.

For delegated actions, record both the initiating actor and the executing principal where safe and meaningful, plus the delegation/policy reference. Never present an automated service action as a human action. Actor display names are mutable presentation data; audit identity must use stable internal references.

A client-supplied actor, tenant, role or outcome is untrusted. The authoritative server-side execution context must establish attribution. If actor attribution cannot be established, record an explicit unknown/system condition or reject the event according to the event's risk classification; do not guess.

## 7. Integrity, append-only behavior and corrections

Audit records should be append-only from the application perspective. Existing evidence must not be silently edited or deleted to correct a mistake. Corrections should be represented by a new linked correction/supersession event that identifies the prior event, reason code, authorizing actor and timestamp.

A future storage design must specify:
- tamper detection and integrity verification;
- event uniqueness and duplicate handling;
- ordering guarantees and treatment of late/out-of-order events;
- trusted time source and clock skew handling;
- restricted write paths and separation of duties;
- backup/restore and integrity re-verification;
- response to missing, malformed or integrity-failed records.

Append-only does not mean indefinite retention. Retention and deletion must follow an approved data-lifecycle and legal policy; the system must not invent a permanent retention period.

## 8. Authorization, tenant isolation and privileged access

- Enforce audit read/search/export authorization on the server side for every request.
- Scope tenant users to their authorized tenant and resource relationships.
- Do not allow tenant filters to be omitted in a tenant-scoped query.
- Separate permission to view ordinary activity from permission to view sensitive audit details or export evidence.
- Restrict platform-wide access to explicitly approved roles and documented purposes.
- Require strong attribution and reason capture for privileged support access.
- Do not create a hidden superuser, silent impersonation or unrestricted cross-tenant search path.
- Record audit-record access and export actions themselves, subject to an approved event policy.
- Treat missing, stale or indeterminate authorization context as deny.

B003 role/permission and B002 tenant semantics must be reconciled with their approved merged versions before runtime implementation. This proposal grants no permission.

## 9. Search, filters and activity timeline

A future query contract may support:
- bounded time range;
- event type/category;
- actor, subject and resource references;
- outcome and reason code;
- tenant scope derived from authorization, not trusted from the caller;
- correlation ID for investigation;
- pagination with stable ordering and cursor integrity.

Queries must have bounded result sizes and execution cost. Search results should expose only fields authorized for the caller. Timeline projections should use clear human-readable descriptions, stable event timestamps and links to source records where access is allowed. They must distinguish source event time from ingestion/recorded time and must not imply that omitted events never occurred.

Free-text search across sensitive payloads is out of scope. Search indexes and caches must preserve tenant isolation and follow the same retention/deletion policy as their source records.

## 10. Export and evidence handling

Audit export is a privileged operation, not a convenience feature. Before implementation, define:
- eligible roles and approved purposes;
- tenant/resource scope and independent authorization checks;
- fields that may be exported and redaction rules;
- bounded time range, record count and file size;
- export request/approval, actor attribution and audit event;
- integrity metadata and a way to verify completeness;
- secure delivery, expiry and access logging;
- handling of personal data, third-party data, legal holds and deletion requests.

Do not expose a public or guessable export URL. Do not send audit exports through an unapproved notification channel. No file format, retention duration, approval threshold or legal evidence standard is selected by this contract.

## 11. Retention, deletion and legal-hold hooks

Retention must be defined per event category and data classification by the Owner with qualified legal/privacy/security input where required. A future policy must address:
- purpose limitation and data minimization;
- retention start point and event-category schedules;
- deletion, anonymization or aggregation after expiry;
- legal hold and suspension of deletion;
- tenant termination and account deletion interactions;
- backups, replicas, indexes and exports;
- access logs for retention/deletion administration;
- evidence of completed or failed deletion actions.

This document sets no numeric duration and makes no legal determination. Indefinite retention is not the default. Where deletion is restricted, access should remain limited and the reason recorded.

## 12. Failure handling and observability

The design and tests must cover:
- duplicate event ingestion and idempotent handling;
- invalid schema or unknown event type;
- missing/invalid actor or tenant context;
- cross-tenant resource reference;
- delayed, out-of-order or future-dated event;
- storage unavailability or partial write;
- integrity verification failure;
- authorization change during a long-running query/export;
- export interruption, expiry or unauthorized retrieval;
- retention/deletion conflict with a legal hold;
- sensitive-field leakage into logs, indexes or timeline projections.

Audit loss must be observable. High-risk actions should define whether they fail closed, are blocked pending durable audit acceptance, or use an explicitly approved fallback. No silent drop or false success should be reported. Operational telemetry may report aggregate health but must not duplicate sensitive audit payloads.

## 13. Acceptance criteria for this contract

- [ ] Audit records, activity projections, operational telemetry and domain history are distinct.
- [ ] Event taxonomy has an owner/purpose/classification gate before events are enabled.
- [ ] Envelope identifies actor, tenant, subject, resource, outcome, source and correlation where applicable.
- [ ] Client-supplied identity/tenant/authorization metadata is never trusted.
- [ ] Append-only correction semantics and integrity expectations are explicit.
- [ ] Server-side tenant-scoped read/search/export authorization is required.
- [ ] Export is treated as privileged and auditable.
- [ ] Retention, deletion and legal hold remain policy decisions, not invented constants.
- [ ] Sensitive payloads, secrets and unnecessary personal data are excluded by default.
- [ ] Failure, integrity, concurrency and tenant-isolation cases have future test coverage.
- [ ] No vendor, numeric retention, SLA, legal compliance claim or production architecture is approved.

## 14. Dependencies and implementation gates

Before any runtime implementation, require:
1. Owner-approved event catalogue with event owners, purposes and classifications;
2. approved actor and tenant identity contracts reconciled against merged B001/B002 and approved authorization policy;
3. threat model for tampering, privilege escalation, tenant leakage and audit suppression;
4. privacy/data-protection review of each collected field and event category;
5. retention, deletion, backup and legal-hold policy approved by the appropriate decision-makers;
6. export and privileged-access policy, including separation of duties;
7. storage integrity, failure-mode and recovery design;
8. synthetic test plan covering tenant isolation, unauthorized access, duplicate/late events and tamper detection;
9. explicit implementation and deployment authorization.

## 15. Provenance and status

Original AI-assisted documentation prepared for this repository's B008 discovery scope. No third-party code, text or assets are intentionally included. No real user records, secrets, audit logs or production evidence are included.

**Status remains proposal-only.** This file does not approve an event catalogue, collection purpose, retention period, legal interpretation, export policy, production architecture or deployment. Owner review is pending.
