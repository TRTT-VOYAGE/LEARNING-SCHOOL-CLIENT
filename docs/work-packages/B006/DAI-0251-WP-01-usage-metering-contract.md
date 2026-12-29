# DAI-0251-WP-01 — Provider-Neutral Usage Metering and Limits Contract

🔥🦅👑💎🤖🦅🔥

**Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`  
**Parent:** [Permanent Mother PR #53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53)  
**Batch:** B006 — Usage metering & limits  
**Feature:** DAI-0251 — Usage event and quota evaluation foundation  
**Work package:** DAI-0251-WP-01  
**Status:** Proposed contract only. No metric catalogue, quota value, overage price, retention duration or enforcement policy is approved by this document.

## 1. Outcome

Define a provider-neutral, auditable contract for recording tenant-scoped usage facts and evaluating approved limits. The contract is intended to let future modules report consumption consistently without conflating usage measurement, subscription status, module entitlement, authorization or financial billing.

This is a documentation proposal. It does not activate metering, enforce a quota, charge for overage or expose customer usage data.

## 2. Scope

This package defines:

- Conceptual usage-event fields and validation requirements.
- Tenant, module, metric and source attribution boundaries.
- Idempotent ingestion and duplicate/out-of-order handling.
- Aggregation windows and correction/reconciliation expectations.
- A fail-closed quota evaluation contract with explicit indeterminate outcomes.
- Separation between operational limits, product entitlements and financial billing.
- Privacy, retention, access and audit requirements.
- Acceptance criteria and implementation gates.

## 3. Domain separation

| Concern | Responsibility | B006 boundary |
|---|---|---|
| Identity (B001) | Identify the authenticated actor/service. | Attribute an event to a verified actor or service identity; do not authenticate the caller here. |
| Tenant/workspace (B002) | Establish tenant context and isolation. | Every accepted tenant usage event is bound to one verified tenant context. |
| Role/permission (B003) | Authorize an action. | Usage data never grants a role or permission. B003 PR #79 remains an open proposal. |
| Module entitlement (B004) | Decide whether a module/feature is available. | A quota result is not an entitlement decision. B004 PR #81 remains an open proposal. |
| Subscription (B005) | Record approved subscription lifecycle. | Subscription state may be an input to a separately approved policy; it is not proof of a quota or billing rule. B005 PR #82 remains open. |
| Usage metering (B006) | Record and summarize consumption facts. | Measure only approved metrics with defined units and semantics. |
| Billing/finance | Determine monetary obligations. | B006 does not calculate charges, invoices, taxes, credits or overage amounts. |

The same usage event may be consumed by several authorized systems, but each consumer must have a documented purpose and access boundary.

## 4. Conceptual usage event

The following fields describe a proposed logical event, not a finalized database schema or API:

- `event_id`: stable, opaque identifier used for deduplication.
- `tenant_id`: verified tenant scope.
- `metric_key`: stable identifier from an approved metric catalogue.
- `quantity`: non-negative measured amount, subject to metric-specific precision and bounds.
- `unit`: canonical unit defined by the metric catalogue (for example, requests or bytes); never infer units from a display label.
- `occurred_at`: time the measured activity occurred, represented in UTC.
- `recorded_at`: time the metering service accepted the event, represented in UTC.
- `source_type` and `source_id`: allowlisted producer identity and opaque source reference.
- `module_key`: optional approved module attribution.
- `dimensions`: optional, allowlisted, low-cardinality attributes needed for aggregation.
- `schema_version`: version of the event contract.
- `correlation_id`: optional opaque trace reference.

Do not place message bodies, question/answer content, student records, personal identifiers, credentials, payment data, secrets or unrestricted free-form text in usage events. Dimensions must be explicitly allowlisted and reviewed for privacy and cardinality.

## 5. Metric catalogue contract

Each metric must be registered and reviewed before ingestion or quota use. Proposed metadata:

- Stable `metric_key` and human-readable display name.
- Clear business definition and what is counted.
- Canonical unit, precision and valid quantity range.
- Event producer(s) and source authentication requirement.
- Aggregation semantics (sum, count, maximum, unique count or other explicitly defined operation).
- Aggregation window and timezone rules.
- Whether corrections or reversals are supported and how they are represented.
- Data classification, purpose, retention and access roles.
- Whether the metric is informational, operational-limit relevant or eligible for a separately approved financial consumer.
- Version and effective date.

A metric with ambiguous semantics, unknown unit, unapproved producer or unreviewed privacy impact must not be used for quota enforcement or financial decisions.

## 6. Ingestion and idempotency

- Authenticate and authorize the producer using the platform's approved service boundary before accepting events.
- Validate tenant scope independently of caller-supplied payload values.
- Validate metric registration, schema version, unit, quantity and timestamp bounds.
- Enforce idempotency using `event_id` within a documented uniqueness scope.
- A duplicate event must not increase aggregate usage a second time.
- Invalid events must be rejected or quarantined with a safe reason code; do not silently coerce units or quantities.
- Late and out-of-order events must follow a documented watermark/correction policy; do not silently rewrite finalized aggregates.
- Retried delivery must produce the same logical outcome.
- Record ingestion outcome and correlation reference without logging sensitive payload content.

## 7. Aggregation and reconciliation

- Aggregates must be reproducible from accepted events or from a documented checkpoint plus event history.
- Define fixed UTC window boundaries for machine calculations; local display formatting belongs to the experience layer.
- Keep raw-event and aggregate access separately permissioned.
- Record aggregation version, input range/watermark, calculation time and reconciliation status.
- Corrections must be represented by traceable adjustment/reversal events or an equally auditable mechanism.
- Reconciliation must detect missing, duplicated, late, malformed and inconsistent events.
- A partial or stale aggregate must be marked as such; it must not be presented as authoritative.
- Retention, archival and deletion periods remain unapproved until privacy/legal and operational review.

## 8. Quota evaluation contract

A future quota evaluator should return one of three explicit outcomes:

| Outcome | Meaning | Required behavior |
|---|---|---|
| `ALLOW` | Fresh, authoritative usage and an approved policy establish that the requested operation is within its limit. | Caller may continue only if separate authorization and entitlement checks also pass. |
| `DENY` | An approved policy and authoritative usage establish that the operation would exceed a limit or is otherwise disallowed. | Deny the limited operation and return a safe, non-sensitive reason. |
| `INDETERMINATE` | Policy is missing/ambiguous, data is stale/incomplete, metric is unknown, or evaluator dependencies failed. | Do not treat as ALLOW. Apply a separately approved fail-safe behavior and surface an operational signal. |

Evaluation inputs should include tenant, metric, requested quantity, relevant time window, approved limit-policy version and an authoritative usage snapshot. The evaluator must define concurrency behavior so simultaneous requests cannot bypass a hard limit through stale reads or race conditions.

A quota decision must not be cached beyond the policy's approved freshness window. Any cache key must include tenant, metric, policy version and applicable window. Do not expose another tenant's aggregate or quota result.

## 9. Limit categories and non-assumptions

Potential limit categories may include request volume, storage consumption, active seats, workflow executions or other approved resources. These are examples for discovery only, not an approved product metric catalogue.

This document does not set:
- Any numeric quota, included allowance, plan entitlement or hard/soft limit.
- Any warning threshold, grace period, burst allowance or reset schedule.
- Any overage rate, monetary charge, invoice rule, credit or refund.
- Any subscription-to-quota mapping or plan-specific commercial terms.
- Any metric retention duration or customer-visible analytics promise.

Limits must not be inferred from plan names, UI copy, existing demo data or undocumented defaults.

## 10. Privacy, security and access controls

- Enforce tenant isolation on ingestion, aggregation, query, export and administrative access.
- Use least-privilege service identities and explicit permission checks for raw events and aggregates.
- Minimize event fields and dimensions to the approved measurement purpose.
- Apply input size, rate and cardinality bounds to prevent abuse and uncontrolled storage/cost.
- Protect event integrity in transit and at rest using platform-approved controls.
- Redact sensitive values from logs, traces and error messages.
- Audit privileged queries, exports, corrections, policy changes and manual adjustments.
- Define retention, deletion, legal hold and data-subject handling before production use.
- Use synthetic events and tenants for development and staging validation.

## 11. Failure behavior

- Missing tenant context, unknown metric, invalid unit, invalid signature/producer identity or malformed event: reject or quarantine.
- Duplicate event: return the previously recorded logical result; do not double count.
- Stale or incomplete aggregate: mark unavailable/stale and return `INDETERMINATE` for decisions requiring freshness.
- Missing quota policy or unresolved policy version: return `INDETERMINATE`; never assume unlimited access.
- Evaluator timeout or dependency failure: never fabricate an `ALLOW` decision.
- Reconciliation mismatch: raise an auditable operational exception and preserve source evidence.
- Manual correction: require authorized actor, reason, evidence and before/after record.

## 12. Acceptance criteria

- [ ] Every ingested event uses an approved metric key, schema version, canonical unit and verified tenant context.
- [ ] Duplicate event delivery cannot double count usage.
- [ ] Invalid, stale, malformed and out-of-order events follow explicit rejection/quarantine/correction behavior.
- [ ] Aggregates expose freshness and reconciliation state.
- [ ] Quota evaluation returns only `ALLOW`, `DENY` or `INDETERMINATE` with documented semantics.
- [ ] An indeterminate or stale result is never silently treated as allow.
- [ ] Concurrent requests cannot bypass a configured hard limit.
- [ ] Tenant isolation is tested for ingestion, aggregation, query and export paths.
- [ ] Sensitive payloads and personal data are excluded from usage events by default.
- [ ] Synthetic tests cover duplicate, retry, late event, correction, missing policy, stale aggregate and evaluator outage.
- [ ] No financial charge or customer-facing quota promise is inferred from this contract.

## 13. Dependencies and implementation gates

**Proposed dependencies:** B001 identity and B002 tenant foundations; B003 role/permission contract PR #79; B004 entitlement contract PR #81; B005 subscription lifecycle contract PR #82. The latter three PRs are currently open proposals, not merged or approved production policy.

Before implementation:
1. Reconcile and obtain Owner approval for B003, B004 and B005 contracts and any conflicting policy.
2. Approve the metric catalogue, units, aggregation semantics, quota model and operational behavior.
3. Complete threat modelling for tenant spoofing, event replay, cardinality abuse, race conditions, data exfiltration and administrative correction.
4. Complete privacy/data-classification and retention review.
5. Define authoritative event producer identities, ingestion reliability, reconciliation ownership and operational SLOs.
6. Validate with synthetic tenants/events and negative cross-tenant tests in staging.
7. Review any financial consumer separately; B006 does not authorize billing or charging.
8. Verify required repository reviews and CI against the exact implementation commit.

No production metering, quota enforcement or billing integration is authorized by this document.

## 14. Explicit non-goals

- No production usage collector, database schema, API, queue, worker, dashboard or quota evaluator is implemented.
- No numeric quotas, plan allowances, overage prices, billing rules or retention durations are selected.
- No payment, invoice, tax, refund or subscription runtime is changed.
- No real customer, student, employee or financial data is introduced.
- No production secrets, credentials, provider integrations or deployment settings are changed.
- No claim is made that usage metering, limits, billing or analytics are live or production-ready.

## 15. Provenance and validation

Original AI-assisted documentation prepared for the repository's B006 planning scope and the existing B001–B005 contract direction. No third-party code, text or assets are intentionally reproduced. No personal data, credentials or production usage data are included.

Documentation validation checklist:
- [x] Maps to B006 / DAI-0251 and a distinct usage measurement/limit outcome.
- [x] Separates measurement, quota evaluation, entitlement, authorization and financial billing.
- [x] Defines event validation, idempotency, aggregation, reconciliation and fail-closed semantics.
- [x] Leaves metrics, quota values, pricing, retention and enforcement policy unapproved.
- [x] Records privacy/security controls and high-risk implementation gates.
- [ ] Exact-head automated repository checks — pending.
- [ ] Owner review of metric and quota contract — pending.

---

**🔥🦅👑💎🤖🦅🔥**
