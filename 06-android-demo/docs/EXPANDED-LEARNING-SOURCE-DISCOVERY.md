# Search Engine — Step 6: Expanded Learning-Source Discovery

**Status:** Repository discovery and licence/provenance triage only.
**Reviewed:** 2026-12-29
**Branch:** `docs/expanded-learning-source-discovery`
**Import status:** No content imported, copied, indexed, or activated.

## 1. Additional repositories discovered

The repository search was scoped to the TRTT-VOYAGE organization and learning-related terms (programming, computer, learning, data, course, library, notes, books, exam, school, and flashcard). This is a targeted discovery pass, not a complete audit of all 104 repositories.

| Repository | Reviewed evidence | Preliminary classification | Decision |
|---|---|---|---|
| [project-based-learning](https://github.com/TRTT-VOYAGE/project-based-learning) | `README.md` describes a curated list of project tutorials; `LICENSE.md` is MIT, copyright practical-tutorials (2021). | Learning-resource catalogue; mostly outbound tutorial links. | **Metadata-only candidate**, subject to preserving source attribution and checking each linked tutorial's own terms. Do not copy tutorial content under the list's MIT licence. |
| [system-design-primer](https://github.com/TRTT-VOYAGE/system-design-primer) | `README.md` contains substantial system-design learning material; `LICENSE.txt` states CC BY 4.0 and identifies Donne Martin (2017). | Substantive study notes / reference material. | **Potential notes candidate**, but require attribution, source-commit pinning, sample review, and checks for third-party images/resources before any excerpt or adaptation. |
| [machine-learning-for-software-engineers](https://github.com/TRTT-VOYAGE/machine-learning-for-software-engineers) | `README.md` describes a multi-month study plan and says it is inspired by Google Interview University; `LICENSE.txt` states CC BY-SA 4.0. | Study roadmap and curated resource links. | **Conditional notes/roadmap candidate**. Preserve attribution and ShareAlike obligations; separately check linked videos/books/tutorials and upstream-derived passages. |
| [javascript-algorithms](https://github.com/TRTT-VOYAGE/javascript-algorithms) | `README.md` describes algorithm/data-structure examples; `LICENSE` is MIT, copyright Oleksii Trekhleb (2018). | Code examples and explanatory README material. | **Reference-only for now**; not an MCQ bank. Do not turn code or explanations into app questions without a separately reviewed, attributed transformation and quality checks. |
| [awesome](https://github.com/TRTT-VOYAGE/awesome) | `readme.md` is a curated directory of external resources; `license` states CC0 1.0. | Link catalogue. | **Link-discovery only**. CC0 on the list does not license the linked books, courses, articles, or repositories. |
| [free-programming-books-zh_CN](https://github.com/TRTT-VOYAGE/free-programming-books-zh_CN) | `README.md` identifies itself as a Chinese programming-book index and points to an upstream index; `LICENSE` file is GPL-3.0 text. | Translated/curated catalogue with upstream relationship. | **Hold**. Licence scope over the catalogue versus linked materials and upstream provenance need clarification before reuse. |
| [c-note](https://github.com/TRTT-VOYAGE/c-note) | README describes C notes and mini-programs; repository root has no visible licence file in the reviewed listing. | Notes, exercises, and C source examples. | **Exclude pending explicit licence/permission evidence.** |
| [machine-learning](https://github.com/TRTT-VOYAGE/machine-learning) | README describes notes and code; reviewed root listing has no visible licence file. | Technical notes and MATLAB/Octave examples. | **Exclude pending explicit licence/permission evidence.** |
| [Complete-Python-3-Bootcamp](https://github.com/TRTT-VOYAGE/Complete-Python-3-Bootcamp) | README says course files for a Udemy course and identifies Pierian Data Inc. copyright. | Third-party commercial course material. | **Exclude** from ingestion absent explicit rights from the copyright holder. |
| [trtt-free-programming-learning-platform](https://github.com/TRTT-VOYAGE/trtt-free-programming-learning-platform) | README states the upstream freeCodeCamp source has not been imported. | Empty/workspace scaffold, not a verified content corpus. | **Not a source yet**; no content to ingest. |

## 2. Source priority for future controlled review

1. **System Design Primer** — strongest additional notes candidate based on an explicit CC BY 4.0 notice and substantive educational README. Begin only with a small excerpt/metadata preview and attribution record; check third-party assets independently.
2. **Project Based Learning** — suitable for a catalogue of outbound project-tutorial links, not for importing linked tutorial bodies.
3. **Machine Learning for Software Engineers** — useful study-roadmap candidate, but preserve CC BY-SA 4.0 terms and investigate upstream-derived material.
4. **Existing Bengali free-programming-books catalogue** (Step 5) — metadata-only links, not book contents.

No source above is verified as a dedicated MCQ bank. Keep the existing bundled Demo questions as the only approved MCQ source.

## 3. Required controls before any import

- Pin the source repository and commit SHA; record exact file paths and blob SHAs.
- Confirm the licence applies to the actual material and the repository contributor had authority to license it.
- Store attribution, licence identifier, source URL, source commit, and review status per record.
- Check every linked third-party destination separately; never infer its licence from a catalogue repository.
- Produce a small sample preview and duplicate/content-hash report.
- Obtain Owner approval for the exact sample, source paths, and destination before import.
- Keep imported content separate from bundled Demo data until separately approved for app display.

## 4. Non-actions

- No source repository was modified.
- No course, book, note, code, image, or question content was imported.
- No binary databases or notebooks were downloaded.
- No Kotlin source, app screen, backend, database, or API was changed.
- No Supabase, WordPress, WooCommerce, or SaaS work was added.
- This step adds only an audit document and the existing Android workflow branch filter.
