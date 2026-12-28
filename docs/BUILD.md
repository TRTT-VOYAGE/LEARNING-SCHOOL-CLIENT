# Learning School Static Build

The repository now contains a browser-functional Student App and SaaS Boss Admin demo. The site remains static and dependency-free at runtime.

## Local validation

Requires Node.js 22+ and Python 3.12+.

    node --check assets/app.js
    python scripts/build_site.py

The Python builder validates the HTML shell, required assets, responsive metadata and duplicate IDs, then copies index.html plus assets/ into dist/.

## Continuous integration

GitHub Actions checks all browser JavaScript syntax with Node.js 22, runs the workflow-engine unit tests, runs the Python build, and uploads dist/ as a short-lived artifact. This is validation and packaging, not an automatic production deployment.

## Demo data and persistence

The browser app stores fictional demo records in localStorage. Admin changes appear in the Student App in the same browser profile. Clearing/resetting localStorage resets the demo. This does not provide multi-device sync, secure login, server-side scoring or production persistence.

## Production boundary

No WordPress API, database, payment gateway, authentication provider or production service is connected. See LIVE-ARCHITECTURE.md for the future adapter seam and required approvals.
