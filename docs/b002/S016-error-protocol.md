🔥🦅👑💎🤖🦅🔥
# B002-S016 — Error Protocol

**Batch ID:** B002  
**Slot ID:** DAI-0067 (origin Batch: B002)  
**Work Package ID:** DAI-0067-WP01  
**Parent:** Permanent Mother PR #53  
**Target:** `main`  
**Status:** Proposed for Human Owner review; effective after Owner merge.

## 1. Purpose

Define one safe, repeatable response when a command, change, test, workflow, API operation or verification produces an unexpected result.

## 2. First response — STOP

When an error or contradiction appears:
1. Stop the affected operation immediately.
2. Do not repeat a destructive or state-changing action blindly.
3. Do not hide, overwrite or delete the failure evidence.
4. Keep unrelated work paused if it could depend on the uncertain result.
5. Identify the exact repository, branch, path, PR, commit SHA and operation involved.

STOP means pause the unsafe or uncertain action—not conceal the issue or abandon safe evidence collection.

## 3. Preserve safe evidence

Record the timestamp, command/action, expected result, actual result, exact error text, relevant run/PR/commit URL, head SHA and affected paths. Redact tokens, passwords, private keys, personal data and customer/student information. Never copy a secret into a log or report.

## 4. Classify and notify the Owner

Classify the event:
- **LOW:** documentation typo or isolated non-destructive issue with clear correction.
- **MEDIUM:** test failure, workflow failure, stale evidence, unexpected diff or recoverable branch/API error.
- **HIGH:** possible secret exposure, data loss, unauthorized action, Mother #53 mutation, production/release action, security/privacy incident or unexplained state change.

Notify the Human Owner with concise facts, impact, safe evidence and the action paused. HIGH events require immediate escalation through an approved private channel; do not disclose the sensitive value itself. If authority or impact is unclear, treat it as HIGH and remain stopped.

## 5. Repair only within authority

- Confirm the root cause before changing anything.
- Make the smallest in-scope repair; do not weaken checks, protections, tests or policy to make an error disappear.
- If the repair expands scope, changes a release/security boundary, touches protected state or requires Owner-only action, stop and request authorization.
- Preserve the original failure and record the repair as a new event.
- Never rewrite shared history or delete evidence without explicit authorization.

## 6. Re-test and close the incident

After an authorized repair:
1. Re-run the failing test/check and all affected relevant checks.
2. Verify each result against the exact new head SHA; earlier green runs are stale.
3. Re-inspect the complete diff and any affected dependency.
4. Read back the GitHub state and confirm no unintended change occurred.
5. Record PASS, FAIL, NOT TESTED, NOT VERIFIED or BLOCKED precisely.

An incident may be marked RESOLVED only when the root cause, repair, exact-head verification and remaining risks are documented. If verification is unavailable, keep it NOT VERIFIED; if a required Owner decision or control is missing, keep it BLOCKED.
