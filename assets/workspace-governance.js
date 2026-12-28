(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.WorkspaceGovernance = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const PERMISSIONS = Object.freeze([
    "workspace.read", "students.read", "students.manage", "content.manage",
    "exams.publish", "finance.read", "billing.manage", "support.manage",
    "governance.manage", "audit.read"
  ]);

  const ROLE_PERMISSIONS = Object.freeze({
    Owner: Object.freeze([...PERMISSIONS]),
    Admin: Object.freeze(["workspace.read", "students.read", "students.manage", "content.manage", "exams.publish", "finance.read", "support.manage", "governance.manage", "audit.read"]),
    Instructor: Object.freeze(["workspace.read", "students.read", "content.manage", "exams.publish"]),
    Finance: Object.freeze(["workspace.read", "finance.read", "billing.manage"]),
    Support: Object.freeze(["workspace.read", "students.read", "support.manage"]),
    Student: Object.freeze(["workspace.read"])
  });

  const ROLES = Object.freeze(Object.keys(ROLE_PERMISSIONS));

  function canAccess(input) {
    if (!input || !ROLES.includes(input.role) || !PERMISSIONS.includes(input.permission)) return false;
    if (!input.activeWorkspaceId || !input.resourceWorkspaceId) return false;
    if (input.activeWorkspaceId !== input.resourceWorkspaceId) return false;
    return ROLE_PERMISSIONS[input.role].includes(input.permission);
  }

  function createAccessRequest(input) {
    if (!input || typeof input !== "object") throw new TypeError("Request details are required");
    if (!input.id || !input.requester || !ROLES.includes(input.role)) throw new TypeError("A request ID, requester and valid role are required");
    if (!PERMISSIONS.includes(input.permission)) throw new TypeError("Unknown permission");
    if (!input.workspaceId) throw new TypeError("Workspace scope is required");
    const reason = String(input.reason || "").trim();
    if (reason.length < 8 || reason.length > 240) throw new RangeError("Reason must be 8–240 characters");
    return Object.freeze({
      id: String(input.id), requester: String(input.requester), role: input.role,
      permission: input.permission, workspaceId: String(input.workspaceId),
      reason, status: "pending", createdAt: input.createdAt || new Date(0).toISOString(),
      decidedAt: null, decidedBy: null
    });
  }

  function decideAccessRequest(request, decision, actor) {
    if (!request || request.status !== "pending") throw new Error("Only pending requests can be decided");
    if (!actor || !ROLES.includes(actor.role) || !actor.name || !actor.workspaceId) throw new TypeError("A valid decision maker is required");
    if (!canAccess({ role: actor.role, permission: "governance.manage", activeWorkspaceId: actor.workspaceId, resourceWorkspaceId: request.workspaceId })) {
      throw new Error("Decision maker lacks governance permission in this workspace");
    }
    if (actor.name === request.requester) throw new Error("Requesters cannot approve their own access request");
    if (decision !== "approved" && decision !== "rejected") throw new TypeError("Decision must be approved or rejected");
    return Object.freeze({ ...request, status: decision, decidedAt: actor.decidedAt || new Date(0).toISOString(), decidedBy: actor.name });
  }

  return Object.freeze({ PERMISSIONS, ROLE_PERMISSIONS, ROLES, canAccess, createAccessRequest, decideAccessRequest });
});
