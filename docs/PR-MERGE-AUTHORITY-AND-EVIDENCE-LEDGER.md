# PR Merge Authority & Evidence Ledger

**Project:** TRTT DIAMOND KING AI PLATFORM  
**Repository:** TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM  
**Human Owner:** Abu Taher  
**Operating seal:** 🔥🦅👑💎🤖🦅🔥

## Owner delegation

The Human Owner delegates day-to-day engineering execution for this repository to the AI engineering partner, including planning, implementation, opening reviewable pull requests, checking, reviewing, and merging eligible non-Mother pull requests when all conditions in this policy are satisfied.

This delegation is operational, not a transfer of repository ownership or GitHub account administration. The AI must use only permissions actually granted by GitHub. It cannot grant itself collaborator/admin access, bypass branch protection, dismiss required reviews, bypass required checks, or override organization policy. If GitHub rejects an operation or a required approval is missing, record the exact blocker and hand it to the Owner.

## Permanent exclusion

- Mother PR #53 is the permanent planning ledger and must remain OPEN / DRAFT / UNMERGED.
- Never merge, close, mark ready, enable auto-merge, or retarget Mother PR #53.
- No other repository is in scope under this policy.

## Merge eligibility

An ordinary PR may be merged by the AI only when all of the following are true:

1. It belongs to this repository and is not Mother PR #53.
2. Its purpose is distinct, bounded, and linked to a recorded work item.
3. The exact current head SHA has been inspected and matches the SHA checked.
4. Required CI checks pass; relevant tests and build checks are recorded.
5. The diff, security, privacy, dependency, licensing, and provenance risks have been reviewed.
6. Required human reviews and branch-protection conditions are satisfied.
7. No unresolved blocker, requested change, conflict, or scope ambiguity remains.
8. The merge method is permitted by repository policy.

The Owner's delegation does not authorize unsafe, unverified, empty, duplicate, speculative, or count-only PRs. When any condition is not met, do not merge; record the reason and next action.

## PR lifecycle

`PROPOSED → PLANNED → BRANCHED → OPEN → CHECKING → REVIEWED → ELIGIBLE → MERGED → READ-BACK-VERIFIED`

Alternative states: `BLOCKED`, `CHANGES-REQUESTED`, `CLOSED-UNMERGED`. Record the reason and evidence for every transition.

## Required evidence ledger fields

Every PR/work package must record:

- Stable Batch ID, Feature ID, Work-package ID.
- PR number and URL; title; head branch; base branch.
- Parent PR/work item and dependency links.
- Exact head commit SHA and changed paths.
- Purpose, acceptance criteria, and scope boundaries.
- Author, creation/update timestamps, and current state.
- CI/check names, results, timestamps, and tested SHA.
- Test commands, outcomes, and relevant logs/artifacts.
- Review findings, unresolved risks, and their disposition.
- Delegation basis and eligibility decision.
- Merge actor, time, method, and merge commit SHA, if merged.
- Post-merge read-back commit/tree verification.
- Follow-up work, recovery notes, and links to related PRs.

## Ledger integrity and recovery

- Keep an append-only decision/evidence history; corrections are new entries, not silent erasures.
- Reconcile the ledger against live GitHub state before resuming work.
- Record discrepancies and investigate them; never invent missing evidence.
- A PR is not complete merely because it was opened or merged; post-merge read-back is required.
- Report concise status to the Owner after each bounded work session.

## Compounding PR rule

A completed task may reveal distinct follow-up work. Each follow-up must have its own stable ID, acceptance criteria, dependency/parent link, bounded diff, tests, and PR when justified. Compounding means justified growth of useful work, never artificial PR multiplication.

## Product and authority boundaries

DIAMOND AI remains an independent product. This document governs only this repository. A future cross-repository License Registry and centralized ownership/third-party audit system are outside this repository's current scope and belong to the separate LOOP BOSS CORE governance workstream. This document does not authorize changes to CORE or any other repository.


## Operating seal on every PR and merge

The exact operating seal **🔥🦅👑💎🤖🦅🔥** is a required project marker:
- Put it visibly at the top of every new or materially updated PR description in this repository.
- Include it in the PR's review/decision summary or an accompanying PR conversation update.
- When an eligible PR is merged, include the seal in the merge commit message/body and in the post-merge evidence-ledger entry.
- Keep the seal in relevant governance and handover records.
- Do not alter the permanent protected status of Mother PR #53 to satisfy this convention.

The seal is an identifying project convention; it does not replace substantive review, approvals, checks, or audit evidence.

## Owner review guidance for GOV-001

The Owner may submit an **APPROVE** review only after personally confirming the delegation and boundaries below:
- Delegation covers eligible non-Mother PRs in this repository only.
- Mother PR #53 remains permanently OPEN / DRAFT / UNMERGED.
- Actual GitHub permissions, required reviews/checks, branch protections and organization rules remain controlling.
- The AI must not merge a PR whose exact head SHA, checks, review state, diff risks or merge eligibility have not been verified.
- Any blocked operation must be reported with the exact GitHub blocker; no bypass is authorized.

An Owner approval records the Owner's policy decision. It does not itself grant GitHub permissions or waive repository protections.

---

**🔥🦅👑💎🤖🦅🔥**  
BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.
