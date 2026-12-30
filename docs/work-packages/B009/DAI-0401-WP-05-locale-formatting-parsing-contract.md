🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-05 — Locale-Sensitive Formatting & Parsing Contract

> **Status:** Proposal for Owner/product/security review; documentation-only.
> **Parent:** B009 / DAI-0401 / WP-01 — Locale & Regional Preference Contract.
> **Related work:** WP-03 preference resolution; WP-04 time-zone and civil-time semantics.
> **Permanent parent ledger:** Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).

## 1. Bounded outcome

Define presentation and input-parsing rules for locale-sensitive numbers, dates, times, calendars and week conventions. Keep formatting separate from authoritative values and domain calculations so locale changes cannot mutate stored amounts, dates, instants or accounting facts.

WP-04 owns temporal meaning and conversion. WP-05 owns locale-aware presentation and parsing of already-defined values. It does not choose a formatting library or implement UI/runtime code.

## 2. Scope and non-goals

Included: number formatting, date/time presentation, hour-cycle preferences, calendar display boundaries, week conventions, locale-aware parsing, ambiguity handling, round-trip expectations, and synthetic acceptance scenarios.

Excluded: currency conversion, exchange rates, pricing, settlement, tax, payroll, accounting, legal date rules, calendar-domain calculations, production UI, APIs, persistence, vendor/library selection and actual translated copy.

## 3. Formatting contract

- Formatting consumes typed domain values plus an explicitly resolved locale and, for temporal values, an explicit presentation zone where relevant.
- Decimal/grouping separators, digit shapes, date order, month names and hour cycle are presentation choices.
- The same underlying value must remain unchanged when locale or presentation zone changes.
- A currency amount must include an explicit currency code supplied by its owning domain. Formatting may display the code/symbol according to locale, but must not convert or infer currency.
- Percentage, measurement and compact-number formatting must declare the unit/scale semantics; formatting must not silently multiply, round or truncate authoritative values.
- Rounding is presentation-only unless a domain contract explicitly defines a calculation/rounding rule.
- The output must remain understandable when labels or values expand substantially in translation.

## 4. Parsing contract

- Parse input using the explicitly resolved locale and the expected value type.
- Reject ambiguous or malformed values rather than guessing between decimal/grouping separators or date order.
- Do not infer a locale from the string alone when multiple interpretations are possible.
- Preserve the original user-entered representation where auditability or correction workflows require it, separately from the normalized typed value.
- Parsing must distinguish date-only, local date-time, instant, decimal, integer, percentage and currency amount types.
- Currency parsing requires a separately supplied currency code; a symbol alone is insufficient to identify currency.
- Parsing errors must identify the field and safe reason without echoing sensitive values into logs.

## 5. Calendar and week presentation boundaries

- Calendar system, week-numbering convention and first day of week are explicit presentation/domain settings, not hidden assumptions.
- A display calendar must not rewrite the authoritative stored date.
- Week numbers must use a declared convention; no universal week-number rule is assumed.
- Date arithmetic and business calendars remain owned by their domain contract.
- Academic, payroll, tax, legal and financial calendars require separate requirements and qualified review.

## 6. Precision and rounding

- Preserve source precision in domain values.
- Display precision and rounding mode must be explicit per presentation context.
- Do not imply that a displayed rounded value is the exact stored amount.
- Any calculation rounding, currency minor-unit rule or measurement conversion belongs to the owning domain and must be specified separately.
- Parsing a displayed value must not be assumed to reconstruct the original higher-precision value.

## 7. Accessibility and error behavior

- Display labels and input hints must identify expected value type and locale convention where ambiguity is likely.
- Error states must explain the expected format with a localized example only when the example is grounded in the selected locale.
- Keyboard and assistive-technology users must be able to identify labels, units, errors and correction guidance.
- Avoid color-only validation cues and avoid destructive auto-correction.
- For right-to-left and mixed-direction content, follow the separate RTL/accessibility contract (WP-06).

## 8. Acceptance criteria

- [ ] Formatting is presentation-only and cannot mutate authoritative domain values.
- [ ] Decimal/grouping, digit, date-order and hour-cycle behavior is locale-aware.
- [ ] Parsing uses an explicit locale and expected value type.
- [ ] Ambiguous or malformed inputs are rejected rather than guessed.
- [ ] Currency display requires a domain-supplied currency code and performs no conversion.
- [ ] Precision, display rounding and domain rounding are explicitly separated.
- [ ] Calendar/week conventions are declared and do not rewrite stored dates.
- [ ] Errors are accessible and avoid sensitive-value leakage.
- [ ] Synthetic tests cover locale changes, ambiguous inputs, high precision and display expansion.
- [ ] No tax, payroll, legal, pricing or accounting rule is invented.

## 9. Dependencies and implementation gates

Depends on WP-01 vocabulary and scope, WP-03 preference resolution, WP-04 temporal type semantics, and the relevant domain's typed values. Runtime implementation requires Owner/product approval of supported formatting options, input types, precision/display rules, accessibility review, test locales and domain-specific boundaries.

## 10. Provenance and boundary

Original AI-assisted documentation. No third-party code/text/assets, personal data, secrets or production configuration are included. Documentation-only proposal; no formatter, parser, API, UI, database, migration or deployment is implemented.

🔥🦅👑💎🤖🦅🔥