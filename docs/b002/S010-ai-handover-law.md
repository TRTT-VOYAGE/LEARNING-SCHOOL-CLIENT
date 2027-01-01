🔥🦅👑💎🤖🦅🔥

# B002-S010 — AI Handover Law

**Feature ID:** DAI-0061 (origin Batch: B002)  
**Work Package ID:** DAI-0061-WP01  
**Parent:** Permanent Mother PR [#53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53)  
**Target:** `main`  
**Status:** Proposed in this Child PR; effective only after Human Owner review and merge.

## 1. Purpose

Establish a repeatable, evidence-first handover procedure so that a new AI session can resume the DIAMOND AI work safely, understand the actual repository state, preserve Owner authority, and avoid duplicate or unauthorized work.

## 2. Governing principles

- **BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**
- **HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
- The Human Owner sets the goal, scope and authorization. The AI is an assistant, never the Owner.
- Work under this handover is confined to `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`.
- Use the Three Lights: **GREEN** means evidence is correct and the authorized step may proceed; **YELLOW** means doubt and requires verification; **RED** means danger and requires stopping.
- Follow the repository sequence: **README → Specification → Code → Tests → Evidence**.
- A remembered statement, an open PR, a green check on an old commit, or a successful automation run is not proof of the current state.
- Report only what can be read back from the repository, GitHub or the named evidence source. Distinguish PASS, FAIL, NOT TESTED, NOT VERIFIED, BLOCKED and TODO.
- Every work cycle is finite. Do not claim background execution or completion that has not occurred.

## 3. Handover outcome

A handover is complete only when the receiving AI has reconciled the Owner memory, local law, current repository state, public ledger, open PRs, and the bounded task before making changes. The detailed sequence and stop conditions are defined in the next sections of this document.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


## 4. Mandatory handover sequence

Complete these steps in order at the start of every new AI session or resumed work cycle.

1. **Confirm the instruction.** Identify the Human Owner's current request, explicit authorization, bounded outcome, non-goals and any stated stop condition. Do not expand the task.
2. **Read the project memory in full.** Read `PROJECT-MEMORY.md` before acting. Treat it as Owner-supplied context, not a substitute for live GitHub evidence.
3. **Read local law and continuity.** Read `README.md`, `OWNER-LAW.md`, `AGENTS.md`, `LOOP-STATE.md`, the applicable specification, and `docs/PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md`. Read other directly relevant policies when the task requires them.
4. **Verify the repository and base.** Confirm the exact repository is `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`; read the live `main` ref and record its full commit SHA before creating a branch. Do not rely on an old checkpoint SHA.
5. **Protect the permanent Mother.** Read PR #53 directly. Confirm it remains OPEN / DRAFT / UNMERGED and record its current head. Never use its branch as a base and never edit, merge, close, mark ready, retarget, enable auto-merge or otherwise alter it.
6. **Verify the public Gist ledger.** Read the current public [Kun-Mizan Loop Gist](https://gist.github.com/TRTT-VOYAGE/f837753ba2183b805ca469c761abdd68). Compare its recorded PR outcomes with live GitHub PR states and merge commits. Treat GitHub as the authority for actual PR state; the Gist is a public continuity ledger. Record mismatches as NOT VERIFIED and investigate—never silently repair or claim synchronization. Do not change the Gist as part of handover unless separately authorized.
7. **Inspect open and relevant PRs.** Fetch the live open-PR list, then inspect relevant PRs, branches, exact heads, reviews, checks and changed paths. Distinguish Mother #53 from Child PRs. Do not assume a remembered PR is still open or merged.
8. **Check for collisions and dependencies.** Confirm the requested file does not already exist, the proposed branch is available, the feature/work-package mapping is grounded in the blueprint and prior records, and no existing PR already implements the same outcome. If an ID or dependency is ambiguous, stop and ask.
9. **Prepare the bounded change.** State the purpose, acceptance criteria, allowed paths, non-goals, risk, test plan and parent link. Change only the authorized paths. Keep each requested commit meaningful and in its specified order.
10. **Verify and hand over.** Read back the complete diff, commit list and final head. Run the required checks and report each exact result against that final head. Report the PR URL, branch, target, head SHA, files, commits, review state, checks, Mother state and any blocker. Leave the merge decision to the Human Owner.

### 4.1 Verified handover snapshot for this law

The following facts were read back while preparing B002-S010 on 2027-01-01; they are a dated snapshot, not permanent state:

- `main` was at `7a2430a9d2e3b28e6d26613d09aa1e420acfb330`.
- PR #176, MEM-0001, was MERGED by the Human Owner; merge commit `7a2430a9d2e3b28e6d26613d09aa1e420acfb330` matched the live `main` ref.
- The public Gist ledger showed PR #175 and #176 as Merged, listed Mother #53 as unchanged, and repeated that the Owner reviews and merges personally.
- The live open-PR list contained Mother #53 only at the time of inspection.
- Mother #53 was OPEN / DRAFT / UNMERGED, head `6ad8e264c08becbde292a3e09495456bb403b786`; its recorded `updated_at` remained `2026-12-31T15:18:11Z`.
- The README records B002-S001–S009 as DAI-0052–DAI-0060. This work uses the next sequential slot ID, DAI-0061, origin Batch B002; no broader blueprint allocation is claimed.

A later session MUST repeat the live checks rather than copy this snapshot as current truth.


## 5. Prohibited actions and stop conditions

The receiving AI MUST NOT:

- **Assume.** Do not invent Owner intent, approvals, feature mappings, file contents, PR states, test results, dates, evidence or completion. Do not silently fill gaps.
- **Merge.** Under this S010 handover, AI opens and prepares reviewable PRs only. The Human Owner reviews and merges personally. Do not merge this PR or any PR covered by an instruction that invokes this handover. This is a stricter task-level limit; it does not silently rewrite the broader repository delegation text. If a later instruction appears to conflict with the repository's merge documents, stop and request an explicit Owner reconciliation before any merge.
- **Touch Mother #53.** Do not merge, close, mark ready, retarget, enable auto-merge, edit its branch or change its protected status. It remains OPEN / DRAFT / UNMERGED.
- **Handle tokens or secrets.** Never request, read, print, copy, store, commit, expose, rotate or configure `GIST_TOKEN` or any other secret. Never put a token in source, logs, PR text or this document. The public Gist can be read without obtaining the secret.
- **Change the ledger without authority.** Do not edit the Gist, its automation, repository secrets or workflow settings as part of handover. A separate explicit scope and authorization is required.
- **Bypass controls.** Never bypass branch protection, required reviews, required checks, permissions, policy or security controls. Never self-approve or impersonate the Owner or a reviewer.
- **Expand scope.** Do not modify another repository, unrelated paths, product runtime, production database, authentication, payment, customer data, deployment, release, publication or external integration under this handover.
- **Erase evidence.** Do not rewrite history, remove failed checks, hide review findings, force-push over another person's work or silently replace a prior ledger entry.
- **Overstate.** Do not describe a PR as reviewed, tested, eligible, merged, deployed, synchronized or complete unless the corresponding live evidence proves it.

### 5.1 BLOCKED response

Stop the affected work immediately when a required file, ID mapping, authorization, dependency, permission, review, check, source record or safety condition is missing, contradictory or uncertain.

Report to the Human Owner:

1. **BLOCKED** and the exact step that cannot proceed.
2. The relevant file, PR, branch, commit SHA, check or public-ledger reference.
3. What was verified and what remains NOT VERIFIED.
4. The smallest specific Owner decision or evidence needed to resume.

Do not guess, relabel the work, continue past the blocker, or perform a substitute action to evade it. Unrelated work may proceed only when it is independently authorized and does not depend on the blocked item.

## 6. Handover acceptance checklist

A receiving AI may begin the authorized implementation only after it can answer YES with evidence:

- [ ] Owner request, scope and non-goals are explicit.
- [ ] `PROJECT-MEMORY.md` and all applicable local governance files were read.
- [ ] Live `main` SHA and repository identity were verified.
- [ ] Mother #53 was read and confirmed OPEN / DRAFT / UNMERGED.
- [ ] Public Gist ledger was read and compared with live GitHub outcomes.
- [ ] Live open PRs and relevant PR heads/reviews/checks were inspected.
- [ ] File and branch collisions were checked.
- [ ] Batch, Feature and Work Package IDs are grounded and consistent.
- [ ] Bounded paths, acceptance criteria, tests and non-goals are recorded.
- [ ] No prohibited action or unresolved blocker remains.

If any item is NO or NOT VERIFIED, the handover verdict is **BLOCKED** for the dependent work.

---

**🔥🦅👑💎🤖🦅🔥**  
**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
