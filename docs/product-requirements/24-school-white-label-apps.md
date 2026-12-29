# School-branded white-label apps

**Requirement ID:** LS-REQ-24
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Each participating school can have an app experience branded with its own school name and identity.

## Acceptance criteria

- [ ] Support school-specific name, logo, theme colors and approved contact/support details through controlled configuration.
- [ ] Isolate each school's users, content, reports and administration by tenant; enforce isolation server-side.
- [ ] Define whether schools receive separate app packages/store listings or a shared configurable app experience.
- [ ] Support tenant onboarding, branding review, version/configuration lifecycle and offboarding/export rules.
- [ ] Provide fallback branding and safe behavior when tenant configuration is missing or invalid.

## Current repository baseline

The current Android Demo is a single MCQ Pathshala BD branded app; multi-school white-label/tenant behavior is not documented.

## Dependencies and safety gates

Requires an approved multi-tenant architecture, school onboarding/verification, tenant isolation and security testing, app signing/package/store-distribution strategy, branding rights and support/operations model. No school tenant or separate app is provisioned by this PR.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
