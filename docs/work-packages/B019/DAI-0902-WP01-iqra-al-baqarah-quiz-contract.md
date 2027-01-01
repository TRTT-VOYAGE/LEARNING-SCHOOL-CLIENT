🔥🦅👑💎🤖🦅🔥

# DAI-0902-WP01 — IQRA Al-Baqarah Learning Quiz Dataset

- **Batch:** B019 — Education / Question bank organization
- **Feature:** DAI-0902 (origin Batch: B019)
- **PR ID:** B019-S002-P001 · **CHAIN:** PR-22
- **Parent:** Mother PR #53 (permanent reference only)
- **Status:** Specified; implementation belongs to its bounded Child PR.

## User outcome
Learners can check understanding of five supplied Al-Baqarah reading segments through five stable MCQs with four choices and short learning reflections.

## Source of truth and religious-content boundary
- Use the exact five-question JSON payload supplied by the Human Owner. Only the IDs are the approved normalized form `iqra_02_01`–`iqra_02_05`; preserve all other supplied wording, options, correct values, `trap_reason` and `trick`.
- Verse references are limited to Al-Baqarah 2:62, 2:65–66, 2:67–71, 2:74 and 2:81–82.
- Do not invent Arabic text or verse quotations. These are learning reflections, not tafsir, fatwa or a substitute for qualified scholarship.

## Scope
Create `data/iqra-al-baqarah-quiz.json` with exactly five records and the seven fields specified by the Owner payload.

## Non-goals
No new Quran text, Arabic quotation, tafsir, fatwa, external source import, backend, account, personal reading-history claim or production feature.

## Acceptance criteria
1. Exactly five unique IDs in the exact requested order.
2. Each question has four options and its correct answer appears in the options.
3. All user-supplied text is preserved; only the approved ID normalization is applied.
4. JSON parses and every Surah reference matches the supplied reference.
5. Learning notes are clearly labelled as study aids, not authoritative exegesis.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
