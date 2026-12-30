# DAI-0101-WP-01 — Role & Permission Matrix Contract

🔥🦅👑💎🤖🦅🔥

**Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`  
**Parent:** [Permanent Mother PR #53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53)  
**Batch:** B003 — Roles & authorization  
**Feature:** DAI-0101 — Role catalogue and permission matrix  
**Work package:** DAI-0101-WP-01  
**Dependencies:** [B001 / DAI-0001-WP-01 identity contract](../B001/DAI-0001-WP-01-identity-contract.md); [B002 / DAI-0051-WP-01 tenant/workspace lifecycle contract](../B002/DAI-0051-WP-01-tenant-workspace-lifecycle-contract.md)  
**Related demo:** [Workspace & Access Governance](../../WORKSPACE-GOVERNANCE.md)  
**Status:** Provider-neutral contract proposal for Owner review. The matrix below documents the existing demo baseline; it is not an approved production authorization policy.

## 1. User and operator outcome

A verified identity receives only the permissions explicitly granted for the active tenant/workspace context. Every protected operation is authorized by a trusted server against current membership, role, resource scope and lifecycle state. Missing, stale, ambiguous or mismatched context is denied by default.

This package formalizes the role and permission vocabulary already demonstrated by the local Workspace Governance prototype. It does not activate server-side authorization or grant any real user access.

## 2. Scope

- Define a provider-neutral role catalogue and permission vocabulary.
- Record the current six-role / ten-permission demo matrix as a **proposal for review**, not as a final policy.
- Define fail-closed authorization evaluation and role-assignment boundaries.
- Identify privileged actions, separation-of-duties expectations and required negative tests.
- Record unresolved Owner decisions and dependencies before implementation.

No authentication provider, token format, API route, database schema, production role assignment or support-impersonation capability is selected.

## 3. Proposed role catalogue

| Role | Intended responsibility | Proposed boundary |
|---|---|---|
| Owner | Accountable owner of one tenant/workspace context | Broadest tenant-scoped governance authority; no automatic platform-wide or cross-tenant authority |
| Admin | Day-to-day workspace administration | Operational administration without billing-management permission by default |
| Instructor | Teaching and learning-content operations | Learning content and exam publication; no finance, billing or governance administration by default |
| Finance | Financial visibility and billing operations | Finance and billing only; no student-management or content permissions by default |
| Support | Workspace-scoped support operations | Support workflow only; no unrestricted student-record access or cross-tenant access |
| Student | Learner-facing access | Minimum workspace entry permission; individual learning-resource permissions require separate product/API decisions |

Role names and responsibility descriptions are proposals. The Owner must approve the production role catalogue, role cardinality, custom-role policy and assignment authority before implementation.

## 4. Proposed permission vocabulary and demo baseline

The ten permission identifiers below are copied from the current local demo's `assets/workspace-governance.js`. They are stable proposal identifiers for review, not proof of server-side enforcement.

| Permission | Intended meaning |
|---|---|
| `workspace.read` | Read permitted information about the active workspace |
| `students.read` | Read student records within an explicitly authorized scope |
| `students.manage` | Create or update student records within an explicitly authorized scope |
| `content.manage` | Create or edit learning content within the authorized scope |
| `exams.publish` | Publish or unpublish exams within the authorized scope |
| `finance.read` | Read permitted finance information |
| `billing.manage` | Perform explicitly approved billing administration |
| `support.manage` | Manage permitted support cases and actions |
| `governance.manage` | Manage workspace-scoped governance requests and decisions |
| `audit.read` | Read permitted audit history |

### Existing demo role-to-permission matrix (proposed baseline)

| Role | workspace.read | students.read | students.manage | content.manage | exams.publish | finance.read | billing.manage | support.manage | governance.manage | audit.read |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Owner | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| Admin | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | — | ✓ | ✓ | ✓ |
| Instructor | ✓ | ✓ | — | ✓ | ✓ | — | — | — | — | — |
| Finance | ✓ | — | — | — | — | ✓ | ✓ | — | — | — |
| Support | ✓ | ✓ | — | — | — | — | — | ✓ | — | — |
| Student | ✓ | — | — | — | — | — | — | — | — | — |

**Important:** this matrix is a reviewable starting point inherited from a fictional, browser-local demonstration. It is not approved for production, does not account for every resource/action, and must not be used as a substitute for resource-level authorization. In particular, the proposed `students.read` permission for Support requires explicit privacy, child-data and purpose-limitation review before any production policy is approved.

## 5. Authorization evaluation contract

Every protected server-side operation must evaluate all applicable conditions:

1. Authenticate the principal using the separately approved B001 identity contract.
2. Resolve current membership for the requested tenant/workspace; never trust a client-supplied role or tenant ID as proof.
3. Confirm tenant and workspace lifecycle permits the requested operation, using the B002 contract after its Owner decisions are resolved.
4. Resolve the effective role and permission from authoritative server-side records.
5. Check the exact action and resource scope, including ownership and relationship constraints.
6. Deny when identity, membership, permission, resource scope or policy state is missing, malformed, stale, ambiguous or inconsistent.
7. Record a privacy-minimized audit event for privileged decisions and policy changes.

Client-side navigation, hidden buttons, browser storage, JWT claims without server-side policy validation, and local demo checks are not authorization controls.

## 6. Role assignment and governance safeguards

The following are proposed controls requiring Owner review:

- Only an explicitly authorized tenant/workspace governance actor may assign or revoke roles within that same scope.
- A requester must not approve their own access request or role elevation.
- Role changes must record actor, target principal, old/new role, scope, reason, timestamp and decision outcome.
- Revocation must affect subsequent protected requests promptly; existing sessions and cached client state do not preserve permission.
- A user may hold memberships in multiple workspaces, but permissions must be evaluated independently for each active context.
- No role automatically grants cross-tenant access, platform-operator access, impersonation, secret access or unrestricted export.
- Break-glass/support access, if required, must be separately specified, time-bounded, independently approved and auditable.
- Custom roles, permission inheritance, role hierarchy and delegated administration remain unselected.

## 7. Acceptance criteria

- [ ] Owner reviews and approves the production role catalogue and role-to-permission matrix.
- [ ] Every permission has a precise resource/action definition, scope and explicit non-goals.
- [ ] Role assignment, revocation, multi-membership and approval authority are decided.
- [ ] The policy defines how tenant/workspace lifecycle affects authorization.
- [ ] Server-side enforcement is mandatory for every protected API, background job, search, export and file operation.
- [ ] Unknown roles, permissions, scopes and policy versions fail closed.
- [ ] Automated negative tests cover cross-tenant access, cross-workspace access, privilege escalation, stale membership, revoked roles and self-approval.
- [ ] Audit events are privacy-minimized and cannot be altered by ordinary workspace members.
- [ ] Synthetic identities and tenant/workspace fixtures are used for tests; no real student/customer data is required.
- [ ] Security and child-data privacy review is complete before production implementation.

## 8. Security and privacy gates

**HIGH-RISK implementation boundary.** This package is documentation-only. Do not implement production RBAC, role assignment APIs, privileged support access, database changes or authorization middleware until:

- B001 identity provider/API and stable-principal mapping are approved.
- B002 tenant/workspace hierarchy, membership and lifecycle decisions are approved.
- The Owner approves the role catalogue, permission semantics and assignment authority.
- A threat model covers IDOR/BOLA, privilege escalation, role confusion, stale sessions, tenant switching, support abuse and background-job authorization.
- Child-data, guardian, privacy, retention and audit requirements receive appropriate review.
- Synthetic multi-tenant tests, exact-head CI and rollback/recovery plans are ready.

No real credentials, production endpoints, student records, secrets or external integrations belong in this work package.

## 9. Explicit non-goals

- No identity-provider or authentication implementation.
- No production authorization middleware, API, database schema or migration.
- No changes to the browser demo or Android runtime.
- No production role assignment, support impersonation or cross-tenant operations.
- No final legal/privacy compliance claim or assertion that the current demo is secure.
- No deployment, external service, payment or real-data integration.

## 10. Validation and decision record

- [x] Batch and feature mapping follows the published blueprint: B003 / DAI-0101.
- [x] Existing six-role / ten-permission demo baseline inspected and identified as proposal-only.
- [x] B001 and B002 dependencies linked; no identity or tenant decisions silently assumed.
- [x] Production implementation explicitly blocked pending Owner/security/privacy decisions.
- [ ] Automated repository checks — run on the exact PR head.
- [ ] Owner review of role catalogue and permission semantics — pending.

---

**🔥🦅👑💎🤖🦅🔥**

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
