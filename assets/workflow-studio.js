(()=> {
'use strict';
const Engine=window.LearningSchoolWorkflowEngine;
if(!Engine)return;
const KEY='learning-school-ops-v1';
const seed=[
{name:'নতুন শিক্ষার্থী onboarding',trigger:'student.enrolled',condition:'package_missing',threshold:0,action:'create_task',active:true},
{name:'কম নম্বরে mentor follow-up',trigger:'exam.completed',condition:'score_below',threshold:50,action:'create_followup',active:true},
{name:'বড় payment review',trigger:'payment.recorded',condition:'amount_at_least',threshold:500,action:'flag_review',active:false}
];
const $=s=>document.querySelector(s);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
function load(){try{const x=JSON.parse(localStorage.getItem(KEY));if(x&&Array.isArray(x.workflows)&&Array.isArray(x.runs))return x}catch{}return {workflows:seed.map((w,i)=>Engine.createWorkflow({...w,id:'wf-seed-'+(i+1)})),runs:[]}}
let state=load();
function save(){localStorage.setItem(KEY,JSON.stringify(state))}
function optionList(items,selected){return items.map(x=>'<option value="'+esc(x[0])+'" '+(x[0]===selected?'selected':'')+'>'+esc(x[1])+'</option>').join('')}
const triggerLabels=[['student.enrolled','নতুন শিক্ষার্থী যুক্ত'],['exam.completed','পরীক্ষা শেষ'],['payment.recorded','Payment recorded (নমুনা)'],['support.ticket.created','Support ticket তৈরি'],['content.review.requested','Content review চাওয়া']];
const conditionLabels=[['always','সবসময়'],['score_below','নম্বর নির্দিষ্ট মানের নিচে'],['package_missing','Package নেই'],['amount_at_least','Amount নির্দিষ্ট মান বা বেশি'],['priority_is','নির্বাচিত priority-এর সাথে মেলে']];
const priorityLabels=[['low','Low · নিম্ন'],['normal','Normal · মাঝারি'],['high','High · উচ্চ']];
const actionLabels=[['create_task','Internal task তৈরি'],['notify_student','In-app notification তৈরি'],['assign_owner','দায়িত্বপ্রাপ্ত ব্যক্তি নির্ধারণ'],['flag_review','Review flag'],['create_followup','Follow-up record তৈরি']];
function render(){
const root=$('#workflow-studio');if(!root)return;
const active=state.workflows.filter(w=>w.active).length,matched=state.runs.filter(r=>r.matched).length;
root.innerHTML=`
<div class="ops-intro"><div><span class="ops-kicker">BUSINESS OPERATING SYSTEM · AUTOMATION</span><h2>Workflow & Automation Studio</h2><p>ঘটনা → শর্ত → কাজ। ছোট ছোট অপারেশনকে দৃশ্যমান, পরীক্ষাযোগ্য workflow-এ সাজান।</p></div><span class="ops-stamp">LOCAL DEMO</span></div>
<div class="ops-metrics"><div class="ops-metric"><b>${state.workflows.length}</b><span>মোট workflow</span></div><div class="ops-metric"><b>${active}</b><span>সক্রিয় নিয়ম</span></div><div class="ops-metric"><b>${state.runs.length}</b><span>পরীক্ষামূলক run</span></div><div class="ops-metric"><b>${matched}</b><span>শর্ত মিলে গেছে</span></div></div>
<div class="ops-grid">
<section class="ops-panel"><div class="ops-panel-head"><div><span class="ops-kicker">DESIGN A RULE</span><h3>নতুন workflow তৈরি</h3></div><span class="ops-step">01</span></div>
<form id="ops-create-form" class="ops-form">
<label>Workflow নাম<input name="name" required minlength="3" maxlength="80" placeholder="যেমন: পরীক্ষায় কম নম্বর পেলে follow-up"></label>
<label>কখন চালু হবে (Trigger)<select name="trigger">${optionList(triggerLabels,'exam.completed')}</select></label>
<label>কোন শর্তে (Condition)<select name="condition">${optionList(conditionLabels,'score_below')}</select></label>
<label>Priority level (priority condition-এর জন্য)<select name="priority">${optionList(priorityLabels,'high')}</select></label>
<label>শর্তের মান <input name="threshold" type="number" min="0" max="100000000" value="50"></label>
<label>কী কাজ করবে (Action)<select name="action">${optionList(actionLabels,'create_followup')}</select></label>
<button class="btn" type="submit">Workflow সংরক্ষণ করুন</button>
<p class="ops-help">নতুন workflow প্রথমে inactive থাকবে। পরীক্ষা করে তারপর activate করুন।</p>
</form></section>
<section class="ops-panel"><div class="ops-panel-head"><div><span class="ops-kicker">SAFE TEST RUN</span><h3>একটি ঘটনা দিয়ে পরীক্ষা</h3></div><span class="ops-step">02</span></div>
<form id="ops-test-form" class="ops-form">
<label>Sample event<select name="event">${optionList(triggerLabels,'exam.completed')}</select></label>
<label>Event priority<select name="priority">${optionList(priorityLabels,'high')}</select></label>
<div class="ops-event-preview"><b>নমুনা payload</b><span>Student: Demo Student · Score: 42 · Amount: ৳750 · Priority: selected above</span></div>
<button class="btn dark" type="submit">সব সক্রিয় workflow পরীক্ষা করুন</button>
<p class="ops-help">এটি শুধু local simulation। কোনো email, payment, SMS বা external API call হয় না।</p>
</form><div id="ops-last-run" class="ops-last-run"></div></section>
</div>
<section class="ops-panel"><div class="ops-panel-head"><div><span class="ops-kicker">RULE LIBRARY</span><h3>Workflow তালিকা</h3></div><span class="ops-step">03</span></div>
<div class="ops-workflows">${state.workflows.map(w=>'<article class="ops-rule"><div class="ops-rule-main"><div class="ops-rule-title"><b>'+esc(w.name)+'</b><span class="ops-status '+(w.active?'is-on':'')+'">'+(w.active?'ACTIVE':'PAUSED')+'</span></div><p><strong>'+esc(Engine.LABELS[w.trigger])+'</strong> <span>→</span> '+esc(Engine.LABELS[w.action])+'</p><small>শর্ত: '+esc(w.condition)+(w.condition==='priority_is'?' · priority: '+esc(w.priority||'high'):' · মান: '+esc(w.threshold))+'</small></div><div class="ops-rule-actions"><button class="btn secondary small" data-ops-toggle="'+esc(w.id)+'">'+(w.active?'Pause':'Activate')+'</button><button class="btn ghost small" data-ops-delete="'+esc(w.id)+'">Delete</button></div></article>').join('')||'<div class="empty">এখনো workflow নেই। উপরের form থেকে তৈরি করুন।</div>'}</div>
</section>
<section class="ops-panel"><div class="ops-panel-head"><div><span class="ops-kicker">AUDIT TRAIL</span><h3>Automation run history</h3></div><button class="btn ghost small" id="ops-clear-runs">History clear</button></div>
<div class="ops-runs">${state.runs.slice().reverse().slice(0,20).map(r=>'<article class="ops-run"><span class="ops-run-dot '+(r.matched?'matched':'')+'"></span><div><b>'+esc(r.workflowName||'No workflow matched')+'</b><p>'+esc(r.eventType)+' · '+(r.matched?'Condition matched':'No match')+'</p><small>'+esc(new Date(r.timestamp).toLocaleString())+' · '+esc(r.reason)+'</small></div></article>').join('')||'<div class="empty">পরীক্ষামূলক run হলে এখানে audit trail দেখা যাবে।</div>'}</div>
</section>
<div class="notice"><b>Demo data, not real user data</b> · Original design by TRTT VOYAGE · Workflow data stays in this browser only. Live triggers, queues, notifications and integrations are not connected.</div>`;
}
function run(eventType,priority){
const event=Engine.sampleEvent(eventType,priority),runs=state.workflows.map(w=>Engine.runWorkflow(w,event));
if(!runs.length)runs.push({matched:false,reason:'No workflows configured',eventType,timestamp:new Date().toISOString(),actions:[]});
state.runs.push(...runs);state.runs=state.runs.slice(-100);save();render();
const matched=runs.filter(r=>r.matched).length;
const last=$('#ops-last-run');if(last)last.innerHTML='<div class="ops-run-result"><b>'+matched+'টি workflow শর্ত পূরণ করেছে</b><span>'+runs.length+'টি নিয়ম পরীক্ষা · সব action simulated</span></div>';
}
document.addEventListener('submit',e=>{
if(e.target.id==='ops-create-form'){
e.preventDefault();const f=new FormData(e.target);
try{const w=Engine.createWorkflow({id:'wf-'+Date.now().toString(36),name:f.get('name'),trigger:f.get('trigger'),condition:f.get('condition'),threshold:Number(f.get('threshold')),priority:f.get('priority'),action:f.get('action'),active:false});state.workflows.push(w);save();render()}catch(err){alert(err.message)}
}
if(e.target.id==='ops-test-form'){e.preventDefault();const f=new FormData(e.target);run(f.get('event'),f.get('priority'))}
});
document.addEventListener('click',e=>{
const toggle=e.target.closest('[data-ops-toggle]');if(toggle){const w=state.workflows.find(x=>x.id===toggle.dataset.opsToggle);if(w){w.active=!w.active;save();render()}return}
const del=e.target.closest('[data-ops-delete]');if(del){state.workflows=state.workflows.filter(x=>x.id!==del.dataset.opsDelete);save();render();return}
if(e.target.id==='ops-clear-runs'){state.runs=[];save();render()}
});
document.addEventListener('click',e=>{if(e.target.closest('[data-admin-tab="ops"]'))render()});
window.addEventListener('storage',e=>{if(e.key===KEY){state=load();render()}});
render();
})();
