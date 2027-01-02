🔥🦅👑💎🤖🦅🔥
# DAI-0902-WP19 — IQRA canonical basmala boundary correction 108:001

Batch ID: B019
Slot ID: DAI-0902 (origin Batch: B019)
Work Package ID: DAI-0902-WP19
PR ID: B019-S022-P001
Parent: IQRA full Tanzil 86-ayah reconciliation PR #289; target main.
Permanent Mother: PR #53 (reference only; OPEN / DRAFT / UNMERGED; untouched).

## Scope
Correct exactly one Quran ayah record: `data/iqra-ayahs/108-001.json`.
- Store the Tanzil basmala separately as `basmala_arabic`.
- Keep `text_arabic` limited to the ayah itself; exception 001:001 remains unchanged as the Basmala is that ayah.
- Source: Tanzil Uthmani 1.1; source artifact SHA-256 `22e4ab59334856c97546b71bb4fd21ef614b58acadf036c1e62fe2bac67ad0cc`.
- Use the exact Tanzil Unicode sequence for 108:001; no Unicode normalization.
- Keep `verification.verified=false`; do not create quiz questions.

## Acceptance
- Exactly one ayah JSON record is changed by this correction.
- `basmala_arabic` equals the exact source prefix `بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ`.
- `text_arabic` equals the source ayah suffix exactly.
- `source.text_sha256` hashes only `text_arabic`.
- IQRA validator and all exact-head CI checks pass; merge prohibited unless CI is 10/10 SUCCESS and all other gates pass.

BISMILLAH FIRST. TRUTH ALWAYS. HUMAN LEADS. AI ASSISTS. GITHUB PROVES.

Correction gate prerequisite: policy PR #296 is merged at `58175bf7489a002a3b070c7d4adf1273a302e3bf`; re-run all exact-head checks against the updated base policy.
