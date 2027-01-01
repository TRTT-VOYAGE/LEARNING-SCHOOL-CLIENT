🔥🦅👑💎🤖🦅🔥

# DAI-1351-WP01 — TRTT-BONDU-TRAP-CHALLENGE

- **Batch:** B028 — Education / Learning media, offline & engagement
- **Feature:** DAI-1351 (origin Batch: B028)
- **PR ID:** B028-S001-P001 · **CHAIN:** PR-26
- **Dependencies:** DAI-1001-WP01 and DAI-0901-WP01.
- **Parent:** Mother PR #53 (permanent reference only)
- **Status:** Specified; implementation belongs to its bounded Child PR.

## User outcome
A learner can send a friend a single-question challenge link and the recipient can compare both picks side by side, then issue a counter-challenge.

## Scope
- Build a shareable URL with `challenge`, `from` and `pick` query parameters.
- The receiver sees sender name and challenge question with four options.
- After answering, show both picks, each correctness state and a clear comparison.
- Offer `পাল্টা চ্যালেঞ্জ পাঠাও` and `পুরো কুইজ খেলো`.
- Construct a local `challenge_session` matching the Owner's sample shape, with `created_at` in UTC.

## Non-goals and limitation
No backend, short-link service, identity verification, remote result synchronization, notifications or friend contact discovery. The link carries sender name and pick; comparison is shown in the receiver's browser. The sender does not receive the receiver's answer unless it is separately shared.

## Acceptance criteria
1. Challenge URL round-trips question ID, sender name and sender pick safely.
2. Unknown question IDs and malformed values fail closed with a readable message.
3. Receiver can answer and sees sender/receiver choices side by side with correctness.
4. Counter-challenge creates a new valid link from receiver's own pick.
5. Full quiz link works.
6. Session object contains the agreed fields and UTC timestamp.
7. No private contact details or learner account identifiers are added to the URL.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
