🔥🦅👑💎🤖🦅🔥
# IQRA — THE QURAN (4) + ONE AYAH (26)

**Subtitle:** The Living Architecture of IQRA  
**Owner:** ABU TAHER  
**Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`  
**Status:** DRAFT — planning blueprint; not a production or implementation authorization  
**Date:** 2027-01-02  
**Batch ID:** `IQRA-MASTER-001`  
**Feature ID:** `IQRA-0014`  
**Work Package ID:** `IQRA-0014-WP01`  
**Parent / permanent ledger:** Mother PR [#53](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/53) — OPEN / DRAFT / UNMERGED

> **BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

---

## 1. Executive vision

**IQRA — THE QURAN (4) + ONE AYAH (26)** is the long-term vision for a trustworthy, accessible, free-to-read Quran learning environment: a complete digital world organised around reading, learning, careful source handling, human understanding and honest evidence.

“Second World” is a product vision metaphor. It does not claim religious authority, replace the Mushaf, replace qualified scholars, or create a new religious source. The Qur'an remains the source; IQRA is a technology and learning environment intended to help people access and study it responsibly.

IQRA must grow from a reliable offline reader into a coherent ecosystem without sacrificing the qualities that made its first milestone meaningful:

- Quran text integrity before feature growth.
- Free and dependable reading, including offline use.
- Clear separation between source text, presentation, translations, notes and interpretations.
- Human review for claims that require human understanding.
- Privacy, accessibility and low-bandwidth usability.
- Every claim about progress backed by repository evidence.

The vision is ambitious; every implementation step remains bounded, reviewed, tested and separately authorized.

## 2. Mission and outcomes

### Mission

Make the Qur'an easier to access and study through a dependable, free, privacy-respecting digital experience while preserving source provenance and the distinction between software validation and human verification.

### Intended outcomes

1. **Read:** open any Surah and navigate its Ayahs with a clear, legible reading experience.
2. **Access:** keep the core reading experience available without a network after the required first installation/cache step.
3. **Trust:** show source edition, provenance, notices and verification state honestly.
4. **Learn:** support structured reading and personal learning without presenting generated or unreviewed content as authoritative.
5. **Remember:** allow future, explicitly approved personal progress tools without silently collecting or transmitting reading history.
6. **Reference:** provide clear external references while explaining that external links require connectivity.
7. **Improve:** evolve through small, independently reviewable work packages with reproducible tests and visible evidence.

## 3. Verified baseline — 2027-01-02

The following are recorded repository facts, not future promises:

- IQRA Offline Mode was merged in PR [#298](https://github.com/TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM/pull/298).
- The static Progressive Web App contains **114 Surahs and 6,236 Ayahs**.
- The reader can reopen the cached Quran content offline after the initial load and service-worker installation.
- Each Surah has a Quran.com reference link. The reference is external and is not expected to open offline.
- The Arabic source artifact is Tanzil Uthmani 1.1, pinned at 1,396,684 bytes and SHA-256 `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`.
- The build preserves the source Arabic strings; presentation splitting of the opening Basmala does not replace the source text.
- The Tanzil notice is retained and included for offline attribution.
- The PWA includes 192px and 512px install icons and precaches them.
- Browser-based offline validation passed in CI; this is not the same as a manual installation test on every physical Android/iOS device.
- All Ayah records remain `verification.verified=false`. Automated structural checks and offline reading do not constitute human Quran verification.
- No backend, account, payment, telemetry or network-dependent Quran API is required by the current offline reader.

**Truth boundary:** do not report all 114 Surahs as human-verified, personally read or understood. The verified baseline is a software/content-delivery milestone, not a religious or personal-completion claim.

## 4. Product principles

### 4.1 Quran text integrity first

- Preserve the pinned source text exactly.
- Never silently rewrite, normalise, transliterate or “correct” Arabic source strings.
- Keep source edition, source hash, canonical Surah/Ayah coordinates and attribution with the content.
- Any source change requires a separately reviewed provenance decision and reproducible comparison.

### 4.2 Separate data from presentation

Maintain distinct fields/layers for:
- Original Arabic source text.
- Presentation-only display transformations.
- Translations, each with its own translator, edition, licence and provenance.
- Transliteration, where separately approved and attributed.
- Tafsir or explanatory material, with named source and qualified review.
- User notes and learning reflections, which must never be represented as Quran text.

### 4.3 Human verification is not automation

- CI can validate file shape, keys, counts, hashes, boundaries and deterministic rules.
- CI cannot certify meaning, recitation, tafsir, fiqh or a person's understanding.
- New Ayah records start with `verified=false`.
- Only the documented human-review process may promote a record to verified, with reviewer, date and evidence.
- Never infer verification from a merged PR, successful test, source download or reading progress counter.

### 4.4 Free access and offline resilience

The core Quran reading experience should remain free. The offline reader must not depend on paid accounts, a subscription, a server response or an always-on connection.

### 4.5 Privacy by default

Do not collect, upload or expose personal reading history, notes, identity, location or device data by default. Any future sync, account or analytics feature requires a separate privacy and security specification and explicit Owner authorization.

### 4.6 Human dignity and humility

IQRA is a learning aid, not a religious authority. It must not issue fatwas, claim scholarly consensus without evidence, or imply that an AI system has completed a person's reading, understanding or worship.

## 5. Scope and explicit non-goals

### In the long-term IQRA vision

- Quran reader and Surah/Ayah navigation.
- Offline reading and reliable content updates.
- Search and navigation tools with tested Arabic handling.
- Source and edition information.
- Personal bookmarks, reading plans and progress tools, only when privacy-preserving behaviour is specified.
- Optional learning aids whose sources, licences and review state are visible.
- Accessibility, multilingual interface and carefully sourced translations.
- Transparent correction, review and release processes.

### Not authorized by this blueprint

This document alone does **not** authorize:
- A backend, database, user accounts, cloud sync or telemetry.
- Subscriptions, advertisements, paid access or payment processing.
- Multi-tenant SaaS or CRM/ERP expansion.
- AI-generated tafsir, fatwa, Quran translations or unreviewed religious answers.
- Automatic promotion of `verified=false` to `true`.
- Bulk Quran text replacement, source switching or silent normalisation.
- Audio/recitation distribution without source, rights, licence and quality review.
- External API integration, production deployment, app-store publication or release.
- Any change to Mother #53's protected OPEN / DRAFT / UNMERGED status.

Each item needs its own bounded scope, acceptance criteria, risk review, tests and required Owner authorization.

## 6. System architecture

The architecture is deliberately layered so the source text remains independent from the reader interface.

### Layer A — Canonical content and provenance

- Pinned source artifact and source-evidence record.
- Canonical Surah/Ayah identity.
- Immutable source Arabic string.
- Per-record source edition and content hash.
- Verification state and human-review evidence.
- Separate attribution/licence notices.

### Layer B — Build and validation pipeline

- Deterministic corpus builder.
- Source-size and SHA-256 preflight.
- Surah/Ayah boundary and count checks.
- Unique-key and schema validation.
- Basmala boundary/presentation checks.
- Generated reader dataset.
- Reproducible build and regression tests.

A source mismatch must fail closed; no partial or guessed corpus may be emitted.

### Layer C — Reader application

- Static web/PWA shell.
- Surah index and reading view.
- Clear Arabic typography and responsive layout.
- Navigation that preserves canonical Surah/Ayah coordinates.
- Accessible controls and keyboard/screen-reader semantics.
- Optional learning tools introduced only through separate approved work.

### Layer D — Offline delivery

- Service-worker-controlled application shell and corpus cache.
- Versioned cache names and safe update strategy.
- Offline recovery and clear cache/update status.
- Attribution notice available offline.
- External references labelled as external and connectivity-dependent.

### Layer E — Optional future services

Accounts, synchronisation, server APIs, audio delivery or shared learning services are future possibilities only. They are outside the current offline-only baseline and require independent architecture, privacy, security, cost and authorization decisions.

## 7. Quran content and verification contract

Every Ayah record must preserve a stable canonical coordinate: Surah number and Ayah number.

Minimum provenance expectations for future corpus work:
- Source edition and version.
- Exact source URL or committed source-artifact reference.
- Source artifact SHA-256.
- Canonical `SSS:AAA` coordinate.
- Arabic text hash.
- Source-specific metadata needed to reproduce extraction.
- Verification object with explicit state.
- Human-review evidence when verification is promoted.

### Verification lifecycle

1. **UNVERIFIED** — default state; no human verification claim.
2. **SOURCE-CHECKED** — source bytes/hash and deterministic extraction were checked. This is not semantic human verification.
3. **HUMAN-REVIEW-PENDING** — a reviewer has been assigned or review requested; still unverified.
4. **HUMAN-VERIFIED** — only after the authorised human review process records reviewer, date and evidence.
5. **REVIEW-REOPENED** — a discrepancy or source change requires review again.

A state transition must be explicit, auditable and limited to the approved verification fields. Automated jobs must never self-certify human review.

### Basmala and source-specific forms

Preserve the current source-specific rules:
- Al-Fatihah 1:1 is itself the Basmala Ayah.
- At-Tawbah (Surah 9) has no separate opening Basmala.
- The other 112 Surahs display the opening Basmala separately according to the current reader contract.
- Any presentation-only split must leave the canonical source string unchanged.
- Source-specific spelling variants must be preserved, not “fixed” by generic string replacement.

## 8. Offline-first product contract

The current PWA is the reference baseline for offline behaviour.

Required behaviour for future changes:
- A first online visit installs/activates the service worker and caches the application shell, complete supported Quran dataset and attribution notice.
- After successful installation, the reader can reopen and navigate the cached Surahs without a network.
- Cache updates must be versioned and must not strand the user with a partial corpus.
- If an update fails, retain the last known-good cached reader.
- Show a clear offline/online state without blocking reading.
- Do not imply that Quran.com links, external translations or external media are available offline unless they are separately licensed and actually cached.
- Do not silently erase bookmarks or user-created notes during cache upgrades.

The offline guarantee applies only to content actually included and validated in the installed cache. Browser storage eviction and first-install connectivity remain platform limitations and must be explained accurately.

## 9. Reader experience and learning journey

### Core reading journey

1. Open IQRA.
2. Browse the 114-Surah index.
3. Select a Surah.
4. Read the Ayahs in canonical order.
5. Navigate without losing the current location.
6. View source/edition and verification information where available.
7. Follow an external reference when connected.

### Future experience areas — proposals, not implemented claims

- Search by Surah, Ayah and supported text fields.
- Bookmarks and last-read position.
- Personal reading plans and optional reminders.
- Reading progress that distinguishes opened, personally marked read and human-reviewed content.
- Notes kept separate from Quran text.
- Carefully sourced translations and audio, each with independent provenance and licence.
- Accessibility settings for font size, contrast, layout and assistive technology.

No progress feature may claim that opening a page proves reading, understanding or completion.

## 10. Accessibility, language and performance

- Arabic must render right-to-left with correct shaping and legible line spacing.
- Surah/Ayah labels must remain understandable to assistive technologies.
- Controls must be keyboard accessible and have visible focus.
- Colour must not be the only carrier of status.
- Layout must adapt to small phones, tablets and desktop screens.
- The reader should remain usable on low-cost devices and constrained networks.
- Interface localisation may be multilingual, but every translation must be reviewed as interface copy.
- Quran translations are separate attributed works; never present a translation as the original Arabic text.
- Performance budgets and supported browser/device matrices must be defined before each major implementation wave.

## 11. Security, privacy and operational resilience

- Keep the current static, no-account baseline unless a separate Owner-approved design changes it.
- Use least privilege for repository and automation access.
- Do not place secrets, personal notes or user data in source control.
- Treat imported content and external references as untrusted until their provenance and licence are reviewed.
- Validate all generated data before publication.
- Use fail-closed behaviour for source mismatch, schema errors and incomplete cache generation.
- Preserve a last-known-good reader build where technically possible.
- Record security/privacy risks and their disposition in the relevant work package.

## 12. Feature identity and growth model

IQRA has its own identity namespace, separate from the DAI 5,000-slot namespace.

- **Initiative:** `IQRA-001`.
- **Master Blueprint feature:** `IQRA-0014`.
- **Work package:** `IQRA-0014-WP01`.
- **Batch:** `IQRA-MASTER-001`.
- Surah/corpus work retains its own existing IQRA Feature IDs and Work Package IDs.
- Never remap an IQRA ID to a DAI Slot or silently renumber existing records.
- Feature IDs identify work; they do not prove implementation, reading, review or verification.

Growth is based on meaningful, independently reviewable outcomes—not PR count. Every work package needs one distinct outcome, bounded paths, non-goals, dependencies, acceptance criteria, tests, evidence and a parent link. No empty, duplicate or speculative PRs.

## 13. Roadmap — proposed sequence

The phases below are a planning sequence, not blanket implementation authorization.

### Foundation — completed baseline

- 114-Surah inventory and progress accounting.
- IQRA GitOps and content validation foundations.
- Pinned Tanzil source evidence and reproducible corpus pipeline.
- Offline PWA reader with 114 Surahs / 6,236 Ayahs.
- Offline browser proof and Quran.com reference links.
- All Ayah records remain `verified=false`.

### Phase 1 — Blueprint and governance

- Approve this Master Blueprint.
- Maintain a versioned decision log and IQRA feature register.
- Define the review workflow for source discrepancies and verification promotion.
- Preserve the exact mirrored blueprint in Mother #53 with hash evidence.

### Phase 2 — Reader quality

Proposed: manual device/browser test matrix, Arabic typography review, accessibility audit, offline cache recovery tests, update/rollback behaviour and navigation usability.

### Phase 3 — Discovery and navigation

Proposed: search, Surah/Ayah jump, bookmarks and last-read position, each with deterministic tests and privacy review.

### Phase 4 — Personal learning tools

Proposed: reading plans, private notes and progress indicators. No cloud sync or account system is implied.

### Phase 5 — Reviewed learning resources

Proposed: translations, transliteration, audio and explanatory resources only after source, rights, attribution, accuracy and review gates are defined.

### Phase 6 — Wider access

Proposed: additional language interfaces, improved accessibility, install guidance and platform compatibility. Each release must preserve free core reading and offline reliability.

Phase order may change only through a dated Owner decision. A future phase does not become active merely because it appears in this document.

## 14. Test and evidence strategy

Every implementation PR must identify the exact head SHA and record relevant checks.

### Corpus and provenance tests

- Pinned source size and SHA-256 match.
- Expected 114 Surahs and 6,236 Ayahs for the current corpus.
- Canonical Surah/Ayah keys and bounds.
- No duplicate or missing Ayah coordinates.
- Arabic source text and hashes preserved.
- Basmala boundary rules pass.
- Tanzil notice remains present and unchanged where required.
- New Ayah records default to `verified=false`.

### Reader and offline tests

- Application shell builds.
- Reader opens and renders all supported Surahs.
- Service worker controls the page after installation.
- Offline browser can reopen and navigate all cached Surahs.
- Cache update failure does not destroy the last known-good content.
- External reference links are not misreported as offline resources.
- Install manifest and icon declarations are valid.

### Human review

Manual review is separately recorded for:
- Arabic rendering and reading usability.
- Physical-device installation where claimed.
- Accessibility with representative assistive technology.
- Source discrepancies and any verification promotion.
- Licence and attribution changes.

A test that was not run must be marked **NOT TESTED**. A human review that has not occurred must be **NOT VERIFIED**. Skipped or stale CI is not PASS.

## 15. Release and change management

- A merged PR is not automatically a deployment or release.
- Deployment, publication, app-store submission and production activation require separate authorization.
- Each release must identify source version, corpus hash, build commit, test evidence, attribution notices and known limitations.
- Keep a readable change log.
- Use staged, reversible changes for service-worker cache migrations.
- Preserve a known-good release path and document rollback behaviour.
- Never remove or rewrite historical verification evidence; corrections are append-only and traceable.

## 16. Governance and the Mother Mirror

### Source of truth

The `IQRA — THE QURAN (4) + ONE AYAH (26)` file in PR #299 is the canonical source document for this blueprint.

### Mother #53 mirror — deferred and protected

Mother PR #53 is the permanent planning ledger and must remain **OPEN / DRAFT / UNMERGED**. It must not be merged, closed, marked ready, enabled for auto-merge, retargeted or modified by AI.

The earlier mirror authorization recorded in this document's Section 19 was superseded by the Human Owner's later 2027-01-02 instructions for System Update 7 / Sections 29 and 30: Mother #53 and its branch must remain untouched, including no read, write, comment, retarget or status change during this work. The later, narrower instruction controls.

Therefore:
- No byte-identical Mother mirror update is authorized in this PR's current scope.
- The previous exact comparison at PR #299 head `1f8fc577afde0cefc5079f5daf9eb4a727c538d9` found different Git blob SHAs: canonical `35834d0c7fcbf4918c5f2005e3a405118d51783b`; Mother copy `324ece573d76feba986ad35aa14d2d97c2dd91e0`. The mirror is **NOT SYNCHRONIZED**. No later Mother read is implied by this record.
- Do not claim that Mother #53 contains the complete current blueprint or that the mirror is synchronized.
- Any future Mother mirror or ledger write requires Gist read-back/reconciliation, a separate explicit Owner instruction naming the exact permitted file/path/action, a fresh check of Mother protection, and all applicable repository gates. Until then, leave Mother #53 untouched and report the mirror as **DEFERRED / BLOCKED**.

A matching Git blob SHA, if a future operation is separately authorized, proves byte-identical file content only; it does not prove semantic correctness, review or approval.

## 17. Definition of done for this blueprint work package

- The canonical document exists at `docs/iqra/IQRA-MASTER-BLUEPRINT.md` in a Draft PR targeting `main`.
- The IQRA feature register identifies this work package without changing existing IDs and reports live PR states accurately.
- Mother #53 remains OPEN / DRAFT / UNMERGED and untouched.
- The Mother mirror status is explicitly **NOT SYNCHRONIZED / DEFERRED** under the later Owner no-touch instruction; it is not represented as a completed deliverable of this PR.
- Any future mirror write is a separate Owner-authorized task after the Gist and protection gates in Section 16 are satisfied.
- CI results are reported against the exact final Draft PR head.
- Review comments, GitHub review states and any approval evidence are described accurately; COMMENTED is not labelled APPROVED.
- No product code, runtime, Quran text, verification flags, deployment, release or production service is changed by this documentation-only work package.

## 18. Open decisions for the Owner

These remain undecided until the Owner records a specific decision:
- Which proposed reader/navigation feature should be next.
- Whether bookmarks and progress remain device-local.
- Which translations, if any, may be included and under what licences.
- Whether audio is in scope and which rights-cleared source may be used.
- Which physical devices and browsers form the supported manual test matrix.
- Whether any future account, sync or backend is ever desirable; none is part of the current baseline.

## 19. Decision and evidence log

- **2027-01-02 — Blueprint name updated by Owner:** `IQRA — THE QURAN (4) + ONE AYAH (26)`. The framework has two tiers: four Quran-wide dimensions and 26 unchanged per-Ayah dimensions.
- **2027-01-02 — Draft PR authorized:** create as Draft; do not merge.
- **2027-01-02 — Mother mirror authorized:** preserve all previous Mother content and protected status; add the complete byte-identical IQRA blueprint mirror.
- **2027-01-02 — Later Owner instruction supersedes the earlier mirror authorization:** for the subsequent System Update 7 / Sections 29–30 work, Mother #53 and its branch must remain untouched. No read, write, comment, retarget or status change is authorized in that work. The earlier mirror operation is therefore deferred; the canonical/mirror mismatch must be reported as NOT SYNCHRONIZED, never silently treated as complete.
- **Verification boundary:** current corpus remains `verified=false`; this blueprint does not promote any Ayah.

---

**IQRA হইবো আরেকটা দুনিয়া।**

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**

## 20. IQRA — THE QURAN: 4 GLOBAL DIMENSIONS

**তলা ১ — পুরো কুরআনের জন্য একক গবেষণা স্তর।** এই চারটি মাত্রা সম্পূর্ণ কুরআন, সূরা বা কুরআন-ব্যাপী গবেষণার জন্য প্রযোজ্য। এগুলো প্রতি আয়াতের ২৬টি মাত্রার মধ্যে পুনরাবৃত্তি করা যাবে না। কোনো নির্দিষ্ট আয়াতের ক্ষেত্রে প্রাসঙ্গিক ফলাফল উল্লেখ করা যেতে পারে, কিন্তু একই গবেষণা প্রতিটি আয়াতে আলাদা করে কপি করা যাবে না.

1. **ওহীর ইতিহাস ও অবতরণের স্থান:** ওহী অবতরণের ধারাবাহিক ইতিহাস, মক্কি/মাদানি শ্রেণিবিন্যাস, অবতরণের স্থান এবং কুরআন সংকলনের ইতিহাস—নির্ভরযোগ্য সূত্র, মতভেদ ও অনিশ্চয়তা স্পষ্ট করে।
2. **নাসিখ-মানসুখ:** কুরআন-ব্যাপী নাসিখ-মানসুখ সম্পর্কিত গবেষণা; সংজ্ঞা, পদ্ধতি, দলিলের মান এবং আলেমদের মতভেদ নিরপেক্ষভাবে উপস্থাপন করতে হবে। কোনো বিতর্কিত মতকে সর্বসম্মত বা চূড়ান্ত বলা যাবে না।
3. **আয়াত-আয়াত সংযোগ জাল:** পুরো কুরআনের আয়াতগুলোর পারস্পরিক সম্পর্কের যাচাইকৃত নেটওয়ার্ক; প্রতিটি সংযোগের ধরন (শব্দগত, বিষয়গত, প্রসঙ্গগত বা তাফসির-সমর্থিত), দিক, সূত্র ও যাচাই-অবস্থা নথিবদ্ধ করতে হবে।
4. **বিজ্ঞান ও বাস্তব ব্যবহার:** কুরআন-ব্যাপী প্রাসঙ্গিক বৈজ্ঞানিক ও বাস্তব প্রয়োগের গবেষণা; কেবল নির্ভরযোগ্য প্রমাণসহ। জোর করে বৈজ্ঞানিক মিল তৈরি করা, পর্যবেক্ষণকে আয়াতের নিশ্চিত অর্থ বা নিশ্চিত বৈজ্ঞানিক পূর্বাভাস বলা নিষিদ্ধ.

### Global-layer বাধ্যতামূলক নীতি

- চারটি Global Dimension-এর গবেষণা কুরআন-স্তরে একবার সংগঠিত হবে; একই বিষয় ১–২৬ আয়াত-স্তরের তালিকায় যোগ করা বা প্রতিটি আয়াতে পুনরাবৃত্তি করা যাবে না।
- কোনো আয়াতের ২৬ Dimensions-এ ১৬ নম্বর **কুরআনের সঙ্গে সম্পর্ক** প্রাসঙ্গিক আন্তঃআয়াত রেফারেন্স দিতে পারে; সেটি Global আয়াত-আয়াত সংযোগ জালের পূর্ণ গবেষণা পুনরাবৃত্তি করবে না।
- Global research-এর প্রতিটি দাবি নির্ভরযোগ্য সূত্র, প্রমাণের মান, মতভেদ এবং যাচাই-অবস্থা সহ দেখাতে হবে।
- নির্ভরযোগ্য প্রমাণ না থাকলে স্পষ্টভাবে লিখতে হবে: **“নির্ভরযোগ্য প্রমাণ পাওয়া যায়নি।”**

## 21. ONE AYAH, 26 DIMENSIONS OF STUDY


**মূল লক্ষ্য:** পবিত্র কুরআনের প্রতিটি আয়াতকে বিশুদ্ধভাবে সংরক্ষণ, যাচাই, বিশ্লেষণ, বোঝা এবং জীবনে প্রয়োগ করার জন্য একটি প্রমাণভিত্তিক অধ্যয়ন-পদ্ধতি তৈরি করা।

**মূলনীতি:** কুরআনের কোনো আয়াতের আরবি পাঠ, শব্দ, অক্ষর, হরকত বা ক্রম নিজের ইচ্ছায় পরিবর্তন করা যাবে না।

### প্রথম অংশ: আয়াতের সত্যতা ও বিশুদ্ধতা

1. **মূল আরবি পাঠ:** অক্ষর, শব্দ, হরকত ও আয়াতের ক্রম।
2. **উৎস যাচাই:** নির্ভরযোগ্য মুসহাফ ও কুরআন উৎসের সঙ্গে তুলনা।
3. **আয়াত নম্বর:** সূরা, আয়াত নম্বর ও অবস্থান যাচাই।
4. **কিরাআত:** স্বীকৃত কিরাআতের পার্থক্য থাকলে নির্ভরযোগ্য সূত্রসহ উল্লেখ।
5. **পাঠের নির্ভুলতা:** তাজবিদ, মাখরাজ ও উচ্চারণের নিয়ম।

### দ্বিতীয় অংশ: ভাষা ও অর্থ বিশ্লেষণ

6. **শব্দে শব্দে অর্থ:** প্রতিটি আরবি শব্দের অর্থ।
7. **শব্দের মূল:** Root letters ও শব্দের উৎপত্তি।
8. **সরফ:** শব্দের গঠন ও রূপান্তর।
9. **নাহু:** বাক্যের ব্যাকরণ ও শব্দের পারস্পরিক সম্পর্ক।
10. **বালাগাহ:** ভাষার সৌন্দর্য, অলংকার ও প্রকাশভঙ্গি।
11. **অনুবাদ তুলনা:** একাধিক নির্ভরযোগ্য অনুবাদের তুলনা।
12. **মূল বক্তব্য:** আয়াতটি কী বলছে এবং কী বলছে না।

### তৃতীয় অংশ: প্রমাণ ও ব্যাখ্যা

13. **শানে নুযুল:** অবতরণের প্রেক্ষাপট—প্রমাণ পাওয়া গেলে।
14. **তাফসির:** প্রাচীন ও স্বীকৃত তাফসিরগ্রন্থের ব্যাখ্যা।
15. **হাদিসের সম্পর্ক:** সহিহ হাদিসে আয়াতটির ব্যাখ্যা বা উল্লেখ।
16. **কুরআনের সঙ্গে সম্পর্ক:** অন্য আয়াতের সঙ্গে বিষয়গত ও অর্থগত সম্পর্ক।
17. **মতপার্থক্য:** আলেমদের ব্যাখ্যায় মতভেদ থাকলে তা নিরপেক্ষভাবে উল্লেখ।

### চতুর্থ অংশ: শিক্ষা, প্রমাণ ও বাস্তব প্রয়োগ

18. **জীবনের শিক্ষা:** আয়াত থেকে কী শিক্ষা পাওয়া যায়।
19. **কাজে প্রয়োগ:** পরিবার, সমাজ, চরিত্র ও দৈনন্দিন জীবনে কীভাবে প্রয়োগ করা যায়।
20. **প্রমাণভিত্তিক শিক্ষা:** প্রতিটি শিক্ষার পক্ষে মূল আয়াত, প্রাসঙ্গিক আয়াত, হাদিস বা স্বীকৃত আলেমের ব্যাখ্যা দিয়ে প্রমাণ উপস্থাপন।

### পঞ্চম অংশ: স্মরণ, শ্রবণ, প্রার্থনা ও ব্যক্তিগত অনুশীলন

21. **মুখস্থ ও পুনরাবৃত্তি:** কৌশল, আবার পড়ার সময়।
22. **শোনা ও অনুসরণ:** তিলাওয়াত, ওয়াকফের চিহ্ন।
23. **দোয়া ও আল্লাহর নাম:** আয়াতে থাকলে, অর্থসহ।
24. **স্থান-কাল-ব্যক্তি:** জায়গা, সময়, কার কথা।

### ষষ্ঠ অংশ: ব্যক্তিগত নোট ও ভুল সংশোধন

25. **আমার খাতা:** ব্যক্তিগত প্রতিফলন ও আমলের diary।
26. **ভুলের খাতা:** পড়ার ভুল লিখা রাখা।

### বাধ্যতামূলক অধ্যয়ন নীতি

- ২৬টি মাত্রা প্রতিটি আয়াতের ক্ষেত্রে প্রযোজ্য ধরে নেওয়া যাবে না; প্রযোজ্য নয় বা প্রমাণ অনুপস্থিত হলে তা স্পষ্টভাবে লিখতে হবে।
- কোনো তথ্য, শানে নুযুল, হাদিস, কিরাআত বা তাফসির বানিয়ে লেখা যাবে না।
- মূল আরবি পাঠ, অনুবাদ, তাফসির, ব্যক্তিগত প্রতিফলন ও আমলের নোট আলাদা রাখতে হবে।
- মুখস্থ, পুনরাবৃত্তি, শ্রবণ ও ব্যক্তিগত ডায়েরির তথ্য ব্যবহারকারীর নিজস্ব অনুশীলন; এগুলোকে কুরআনের পাঠ বা যাচাইয়ের প্রমাণ হিসেবে দেখানো যাবে না।
- ভুলের খাতায় ভুল নথিবদ্ধ করা যাবে; কিন্তু সংশোধনের সময় নির্ভরযোগ্য পাঠ ও যোগ্য শিক্ষকের সহায়তা নিতে হবে।
- প্রতিটি শিক্ষামূলক দাবির পাশে প্রাসঙ্গিক উৎস বা প্রমাণ দিতে হবে।
- কোনো নির্ভরযোগ্য প্রমাণ না থাকলে স্পষ্টভাবে লিখতে হবে: **"নির্ভরযোগ্য প্রমাণ পাওয়া যায়নি।"**

### Verification boundary

- `verified: false` — যাচাই সম্পূর্ণ হয়নি।
- `verified: true` — নির্ধারিত উৎস ও অনুমোদিত যাচাই-প্রক্রিয়া সম্পন্ন হয়েছে।

স্বয়ংক্রিয় সফটওয়্যার পরীক্ষা, মুখস্থ করা, তিলাওয়াত শোনা বা ব্যক্তিগত নোট লেখা—কোনোটিই একা মানবিক আয়াত-যাচাইয়ের বিকল্প নয়। বর্তমান IQRA corpus-এর সব আয়াতের `verified=false` অবস্থা অপরিবর্তিত থাকবে।

### অধ্যয়ন প্রবাহ

`ONE AYAH → 26 DIMENSIONS → SOURCE-BACKED UNDERSTANDING → PERSONAL PRACTICE`


---

## 22. IQRA EXECUTION SYSTEM — ONE AYAH, ONE PR, 26 REAL COMMITS

**Owner instruction — system-first operating contract.** This section governs future Ayah work. It does not start, select, analyse, modify or verify any Ayah. The system and its gates must be understood and accepted before the first Ayah work begins.

### 22.1 One Ayah = One dedicated PR

1. Each individual Ayah receives exactly one dedicated Child PR.
2. That PR must identify the Ayah unambiguously by Surah number/name and Ayah number, and link to this blueprint and Mother #53.
3. Different Ayahs must not be combined into one Child PR.
4. A PR must not be opened as an empty placeholder; its first real dimension commit must contain substantive, reviewable work.
5. The Child PR targets `main` independently. It must not target Mother #53, which remains a permanent OPEN / DRAFT / UNMERGED planning ledger.

### 22.2 Exactly 26 substantive dimension commits per Ayah PR

1. The 26 per-Ayah dimensions in Section 21 are completed in order, with **one distinct commit for each dimension**.
2. A completed Ayah PR therefore contains **26 substantive dimension commits**—not 26 empty commits, not 26 labels, and not one commit containing all dimensions.
3. Each dimension commit must change one or more tracked files with real, reviewable content for that specific dimension. It must include its evidence, sources, references or explicit “not applicable / reliable evidence not found” finding as appropriate.
4. Every commit must have a clear message identifying the Ayah and dimension number/name. The commit-to-dimension mapping must be recorded in the PR body or an auditable PR checklist/ledger.
5. Empty commits, no-op commits, placeholder-only commits, duplicate commits, artificial file churn and commits made only to reach the count are prohibited.
6. If a dimension cannot be completed honestly because evidence is unavailable, the dimension must document that limitation and the source search performed. It must not fabricate a result or silently skip the dimension. The Owner's 26-commit requirement remains; a truthful evidence-limited dimension still needs a substantive record of the limitation and method.

### 22.3 Draft gate — all 26 must be complete

1. The Ayah PR remains **OPEN / DRAFT** while any of the 26 dimension commits is missing, incomplete, unverified or under correction.
2. Do not mark the PR Ready for review before all 26 substantive commits exist and the full PR-level validation is complete.
3. The completion gate checks: exactly 26 mapped dimension commits; all 26 have substantive diffs; source/citation checks pass; Arabic source text is unchanged; verification flags remain truthful; tests and required reviews pass; and no unresolved blocker remains.
4. A count of 26 commits alone is not proof of completion. Review the actual commit diffs and dimension evidence.

### 22.4 Merge policy — preserve all 26 commits

1. Only after the completion gate, required reviews/checks and explicit applicable merge authorization may the Child PR be merged.
2. Merge using GitHub's **merge commit** method only.
3. **Squash merge is prohibited. Rebase merge is prohibited.** Do not rewrite, squash, flatten or discard the 26 dimension commits.
4. After merge, read back the target branch history and prove that the merge commit exists and all 26 individual dimension commits remain separately reachable in the merged history.
5. If GitHub repository settings or platform rules do not permit the required merge-commit method or preservation proof, mark the PR BLOCKED; never silently use another method.

### 22.5 Commit author identity — Owner's verified GitHub email

1. Every one of the 26 dimension commits must have the **Owner's verified GitHub account email** as its commit author email.
2. Before the first Ayah commit, verify the exact email from an authenticated, authoritative GitHub account source or explicit Owner-provided account evidence. Do not infer it from the Owner's display name, profile name, a prior commit, or an unverified email string.
3. For each commit, inspect the raw Git commit metadata and verify `author.name`, `author.email`, commit SHA and GitHub attribution/association. The author email must match the verified Owner email exactly.
4. Record the evidence for the verified email and the 26 commit author checks in the PR evidence ledger. Protect the email as private account information; do not unnecessarily expose it in public documentation, logs or chat.
5. If the Owner's verified email cannot be authoritatively confirmed, or any commit has a different/unverified author email, mark the identity gate **BLOCKED / NOT VERIFIED**. **Do not count that commit toward the required 26** and do not claim Owner authorship or contribution credit.
6. Never rewrite another person's authorship, forge identity, or use an email without evidence that GitHub verifies it for the Owner's account.

### 22.6 Mother #53 index/ledger after every completed Ayah

1. After an Ayah PR completes its 26-dimension work and reaches its authorized final state, a Mother #53 index/ledger update may occur only after the Gist-first reconciliation and separate Owner authorization required by Section 30.6.
2. If separately authorized, the Mother entry is an index only: link the Ayah PR and record the 26 commit SHAs, final PR head, status, checks, author-email gate result and merge commit SHA if merged. Do not copy Ayah text or dimension content.
3. Before any authorized write, re-check Mother #53's protected state, exact permitted branch/path/scope and all repository gates. Preserve all existing Mother content and status.
4. Never claim a mirror is synchronized from matching titles or text previews alone; prove exact Git blob hashes when a mirror comparison is actually authorized.
5. Mother #53 itself remains **OPEN / DRAFT / UNMERGED**. Never merge, close, mark Ready, enable auto-merge or retarget it.
6. Until the Gist and separate authorization gates pass, report the Mother action as **NOT PERFORMED / DEFERRED / BLOCKED**. Do not access or modify Mother #53 under an instruction that requires it to remain untouched.

### 22.7 Ayah verification boundary

1. Every Ayah starts with `verified=false`.
2. `verified=true` is permitted only after the defined human verification process has actually been completed against reliable Quran sources by an appropriately qualified human reviewer, with evidence recorded.
3. Software tests, automated comparisons, AI analysis, commit count, PR approval, merge status, recitation playback or offline availability do not independently qualify as human verification.
4. If human verification has not happened, or its evidence is incomplete, the flag must remain `verified=false`.
5. Never alter the original Arabic Ayah text, letters, harakat or order to force a match. Stop and record any source discrepancy.

### 22.8 Mandatory per-Ayah evidence report

Every Ayah PR must report, at minimum:

- Ayah identity: Surah and Ayah number.
- PR URL, branch, exact head SHA and current Draft/Ready/Merged state.
- A 1–26 dimension-to-commit mapping with each commit SHA and changed-file evidence.
- Proof that all 26 commits contain substantive changes and none is empty/no-op.
- Verified Owner-email evidence status and author-email match result for every commit; do not publish the private email unnecessarily.
- Exact-head CI/check results and required review status.
- Arabic source integrity and `verified=false` / human-verification evidence.
- If merged: merge method, merge commit SHA and read-back proof that all 26 commits remain individually reachable.
- Mother #53 index/ledger status. If a separately authorized Mother update occurred, include the exact authorized path and blob-hash evidence; otherwise state **NOT PERFORMED / DEFERRED / BLOCKED** without claiming synchronization.

**Fail-closed rule:** Missing evidence, a failed check, an unverified author email, a missing dimension commit, an empty/no-op commit, a source discrepancy or an unavailable required merge method blocks completion. Do not lower the standard, count incomplete work, or report PASS without proof.

**Current instruction boundary:** Update the system documentation only. No Ayah has been selected or started by this change. No Ayah corpus, Arabic source, `verified` flag, application code, runtime, deployment or release is changed.

---

## 23. [IQRA GATE] দরজা, কুরআনের ইতিহাস ও সম্মান

**Owner-first, Quran-wide entry gate.** This Gate is the first user-facing destination whenever IQRA opens. It stands above Tier 2 (the 26 per-Ayah dimensions) and must be completed as one coherent Gate work package/PR before any Ayah work begins.

### 23.1 First screen and navigation lock

1. On every fresh IQRA app/site opening, show the **[IQRA GATE] দরজা, কুরআনের ইতিহাস ও সম্মান** screen first.
2. Do not open a Surah, Ayah, search result, bookmark, notification target or restored deep link directly before the Gate. Route all such entry paths to the Gate first.
3. Do not provide a Skip button, hidden bypass, automatic redirect to an Ayah, or persisted “Gate completed” state that bypasses the Gate on a later fresh opening.
4. The Gate must present its complete content before the final action. The action becomes available at the end of the Gate content; reaching the end is a navigation condition, not proof that the user understood or actually read it.
5. The exact final button label is: **“বিসমিল্লাহ, পড়া শুরু করি”**.
6. Only after the user activates that button may IQRA navigate to the ordered index of all **114 Surahs**. The first destination is the Surah index, not a direct Ayah.
7. Keep the 114-Surah index and all subsequent Ayah navigation behind the Gate. Do not count the Gate as a Surah or as an Ayah.

### 23.2 The four Owner Global Dimensions — one Gate, one PR, first

All four Global Dimensions from Section 20 belong together in this single Quran-wide Gate. They are Owner-priority work, precede every per-Ayah task, and must not be split into four separate Global-Dimension PRs or repeated as four new dimensions inside each Ayah.

1. **ওহীর ইতিহাস ও অবতরণের স্থান:** Present the history and chronology of revelation, Makki/Madani context, places of revelation and compilation history with reliable references. Distinguish established evidence, scholarly differences and uncertainty.
2. **নাসিখ-মানসুখ:** Explain the subject, terminology, evidence standards and recognised scholarly differences neutrally. Do not present a disputed classification as unanimous or certain without strong evidence.
3. **আয়াত-আয়াত সংযোগ জাল:** Present the Quran-wide inter-Ayah relationship network with the type of connection, direction where applicable, source and verification status. Do not label an inferred or unreviewed relationship as confirmed.
4. **বিজ্ঞান ও বাস্তব ব্যবহার:** Present only evidence-grounded research and careful practical reflection. Never force a modern scientific match, turn an interpretation into a scientific fact, or claim a verse is a scientific prediction without reliable evidence.

The Gate must contain all four topics as one integrated entry experience. If a claim cannot be supported, say **“নির্ভরযোগ্য প্রমাণ পাওয়া যায়নি”** or clearly mark the uncertainty; do not fabricate content to fill a section.

### 23.3 Allah-এর প্রতি সম্মান ও আদব

The Gate must include a visible, respectful introduction on reverence and adab when approaching the Qur'an, including:

- Begin with humility, sincerity and **Bismillah**; approach the Qur'an with respect and care.
- Preserve the Qur'anic Arabic text exactly. Keep Arabic source text distinct from translation, tafsir, research notes and personal reflection.
- Do not use the Qur'an to make unsupported claims, sensationalise disagreements, mock any person or school, or present AI output as divine authority.
- Make clear that IQRA is a learning and reference aid, not a replacement for the Qur'an, qualified scholars, teachers or responsible human judgement.
- Present differences of scholarly interpretation with fairness and humility; state uncertainty honestly.

### 23.4 TRTTVOYAGE attribution — humble wording

The Gate must visibly credit the source of this introductory respect-and-history experience, without boasting or claiming religious authority. Use this wording, or a meaning-preserving respectful equivalent approved in the same Gate PR:

> “কুরআনের ইতিহাস, সম্মান ও আদবের এই দরজাটি TRTTVOYAGE-এর পক্ষ থেকে বিনয়ের সঙ্গে উপস্থাপন করা হয়েছে। এটি কোনো ধর্মীয় কর্তৃত্ব বা আলেমদের বিকল্প দাবি করে না; কুরআনের প্রতি সম্মান রেখে শেখার একটি সহায়ক প্রবেশপথ মাত্র।”

Do not claim that TRTTVOYAGE owns, controls or speaks on behalf of the Qur'an, revelation, Allah, Islam or the scholarly tradition.

### 23.5 Gate PR and release lock

1. The four Global Dimensions and the Gate experience must be delivered together as **one first Gate PR**. The current Gate specification is recorded in PR #299; the Gate implementation must remain a single coherent PR and must include all four Global Dimensions, the adab/attribution content, the first-screen navigation lock and the exact start button.
2. **No Ayah Child PR may be created, started or submitted before the Gate PR is merged.** Do not open placeholder Ayah PRs while the Gate is Draft, open, blocked or unmerged.
3. **IQRA must not be published or released before the Gate PR is merged.** This is a hard prerequisite, not a suggestion.
4. A documentation/specification merge alone does not prove that the user-facing Gate has been implemented. Before any actual publication/release, the first-screen behavior, all four Global Dimension sections, the adab/attribution wording, the no-bypass navigation and the 114-Surah transition must have implementation and exact-head test evidence. No release is implied by a PR merge.
5. The Gate PR must remain Draft until its complete scope is implemented, reviewed and tested. Use the repository's permitted merge method and all required GitHub protections; never bypass checks or human review.
6. The Gate is the prerequisite parent for the later one-Ayah/one-PR sequence in Section 22. The 26 dimension commits apply to each subsequent Ayah PR, not to the single four-Global-Dimension Gate PR.

### 23.6 Acceptance evidence

The Gate PR must provide evidence for all of the following:

- First-open and fresh-reopen behavior displays the Gate before any Surah/Ayah content.
- Direct Ayah URLs, search, bookmarks, notifications and restored navigation cannot bypass the Gate.
- The four Global Dimensions are present together in the same Gate PR and have source/evidence and uncertainty labels.
- Adab and the humble TRTTVOYAGE attribution are visible and accurately worded.
- The exact **“বিসমিল্লাহ, পড়া শুরু করি”** action is available only after the Gate content's end and opens the 114-Surah index.
- All 114 Surahs are reachable from that index; no Ayah is the initial post-Gate destination.
- No Ayah PR has been started before the Gate merge.
- No public publication/release occurs before the Gate merge and implementation acceptance checks.

**Fail-closed rule:** If any required Global Dimension, respectful content, attribution, navigation lock, transition, source evidence or acceptance test is missing or unverified, the Gate is incomplete. Keep the Gate PR Draft and keep Ayah work and IQRA publication blocked.

**Current instruction boundary for System Update 2:** This update adds the Gate system specification only. It does not implement the user interface, publish IQRA, start any Ayah PR, change Quran Arabic source text or change any Ayah verification flag. All Ayah verification flags remain false.

---

## 24. FREE, LAYERED QURAN TEXT — EVERY SURAH, EVERY AYAH

**Owner requirement:** Every Surah and every Ayah is available to every reader free of charge, in the same fixed reading order, both online and offline. This is a system/display/data contract only; this section does not create, import or verify any new transliteration or translation content.

### 24.1 Mandatory display order

For every Ayah in every Surah, display the following five layers in this exact order:

1. **Arabic original text** — first and visually primary, in a large, highly readable Arabic font. Preserve the authoritative source text byte-for-byte/codepoint-for-codepoint as stored by the approved Quran source; never rewrite, normalize, retype, autocorrect, join, split, reorder, omit or substitute letters, marks, words or punctuation. Arabic is mandatory and must always remain visible.
2. **বাংলা উচ্চারণ** — Bengali pronunciation/transliteration aid, directly below the Arabic.
3. **English pronunciation** — English/Latin-script pronunciation/transliteration aid, directly below the Bengali aid.
4. **বাংলা অর্থ** — Bengali meaning/translation, below the English aid.
5. **English meaning** — English meaning/translation, last.

The five-layer order is fixed for every Surah and Ayah. Do not move a translation above the Arabic or place pronunciation aids in place of the Arabic original.

### 24.2 Pronunciation is only an aid

Display a clear reader-facing notice wherever pronunciation aids are available:

> “উচ্চারণ-সহায়িকা শুধু পড়তে ও উচ্চারণ বুঝতে সাহায্য করে; এটি আরবি মূল পাঠের বিকল্প নয়। কুরআনের মূল পাঠ আরবিই।”

The notice must remain accessible when pronunciation layers are hidden. Pronunciation aids are not the Qur'anic Arabic text and must never be labelled or styled as a replacement for it.

### 24.3 Sources, per-Surah attribution and verification gate

1. Bengali pronunciation, English pronunciation and both meanings must each have an identifiable, recorded source and a completed source/content review before being displayed as verified content.
2. Do not invent, machine-fill, infer, silently repair or publish any pronunciation or translation when its source or verification is missing. Keep the affected layer unavailable or clearly marked **“যাচাই বাকি”** until its own review is complete.
3. Show the source name visibly for **each Surah** for every available pronunciation/meaning layer. A reader must be able to identify which source supports the Bengali pronunciation, English pronunciation, Bengali meaning and English meaning. If one source covers multiple layers, still identify the covered layers explicitly.
4. Maintain source metadata at minimum: Surah number/name, layer type, source title/provider, source edition/version, source URL or stable reference, source language, retrieval/version date where available, content checksum or immutable revision identifier where available, reviewer/status, and notes on differences or uncertainty.
5. Verification is layer-specific. Verification of one language/layer does not verify another. A source name alone is attribution, not proof of content accuracy.
6. Do not silently combine multiple translators/transliterators or editions. If an edition-specific wording or transliteration convention is selected, identify it and preserve its identity consistently. Record material variants and uncertainty transparently.
7. Arabic source integrity remains governed by the approved Quran corpus/source pin and its separate verification rules. Transliteration and translation reviews must never mutate Arabic source data or set an Ayah's Arabic verification flag to true.

### 24.4 Reader-controlled visibility — Arabic cannot be hidden

- Readers may independently show or hide: Bengali pronunciation, English pronunciation, Bengali meaning and English meaning.
- These preferences may be stored locally and applied consistently to reading views.
- **Arabic original text is always shown.** There must be no toggle, setting, CSS state, accessibility preference, compact mode or other route that hides, collapses to zero visibility, replaces or removes the Arabic text.
- The pronunciation-aid notice must remain reachable even if both pronunciation layers are hidden.
- User preferences change visibility only; they never alter text, source attribution, layer order, verification status or access rights.

### 24.5 Free access and offline availability

1. Every one of the 114 Surahs and every Ayah, including all available layers and their per-Surah source attributions, must be available to all readers without payment, subscription, account tier, premium unlock, advertising gate or usage-based content restriction.
2. The same available content must work offline after the approved content package has been installed/cached. Reading, layer visibility preferences and source attribution must not require a live network connection.
3. Package the approved Arabic corpus, reviewed pronunciation/meaning layers, source metadata, fonts and required reader assets for offline use. Make offline completeness measurable by Surah and Ayah counts and content checksums.
4. Do not claim a layer is offline-ready if it is only fetched from a live API. Missing or incomplete offline layers must be reported honestly and must not be filled with fabricated text.
5. Free/offline access does not waive source licensing, attribution, integrity or verification requirements. Only content whose use and redistribution are permitted by its source licence may be packaged.

### 24.6 Acceptance tests and evidence

The implementation PR for this reading contract must prove:

- For every Surah and every Ayah, the five layers render in the exact mandatory order whenever the relevant layers are available.
- Arabic is large, first, exact against the approved source and cannot be hidden by any reader control or navigation state.
- The Bengali pronunciation-aid notice is visible/reachable and explicitly says pronunciation is not a substitute for Arabic.
- Each pronunciation and meaning layer has its own source/review status, and every Surah visibly shows source names for its available layers.
- Unverified or source-missing layers are not presented as verified; no generated placeholder is mistaken for authentic content.
- Each of the four optional layers can be independently shown/hidden, while Arabic remains visible in every state.
- All 114 Surahs and all Ayahs are free of paywall/subscription/account-tier restrictions.
- Offline tests verify the available Arabic, reviewed layers, source labels and reader assets across all 114 Surahs; report exact counts, missing items and checksums.
- Arabic corpus bytes/codepoints and all existing Ayah verification flags are unchanged by this display-system work.

**Fail-closed rule:** A layer without an identified permitted source and its own verification remains unavailable or explicitly marked pending. Arabic is never hidden. No payment gate may restrict any Surah or Ayah. If offline completeness or exact Arabic integrity is not proven, do not claim full offline or text-integrity acceptance.

**Current instruction boundary for System Update 3:** Add this system/display specification only. Do not generate, translate, transliterate, import, normalize, edit or publish any Ayah content in this task. Do not change any Arabic source data or any Ayah verification flag. No UI implementation, publication or release is included.


---

## 25. AYAH PAGE LAYOUT — READING FIRST, 26 LINKED DIMENSION CARDS

**Purpose:** Define the page structure and the one-card/one-file/one-commit traceability contract. This is a system specification only; it does not authorize UI, data, Ayah or card implementation.

### 25.1 Page order — reading area first

Every Ayah page MUST present the reading area at the top, in the exact Section 24 sequence:

1. Large, exact, immutable Arabic original.
2. Bengali pronunciation aid.
3. English pronunciation aid.
4. Bengali meaning.
5. English meaning.

Section 24 source, licensing, independent verification, visibility, free-access and offline rules remain fully applicable. Arabic is always visible. Pronunciation remains an aid, never an Arabic substitute. The 26 dimension cards appear only BELOW the reading area; they must not displace, interleave with, or precede the reading layers.

### 25.2 Five card groups — all 26 dimensions

Render exactly 26 distinct dimension cards, grouped in this order:

**Group 1 — সত্যতা (Dimensions 1–5)**
1. মূল আরবি পাঠ
2. উৎস যাচাই
3. আয়াত নম্বর
4. কিরাআত
5. পাঠের নির্ভুলতা

**Group 2 — ভাষা (Dimensions 6–12)**
6. শব্দে শব্দে অর্থ
7. শব্দের মূল
8. সরফ
9. নাহু
10. বালাগাহ
11. অনুবাদ তুলনা
12. মূল বক্তব্য

**Group 3 — প্রমাণ (Dimensions 13–17)**
13. শানে নুযুল
14. তাফসির
15. হাদিসের সম্পর্ক
16. কুরআনের সঙ্গে সম্পর্ক
17. মতপার্থক্য

**Group 4 — জীবন (Dimensions 18–20)**
18. জীবনের শিক্ষা
19. কাজে প্রয়োগ
20. প্রমাণভিত্তিক শিক্ষা

**Group 5 — আমার পড়া (Dimensions 21–26)**
21. মুখস্থ ও পুনরাবৃত্তি
22. শোনা ও অনুসরণ
23. দোয়া ও আল্লাহর নাম
24. স্থান-কাল-ব্যক্তি
25. আমার খাতা
26. ভুলের খাতা

The labels and numbering above preserve Section 21's original 26 dimensions. These five display groups reorganize the presentation only; they do not delete, merge, rewrite or change the meaning of any dimension. The four Quran-wide Global Dimensions in Sections 19/23 remain separate and must not be duplicated as per-Ayah cards.

### 25.3 Card expansion defaults

- All 26 cards are collapsed by default on initial page entry.
- The one and only default-open exception is Dimension 18, **“জীবনের শিক্ষা”**, which starts expanded.
- Every other card opens only after the reader deliberately taps/selects it.
- Opening one card must not silently mark it complete, verified, read or understood.
- The reader can close the open card again. The default state is deterministic on a fresh page entry; user interaction must not cause another card to become automatically expanded.
- Card state must not hide, alter, reorder or replace the five-layer reading area or Arabic original.

### 25.4 Twenty-six progress dots

- At the top of the Ayah page, show exactly 26 individually identifiable progress dots, ordered 1–26 and mapped one-to-one to the 26 cards.
- Show a clear numeric completion summary, **completed dimensions / 26**.
- Each dot's visual state and accessible label must match its own dimension's persisted status; provide a legend or equivalent accessible status text.
- Define states distinctly: NOT STARTED, IN PROGRESS, and COMPLETE. A dot becomes COMPLETE only after that dimension's required content, source/evidence where applicable, validation and review criteria are satisfied and recorded. Opening a card, creating a file, making a commit, or adding a link is not completion.
- “Not applicable” or “reliable evidence unavailable” must be recorded explicitly inside that dimension; it must not be silently counted as complete or used to fabricate content.
- The progress counter is a workflow indicator, not Quranic verification. It MUST NOT change any Ayah's `verified=false` flag. Only the separate approved human-verification process may change that flag to true.

### 25.5 One card = one dedicated file = one dimension commit

- Each Ayah has exactly 26 distinct card-content files: one unique, tracked file per dimension, with no shared file representing multiple cards.
- Canonical path pattern for each Ayah's dimension file:
  `docs/iqra/ayahs/{surah-###}/{ayah-###}/dimensions/{dimension-##}-{stable-slug}.md`
  The Surah/Ayah numbers are zero-padded to three digits; the dimension number is two digits. The slug is stable and derived from the exact Section 21 dimension identity. A path must identify exactly one Ayah and one dimension.
- Each dimension's one substantive commit changes its own corresponding card file and records the dimension ID, Ayah ID, source/evidence status and review status. One commit must not represent multiple cards; one card must not be split across multiple dimension commits. No empty, placeholder, duplicate or artificial-churn commit is allowed. Section 22's 26-commit, author-email, Draft, merge-commit and evidence gates remain mandatory.
- Each card must display a direct, permanent GitHub link to the exact commit that changed its own file. The link must resolve to that commit and file (not merely the branch, PR, latest commit or a guessed URL). Missing or unverified commit links are shown as unavailable, never invented.
- A commit link proves traceability only; it does not by itself prove the card is complete, factually correct, human-verified or approved.
- The final PR evidence must map all 26 dimension IDs to their unique file paths, commit SHAs/permalinks, progress states and review evidence. The 26 files, 26 substantive commits and 26 cards must reconcile one-to-one.

### 25.6 Acceptance tests for the future implementation

The implementation PR must demonstrate, on its exact tested head:

1. Reading area is first and follows the exact five-layer Section 24 order; all five dimension groups/cards are below it.
2. Exactly 26 cards appear once each, in the five groups and numbering defined above.
3. All cards start collapsed except Dimension 18 “জীবনের শিক্ষা”, which starts expanded.
4. Each card can be deliberately opened/closed without hiding or changing Arabic or the reading area.
5. Exactly 26 progress dots map to the 26 dimensions; labels, persisted states and completed/26 count agree.
6. Opening, file creation, commit creation or linking alone does not mark a dimension complete.
7. The 26 card files, dimension commits and card commit links reconcile one-to-one; every link opens the exact matching commit/file.
8. No duplicate/missing dimension, shared card file, cross-card commit, empty commit or fabricated link exists.
9. Existing source, licensing, offline, free-access and layer-verification requirements in Section 24 remain satisfied.
10. No page/card/progress action changes Arabic source bytes/codepoints or changes any Ayah's `verified=false` status.

**Fail-closed rule:** If a dimension file, substantive commit, exact commit permalink, evidence, review or progress-state proof is missing or mismatched, that card remains incomplete and its dot cannot be COMPLETE. Never fabricate a source, commit link, dimension result or verification status.

**Current instruction boundary for System Update 4:** Add this page-layout and traceability specification only. Do not create the 26 files, cards, commits, progress dots, UI, Ayah content, translations, transliterations or research. Do not start any Ayah PR, change Arabic corpus/source data, change any verification flag, implement runtime behavior, publish or release.


---

## 26. AYAH-END AND SURAH-END MCQ — TWO-TIER VERIFIED LEARNING

**Purpose:** Specify the free Ayah-end quiz, optional deep check and whole-Surah review. Documentation only; no questions, question bank, UI, runtime logic or Ayah content are created by this update.

### 26.1 Public Ayah-end set — exactly five questions

At the end of each Ayah, provide exactly five questions for every reader, one from each category:

1. **অর্থ (Meaning):** grounded in a verified meaning/translation dimension and its permitted source.
2. **শব্দ (Word):** grounded in verified word-by-word meaning or root evidence.
3. **তাজবিদ (Tajwid):** grounded in verified recitation/Qira'at or reading-accuracy evidence; never infer a rule from appearance alone.
4. **শিক্ষা (Lesson):** grounded in a verified life-lesson, application or evidence-based-learning dimension.
5. **অন্য আয়াতের মিল (Relation to another Ayah):** grounded in a verified Quran-to-Quran relationship, with exact coordinates and evidence for both Ayahs.

All five are free to every reader. No account, payment, subscription, premium tier, advertising gate or usage restriction may withhold them.

### 26.2 “গভীর যাচাই” — exactly 26 questions

- The “গভীর যাচাই” action opens a separate set of exactly 26 questions: one mapped one-to-one to each of the 26 Section 21 dimensions.
- Preserve the original dimension identity and order. Each question identifies its dimension number/name and links to that exact dimension card.
- A dimension without a suitable reviewed, source-backed question is not replaced by a guessed or generic question. The complete 26-question set remains pending until all 26 slots are eligible.
- Dimensions 25 (“আমার খাতা”) and 26 (“ভুলের খাতা”) may contain private reader material. Private notes, mistakes, identity, reading history or personal data must never be copied into shared/public question banks. Only independently verified, approved non-private evidence may be used. Otherwise the dimension question is unavailable and the full set remains pending.

### 26.3 Surah-end review — exactly 20 questions

- At the end of a Surah, provide a whole-Surah review of exactly 20 questions.
- Questions must be grounded in verified material from that Surah, with correct Surah/Ayah coordinates and evidence links. Do not pad with repetition, trivia, unsupported inference or fabricated distractors.
- If approved verified evidence cannot support 20 distinct, clear and fair questions, keep the review pending/unavailable. Never lower the evidence standard to reach the count.

### 26.4 Question eligibility and evidence contract

1. A question may be used only from a dimension explicitly marked verified/reviewed for question use, with a named permitted source and retrievable evidence. Dimension-level question-use review is separate from the Ayah-level verified flag and must record reviewer, date and evidence.
2. No guessing, unsupported inference, invented wording, fabricated citations or AI-only religious interpretation. If evidence does not settle the question and correct answer, omit/defer it.
3. Every option set must have one defensible correct answer under the cited source. Distractors must not introduce false Quranic claims or misquote Arabic.
4. Immediately after every answer—correct or incorrect—show an explanation and a direct evidence/source link. The link must resolve to the supporting passage/stable reference; also link to the relevant dimension card where applicable.
5. A wrong answer receives respectful, non-shaming wording and a link to the relevant dimension card. Never ridicule, shame, punish or publicly expose the reader.
6. A question attempt, answer, explanation view or score must not mark a dimension complete, verified, read or understood, and must not change any Ayah verification flag.
7. Private notebook/error-log content must never enter shared quiz content. Personal reflections remain private unless a separate explicit privacy design and authorization permits otherwise.

### 26.5 Private scores — no ranking or comparison

- Scores and answer history are private to the individual reader and, by default, stored locally on that reader's device.
- No leaderboard, rank, public score, comparative profile, cohort ranking, public badge or social comparison is permitted.
- Do not upload answer history or identify readers for analytics. Future sync or aggregate analytics requires a separate privacy/security specification and explicit Owner authorization.
- A score is a learning aid only; it is not a measure of faith, piety, religious authority, intelligence or personal worth.

### 26.6 Acceptance tests and fail-closed rules

The future implementation must prove on its exact tested head:

1. The public Ayah-end set has exactly five questions, one per required category, and is free for all.
2. The deep-check set has exactly 26 questions, one-to-one with Section 21; it is not presented as complete if any dimension lacks an eligible question.
3. The Surah-end set has exactly 20 distinct evidence-backed questions; insufficient verified evidence leaves it pending/unavailable.
4. Every question and correct answer maps to an eligible reviewed dimension and permitted source/evidence.
5. Every answer, right or wrong, reveals an explanation and working evidence link; wrong answers also link to the relevant card with respectful wording.
6. No fabricated source, unsupported answer, guessed relation, repeated padding question or misleading distractor exists.
7. Private notebook/error-log data never enters shared question sets or public views.
8. Scores and answer history remain private; no rank, leaderboard or comparison surface exists.
9. Quiz activity never changes dimension completion, human-verification state or any Ayah verified flag.
10. No quiz gate restricts free Quran reading or access to the five-layer Ayah text.

**Fail-closed:** If a question, answer, dimension review, source permission, explanation or evidence link is missing, ambiguous or mismatched, do not show it as eligible. If an exact-count set cannot be fully supported, keep the entire set pending rather than guessing or filling gaps.

**Current instruction boundary for System Update 5:** Add this MCQ system specification only. Do not create questions, answers, distractors, question-bank files, UI, quiz logic, scoring code, personal records or Ayah content. Do not alter the Arabic corpus, source hashes or any Ayah verification flag. No publication or release.

---

## 27. CANONICAL MUSHAF ORDER — STRICT 114-SURAH AND AYAH SEQUENCE

**Purpose:** Specify canonical sequential reading without skipping ahead. Documentation only; this does not authorize reordering or rewriting the existing corpus.

### 27.1 Surah order is fixed: 1 through 114

- The primary Surah index and sequential reading journey MUST use canonical Mushaf order: exactly 114 Surahs numbered 1, 2, 3, …, 114.
- Surah 1 is first and Surah 114 is final. No alphabetical, popularity, topic, recently-added, random, reverse or date-based order may replace canonical order in the primary journey.
- Displayed Surah number, canonical identity and underlying corpus key must agree. Never renumber to match a display sort.
- Search may help locate a Surah but must not bypass the forward-progression gate.

### 27.2 Ayahs remain in canonical order inside each Surah

- Within a Surah, Ayahs must be presented and progressed in canonical order: 1, 2, 3, … through that Surah's actual final Ayah number.
- No randomization, reverse order, topic order, omission, duplication or premature jump to a later Ayah is allowed in the primary sequential journey.
- Use the pinned corpus's actual Ayah count for each Surah. Do not assume equal counts or fabricate a missing coordinate.
- The canonical Surah/Ayah coordinate remains stable in display, progress, references, offline packages and future question links.

### 27.3 Finish the current Surah before advancing

- Forward progression begins at Surah 1, Ayah 1.
- Advance through the current Surah one Ayah at a time. The next Ayah cannot be skipped.
- Surah N+1 cannot be entered as the next forward destination until every Ayah in Surah N has been visited/completed in canonical order and its Surah-end step has been reached.
- The Surah-end 20-question review follows the final Ayah. If it is not eligible under Section 26 evidence rules, show it as pending; never fabricate it. Reading progression and quiz availability are separate states.
- After the current Surah's sequential reading journey is complete and its end step recorded, the next forward destination is exactly the first Ayah of the immediately following Surah. No Surah may be skipped.
- Readers may revisit already reached Ayahs/Surahs. Revisit does not reset prior progress. Search, bookmarks, direct links and notifications cannot unlock forward progression beyond the next permitted coordinate.
- Resume returns to the last valid sequential position; it must not silently jump ahead.

### 27.4 Progress integrity — reading is not verification

- Sequential reading progress is separate from source status, dimension completion, question eligibility and human verification.
- “Visited/read in sequence” is a navigation state only. It does not claim comprehension, memorisation, acceptance, religious completion or human verification.
- Progress advances only when the reader explicitly completes the current Ayah's reading step. Background page opening, prefetching, caching or downloading does not count.
- Offline progress preserves the same canonical order. Any future sync requires separate authorization and must not skip, duplicate or overwrite canonical coordinates.

### 27.5 Owner-only written exception

- Any exception to the canonical Surah order, Ayah order, forward lock or progress sequence requires the Human Owner's explicit written authorization in advance.
- The written authorization must identify the exact exception, affected Surah/Ayah coordinates, reason and permitted scope. Silence, implication, verbal recollection, convenience or an AI recommendation is not authorization.
- No exception may silently rewrite canonical Mushaf numbering, alter Arabic source bytes, fabricate or omit an Ayah, or change any verification flag.
- Record an authorized exception transparently in the relevant project evidence/ledger before applying it. Without that written record, the normal sequence remains mandatory.

### 27.6 Public 114-Surah progress register

- Provide a progress register visible to every reader, listing all 114 Surahs in canonical order from 1 Al-Fatihah through 114 An-Nas.
- The register must show the total number of Surahs completed out of 114, the one currently in progress (if any), and the remaining Surahs. The visible summary must be consistent with the individual 114 entries.
- Each Surah entry must have a clear state: NOT STARTED, IN PROGRESS or COMPLETE. A Surah is COMPLETE only after all of its Ayahs have been completed in canonical order and its Surah-end step has been recorded. Opening, downloading, caching or jumping to a Surah does not count.
- At most the next permitted Surah may be IN PROGRESS in the forward journey. Later Surahs remain NOT STARTED/forward-locked until every Ayah and the end step of the current Surah are completed.
- The register is a navigation/progress aid, not a religious-verification claim. It must not expose private reader notes or scores, and it must never change source verification, dimension review or any Ayah's `verified=false` flag.
- If progress is stored per reader, each reader sees their own progress; any shared/public aggregate must not reveal an individual's identity or reading history. The 114-Surah canonical order itself is visible to everyone.

### 27.7 Acceptance tests and fail-closed rules

The future implementation must prove:

1. Exactly 114 Surahs appear in canonical numeric order 1–114.
2. Every Surah's Ayahs appear in canonical numeric order from 1 to its actual final Ayah.
3. Forward-next never skips an Ayah or Surah.
4. Surah N+1 remains forward-locked until the current Surah's final Ayah and sequential reading step are completed.
5. The Surah-end review follows the final Ayah; a pending review is reported honestly and never fabricated.
6. The public progress register lists all 114 Surahs in order and displays an accurate completed/114 count, current Surah and individual states.
7. No later Surah is marked IN PROGRESS or unlocked before the current Surah's full sequential completion.
8. Only a specific prior written Owner authorization can permit an exception; its scope and evidence are recorded.
9. Revisit, search, bookmarks, direct links, notifications, prefetch and offline cache cannot bypass the forward gate.
10. Resume/offline navigation preserve the exact last valid Surah/Ayah coordinate.
11. Reading progress never changes source verification, dimension review, quiz eligibility or any Ayah verified flag.
12. No coordinate is missing, duplicated, reordered or assigned a guessed count.

**Fail-closed:** Any missing/duplicate coordinate, sequence mismatch, premature next-Surah access, unauthorized exception or ambiguous progress state blocks forward progression and must be reported for repair. Never auto-skip a gap or infer a missing Ayah.

**Current instruction boundary for System Update 6:** Add this Mushaf-order, Owner-exception and public-progress specification only. Do not reorder/edit the Quran corpus, create Ayah content, change verification flags, implement UI/runtime navigation, publish or release.

---
## 28. DEFERRED LEDGER RECONCILIATION — OWNER-AUTHORIZED EXCEPTION

**Owner instruction:** For System Updates 5 and 6 only, the Owner explicitly authorized writing to the existing PR #299 branch while public Gist read-back remains unverified, on these strict conditions:

1. This exception applies only to Sections 26 and 27 in this existing PR #299 branch. It does not waive or rewrite the general S010 handover law for any other task.
2. Mother PR #53 and its branch must remain untouched during this exception and remain OPEN / DRAFT / UNMERGED.
3. Public Gist read-back is still NOT VERIFIED at authoring time. Do not claim that its ledger is synchronized.
4. As soon as the public Gist is readable and reconciled against live GitHub PR/commit outcomes, add explicit ledger entries for **System Update 5 (Section 26)** and **System Update 6 (Section 27)**, including their commit/PR/head/check evidence and reconciliation date.
5. Only after that Gist read-back/reconciliation, create the byte-identical Mother #53 mirror of the updated canonical blueprint and verify both blob hashes. Until then, do not access or modify the Mother #53 branch for mirroring.
6. Record Gist reconciliation and the later Mother mirror as separate auditable steps. A PR #299 commit or CI run does not itself satisfy either deferred step.
7. This exception does not authorize merge, Ready conversion, close, retarget, publication, release, runtime changes, MCQ content creation or Ayah implementation.

**Current state at authoring:** Sections 26–28 are documentation-only additions to PR #299's existing feature branch. Public Gist read-back, ledger entries and Mother mirror remain pending. Mother #53 has not been modified by this update.

### 28.8 Owner-authorized exception — System Update 7 / Section 29

**Dated Owner instruction: 2027-01-02.** The Human Owner explicitly authorizes adding Section 29 to the existing PR #299 branch while public Gist read-back remains NOT VERIFIED, under these conditions:

1. This exception is limited to the documentation-only addition of Section 29 in this PR #299 branch. It does not generally waive or rewrite S010.
2. Mother PR #53 and its branch remain completely untouched and OPEN / DRAFT / UNMERGED.
3. Do not modify the public Gist or any other repository.
4. Record this exception and its exact commit/PR/head/check evidence in the public ledger later, after Gist read-back becomes available and reconciliation is performed.
5. The later Gist ledger entry and any subsequent Mother #53 mirror are separate steps. Do not mirror Section 29 to Mother #53 until the applicable Gist reconciliation and separate authorization/gates are satisfied.
6. This exception does not authorize merge, Ready conversion, close, retarget, publication, release, runtime implementation, or test-repository work. Test-repository work requires separate Owner authorization.

### 28.9 Owner-authorized exception — System Update 7 addendum / Section 30

**Dated Owner instruction: 2027-01-02.** The Human Owner explicitly authorizes adding the Mother #53 index/ledger architecture as Section 30 to the existing PR #299 branch while public Gist read-back remains NOT VERIFIED, under these conditions:

1. This exception is limited to the documentation-only addition of Section 30 and this record to the existing PR #299 branch.
2. Mother PR #53 and its branch remain untouched during this work and remain OPEN / DRAFT / UNMERGED. Do not read, write, comment on, retarget or otherwise operate on Mother #53 as part of this exception.
3. Do not read or modify the public Gist as part of this exception; its read-back/reconciliation remains NOT VERIFIED.
4. The future #53 index/ledger write is deferred until the public Gist is readable and reconciled against live GitHub outcomes. At that later point, re-check Mother #53's protected state and obtain/confirm the separate authorization and applicable repository gates before any ledger commit. This Section does not authorize an immediate #53 write.
5. The future ledger is an index only: original Ayah content remains in each Ayah's own Child PR; no source-content mirroring is authorized.
6. Record this exception and its exact commit/PR/head/check evidence in the public ledger only after Gist read-back and reconciliation. The later Gist reconciliation and any #53 ledger operation are separate auditable steps.
7. This exception does not authorize merge, Ready conversion, close, retarget, publication, release, runtime implementation, test-repository work, Quran-content changes or verification-flag changes.

---

## 29. COMMIT PROVENANCE, OWNER CO-AUTHORSHIP AND APPROVAL EVIDENCE

**Purpose:** Ensure that every IQRA dimension commit truthfully identifies its actual author and committer, and that TRTTVOYAGE co-authorship is recorded only when the Human Owner's contribution to that exact dimension is evidenced. This is a governance specification; it does not authorize bulk commits or create any Ayah/dimension implementation.

### 29.1 Actual Author — identify the real work creator

- The Git commit Author MUST identify the person or automation that actually authored the substantive change.
- If an AI/automation system generated or materially authored the change, identify that AI/automation truthfully using its approved, stable author identity. Never substitute the Human Owner's identity merely to create profile contributions.
- If a human materially authored the change, use that human's verified GitHub-associated author identity, subject to repository policy and consent.
- Do not use a shared Owner identity as a proxy for an AI, agent, bot or other human author.
- Do not rewrite or falsify author metadata after the fact to obtain contribution credit.

### 29.2 Conditional TRTTVOYAGE Co-authored-by

The exact trailer below MAY be added to a dimension commit only when all three conditions are independently evidenced for that specific dimension:

`Co-authored-by: TRTTVOYAGE <verified-owner-associated-email>`

1. **Owner direction:** the Human Owner gave a specific instruction for that dimension's work.
2. **Owner review:** the Human Owner reviewed the actual dimension change/diff and its supporting evidence.
3. **Owner approval:** the Human Owner explicitly approved that exact dimension change before the commit is finalized or attributed.

- All three conditions are conjunctive. Direction alone, general project ownership, a broad instruction, review without approval, or approval of a different dimension is insufficient.
- The email in the trailer MUST be a verified, Owner-authorized address associated with the TRTTVOYAGE GitHub identity. Do not guess, scrape, expose or invent an email. If no approved address is available, omit the trailer and record the reason.
- No approval means no `Co-authored-by` trailer. Absence of the trailer is the correct outcome, not a failure to decorate the commit.
- Co-authorship is not a substitute for the actual Author field and MUST NOT be used to misrepresent who created the change.
- The PR evidence must identify the exact dimension, Owner direction reference, reviewed diff/commit, explicit approval reference and resulting commit SHA. Evidence must be retrievable from the PR conversation/review record or an explicitly linked, access-controlled Owner record.

### 29.3 Committer — identify the actual committing actor

- The Git commit Committer MUST identify the person or automation that actually created/recorded the commit object.
- When a workflow or bot creates the commit, use that workflow/bot's real configured committer identity; do not set the Owner as Committer unless the Owner actually created the commit.
- Preserve the platform's authentic commit metadata and workflow run provenance.
- Author and Committer may be the same only when the same actor actually performed both roles. Never force them to match for appearance.

### 29.4 Owner approval record in every dimension PR

Before a dimension PR can pass its provenance gate, its PR conversation/evidence must contain an Owner approval record that includes:

- Canonical Surah/Ayah and dimension number/name.
- Exact scope and changed path(s).
- Owner direction reference.
- Exact diff or commit SHA reviewed.
- Explicit approval statement tied to that dimension.
- Approval timestamp and GitHub review/comment reference.
- Whether the conditional TRTTVOYAGE co-author trailer is authorized; if yes, the verified approved identity used.
- Actual Author, actual Committer, commit SHA and workflow/run reference where applicable.

A general PR approval does not automatically approve all 26 dimensions. Each dimension needs its own traceable Owner direction, review and approval evidence before receiving Owner co-author attribution. Required GitHub human review remains governed by repository rules; automation MUST NOT impersonate or self-approve as the Owner.

### 29.5 Prohibited attribution and artificial contribution

The following are prohibited:

- Claiming the Owner authored work actually created by AI/automation or another person.
- Adding TRTTVOYAGE as co-author without all three dimension-specific Owner conditions and verified identity.
- Fabricating, guessing, borrowing or exposing an email address.
- Empty, no-op, placeholder, duplicate, artificial-churn or otherwise non-substantive commits.
- Splitting or multiplying commits solely to inflate contribution counts.
- Backdating commits, falsifying timestamps, rewriting metadata or manipulating branches to manufacture contribution graph activity.
- Claiming that every commit will necessarily appear as a GitHub profile contribution; GitHub's contribution rules and repository settings determine graph eligibility.

Every dimension commit MUST represent one real, bounded, substantive change under the existing Section 22/25 one-dimension/one-commit contract. A failed or incomplete dimension remains incomplete; never create a commit merely to fill a count.

### 29.6 Fail-closed provenance validation

For each dimension commit, validate and retain evidence for:

1. Commit object Author name/email and GitHub identity association where applicable.
2. Commit object Committer name/email and actual committing workflow/person.
3. Exact commit SHA, parent, changed path and substantive diff.
4. Owner direction, review and explicit approval for that exact dimension.
5. Presence of the TRTTVOYAGE co-author trailer only if all three Owner conditions and verified email are proven.
6. PR approval/comment/review references and workflow run identity.
7. No empty/no-op/duplicate/artificial-churn commit.
8. Exact-head CI and required review gates.

If any identity, approval, email association, diff, or provenance evidence is missing or uncertain, mark the dimension **BLOCKED / NOT VERIFIED**. Omit the co-author trailer. Do not claim contribution attribution or completion.

### 29.7 Acceptance tests

The implementation/test repository (which requires a separate Owner authorization) must later prove:

1. AI-authored changes retain the approved AI/automation Author identity.
2. Committer matches the actual committing actor/workflow.
3. Owner co-author trailer is present only when direction, review and approval all exist for that exact dimension.
4. Missing any one of the three Owner conditions prevents co-author attribution.
5. An unverified or unavailable Owner email prevents the trailer.
6. Each dimension PR contains its dimension-specific Owner approval record.
7. A general PR approval cannot authorize co-authorship for unreviewed dimensions.
8. Empty, no-op, duplicate and artificial-churn commits fail validation.
9. Metadata and PR evidence reconcile to the same exact commit SHA.
10. No test or automation can impersonate the Owner or manufacture a contribution claim.

**Current instruction boundary for System Update 7:** Documentation only. Add this Section 29 and the Section 28.8 exception record to the existing PR #299 branch. Do not create test-repository files or workflows, alter existing commits, generate any dimension commits, change Quran content or verification flags, touch Mother #53, modify the Gist or any other repository, merge, publish or release.

## 30. MOTHER #53 — AYAH NAVIGATION INDEX AND APPEND-ONLY COMPLETION LEDGER

**Purpose:** Define Mother PR #53 as a compact navigation index and completion ledger for the IQRA Ayah Child PRs. The Ayah Child PR is the sole source location for its original Ayah content and 26 substantive dimension commits. Mother #53 stores references and status only; it is not a second copy of the Ayah work.

### 30.1 Source-of-truth boundary — original work stays in its Ayah PR

- The original Arabic text, translations, transliterations, tafsir, evidence, dimension files and all other substantive Ayah material MUST remain in that Ayah's own Child PR and its resulting repository paths.
- Do not copy complete Ayah text, translations, dimension content, evidence narratives or the 26 dimension commits into Mother #53.
- Mother #53 contains only the canonical Surah:Ayah coordinate, navigation links, commit hashes, Child PR link, verified merge date and verification status, plus the 114-Surah progress summary.
- Each Ayah remains governed by the existing one-Ayah/one-Child-PR and exactly 26 substantive dimension-commit contract. Mother #53 does not replace, combine or weaken those PRs.

### 30.2 Exactly one ledger line for each completed Ayah

After an Ayah Child PR has actually merged and its post-merge read-back has been verified, add exactly one ledger line for that Ayah. The line MUST contain:

1. Canonical Surah:Ayah coordinate (SSS:AAA).
2. The 26 actual dimension commit hashes, labelled D01–D26 in the exact Section 21 order. Each hash MUST be a direct GitHub commit link so one click opens the corresponding dimension commit/diff.
3. The Ayah Child PR number and direct PR URL.
4. The actual PR merge date in UTC, taken from GitHub's verified merged_at value (not an assumed date or the date of an earlier commit).
5. The Ayah verification state read from the canonical Ayah record, explicitly verified: true or verified: false. A merged PR, 26 commits, a ledger entry or CI success MUST NOT by itself set this flag to true.

- Do not add a partial row, placeholder hash, guessed merge date, guessed PR, or inferred verification state. If any required field is missing or cannot be read back, keep that Ayah out of the completed ledger and report the exact blocker.
- A single row may be wide; preserve all 26 separately labelled direct links rather than replacing them with an opaque summary that prevents dimension-level navigation.
- The canonical coordinate and the 26 dimension links must be unique and must resolve to the matching Ayah and dimension. Never link to another Ayah's commit.

### 30.3 Exactly one Mother ledger commit per Ayah

- For each completed Ayah, Mother #53 receives exactly one substantive ledger commit that adds that Ayah's single line and updates the required top-of-ledger progress summary.
- Do NOT create 26 mirror/copy commits in Mother #53. The 26 dimension commits remain only in the Ayah Child PR.
- Do not create separate routine commits for the row, the progress counter, or each dimension link. The one Ayah ledger commit carries the row and its corresponding summary update together.
- Do not write a ledger commit before the Child PR is merged and post-merge read-back confirms all 26 dimension commits and the required metadata.
- A ledger row is append-only evidence. Never silently erase, rewrite, reorder or overwrite an earlier Ayah entry. If a genuine post-entry correction is necessary, stop and require a separately documented Owner-approved correction procedure; do not manufacture a second routine ledger commit for the same Ayah.

### 30.4 One-click navigation from Mother to every dimension

- Every D01–D26 hash in the Ayah's ledger line MUST be a direct link to its exact GitHub commit. Selecting any dimension hash must open that dimension's own commit/diff in one click.
- The Ayah Child PR link must open the full Ayah PR, including its files, reviews, commits and evidence.
- Keep canonical Surah/Ayah coordinates visible beside the links. Do not require the reader to search manually, infer a commit from a hash fragment or open a copied content mirror.
- A broken, mismatched, inaccessible or non-specific link blocks that Ayah's ledger entry until corrected before the single ledger commit is made.

### 30.5 114-Surah progress summary at the top of Mother #53

The first section of Mother #53 MUST show a concise, live-evidence-based project completion summary for all 114 Surahs, in canonical Mushaf order:

- Overall completed Surah count out of 114.
- Current Surah in the sequential project work queue, if one is in progress.
- Remaining Surahs.
- A 114-row register, each row showing the Surah number/name, the number of Ayah Child PRs with confirmed merged and post-merge-read-back ledger entries versus that Surah's actual Ayah total, and a clear state: NOT STARTED, IN PROGRESS or COMPLETE.
- Surah order is fixed from 1 Al-Fatihah through 114 An-Nas. Use the actual pinned corpus count for each Surah; never assume equal Ayah counts or invent totals.
- A Surah is COMPLETE for this project ledger only when every one of its actual Ayah Child PRs has merged, every Ayah has exactly one valid ledger line, and the required post-merge read-back is verified. A partial Surah remains IN PROGRESS; a Surah with no completed Ayah ledger entries is NOT STARTED.
- Update the top summary in the same single ledger commit that adds the just-completed Ayah line. Never create a summary-only commit for an Ayah.
- This is project delivery progress, not an individual reader's reading progress, religious completion, source verification or claim that all dimensions are human-verified. Keep these states distinct.

### 30.6 Gist-first reconciliation and Mother protection

- No Mother #53 ledger write is permitted while the public Gist read-back/reconciliation remains NOT VERIFIED.
- First read the public Gist without exposing or requesting any secret; reconcile its recorded outcomes with live GitHub PR state, merge commits, exact 26-commit lists, merge dates and verification flags. Record discrepancies as NOT VERIFIED and resolve them transparently.
- After Gist reconciliation, re-check that Mother #53 is OPEN / DRAFT / UNMERGED and unchanged. Confirm the exact authorized branch, write scope and applicable repository gates before the first ledger commit.
- Never merge, close, mark ready, retarget, enable auto-merge or otherwise change the protected Mother PR state. A ledger commit does not authorize a merge, publication, release or runtime activation.
- Gist reconciliation, the first Mother ledger commit and each later per-Ayah ledger commit are separate auditable events. Never claim one proves another.

### 30.7 Acceptance criteria and fail-closed rules

The future ledger operation must prove:

1. No original Ayah text or substantive dimension content is copied into Mother #53.
2. Every completed Ayah has exactly one ledger line and exactly one routine Mother ledger commit.
3. Every line contains the canonical coordinate, 26 distinct D01–D26 commit links, the correct Ayah Child PR link, verified UTC merge date and actual verified state.
4. Every dimension link opens the exact matching dimension commit in one click.
5. No Ayah ledger line is written before its Child PR is merged and its post-merge read-back is verified.
6. The top summary lists all 114 Surahs in canonical order and its counts reconcile exactly to the individual ledger lines and actual Ayah totals.
7. The current Surah and remaining Surahs are derived from the canonical sequential work state, not guessed or inferred from unrelated reading analytics.
8. Ledger commit count is one per completed Ayah; no 26-commit mirror, row-only/progress-only split or artificial commit exists.
9. Gist reconciliation is completed first and Mother #53 remains OPEN / DRAFT / UNMERGED.
10. No ledger action changes Quran content, source hashes, dimension evidence or any Ayah verification flag.

**Fail-closed:** Missing commit hash, wrong dimension link, absent Child PR, unverified merge date, unknown verification state, duplicate coordinate, incomplete 26-commit set, mismatch in the 114-Surah count, unresolved Gist discrepancy or uncertain authorization means BLOCKED / NOT VERIFIED. Do not create or update the Mother ledger entry until the defect is resolved.

**Current instruction boundary for this System Update 7 addendum:** Documentation only. Add Section 30 and this Section 28.9 exception record to the existing PR #299 branch. Do not read or modify Mother #53 or the Gist; do not create any Mother ledger commit; do not alter any Ayah content, dimension commit, source hash or verification flag; do not create test-repository files/workflows; do not merge, publish or release.



## 31. KUN MIZAAN BRIDGE + AUTOMATION DESIGN — GOLDEN TEMPLATE, COMPOUNDING PRs AND FAIL-CLOSED NIGHT LOOP

**Status:** Design specification only. This section defines the intended bridge and automation architecture. It does NOT create runtime automation, authorize workflow dispatch, grant GitHub permissions, approve promotion, or authorize any merge. Every implementation requires its own bounded PR, tests, security review and applicable Owner authorization. Human Owner authority and GitHub-enforced controls remain superior to automation.

### 31.1 Bridge staircase — mandatory order and trust boundaries

The canonical bridge order is:

`IQRA Gate → Human Owner → AI-1 + AI-2 → IQRA → 4 Global Dimensions (promotion) → 114 Surahs`

1. **IQRA Gate:** first-entry trust and safety gate. No Ayah, search result, bookmark, notification, deep link or offline shortcut may bypass it.
2. **Human Owner:** owns scope, priorities, source policy, promotion decisions and final approvals. AI agents cannot impersonate or replace the Owner.
3. **Two AI roles:** AI-1 is the design/implementation assistant; AI-2 is an independent critic/verifier. They must have separate task records and evidence. AI-2 must not merely repeat AI-1's assertions. Neither AI may self-approve its own work or satisfy a mandatory human review.
4. **IQRA core:** the canonical content, source, reading, verification and ledger rules are implemented and tested here before promotion.
5. **Four Global Dimensions:** the four cross-Quran dimensions are promoted as global capabilities, not copied into every Ayah:
   - G01 — ওহীর ইতিহাস ও অবতরণের স্থান
   - G02 — নাসিখ-মানসুখ
   - G03 — আয়াত-আয়াত সংযোগ জাল
   - G04 — বিজ্ঞান ও বাস্তব ব্যবহার
6. **114 Surahs:** only after the Gate, Owner decision, dual-AI review, IQRA core and four-global-dimension promotion gates are satisfied may the Surah rollout proceed in canonical Mushaf order, 1 through 114.

Every transition requires a recorded predecessor state, exact commit/PR references, evidence, decision owner and timestamp. A later stage cannot be used to bypass an earlier failed or missing gate. A diagram or successful CI run alone is not proof of human approval or religious verification.

### 31.2 Golden Template — one proven pattern, then controlled reuse

The Golden Template is a reusable **structure and validation contract**, not a source of copied Quran content.

**Promotion sequence:**
1. Build and review the four Global Dimensions as four distinct, substantive promotion commits (G01–G04), each with its own evidence, tests, provenance and review trail. No empty, duplicate or cosmetic commits.
2. Build Surah Al-Fatihah (Surah 001) through all seven Ayahs and all applicable layers/dimensions using the canonical source and review process. Resolve every known defect; record every unavailable or disputed field explicitly rather than filling it by guess.
3. Obtain independent source/content review, technical validation, accessibility/offline validation, provenance checks and explicit Owner approval for the exact proposed Golden Template head.
4. Merge the promotion work and Al-Fatihah template only through their authorized PRs after every required gate passes. The Owner retains final approval wherever policy or GitHub protection requires it.
5. Freeze the accepted template version by immutable commit SHA and schema/version identifier. Every later Surah rollout records the exact template SHA it inherits.

**Meaning of “100% correct”:** all required fields and checks are accounted for, all available claims have source evidence, all defects are resolved, and no unresolved blocker is concealed. It does not mean that every theological interpretation is universally settled or that a machine can certify divine meaning. Where scholarly disagreement or unavailable evidence exists, preserve the disagreement/unknown state and require qualified human review; do not label it universally settled.

**The remaining 113 Surahs:** instantiate the approved structural template, validation rules, metadata schema, UI/reading flow and workflow contract. Do NOT copy Al-Fatihah's Ayah text, translations, tafsir, causes of revelation, question answers, source evidence or verification flags into another Surah. Every Surah has its own canonical source data, Ayah count, evidence, 26-dimension work, review and verification state. Template reuse is not content reuse and does not confer `verified=true`.

### 31.3 Compounding PR system — bounded parallelism, naming, ownership and PR contract

**Relationship to Section 27 — engineering parallelism is not reading-order parallelism:**
- Section 27 governs the learner-facing canonical journey and remains strict: Surah 1–114, Ayah 1–final Ayah within each Surah, with no forward skip. Section 31.3 governs engineering work queues, branches, review and PR concurrency; it does not amend Section 27.
- Multiple Child PRs may be prepared/reviewed in parallel only when they have disjoint paths, explicit dependencies and the applicable source/review gates. This is engineering throughput, not permission to expose, unlock, publish or mark later Surahs/Ayahs as sequentially available.
- A later Surah's draft/content work may be prepared ahead in an isolated branch where authorized, but learner-facing forward progression, completion registers and release activation must continue to obey Section 27.3–27.7. No parallel PR, merge, cache, search, bookmark or notification may bypass the next permitted coordinate.
- If parallel engineering creates a dependency or shared-file conflict, serialize that work; Section 27's canonical coordinates and Owner-only written exception rule prevail. Any genuine exception to Section 27 requires the prior written Owner authorization specified in Section 27.5, not a PR-cap decision or AI recommendation.

**Parallelism policy (initial conservative operating target):**
- Maximum **4 active implementation Child PRs** at once across the IQRA lane, plus at most **1 integration/design PR**. These are caps, not quotas; fewer or zero is correct when gates or reviewer capacity require it.
- Maximum **2 active PRs per Surah** only when they modify disjoint, independently reviewable paths and have an explicit dependency plan. Prefer one Ayah Child PR per Ayah where the 26-dimension contract applies.
- Never run two writers against the same file/path concurrently. Shared schemas, Golden Template, source manifests and global-dimension contracts are serialized behind one integration owner/branch.
- A failed PR does not justify opening duplicates. Fix the original branch/PR where safe; otherwise close it transparently and link the replacement to its predecessor.

**Throughput model for the 6,236-Ayah corpus (planning estimate, not a delivery promise):**
- Planning baseline: 6,236 Ayahs. If the required unit is one Ayah Child PR and each such PR contains 26 substantive dimension commits, the full baseline represents up to **6,236 Ayah PRs** and **162,136 dimension commits**. This arithmetic excludes the separate four Global Dimension promotions, Golden Template work, fixes, re-reviews and any already completed work; subtract only work proven complete by ledger/read-back evidence.
- At a hard cap of 4 active Child PRs, the theoretical minimum is **1,559 sequential PR waves** (6,236 ÷ 4), assuming every slot is continuously occupied and every PR is accepted first time. The cap alone cannot tell us calendar duration: actual cycle time, reviewer capacity, source readiness, failed checks and rework are unknown.
- Let **T** be the measured average end-to-end calendar days from opening a ready Ayah PR to merge (including review, CI and rework), and **U** be average slot utilization from 0 to 1. Estimated calendar duration is **1,559 × T ÷ U days**. Illustrations at full utilization only: T=1 day → 1,559 days (~4.3 years); T=3 days → 4,677 days (~12.8 years); T=7 days → 10,913 days (~29.9 years). These are scenarios, not forecasts; no date may be promised until a representative pilot measures T and U.
- A PR counts toward throughput only after its exact head passes all required checks, independent review and applicable Owner gate, then is merged and read back. Opened, drafted, blocked, failed or merely generated PRs do not count as completed Ayahs. Never trade away the 26-commit contract, evidence quality or canonical order to improve the rate.

**Conditions for raising the active Child PR cap (4 → 6 → 8; no automatic scaling):**
1. Start at 4. Keep each increase as a separately recorded, reversible operating decision; never exceed 8 without a new explicit Owner decision and evidence.
2. Run at least four consecutive weekly review windows at the current cap with 100% required-check success on exact heads before merge, no unresolved critical security/privacy/licensing issue, no lost provenance, no duplicate/shared-path writer, no unresolved merge conflict, and no overdue mandatory review.
3. Demonstrate reviewer capacity: AI-2 independent review is genuinely performed for every candidate, human approvals are not bottlenecked or rubber-stamped, and queue age/rework remain within Owner-set thresholds recorded before the trial.
4. Demonstrate API headroom from observed rate-limit headers and no secondary-rate-limit incidents; CI capacity and runner queue time must remain healthy. If any metric degrades, freeze new intake and reduce to the last stable cap.
5. Increase only after a written Owner approval states the new cap, scope, start/end time, success metrics and rollback trigger. The cap is a maximum, never a quota or target to fill.


**Branch naming:**
- Golden Template: `iqra/golden-template-v<MAJOR>-<MINOR>-<YYYYMMDD>`
- Global dimension: `iqra/global-g<NN>-<short-scope>-<YYYYMMDD>`
- Surah: `iqra/surah-<SSS>-<slug>-<YYYYMMDD>`
- Ayah: `iqra/ayah-<SSS>-<AAA>-<short-scope>-<YYYYMMDD>`
- Automation: `automation/iqra-<loop-id>-<short-scope>-<YYYYMMDD>`
Branch names are unique per task; never reuse a branch for unrelated work or force-push over reviewed evidence.

**PR title convention:**
- `[IQRA][GOLDEN] <scope>`
- `[IQRA][GLOBAL GNN] <dimension>`
- `[IQRA][SURAH SSS] <Surah name>`
- `[IQRA][AYAH SSS:AAA] <bounded scope>`
- `[IQRA][AUTOMATION] <loop-id> <scope>`

**Required PR template fields:**
1. Parent/Mother and Child lineage; task ID; repository; branch; base SHA and proposed head SHA.
2. Exact scope, changed paths, additions/deletions and explicit out-of-scope list.
3. Stage in the bridge staircase and prerequisite PRs/commits.
4. Source manifest: source name, edition/version, URL or stable reference, retrieval date, checksum where applicable, licensing/permission status.
5. Ayah coordinate and dimension IDs D01–D26 or global IDs G01–G04; explain any not-applicable field.
6. Evidence table mapping each substantive claim/change to source, reviewer and result.
7. Test plan with RED evidence where applicable, GREEN result, exact command/workflow run and exact tested SHA.
8. AI-1 contribution summary; AI-2 independent challenge findings; human review/approval record. Never claim AI-2 review if it did not occur.
9. Commit provenance: actual Author, actual Committer, automation identity and any permitted co-author trailer evidence; disclose tool limitations.
10. Privacy, security, licensing, data-loss, offline/accessibility and external-side-effect assessment.
11. CI/check summary, review-thread status, mergeability, known blockers and rollback/recovery plan.
12. Explicit statement: no Quran verification flag is promoted by CI, merge, template inheritance or commit count.

**Role separation:**
- Human Owner: sets scope, approves source/promotion decisions and performs mandatory human approvals.
- AI-1: proposes design, implements the bounded change and supplies reproducible evidence.
- AI-2: independently checks sources, diff, tests, edge cases and unsupported claims; reports PASS/FAIL/BLOCKED with evidence.
- CI/automation: deterministic checks only; it cannot grant religious verification, Owner approval or human review.
- Merge operator: performs merge only when authorized and all platform/repository gates pass; no self-approval or bypass.

### 31.4 Night Loop — scheduled design, exact-head checks and fail-closed merge gate

The night loop is a finite, auditable cycle, not an infinite agent or an assumption that background execution exists. A scheduled workflow may be implemented only in a separate authorized PR and only after its permissions, triggers, secrets and side effects are reviewed.

**Owner authorization lease, expiry and kill switch (fail-closed):**
- A Night Loop run may act only under a prior, explicit, written Owner authorization record. The record must bind the exact repository, workflow/version, permitted branch/PR and paths, allowed operations, maximum run count, start time and UTC expiry. Broad or implied permission is invalid.
- Default lease: **one run, maximum 12 hours**, whichever ends first. The Owner may specify a shorter window; a longer or recurring lease requires a separate explicit written approval that states its reason, scope and end time. No authorization silently renews.
- The lease expires automatically at its UTC expiry, when the authorized run completes, when the named head/branch changes, or when the scope/dependencies change—whichever happens first. Expiry means stop: no new jobs, writes, retries, PR updates or merge actions under that lease.
- **Owner kill switch:** the Human Owner may revoke authorization at any time, without giving a reason. A clear written revocation in the designated PR/control record is sufficient; where the workflow is running, the operator must also disable/cancel the workflow run and revoke or suspend its granted write permissions/token where technically available. If revocation cannot be confirmed, assume the loop is stopped and do not resume.
- On revocation: stop scheduling immediately, cancel queued/in-progress jobs, prevent new writes, preserve logs and partial outputs for audit, report the exact stopped state and outstanding side effects, and leave all PRs unmerged. Do not auto-restart or transfer the authorization to another agent/operator.
- The Night Loop has **no standing merge permission**. Merge requires a separate, PR-specific Owner approval/delegation for the exact current head SHA and the repository's required human/platform gates. A Night Loop lease, green CI, prior PR approval or silence never substitutes for that approval.
- Every run records authorization reference, approver, scope, issued/expiry/revocation timestamps, workflow/run IDs and final action. Missing, ambiguous, expired or revoked authorization is BLOCKED.


**Preflight and checks, in order:**
1. Read Owner Law, current Loop State, repository instructions, current Mother/Parent contract and task-specific rules.
2. Reconcile live GitHub state: repository visibility, branch protection/rulesets, PR state, base/head SHAs, changed paths, dependencies and authorization.
3. Confirm bridge-stage prerequisites and the Owner's approval for the exact scope.
4. Validate canonical Surah/Ayah coordinates, source manifest, source version/checksum and licensing/permission evidence.
5. Validate content structure, required layers, D01–D26/G01–G04 mapping, no missing/duplicate coordinates and no copied Ayah content across Surahs.
6. Run Arabic/text integrity checks, Unicode/normalization checks and approved corpus consistency checks; automated checks are aids, not scholarly verification.
7. Run MCQ validation: exact question counts and category mapping; every answer/explanation has eligible evidence; private notebook/error-book data is excluded; unverified dimensions do not produce asserted answers.
8. Run ledger validation: one eligible row per merged/read-back Ayah; all 26 direct commit links resolve; Child PR and actual UTC `merged_at` match; verification state is read from the canonical record and never inferred.
9. Run provenance validation: actual Author/Committer, automation identity, commit sequence, no forged/backdated/empty/no-op/duplicate commits, and dimension-specific Owner co-authorship evidence where applicable.
10. Run privacy, security, dependency, license, secret-scanning, offline-package and accessibility checks required by the repository.
11. Run the complete required CI suite; capture run IDs and ensure every required check is SUCCESS on the exact current head SHA. Pending, skipped, cancelled, stale or missing required checks are not PASS.
12. Re-read the final diff, reviews and conversations; ensure all required human approvals are present, all blocking threads are resolved, mergeability is true and no new commit has made evidence stale.
13. Produce a concise evidence report: PASS/FAIL/BLOCKED/NOT TESTED per gate, exact SHAs, check URLs/run IDs, reviewers, changed paths and next action.
14. Merge is permitted only if every required gate passes, platform protection permits it, and the Owner's applicable approval/delegation is valid. Otherwise leave the PR OPEN and report.

**Fail-closed rule:** any failed, skipped, pending, stale, unavailable, contradictory or unverifiable mandatory check stops the merge path. Do not retry endlessly, suppress the error, mark it successful, lower a threshold, bypass protection or silently change scope. If an in-scope repair is safe and authorized, fix it on the same task branch and rerun the complete affected checks; otherwise stop and report the exact blocker. No merge on partial green.

**Post-merge:** verify the actual merge commit and UTC timestamp, fetch the merged files from the base branch, compare them to the approved head, rerun relevant post-merge checks, then update the appropriate append-only ledger/Loop State. A merge is not a release, deployment, publication or runtime activation.

### 31.5 GitHub platform limits, PR sizing and conflict prevention

**API rate limits:**
- Never hard-code a presumed universal request quota. Limits vary by authentication, endpoint, resource and GitHub policy.
- Respect response headers such as `X-RateLimit-Limit`, `X-RateLimit-Remaining`, `X-RateLimit-Reset`, `Retry-After` and relevant secondary-rate-limit responses.
- On primary exhaustion, stop requests until the supplied reset time. On secondary limits/abuse detection, stop and apply bounded exponential backoff with jitter only where permitted; honour `Retry-After`. Do not parallel-retry a throttled endpoint.
- Cache read-only results within the same work cycle, use conditional requests/ETags where supported, request only needed fields, paginate completely when correctness requires it, and serialize writes to a given path.
- Keep a request budget per loop; if the budget is exhausted before evidence is complete, report NOT VERIFIED and resume later. Never infer success from a partial API response.

**PR size policy (reviewability target, not a GitHub hard limit):**
- One PR = one coherent, independently testable objective.
- Prefer no more than **10 changed files** and **300 substantive added/changed lines** for routine documentation or code PRs. Larger work must be split along safe boundaries or explicitly justified in the PR with reviewer/Owner agreement.
- A single Ayah PR may exceed the routine line target only where its required 26 substantive dimensions and source evidence genuinely require it; explain the size and keep one Ayah's work isolated.
- Never split a logically atomic safety/schema migration in a way that leaves the base branch invalid. Use a staged compatibility plan and explicit dependency links.
- Avoid generated bulk diffs unless the generator, inputs, deterministic output and validation report are included.

**Conflict prevention and recovery:**
- One active writer per branch and per shared file. Use separate branches and disjoint paths for parallel work.
- Rebase/merge the latest base only after checking that the branch has no unreviewed changes and the repository's merge policy permits the operation. Do not rewrite reviewed history without explicit authorization.
- Prefer small, sequential commits with clear scope; do not have AI-1 and AI-2 both editing the same file. AI-2 reviews a fixed candidate SHA and records findings; any subsequent change invalidates that review until rechecked.
- Before resolving a conflict, preserve both sides, identify semantic differences and source-of-truth ownership, then ask for Owner direction where content, policy, source, verification or ledger meaning conflicts.
- Never choose “ours” or “theirs” automatically for Quran text, translations, evidence, verification flags, source manifests or append-only ledgers.
- After conflict resolution, inspect the complete diff, run relevant tests and all required CI again on the new exact head. Previous green checks/reviews do not transfer to a changed SHA.

### 31.6 Promotion and merge matrix — no implied approval

| Stage | Required evidence | Decision gate |
|---|---|---|
| IQRA Gate | entry-path, safety, privacy and bypass tests | Owner + required review |
| Owner | explicit scope/source/promotion decision | Human Owner |
| AI-1 + AI-2 | implementation evidence and independent review | AI-2 findings plus human review |
| IQRA core | source, schema, reading, MCQ, provenance and ledger checks | required CI + human approval |
| G01–G04 promotion | four distinct reviewed commits and global-scope validation | explicit Owner promotion approval |
| Al-Fatihah Golden Template | seven Ayahs, applicable layers/dimensions, independent review, no hidden blockers | explicit Owner approval of exact SHA |
| Surahs 002–114 | template SHA, independent Surah sources, canonical coordinates and per-Surah validation | staged Owner-approved rollout |

No later stage inherits an earlier stage's approval if its inputs, code, sources or exact head change. No automatic promotion from one green CI run.


### 31.8 Continuity — persistent state, checkpoints and next-chat handover

**Canonical continuity record:**
- The repository-root `LOOP-STATE.md` is the canonical human-readable resume checkpoint for this IQRA workstream. It must record the latest verified stopping point and must be updated on the authorized work branch/PR; do not write directly to `main` unless a separate policy explicitly authorizes that path.
- `IQRA-STATE.json` remains the machine-readable IQRA corpus/stage register. It supplements, but does not replace, `LOOP-STATE.md`. `IQRA-HANDOVER.md` may explain the reading order and operating context, but must not contradict the exact checkpoint in `LOOP-STATE.md`.
- Every checkpoint must include an ISO-8601 UTC timestamp, repository, branch, PR number/state, exact base SHA and head SHA, changed paths, latest exact-head CI summary with run URLs, review/mergeability state, blockers, work completed, work not completed, next bounded action, and the authority/approval status. List every open PR with its number, URL, branch, exact head SHA and current check state; use `UNKNOWN` or `NOT VERIFIED` when live evidence is unavailable.
- Keep a clear distinction between last verified facts and proposed next actions. Never copy a stale status forward as current, infer a merge from a green check, or claim a task completed without live read-back.

**Mandatory checkpoint events:**
1. After every PR merge: immediately read back the merged PR, actual merge commit and UTC `merged_at`; verify the merged files on the target branch; then update `LOOP-STATE.md` with the merge evidence, remaining open PRs and next permitted task. Update `IQRA-STATE.json` too when its corpus/stage facts actually change.
2. At the end of every nightly work cycle: write a final checkpoint even if no PR merged. Record the exact stopping point, all open/blocked PRs, current exact SHAs and CI states, completed and incomplete work, next action, and whether the loop stopped normally or was revoked/blocked.
3. If a cycle is interrupted, context is exhausted, a tool fails, or an agent hands work over, checkpoint before stopping whenever repository access permits. If a write is impossible, report that the checkpoint was not saved; never imply persistence.

**New-chat resume protocol — mandatory order:**
1. Read the current repository `OWNER-LAW.md`.
2. Read the repository `AGENTS.md` and the complete current `LOOP-STATE.md`; then read the linked IQRA-specific contracts/handover documents named there.
3. Reconcile every recorded PR, branch, exact head SHA, open/merged state, review and CI result against live GitHub. The checkpoint is the starting map, not permission to trust stale data.
4. Only after reconciliation, identify the next bounded action and proceed under the current Owner authorization. Do not ask the Owner to repeat facts already accurately recorded; ask only about a genuine missing or conflicting decision.
5. If the state file is missing, unreadable, contradictory or stale beyond safe reconciliation, stop the affected work and ask the Owner rather than reconstructing state from chat memory.

**Owner availability and overnight authority:**
- When the Owner is actively present and gives a decision, follow that explicit decision within repository law and platform protections. The Owner personally decides whether a PR should merge.
- When the Owner is unavailable, has not given a live merge decision, or may be asleep, the default Night Loop is **CHECK + REPORT ONLY**: inspect exact-head CI, reviews, diffs and blockers; prepare an evidence report and update the checkpoint; do not merge, enable auto-merge, or take an equivalent merge action.
- Do not infer that the Owner is awake/asleep from local time, online indicators, silence or elapsed time. Treat absence of an explicit live decision as unavailable.
- The only overnight exception is a separate prior written Owner authorization naming the exact PR, exact head SHA, permitted merge method, scope, validity window/UTC expiry and revocation method. A general merge delegation, prior green CI, an earlier approval or this Section 31.8 is not that exception. Any new head, changed scope, expired/revoked lease or changed mandatory review/check invalidates it. The Section 31.4 kill switch and fail-closed rules remain controlling.

**AI-1 / AI-2 handover record:**
- For every handover, record each AI's role and identity label, exact task/scope, branch and candidate SHA reviewed, files changed or reviewed, actions actually performed, evidence links, findings and unresolved objections.
- Record separately: **completed**, **not completed**, **blocked**, **not tested**, and **next action**. Identify who owns the next action and which exact SHA it applies to.
- AI-2 must state whether its review covers the current exact head. Any commit after its reviewed SHA invalidates that review until AI-2 rechecks the new head. Neither AI may claim the other's work, invent a review, or convert an unresolved finding into PASS.
- Handover is not approval, merge permission, Quran verification or permission to bypass any earlier gate.

**Continuity invariant:** no context reset may reset project evidence or authority. The next session resumes from the latest saved, live-reconciled `LOOP-STATE.md`, preserves all open PRs and blockers, and follows the required order: **State → live open-PR/CI checks → next authorized work**.

### 31.7 Operational invariants

- Owner authority is human authority; AI roles are assistants and cannot approve themselves.
- Four Global Dimensions are global capabilities, not 4 extra per-Ayah commits and not repeated 114 times.
- Al-Fatihah is the structural Golden Template only; its Quran content is never copied into other Surahs.
- Each Surah and Ayah retains its own source provenance, evidence, review and verification state.
- MCQ eligibility follows verified evidence, not convenience or completion pressure.
- Ledger entries follow actual merged/read-back facts, never planned or inferred facts.
- API throttling, oversized diffs, conflicts, missing reviews and uncertain provenance cause a pause/report, not a bypass.
- This section is design documentation; implementation, workflow activation, promotions and merges each require their own authorization and evidence.
