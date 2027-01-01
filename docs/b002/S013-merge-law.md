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
