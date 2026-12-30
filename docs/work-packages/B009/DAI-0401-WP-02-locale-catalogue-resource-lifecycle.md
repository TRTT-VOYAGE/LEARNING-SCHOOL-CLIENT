🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-02 — Locale Catalogue & Resource Lifecycle Contract

> **Status:** Proposal for Owner/product/security review; documentation-only.
> **Parent:** B009 / DAI-0401 / WP-01 — Locale & Regional Preference Contract (merged baseline).
> **Permanent parent ledger:** Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).
> **Target:** `main`
> **Operating seal:** 🔥🦅👑💎🤖🦅🔥

## 1. Bounded outcome

Define a reviewable lifecycle contract for the platform's supported-locale catalogue and locale-specific resource bundles. The outcome is a consistent, versioned way to describe which locale resources exist, what they contain, how they are validated, how releases remain compatible, and how deprecation or rollback is handled.

WP-01 establishes the preference and regional-setting vocabulary. This WP narrows the catalogue/resource lifecycle only; it does not re-specify preference precedence, user settings storage, time-zone behavior, or notification delivery.

## 2. Scope

Included:
- catalogue entry identity and required metadata;
- resource-bundle identity, version and provenance metadata;
- lifecycle states and allowed transitions;
- validation and quality gates before publication;
- compatibility, fallback and deprecation guarantees;
- deterministic catalogue publication and rollback expectations;
- integrity, security and privacy constraints;
- acceptance criteria and synthetic test scenarios.

Excluded:
- writing or translating product copy;
- choosing a translation vendor, hosted localization platform or runtime library;
- implementing a production catalogue service, database, API, cache, admin UI or deployment;
- defining the platform's final supported-language list or default locale;
- approving legal jurisdiction, tax, currency, calendar or country-specific rules;
- changing B007 notification-template localization or delivery semantics;
- collecting real user preference or location data.

## 3. Catalogue entry contract

Each proposed catalogue entry must have a stable, non-reused locale tag and explicitly documented metadata:

| Field | Contract |
|---|---|
| Locale tag | Canonical BCP 47 language tag; validation rules and canonicalization must be documented. |
| Display label | Human-readable native label and, where useful, an English administrative label. |
| Direction | Explicit LTR or RTL direction; never infer direction from translated content at runtime. |
| Resource version | Immutable version identifier for the published resource set. |
| Status | One lifecycle state from section 5. |
| Fallback | Explicit approved fallback reference, or an explicit no-fallback state. |
| Coverage | Machine-checkable counts/coverage metadata; no unsupported completeness claim. |
| Provenance | Source, contributor/vendor attribution where applicable, licence/permission evidence and review record. |
| Compatibility | Supported resource schema/runtime contract version. |
| Integrity | Content digest or equivalent integrity evidence for the published bundle. |
| Published metadata | Publication timestamp and immutable release identifier. |

The catalogue must reject duplicate canonical locale identifiers, unresolved fallback references, unsupported schema versions and ambiguous aliases. Alias handling must be explicit and deterministic; aliases must never silently create a second independently mutable locale identity.

## 4. Resource bundle contract

A resource bundle is a versioned set of message/resource identifiers and values associated with one locale and a declared schema version.

Requirements:
- Resource identifiers are stable and namespaced; deleting or renaming an identifier requires compatibility analysis.
- Parameter names and value types are declared and validated against the source contract.
- Plural/select variants are represented using the selected message-format contract; no specific library is mandated here.
- Resource values are data, never executable code, templates with arbitrary evaluation, or trusted markup by default.
- Rendering must escape untrusted variable values for the target output context.
- Unicode normalization, bidirectional control characters, malformed encoding and invalid placeholder syntax are validation cases.
- A bundle must not contain credentials, secrets, personal data, analytics identifiers or environment-specific configuration.
- Resource provenance and third-party licence obligations must be retained with the bundle release record.

No actual translation strings or external vendor assets are introduced by this proposal.

## 5. Lifecycle states and transitions

Use the following states:

`DRAFT → VALIDATING → REVIEWED → APPROVED → PUBLISHED → DEPRECATED → RETIRED`

Alternative terminal or recovery states:
- `REJECTED`: validation, provenance, quality or review gate failed.
- `WITHDRAWN`: an approved/published release is withdrawn due to a defect or rights concern.
- `ROLLBACK-REQUESTED`: a published release requires a controlled rollback decision.

Transition rules:
1. DRAFT may enter VALIDATING only when required metadata and provenance are present.
2. VALIDATING may enter REVIEWED only when automated structural checks pass and unresolved errors are zero.
3. REVIEWED may enter APPROVED only after the designated human language/product and provenance reviews are recorded.
4. APPROVED may enter PUBLISHED only through a separately authorized release process with immutable version and integrity evidence.
5. PUBLISHED may enter DEPRECATED only with a replacement/fallback plan and a communicated sunset policy.
6. DEPRECATED may enter RETIRED only after dependent consumers are migrated or an approved exception is recorded.
7. REJECTED, WITHDRAWN and rollback actions must preserve the prior release record; they must not rewrite history.

This state model is a proposal. It does not grant publication, deployment or release authority.

## 6. Validation and publication gates

A candidate bundle should pass all applicable checks before human review:
- canonical locale-tag syntax and uniqueness;
- declared schema and resource-format compatibility;
- unique resource keys and valid namespace conventions;
- placeholder name/type parity with the source contract;
- plural/select branch completeness under the chosen format;
- no malformed encoding, invalid Unicode or disallowed control characters;
- valid fallback references with no cycles;
- no embedded secrets, personal data or executable expressions;
- provenance and licence metadata present for all contributed/adapted resources;
- deterministic build output and reproducible content digest;
- synthetic rendering checks for long text, RTL, mixed-direction text and missing keys.

Publication must be atomic from the consumer's perspective: consumers see one complete immutable catalogue release, never a partially uploaded mixture. A failed publication must leave the previous known-good release addressable.

## 7. Fallback, compatibility and deprecation

- Fallback resolution must be explicit, bounded and cycle-free.
- The system must not silently combine fragments from unrelated languages to make a message appear complete.
- Missing-resource behavior must be deterministic and observable, using only an approved fallback chain.
- Resource schema changes must declare compatibility impact and migration requirements.
- Removing or changing a resource key requires an impact report for known consumers and a documented transition period.
- A deprecated locale remains resolvable for the declared compatibility window; it must not be silently remapped to a different language.
- Retiring a bundle must not erase audit/provenance metadata or make historic release identity ambiguous.
- Rollback restores a previously approved immutable release; it must not mutate an existing release in place.

The actual fallback order, support window and deprecation timeline require Owner/product approval; no numeric policy is invented here.

## 8. Security, privacy and supply-chain boundaries

- Treat resource content as untrusted input.
- Do not allow arbitrary script, expression or HTML execution from catalogue data.
- Enforce authorization for catalogue administration and publication in any future implementation.
- Keep tenant-specific/private content outside a global shared catalogue unless a separate isolation contract authorizes it.
- Do not derive nationality, religion, location or other sensitive traits from locale selection.
- Preserve contributor attribution, permission records and upstream notices for adapted or third-party resources.
- Do not publish a bundle when ownership/provenance is unclear or licence compatibility is unresolved.
- Record privileged catalogue changes with actor, reason, version and release identifier.

No production access-control design or legal conclusion is approved by this document.

## 9. Acceptance criteria

- [ ] Catalogue entries have stable canonical locale identity and required metadata.
- [ ] Resource bundles declare immutable version and schema compatibility.
- [ ] Lifecycle states and permitted transitions are explicit.
- [ ] Automated validation gates cover keys, placeholders, plural forms, Unicode and fallback references.
- [ ] Publication is atomic and preserves the previous known-good release on failure.
- [ ] Fallback chains are deterministic and cycle-free.
- [ ] Deprecation and retirement preserve compatibility and provenance history.
- [ ] Resource content is treated as untrusted data and cannot execute arbitrary code.
- [ ] Third-party translation/resource provenance and licence obligations are traceable.
- [ ] Synthetic tests cover RTL, long text, missing keys and invalid resource inputs.
- [ ] No vendor, translation copy, production service, release authority or legal policy is invented.

## 10. Dependencies and follow-up boundaries

- Depends on WP-01 for locale vocabulary, catalogue expectations and preference-level fallback principles.
- B003 authorization and B008 audit/activity are governance dependencies for any future administrative implementation.
- B007 remains owner of notification-template localization and notification delivery.
- A future implementation package may define catalogue storage/API/build/release mechanics only after this contract and the supported-locale policy are reviewed.
- A separate test package may be justified if a concrete test harness or acceptance matrix is approved; do not split work solely to increase PR count.

## 11. Provenance and implementation boundary

Original AI-assisted documentation prepared for this repository. No third-party code, translated copy, personal data, secrets or production configuration are intentionally included.

This proposal changes documentation only. It does not create a catalogue, resource bundle, runtime behavior, API, database, migration, admin interface, release pipeline or deployment.

**Status remains proposal-only pending Owner and relevant product/security/provenance review.**

🔥🦅👑💎🤖🦅🔥
