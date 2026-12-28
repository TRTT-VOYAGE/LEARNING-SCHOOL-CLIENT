# API and Existing System Notes

## Client-stated architecture
- Existing website: WordPress.
- Existing data: client-owned database and question bank.
- Expected app connection: API.
- Admin requirement: website and app should use the same Admin Panel.

## Not yet supplied / not verified
- WordPress REST API availability and enabled routes.
- API base URL, endpoint catalogue and versioning.
- Authentication method, roles and permissions.
- Database schema and ownership boundaries.
- Question-bank format, media handling and exam/result data contracts.
- Rate limits, caching, pagination and error conventions.
- Staging environment and test accounts.

## Integration safety
- Do not commit credentials, tokens, passwords, database dumps or real student records.
- Do not guess endpoint paths or authentication details.
- Do not connect to production until the client supplies approved documentation and the Owner authorizes the integration.
- Prefer a staging environment and least-privilege credentials when the integration phase begins.

## Next technical discovery
Request sanitized API documentation and a test/staging base URL from the client. Confirm whether the existing WordPress installation exposes the required data through supported APIs before selecting an app architecture.


## Current demo boundary (28 December 2026)

- The browser demo uses a localStorage-backed data adapter only.
- Student and Admin screens share that local demo dataset in one browser profile.
- Login controls are presentation-only; no real authentication or authorization is implemented.
- The future WordPress adapter must be based on sanitized, client-approved API documentation and a staging environment. No route or authentication contract is assumed.
- Never expose the answer key to an untrusted client in a production exam. Server-side scoring and authorization are required.
