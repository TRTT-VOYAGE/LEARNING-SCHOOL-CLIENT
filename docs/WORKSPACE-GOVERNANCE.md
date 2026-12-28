# Workspace & Access Governance — Demo v1

## Purpose
A standalone demonstration of multi-workspace access governance for Learning School: workspace switching, six-role permission matrix, scoped access requests, approval/rejection flow and local audit presentation.

## Included behavior
- Two fictional workspaces with separate sample request and audit collections.
- Roles: Owner, Admin, Instructor, Finance, Support and Student.
- Ten explicit permissions with least-privilege defaults.
- Fail-closed permission evaluation: unknown role/permission or missing/mismatched workspace scope is denied.
- Requests begin pending. A governance-capable reviewer in the same workspace may approve/reject; requesters cannot decide their own request; decisions cannot be replayed.
- State is stored in browser localStorage under \`learning-school-governance-v1\`; reset is available in the audit view.
- No external dependencies, API calls, authentication, payment actions, email/SMS or server-side side effects.

## Run and test
Open \`workspace-governance.html\` in a modern browser or serve the repository root with a static file server.
\`\`\`sh
node --check assets/workspace-governance.js
node --check assets/workspace-governance-ui.js
node --test tests/workspace-governance.test.js
python scripts/build_site.py
\`\`\`
The build script runs JavaScript checks/tests when Node.js is available (GitHub Actions installs Node 22) and copies the standalone page into \`dist/\`.

## Production boundary — not implemented
This is a client-side demonstration only. Browser storage and JavaScript checks are not security controls. A production system must authenticate every actor, authorize every operation on a trusted server, bind every resource to a verified workspace ID, enforce role/permission changes server-side, protect audit events from alteration, validate approval policies, and test cross-tenant isolation. No live WordPress, student database, question bank, billing or identity-provider integration is claimed. Client API specifications and explicit approval are required before integration.

All names, memberships, requests, events and activity are fictional demo data. No secrets or real learner records are included.