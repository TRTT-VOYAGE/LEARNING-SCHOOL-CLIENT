# Learning School — Live Architecture Preparation

## 1. Current browser-demo architecture

index.html is the app shell. assets/app.js renders Student App and SaaS Boss workflows. assets/app.css owns the original responsive design system.

The current data adapter uses browser localStorage under the key learning-school-demo-v1. Seed records are fictional. Admin writes update the same local dataset consumed by Student views, so newly added categories, subjects, chapters, questions, exams and packages become visible in that browser immediately.

This proves local interaction only. It does not prove multi-user synchronization, secure authorization, persistence across devices, payment processing, or server-side reporting.

## 2. Recommended future application layers

Keep the UI independent from storage by introducing a backend adapter with these conceptual responsibilities:

- AuthProvider: student/admin sign-in, session renewal, logout, role claims and password reset.
- CatalogRepository: categories, subjects, chapters and question-bank reads.
- ExamRepository: exam definitions, attempts, answers, timer policy and result submission.
- PackageRepository: package catalogue, subscriptions, expiry and entitlements.
- StudentRepository: profiles, progress and leaderboard eligibility.
- AdminRepository: student management, content authoring, assignments and reports.

The local adapter can remain as a development fixture. A WordPress REST adapter or a dedicated backend adapter can implement the same interface later.

## 3. WordPress/API integration seam

Do not hardcode a WordPress route into the UI. After the Owner/client supplies sanitized API documentation, configure an environment-specific API base URL outside source control and implement a typed adapter.

Potential resource mapping (conceptual names only; **not confirmed WordPress routes**):

| Product resource | Required fields to confirm |
|---|---|
| Categories | id, name, slug, display order, active state |
| Subjects / chapters | ids, parent relationships, category mapping, order |
| Questions | id, body, four options, correct option, explanation, subject/chapter, publication state |
| Exams | id, title, category, duration, question selection policy, availability |
| Attempts / results | student id, exam id, answers, score, timestamps, review permissions |
| Packages | id, name, price/currency, duration, entitlements, active state |
| Students | id, profile fields, role, package/subscription state |
| Reports | permitted aggregate metrics, subject performance and date range |

These are data-contract requirements, not promises that the current WordPress installation exposes these endpoints.

## 4. Security requirements before live use

1. Confirm the WordPress version, REST API availability, route ownership and staging URL.
2. Use server-side authentication and role-based authorization. Never trust a browser-supplied role.
3. Keep credentials in the hosting platform's secret manager; never in HTML, JavaScript, Git history or client-visible configuration.
4. Enforce question authoring, answer-key visibility, package assignment and student-record permissions on the server.
5. Submit exam answers to the server and calculate authoritative scores server-side. A browser timer alone is not exam integrity.
6. Validate and rate-limit all writes; add audit history for admin actions.
7. Minimize personal data, define retention and backup policies, and use synthetic test accounts in staging.
8. Verify payment provider, webhook signature and entitlement rules before offering paid packages.
9. Add automated API contract, authorization, integration and recovery tests before production rollout.

## 5. Authentication boundary

The current Student/Admin login controls are demo navigation only. They do not authenticate, hash passwords, issue tokens or protect Admin routes. Replace them with the approved identity provider or WordPress authentication integration. Admin permissions must be checked on every server-side operation.

## 6. Go-live checklist

- [ ] Sanitized API specification and approved staging URL received.
- [ ] Data ownership and migration strategy confirmed.
- [ ] Student/Admin roles and permission matrix approved.
- [ ] Backend adapter and server-side validation implemented.
- [ ] Real exam scoring and answer-key access protected server-side.
- [ ] Package/payment lifecycle and webhook handling tested.
- [ ] Privacy, retention, backup and incident response reviewed.
- [ ] Accessibility, browser, mobile and load tests passed.
- [ ] Owner approves production deployment separately.

**Status:** Architecture preparation only. No live API or production connection is present.


## 7. Workflow and automation service seam

The browser Workflow Studio currently stores local rules and simulation history in a separate localStorage namespace. For a live service, introduce a server-side Workflow API and worker boundary rather than running arbitrary actions in the browser.

Conceptual contracts to confirm and version:
- Workflow definition: tenant/workspace ID, name, trigger type, condition DSL version, allowlisted action, enabled state, creator and timestamps.
- Event envelope: event ID, tenant/workspace ID, event type, schema version, occurred-at timestamp and validated minimal payload.
- Execution: workflow ID/version, event ID, idempotency key, matched condition, action result, attempt count, status and timestamps.
- Audit: actor/service identity, requested action, authorization decision, approval reference, before/after summary and correlation ID.

Production requirements: authenticated event ingress, tenant isolation, schema validation, idempotent queue processing, retry/backoff, dead-letter queue, rate limits, per-action authorization, human approval for sensitive actions, immutable audit retention and operator kill switch. Do not execute arbitrary code or allow the client to choose privileged server actions.

The current browser simulator is not connected to any of these services. It is an interaction prototype and a contract-design aid only.
