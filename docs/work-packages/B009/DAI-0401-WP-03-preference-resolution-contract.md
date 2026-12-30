🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-03 — Locale Preference Resolution & Override Contract

> **Status:** Proposal for Owner/product/security review; documentation-only.
> **Parent:** B009 / DAI-0401 / WP-01 — Locale & Regional Preference Contract.
> **Related child:** WP-02 — Locale Catalogue & Resource Lifecycle Contract.
> **Permanent parent ledger:** Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).

## 1. Bounded outcome

Specify deterministic resolution of platform, tenant and user presentation preferences, including ownership, permitted overrides, conflict handling, fallback, stale updates and explainable resolution results.

WP-01 establishes the preference vocabulary. WP-02 specifies the locale catalogue lifecycle. This WP defines how a requested setting is resolved for a given authenticated context. It does not implement a preference database, API, UI or runtime resolver.

## 2. Scope and non-goals

Included: setting ownership, precedence, tenant policy constraints, per-setting override eligibility, missing/invalid value handling, conflict and concurrency semantics, effective-value explanation, and synthetic acceptance scenarios.

Excluded: production storage/API/UI, identity or authorization implementation, translation content, time-zone conversion algorithms, notification delivery, tax/accounting rules, inferred location/nationality, and any unapproved tenant policy.

## 3. Resolution context

A future resolver must receive trusted context from the server-side identity and tenant boundary:
- authenticated principal identifier;
- verified tenant/organization membership where applicable;
- platform policy version;
- tenant preference/policy version where applicable;
- user preference version where applicable;
- requested setting key and supported-value catalogue version.

Client-supplied tenant identifiers, role claims, preference scope or policy version are not authoritative. Missing or untrusted context must fail closed for protected tenant settings and must not leak another tenant's values.

## 4. Ownership and precedence model

Each setting must declare exactly one owner model before implementation:
- **Platform-managed:** platform default and platform policy only; lower scopes cannot override.
- **Tenant-managed:** platform default is the fallback; tenant policy is authoritative; user override is allowed only when explicitly enabled for that setting.
- **User-managed:** platform default is the fallback; a valid user preference may override it, subject to tenant restrictions explicitly defined for that setting.
- **Fixed/domain-owned:** resolved by the owning domain contract, not by general presentation preference.

Precedence is not one global rule applied blindly to every field. The setting contract must state its owner model and allowed overrides. For a setting that permits user override, the resolution order is: valid user value → applicable tenant value → platform default → explicit safe fallback. For a tenant-locked setting: applicable tenant value → platform default → explicit safe fallback. Platform-managed and domain-owned values cannot be overridden by lower scopes.

The resolver must return the winning source and policy version without exposing unrelated tenant or user data.

## 5. Validity, fallback and conflict behavior

- Validate values against the active versioned allowlist/catalogue before resolution.
- Unsupported or malformed saved values are not silently rewritten; return a safe effective fallback and a non-sensitive diagnostic.
- Missing values follow the setting's declared fallback chain; no implicit device locale, IP geolocation or country inference.
- A fallback chain must be finite, deterministic and cycle-free.
- If tenant policy changes and invalidates a prior user value, the effective value follows the new policy while the saved user choice remains intact unless a separately approved migration changes it.
- Domain-owned values (e.g. currency used for settlement, accounting date, tax jurisdiction) are never inferred from display locale.
- Conflicting policy versions or incomplete trusted context produce a defined error/fallback result, not an arbitrary last-write-wins decision.

## 6. Update and concurrency contract

Preference writes must:
- declare the setting key and authorized scope;
- validate authorization and ownership server-side;
- include an expected version/ETag or equivalent concurrency token;
- apply atomically to the declared scope;
- reject or explicitly reconcile stale writes;
- preserve actor, scope, timestamp and version provenance where audit policy requires it.

A user update must not overwrite tenant policy. A tenant administrator update must not silently overwrite an individual user's stored preference. The effective value may change when policy changes, but stored intent and policy state remain separately traceable.

## 7. Explainability and observability

A resolution result should expose, to an authorized caller:
- effective value;
- source scope (platform, tenant, user, or domain);
- policy/catalogue version identifiers;
- whether a fallback was used;
- a stable non-sensitive reason code for invalid, missing, overridden or stale values.

It must not expose another user's preference, internal tenant policy details to unauthorized callers, or sensitive inferences. Logs must avoid recording unnecessary raw preference values.

## 8. Acceptance criteria

- [ ] Every setting declares its owner model and permitted override scopes.
- [ ] Resolution is deterministic for the same trusted context and policy versions.
- [ ] User override is honored only where explicitly permitted.
- [ ] Tenant-locked and platform-managed values cannot be overridden by clients.
- [ ] Invalid, missing and deprecated values produce documented safe outcomes.
- [ ] Fallback chains are explicit, finite and cycle-free.
- [ ] Stored user intent is not silently rewritten when policy changes.
- [ ] Writes use authorization, atomicity and concurrency protection.
- [ ] Resolution results identify source and fallback state without leaking protected data.
- [ ] No device/IP location inference or domain financial/legal behavior is introduced.

## 9. Dependencies and implementation gates

Depends on WP-01 vocabulary, B001 identity, B002 tenant context, B003 authorization, B008 audit/activity, and WP-02 catalogue version/validity metadata. Before runtime implementation, require Owner/product approval of each setting's owner model, override matrix, safe fallback, privacy review, API/schema design, concurrency approach and synthetic test plan.

## 10. Provenance and boundary

Original AI-assisted documentation. No third-party code/text/assets, personal data, secrets or production configuration are included. Documentation-only proposal; no runtime resolver, data store, API, UI, migration or deployment is implemented.

🔥🦅👑💎🤖🦅🔥