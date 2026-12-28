# Learning School — Student App & SaaS Boss

**Project:** Learning School Job Preparation App  
**Repository:** TRTT-VOYAGE/LEARNING-SCHOOL-CLIENT  
**Owner:** ABU TAHER

> BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

## Product direction

An original, mobile-first Bangladesh job-preparation learning experience with two connected surfaces:

- **Student App:** Home, six preparation categories, searchable subject/chapter Question Bank, chapter practice, Live Practice / Model Test / Free Exam, timer, progress, result explanations, package display, profile and illustrative leaderboard.
- **SaaS Boss (Admin):** sample dashboard metrics, searchable student list, question authoring (four options, correct answer, explanation), exam creation, package creation, category/subject/chapter management, package assignment and subject-level performance reporting.

The demo uses an original red, white and black visual system and a D monogram. It does not reuse competitor branding, layouts, copy, images or assets.

## Current implementation boundary

The current branch is a **functional browser demo**, not a production SaaS release. Admin-created categories, subjects, chapters, questions, exams and packages flow into the Student App through a shared local data store in the same browser. Data persists in that browser's localStorage and can be reset from Admin.

All names, email addresses, questions, results, mentor profiles, leaderboard scores, prices and dashboard metrics are illustrative. Every surface identifies **Demo data, not real user data** and **Original design by TRTT VOYAGE**.

The separate Student/Admin login screens are navigation prototypes only. They do not authenticate users or enforce authorization. Never use them as a security boundary.

## Live architecture preparation

The browser demo is deliberately separated into:
- assets/app.js — UI workflows and local demo adapter.
- assets/app.css — original responsive design system.
- docs/LIVE-ARCHITECTURE.md — proposed API/data contracts and WordPress integration seam.
- 04-api-notes/README.md — facts still needed from the existing WordPress system.

The app is structured so a future backend adapter can replace localStorage without rewriting the student/admin screens. **No WordPress endpoint, authentication method, schema, API key, password, production data or real student record has been invented or connected.** Live integration requires sanitized API documentation, an approved staging environment, test accounts, a confirmed data model and explicit Owner authorization.

## Build and preview

    node --check assets/app.js
    python scripts/build_site.py

The build produces dist/index.html and dist/assets/. GitHub Actions checks JavaScript syntax and packages the static application. The existing GitHub Pages preview remains:

https://trtt-voyage.github.io/LEARNING-SCHOOL-CLIENT/

A PR preview reflects the merged Pages site only after Owner merges; a branch build is not automatically a published Pages deployment.

## Project notes

- Live architecture and API seam: docs/LIVE-ARCHITECTURE.md
- Existing WordPress/API discovery notes: 04-api-notes/README.md
- Build instructions: docs/BUILD.md
- Original app source: 03-design-sample/README.md

## Safety and approvals

- No secrets, production credentials, real customer/student data, database dumps or production API calls.
- No production WordPress or database changes.
- No client message or outreach.
- Mother #682 is untouched.
- Changes are submitted through a feature branch and PR. **Owner merge only** for this delivery.


## Business Operating System — Workflow Studio

The SaaS Boss now includes a local Workflow & Automation Studio. It models business processes as **Trigger → Condition → Action**, supports allowlisted event/condition/action types, starts new workflows paused, provides manual sample-event simulation, and records an inspectable local run history. The deterministic engine is separately testable with Node's built-in test runner (`node --test tests/workflow-engine.test.js`).

This is a local rule designer and simulator, not a live workflow service: no scheduler, webhook receiver, queue, email/SMS, payment operation, external API or background worker is connected. See [Workflow Studio documentation](docs/WORKFLOW-STUDIO.md).
