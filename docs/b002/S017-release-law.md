🔥🦅👑💎🤖🦅🔥
# B002-S017 — Release Law

**Batch ID:** B002  
**Slot ID:** DAI-0068 (origin Batch: B002)  
**Work Package ID:** DAI-0068-WP01  
**Parent:** Permanent Mother PR #53  
**Target:** `main`  
**Status:** Proposed for Human Owner review; effective after Owner merge.

## 1. Purpose and definition

A **release** is an intentionally identified, reviewed and authorized distribution of a project version or artifact to users or an external audience. A PR merge, successful CI run, Git tag, GitHub Release draft, Pages build artifact or README status is not automatically a release.

This document defines a release-control policy only. It does not create, tag, publish, deploy or authorize any release.

## 2. Release types

- **Development snapshot:** an internal/test artifact tied to a commit; not represented as a supported public release.
- **Pre-release:** a clearly labelled preview such as alpha, beta or release candidate; still requires Owner authorization.
- **Stable release:** a version the Owner explicitly designates as ready for its stated audience and scope.
- **Hotfix:** a narrowly scoped corrective release linked to the affected version and incident record.

Every release must state its intended audience, supported scope, known limitations and whether it is a pre-release or stable release.

## 3. Version numbering

Use Semantic Versioning `MAJOR.MINOR.PATCH` for stable releases:
- **MAJOR:** incompatible public contract or behavior change.
- **MINOR:** backward-compatible capability addition.
- **PATCH:** backward-compatible bug or documentation correction.

Until the Owner explicitly declares a 1.0 stable contract, use `0.y.z` for unstable development; `0.y.z` does not promise a stable public API. Optional pre-release identifiers follow SemVer (for example `0.4.0-beta.1`). Build metadata may identify a build but does not change precedence.

Version numbers are proposals until the Owner approves the exact version and scope. Never invent or reuse an already published version.

## 4. Tag and source integrity

- Use an annotated, signed tag where repository capability and Owner-approved signing keys permit; otherwise record the signing limitation as NOT VERIFIED.
- A release tag must point to the exact reviewed commit SHA, not a moving branch name.
- Use an immutable version tag such as `v0.4.0`; never move or overwrite a published tag.
- Verify tag target, commit ancestry, source tree and release notes before distribution.
- A tag is a source marker, not permission to publish or deploy.

## 5. Changelog

Maintain a human-readable changelog for any future release. Group entries under Added, Changed, Fixed, Security and Deprecated/Removed as applicable. Each entry must link to the relevant PR or commit, describe user-visible impact and identify known limitations. Do not claim a feature is shipped if it is only planned, open, unmerged or untested. Record unreleased work separately from published releases.

## 6. Owner authorization — mandatory

No release, pre-release, hotfix distribution, Git tag creation, GitHub Release publication, package upload, Pages publication or deployment may proceed without the Human Owner's explicit permission for that exact action and version. Permission to create a PR or merge a PR is not release permission.

Before asking for release approval, present the exact version, source commit SHA, tag name, changelog, artifacts, audience, distribution channel, test evidence, security/licence review, rollback/withdrawal plan and known limitations. If any item is missing, mark it NOT VERIFIED or BLOCKED. No implied consent, standing delegation or green CI can replace release authorization.

## 7. Non-goals

This Slot does not publish a release, create a tag, edit a changelog, deploy a site, dispatch a workflow, upload an artifact or change production/runtime state. All such actions remain separately gated by the Owner.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
