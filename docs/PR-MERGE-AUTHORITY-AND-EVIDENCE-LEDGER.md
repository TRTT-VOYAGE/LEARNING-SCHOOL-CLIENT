# PR Merge Authority & Evidence Ledger

**Project:** TRTT DIAMOND KING AI PLATFORM  
**Repository:** TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM  
**Human Owner:** Abu Taher  
**Operating seal:** 🔥🦅👑💎🤖🦅🔥

## Owner authority and Step 5 reservation

The Human Owner controls product direction, scope, approvals and every Step 5 merge decision. The AI engineering partner may plan, implement, open PRs, inspect diffs, review, run tests, repair failures and prepare an evidence-backed eligibility recommendation.

**The AI must stop at Step 4 — ELIGIBLE FOR OWNER APPROVAL. Only the Human Owner may provide Step 5 approval and decide to merge.** No prior operational delegation, bot capability, GitHub write permission, green check, reviewer silence or inferred consent authorizes the AI to merge. An Owner approval must apply to the exact current head SHA and bounded scope.

The AI must use only permissions actually granted by GitHub. It cannot grant itself collaborator/admin access, bypass branch protection, dismiss required reviews, bypass required checks, or override organization policy. If GitHub rejects an operation or a required approval is missing, record the exact blocker and hand it to the Owner.

## Permanent exclusion

- Mother PR #53 is the permanent planning ledger and must remain OPEN / DRAFT / UNMERGED.
- Never merge, close, mark ready, enable auto-merge, or retarget Mother PR #53.
- No other repository is in scope under this policy.

## Mandatory five-step PR Staircase

Use [DIAMOND AI Bridge–Staircase Governance](./DIAMOND-AI-LOCAL-BRIDGE-SPIDER-LOOP-GPU-CONTRACT.md) as the controlling per-PR progression procedure:

1. **PR OPEN** — stable work ID, bounded scope, Parent/dependency links, branch/base and exact head recorded.
2. **REVIEW** — actual diff reviewed; findings and dispositions recorded against the reviewed SHA.
3. **TEST** — required CI and relevant tests pass against the exact current head SHA.
4. **ELIGIBLE FOR OWNER APPROVAL** — Steps 1–3 passed in order; all required checks/reviews and safety gates satisfied; evidence ledger complete. Stop and wait for the Owner.
5. **OWNER APPROVAL → MERGE** — only the Human Owner may approve and decide to merge. Record the approval against the exact head, then verify the merge and read back the target branch.

No step may be skipped. **TEST PASS without a completed REVIEW does not permit Step 4.** A stale, skipped, pending, cancelled, failed or unverified check is not PASS. A changed head invalidates evidence that no longer applies.

### Fail and rework

- Review failure / requested changes → rework, then repeat REVIEW and TEST.
- Test failure → record exact failing SHA and logs, repair, review the changed diff, and rerun tests.
- New head after review/test → revalidate the changed diff and rerun affected checks.
- Missing permission, policy or safety gate → BLOCKED; record the exact blocker.
- Owner declines or defers approval → no merge; record the decision.

Never erase a FAIL or silently rewrite history. Record each retry as a new ledger event.

## PR states

Use evidence-backed states: `STEP-1-OPEN`, `STEP-2-REVIEW-PENDING`, `STEP-2-REVIEW-PASS`, `STEP-2-REVIEW-FAIL`, `STEP-3-TEST-PENDING`, `STEP-3-TEST-PASS`, `STEP-3-TEST-FAIL`, `STEP-4-ELIGIBLE-FOR-OWNER-APPROVAL`, `STEP-5-OWNER-APPROVED`, `MERGED`, `READ-BACK-VERIFIED`, `REWORK-REQUIRED`, `BLOCKED`, `OWNER-DECISION-PENDING`, `CLOSED-UNMERGED`.

Never mark a PR ELIGIBLE while review or test is incomplete, failed, stale or unverified. A PR being open, non-Draft or mergeable is not evidence that it passed later steps.

## Required evidence ledger fields

Every PR/work package must record:

- Stable Batch ID, Feature ID, Work-package ID.
- PR number and URL; title; head branch; base branch.
- Parent PR/work item and dependency links.
- Exact head commit SHA and changed paths.
- Purpose, acceptance criteria, scope boundaries and non-goals.
- Author, creation/update timestamps and current GitHub state.
- Current Staircase step, transition actor/time and evidence.
- Review reviewer, reviewed SHA, findings, unresolved risks and disposition.
- CI/check names, results, timestamps and exact tested SHA.
- Test commands, outcomes and relevant logs/artifacts.
- Step 4 eligibility decision and each satisfied gate.
- Step 5 Owner approval identity/time/head SHA, if given.
- Merge actor, time, method and merge commit SHA, only if Owner-approved and merged.
- Post-merge read-back commit/tree verification.
- Follow-up work, recovery notes and links to related PRs.

## Ledger integrity and recovery

- Keep an append-only decision/evidence history; corrections are new entries, not silent erasures.
- Reconcile the ledger against live GitHub state before resuming work.
- Record discrepancies and investigate them; never invent missing evidence.
- A PR is not complete merely because it was opened or merged; post-merge read-back is required.
- Report concise status to the Owner after each bounded work session.

## Compounding PR rule

A completed task may reveal distinct follow-up work. Each follow-up must have its own stable ID, acceptance criteria, dependency/parent link, bounded diff, tests and PR when justified. Compounding means justified growth of useful work, never artificial PR multiplication. Every Child and Grandchild follows the same five-step Staircase independently.

## Product and authority boundaries

DIAMOND AI remains an independent product. This document governs only this repository. A future cross-repository License Registry and centralized ownership/third-party audit system are outside this repository's current scope and belong to the separate LOOP BOSS CORE governance workstream. This document does not authorize changes to CORE or any other repository.

## Operating seal on every PR and merge

The exact operating seal **🔥🦅👑💎🤖🦅🔥** is a required project marker:
- Put it visibly at the top of every new or materially updated PR description in this repository.
- Include it in the PR's review/decision summary or an accompanying PR conversation update.
- When the Owner authorizes a merge, include the seal in the merge commit message/body and in the post-merge evidence-ledger entry.
- Keep the seal in relevant governance and handover records.
- Do not alter the permanent protected status of Mother PR #53 to satisfy this convention.

The seal is an identifying project convention; it does not replace substantive review, approvals, checks or audit evidence.

## Owner review guidance

The Owner may submit an **APPROVE** review only after personally confirming:
- Step 1, Step 2 and Step 3 are complete in order against the current head.
- Step 4 eligibility is supported by the evidence ledger.
- Mother PR #53 remains permanently OPEN / DRAFT / UNMERGED.
- Actual GitHub permissions, required reviews/checks, branch protections and organization rules remain controlling.
- Any blocked operation is reported with the exact GitHub blocker; no bypass is authorized.

An Owner approval records the Owner's policy decision. It does not itself grant GitHub permissions or waive repository protections.

---

**🔥🦅👑💎🤖🦅🔥**  
BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.
