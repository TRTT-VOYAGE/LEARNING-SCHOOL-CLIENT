# DIAMOND AI — Licensing Review & Release Checklist

> **Scope:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only.
> **Status at LIC-001:** checklist established; evidence collection and legal review are not represented as complete.
> **Policy:** [LICENSING-POLICY.md](./LICENSING-POLICY.md)
> **Register:** [LICENSING-PROVENANCE-REGISTER-TEMPLATE.csv](./LICENSING-PROVENANCE-REGISTER-TEMPLATE.csv)

## 1. Status vocabulary

- **NOT STARTED** — no review activity recorded.
- **IN PROGRESS** — review underway; evidence incomplete.
- **VERIFIED** — evidence inspected and reviewer/date recorded.
- **BLOCKED** — a specific issue prevents clearance; link the issue/evidence.
- **NOT APPLICABLE** — reviewer recorded why the gate does not apply.

A blank field is not a pass. Unknown, missing or conflicting evidence must remain NOT VERIFIED or BLOCKED.

## 2. Rights-holder and chain of title

| Check | Required evidence | Status |
|---|---|---|
| Exact legal rights-holder identified | Legal name, entity/individual status and authority evidence | NOT VERIFIED |
| Owner authority confirmed | Evidence that the approving person can grant the proposed rights | NOT VERIFIED |
| Repository origin and history reviewed | Relevant repository creation, commit and import history | NOT VERIFIED |
| Prior repositories/forks assessed for this project | Source lineage and permission evidence where applicable | NOT VERIFIED |
| Employee/contractor/partner work assessed | Relevant agreements or written permissions | NOT VERIFIED |
| Conflicts and exclusions documented | Itemized exceptions with resolution/owner | NOT VERIFIED |

## 3. Contributor and commit provenance

- [ ] Enumerate contributors and material commit authors for the relevant release scope.
- [ ] Identify commits imported, cherry-picked, copied or adapted from another repository.
- [ ] Record authorship and source for material files and substantial changes.
- [ ] Obtain written assignment, permission or licence where legally required.
- [ ] Confirm no contribution is treated as transferred merely because a PR was submitted.
- [ ] Record unresolved or unverifiable history as BLOCKED / NOT VERIFIED.

**Status:** NOT VERIFIED.

## 4. Software dependency inventory

- [ ] Inventory direct runtime dependencies.
- [ ] Inventory transitive dependencies where relevant to distribution.
- [ ] Inventory build, test, code-generation and packaging tools.
- [ ] Record package name, version, source, declared licence/SPDX ID and licence text.
- [ ] Review compatibility with the intended proprietary distribution.
- [ ] Preserve copyright, attribution, NOTICE and source-offer obligations.
- [ ] Record unknown, custom, dual, commercial or incompatible terms for legal review.
- [ ] Produce an SBOM where appropriate for the release format.

**Status:** NOT VERIFIED.

## 5. Asset and content inventory

- [ ] Fonts and typography assets.
- [ ] Icons, illustrations, logos and design-system assets.
- [ ] Images, screenshots, video, audio and animations.
- [ ] Educational questions, books, articles and other learning content.
- [ ] Datasets, sample data and synthetic/real data provenance.
- [ ] AI-generated or AI-assisted code, text, designs and media; record source/tool/terms where applicable.
- [ ] User-supplied materials and written permissions.
- [ ] Attribution, model/property releases or other permissions where applicable.

**Status:** NOT VERIFIED.

## 6. Notice and provenance register

- [ ] Populate one register row for every dependency, third-party asset and material contribution in the release scope.
- [ ] Link source, version/commit, declared licence and exact permission/notice evidence.
- [ ] Record modifications and intended distribution/use.
- [ ] Verify required notices are preserved in the correct shipped location.
- [ ] Reconcile the register against the actual release tree.
- [ ] Have a second reviewer inspect high-risk or ambiguous items.

**Status:** NOT COMPLETE. The CSV supplied with this PR is a blank template, not an inventory.

## 7. Legal and jurisdiction review

- [ ] Confirm the exact rights-holder and legal capacity.
- [ ] Review intended restrictions, permissions, exceptions and third-party carve-outs.
- [ ] Review applicable Bangladesh law and every other relevant distribution/customer jurisdiction with qualified counsel.
- [ ] Review copyright, software licensing, consumer/commercial terms and any export or data-related implications as applicable.
- [ ] Confirm the final licence does not purport to override third-party rights.
- [ ] Record counsel, review date, instrument version and unresolved advice.

**Status:** NOT PERFORMED.

## 8. Publication and release gate

Do not publish an operative root `LICENSE` until every applicable gate above is VERIFIED or has a documented legal resolution, the final legal text has qualified review, and the Human Owner approves the exact text and effective date.

- [ ] Final licence text approved.
- [ ] Root `LICENSE` matches the approved text exactly.
- [ ] Third-party notices and exclusions are complete.
- [ ] Contributor terms are approved and published.
- [ ] Security reporting instructions are present.
- [ ] Release tag/tree is reconciled against the reviewed inventory.
- [ ] Owner approval and evidence are recorded in the PR and permanent Mother ledger.

**Release status:** BLOCKED pending evidence, qualified legal review and Owner approval.

## 9. Evidence record for each completed check

Record: checklist item ID; repository/path or dependency; evidence URL/commit; reviewer; review timestamp; result; limitation; remediation/decision link. Corrections must be appended with a new date and evidence, not silently overwritten.

This checklist is a control document, not a certificate of legal compliance or ownership.

---

**🔥🦅👑💎🤖🦅🔥**
