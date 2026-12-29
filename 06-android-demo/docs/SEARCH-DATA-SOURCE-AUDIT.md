# Search Engine — Step 4: GitHub Learning-Source Audit

**Status:** Discovery and proposal only. No repository content has been imported.
**Owner approval:** Required before any ingestion, local copy, API integration, or display of repository-sourced material.

## Scope and discovery method

A repository-name and README/directory-level review was performed across the GitHub repositories available to the linked TRTT-VOYAGE installation. This is a targeted source audit, not a claim that every repository or every file has been exhaustively reviewed.

Only question, book, flashcard, and note-like sources are considered. Application code, frameworks, backups, CRM data, private idea archives, governance repositories, and unrelated projects are excluded.

## Candidate inventory

| Repository | Evidence reviewed | Potential use | Decision |
|---|---|---|---|
| [TRTT-VOYAGE/free-programming-books](https://github.com/TRTT-VOYAGE/free-programming-books) | Root contains `books/`; Bengali catalogue at `books/free-programming-books-bn.md`; repository API reports CC-BY-4.0. | Book catalogue metadata and outbound links only. | **Candidate — metadata only.** Do not copy linked book contents. Each linked resource may have its own licence and must be checked separately. |
| [TRTT-VOYAGE/computer-science-flash-cards](https://github.com/TRTT-VOYAGE/computer-science-flash-cards) | README describes General/Code flash cards; `data/schema.sql` defines `cards(id,type,front,back,known)` and `tags(id,tagName)`; repository contains a CC-BY-SA-4.0 licence file and SQLite card databases. | Possible flashcard/knowledge-card source, not a ready-made MCQ bank. | **Conditional candidate.** Verify database content provenance, attribution, ShareAlike obligations, language and actual records before use. Do not import the `known` learning-state field. |
| [TRTT-VOYAGE/CS-Notes](https://github.com/TRTT-VOYAGE/CS-Notes) | README links to upstream CyC2018/CS-Notes; `notes/` contains extensive Markdown notes; GitHub repository metadata reports no detected licence. | Potential technical-note source. | **Excluded pending permission/licence evidence.** Do not copy or index note bodies until rights are clear. |
| [TRTT-VOYAGE/trtt-free-programming-books-library](https://github.com/TRTT-VOYAGE/trtt-free-programming-books-library) | README explicitly says upstream source has NOT BEEN IMPORTED; root currently has README and Spider Web index structure. | Future curated book catalogue workspace. | **Not a content source yet.** No books to ingest based on reviewed tree. |
| [TRTT-VOYAGE/TRTT-Spider-Knowledge-Library](https://github.com/TRTT-VOYAGE/TRTT-Spider-Knowledge-Library) | Reviewed README describes a knowledge-library workspace; root currently has README and Spider Web index structure. | Possible future curated note/knowledge workspace. | **Not a content source yet.** No note corpus verified in the reviewed tree. |
| [TRTT-VOYAGE/courses](https://github.com/TRTT-VOYAGE/courses) | README identifies Johns Hopkins Data Science Specialization course materials and CC-NC-SA terms. | Course notes/materials. | **Excluded from this app's source shortlist.** Non-commercial terms and third-party course provenance need separate review; not a question/book/note source approved for this app. |
| [TRTT-VOYAGE/TRTT-Python-100](https://github.com/TRTT-VOYAGE/TRTT-Python-100) | README describes a small Python engineering-learning repository with a single utility lesson and tests. | Learning exercise. | **Excluded from ingestion shortlist.** No question bank, book catalogue, or notes corpus verified. |

No dedicated MCQ/question-bank repository was verified in this targeted review. The current bundled Demo questions remain the only approved MCQ source.

## Proposed normalized records

These are proposed fields only; no database, API, or app model is being created in this step.

### Book catalogue record

- `record_id`: stable ID derived from source path/resource URL
- `title`
- `authors`
- `language`
- `subject` / `category`
- `resource_type` (book, course, tutorial, PDF, website)
- `resource_url` (outbound link; do not mirror the book)
- `source_repository`
- `source_path`
- `source_commit`
- `catalogue_license` (for the listing itself)
- `resource_license_status` (separately verified per linked resource)
- `attribution`
- `review_status` (`pending`, `approved`, `rejected`)

### Flashcard / knowledge-card record

- `record_id`
- `front` (prompt)
- `back` (answer)
- `card_type` (source `type`, mapped to a controlled category)
- `tags`
- `language` (must be verified; do not infer)
- `source_repository`, `source_path`, `source_commit`
- `license_spdx`, `attribution`
- `content_hash`
- `review_status`

The source schema has no MCQ options, correct-option identifier, or explanation field. Do not represent these flashcards as MCQs unless a separate, human-reviewed conversion process creates those fields. The source's `known` flag is personal study state and must not be copied.

### Note record (only after rights approval)

- `record_id`
- `title`
- `body_markdown`
- `language`
- `subject` / `tags`
- `source_repository`, `source_path`, `source_commit`
- `license_spdx`, `attribution`
- `content_hash`
- `review_status`

### MCQ record (future approved question-bank sources only)

- `question_id`
- `question_text`
- `options[]`
- `correct_option_id`
- `explanation`
- `subject`, `exam_category`, `language`, `difficulty`
- `source_repository`, `source_path`, `source_commit`
- `license_spdx`, `attribution`
- `review_status`

## Import safety gates

1. Owner selects the exact repository and paths to approve.
2. Verify repository ownership, source provenance, licence and per-resource terms.
3. Preview a small sample with field mapping, attribution and duplicate/hash report.
4. Owner explicitly approves that exact sample and import scope.
5. Import only approved records; retain source commit, path, licence and attribution.
6. Run validation for empty fields, duplicate content, language, broken links and malformed answers.
7. Keep imported records separate from the bundled Demo dataset until Owner approves any app-facing activation.
8. Provide a reversible import manifest and a removal path for records later found to be unlicensed or incorrect.

## Explicit non-actions in Step 4

- No files or database contents were imported from another repository.
- No repository was modified outside `LEARNING-SCHOOL-CLIENT`.
- No backend, Supabase, WordPress, WooCommerce, or SaaS integration was added.
- No private repository or private idea archive was ingested.
- No change was made to the five frozen Demo screens beyond the already approved search work.

## Owner decision required before Step 5

Please review the candidate inventory and explicitly approve the exact source repositories and paths before any import. Until then, the current Demo app continues using its bundled questions and the existing Bengali Wikipedia fallback.
