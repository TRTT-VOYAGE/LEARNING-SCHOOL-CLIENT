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
      case "score_below": return Number(event.score) < workflow.threshold;
      case "package_missing": return !event.packageId;
      case "amount_at_least": return Number(event.amount) >= workflow.threshold;
      case "priority_is": return String(event.priority || "").trim().toLowerCase() === String(workflow.priority || "high").trim().toLowerCase();
      default: return false;
    }
  }
  function evaluate(workflow, event) {
    if (!workflow || !event || !workflow.active) return { matched: false, reason: "Workflow is inactive or input is missing" };
    if (workflow.trigger !== event.type) return { matched: false, reason: "Trigger does not match" };
    const matched = matchesCondition(workflow, event);
    return { matched, reason: matched ? "Trigger and condition matched" : "Condition did not match" };
  }
  function runWorkflow(workflow, event, now) {
    const verdict = evaluate(workflow, event);
    const timestamp = (now || new Date()).toISOString();
    if (!verdict.matched) return { workflowId: workflow?.id || null, eventType: event?.type || null, matched: false, reason: verdict.reason, actions: [], timestamp };
    const subject = String(event.studentName || event.subject || "Demo record").slice(0, 100);
    const action = {
      type: workflow.action,
      label: LABELS[workflow.action],
      target: subject,
      outcome: "simulated",
      note: "No external message, payment, account change or background job was executed."
    };
    return { workflowId: workflow.id, workflowName: workflow.name, eventType: event.type, matched: true, reason: verdict.reason, actions: [action], timestamp };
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
  return Object.freeze({ TRIGGERS, CONDITIONS, ACTIONS, PRIORITIES, LABELS, createWorkflow, evaluate, runWorkflow, sampleEvent });
});
