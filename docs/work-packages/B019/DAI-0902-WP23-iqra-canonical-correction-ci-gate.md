🔥🦅👑💎🤖🦅🔥
# DAI-0902-WP23 — IQRA Owner-authorized canonical correction gate

Batch ID: B019
Slot ID: DAI-0902 (origin Batch: B019)
Work Package ID: DAI-0902-WP23
PR ID: B019-S026-P001
Parent: IQRA correction PRs #290–#295; target main.
Permanent Mother: PR #53 (reference only; OPEN / DRAFT / UNMERGED; untouched).

## Scope
Repair the headless validation policy so that six separately scoped, Owner-authorized corrections to existing ayah records can pass only when exact source text, Basmala separation, ayah-only SHA-256, unchanged verification state, one-record scope, and matching work-package evidence are all proven.

The allowlist is permanent and read from `origin/main`; a correction PR cannot authorize itself. No tests are skipped, weakened, or bypassed. All other existing-record changes remain blocked unless they are verification-only promotions.

## Source
Tanzil Uthmani 1.1 SHA-256: `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`.
Owner decision date: 2027-01-02.

## Acceptance
- Existing complete-Surah and human-review promotion gates remain intact.
- Only one of the six exact allowlisted ayah records may be changed per correction PR.
- Basmala field, exact ayah Unicode, text hash, unchanged verification=false, and exact work-package file are checked.
- Unlisted, multi-record, normalized, extra-field or quiz-content changes fail closed.
- The policy PR and every correction PR require all 10/10 CI checks SUCCESS before any merge.
- Mother #53 remains untouched.

BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.
