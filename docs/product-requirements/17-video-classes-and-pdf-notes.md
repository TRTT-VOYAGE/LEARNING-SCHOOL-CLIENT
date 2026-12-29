# Video classes and PDF notes

**Requirement ID:** LS-REQ-17
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can access topic-linked video lessons and PDF study notes.

## Acceptance criteria

- [ ] Organize videos and PDFs by class, subject and chapter, with title, teacher/author and duration or page metadata where available.
- [ ] Provide accessible playback and PDF viewing with loading, error and unavailable states.
- [ ] Show whether each resource is stream-only or available for approved offline access.
- [ ] Track source, ownership/licence and publication status for each resource.

## Current repository baseline

Video classes and a PDF note library are not documented as implemented in the current Android Demo.

## Dependencies and safety gates

Requires approved content catalogue, hosting/streaming/storage strategy, accessibility review and explicit rights for all videos, PDFs, thumbnails and embedded materials.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
