# Permanent Commit Identity & Contribution Attribution Policy

**Repository:** TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM  
**Human Owner:** Abu Taher  
**Status:** Proposed through PR; effective as repository policy only after review and merge.

## Purpose

Preserve accurate, consistent attribution for every commit and pull request. The objective is truthful recognition of the actual author and contributor—not artificial contribution-graph inflation.

## Permanent operating rules

1. **Use the Owner's real GitHub identity only for work the Owner actually authored or explicitly supplied.** The expected identity is the Owner-controlled GitHub account and a verified email address associated with that account. Do not copy an email address into public documentation or hard-code it in scripts.
2. **Never impersonate the Owner.** AI-authored, AI-assisted, collaborator-authored and third-party work must not be falsely attributed to Abu Taher. Record the actual author and material assistance in commit/PR metadata or provenance records as supported by the tool and repository policy.
3. **Verify before relying on attribution.** For each new commit, inspect GitHub's returned commit metadata (author, committer, and email association where available). Do not assume the authenticated API actor automatically becomes the Git commit author.
4. **Preserve the Owner's identity configuration.** Do not change GitHub account email settings, repository secrets, organization settings, Git configuration, signing keys or authentication credentials. Only the Owner can manage account-level identity and verification.
5. **Use an Owner-associated verified email only when the commit-authoring tool can set it legitimately and the work is genuinely attributable to the Owner.** If the tool cannot explicitly set or verify the author, do not fabricate metadata. Record the limitation and use the tool's actual attribution.
6. **Keep PR roles distinct.** PR opener, commit author, commit committer, reviewer and merger are different roles. Record them separately; a merge actor is not automatically the commit author.
7. **Do not optimize for graph counts.** A contribution may appear only when GitHub's current contribution rules and repository/branch conditions are met. Never create empty commits, duplicate work, misleading authorship or unnecessary merges to increase the graph.
8. **Verify after merge.** Read back the merged commit on the default branch and confirm its author/committer metadata. If the contribution graph does not update, check GitHub's account email association, commit reachability and contribution eligibility; do not rewrite history merely to force a count.
9. **Protect credentials and privacy.** Never store passwords, tokens, private keys or authentication secrets in this policy, PR descriptions, source files or logs.

## Per-commit checklist

- [ ] Work item and actual human/AI contributors identified.
- [ ] Author and committer roles are truthful and distinct.
- [ ] Author email is Owner-associated and verified only when legitimately applicable.
- [ ] GitHub commit metadata read back; unknown fields marked NOT VERIFIED.
- [ ] PR description records purpose, provenance and relevant attribution.
- [ ] After merge, default-branch commit metadata is read back.
- [ ] Any attribution mismatch is recorded and corrected through a new, auditable commit—not concealed.

## Tool limitation and recovery rule

GitHub's authenticated API identity, Git commit author identity and contribution-graph eligibility are separate. A tool that creates a commit through GitHub's Contents API may choose an author/committer identity according to its integration behavior. Unless the tool exposes an explicit, supported author field and the returned commit confirms the result, the AI must not promise that the Owner will receive a commit contribution.

When a tool cannot preserve the required truthful attribution, stop claiming that attribution is configured, report **NOT VERIFIED**, and ask the Owner to choose an appropriate authoring method. Never bypass repository protections or use the Owner's credentials.

## Scope and precedence

This policy applies only to this repository. It supplements CONTRIBUTING.md, the PR merge-authority policy and the permanent Constitution. It does not override GitHub's contribution rules, repository protections, security/privacy requirements or the actual authorship of work. Mother PR #53 remains OPEN / DRAFT / UNMERGED.

---

**🔥🦅👑💎🤖🦅🔥**  
**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
