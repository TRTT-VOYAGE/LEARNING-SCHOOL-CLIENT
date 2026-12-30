🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-01 — Locale & Regional Preference Contract

> **Status:** Proposal for Owner review; documentation-only.
> **Parent ledger:** Permanent Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).
> **Blueprint:** B009 — Localization & platform configuration (DAI-0401–DAI-0450).
> **Baseline:** B001 identity, B002 tenant context, B003 authorization, B007 notification preferences and B008 audit/activity contracts. Related proposals remain subject to their own review and approval.

## 1. Purpose and bounded outcome

Define a platform-neutral contract for a user's language/locale preference and regional presentation settings, including deterministic resolution, validation, fallback, scope precedence and change traceability.

This work package establishes shared vocabulary and acceptance criteria. It does not implement translation delivery, runtime configuration storage, user-interface controls or regional tax/legal behavior.

## 2. Scope

Included:
- distinction between language, locale, time zone, calendar and regional formatting preferences;
- user, tenant and platform default scopes;
- deterministic resolution and explicit override precedence;
- supported-locale and resource-catalogue metadata expectations;
- locale negotiation, fallback and missing-resource behavior;
- time-zone identifier and daylight-saving transition handling;
- number/date/time formatting and currency display boundaries;
- configuration validation, versioning and change provenance;
- privacy, tenant isolation and testable acceptance criteria.

Excluded:
- production translation files, translated product copy or machine translation;
- message-template localization and delivery rendering already bounded by B007;
- tax, legal, accounting, pricing or currency-conversion rules;
- selecting a translation vendor, external localization platform or runtime library;
- production configuration database, APIs, admin UI, deployment or data migration;
- silently changing a user's saved preference based on IP address or inferred location.

## 3. Core concepts

| Concept | Meaning |
|---|---|
| Language | Human language selection, represented by a supported language tag. |
| Locale | A language plus optional script/region/variant preferences used for language and formatting behavior. |
| Time zone | A named regional time-zone identifier used to interpret local civil time. |
| Calendar | Calendar system preference where explicitly supported. |
| Number/date conventions | Presentation rules for decimal/group separators, date order, week conventions and time display. |
| Currency display | Formatting of an explicitly supplied currency amount; not exchange-rate or accounting policy. |
| Resource catalogue | Versioned set of translation keys and locale-specific message resources. |
| Configuration scope | Platform, tenant or individual user context to which a setting applies. |
| Resolved preference | Effective setting after validation and precedence evaluation, with source and version recorded. |

Language and locale are not interchangeable with time zone. A locale must never be treated as evidence of a user's physical location, nationality or legal jurisdiction.

## 4. Preference data contract

A future implementation should model settings as typed, independently validated values. Candidate fields:

| Field | Requirement |
|---|---|
| language_tag | Validated language identifier from the supported catalogue. |
| locale_tag | Validated locale identifier with canonical representation. |
| time_zone_id | Supported IANA time-zone identifier; do not accept arbitrary abbreviations as canonical zones. |
| calendar_id | Optional supported calendar identifier. |
| numbering_system | Optional supported numbering system, otherwise use locale default. |
| hour_cycle | Optional supported 12/24-hour preference. |
| first_day_of_week | Optional supported weekday preference, subject to product policy. |
| date_time_display | Optional presentation preference; must not alter stored instants. |
| currency_display | Optional display preference only; amount and currency code remain supplied by the owning domain. |
| preference_version | Monotonic or otherwise uniquely identifiable version for concurrency and audit. |
| updated_at | Server-recorded UTC timestamp. |
| updated_by | Stable actor reference established by trusted server context. |

Do not store a guessed country, precise location, IP-derived region or inferred identity attribute as a locale preference. Do not put secrets or arbitrary executable configuration in this contract.

## 5. Scope and precedence

The platform should define defaults and overrides explicitly. Proposed resolution order for user-facing presentation:

1. Valid, explicitly saved user preference for the setting.
2. Valid tenant default where that setting is tenant-governed and user override is permitted.
3. Platform default from the approved supported-locale catalogue.
4. A deterministic documented fallback if the selected resource is unavailable.

This order is a proposal, not approval of which settings tenants may enforce. Each setting must declare whether it is user-overridable, tenant-managed or platform-only. Security, legal, financial and operational configuration must not be smuggled into presentation preferences.

A missing or invalid higher-priority value must fall through only according to a documented rule; it must not be silently rewritten as a new user preference. Resolution output should identify the selected value, source scope, catalogue/config version and any fallback applied.

## 6. Locale catalogue and resource lifecycle

A supported-locale catalogue should define:
- canonical language/locale tags and aliases;
- display names in a stable reference language and, where available, self-names;
- support state (for example proposed, active, deprecated);
- fallback locale and fallback reason;
- supported formatting capabilities and known limitations;
- resource-catalogue version and provenance;
- review owner and release compatibility.

Translation resources should use stable keys rather than positional identifiers. Resource updates must detect missing keys, unused keys, invalid placeholders, malformed Unicode and incompatible variable types. Runtime rendering must escape untrusted variable content for the target output format.

Fallback must be deterministic and observable. The system must not silently mix fragments from unrelated languages in one message. If a resource is unavailable, use the approved fallback and make the fallback state testable. This WP does not authorize or supply translated copy.

## 7. Time-zone and date/time semantics

- Store event instants using an unambiguous UTC-based representation.
- Use a validated IANA time-zone identifier for local presentation and user-entered civil-time interpretation.
- Treat daylight-saving gaps and overlaps as explicit cases; require a documented resolution policy when converting a local wall time to an instant.
- Never assume every day is 24 hours or that a local time occurs exactly once.
- Preserve the original instant when changing display locale or time zone.
- Distinguish date-only values, local date-times and absolute instants in domain contracts.
- Do not infer a time zone from IP address, device location or country without an explicit, approved user-facing flow.
- Time-zone database updates and historical rule changes need version-aware test coverage.

The platform must not use a presentation time zone to rewrite authoritative transaction timestamps or accounting dates.

## 8. Formatting and domain boundaries

Formatting is presentation, not business logic:
- Decimal and grouping separators follow the resolved locale.
- Date order, month names, digits and hour cycle follow explicit locale/user preferences.
- Currency formatting requires an explicit currency code and amount from the owning domain.
- Currency display preferences do not convert values, select exchange rates, determine settlement currency or alter stored precision.
- Week numbering and first-day-of-week behavior must be explicit where used in calendars or reports.
- Parsing user input must be locale-aware, reject ambiguous or invalid values safely, and preserve the original value where auditability requires it.

Financial, tax, payroll, academic-calendar and jurisdiction-specific rules require separate domain contracts and qualified review.

## 9. Validation, versioning and concurrency

- Validate all tags, time-zone identifiers, enumerations and catalogue references against a versioned allowlist.
- Reject unsupported or malformed values; do not execute or interpret user-supplied configuration as code.
- Apply changes atomically at the declared setting scope.
- Use a version/ETag or equivalent concurrency token to prevent silent last-write-wins loss.
- Define behavior for stale updates, concurrent user/tenant changes and catalogue deprecation.
- Preserve the prior value and actor/time provenance where policy requires an audit trail.
- A catalogue update must not silently mutate saved user intent; re-resolution should be deterministic and observable.
- Provide a migration and rollback plan before any future persistent schema change.

No specific storage engine, cache, API, migration or concurrency implementation is selected here.

## 10. Privacy, security and tenant isolation

- Enforce authorization server-side for reading and changing tenant/user settings.
- Verify tenant membership and setting ownership from trusted context, not client-supplied identifiers alone.
- Prevent cross-tenant preference reads, writes and resource-override leakage.
- Treat preference values as user data and expose only what is needed for the current operation.
- Do not infer or persist location, nationality, religion or other sensitive attributes from locale choices.
- Record privileged configuration changes with actor, scope, reason and version.
- Keep secrets, credentials and connection strings out of localization/configuration resources.
- Apply approved retention, export and deletion rules from a separate data-lifecycle policy.

## 11. Failure and edge-case expectations

Future design and tests must cover:
- unsupported or malformed language/locale tags;
- deprecated locale with existing saved user preferences;
- missing translation key or invalid placeholder;
- unavailable preferred resource and multi-level fallback;
- invalid or obsolete time-zone identifier;
- daylight-saving gap and repeated local time;
- user preference conflicting with tenant-managed policy;
- concurrent updates from user and tenant administrators;
- stale client version and retry after timeout;
- locale change while a form or report is open;
- currency display without a supplied currency code;
- right-to-left layout and mixed-direction text;
- Unicode normalization, plural rules and long translated strings;
- configuration rollback and audit provenance.

If resolution is ambiguous or invalid, use the documented safe fallback and expose a non-sensitive diagnostic; never invent a value or silently alter the saved preference.

## 12. Acceptance criteria for this contract

- [ ] Language, locale, time zone, calendar and formatting are distinct concepts.
- [ ] Each setting declares platform, tenant or user ownership and override policy.
- [ ] Resolution precedence and fallback are deterministic and observable.
- [ ] Locale catalogue and translation resources are versioned and validated.
- [ ] Missing keys, placeholders, Unicode and right-to-left behavior are testable.
- [ ] Time-zone conversion handles daylight-saving gaps and overlaps explicitly.
- [ ] Presentation formatting cannot alter authoritative stored instants or financial values.
- [ ] Currency display is separated from conversion and accounting policy.
- [ ] Tenant isolation, authorization and privacy boundaries are explicit.
- [ ] No vendor, legal jurisdiction, tax rule, translated copy or production architecture is invented.
- [ ] Owner and relevant product/security/privacy reviews are recorded before runtime implementation.

## 13. Dependencies and implementation gates

B001 identity and B002 tenant context provide the principal identity/scope dependencies. B003 authorization and B008 audit/activity provide related governance boundaries. B007 owns notification-template locale selection; this WP concerns general platform/user presentation preferences and must not redefine notification delivery semantics.

Before implementation, require:
1. Owner approval of supported locales and default/override policy;
2. product decision on tenant-managed versus user-managed settings;
3. approved resource catalogue lifecycle and translation provenance process;
4. time-zone database and daylight-saving test strategy;
5. accessibility and right-to-left layout review;
6. security/privacy review of preference access and inferred-data avoidance;
7. exact schema/API design with synthetic fixtures and migration plan;
8. explicit implementation and deployment scope.

## 14. Provenance and status

Original AI-assisted documentation prepared for this repository. No third-party code, text or assets are intentionally included. No real user preference records, location data, secrets or production configuration are included.

**Status remains proposal-only.** This file does not approve product policy, legal interpretation, currency conversion, regional compliance behavior, production architecture or deployment. Owner review is pending.

🔥🦅👑💎🤖🦅🔥
