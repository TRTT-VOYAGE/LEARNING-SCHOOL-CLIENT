# Book store

**Requirement ID:** LS-REQ-07
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can browse relevant preparation books and understand how to order them.

## Acceptance criteria

- [ ] Show book title, cover, category, short description and clearly labelled price where available.
- [ ] Allow browsing or filtering by relevant category.
- [ ] Do not imply that an order or payment succeeded unless a verified order/payment service confirms it.
- [ ] Show a clear unavailable/demo state until an approved commerce integration exists.

## Current repository baseline

The Android demo already contains six illustrative book cards and a button that explains demo ordering is inactive; no purchase, order, payment or backend is connected.

## Dependencies and safety gates

Live catalogue, stock, order, delivery and payment behavior requires approved WooCommerce/API contracts and staging tests.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
