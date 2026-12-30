(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.LearningSchoolWorkflowEngine = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";
  const TRIGGERS = Object.freeze(["student.enrolled", "exam.completed", "payment.recorded", "support.ticket.created", "content.review.requested"]);
  const CONDITIONS = Object.freeze(["always", "score_below", "package_missing", "amount_at_least", "priority_is"]);
  const ACTIONS = Object.freeze(["create_task", "notify_student", "assign_owner", "flag_review", "create_followup"]);
  const PRIORITIES = Object.freeze(["low", "normal", "high"]);
  const LABELS = Object.freeze({
    "student.enrolled":"Student enrolled", "exam.completed":"Exam completed",
    "payment.recorded":"Payment recorded", "support.ticket.created":"Support ticket created",
    "content.review.requested":"Content review requested",
    "create_task":"Create internal task", "notify_student":"Create in-app notification",
    "assign_owner":"Assign responsible owner", "flag_review":"Flag for review",
    "create_followup":"Create follow-up record"
  });
  function assertChoice(value, choices, field) {
    if (!choices.includes(value)) throw new TypeError("Unsupported " + field + ": " + value);
  }
  function validateEvent(event) {
    const errors = [];
    if (!event || typeof event !== "object" || Array.isArray(event)) {
      return { valid: false, errors: ["Event must be an object"] };
    }
    if (typeof event.type !== "string" || !TRIGGERS.includes(event.type)) {
      errors.push("Event type is not supported");
    }
    if (event.score !== undefined && (typeof event.score !== "number" || !Number.isFinite(event.score) || event.score < 0 || event.score > 100)) {
      errors.push("Score must be a finite number from 0 to 100");
    }
    if (event.amount !== undefined && (typeof event.amount !== "number" || !Number.isFinite(event.amount) || event.amount < 0)) {
      errors.push("Amount must be a finite non-negative number");
    }
    if (event.priority !== undefined && (typeof event.priority !== "string" || !PRIORITIES.includes(event.priority.trim().toLowerCase()))) {
      errors.push("Priority must be Low, Normal or High");
    }
    if (event.packageId !== undefined && typeof event.packageId !== "string") {
      errors.push("Package ID must be a string when supplied");
    }
    if (errors.length) return { valid: false, errors };
    const normalized = { ...event };
    if (typeof normalized.priority === "string") normalized.priority = normalized.priority.trim().toLowerCase();
    if (typeof normalized.packageId === "string") normalized.packageId = normalized.packageId.trim();
    return { valid: true, errors: [], event: normalized };
  }
  function createWorkflow(input) {
    if (!input || typeof input !== "object") throw new TypeError("Workflow input is required");
    const name = String(input.name || "").trim();
    if (name.length < 3 || name.length > 80) throw new TypeError("Workflow name must be 3–80 characters");
    assertChoice(input.trigger, TRIGGERS, "trigger");
    assertChoice(input.condition, CONDITIONS, "condition");
    assertChoice(input.action, ACTIONS, "action");
    const threshold = Number(input.threshold ?? 0);
    if (!Number.isFinite(threshold) || threshold < 0 || threshold > 100000000) throw new TypeError("Threshold must be a non-negative finite number");
    const priority = String(input.priority || "high").trim().toLowerCase();
    assertChoice(priority, PRIORITIES, "priority");
    return {
      id: String(input.id || "wf-" + Date.now().toString(36)),
      name, trigger: input.trigger, condition: input.condition,
      threshold, priority, action: input.action, active: Boolean(input.active),
      createdAt: input.createdAt || new Date().toISOString()
    };
  }
  function matchesCondition(workflow, event) {
    switch (workflow.condition) {
      case "always": return true;
      case "score_below": return event.score < workflow.threshold;
      case "package_missing": return !event.packageId;
      case "amount_at_least": return event.amount >= workflow.threshold;
      case "priority_is": return event.priority === String(workflow.priority || "high").trim().toLowerCase();
      default: return false;
    }
  }
  function evaluate(workflow, event) {
    if (!workflow || !event || !workflow.active) return { matched: false, reason: "Workflow is inactive or input is missing" };
    const validation = validateEvent(event);
    if (!validation.valid) return { matched: false, reason: "Invalid event: " + validation.errors.join("; "), errors: validation.errors };
    const normalizedEvent = validation.event;
    if (workflow.trigger !== normalizedEvent.type) return { matched: false, reason: "Trigger does not match" };
    const requiredField = {
      score_below: ["score", "A valid score from 0 to 100 is required"],
      amount_at_least: ["amount", "A valid non-negative amount is required"],
      priority_is: ["priority", "A valid priority is required"]
    }[workflow.condition];
    if (requiredField && normalizedEvent[requiredField[0]] === undefined) {
      return { matched: false, reason: "Invalid event: " + requiredField[1], errors: [requiredField[1]] };
    }
    const matched = matchesCondition(workflow, normalizedEvent);
    return { matched, reason: matched ? "Trigger and condition matched" : "Condition did not match" };
  }
  function runWorkflow(workflow, event, now) {
    const verdict = evaluate(workflow, event);
    const timestamp = (now || new Date()).toISOString();
    if (!verdict.matched) return { workflowId: workflow?.id || null, eventType: event?.type || null, matched: false, reason: verdict.reason, errors: verdict.errors || [], actions: [], timestamp };
    const subject = String(event.studentName || event.subject || "Demo record").slice(0, 100);
    const action = {
      type: workflow.action,
      label: LABELS[workflow.action],
      target: subject,
      outcome: "simulated",
      note: "No external message, payment, account change or background job was executed."
    };
    return { workflowId: workflow.id, workflowName: workflow.name, eventType: event.type, matched: true, reason: verdict.reason, errors: [], actions: [action], timestamp };
  }
  function sampleEvent(type, priority) {
    assertChoice(type, TRIGGERS, "trigger");
    const eventPriority = String(priority || "high").trim().toLowerCase();
    assertChoice(eventPriority, PRIORITIES, "priority");
    const base = { type, studentName: "নমুনা শিক্ষার্থী", packageId: "", score: 42, amount: 500, priority: eventPriority, subject: "Demo content" };
    if (type === "payment.recorded") base.amount = 750;
    if (type === "exam.completed") base.score = 42;
    if (type === "student.enrolled") base.packageId = "";
    return base;
  }
  return Object.freeze({ TRIGGERS, CONDITIONS, ACTIONS, PRIORITIES, LABELS, validateEvent, createWorkflow, evaluate, runWorkflow, sampleEvent });
});
