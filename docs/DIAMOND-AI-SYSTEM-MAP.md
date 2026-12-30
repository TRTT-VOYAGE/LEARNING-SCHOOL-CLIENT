# DIAMOND AI — Visual System Map

> Canonical visual overview of the platform's planning hierarchy, delivery engine, PR lineage and evidence loop. This is a design map, not a claim that every planned product or integration is deployed.

![DIAMOND AI system map](../assets/diamond-ai-system-map.svg)

## 1. Platform and planning hierarchy

```mermaid
flowchart TB
    OWNER["Human Owner / Product Direction"]
    PLATFORM["DIAMOND AI Platform"]
    OWNER --> PLATFORM

    PLATFORM --> EXP["Product & Experience"]
    PLATFORM --> OPS["Governed Operations Engine"]
    PLATFORM --> EVID["GitHub Evidence & Audit"]

    EXP --> LEARN["Learning School"]
    EXP --> SAAS["SaaS Control Plane"]
    EXP --> BIZ["CRM · ERP · EPM"]
    EXP --> AI["AI Assistants & Workflow Automation"]

    OPS --> BATCH["100 Batches · B001–B100"]
    BATCH --> FEATURE["5,000 Feature Slots · 50 per batch"]
    FEATURE --> WP["Up to 100,000 Work-Package Slots · up to 20 per feature"]
    OPS --> TRIGGER["1,000,000 logical trigger IDs
separate namespace; bounded Owner-invoked sessions"]

    EVID --> MOTHER["Permanent Mother PR #53
OPEN · DRAFT · UNMERGED"]
    MOTHER --> CHILD["Independent Child PRs"]
    CHILD --> GRAND["Grandchild PRs"]
    CHILD --> BRIDGE["Bridge: PR ↔ Mother evidence"]
    GRAND --> BRIDGE
```

## 2. One bounded execution cycle

```mermaid
flowchart LR
    A["Read & reconcile"] --> B["Discover real work"]
    B --> C["Prioritize & decompose"]
    C --> D["Build one coherent change"]
    D --> E["Test exact head"]
    E --> F["Review & verify gates"]
    F --> G{"Merge eligible?"}
    G -->|Yes, delegated and permitted| H["Merge"]
    G -->|No| I["Repair / block / hand off"]
    H --> J["Read back"]
    I --> J
    J --> K["Append evidence to Mother #53"]
    K --> A
```

## 3. Five-step PR Staircase

The canonical per-PR progression is the same five-step sequence defined in [Bridge–Staircase Governance](BRIDGE-STAIRCASE-GOVERNANCE.md) and the [PR Merge Authority & Evidence Ledger](PR-MERGE-AUTHORITY-AND-EVIDENCE-LEDGER.md):

1. **PR OPEN** — record the stable work ID, bounded scope, Parent/dependency links, branch, base and exact head SHA.
2. **REVIEW** — inspect the complete diff, correctness, security, privacy, provenance and licensing; record findings against the reviewed SHA and satisfy required independent human reviews.
3. **TEST** — run required CI and relevant tests against the exact current head SHA.
4. **ELIGIBLE FOR DELEGATED MERGE** — only after Steps 1–3 pass in order and all required reviews, checks, protections, permissions, dependencies and safety gates are satisfied.
5. **DELEGATED MERGE → READ-BACK** — merge only an eligible non-Mother PR under the standing Owner delegation, then verify the merge commit and target-branch files and append evidence to Mother #53.

A green check, open PR or mergeable flag alone never establishes eligibility. Mother #53 remains OPEN / DRAFT / UNMERGED and is never merged by DIAMOND KING.

## 4. Compounding PR growth

Candidate wave envelope: **1 → 2 → 4 → 16 → 36 → 64 → adaptive**.

These are ceilings for planning, not quotas. A wave grows only when distinct useful tasks, CI throughput, review capacity, dependency state and safety gates support it. No empty, duplicate or count-only PRs.

## 5. Truth boundaries

- The batch, feature, work-package and trigger figures are planning capacities, not completed-work counts.
- A built Pages artifact is not a deployed public website.
- Mother PR #53 is a permanent evidence ledger and must remain OPEN / DRAFT / UNMERGED.
- This repository map does not authorize writes to other repositories.
- Human ownership and required GitHub protections remain in force.

## Source and change history

- Mermaid source: this Markdown file.
- Rendered vector visual: [`assets/diamond-ai-system-map.svg`](../assets/diamond-ai-system-map.svg).
- Changes to this map are reviewed and preserved through Git commits and pull requests.
