# Learning School — Student App & SaaS Boss Demo

Open the root GitHub Pages preview or this folder's index.html to inspect the browser demo.

## Included
- Student Home and six preparation categories.
- Searchable subject/chapter Question Bank; clicking a chapter starts practice.
- Live Practice, Model Test and Free Exam flows with timer, previous/next navigation, progress, automatic submission and calculated results with explanations.
- Student progress, profile and fictional leaderboard.
- SaaS Boss Admin: dashboard, searchable fictional student list, question authoring, exam/package creation, category/subject/chapter management, package assignment and subject performance report.
- **Workspace Control Center:** standalone multi-workspace access governance demo with six-role permission matrix, workspace-scoped access requests, approval/rejection flow and local audit view. Open [workspace-governance.html](../workspace-governance.html).

Admin-created demo content is shared with the Student App through localStorage in the same browser profile. Use Reset Demo Data in Admin to restore the fictional seed records.

## Important boundary
This is a functional local browser demo, not a production SaaS app. Login is a role-navigation mock only. The Workspace Control Center is also client-side only: it does not authenticate users or enforce server-side authorization. No secure authentication, API, WordPress integration, database service, payment system, real learner data or multi-device sync is present. See docs/LIVE-ARCHITECTURE.md and docs/WORKSPACE-GOVERNANCE.md before planning live integration.

Every sample is labeled Demo data, not real user data. Original design by TRTT VOYAGE.
