# DIAMOND AI — Visual System Map

> Canonical visual overview of the platform's product layers, Task authority, communication graph, PR lineage, delivery gates and evidence loop. This is a design map, not a claim that every planned product, integration or automation is deployed.

![DIAMOND AI system map](../assets/diamond-ai-system-map.svg)

## 1. Platform and authority hierarchy

```mermaid
flowchart TB
    OWNER["Human Owner / Product Direction"]
    PLATFORM["DIAMOND AI Platform"]
    OWNER --> PLATFORM

    PLATFORM --> EXP["Product & Experience"]
    PLATFORM --> LOOP["LOOP — sole Task authority"]
    PLATFORM --> WEB["Spider Web — connections & communication"]
    PLATFORM --> EVID["GitHub Evidence & Audit"]

    EXP --> LEARN["Learning School"]
    EXP --> SAAS["SaaS Control Plane"]
    EXP --> BIZ["CRM · ERP · EPM"]
    EXP --> AI["AI Assistants & Workflow Automation"]

    PALACE["Task Palace / Task Registry"]
    PALACE <--> LOOP
    LOOP --> INTAKE["Intake · validate · prioritize · select · assign"]
    LOOP --> EXEC["Track · test · evaluate · repair / retest"]
    WEB --> ROUTE["Verified graph and configured communication routes"]
    ROUTE -. "status / evidence only" .-> LOOP

    LOOP --> WORK["Selected Task / bounded work package"]
    WORK --> CHILD["Independent Child PRs"]
    MOTHER["Permanent Mother PR #53 — OPEN / DRAFT / UNMERGED"]
    CHILD --> GRAND["Grandchild PRs"]
    CHILD --> BRIDGE["Bridge — lineage + reciprocal evidence return"]
    GRAND --> BRIDGE
    BRIDGE --> MOTHER
    CHILD --> STAIR["Five-step PR Staircase"]
    GRAND --> STAIR
    STAIR --> EVID
    EVID -. "exact-head evidence return" .-> LOOP
```

### Responsibility boundaries

- **Task Palace / Task Registry:** the central registry of supplied work items. It is owned and governed by LOOP; it is not a second task authority.
- **LOOP:** the only control point for Task intake, validation, prioritization, selection, assignment, progress, testing, evaluation, repair/retest and completion decisions. Workers do not self-assign.
- **Spider Web:** maintains verified relationships among workers, components, work packages, PRs, checks and evidence. It carries messages/events only through configured, authenticated and tested routes. It never selects, ranks, prioritizes or assigns Tasks.
- **Bridge:** records the Parent → Child → Grandchild work lineage and the reciprocal PR ↔ Mother #53 evidence-return path. Links alone do not prove runtime integration or automatic communication.
- **Staircase:** controls each PR's ordered review, test, eligibility, merge and read-back progression.

## 2. One finite Owner-invoked LOOP cycle

```mermaid
flowchart TB
    A["1. READ & RECONCILE"] --> B["2. VALIDATE supplied Tasks"]
    B --> C["3. SELECT & PRIORITIZE inside LOOP"]
    C --> D["4. ASSIGN by capability, availability & permission"]
    D --> E["5. EXECUTE & REPORT bounded work"]
    E --> F["6. TEST & EVALUATE exact-head evidence"]
    F --> G["7. MERGE GATE & RECORD"]
    G --> H["8. RESELECT later or WAIT"]
    H -->|"next Owner-invoked cycle"| A
    H -->|"no valid Task"| I["WAITING_FOR_OWNER_TASKS — stop dispatch"]
```

Spider Web may carry status and evidence between workers/components and LOOP only through configured, authenticated and tested routes. The graph itself is not a messaging service. Each Owner signal starts one finite cycle; no background or infinite execution is implied.

## 3. Five-step PR Staircase

Every ordinary Child/Grandchild PR follows the same ordered gates:

1. **PR OPEN** — record stable work ID, bounded scope, Parent/dependency links, branch, base and exact head SHA.
2. **REVIEW** — inspect the complete diff, correctness, security, privacy, dependency, provenance and licence; record findings against the reviewed SHA.
3. **TEST** — run required CI and relevant tests against the exact current head SHA.
4. **ELIGIBLE FOR DELEGATED MERGE** — only after Steps 1–3 pass in order and all required reviews, checks, permissions and safety gates are satisfied.
5. **DELEGATED MERGE → READ-BACK** — merge only an eligible non-Mother PR under the standing Owner delegation, then verify the merge commit and target-branch contents.

A green check, open PR or mergeable flag alone never establishes eligibility. Never self-approve or bypass a required control. Mother #53 remains OPEN / DRAFT / UNMERGED and is never merged.

## 4. Compounding work and bounded batches

- Compounding target: **1 → 2 → 4 → 8 → ...**, only when completed work reveals genuinely distinct follow-up work packages.
- One Owner-invoked batch may contain **up to 15 independent work packages**. This is a ceiling, not a quota.
- Stop creating descendants when the verified actionable backlog is exhausted. Do not invent, duplicate, split or open count-only PRs.
- Every work package needs its own stable Batch ID, Feature ID and Work-package ID, outcome, acceptance criteria, dependencies, bounded diff and test plan.

- Display identity consistently: `Batch ID: B010` (batch code only); `Slot ID: DAI-0467 (origin Batch: B010)`; `Work Package ID: DAI-0467-WP01`. Slot ID is the existing Feature ID namespace; verify its origin against the batch blueprint.

## 5. Canonical planning capacity — ceilings, not completion claims

- **100 batches** — B001–B100.
- **5,000 feature slots** — 50 per batch.
- **Up to 100,000 work-package slots** — up to 20 per feature.
- **1,000,000 logical trigger IDs** — a separate namespace, not a count of executed triggers or completed work.

These are planning capacities, not completed-work counts or PR quotas. The 15-work-package batch ceiling remains the active bounded execution rule.

## 6. Truth boundaries

- Task selection and evaluation belong to LOOP alone; Spider Web is connection/communication infrastructure only.
- Bridge links and graph edges do not prove Git ancestry, runtime integration or successful message delivery.
- Automatic communication is VERIFIED only after event source, routing, authentication/permissions, recipient mapping, delivery/acknowledgement and failure handling pass an end-to-end test. Otherwise it is DESIGN-ONLY / NOT YET AUTOMATED.
- A built Pages artifact is not a deployed public website.
- Mother PR #53 is a permanent evidence ledger and must remain OPEN / DRAFT / UNMERGED.
- This repository map does not authorize writes to other repositories.
- Human ownership and required GitHub protections remain in force.

## Source and change history

- Operating definitions: [Local Bridge, Spider Web, LOOP, GPU Batch & Compounding Contract](DIAMOND-AI-LOCAL-BRIDGE-SPIDER-LOOP-GPU-CONTRACT.md).
- PR progression: [Bridge–Staircase Governance](BRIDGE-STAIRCASE-GOVERNANCE.md).
- Merge authority: [PR Merge Authority & Evidence Ledger](PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md).
- Mermaid source: this Markdown file.
- Rendered vector visual: [`assets/diamond-ai-system-map.svg`](../assets/diamond-ai-system-map.svg).
- Changes to this map are reviewed and preserved through Git commits and pull requests.


{% include reader-guide.html what="DIAMOND AI platform layer, authority ও evidence flow-এর মানচিত্র।" audience="platform architecture বোঝার জন্য নতুন ও অভিজ্ঞ পাঠক।" next_label="Local Bridge / Spider Web / LOOP Contract" next_url="/DIAMOND-AI-LOCAL-BRIDGE-SPIDER-LOOP-GPU-CONTRACT.html" %}
