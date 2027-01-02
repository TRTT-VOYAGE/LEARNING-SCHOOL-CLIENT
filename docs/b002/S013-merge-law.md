🔥🦅👑💎🤖🦅🔥

# B002-S013 — Pull Request Merge Law

**Batch ID:** B002  
**Slot ID:** DAI-0064 (origin Batch: B002)  
**Work Package ID:** DAI-0064-WP01  
**Parent:** Permanent Mother PR #53  
**Target:** `main`  
**Status:** Proposed for Human Owner review; effective after Owner merge.

## 1. Purpose

Define non-negotiable review and merge gates so every integration is deliberate, auditable and based on current evidence.

## 2. Required checks — green before merge

- Every required CI check MUST finish successfully before merge.
- Pending, cancelled, failed, or stale required checks are not green.
- Checks must belong to the exact current PR head SHA. A green run on an earlier commit does not qualify.
- If the head changes after review or checks, review the new diff and wait for checks on the new exact head.
- Never bypass, dismiss or weaken required checks, branch protection, review requirements or repository controls.

## 3. Exact-head review

Before considering a merge, verify and record:

1. Repository identity and target branch (`main`).
2. PR number, title, source branch and complete head SHA.
3. Complete diff, changed paths, commit sequence and acceptance criteria.
4. Required checks and conclusions on that exact head.
5. Review state, unresolved conversations, requested changes and required approvals.
6. Mergeability and base-branch movement; re-evaluate if base or head changes.
7. No secret, safety, licensing, scope or Mother-PR violation.

A review is stale when its reviewed head differs from the current head. Re-review is mandatory.

## 4. Human Owner merge authority

- The Human Owner personally reviews and merges Child PRs.
- **AI MUST NOT merge.** AI may prepare branches, commits, PR descriptions, tests and evidence, but leaves the merge action to the Owner.
- Approval to create or update a PR is not merge authorization.
- No merge is inferred from silence, green checks, mergeability, a review comment or a previous PR's approval.
- Mother PR #53 is permanently excluded: it remains OPEN / DRAFT / UNMERGED and must never be merged, closed, marked ready, retargeted or altered.

## 5. Merge decision record and post-merge read-back

The PR evidence record must state PASS / FAIL / NOT VERIFIED for every gate and identify the exact head reviewed. If any required gate is not PASS, the merge verdict is **BLOCKED**.

After the Human Owner merges, verify the live PR state, merge actor/time, merge commit SHA and target branch read-back. Record post-merge file/commit evidence. If read-back differs from the expected result, report the discrepancy; do not silently repair it.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


## 6. Superseding Owner instruction — 2027-01-02

The Human Owner's newer written instruction on 2027-01-02 supersedes §4's prior blanket AI merge prohibition for eligible non-Mother Child/Grandchild PRs in this repository. DIAMOND KING / ChatGPT GPT-6 may execute such merges only after exact-head review, required CI, review, permission, branch-protection, scope, security, privacy, provenance and licence gates pass. This does not authorize self-approval, bypassing controls, or any action on permanent Mother PR #53, which remains OPEN / DRAFT / UNMERGED.
