# Mandatory GitHub Work Cycle

**Status:** Required operating procedure for bounded DIAMOND AI work cycles.

**Scope:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only, unless the Human Owner explicitly changes repository scope.

## The required sequence

Every bounded work cycle follows this sequence:

```text
কথা → পরিকল্পনা → ফাইল → Commit → PR → CI → Review → Merge → Read-back → Permanent Record
```

The sequence is an execution contract, not a progress slogan. A cycle is not complete merely because a plan was written, files were edited, a commit was created, or a PR was opened.

## Stage requirements

1. **কথা — Request:** capture the Owner's instruction, intended outcome, scope and constraints. Resolve material ambiguity before making changes.
2. **পরিকল্পনা — Plan:** inspect the current repository state; define one bounded, independently reviewable outcome, acceptance criteria, dependencies, risks and tests.
3. **ফাইল — Files:** implement the actual change in repository files. Avoid placeholder, duplicate, cosmetic-only or count-driven work.
4. **Commit:** commit the complete change on a dedicated branch. Preserve truthful authorship and attribution; never impersonate another contributor.
5. **PR:** open a focused pull request with purpose, scope, test plan, dependency/lineage information and a reciprocal link to the permanent evidence ledger.
6. **CI:** run and inspect required checks against the exact PR head SHA. A successful check on an older SHA is not evidence for the current head.
7. **Review:** inspect the diff and review state. Satisfy all required independent human reviews and repository policy; an AI-authored change cannot manufacture or impersonate human approval.
8. **Merge:** merge only when the current head is eligible and every required check, review, protection, permission, dependency and security gate is verified. If a gate is pending, failed, stale, unavailable or unknown, do not merge; record the blocker and continue independent safe work where possible.
9. **Read-back:** after merge, fetch the PR, merge commit and changed files from GitHub again. Confirm the merged state and resulting content on the base branch. Do not infer success from a submitted merge request or a tool response alone.
10. **Permanent Record:** append an evidence record to Mother PR [#53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53), including PR number/URL, branch, exact head SHA, CI/check identifiers and conclusions, review evidence, merge commit SHA or explicit blocker, read-back result and timestamp.

## Merge and authority boundaries

- Mother PR #53 is the permanent append-only evidence ledger and must remain **OPEN / DRAFT / UNMERGED**. Never merge it.
- Delegated merge authority does not override GitHub branch protection, required reviews, organization rules, permissions or security requirements.
- Never bypass protections, self-approve, fabricate review evidence, force-push to evade gates, or merge stale, failed, pending, skipped, cancelled, conflicted or unreviewed changes.
- A tool/API limitation is **NOT VERIFIED**, not proof that a requirement is absent or satisfied.
- Deployment, release, publication, workflow dispatch, secrets/settings/DNS changes and production/data activation require separate verified authorization; this work cycle does not grant those permissions.
- Repository scope remains limited to DIAMOND AI unless the Owner explicitly changes it.

## Completion definition

A work item is **complete** only after the PR has been safely merged, GitHub has been read back to verify the merged files and commit, and the permanent evidence record has been appended to Mother #53.

If merge is blocked, the work item remains **OPEN / BLOCKED** (or another accurate state). Record the exact gate and evidence; never label it complete.

## Required cycle report

For every cycle, report the actual evidence for each applicable stage:

| Stage | Required evidence |
|---|---|
| Request and plan | Request summary, scope and acceptance criteria |
| Files and commit | Changed paths, branch and commit SHA |
| PR | PR URL and number |
| CI | Exact head SHA, check/run IDs and results |
| Review | Review decision and required-review status |
| Merge | Merge status and merge commit SHA, or blocker |
| Read-back | PR/base-branch/file verification |
| Permanent record | Mother #53 comment URL/ID |

**Principle:** BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.
