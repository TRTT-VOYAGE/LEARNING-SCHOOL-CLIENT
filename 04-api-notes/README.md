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
