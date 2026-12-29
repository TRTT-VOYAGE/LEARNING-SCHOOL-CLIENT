# Search Engine — Step 5: Read-only Source Verification

**Status:** Source inspection and metadata-only preview. No source records imported into the app or copied into its dataset.
**Reviewed:** 2026-12-29
**Branch:** `feat/search-source-verification`
**Owner approval:** Still required before any ingestion or app-facing activation.

## 1. Bengali free-programming-books catalogue

Repository: [TRTT-VOYAGE/free-programming-books](https://github.com/TRTT-VOYAGE/free-programming-books)
Reviewed path: `books/free-programming-books-bn.md`
Reviewed file blob: `20401ad40e82a8171bbed85a76f53efed8894aa5`
Repository licence file: `LICENSE` (CC BY 4.0; reviewed text begins “Attribution 4.0 International”).

### Metadata-only sample preview

The following is a small human-readable preview of catalogue entries, not an app import:

| Title | Listed author | Listed resource type / subject | Source catalogue path |
|---|---|---|---|
| Dynamic Programming Book «ডাইনামিক প্রোগ্রামিং বই» | Tasmeem Reza, Mamnoon Siam | PDF / Algorithms | `books/free-programming-books-bn.md` |
| বাংলায় C প্রোগ্রামিং ল্যাঙ্গুয়েজ শেখার কোর্স | Jakir Hossain, et al. | Course / C | same |
| ডাটা সাইন্সের হাতেখড়ি | Fazle Rabbi Khan | GitBook / Data Science | same |
| বাংলায় গোল্যাং (golang) টিউটোরিয়াল | Shafquat Mahbub | Tutorial / Go | same |

**Decision:** Catalogue-listing metadata may be evaluated for a later metadata-only import under CC BY 4.0, subject to required attribution and review. The repository licence does not automatically license the linked books, courses, PDFs, or websites. Each destination resource needs its own rights check before copying, caching, excerpting, or redistributing any content. For now, keep outbound URLs as links only and do not fetch or mirror the linked materials.

## 2. Computer-science flashcards

Repository: [TRTT-VOYAGE/computer-science-flash-cards](https://github.com/TRTT-VOYAGE/computer-science-flash-cards)
Reviewed files:
- `README.md`, blob `0559537af3123b81d9280dd2973f931036fb961c`
- `license.md`, blob `3b7b82d0da2db857eda1a798dbd908ea136f07b5`
- `data/schema.sql`
- Root database files: `cards-jwasham.db`, `cards-jwasham-extreme.db`, `cards-empty.db`

The repository contains a CC BY-SA 4.0 licence file. Its README explicitly describes the JWasham card sets as another person's set, and says the larger “extreme” set contains 1,792 cards. The reviewed schema has `front`, `back`, `type`, and a personal `known` study-state flag. It is a flashcard schema, not an MCQ schema.

**Decision: NOT READY — exclude all card database content from import.** A repository-level licence file alone is insufficient to establish that the repository maintainer had authority to relicense third-party card text. The README's attribution to another author makes provenance/rights verification essential. The binary database contents have not been sampled or copied. Do not import `cards-jwasham.db`, `cards-jwasham-extreme.db`, or any `known` state. Reconsider only after documented rights evidence from the relevant content owner and a human-reviewed sample.

## 3. Source decision matrix

| Source | What can safely proceed now | What remains blocked |
|---|---|---|
| Bengali books catalogue | Catalogue metadata review; outbound links only; attribution retained | Copying linked resource contents; claiming linked resources are CC BY 4.0 |
| Flashcard repository | Schema-level mapping discussion only | Any card text/database import until third-party provenance and licence authority are documented |
| Existing bundled Demo MCQs | Continue current local search only | No replacement or extension from unapproved repositories |

## 4. Import gate and next implementation boundary

No app model, API, database, or import pipeline is added in this step. No source data is copied into `06-android-demo`.

Before a future import PR:
1. Owner must approve the exact repository and paths.
2. Confirm licence authority and per-resource terms; preserve attribution.
3. Produce a small sample preview, source commit/blob references, and duplicate report.
4. Obtain explicit Owner approval for that exact sample and destination.
5. Import only the approved records with a reversible manifest and tests.

## 5. Validation and non-actions

- Reviewed source text, catalogue listing, licence text, README, and SQL schema through GitHub's read-only API.
- No binary database was downloaded or opened.
- No external repository was modified.
- No source records were imported, indexed, cached, or activated in the Android app.
- No Supabase/backend, WordPress, WooCommerce, or SaaS work was added.
- No frozen Demo screen or Kotlin source was changed.
- All new documentation is under `06-android-demo/docs/`; the only root-level change is the existing Android workflow's branch filter.
