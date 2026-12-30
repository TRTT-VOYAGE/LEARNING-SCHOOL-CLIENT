# B007 · DAI-0301 · WP-01 — Platform Notification & Preference Contract

> **Status:** Proposal for Owner review; documentation-only.
> **Parent ledger:** Permanent Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).
> **Blueprint:** B007 — Platform notifications & preferences (DAI-0301–DAI-0350).
> **Dependencies:** B001 identity and B002 tenant/workspace foundations; B003 role/permission, B004 entitlement, B005 subscription and B006 usage contracts remain proposals until separately approved and merged.

## 1. Purpose and bounded outcome

Define a provider-neutral contract for platform notification events, user preference evaluation, message templates, delivery attempts and observable delivery status. The contract is intended to make notification behavior traceable and privacy-aware without selecting a vendor or authorizing production messaging.

This WP-01 establishes shared vocabulary and boundaries only. It does not specify the complete notification center UI, channel integrations, operational service-level objectives, customer communications policy or a production implementation.

## 2. Scope

Included:
- canonical notification intent and event envelope;
- separation of tenant, recipient, actor, event and correlation context;
- preference and consent decision boundaries;
- template identity, locale selection and versioning expectations;
- channel abstraction and delivery-attempt lifecycle;
- idempotency, retry classification and duplicate suppression expectations;
- delivery status, audit metadata and privacy safeguards;
- testable acceptance criteria and implementation gates.

Excluded:
- sending email, SMS, push, WhatsApp or other real messages;
- choosing or configuring a provider, credentials, domains, phone numbers or sender identities;
- production APIs, databases, queues, workers, dashboards or deployment;
- marketing campaigns, bulk messaging, billing notices or legal/compliance determinations;
- defining retention durations, delivery SLAs, pricing or customer-facing promises;
- collecting real recipient data or recording actual consent.

## 3. Core concepts

| Concept | Meaning |
|---|---|
| Notification event | A domain fact or approved platform event that may create a notification intent. |
| Notification intent | A request to inform one identified recipient about one event for one purpose. |
| Recipient | The account/user identity to whom the intent is addressed. |
| Tenant context | The organization/workspace boundary under which the event occurred, where applicable. |
| Preference | A recipient's configurable choice about eligible notification categories or channels. |
| Consent / lawful basis | A separate policy decision governing whether a communication purpose and channel may be used. It is not inferred from a preference toggle. |
| Template | A versioned content definition with locale and variable contract. |
| Delivery attempt | One provider-neutral attempt to hand a rendered message to a channel adapter. |
| Delivery status | The best-known state of an intent or attempt, with source and timestamp. |

An event is not itself proof that a message should be sent. A notification intent is not proof of delivery. A provider acceptance response is not proof that a human read the message.

## 4. Canonical event and intent contract

A future implementation should carry, at minimum:

| Field | Requirement |
|---|---|
| event_id | Stable unique identifier from the originating domain. |
| event_type | Namespaced, versioned event name; never overloaded with display text. |
| occurred_at | UTC timestamp for the source event. |
| tenant_id | Required when the event is tenant-scoped; validated against the recipient's authorized context. |
| actor_ref | Optional pseudonymous actor reference; avoid copying profile details. |
| recipient_ref | Stable internal recipient reference, not a raw email address or phone number. |
| purpose | Explicit purpose/category used by policy and preference evaluation. |
| correlation_id | Trace identifier linking source event, intent and attempts. |
| schema_version | Version of the event contract. |
| data_classification | Classification of included attributes; default to the minimum necessary. |

The notification intent should additionally identify an intent_id, selected template key/version, requested channel candidates, locale resolution result and policy-decision reference. Channel addresses and provider credentials belong only in appropriately protected adapter boundaries, never in general event logs.

Unknown schema versions, invalid tenant/recipient relationships, missing required purpose or malformed identifiers must be rejected or quarantined without sending.

## 5. Preference, consent and policy boundary

Preference evaluation and consent/lawful-basis evaluation are distinct checks:

1. Establish that the recipient exists and is eligible in the relevant tenant context.
2. Resolve the notification purpose and whether the event is allowed to create an intent.
3. Evaluate the applicable consent/lawful-basis policy for that purpose and channel.
4. Evaluate recipient preferences for categories and channels where preferences are applicable.
5. Apply mandatory platform/security notices only under an explicitly approved policy; do not silently relabel marketing or optional messages as mandatory.
6. Record a minimal decision outcome and policy version.

Possible outcomes: `ALLOW`, `SUPPRESS`, `DENY` or `INDETERMINATE`. Unknown or conflicting policy must not be treated as permission to send. A preference toggle must never create consent, override a withdrawal, or establish a lawful basis. The precise legal basis, categories, defaults, exceptions and jurisdictional rules require qualified review and explicit Owner approval before implementation.

Preference changes should be attributable, timestamped and auditable. The system should define how concurrent changes, account deletion, tenant departure and preference migration are handled before runtime work begins.

## 6. Template and localization contract

A template definition should include:
- stable template key and immutable version identifier;
- purpose/category and allowed channel(s);
- supported locale identifiers and deterministic fallback policy;
- subject/title and body/content variants appropriate to the channel;
- declared variables with type, required/optional status and safe rendering rules;
- content owner, provenance and approval state;
- accessibility requirements for text alternatives and meaningful links.

Rendering must escape untrusted variable content for the target format and reject undeclared variables. Templates must not embed secrets, authentication tokens, sensitive personal data or tenant data from another workspace. Locale fallback must be explicit and observable; silently mixing languages is not acceptable. No default copy, legal footer or translation is approved by this proposal.

## 7. Channel abstraction and delivery lifecycle

A channel adapter should expose provider-neutral operations and normalized outcomes. Candidate channels may include in-app, email, push and SMS, but this document selects none and authorizes none.

Suggested intent lifecycle:
- `CREATED` — intent recorded after source validation;
- `POLICY_CHECKED` — policy decision recorded;
- `SUPPRESSED` — no delivery requested due to preference/policy;
- `READY` — eligible and prepared for a channel;
- `QUEUED` — accepted by an internal delivery mechanism;
- `ATTEMPTING` — an adapter attempt is in progress;
- `ACCEPTED` — adapter/provider accepted the handoff;
- `DELIVERED` — delivery evidence received, if the channel supports it;
- `FAILED` — terminal failure under an approved retry policy;
- `EXPIRED` — intent exceeded an approved validity window;
- `CANCELLED` — explicitly withdrawn before completion.

Statuses must not be conflated. `ACCEPTED` must not be displayed as `DELIVERED`; `DELIVERED` must not be represented as `READ` unless a channel supplies reliable read evidence and policy permits its use. State transitions must be monotonic or use explicit correction events with provenance.

## 8. Idempotency, retries and ordering

- Use a deterministic idempotency key scoped to event, recipient, purpose and template intent so duplicate source events do not create duplicate user-visible notifications.
- Preserve the original event and correlation identifiers across retries.
- Classify errors as retryable, terminal or indeterminate; do not retry every failure.
- Apply bounded retries, backoff and jitter only after retry limits and operational policy are approved.
- Prevent concurrent workers from creating duplicate attempts for the same idempotency key.
- Respect channel/provider rate limits and recipient-level suppression controls.
- Define expiry and ordering rules for stale, superseded or time-sensitive notifications before implementation.
- Reconcile ambiguous provider outcomes before retrying to reduce duplicate sends.

No numeric retry count, delay, rate limit, expiry period or ordering guarantee is set here.

## 9. Privacy, security and tenant isolation

- Enforce recipient and tenant authorization on the server side; never trust a client-supplied tenant or recipient reference.
- Minimize payload data and avoid copying full domain records into notification events.
- Redact message bodies, addresses, tokens and sensitive variables from ordinary logs.
- Protect preference changes and delivery status reads with least-privilege authorization.
- Prevent cross-tenant template-variable resolution, recipient lookup and delivery-status access.
- Keep provider credentials in an approved secret-management boundary if a future provider is authorized.
- Define retention, export and deletion behavior through a separate approved data-lifecycle policy.
- Record administrative overrides with actor, reason, scope and policy version; do not create silent bypasses.

Threat modeling, privacy review, security review and data-protection assessment are prerequisites for any production channel implementation.

## 10. Audit and observability expectations

A future implementation should make it possible to trace:
- source event to notification intent;
- policy and preference decision, including policy version;
- template key/version and locale selection;
- channel selected and adapter version;
- each attempt's timestamp, normalized outcome and correlation ID;
- suppression, cancellation, correction and administrative override events.

Operational telemetry should use aggregate counts and safe identifiers. It must not expose message content or recipient contact details in broad dashboards. Any export or support access requires a separately approved role and audit policy.

## 11. Failure and edge-case expectations

The design and tests must cover:
- unknown recipient, disabled account or tenant mismatch;
- duplicate, delayed, out-of-order and malformed source events;
- missing or unsupported locale/template version;
- withdrawn consent or changed preference between intent creation and dispatch;
- invalid channel address without exposing it in logs;
- adapter timeout with an ambiguous provider outcome;
- provider throttling, outage and permanent rejection;
- user/tenant deletion while an intent is queued;
- concurrent preference edits and duplicate delivery workers;
- template variable injection and sensitive-data leakage;
- partial channel availability and unsupported delivery receipts.

When policy, recipient identity, tenant isolation or consent state is indeterminate, the safe result is no send until the issue is resolved.

## 12. Acceptance criteria for this contract

- [ ] Event, intent, recipient, tenant, purpose and correlation concepts are unambiguous.
- [ ] Preference is explicitly separated from consent/lawful-basis policy.
- [ ] Unknown or indeterminate policy cannot authorize a send.
- [ ] Template variables, locale fallback and provenance are versioned and testable.
- [ ] Intent and delivery-attempt statuses distinguish accepted, delivered and read.
- [ ] Idempotency and retry behavior have bounded, testable requirements.
- [ ] Tenant isolation and sensitive-data redaction are explicit.
- [ ] Failure and concurrency cases above have corresponding future test cases.
- [ ] No vendor, credential, numeric SLA, retention period or commercial policy is invented.
- [ ] Owner and qualified policy/security/privacy reviews are recorded before runtime implementation.

## 13. Dependencies and implementation gates

This contract depends on approved identity and tenant-context semantics. Role-based administration, module entitlement and subscription state may affect future notification capabilities but do not grant permission to message a recipient. B003–B006 remain open proposals until approved and merged; this document must not treat them as production policy.

Before implementation, require:
1. Owner-approved notification purposes and event catalogue;
2. approved preference categories, defaults and consent/lawful-basis matrix;
3. channel and provider decision with security/procurement review;
4. template ownership, localization and content approval;
5. data classification, retention and deletion decisions;
6. threat model, privacy review and tenant-isolation test plan;
7. exact API/schema design and synthetic test fixtures;
8. explicit implementation scope and deployment approval.

## 14. Provenance and status

Original AI-assisted documentation prepared for this repository. No third-party code, text or assets are intentionally included. No real recipient data, contact details, secrets or production delivery records are included.

**Status remains proposal-only.** This file does not approve product policy, legal interpretation, production architecture, a provider, or any message delivery. Owner review is pending.
