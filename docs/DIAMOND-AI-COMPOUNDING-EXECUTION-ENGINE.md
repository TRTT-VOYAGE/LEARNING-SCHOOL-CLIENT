# DIAMOND AI — Compounding Execution Engine

> **Status:** proposed operating design, implemented only after this PR is reviewed and merged.
> **Repository scope:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only.
> **Permanent ledger:** [Mother PR #53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53) — always OPEN / DRAFT / UNMERGED.
> **Operating seal:** ♾️👑🔒🕸️👶➡️👶👶🔁📈➕🚫🗑️💎

## 1. Purpose

Turn a short Owner command such as **PROMOTE**, **CONTINUE** or **T-xx** into a resumable, evidence-led execution cycle. The AI should recover the current state from GitHub, discover distinct work, implement bounded changes, open Child PRs, run checks, inspect reviews and protections, merge only eligible non-Mother PRs under the active delegation, read the result back, and append evidence to Mother #53.

This is a repeatable operating system, not an infinite background process. Each command starts one finite cycle. The next cycle starts only when the Owner sends another command.

## 2. The growth schedule: 1 → 2 → 4 → 16 → 36 → 64 → …

The Owner's sequence is the **wave expansion envelope**. Each number is the maximum candidate Child work packages to consider in that wave, not a quota and not a promise that that many PRs will exist.

| Wave | Candidate ceiling | Expansion intent | Entry condition |
|---|---:|---|---|
| W0 | 1 | Prove the full loop on one bounded task | Scope, IDs and acceptance criteria are clear |
| W1 | 2 | Split the verified outcome into up to two distinct follow-ups | W0 evidence is reconciled |
| W2 | 4 | Expand into independent workstreams | No duplicate or unresolved dependency collision |
| W3 | 16 | Controlled fan-out across real work packages | CI and review queue remain healthy |
| W4 | 36 | Broader product decomposition | Prior waves are integrated and maintainable |
| W5 | 64 | High-capacity wave | Review bandwidth, CI capacity, security and queue health support it |
| W6+ | Adaptive | Continue without a predetermined final wave | Recalculate capacity from evidence; no artificial capstone |

The sequence is intentionally an Owner-defined staged schedule, not a mathematical doubling formula. The actual number opened may be lower—including zero—when the backlog does not contain enough distinct, ready work. A wave may be split into smaller batches when GitHub limits, CI time, review capacity, conflicts or risk require it. Never open empty, duplicate, speculative or count-only PRs.

**Infinity means continuity of useful work across future Owner-triggered cycles. It does not mean infinite PR creation in one turn, autonomous background execution, or an unlimited merge promise.**

## 3. Stable work identity and Parent → Child → Grandchild lineage

Use the repository's existing planning dimensions without conflating them:

- Batch: `B001`–`B100`.
- Feature: `DAI-0001`–`DAI-5000`.
- Work package: `DAI-0001-WP-01` and subsequent distinct IDs.
- PR: actual GitHub PR number and URL.
- Trigger: a user-issued bounded execution session, not a PR or feature.

Every actionable package records its outcome, acceptance criteria, non-goals, risk, changed-path boundary, tests, parent, dependencies and evidence.

A parent may reveal multiple children only when each child has a separate user/business outcome and independent review value. A child may reveal grandchildren after its outcome is inspected. Preserve the lineage in PR bodies and the Mother ledger. Do not silently reuse IDs or rewrite old history.

### Branching rule

- Mother #53 is the permanent ledger, never a branch base or merge target.
- Child and Grandchild PRs normally target `main` independently.
- A descendant may cite its parent PR while still branching from `main`; it must not secretly depend on unmerged parent code.
- If the descendant truly requires parent code, mark it **BLOCKED BY PARENT**, document the exact dependency and do not merge it until the dependency is integrated and the descendant is rebased/retested.
- Related work without a dependency uses a `RELATED` edge, not a fabricated Parent edge.

## 4. Bridge, Staircase, Road, Spider Web and Loop

### 🌉 Bridge — two-way evidence connection

Every Child PR links to Mother #53 and its parent/related work. Mother #53 receives a reciprocal append-only ledger entry with the exact PR URL, work ID, branch, head SHA and current state. Verify both directions; a link in only one place is a PARTIAL bridge.

### 🪜 Staircase — six ordered gates

1. **SCOPE & OPEN:** stable ID, distinct outcome, scope, parent/dependencies, acceptance criteria and PR diff.
2. **REVIEW:** inspect the complete diff, provenance, licences, security/privacy risks and all review conversations. Required human reviews must come from an authorized human; AI never self-approves.
3. **TEST:** run applicable tests and CI against the exact current head SHA. Pending, skipped, cancelled, stale or failed checks are not PASS.
4. **ELIGIBILITY:** verify scope, review completion, test completion, branch protection, required status checks, permissions and absence of unresolved blockers.
5. **DELEGATED MERGE:** merge only eligible non-Mother PRs, within the Owner's standing delegation and the merge method allowed by GitHub. No separate per-PR Owner approval is needed where the active delegation applies; this never waives a required human review or GitHub protection.
6. **READ-BACK:** fetch the merged PR, merge commit and target-branch content; verify the intended change landed, then append the evidence to Mother #53.

No stage may be skipped. If the connector cannot read a required protection or review condition, record **NOT VERIFIED** and stop that merge.

### 🛣️ Road — dependency-aware delivery path

Group work into product roads (for example Learning School web, Android, SaaS control plane, CRM, ERP/EPM, workflow automation, platform foundations and quality). A road is an ordered set of real work packages with explicit dependency edges, not a separate repository or an excuse to stack branches on the Mother.

### 🕸️ Spider Web — repository-local work graph

Represent each work package/PR as a node. Use typed edges:

- `PARENT_OF` / `CHILD_OF` — actual lineage.
- `DEPENDS_ON` / `BLOCKED_BY` — merge/runtime dependency.
- `RELATED_TO` — relevant but independently mergeable work.
- `BRIDGES_TO` — verified cross-component connection within this repository.
- `EVIDENCED_BY` — test, workflow, commit or read-back evidence.

Never infer an edge from a similar title. This Spider Web is local to DIAMOND AI; it does not authorize or imply cross-repository changes.

### 🔁 Loop — verified feedback

**Read → Reconcile → Discover → Prioritize → Decompose → Build → Test → Review → Check gates → Merge if eligible → Read back → Record → Discover again.**

A failed task is isolated and recorded; independent safe work may continue. Do not bypass a failed gate to preserve the wave count.

## 5. What one short PROMOTE must do

At the start of every Owner-triggered cycle:

1. Read the default-branch README and Permanent Constitution.
2. Read current local Owner law, agent instructions and Loop State when present. At the time this design is authored, the root `AGENTS.md`, `OWNER-LAW.md`, `LOOP-STATE.md` and `LOOP-BODY.md` are proposed in [GOV-002 PR #107](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/107), not yet on `main`. Until merged, read their live PR branch and do not claim they are default-branch policy.
3. Read Mother #53's latest body/comments and reconcile every relevant open Child PR, branch, head SHA, review, check and merge state.
4. Read the current build workflow, website source, Pages configuration/deployment evidence and recent CI results.
5. Find duplicates and unresolved parent/dependency work before proposing a new package.
6. Select the next wave ceiling, then reduce it to the number that can be safely implemented, tested and reviewed.
7. Implement only distinct in-scope work in independent branches targeting `main`.
8. Run exact-head checks, inspect full diffs and review conversations, and merge only if every gate passes.
9. Read back the merge and append an evidence record to Mother #53.
10. Update the persistent checkpoint and report opened, merged, blocked, pending-review and verified counts separately.

A short command resumes the system; it does not mean skipping discovery, tests, reviews, protections or evidence. If one task is blocked, continue only with independent tasks that pass their own gates.

## 6. Merge delegation and authority boundaries

The repository's merge-authority ledger records the Owner's standing delegation for eligible non-Mother PRs. The AI may execute that delegation only where all current conditions pass. GitHub permissions, required human reviews, branch protections, status checks, organization rules and the exact head SHA remain controlling.

Never:
- self-approve or fabricate a human review;
- bypass, weaken, dismiss or disable a required protection/check;
- merge Mother #53;
- merge stale, pending, skipped, failed, conflicted or unreviewed work;
- deploy, release, publish, dispatch workflows, alter secrets/settings/DNS, or change production data without a separately verified authorization;
- modify any repository other than DIAMOND AI under this workstream.

## 7. Capacity and queue-health controls

Before each wave, inspect:
- number and age of open PRs;
- review backlog and reviewer availability;
- exact-head CI success/failure and queue duration;
- merge conflicts and dependency fan-out;
- security/privacy/provenance findings;
- ability to read back and maintain the resulting changes.

The next wave ceiling is the minimum of the Owner schedule, distinct ready work, CI capacity, review capacity and safe concurrency. Reduce wave size when the queue grows or quality falls. Increase only after evidence shows the previous wave is maintainable. The current open PR queue must be reconciled before a large fan-out; do not treat an already-open backlog as a reason to create more duplicates.

## 8. GitHub contribution attribution — integrity rules

A merge does not automatically award the merger every contribution. Keep these identities separate and truthful:

- **PR proposer:** the GitHub account that opened the PR. Opening a PR in a standalone repository may count as a contribution for that account.
- **Commit author:** the person who actually authored the commit. The commit author's email must be associated with that person's GitHub account for commit credit.
- **Commit committer / merge actor:** the account that records or merges the commit. This does not replace the original author's identity.
- **Reviewer:** only a real submitted review is recorded; comments are not approvals, and AI must never impersonate a human reviewer.

For commit credit, the commit must be in a standalone (non-fork) repository and reach the repository's default branch or `gh-pages` branch. A feature-branch commit alone is not enough. After a merge, allow GitHub time to refresh the contribution graph; missing contributions can take up to 24 hours after a graph rebuild to appear.

### Required attribution checks

Before opening a PR, inspect the commit author name, author email and GitHub-linked author identity. Use the actual contributor's verified, account-associated email (or their GitHub-provided noreply address). Never substitute the Owner's identity for AI-authored work, fabricate co-authorship, or rewrite author metadata merely to increase counts.

After merge, read back the resulting commit(s) on the default branch and verify:
1. the PR proposer is the intended GitHub account;
2. original commit authors and associated email identities are preserved;
3. the intended changes reached the default branch;
4. the chosen merge method matches the repository's history needs.

Choose merge-commit, squash or rebase for history quality and traceability—not to inflate contribution totals. A squash merge may consolidate several commits into one; merge commits preserve the branch's individual commits; rebase adds commits individually with updated committer information. Report PR, commit-author, committer and reviewer credit separately. If the contribution graph still appears wrong after the refresh window, check the account/profile being viewed and whether the commit email is attached to that account; do not create artificial commits to compensate.

## 9. Reporting and truth rules

Report separately:
- planned candidate slots;
- distinct packages accepted for work;
- PRs actually opened;
- PRs with exact-head checks passed;
- PRs with required reviews complete;
- PRs eligible for merge;
- PRs actually merged;
- post-merge read-back verified outcomes;
- blocked/deferred items and reasons.

A PR is not a feature. A passing build is not a deployment. A merge is not a live production release. Never invent counts, approvals, checks or completion claims.

---

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
