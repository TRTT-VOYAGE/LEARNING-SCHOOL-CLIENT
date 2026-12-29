# README & LICENSE Protection Blueprint

**Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`  
**Product:** DIAMOND AI  
**Owner named in the current README:** Abu Taher / TRTT VOYAGE  
**Status:** Proposal only — no licence has been selected or applied.

> BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## 1. Audit baseline (2026-12-29)

The public repository was inspected before preparing this plan.

- Repository visibility: Public.
- Default branch: `main`.
- GitHub repository metadata reports `license: null`.
- No root `LICENSE` file was present in the inspected `main` tree.
- The current root README still identifies the project as “Learning School — Student App & SaaS Boss”, names `TRTT-VOYAGE/LEARNING-SCHOOL-CLIENT`, and links to the old Pages URL.
- The README describes a functional browser demo and clearly says login screens are prototypes, demo data is illustrative, and no production WordPress/API integration is connected.
- `.github/TRTT-SOVEREIGN-CORE.md` requires first-party ownership boundaries, independent implementation, preservation of third-party licence obligations, feature branches, PR review, and Owner approval for sensitive changes.

This is a repository snapshot, not a legal title search. Confirm the ownership chain for every contributed file, image, font, dataset, dependency, and other asset before asserting exclusive rights over it.

## 2. Protection objective and honest limitation

The goal is to make the project's ownership, permitted use, restrictions, third-party notices, and contribution rules unmistakable, and to improve the repository's governance.

**A README or licence cannot technically stop a visitor from downloading or copying files from a public repository.** A licence defines legal permissions and restrictions; it is not DRM, encryption, or a copy-prevention mechanism. Public visibility also means source code is exposed. If secrecy is essential, move the relevant source to a private repository and review GitHub access, Pages, Actions, package, and deployment visibility before publishing.

Do not promise “copy-proof”, “theft-proof”, or guaranteed prevention of reuse.

## 3. Proposed protection model

### 3.1 Ownership and copyright notice

After Owner confirms the correct rights holder and chain of title:

- Add a concise copyright notice near the top of README.
- Use the same rights-holder wording consistently in the root licence/terms, relevant source headers, and release materials.
- Identify the project name and repository clearly as DIAMOND AI.
- Do not claim a registered trademark unless registration is verified.
- Do not claim exclusive ownership of third-party components, open-source dependencies, user submissions, or assets whose rights have not been assigned/licensed.

Suggested README wording for Owner review (not yet a legal instrument):

```text
Copyright © 2026 Abu Taher / TRTT VOYAGE. All rights reserved.
DIAMOND AI is a TRTT VOYAGE project.
No licence to reuse, modify, distribute, or create derivative works is
granted except where expressly stated in a written licence or third-party notice.
```

The exact rights-holder name, year range, and wording must be confirmed by the Owner before publication.

### 3.2 Licence decision — Owner gate

Because the repository currently has no detected licence, do not silently add an OSI open-source licence.

Owner must choose and approve one of these directions after considering distribution and business goals:

1. **Proprietary / All Rights Reserved:** default direction if the intention is to reserve reuse, modification, redistribution, and derivative-work permissions. A properly reviewed licence/terms document must state the actual permitted uses and restrictions.
2. **Source-available commercial licence:** only if selected terms intentionally permit limited inspection or other defined use while restricting commercial use, redistribution, or other activities. The precise text and enforceability require legal review.
3. **Open-source licence:** only if the Owner intentionally wants to grant the permissions and obligations of a specific recognised licence.

Do not invent a custom legal licence or copy a random online template. Obtain qualified legal review for the chosen jurisdiction, rights holder, contributor history, and distribution model.

Until that decision is made, this blueprint is not a licence and does not change the repository's legal status.

### 3.3 Third-party materials and dependency notices

- Maintain a third-party inventory for packages, fonts, icons, images, datasets, code snippets, documentation, and generated assets.
- Record source, version, licence, required attribution, modifications, and approval for each material.
- Preserve upstream copyright and licence notices.
- Keep third-party materials outside the project's proprietary ownership claim.
- Add a root `THIRD_PARTY_NOTICES.md` only after the inventory is verified.
- Block importing material with unknown, incompatible, or unclear rights until reviewed.

### 3.4 README hardening

Rewrite the root README as the canonical DIAMOND AI project landing page. It should include:

- Correct project name, repository URL, Owner/rights-holder wording (after confirmation), and current Pages URL (verify before publishing).
- A clear copyright and licence status statement that links to the actual approved legal document.
- Product overview and module boundaries.
- Accurate current implementation status: demo vs production, local-only vs live integrations, and what is not connected.
- Installation, build, test, and contribution instructions that match the actual repository.
- Third-party notices and attribution policy.
- Security reporting instructions without publishing secrets or sensitive exploit details.
- A statement that project names/logos/brand assets are not automatically licensed by a code licence, once reviewed by counsel.
- No obsolete Learning School repository identifiers or old Pages links unless retained as clearly labelled historical context.

Never state that authentication, payments, production APIs, or security controls are live unless verified.

### 3.5 Contribution and ownership governance

Before accepting external contributions:

- Publish a contribution policy explaining review, provenance, originality, and third-party licence requirements.
- Decide whether a Developer Certificate of Origin (DCO), contributor licence agreement (CLA), or another process is appropriate; do not impose one without Owner/legal approval.
- Require contributors to identify copied/adapted material and its licence.
- Require review of ownership and compatibility before merging contributions.
- Keep a record of author, source, approvals, and relevant licence evidence.

### 3.6 GitHub repository controls

Subject to Owner approval and available plan/permissions, evaluate:

- Protect `main` with pull-request-only changes and required status checks.
- Require at least one authorised human review for sensitive paths such as `LICENSE`, `README.md`, `.github/`, release workflows, and security policy.
- Restrict who can push, bypass rules, change repository settings, or publish releases.
- Review Actions permissions, pin third-party Actions to verified commit SHAs, and avoid exposing secrets to untrusted pull requests.
- Enable dependency and secret scanning where available.
- Review Pages source and publication permissions.
- Keep sensitive source, credentials, private datasets, signing keys, and unreleased commercial material out of public history.

These controls reduce accidental or unauthorised changes; they do not prevent someone from copying code already visible in a public repository.

## 4. Proposed file set after Owner approval

| File | Purpose | Gate |
|---|---|---|
| `README.md` | Correct DIAMOND AI identity, status, copyright and licence links | Owner approves factual wording |
| `LICENSE` | The exact selected licence text | Owner selects; legal review |
| `THIRD_PARTY_NOTICES.md` | Verified third-party attribution and licence obligations | Inventory complete |
| `CONTRIBUTING.md` | Contribution, provenance and review rules | Owner approves |
| `SECURITY.md` | Responsible vulnerability reporting | Contact/channel confirmed |
| `COPYRIGHT.md` (optional) | Detailed ownership and rights statement | Legal review |

Do not create placeholder legal documents that could be mistaken for an operative licence.

## 5. Acceptance checklist

- [ ] Owner confirms legal rights holder and ownership chain.
- [ ] Existing code, assets, fonts, datasets, and contributions receive a provenance/licence audit.
- [ ] Owner explicitly chooses proprietary, source-available, or open-source licensing.
- [ ] Chosen legal text receives qualified review.
- [ ] README accurately names DIAMOND AI and links only to verified URLs.
- [ ] README status statements match the actual code and deployments.
- [ ] Third-party notices are complete and accurate.
- [ ] Contribution and security-reporting routes are approved and functional.
- [ ] GitHub rulesets, Actions permissions, Pages publication, and secret/dependency scanning are reviewed.
- [ ] A separate implementation PR is reviewed and explicitly approved by the Owner.

## 6. Change boundaries

This blueprint PR is documentation-only.

It does **not**:
- add, replace, or delete a `LICENSE` file;
- rewrite the root README;
- change repository visibility or GitHub settings;
- change branch protection/rulesets;
- alter Pages, Actions, secrets, deployments, or production systems;
- claim legal advice, verified exclusive title, or technical copy prevention.

All implementation steps remain separate, reviewable, and Owner-controlled.

---

**Decision requested from Owner:** confirm the rights holder and choose the intended licensing direction before any operative `LICENSE` or copyright/legal text is published.
