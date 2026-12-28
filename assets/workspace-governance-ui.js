(function () {
"use strict";
const G=window.WorkspaceGovernance,KEY="learning-school-governance-v1";
const workspaces=[{id:"northstar",name:"Northstar Learning",members:18},{id:"meridian",name:"Meridian Academy",members:12}];
const seed={
 northstar:{requests:[
 {id:"ns1",requester:"Instructor A",role:"Instructor",permission:"students.manage",workspaceId:"northstar",reason:"Needs to correct learner enrolment records during the intake period.",status:"pending",createdAt:"2026-12-28T09:30:00Z"},
 {id:"ns2",requester:"Finance A",role:"Finance",permission:"audit.read",workspaceId:"northstar",reason:"Needs read-only access to the monthly finance decision history.",status:"pending",createdAt:"2026-12-28T10:15:00Z"}],
 audit:[{actor:"Workspace Owner",action:"Workspace policy reviewed",detail:"Default role matrix viewed",at:"2026-12-28T08:30:00Z"},{actor:"Admin A",action:"Member role changed",detail:"Student B assigned Student role",at:"2026-12-28T08:45:00Z"}]},
 meridian:{requests:[{id:"me1",requester:"Support A",role:"Support",permission:"support.manage",workspaceId:"meridian",reason:"Needs to triage unresolved learner support tickets for this workspace.",status:"pending",createdAt:"2026-12-28T11:00:00Z"}],
 audit:[{actor:"Workspace Owner",action:"Workspace created",detail:"Meridian Academy demo workspace initialized",at:"2026-12-28T07:00:00Z"}]}
};
let state=load(),workspace="northstar",view="overview";
const $=id=>document.getElementById(id);
function load(){try{const x=JSON.parse(localStorage.getItem(KEY));if(x&&x.northstar&&x.meridian)return x;}catch(e){}return JSON.parse(JSON.stringify(seed));}
function save(){localStorage.setItem(KEY,JSON.stringify(state));}
function esc(s){return String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
function actor(){const role=$("actor-role").value;return {role,name:role==="Owner"?"Workspace Owner":role+" A",workspaceId:workspace,decidedAt:new Date().toISOString()};}
function current(){return state[workspace];}
function time(s){return new Date(s).toLocaleString("en-GB",{day:"2-digit",month:"short",hour:"2-digit",minute:"2-digit"});}
function log(action,detail){current().audit.unshift({actor:actor().name,action,detail,at:new Date().toISOString()});save();}
function toast(s){const el=$("toast");el.textContent=s;el.classList.remove("hidden");setTimeout(()=>el.classList.add("hidden"),2200);}
function canReview(r){return G.canAccess({role:actor().role,permission:"governance.manage",activeWorkspaceId:workspace,resourceWorkspaceId:r.workspaceId})&&actor().name!==r.requester;}
function card(r){const allowed=r.status==="pending"&&canReview(r);return '<article class="request"><strong>'+esc(r.requester)+' · '+esc(r.permission)+'</strong><p>'+esc(r.role)+' · '+time(r.createdAt)+' · <b class="status '+esc(r.status)+'">'+esc(r.status.toUpperCase())+'</b></p><p>'+esc(r.reason)+'</p>'+(r.status==="pending"?'<button data-decision="approved" data-id="'+esc(r.id)+'" '+(allowed?"":"disabled")+'>Approve</button> <button data-decision="rejected" data-id="'+esc(r.id)+'" '+(allowed?"":"disabled")+'>Reject</button>':'<small>Decision by '+esc(r.decidedBy||"—")+'</small>')+'</article>';}
function auditHtml(items){return items.map(x=>'<article class="audit"><b>'+esc(x.action)+'</b><p>'+esc(x.detail)+' · '+esc(x.actor)+'</p><small>'+time(x.at)+'</small></article>').join("")||"<p>No audit events.</p>";}
function render(){
 const w=workspaces.find(x=>x.id===workspace),req=current().requests,pending=req.filter(x=>x.status==="pending");
 $("member-count").textContent=w.members;$("pending-count").textContent=pending.length;$("decision-count").textContent=current().audit.length+req.length-pending.length;
 $("queue-count").textContent=pending.length+" PENDING";
 $("posture-list").innerHTML=G.ROLES.map(role=>'<article class="posture"><b>'+role+'</b><span>'+G.ROLE_PERMISSIONS[role].length+' of '+G.PERMISSIONS.length+' permissions</span></article>').join("");
 $("matrix-head").innerHTML="<tr><th>Role</th>"+G.PERMISSIONS.map(p=>"<th>"+esc(p)+"</th>").join("")+"</tr>";
 $("matrix-body").innerHTML=G.ROLES.map(role=>"<tr><td>"+role+"</td>"+G.PERMISSIONS.map(p=>"<td>"+(G.ROLE_PERMISSIONS[role].includes(p)?"✓":"—")+"</td>").join("")+"</tr>").join("");
 $("request-list").innerHTML=req.map(card).join("")||"<p>No requests.</p>";
 $("overview-requests").innerHTML=pending.slice(0,2).map(card).join("")||"<p>No pending requests.</p>";
 $("recent-audit").innerHTML=auditHtml(current().audit.slice(0,4));$("audit-list").innerHTML=auditHtml(current().audit);
}
function show(next){
 view=next;document.querySelectorAll("[data-panel]").forEach(x=>x.classList.toggle("hidden",x.dataset.panel!==next));
 document.querySelectorAll("[data-view]").forEach(x=>x.setAttribute("aria-current",x.dataset.view===next?"page":"false"));
 const names={overview:["Workspace overview","Review membership, access posture and pending decisions."],roles:["Role & permission matrix","Least-privilege defaults for each workspace role."],requests:["Access request queue","Submit, review and decide scoped access requests."],audit:["Audit trail","Inspect local sample governance activity."]};
 $("view-title").textContent=names[next][0];$("view-description").textContent=names[next][1];render();
}
document.querySelectorAll("[data-view]").forEach(x=>x.addEventListener("click",()=>show(x.dataset.view)));
document.querySelectorAll("[data-view-link]").forEach(x=>x.addEventListener("click",()=>show(x.dataset.viewLink)));
$("workspace-select").addEventListener("change",e=>{workspace=e.target.value;render();toast("Workspace changed");});
$("actor-role").addEventListener("change",render);
$("request-form").addEventListener("submit",e=>{
 e.preventDefault();
 try{const r=G.createAccessRequest({id:"r"+Date.now(),requester:$("requester").value.trim(),role:$("request-role").value,permission:$("request-permission").value,workspaceId:workspace,reason:$("request-reason").value,createdAt:new Date().toISOString()});
 current().requests.unshift(r);log("Access request submitted",r.requester+" requested "+r.permission);e.target.reset();$("requester").value="Instructor B";render();toast("Request added");}catch(err){toast(err.message);}
});
document.addEventListener("click",e=>{
 const b=e.target.closest("[data-decision]");if(!b)return;
 try{const r=current().requests.find(x=>x.id===b.dataset.id),next=G.decideAccessRequest(r,b.dataset.decision,actor());
 current().requests=current().requests.map(x=>x.id===next.id?next:x);log("Access request "+next.status,next.requester+" · "+next.permission);render();toast("Request "+next.status);}catch(err){toast(err.message);}
});
$("reset-demo").addEventListener("click",()=>{state=JSON.parse(JSON.stringify(seed));save();render();toast("Demo data reset");});
render();
})();