🔥🦅👑💎🤖🦅🔥

# B009 · DAI-0401 · WP-06 — RTL, Bidirectional Text & Localization Accessibility Contract

> **Status:** Proposal for Owner/product/accessibility/security review; documentation-only.
> **Parent:** B009 / DAI-0401 / WP-01 — Locale & Regional Preference Contract.
> **Related work:** WP-02 locale resource lifecycle; WP-05 formatting and parsing.
> **Permanent parent ledger:** Mother PR #53 (must remain OPEN / DRAFT / UNMERGED).

## 1. Bounded outcome

Define testable interface and content requirements for right-to-left (RTL) locales, bidirectional text, Unicode safety, translated text expansion and localization accessibility. This contract addresses how localized content is presented and operated; it does not implement a UI or certify accessibility conformance.

## 2. Scope and non-goals

Included: direction metadata, layout mirroring, mixed-direction isolation, Unicode handling, text expansion, typography and font fallback, accessible language/direction semantics, keyboard/focus behavior, and test evidence.

Excluded: translation authoring/vendor selection, production UI implementation, design-system code, actual font licensing decisions, legal accessibility certification, and unrelated application accessibility requirements outside localization effects.

## 3. Direction and layout behavior

- Each locale/resource context declares LTR or RTL direction in approved metadata; direction is not guessed from a user's name or arbitrary content.
- Directional layout must use logical start/end concepts rather than hard-coded left/right assumptions where the layout is direction-sensitive.
- Mirroring applies only to directional layout affordances; logos, media controls, charts, maps, numeric symbols and universal icons must not be mirrored blindly.
- Navigation order, reading order, focus order and visual order must remain coherent.
- Text alignment, punctuation, inline icons and form controls must be reviewed in both directions.
- Mixed-direction values (e.g. identifiers, URLs, email addresses, numbers embedded in RTL text) must be isolated using safe directional formatting boundaries.
- Untrusted text must not be allowed to inject arbitrary bidirectional control characters that spoof identifiers or security-sensitive values.

## 4. Unicode and typography

- Resource and user-visible text must use valid Unicode and a documented normalization policy.
- Tests must cover combining marks, Bengali conjuncts, Arabic shaping, diacritics, emoji sequences, supplementary characters and mixed scripts where applicable.
- Font fallback must preserve glyph coverage and readable line metrics; missing-glyph boxes are a release defect.
- Avoid clipping, forced fixed-height text containers and assumptions about character count equaling visual width.
- Text scaling and user font-size preferences must not hide critical controls or error messages.
- Do not strip meaningful marks or normalize identifiers in a way that changes their semantics.

## 5. Text expansion and responsive behavior

- Layouts must tolerate longer translations, plural variants and different word boundaries.
- Controls must expose complete labels and errors without truncation that changes meaning.
- Buttons, menus, tables, dialogs, notifications and empty states must be tested with long synthetic strings.
- Responsive layouts must preserve hierarchy and usable actions at narrow widths and large text sizes.
- Truncation, where unavoidable, must provide an accessible way to obtain the full value.

## 6. Accessibility semantics

- Set programmatic language and direction metadata for localized regions and content.
- Screen readers must announce the correct language where supported and must not read mixed-direction identifiers in a misleading order.
- All controls require accessible names; validation errors must be programmatically associated with their fields.
- Keyboard navigation and visible focus must remain predictable after direction changes.
- Do not use color, position or icon direction as the sole carrier of meaning.
- Motion, focus, contrast and semantics must follow the product's separately approved accessibility baseline.
- Treat WCAG 2.2 AA as a design/test reference where applicable, not as a claim of certification or conformance.

## 7. Security and privacy considerations

- Treat user-provided strings as untrusted content; safely isolate direction and escape output for its rendering context.
- Prevent bidirectional override controls from spoofing filenames, identifiers, payment references or security prompts.
- Do not infer identity, nationality, religion or physical location from language or direction settings.
- Do not include real user content in test fixtures, screenshots or issue reports without authorization and data minimization.
- Any future rich-text/HTML support requires a separate sanitization and content-security contract.

## 8. Acceptance criteria

- [ ] Locale direction is explicit and versioned.
- [ ] RTL layout uses logical direction-aware layout rules and selective mirroring.
- [ ] Mixed-direction identifiers and untrusted text are safely isolated.
- [ ] Unicode normalization and shaping edge cases are covered by synthetic tests.
- [ ] Bengali, Arabic and mixed-script rendering cases are included where those locales are supported.
- [ ] Long translations, plural variants, large text and narrow screens do not hide critical meaning or controls.
- [ ] Programmatic language, direction, labels, errors and focus order remain accessible.
- [ ] No certification or WCAG conformance claim is made without evidence.
- [ ] No real user data, identity inference or production UI is introduced.

## 9. Dependencies and implementation gates

Depends on WP-01 locale metadata, WP-02 resource provenance and direction metadata, WP-05 formatting/presentation boundaries, and the platform's separately approved design/accessibility baseline. Implementation requires Owner/product/accessibility review, selected supported locales, font and asset provenance checks, target-device/browser matrix and reproducible synthetic visual/accessibility tests.

## 10. Provenance and boundary

Original AI-assisted documentation. No third-party code, translated copy, fonts, assets, personal data, secrets or production configuration are included. Documentation-only proposal; no design-system component, UI, font package, API, database or deployment is implemented.

🔥🦅👑💎🤖🦅🔥