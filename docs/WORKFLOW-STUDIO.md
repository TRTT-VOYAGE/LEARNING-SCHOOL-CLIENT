# Workflow & Automation Studio

## What this module adds

Learning School now includes a first **Business Operating System** capability: a configurable workflow rule studio.

A workflow is defined as:

**Trigger → Condition → Action**

Supported demo triggers:
- Student enrolled
- Exam completed
- Payment recorded (sample event only)
- Support ticket created
- Content review requested

Supported conditions:
- Always
- Exam score below a threshold
- Student has no package
- Recorded amount at least a threshold
- Priority matches a selected level (Low, Normal or High)

Supported simulated actions:
- Create internal task
- Create in-app notification
- Assign a responsible owner
- Flag a record for review
- Create a follow-up record

## How to use

1. Open SaaS Boss → Workflow Studio.
2. Create a workflow. New rules are paused by default.
3. For a priority condition, select the priority level the workflow should match.
4. Activate a rule only after reviewing its trigger, condition, priority and action.
5. Choose a sample event and its priority, then run the test.
6. Inspect the audit trail and matched rules.
7. Pause, reactivate or delete rules.

## Event validation

The engine exposes `validateEvent(event)` and validates event objects before evaluating a workflow:
- Event type must be one of the supported trigger allowlist values.
- Optional score values must be finite numbers from 0 to 100.
- Optional amount values must be finite, non-negative numbers.
- Optional priority values must be Low, Normal or High; accepted values are normalized to lowercase.
- A supplied package ID must be a string and is trimmed before condition matching.
- Conditions that need a score, amount or priority fail closed when that value is missing or invalid. Invalid events do not match and return a reason plus validation errors.

The engine validates workflow trigger, condition, action and priority values against explicit allowlists. A `priority_is` condition matches only the selected Low, Normal or High event priority; older saved workflows without a priority value default to High. It does not evaluate arbitrary JavaScript or execute user-supplied code.

## Current execution boundary

This is a browser-local workflow designer and deterministic simulator. Workflow definitions and run history are stored in localStorage under `learning-school-ops-v1`, separately from student demo records.

A simulated action is **not** a real task assignment, notification, payment operation, message, email, SMS, background job or external API call. There is no scheduler, webhook receiver, queue, retry worker, multi-user sync or server-side audit log.

## Future live architecture

A production implementation should move workflow definitions and execution to a server-side service:
- authenticated event ingestion and schema validation;
- durable queue with idempotency keys and bounded retries;
- server-side condition evaluation and allowlisted action handlers;
- permission checks per tenant and action;
- append-only execution/audit records;
- dead-letter handling, replay controls and observability;
- human approval gates for sensitive or irreversible actions.

Do not connect live payment, student messaging or external systems until API contracts, permissions, consent, data retention and staging tests are approved.

**Demo data, not real user data** · **Original design by TRTT VOYAGE**
