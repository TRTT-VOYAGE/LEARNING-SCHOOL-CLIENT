# DAI-0201-WP-01 — Provider-Neutral Plan and Subscription Lifecycle Contract

🔥🦅👑💎🤖🦅🔥

**Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`  
**Parent:** [Permanent Mother PR #53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53)  
**Batch:** B005 — Plans & subscription lifecycle  
**Feature:** DAI-0201 — Subscription lifecycle foundation  
**Work package:** DAI-0201-WP-01  
**Status:** Contract specification only; plan catalogue, commercial terms, billing provider and implementation are not approved by this document.

## 1. User and business outcome

Define a consistent, auditable lifecycle for a tenant's subscription relationship so future platform modules can distinguish a commercial subscription state from identity, tenant membership, role permission, module entitlement and feature rollout.

This package establishes a provider-neutral domain contract. It does not create a purchasable plan, set a price, authorize a charge or claim that subscriptions or billing are live.

## 2. Scope

This specification defines:

- The conceptual subscription record and its relationship to one tenant and an approved plan version.
- A minimal lifecycle state vocabulary and guarded state transitions.
- Trial, activation, renewal, scheduled change, cancellation, expiration and suspension concepts without assuming commercial policy.
- Effective-time and history requirements so changes are traceable and deterministic.
- The boundary between subscription status and B004 module entitlements.
- Failure, reconciliation and idempotency expectations for any future billing adapter.
- Acceptance criteria and explicit implementation gates.

## 3. Domain separation

The future system must keep these decisions independent:

| Concern | Question answered | This package's boundary |
|---|---|---|
| Identity (B001) | Who is acting? | No authentication or identity-provider choice. |
| Tenant/workspace (B002) | Which tenant is in context? | A subscription is associated with a tenant; tenant creation is out of scope. |
| Role/permission (B003) | May this actor perform this action? | Subscription state never grants a role or permission. |
| Module entitlement (B004) | Is a module/feature available to this tenant? | Subscription may be an input to a separately evaluated entitlement policy; it is not itself an entitlement decision. |
| Subscription (B005) | What is the tenant's approved commercial lifecycle state? | This package defines only the lifecycle contract. |
| Payment/billing adapter | What external financial event was confirmed? | No provider, payment method, charge, refund or invoice implementation is selected. |

A client-visible status or locally stored flag is never proof of payment, authorization or entitlement. Future protected actions must be checked server-side using the authoritative records and policy.

## 4. Proposed subscription record

The following are conceptual fields, not a finalized database schema or API:

- `subscription_id`: opaque, stable identifier.
- `tenant_id`: the tenant to which the subscription belongs.
- `plan_version_id`: immutable reference to the approved plan version, if a plan is selected.
- `status`: one of the lifecycle states in section 5.
- `effective_at`: time at which the current state becomes effective.
- `current_period_start` and `current_period_end`: optional period boundaries, only when an approved plan uses periods.
- `trial_start` and `trial_end`: optional trial boundaries, only when a trial policy is approved.
- `cancel_at_period_end`: proposed intent flag; it must not be interpreted as immediate cancellation.
- `scheduled_change`: optional, validated future change with an explicit effective time.
- `version`: monotonic concurrency/version marker.
- `created_at`, `updated_at`: audit timestamps.
- `source_reference`: opaque reference to a verified upstream event; never store payment credentials or secrets here.

Do not store full card numbers, security codes, bank credentials, provider access tokens or other payment secrets in this record.

## 5. Lifecycle states

The following state vocabulary is proposed for review:

| State | Meaning | Important constraint |
|---|---|---|
| `PENDING` | Subscription request exists but is not yet activated. | Must not grant paid access. |
| `TRIALING` | An explicitly approved trial is active. | Trial duration and eligibility require Owner-approved policy. |
| `ACTIVE` | The subscription is currently valid under its approved terms. | Does not bypass role checks or B004 entitlement evaluation. |
| `PAST_DUE` | A renewal/payment obligation is unresolved. | Grace behavior is undefined until approved; do not infer continued access. |
| `PAUSED` | Service is temporarily paused under an approved policy. | Resume conditions and access behavior require policy. |
| `CANCEL_SCHEDULED` | Cancellation is scheduled for a future effective time. | Current state remains effective until that time, subject to approved policy. |
| `CANCELED` | Subscription cancellation has taken effect. | No future renewal is implied. |
| `EXPIRED` | A fixed term or trial ended without an effective continuation. | Must not be conflated with payment failure. |
| `SUSPENDED` | An authorized control has temporarily blocked the subscription. | Reason, actor and review path must be audited. |

The implementation must distinguish an unresolved provider event from a confirmed state transition. Unknown or contradictory upstream data must be represented as an error/reconciliation condition, not silently mapped to `ACTIVE`.

## 6. Transition contract

Candidate transitions must be validated by a server-side domain service against the current version and an approved policy:

- `PENDING → TRIALING` only when trial eligibility and start are approved.
- `PENDING → ACTIVE` only after the approved activation condition is confirmed.
- `TRIALING → ACTIVE` only after the approved conversion condition is confirmed.
- `TRIALING → EXPIRED` when the authoritative trial end is reached without an approved continuation.
- `ACTIVE → PAST_DUE` only on a verified unresolved renewal obligation.
- `ACTIVE → CANCEL_SCHEDULED` when a cancellation request is accepted for a future effective time.
- `CANCEL_SCHEDULED → CANCELED` only when the scheduled effective time is reached and the transition is revalidated.
- `ACTIVE → PAUSED` or `SUSPENDED` only under an explicitly approved policy and authorized actor.
- `PAUSED → ACTIVE` only after the approved resume conditions are satisfied.
- `PAST_DUE → ACTIVE` only after the outstanding obligation is authoritatively resolved or an approved non-payment recovery path applies.
- Any unsupported, stale, duplicate or out-of-order transition must be rejected or quarantined for reconciliation.

This list is a proposed contract, not an exhaustive authorization to implement every transition. Every transition requires a reason code, actor/source, event reference, timestamp and before/after version.

## 7. Time, history and concurrency

- Store authoritative timestamps in UTC; present localized values only at the experience layer.
- Use explicit effective times for scheduled changes; do not infer them from client clocks.
- Preserve append-only subscription history for material state and plan-version changes.
- Apply optimistic concurrency or an equivalent compare-and-set guard to prevent stale updates.
- Make event handling idempotent using a stable event identity and deduplication window defined by the eventual provider contract.
- Define ordering and reconciliation behavior for delayed, duplicated, retried and out-of-order events before integration.
- Never overwrite a historical plan version's terms in place; create a new version after policy approval.

## 8. B004 entitlement boundary

B005 subscription status may be one input to the B004 entitlement decision, but it must not directly enable modules.

The future entitlement evaluator must separately consider the approved plan-version mapping, tenant-specific grants, module lifecycle, feature flags, role authorization and any explicit override policy. A subscription transition must not mutate roles or permissions.

Until B003 and B004 contracts are reconciled and approved, no production subscription-to-entitlement mapping is authorized. The open B003 PR #79 and B004 PR #81 are proposals, not merged production policy.

## 9. Failure and reconciliation behavior

- Provider timeout, missing event, invalid signature, unknown subscription reference or conflicting event order must fail closed for any action that depends on the unresolved fact.
- A webhook or callback must be authenticated and verified according to the selected provider's official documentation before it can affect state.
- Record a safe operational error and correlation reference; do not log secrets or full payment data.
- Support replay only through an idempotent, auditable reconciliation path.
- Manual correction, suspension and override require an authorized actor, reason, evidence and audit trail.
- Do not invent a grace period, retry schedule, dunning policy, refund rule, tax treatment or dispute outcome.

## 10. Acceptance criteria

- [ ] The subscription lifecycle states and transition table are reviewed and approved by the Owner before implementation.
- [ ] Each subscription is bound to exactly one tenant and an immutable plan version at the relevant effective time.
- [ ] Subscription status is distinct from identity, tenant membership, role permission and module entitlement.
- [ ] Invalid, stale, duplicate and out-of-order transitions are rejected or quarantined.
- [ ] State changes are version-guarded, idempotent where event-driven, and recorded in an append-only history.
- [ ] Scheduled cancellation/change behavior uses explicit UTC effective times.
- [ ] No paid access or module entitlement is inferred from a client-side flag.
- [ ] Synthetic tenants and simulated provider events cover positive, negative, retry and reconciliation paths before staging approval.
- [ ] No real payment credentials or production financial/customer data are required for contract validation.

## 11. Decisions deliberately left open

The following require explicit Owner and, where relevant, qualified finance/legal/security review:

- Plan names, included modules, limits, prices, currencies, tax treatment and billing cadence.
- Trial availability, duration, eligibility and conversion terms.
- Grace periods, retry/dunning schedule, suspension thresholds and restoration rules.
- Proration, upgrade/downgrade timing, refunds, credits, disputes and chargebacks.
- Payment provider, merchant-of-record arrangement, payment methods and invoice requirements.
- Cancellation rights, consumer/business terms, jurisdictional obligations and retention periods.
- Whether manual/offline grants are supported and who may authorize them.

No commercial terms or provider assumptions are created by this document.

## 12. Security, privacy and implementation gates

**HIGH-RISK implementation boundary.** This documentation package does not authorize payment processing or production subscription behavior. Before implementation:

1. Reconcile and obtain Owner approval for B003 role/permission and B004 entitlement contracts.
2. Approve the plan catalogue, commercial rules and state-transition policy.
3. Select a provider only after a documented comparison and official API/security review.
4. Complete threat modelling for webhook authenticity, replay, tenant isolation, privilege escalation, reconciliation and financial abuse.
5. Review privacy, financial records, tax, consumer and jurisdictional obligations with qualified specialists.
6. Use a sandbox/staging environment with synthetic tenants and provider test events.
7. Define observability, incident response, reconciliation ownership, backup and rollback.
8. Verify required repository reviews and CI on the exact implementation commit.

No payment SDK, API, database migration, secret, production endpoint, live charge, refund, invoice, customer record or deployment is included.

## 13. Explicit non-goals

- No pricing, plan catalogue entries or commercial offer is published.
- No payment provider or merchant-of-record is selected.
- No payment, invoicing, refund, tax or subscription runtime is implemented.
- No production database, API, authentication, Android app, WordPress integration or deployment is changed.
- No real customer, student or financial data is introduced.
- No claim is made that subscriptions, billing or module entitlements are live, compliant or production-ready.

## 14. Provenance and validation

Original AI-assisted documentation prepared for this repository from its B005 planning scope and the existing B001–B004 platform contract direction. No third-party code, text or assets are intentionally reproduced. No personal data, credentials or production financial data are included.

Documentation validation checklist:
- [x] Maps to B005 / DAI-0201 and one distinct subscription-lifecycle outcome.
- [x] Separates subscription lifecycle from B004 entitlement and B003 authorization.
- [x] Leaves all commercial, provider, tax and legal policy decisions open.
- [x] Defines fail-closed, audit, idempotency and reconciliation expectations.
- [x] Records high-risk implementation gates and non-goals.
- [ ] Exact-head automated repository checks — pending.
- [ ] Owner review of proposed lifecycle vocabulary and transition contract — pending.

---

**🔥🦅👑💎🤖🦅🔥**
