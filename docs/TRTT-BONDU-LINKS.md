---
title: TRTT-BONDU-LINKS
layout: default
---

# TRTT-BONDU-LINKS — Website Navigation Birth Certificate

**BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**

## ১. সিস্টেমের পরিচয়

- **সিল করা নাম:** TRTT-BONDU-LINKS
- **Parent system:** TRTT-BONDU website / TRTT-BONDU-PAGES
- **Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`
- **Batch / Slot:** `B002` · `DAI-0072 (origin Batch: B002)`
- **Work Package:** `DAI-0072-WP02`
- **PR identity:** `B002-S021-P002`
- **Public website:** `https://trtt-voyage.github.io/TRTT-DIAMOND-AI-PLATFORM/`
- **Pages source:** `main` branch, `/docs` folder (existing Owner-configured source; this work does not change settings).

## ২. উদ্দেশ্য

TRTT-BONDU হলো repository-র documentation website ও জ্ঞান-প্রবেশদ্বার। মানুষ যেন GitHub repository browser-এ না গিয়েই website-এর ভেতরে এক পৃষ্ঠা থেকে অন্য পৃষ্ঠায় যেতে পারেন—এই navigation contract প্রতিষ্ঠা করাই TRTT-BONDU-LINKS-এর কাজ।

## ৩. Navigation law

1. Website menu এবং documentation cross-links একই GitHub Pages site-এর ভেতরের published page-এ যাবে।
2. Markdown source file-এর `.md` URL নয়; Jekyll-rendered `.html` page path ব্যবহার করতে হবে।
3. Link-এ Jekyll `relative_url` filter ব্যবহার করতে হবে, যাতে site base path পরিবর্তিত হলেও internal navigation ঠিক থাকে।
4. Homepage-এ external GitHub link একটিই থাকবে এবং তার label হবে **Source code**।
5. GitHub repository browser, README, raw file, workflow log বা PR page-এ পাঠানো link website navigation হিসেবে ব্যবহার করা যাবে না।
6. Public website URL plain text হিসেবে দেখানো যাবে; navigation link হিসেবে GitHub-এর বাইরে অন্য destination যোগ করা হবে না।
7. Website navigation documentation-only। Main platform, product code, Pages settings, workflow, deployment বা release এই work package-এর scope নয়।

## ৪. Website navigation map

- [TRTT-BONDU homepage]({{ '/' | relative_url }})
- [TRTT Compound Loop]({{ '/TRTT-COMPOUND-LOOP.html' | relative_url }})
- [TRTT-BONDU-OPOS]({{ '/TRTT-BONDU-OPOS.html' | relative_url }})
- [TRTT-BONDU-PAGES]({{ '/TRTT-BONDU-PAGES.html' | relative_url }})
- [IQRA Learning Charter]({{ '/iqra/IQRA-CHARTER.html' | relative_url }})
- [IQRA Learning Log]({{ '/iqra/IQRA-LOG.html' | relative_url }})
- [DIAMOND AI System Map]({{ '/DIAMOND-AI-SYSTEM-MAP.html' | relative_url }})

## ৫. Status ও evidence boundary

- **Pages:** LIVE — Human Owner confirmed the public website is live.
- **Navigation links:** PROPOSED in this work package; final public rendered-link verification remains pending.
- **Deployment evidence:** Existing GitHub Pages workflow run `#193` completed successfully for commit `31543d9ee783a37f58ffde4c230ae326f9a79910`.
- **Independent public URL/rendered-content read-back by AI:** **NOT VERIFIED** in this environment. A successful workflow run is not proof that every public page or menu link renders correctly.
- **Change boundary:** no Pages settings, deployment workflow, release, production runtime or main product platform is changed.

## ৬. Acceptance criteria

- [ ] Homepage navigation points only to published internal documentation pages, plus the single external **Source code** link.
- [ ] Internal page links use rendered `.html` paths with `relative_url`.
- [ ] README contains the public website link.
- [ ] LOOP-STATE records `PAGES LIVE, LINKS PROPOSED` with the exact work-package identity.
- [ ] The complete PR contains exactly four sequential commits and only the four authorized files.
- [ ] Mother PR #53 remains OPEN / DRAFT / UNMERGED and unchanged.

## ৭. Related pages

- [Homepage]({{ '/' | relative_url }})
- [TRTT-BONDU-PAGES]({{ '/TRTT-BONDU-PAGES.html' | relative_url }})
- [TRTT-BONDU-OPOS]({{ '/TRTT-BONDU-OPOS.html' | relative_url }})

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
