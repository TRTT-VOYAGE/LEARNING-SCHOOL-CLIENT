🔥🦅👑💎🤖🦅🔥

# B010 · DAI-0462 · WP-01 — Incident Recurrence & Problem Management Contract

> **Status:** Proposal for Owner / platform-operations / engineering / security / privacy / domain-owner review; documentation-only.
> **Parent loop:** DAI-0454 WP-01 / PR #95 — Platform Incident Lifecycle.
> **Related work:** #98 corrective-action verification; #100 impact reassessment; #101 recovery validation/reopening.
> **Authoritative baseline:** B008 / DAI-0351 audit & platform activity; relevant owning-domain contracts.
> **Permanent ledger:** Mother PR #53 — permanently OPEN / DRAFT / UNMERGED.
> **Target:** main.

## 1. Loop discovered and gap

Incident resolves → later signals or reports indicate recurrence → evidence and impact are reassessed → related incidents are correlated without erasing their identities → a problem record tracks a recurring failure pattern → bounded corrective actions are accepted by owning domains → independent verification and effectiveness observations → recurrence evidence updates the problem and may reopen incident learning.

DAI-0454 links related incidents and supports reopening. #98 defines corrective-action ownership, verification and effectiveness; #100 defines impact reassessment; #101 defines recovery validation and reopening. These contracts do not define a distinct cross-incident problem record, recurrence relationship criteria, pattern confidence, problem ownership, or a governed lifecycle for a suspected systemic issue. This WP fills that gap without claiming automated root-cause detection.

## 2. Bounded outcome

Define a provider-neutral problem record and recurrence-correlation process that preserves each incident's identity while connecting evidence-backed repeated or related failures to owned, verified improvement work.

Included:
- problem identity and relationship to one or more incidents;
- recurrence and similarity evidence, confidence and uncertainty;
- confirmed vs suspected shared contributing factors;
- problem ownership and domain acceptance;
- problem lifecycle, review and closure criteria;
- links to corrective actions, recovery evidence and source-domain feedback;
- reopening, supersession and duplicate problem handling;
- synthetic validation scenarios.

Excluded:
- automated anomaly detection, clustering, machine learning or telemetry ingestion;
- declaring common root cause from similarity or temporal proximity alone;
- numeric recurrence thresholds, risk scores, SLOs or SLA commitments;
- replacing incident, corrective-action or source-domain lifecycles;
- production remediation, deployment, external issue-tracker integration or staffing commitments;
- legal, regulatory or breach determinations.

## 3. Problem record

A future problem record should contain:
- immutable problem ID and schema version;
- title/summary describing the suspected failure pattern without asserting unverified cause;
- linked incident IDs and their relevant versions;
- evidence references and provenance/integrity state;
- recurrence observations with source, timestamp, affected capability and scope;
- similarity dimensions and explicit limitations;
- confirmed contributing factors, hypotheses and unknowns kept distinct;
- accountable problem owner and accepting source domain;
- related corrective-action IDs, dependencies and verification plans;
- current state, decision history and supersession/reopen links;
- source-domain acknowledgement and later effectiveness observations.

A problem record is not a replacement for incident records. Each incident retains its own timeline, impact, command decisions, evidence and closure/reopen history.

## 4. Recurrence correlation rules

1. Link incidents only when there is documented evidence of a meaningful shared capability, failure mode or contributing factor.
2. Temporal proximity, matching labels or similar symptoms alone are insufficient to claim a shared root cause.
3. Mark correlation as CONFIRMED, SUSPECTED, DISPUTED or INSUFFICIENT_EVIDENCE, with rationale and reviewer.
4. Preserve source evidence and the assessment version used for each link.
5. A new incident can link to an existing problem without being auto-merged into an earlier incident.
6. If new evidence disproves a link, supersede the relationship with a reason; do not delete the prior decision.
7. Cross-tenant or restricted incidents require specialist authorization and privacy review before correlation; do not reveal tenant identities in broad problem views.
8. A recurrence may reopen problem review or corrective work; incident reopening follows DAI-0454/#101 rules and is not automatic.

## 5. Problem lifecycle

Proposed lifecycle:
CANDIDATE → EVIDENCE_REVIEW → ACCEPTED → INVESTIGATING → ACTIONS_IN_PROGRESS → EFFECTIVENESS_REVIEW → RESOLVED
with DISPUTED, BLOCKED, DEFERRED, REJECTED, SUPERSEDED and REOPENED outcomes.

Rules:
- A candidate requires an accountable reviewer and at least one linked incident or source observation.
- Acceptance requires a bounded problem statement, evidence, uncertainty and an accepting owner/domain.
- Investigation does not imply a confirmed root cause.
- Corrective actions remain governed by #98; this record links to them but does not duplicate their lifecycle.
- Resolution requires evidence that approved actions were verified and the source domain acknowledged the resulting state, or an explicitly approved residual-risk/deferred disposition.
- New recurrence evidence after resolution reopens problem review while preserving the previous resolution record.

## 6. Feedback and ownership

- DAI-0454/#95 remains authoritative for individual incident lifecycle and incident reopening.
- DAI-0459/#100 supplies versioned impact/scope assessments for linked incidents.
- DAI-0460/#101 supplies incident recovery-validation outcomes and recurrence links.
- DAI-0457/#98 supplies corrective-action verification and operational-effectiveness follow-up.
- Owning domains accept or reject proposed corrective work and control their authoritative source records.
- B010 records links and review outcomes; it does not overwrite domain-owned facts or initiate production changes.
- Verified improvements feed the relevant source-domain signal; later recurrence can create a new incident and reopen problem review.

## 7. Failure and abuse cases

Synthetic tests must cover: unrelated incidents incorrectly grouped; shared symptom mistaken for root cause; one incident linked to multiple problems without rationale; recurrence after problem resolution; disputed cross-domain ownership; cross-tenant correlation leakage; restricted evidence exposed in broad problem summary; corrective action closed without verification; source domain rejects proposed correction; and prior correlation silently deleted.

## 8. Acceptance criteria

- [ ] Problem records have stable identity and preserve linked incident identities.
- [ ] Each recurrence link records evidence, version, confidence and reviewer rationale.
- [ ] Confirmed cause, suspected factor and unknown remain distinct.
- [ ] Similarity or timing alone cannot establish common root cause.
- [ ] Problem ownership and accepting domain are explicit.
- [ ] Lifecycle supports dispute, deferral, rejection, supersession and reopening.
- [ ] Corrective-action lifecycle remains authoritative in #98.
- [ ] Incident lifecycle/reopening remains authoritative in #95/#101.
- [ ] Source-domain acknowledgement and effectiveness evidence are traceable.
- [ ] Cross-tenant and restricted correlation is specialist-gated and privacy-reviewed.
- [ ] Synthetic tests cover false correlation, recurrence, ownership conflict and history preservation.
- [ ] No automated detection, numeric threshold, production change or legal claim is invented.

## 9. Dependencies and implementation gates

Dependencies: DAI-0454 incident lifecycle; DAI-0457 corrective action; DAI-0459 impact assessment; DAI-0460 recovery validation; B008 audit/activity; authoritative source-domain contracts.

Before runtime implementation, Owner/domain owners/security/privacy must approve correlation criteria, problem ownership, evidence requirements, cross-tenant safeguards, closure criteria and source-domain feedback authority.

## 10. Provenance and boundary

Original AI-assisted documentation for this repository. No real incident data, customer/tenant identities, secrets or third-party policy text included. Documentation proposal only; no automated correlation, production remediation, external tracker integration or deployment is created.

**Status:** proposal-only pending Owner and specialist review.

🔥🦅👑💎🤖🦅🔥