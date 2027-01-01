🔥🦅👑🔒
# IQRA Quiz Delivery Law — Owner Instruction 2027-01-01

**Scope:** IQRA Quran-learning quiz content in `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM` only.
**Long-term goal:** accurate, source-grounded learning coverage of all 114 Surahs.

## 1. Five questions per PR
- Every IQRA quiz Child PR adds exactly five questions—no more and no fewer.
- Questions must be short, clear, single-answer MCQs with four distinct options, one correct answer, and concise feedback.
- A PR must not mix another product lane or unrelated system.

## 2. Source verification state
- Every new question record begins with `verified: false`.
- Check the question, keyed answer and Surah/Ayah reference against the exact cited Quran source before changing the record to `verified: true`.
- Store the exact Quran.com ayah URL, translation/source label and verification date with the question.
- Do not use tafsir, inferred context or personal opinion as if it were the Quran text. If an item depends on interpretation or is ambiguous, keep it unverified and do not ship it as a green question.
- The word VERIFIED means the cited ayah was checked for the factual question and answer; it is not a religious certification or substitute for qualified scholarship.

## 3. Separate Surah/batch files and ordered IDs
- Keep each five-question batch in its own file under `data/iqra-batches/`; do not append new batches to the legacy `data/iqra-quiz.json` file.
- Append one manifest entry per batch. A batch file has a unique path and an isolated regression test.
- IDs are contiguous and allocated in Quran reading order; PR merge order follows the same sequence.
- Separate Surah lanes may be prepared independently only when their IDs, file paths and dependencies are allocated without overlap. Do not leapfrog the canonical ID/merge order.

## 4. Compounding report target
- The first report target is 8 green IQRA PRs; each subsequent report target doubles: 16, 32, 64, 128, and onward.
- Count only real, opened PRs with exactly five questions and verified exact-head CI PASS as GREEN.
- Report non-green PRs separately; never pad a target with empty, duplicate or unverified PRs.
- Each work session is finite and evidence-based. This law does not claim unattended background execution or authorize fabricated work.

## 5. Error and correction integrity
- Never hide an incorrect question, wrong answer, wrong reference or failed check.
- Record the original PR, exact faulty question/answer, evidence, and reason for correction.
- Close a faulty unmerged PR only with an explicit correction explanation; preserve the PR and failure history.
- Open a separate correction PR with a new stable ID and link to the original. Never put a known-bad question into the green/merge table.
- If a faulty question was already merged, do not erase its history; open a correction PR and clearly report the defect and fix.

## 6. Human authority and protected scope
- The Human Owner personally verifies and merges PRs. AI may prepare, test and open PRs but never merges or enables auto-merge.
- Do not wait for a merge to prepare independent, safely stackable IQRA work; show explicit parent dependencies and exact merge order.
- Mother PR #53 must remain OPEN / DRAFT / UNMERGED and unchanged.
- All non-IQRA lanes are closed for new work under this instruction.

## 7. Progress reporting
Every report records total IQRA PRs opened, green PRs, questions added, source-verified question count, Surah/Ayah coverage per lane, correction history, exact merge order and Mother #53 status. A Surah is not complete merely because one PR touched it; only its full planned scope and evidence can establish completion.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
