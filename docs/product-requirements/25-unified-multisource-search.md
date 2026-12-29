# Unified search across questions, books, Wikipedia and videos

**Requirement ID:** LS-REQ-25
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

One search experience can discover relevant questions, books, Wikipedia references and video learning resources together.

## Acceptance criteria

- [ ] Search approved local questions and learning resources and group results by clearly labelled type: Questions, Books, Wikipedia and Videos.
- [ ] Show useful result metadata such as answer preview, book title/author, Wikipedia source and video title/channel/duration where available.
- [ ] Clearly distinguish first-party/verified answers from third-party references; preserve attribution and open the original source where appropriate.
- [ ] Provide filters, ranking, pagination and graceful partial results when one source is unavailable.
- [ ] Respect each source's API terms, rate limits, licence and caching restrictions; do not scrape or mirror content without approval.

## Current repository baseline

The existing search-engine PR chain covers local question search and Bengali Wikipedia fallback; a unified result experience including books and videos is not yet documented as completed.

## Dependencies and safety gates

Requires a unified resource schema, approved source/API integrations for book and video catalogues, source-specific attribution/licence checks, indexing/update policy, relevance evaluation and privacy/rate-limit controls. This requirement PR does not connect external sources or merge prior search PRs.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
