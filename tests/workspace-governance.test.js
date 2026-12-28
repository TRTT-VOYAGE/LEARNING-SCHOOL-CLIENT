const test = require("node:test");
const assert = require("node:assert/strict");
const G = require("../assets/workspace-governance.js");

test("all declared roles have a permission list", () => {
  assert.deepEqual(G.ROLES, ["Owner", "Admin", "Instructor", "Finance", "Support", "Student"]);
  for (const role of G.ROLES) assert.ok(Array.isArray(G.ROLE_PERMISSIONS[role]));
});

test("workspace scope is checked before role capability", () => {
  assert.equal(G.canAccess({role:"Owner",permission:"billing.manage",activeWorkspaceId:"northstar",resourceWorkspaceId:"meridian"}), false);
  assert.equal(G.canAccess({role:"Owner",permission:"billing.manage",activeWorkspaceId:"northstar",resourceWorkspaceId:"northstar"}), true);
});

test("unknown roles, permissions and missing scope fail closed", () => {
  assert.equal(G.canAccess({role:"Root",permission:"students.read",activeWorkspaceId:"a",resourceWorkspaceId:"a"}), false);
  assert.equal(G.canAccess({role:"Admin",permission:"root.shell",activeWorkspaceId:"a",resourceWorkspaceId:"a"}), false);
  assert.equal(G.canAccess({role:"Admin",permission:"students.read",activeWorkspaceId:"a",resourceWorkspaceId:""}), false);
});

test("least privilege: instructor cannot manage billing or governance", () => {
  for (const permission of ["billing.manage","governance.manage","audit.read"]) {
    assert.equal(G.canAccess({role:"Instructor",permission,activeWorkspaceId:"northstar",resourceWorkspaceId:"northstar"}), false);
  }
});

test("access request validates scope and reason", () => {
  assert.throws(() => G.createAccessRequest({id:"x",requester:"A",role:"Student",permission:"students.manage",workspaceId:"w",reason:"short"}), /8–240/);
  assert.throws(() => G.createAccessRequest({id:"x",requester:"A",role:"Student",permission:"made.up",workspaceId:"w",reason:"valid reason"}), /Unknown permission/);
  const request = G.createAccessRequest({id:"x",requester:"Instructor A",role:"Instructor",permission:"students.manage",workspaceId:"northstar",reason:"Need to fix learner records"});
  assert.equal(request.status,"pending");
});

test("only a governance-capable reviewer in the same workspace can decide", () => {
  const request = G.createAccessRequest({id:"x",requester:"Instructor A",role:"Instructor",permission:"students.manage",workspaceId:"northstar",reason:"Need to fix learner records"});
  assert.throws(() => G.decideAccessRequest(request,"approved",{role:"Admin",name:"Admin A",workspaceId:"meridian"}), /lacks governance permission/);
  assert.throws(() => G.decideAccessRequest(request,"approved",{role:"Instructor",name:"Instructor B",workspaceId:"northstar"}), /lacks governance permission/);
});

test("requester cannot approve their own request", () => {
  const request = G.createAccessRequest({id:"x",requester:"Workspace Owner",role:"Owner",permission:"billing.manage",workspaceId:"northstar",reason:"Need finance access for review"});
  assert.throws(() => G.decideAccessRequest(request,"approved",{role:"Owner",name:"Workspace Owner",workspaceId:"northstar"}), /own access request/);
});

test("eligible reviewer can approve once; decided requests cannot be replayed", () => {
  const request = G.createAccessRequest({id:"x",requester:"Instructor A",role:"Instructor",permission:"students.manage",workspaceId:"northstar",reason:"Need to fix learner records"});
  const decided = G.decideAccessRequest(request,"approved",{role:"Owner",name:"Workspace Owner",workspaceId:"northstar",decidedAt:"2026-12-28T12:00:00.000Z"});
  assert.equal(decided.status,"approved");
  assert.equal(decided.decidedBy,"Workspace Owner");
  assert.throws(() => G.decideAccessRequest(decided,"rejected",{role:"Owner",name:"Workspace Owner",workspaceId:"northstar"}), /Only pending/);
});

test("decision values are constrained", () => {
  const request = G.createAccessRequest({id:"x",requester:"Instructor A",role:"Instructor",permission:"students.manage",workspaceId:"northstar",reason:"Need to fix learner records"});
  assert.throws(() => G.decideAccessRequest(request,"granted",{role:"Owner",name:"Workspace Owner",workspaceId:"northstar"}), /Decision must/);
});
