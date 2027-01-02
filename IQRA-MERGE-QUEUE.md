# IQRA Foundation Merge Queue

**Owner-only merge.** Do not merge automatically or by the AI.

| Order | Foundation | PR | Branch | Required before next |
|---:|---|---:|---|---|
| 1 | A — GitOps | #270 | `iqra/foundation-a-gitops` | Owner review + exact-head CI green |
| 2 | B — Validator | #271 | `iqra/foundation-b-validator` | A merged; validator and negative fixture CI green |
| 3 | C — Master Register | #272 | `iqra/foundation-c-master-register` | B merged; 114-Surah register CI green |

After all three are merged, read back their files from `main` and verify CI on the resulting main head. The Owner-authorized first pilot is exactly seven Al-Fatihah ayahs (`001:001`–`001:007`) in one PR, with a one-time authorization marker and exact seven-file CI gate. After this pilot, the default one-ayah-per-PR rule resumes. Subsequent stage ceilings remain 1 → 2 → 4 → 8 → 16 → 32 → 64; no stage above 64 without a new Owner instruction.

Mother PR #53 is not part of this queue and must remain untouched.
