# Payments through bKash

**Requirement ID:** LS-REQ-19
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can pay for eligible books or learning services through an approved bKash payment flow.

## Acceptance criteria

- [ ] Clearly display amount, currency, item/order reference and payment status before and after checkout.
- [ ] Use only an officially approved bKash merchant/API integration and server-side payment verification.
- [ ] Handle pending, failed, cancelled, duplicate callback and refund states idempotently.
- [ ] Never collect or store a user's bKash PIN, OTP or payment credentials in the app.

## Current repository baseline

The Android Demo book store is illustrative only; no checkout, payment gateway or order backend is connected.

## Dependencies and safety gates

Requires a verified merchant account, official integration documentation, backend callback verification, reconciliation/refund process, security review and Owner approval. Do not initiate real charges or collect payment data from this requirements PR.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
