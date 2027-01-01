🔥🦅👑💎🤖🦅🔥
# TRTT-BONDU-SURJO — জন্মসনদ

**BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**

## ১. পরিচয়

- **সিস্টেমের নাম:** TRTT-BONDU-SURJO
- **Initiative:** IQRA-001 — পড়ো, শেখো, তারপর বানাও
- **Work Package:** IQRA-001-WP03
- **Checkpoint marker:** S022 — Owner-requested sequence marker; এটি DAI Slot ID নয়।
- **PR ID:** IQRA-001-P003
- **Parent:** Permanent Mother PR #53 (reference only; protected and unchanged)
- **Repository:** `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`
- **Target:** `main`

## ২. উদ্দেশ্য

TRTT-BONDU-SURJO হলো IQRA-র ১১৪ সূরার কাঠামোগত catalogue এবং সত্য-নির্ভর log-entry generator। সূরার নম্বর, নাম ও আয়াত সংখ্যা একক JSON source থেকে আসবে। Generator কেবল কাঠামো তৈরি করবে; কোনো শিক্ষা, ব্যাখ্যা, তাফসির, ব্যক্তিগত উপলব্ধি বা আমল বানিয়ে পূরণ করবে না।

## ৩. তথ্যের উৎস ও সত্যের সীমা

- Catalogue source: [Quran.com — Surah List](https://quran.com/surahs)।
- Fields: canonical Surah number, Quran.com-এর simple name, and ayah count.
- Catalogue-এ ঠিক ১১৪টি unique, contiguous Surah record থাকবে; প্রতিটি ayah count positive integer হতে হবে।
- Data source-এর snapshot date এবং source URL `data/surahs.json`-এ থাকবে।
- এটি metadata catalogue; Quran text, translation, tafsir বা religious ruling নয়।
- কোনো count বা name অনিশ্চিত হলে অনুমান নয়—validation fail এবং correction request।

## ৪. Generator contract

- Input: `data/surahs.json`।
- Output: `docs/iqra/IQRA-LOG.md`-এ Surah 011–040-এর entry, আগের entry-র একই section format-এ।
- প্রতিটি নতুন entry-তে ayah count JSON থেকে আসবে।
- **শিক্ষা (এক লাইন): NOT FILLED**
- **কাজে লাগানো (এক লাইন): NOT FILLED**
- **আমার নিজের ভাষায়:** সম্পূর্ণ খালি থাকবে।
- Generator idempotent হবে; পুনরায় চালালে duplicate entry তৈরি করবে না।
- আগে থেকে থাকা বা মানুষের লেখা content overwrite করবে না; partial conflict হলে error দিয়ে থামবে।

## ৫. আলাদা অগ্রগতি হিসাব

- **Structure:** 40/114 — Surah 001–040-এর log entry কাঠামো আছে।
- **Education notes filled:** 10/114 — প্রথম ১০টি entry-তে শিক্ষা ও প্রয়োগের নোট আছে।
- **Surah 011–040 education:** NOT FILLED; এগুলোকে শেখা বা সম্পন্ন বলা যাবে না।
- **Personal reflection:** নতুন ৩০টি entry-তে Owner-এর নিজের ভাষার ঘর খালি।
- **Completed tracker:** বিদ্যমান `iqra.py`-এর 1/114 state অপরিবর্তিত; structure count বা education-note count completed count নয়, এবং ব্যক্তিগত পাঠের স্বাধীন প্রমাণও নয়।

## ৬. Acceptance criteria

1. `data/surahs.json`-এ ১১৪টি সঠিক নম্বর, নাম ও ayah count থাকবে; ১–১১৪ ধারাবাহিক ও duplicate-মুক্ত।
2. Quran.com source URL এবং verification date data file-এ থাকবে।
3. Generator JSON থেকে 011–040-এর ঠিক ৩০টি log entry তৈরি করবে।
4. প্রতিটি generated entry-র ayah count JSON-এর সঙ্গে মিলবে।
5. শিক্ষা ও প্রয়োগের field-এ `NOT FILLED`; নিজের ভাষার field ফাঁকা থাকবে।
6. Generator পুনরায় চালালে duplicate হবে না এবং পুরোনো 001–010 entry বদলাবে না।
7. Tests catalogue integrity, generated placeholders, idempotence এবং log read-back যাচাই করবে।
8. এই PR-এর ঠিক চারটি sequential commit থাকবে; merge বা deployment এই work package-এর অংশ নয়।

## ৭. সীমা

Documentation, metadata JSON, generator ও tests ছাড়া অন্য কোনো product/runtime, database, authentication, deployment, Pages settings, release, external account, secret বা অন্য repository পরিবর্তন হবে না। IQRA-র independent namespace বজায় থাকবে; DAI Slot/Batch identity বরাদ্দ বা পরিবর্তন হবে না।

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**


{% include reader-guide.html what="IQRA Surah catalogue ও blank learning-log generator-এর পরিচয়।" audience="IQRA contributor এবং catalogue structure যাচাইকারীদের জন্য।" next_label="IQRA Learning Charter" next_url="/iqra/IQRA-CHARTER.html" %}
