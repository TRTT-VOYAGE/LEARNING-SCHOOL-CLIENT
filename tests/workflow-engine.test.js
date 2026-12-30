"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const engine = require("../assets/workflow-engine.js");

const workflow = overrides => engine.createWorkflow({
  id: "wf-test", name: "Test workflow", trigger: "exam.completed",
  condition: "score_below", threshold: 50, action: "create_task", active: true,
  ...overrides
});

test("creates a valid workflow with normalized safe fields", () => {
  const result = workflow({ name: "  Low score follow-up  " });
  assert.equal(result.name, "Low score follow-up");
  assert.equal(result.active, true);
});
test("rejects unknown trigger, condition and action", () => {
  assert.throws(() => workflow({ trigger: "shell.execute" }), /Unsupported trigger/);
  assert.throws(() => workflow({ condition: "eval" }), /Unsupported condition/);
  assert.throws(() => workflow({ action: "send_secret" }), /Unsupported action/);
});
test("rejects invalid names and non-finite thresholds", () => {
  assert.throws(() => workflow({ name: "x" }), /Workflow name/);
  assert.throws(() => workflow({ threshold: Infinity }), /Threshold/);
});
test("normalizes and validates configured priority", () => {
  assert.equal(workflow({ priority: " LOW " }).priority, "low");
  assert.equal(workflow().priority, "high");
  assert.throws(() => workflow({ priority: "urgent" }), /Unsupported priority/);
});
test("priority condition matches only the configured priority", () => {
  const low = workflow({ trigger: "support.ticket.created", condition: "priority_is", priority: "low" });
  assert.equal(engine.evaluate(low, { type: "support.ticket.created", priority: "low" }).matched, true);
  assert.equal(engine.evaluate(low, { type: "support.ticket.created", priority: "high" }).matched, false);
  const high = workflow({ trigger: "support.ticket.created", condition: "priority_is", priority: "high" });
  assert.equal(engine.evaluate(high, { type: "support.ticket.created", priority: "high" }).matched, true);
  assert.equal(engine.evaluate(high, { type: "support.ticket.created", priority: "HIGH" }).matched, true);
  assert.equal(engine.evaluate(high, { type: "support.ticket.created", priority: "normal" }).matched, false);
});
test("legacy priority workflows without a saved level retain the High default", () => {
  const legacy = { ...workflow({ condition: "priority_is" }), priority: undefined };
  assert.equal(engine.evaluate(legacy, { type: "exam.completed", priority: "high" }).matched, true);
  assert.equal(engine.evaluate(legacy, { type: "exam.completed", priority: "low" }).matched, false);
});
test("sample events validate and preserve the selected priority", () => {
  assert.equal(engine.sampleEvent("support.ticket.created", "normal").priority, "normal");
  assert.throws(() => engine.sampleEvent("support.ticket.created", "urgent"), /Unsupported priority/);
});
test("matches low exam score and rejects score above threshold", () => {
  const w = workflow();
  assert.equal(engine.evaluate(w, { type: "exam.completed", score: 42 }).matched, true);
  assert.equal(engine.evaluate(w, { type: "exam.completed", score: 75 }).matched, false);
});
test("does not execute inactive or wrong-trigger workflows", () => {
  assert.equal(engine.evaluate(workflow({ active: false }), { type: "exam.completed", score: 1 }).matched, false);
  assert.equal(engine.evaluate(workflow(), { type: "student.enrolled", score: 1 }).matched, false);
});
test("simulates an action without performing external side effects", () => {
  const run = engine.runWorkflow(workflow(), { type: "exam.completed", score: 30, studentName: "Demo Student" }, new Date("2026-12-28T00:00:00Z"));
  assert.equal(run.matched, true);
  assert.equal(run.actions[0].outcome, "simulated");
  assert.match(run.actions[0].note, /No external message/);
  assert.equal(run.timestamp, "2026-12-28T00:00:00.000Z");
});
test("sample events are typed and invalid event types are rejected", () => {
  assert.equal(engine.sampleEvent("payment.recorded").amount, 750);
  assert.throws(() => engine.sampleEvent("arbitrary.event"), /Unsupported trigger/);
});
test("supports package-missing and amount-threshold conditions", () => {
  const missing = workflow({ trigger: "student.enrolled", condition: "package_missing" });
  assert.equal(engine.evaluate(missing, { type: "student.enrolled", packageId: "" }).matched, true);
  const payment = workflow({ trigger: "payment.recorded", condition: "amount_at_least", threshold: 500 });
  assert.equal(engine.evaluate(payment, { type: "payment.recorded", amount: 750 }).matched, true);
});
test("validates event payload types and normalizes optional fields", () => {
  const result = engine.validateEvent({ type: "support.ticket.created", priority: " HIGH ", packageId: "  pkg-1  " });
  assert.equal(result.valid, true);
  assert.equal(result.event.priority, "high");
  assert.equal(result.event.packageId, "pkg-1");
});
test("rejects malformed event types, scores, amounts, priorities and package IDs", () => {
  assert.equal(engine.validateEvent(null).valid, false);
  assert.equal(engine.validateEvent({ type: "unknown.event" }).valid, false);
  assert.equal(engine.validateEvent({ type: "exam.completed", score: "42" }).valid, false);
  assert.equal(engine.validateEvent({ type: "exam.completed", score: 101 }).valid, false);
  assert.equal(engine.validateEvent({ type: "payment.recorded", amount: -1 }).valid, false);
  assert.equal(engine.validateEvent({ type: "support.ticket.created", priority: "urgent" }).valid, false);
  assert.equal(engine.validateEvent({ type: "student.enrolled", packageId: 7 }).valid, false);
});
test("fails closed when a condition's required event value is missing", () => {
  const score = engine.evaluate(workflow(), { type: "exam.completed" });
  assert.equal(score.matched, false);
  assert.match(score.reason, /valid score/);
  const amount = engine.evaluate(workflow({ trigger: "payment.recorded", condition: "amount_at_least" }), { type: "payment.recorded" });
  assert.equal(amount.matched, false);
  assert.match(amount.reason, /valid non-negative amount/);
  const priority = engine.evaluate(workflow({ trigger: "support.ticket.created", condition: "priority_is" }), { type: "support.ticket.created" });
  assert.equal(priority.matched, false);
  assert.match(priority.reason, /valid priority/);
});
test("treats whitespace-only package IDs as missing", () => {
  const missing = workflow({ trigger: "student.enrolled", condition: "package_missing" });
  assert.equal(engine.evaluate(missing, { type: "student.enrolled", packageId: "   " }).matched, true);
});
