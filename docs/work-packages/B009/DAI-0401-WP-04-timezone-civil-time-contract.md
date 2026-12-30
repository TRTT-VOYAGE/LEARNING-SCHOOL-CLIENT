🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-04 — Time-Zone & Civil-Time Semantics Contract

> **Status:** Proposal for Owner/product/security review; documentation-only.
> **Parent:** B009 / DAI-0401 / WP-01 — Locale & Regional Preference Contract.
> **Permanent parent ledger:** Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).

## 1. Bounded outcome

Define platform-neutral semantics for representing, validating and converting absolute instants, local civil date-times, date-only values and IANA time-zone identifiers. Make daylight-saving gaps/overlaps and time-zone database changes explicit and testable.

This WP narrows the time-zone portion of WP-01. It does not implement date/time libraries, storage schemas, scheduling services, calendars, accounting rules or production APIs.

## 2. Temporal value types

Domain contracts must distinguish:
- **Instant:** one unambiguous point on the UTC timeline.
- **Local date-time:** wall-clock date and time without an offset or zone; ambiguous until interpreted with a zone and resolution policy.
- **Date-only:** calendar date without time or zone.
- **Time-only:** wall-clock time without a date; not independently convertible to an instant.
- **Zoned date-time:** local date-time plus a validated IANA zone and explicit ambiguity/gap policy.
- **Duration:** elapsed amount of time, distinct from a calendar period such as one month or one local day.

A numeric UTC offset is not a time-zone identity. A country or locale tag is not a substitute for an IANA zone.

## 3. Storage and interchange principles

- Persist event instants using an unambiguous UTC-based representation with declared precision.
- Preserve date-only values as date-only; do not attach midnight UTC unless the domain explicitly defines that conversion.
- When a future workflow requires local civil-time intent (e.g. a recurring local appointment), preserve the local value, IANA zone and applicable resolution policy alongside any computed instant.
- Preserve the original instant when only display locale or presentation time zone changes.
- Interchange formats must declare whether a value is an instant, local date-time, date-only or duration; ambiguous strings are rejected.
- Precision, leap-second handling and supported date range must be decided by the owning domain before implementation; this proposal does not invent them.

## 4. Daylight-saving gaps and overlaps

A local civil time may be:
- **Unique:** maps to one instant in the selected zone.
- **Gap:** does not exist because the zone's offset changes forward.
- **Overlap:** occurs more than once because the offset changes backward.

For a gap, the caller must select an approved policy (reject, shift by a documented rule, or request a new user choice). For an overlap, the caller must select the earlier occurrence, later occurrence, or require explicit disambiguation. No library default may silently decide product behavior.

The chosen policy must be persisted or otherwise reproducible for scheduled operations. UI flows must explain the ambiguity in user-understandable terms without implying that the user's entered wall time was unique.

## 5. Recurrence and calendar arithmetic

- Distinguish elapsed durations from calendar recurrence rules.
- A recurring event at a local wall-clock time must be evaluated against the zone rules for each occurrence.
- Never assume a local day is exactly 24 elapsed hours.
- Month/year arithmetic must declare end-of-month behavior.
- Recurrence expansion must have explicit bounds, invalid-occurrence behavior and deterministic handling of rule changes.
- Changing a display zone must not silently rewrite the recurrence's authoritative zone or the original event intent.

Calendar-specific business rules (academic terms, payroll periods, tax deadlines, religious calendars or financial cut-offs) require separate domain contracts and approval.

## 6. Time-zone database lifecycle

- Accept only validated IANA time-zone identifiers from an approved versioned data source.
- Record the time-zone database version used when reproducibility is required.
- Treat zone rule updates as data changes that may alter future local-to-instant conversions.
- Do not silently rewrite historical event instants when time-zone rules are updated.
- For future scheduled events, define whether rule updates preserve wall-clock intent or preserve the previously computed instant; this is a domain decision and must be explicit.
- Unknown, renamed or deprecated identifiers require an approved mapping or safe error; never guess based on country or IP address.

No time-zone vendor or database release cadence is selected here.

## 7. Formatting and domain separation

Formatting is presentation only. Locale-specific date order, digits, month names and hour cycle must not change the underlying temporal value. Currency, tax, payroll, accounting, legal deadline and settlement semantics are out of scope. The owning domain supplies authoritative business dates and time zones where applicable.

## 8. Security, privacy and failure behavior

- Do not infer or persist a user's location or nationality from locale or time-zone choice.
- Treat client-provided zone identifiers as untrusted until validated.
- Prevent cross-tenant access to stored schedule and preference data.
- Return explicit validation errors for malformed, unsupported or ambiguous input without silently coercing it.
- Avoid exposing precise location data in logs or diagnostics; a zone identifier alone should not be treated as proof of physical location.
- Define idempotent retry behavior for future scheduling operations in their own implementation contract.

## 9. Acceptance criteria

- [ ] Instant, local date-time, date-only, time-only, zoned date-time and duration are distinct types.
- [ ] Numeric offsets are not treated as zone identities.
- [ ] DST gaps and overlaps have explicit caller/domain-selected policies.
- [ ] Recurrence uses calendar semantics rather than fixed-duration assumptions.
- [ ] Time-zone database version and rule-update effects are documented where reproducibility requires them.
- [ ] Historical instants are not silently rewritten after zone-rule updates.
- [ ] Future scheduled-event behavior after rule updates is an explicit domain decision.
- [ ] Locale formatting cannot alter authoritative temporal values.
- [ ] Invalid zones and ambiguous inputs fail safely and observably.
- [ ] No geolocation inference, legal deadline, payroll, tax or accounting rule is invented.

## 10. Dependencies and implementation gates

Depends on WP-01 vocabulary and preference boundaries, B001 identity, B002 tenant context, B008 audit/activity for privileged schedule changes, and relevant domain contracts for recurrence. Runtime implementation requires Owner/product approval of precision, zone-data source, DST policies, recurrence semantics, rule-update behavior, migration strategy and synthetic edge-case tests.

## 11. Provenance and boundary

Original AI-assisted documentation. No third-party code/text/assets, personal data, secrets or production configuration are included. Documentation-only proposal; no date/time runtime, scheduler, API, database, migration or deployment is implemented.

🔥🦅👑💎🤖🦅🔥