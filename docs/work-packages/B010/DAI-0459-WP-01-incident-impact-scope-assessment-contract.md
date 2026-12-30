🔥🦅👑💎🤖🦅🔥

# B010 · DAI-0459 · WP-01 — Incident Impact & Scope Assessment Contract

> **Status:** Proposal for Owner / product / platform-operations / security / privacy review; documentation-only.
> **Parent loop:** DAI-0454 WP-01 / PR #95 — Platform Incident Lifecycle.
> **Related children:** DAI-0455 command/handoff (#96), DAI-0456 communications (#97), DAI-0457 corrective action (#98), DAI-0458 evidence provenance.
> **Permanent ledger:** Mother PR #53 — permanently OPEN / DRAFT / UNMERGED.
> **Target:** main.

## 1. Loop discovered and gap

Source signals → evidence validation → impact/scope assessment → incident command decision → audience-safe communication → mitigation/recovery → verified source-domain update → reassessment on new signals.

DAI-0454 distinguishes impact, scope, urgency, severity rationale and confidence, but leaves the assessment method and change history at principle level. #96 needs a stable assessment input for command decisions; #97 needs verified audience-safe impact statements; #98 needs a baseline for corrective-action effectiveness. This WP defines the common assessment record and reassessment loop, not a severity scale or notification workflow.

## 2. Bounded outcome

Define a repeatable, evidence-backed assessment of affected capabilities, environments, tenant cohorts and user outcomes, including uncertainty, confidence, exclusions and reassessment history.

Included:
- assessment identity, version and incident linkage;
- affected capability and service dependency mapping references;
- observed impact, suspected impact and unaffected/unknown scope;
- evidence-backed cohort and environment scope;
- confidence, assumptions and exclusions;
- assessment changes and decision rationale;
- privacy-preserving aggregation and audience-safe summaries;
- reassessment triggers and source-owner confirmation.

Excluded:
- numeric severity/priority scores, thresholds or SLA/SLO promises;
- inventing affected-tenant, user, student or transaction counts;
- automated dependency discovery, telemetry or analytics implementation;
- legal impact, breach, financial loss or regulatory determinations;
- public communications or audience approval, which remain DAI-0456;
- production data access or tenant-level enumeration.

## 3. Assessment record

A future assessment should contain:
- immutable assessment ID/version and incident ID;
- assessor identity and assessment timestamp;
- affected service/capability and environment references;
- observed outcome and affected user journey/capability;
- evidence references and evidence snapshot version;
- confirmed, suspected, excluded and unknown scope;
- tenant/cohort dimensions only where authorized and privacy-reviewed;
- confidence statement and assumptions;
- dependencies and downstream capability references;
- impact change from prior assessment and rationale;
- source-domain owner acknowledgement or unresolved disagreement;
- approved internal summary and separately approved external-safe summary references.

Counts and cohort statements must be sourced from authorized, privacy-reviewed aggregates. Missing telemetry or unavailable data must be marked unknown, not zero or unaffected.

## 4. Assessment and reassessment loop

Proposed states:
`DRAFT → EVIDENCE_REVIEW → ASSESSED → COMMAND_REVIEWED → SUPERSEDED`
with `INCOMPLETE`, `CONFLICTED` and `WITHHELD` outcomes.

Reassessment triggers include:
- new or corrected source evidence;
- a changed service/dependency boundary;
- newly confirmed or ruled-out user impact;
- mitigation or recovery evidence;
- source-domain owner correction;
- discovery that a prior scope statement was incomplete or overbroad.

Rules:
1. Preserve each prior assessment version and its decision context.
2. Distinguish impact observed directly from impact inferred through dependencies.
3. Record unknown and unmeasured scope explicitly.
4. Do not treat absence of a signal as proof of no impact.
5. Material changes require command review before dependent communications are updated.
6. Source-domain owners can dispute or correct their domain facts; the assessment retains both the prior and corrected references.
7. External-safe summaries are derived only after privacy and communication approval.

## 5. Decision and feedback use

- DAI-0455 may use the current reviewed assessment for prioritization and workstream coordination.
- DAI-0456 may use only an approved audience-specific summary; this WP does not authorize disclosure.
- DAI-0457 may use the assessment version as a baseline for corrective-action verification and later effectiveness observations.
- DAI-0453 receives only source-owner-approved operational summaries; B010 does not overwrite domain-owned facts.
- A changed assessment may reopen incident review or corrective work, but does not silently rewrite earlier decisions.

## 6. Privacy, security and failure cases

Use minimum-necessary scope. Do not expose tenant identities or small-cohort counts in broad views. Do not infer identity or impact from support-case presence alone. Access to restricted security/privacy incidents remains specialist-gated.

Synthetic tests must cover: unknown scope misreported as zero; stale dependency map; duplicate tenant counting; cross-tenant aggregation leakage; unsupported affected-user count; conflicting source-owner statements; reassessment without version history; and external summary exposing internal assumptions.

## 7. Acceptance criteria

- [ ] Assessment versions are immutable and incident-linked.
- [ ] Observed, inferred, suspected, excluded and unknown scope are distinct.
- [ ] Every material claim references evidence and its version.
- [ ] Dependency-derived impact is distinguishable from direct observation.
- [ ] Missing data is not treated as zero or unaffected.
- [ ] Reassessment triggers and command review are explicit.
- [ ] Source-owner corrections and disagreements remain traceable.
- [ ] Privacy-preserving aggregation and small-cohort safeguards are defined.
- [ ] DAI-0456 remains authoritative for audience approval and disclosure.
- [ ] Synthetic tests cover stale, conflicting, incomplete and privacy-sensitive scope.
- [ ] No invented thresholds, metrics, customer counts or legal determinations appear.

## 8. Dependencies and implementation gates

Dependencies: DAI-0454 lifecycle/classification; DAI-0455 command review; DAI-0456 approved communications; DAI-0457 effectiveness feedback; DAI-0458 evidence provenance; authoritative service/dependency owners; B003 authorization and approved privacy policy.

Before implementation, Owner/domain owners/security/privacy must approve impact dimensions, data sources, aggregation controls, confidence language, reassessment authority and source-owner dispute resolution.

## 9. Provenance and boundary

Original AI-assisted documentation for this repository. No real tenant/customer/student data, production metrics, secrets or third-party policy text included. Documentation proposal only; no analytics, telemetry, data access, dashboard or production integration is created.

**Status:** proposal-only pending Owner and specialist review.

🔥🦅👑💎🤖🦅🔥