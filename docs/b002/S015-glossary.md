🔥🦅👑💎🤖🦅🔥
# B002-S015 — Project Glossary

**Batch ID:** B002  
**Slot ID:** DAI-0066 (origin Batch: B002)  
**Work Package ID:** DAI-0066-WP01  
**Parent:** Permanent Mother PR #53  
**Target:** `main`  
**Status:** Proposed for Human Owner review; effective after Owner merge.

## 1. Purpose

This glossary defines the words used in DIAMOND AI governance, delivery, review and evidence. Use these meanings consistently in PR descriptions, LOOP records, Bridge links and reports. If a term is missing or two documents conflict, stop and ask the Human Owner rather than inventing a meaning.

## 2. Ownership and work structure

- **Human Owner:** Abu Taher, the person who sets direction, authorizes scope, reviews outcomes and retains Owner-only decisions.
- **AI Assistant / DIAMOND KING:** an assistant that researches, prepares bounded work, tests, documents and opens reviewable PRs. It is not the Owner.
- **Repository:** the GitHub project that stores source, documentation, history and checks. This work is confined to `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`.
- **Mother PR:** the permanent planning and design ledger, PR #53. It stays OPEN / DRAFT / UNMERGED and is never a merge target.
- **Child PR:** an independently reviewable change that targets `main`, links to Mother #53 and does not depend on merging the Mother branch.
- **Batch:** a named group of related work, such as B002.
- **Slot:** one of the 18 bounded work areas in a Batch.
- **Feature ID:** the canonical DAI identifier assigned to a Slot.
- **Work Package (WP):** a bounded implementation/documentation unit under a Feature ID.

## 3. Canonical identity

Every work item carries the same identity tuple everywhere:
- **Batch ID:** batch code only, e.g. `B002`.
- **Slot ID:** Feature ID plus origin Batch, e.g. `DAI-0066 (origin Batch: B002)`.
- **Work Package ID:** Feature ID plus WP number, e.g. `DAI-0066-WP01`.
- **PR ID:** a human-readable work-package PR sequence, e.g. `B002-S015-P001`; GitHub's numeric PR number is a separate platform identifier.

Do not swap IDs, infer a different origin Batch, or silently renumber a Slot.

## 4. Git and review terms

- **Branch:** a movable Git reference to a line of commits; this work uses a separate feature branch.
- **main:** the repository's target integration branch for Child PRs.
- **Commit:** an immutable Git snapshot with a unique SHA and parent history.
- **Base:** the target branch/commit against which a PR proposes changes.
- **Head:** the exact source-branch commit proposed by a PR. The full SHA identifies the version under review.
- **Diff:** the complete set of changes between the PR base and head.
- **Check / workflow:** an automated validation reported by GitHub Actions or another configured CI system.
- **Review:** human inspection of the exact diff and head, including findings and unresolved conversations.
- **Merge:** GitHub's integration of a Child PR into its target branch. Under the current Owner instruction, the Human Owner performs the merge.
- **Read-back:** a fresh read of GitHub state after an operation to confirm the actual result.

## 5. Verdicts and evidence

- **PASS:** the named requirement/check completed successfully on the exact current head, within its stated scope.
- **FAIL:** the requirement/check ran and did not meet its acceptance criteria.
- **BLOCKED:** work cannot safely proceed because a required decision, permission, review, dependency, policy or evidence item is missing or prohibited.
- **NOT VERIFIED:** the required evidence is absent, unavailable, stale or not independently read back. It is not PASS.
- **NOT TESTED:** no test was run for the named behavior; do not imply success.
- **Exact-head:** evidence whose tested/reviewed commit SHA equals the PR's current full head SHA. A result from an earlier head is stale.
- **Evidence:** inspectable records such as commit SHAs, diffs, check runs, review states, timestamps and post-merge reads.
- **Acceptance criteria:** observable conditions that must be met before a work item is accepted.
