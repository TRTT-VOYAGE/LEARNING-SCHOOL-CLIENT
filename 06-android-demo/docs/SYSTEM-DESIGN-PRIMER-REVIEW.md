# System Design Primer — Read-only Source Review

**Review type:** metadata, structure, and licence-boundary review only  
**Review date:** 2026-12-29  
**Repository reviewed:** [TRTT-VOYAGE/system-design-primer](https://github.com/TRTT-VOYAGE/system-design-primer)  
**Reviewed source commit:** `ae9bbd7b02d90b9866215de185217d33f39ab733`  
**README blob:** `9e2cdb88dec86c34c9b49b657f5629a1866c6976`

## 1. Finding

This repository is a substantial system-design learning guide and interview-preparation index, not a dedicated MCQ bank. Its README organizes learning material into topic summaries, a study guide, interview approach, system-design interview questions with solutions, object-oriented design questions, and appendices. The guide links to deeper resources and includes references to Anki decks.

**Triage:** conditional candidate for a future *metadata-only topic catalogue* and separately reviewed learning-resource links. It is not approved for copying note bodies, images, diagrams, code, sample solutions, or flashcard deck contents into MCQ Pathshala BD.

## 2. Observed structure and possible catalogue metadata

The README exposes topic headings including:

- Performance vs. scalability
- Latency vs. throughput
- Availability vs. consistency (including CAP theorem)
- Consistency and availability patterns
- DNS, CDNs, load balancers, and reverse proxies
- Application-layer architecture and service discovery
- Relational and NoSQL databases, replication, federation, sharding, and denormalization
- Caching strategies
- Asynchronous processing, message queues, task queues, and back pressure
- TCP, UDP, RPC, and REST
- Security
- Real-world architectures and company engineering resources

A safe future metadata record could contain only:
`topic_id`, `title`, `parent_topic`, `language`, `source_repository`, `source_path`, `source_commit`, `source_url`, `licence_spdx`, `attribution`, `review_status`.

This review does not create records in the app or copy the guide's explanatory prose.

## 3. Licence and attribution boundary

The repository's `LICENSE.txt` states **Creative Commons Attribution 4.0 International (CC BY 4.0)** and identifies **Copyright 2017 Donne Martin**. This is a useful licence signal for material actually covered by that repository licence, subject to preserving attribution, licence notice, and change indication where applicable.

Do not assume the repository licence clears every linked or embedded third-party item:

- Linked articles, videos, websites, and external resources need their own rights review.
- Images and diagrams should be checked individually for provenance and licence.
- Linked Anki `.apkg` decks are separate assets; their contents and contributor provenance require an independent review before any extraction or reuse.
- Code and sample solutions require path-level review before adaptation into app content.

The repository README points to an upstream project lineage and external resources. Before reuse, record the exact file, commit, author/attribution, licence, and any third-party notices that apply to that material.

## 4. Recommended staged use

1. **Allowed for this phase:** record repository identity, commit, README topic headings, licence notice, and outbound source links as audit metadata.
2. **Requires a separate review:** any individual diagram, image, code sample, solution, flashcard deck, or linked resource.
3. **Requires Owner approval:** any import, adaptation, transformation into questions, or activation inside the app. Approval must name the exact source paths and a preview sample.
4. **Not in scope:** downloading or importing binary decks, mirroring external material, building an ingestion pipeline, or changing the frozen Demo screens.

## 5. Import gate and validation checklist

No import is authorized by this document. Before a future import:

- Pin the source commit and exact file paths.
- Verify that the licence covers the specific material and capture attribution.
- Separate first-party repository content from third-party assets and outbound links.
- Preview a small metadata-only sample and report duplicate identifiers/hashes.
- Obtain explicit Owner approval for the exact sample, paths, and destination.
- Keep any approved records separate from bundled Demo questions until separately approved for display.
- Maintain source provenance and a reversible removal manifest.

## 6. Non-actions

- No source repository was modified.
- No source text, code, images, diagrams, solutions, or flashcards were copied into the app.
- No Anki deck or other binary asset was downloaded.
- No content was imported, indexed, cached, or activated.
- No Kotlin, Android UI, backend, database, or API code was changed.
- No Supabase, WordPress, WooCommerce, or SaaS work was added.

**Decision:** retain System Design Primer as a conditional, metadata-first learning-source candidate. It is not an approved content import and is not an MCQ source.
