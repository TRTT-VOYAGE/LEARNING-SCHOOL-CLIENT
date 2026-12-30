# DIAMOND AI — GitHub Pages 30-Day Build Roadmap

> **Scope:** this repository only. This is a rolling 30-day build plan, not a claim that the public site is deployed or production-ready.
> **Current site:** Learning School static browser prototype plus the workspace-governance page.
> **Build command:** `python scripts/build_site.py`.
> **Operating engine:** [Compounding Execution Engine](./DIAMOND-AI-COMPOUNDING-EXECUTION-ENGINE.md).

## 1. Verified starting point

The default branch already has a GitHub Actions workflow named **Build and Validate Static Site**. It checks JavaScript syntax, runs the workflow-engine test, runs the Python site builder and uploads `dist/` as a short-lived artifact.

The builder currently assembles:
- `dist/index.html`;
- `dist/workspace-governance.html`;
- `dist/assets/`.

This is a validated static build artifact. It is **not** by itself a GitHub Pages deployment. The repository's Pages configuration and successful Pages deployment status could not be verified from the available GitHub connection during this pass. This PR therefore adds a Pages-compatible artifact and `.nojekyll`, but does not silently enable or publish a production deployment.

## 2. Thirty-day delivery sequence

| Window | Build focus | Example deliverables | Exit evidence |
|---|---|---|---|
| Days 1–3 | Stabilize foundation | Reproducible build, asset validation, Pages artifact, build notes | CI passes on exact head; artifact contains expected files |
| Days 4–7 | Information architecture | Home/navigation, clear product status, Learning School and governance entry points | Link/HTML checks; mobile layout review |
| Days 8–12 | Student experience | Home, question bank, practice/exam, results and progress flows | Unit/regression tests; keyboard and responsive checks |
| Days 13–17 | Admin experience | Content authoring, taxonomy, package and report demo flows | Workflow tests; demo-data boundaries verified |
| Days 18–21 | Workflow Studio | Safe local simulation, accessible states, clear no-side-effect labels | Tests prove simulation only; no external actions |
| Days 22–25 | Quality and resilience | Accessibility review, low-bandwidth behavior, broken-link/asset checks, performance baseline | Recorded measurements and defect list; no invented scores |
| Days 26–28 | Release candidate | Cross-browser/device pass, security/privacy copy review, docs and recovery | Release checklist complete; unresolved risks visible |
| Days 29–30 | Pages readiness decision | Confirm Pages source, artifact/deployment workflow, URL, rollback and Owner go-live decision | Pages deployment evidence or a documented blocker |

The calendar is a planning window. If a feature or gate is not ready, move it forward with a recorded reason rather than declaring it done to meet a date.

## 3. Build and deployment boundary

### Pull-request build

For every PR targeting `main`:
1. Install the pinned Node/Python toolchains.
2. Check application JavaScript syntax.
3. Run automated workflow and workspace-governance tests.
4. Run `scripts/build_site.py`.
5. Upload the ordinary CI artifact and the GitHub Pages-compatible artifact.
6. Inspect the artifact contents and exact workflow head SHA.

### Pages deployment

A separate deployment step must not be inferred from artifact creation. Before enabling automatic deployment:
- confirm Pages is enabled and its source is GitHub Actions;
- verify the expected repository Pages URL and custom-domain/DNS configuration, if any;
- inspect the deployment permissions and environment protection;
- confirm the built artifact contains only intended public files;
- confirm the Owner's deployment authorization and rollback path;
- then add a dedicated deploy job with the minimum `pages: write` and `id-token: write` permissions and a protected `github-pages` environment.

Do not put secrets, private student data, credentials, internal logs or non-public planning material into `dist/`. The current browser app is a fictional-data demo and does not provide production authentication or backend persistence.

## 4. Static build contract

The build output is deterministic and dependency-free at runtime:
- `index.html` is the root page;
- `workspace-governance.html` is the secondary public page;
- `assets/` contains the referenced styles and scripts;
- `.nojekyll` prevents Pages/Jekyll from unexpectedly filtering static paths.

The workflow should fail if required files or tests fail. A Pages deployment is considered complete only after GitHub reports a successful deployment and the deployed URL is read back and checked.

## 5. Work-package decomposition

The 30-day plan is not a 30-PR quota. Decompose a roadmap item into separate PRs only when the pieces have distinct outcomes and acceptance criteria. Each package follows the Bridge, five-step Staircase, Road, Spider Web and Loop rules in the Compounding Execution Engine and the controlling `docs/BRIDGE-STAIRCASE-GOVERNANCE.md` document.

The wave schedule `1 → 2 → 4 → 16 → 36 → 64 → adaptive` is a maximum candidate envelope. Use smaller waves when the existing open-PR queue, review capacity, CI duration, dependency graph or risk requires it.

## 6. Completion definition

The Pages build phase can be called **DEPLOYED / VERIFIED** only when:
- the intended source commit is on the default branch;
- the Pages deployment workflow completed successfully;
- GitHub reports the deployment URL/environment;
- the deployed URL responds with the expected version;
- critical routes and assets load;
- no secret or private data was published;
- the deployment commit and read-back evidence are recorded in Mother #53.

Until then, report the precise state as **BUILD ARTIFACT READY**, **DEPLOYMENT PENDING**, **BLOCKED** or **NOT VERIFIED**.
