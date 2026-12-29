# Camera question capture and book-page scanning

**Requirement ID:** LS-REQ-22
**Product:** MCQ Pathshala BD
**Status:** Requirement captured; implementation not included in this PR.

## Owner requirement

Students can photograph a question or scan a book page and turn the captured content into readable study material or a question search.

## Acceptance criteria

- [ ] Allow camera capture and image selection with clear permission and denial states.
- [ ] Crop, rotate and improve captured page readability before OCR where practical.
- [ ] Extract Bangla and English text with OCR and let the student review/correct it before searching or saving.
- [ ] For MCQs, identify question/options only as a suggestion and require confirmation before treating an extracted answer as correct.
- [ ] Handle blur, glare, handwriting, multiple columns and unsupported file/image cases with clear feedback.

## Current repository baseline

Camera-based OCR and page scanning are not documented in the current Android Demo milestones.

## Dependencies and safety gates

Requires an approved on-device/cloud OCR approach, camera/media permissions, privacy and image-retention rules, Bangla OCR quality evaluation and copyright boundaries for scanned books. Do not upload or retain student images without explicit consent.

## Scope boundary

- This PR records only this one requirement.
- No Kotlin/Compose source, browser demo, root `index.html`, backend, production data or external service is changed.
- This PR is independent and remains open for Owner inspection; do not merge as part of this batch.
- Integration and cross-feature reconciliation are deferred until the Owner says the information set is complete and asks to run the loop.
