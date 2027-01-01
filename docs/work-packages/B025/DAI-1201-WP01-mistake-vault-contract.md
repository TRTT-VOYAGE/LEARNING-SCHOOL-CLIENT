🔥🦅👑💎🤖🦅🔥

# DAI-1201-WP01 — TRTT-BONDU-MISTAKE-VAULT

- **Batch:** B025 — Education / Mistake notebook, bookmarks & history
- **Feature:** DAI-1201 (origin Batch: B025)
- **PR ID:** B025-S001-P001 · **CHAIN:** PR-25
- **Dependencies:** DAI-1001-WP01, DAI-0901-WP01 and DAI-0902-WP01.
- **Parent:** Mother PR #53 (permanent reference only)
- **Status:** Specified; implementation belongs to its bounded Child PR.

## User outcome
A learner can revisit incorrect answers after a 24-hour lock, resolve a trap by answering correctly, and see a simple learning streak.

## Scope and state contract
- Auto-capture each incorrect quiz response into browser-local `mistake_vault`.
- Store stable question ID, source module, previous wrong pick, fail count, UTC `unlock_at` and status.
- Show the question and all four options; lightly strike the previously wrong option.
- Correct retry resolves/removes the vault item and shows `ফাঁদ জয়! ব্যাংক থেকে মুক্ত ✅`.
- Incorrect retry increments `fail_count`, stores the latest wrong choice and resets the 24-hour timer.
- Render UTC timestamps in the browser's local time zone using `Intl.DateTimeFormat` / `toLocaleTimeString()`.
- Streak is based on consecutive local calendar dates with at least one resolved item.

## Non-goals and privacy
No account sync, server, cloud storage, production personal notebook, analytics or cross-device recovery. State lives only in current-browser localStorage; anyone with access to that browser profile may see it.

## Acceptance criteria
1. Each wrong quiz answer is captured once per question ID; repeated failures update that item rather than creating uncontrolled duplicates.
2. Retry is disabled until 24 hours after the latest failure.
3. A correct retry resolves the item and updates the daily streak deterministically.
4. A wrong retry increments fail count and starts a fresh 24-hour lock.
5. UTC remains stored while displayed unlock time follows the browser time zone.
6. Empty vault, unavailable localStorage, invalid stored JSON and expired lock states are handled.
7. No student identity or account data is collected.

**BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.**
