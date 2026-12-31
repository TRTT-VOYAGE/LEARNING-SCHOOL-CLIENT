# AL-AMANAH — Repository Trust & Integrity

**Identity**
- Batch: `B002`
- Slot / Feature: `DAI-0060` (origin Batch: `B002`)
- Human name: **Al-Amanah**
- Work Package: `DAI-0060-WP01`
- Parent: Mother PR #53
- Target: `main`
- Repository: `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`

## Niyyah and purpose

Al-Amanah means treating repository identity, entrusted files, credentials, ownership boundaries and evidence honestly. A green check is a measured result, not a promise that every possible risk is absent.

This work establishes a small, dependency-free repository scanner and tests. It corrects the repository node identity, documents who is accountable for each path, and records the actual GitHub branch-protection evidence boundary.

## Three Lights — the acceptance law

1. **Name light — identity is correct.** The node manifest identifies this exact repository as `TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM`, not a previous or neighbouring repository.
2. **Function light — the work matches the name.** The Al-Amanah checker scans tracked working-tree files for configured secret patterns and sensitive credential-file names. Findings report only path, line and rule; secret values are never printed.
3. **Evidence light — proof exists.** Unit tests and GitHub Actions run on the exact PR head. Ownership and branch-protection evidence are documented with limitations. An unverified control is never described as PASS.

All three lights must pass for the automated Al-Amanah check to report PASS.

## Security scan boundary

- The scanner checks files tracked by Git in the current working tree, including configured high-confidence token, key and credential-assignment patterns.
- It does not scan commit history, untracked files, GitHub-hosted secret stores, external systems or every possible secret format.
- It is a useful detection layer, not a guarantee that the repository contains no secret.
- It does not replace GitHub Secret Scanning, push protection, incident response or credential rotation.
- Findings never include matched secret text. A detected credential must be handled through a separate authorized security process; do not copy it into an issue, PR or log.
- The scanner must fail closed when it finds a configured pattern or cannot enumerate the tracked working-tree files.

## Ownership and authority

The repository is owned by `@TRTT-VOYAGE`. Abu Taher is the Human Owner and final decision-maker. DIAMOND KING AI is an assistant and implementation agent, never the Owner or a rights holder by assumption. See [OWNERSHIP.md](OWNERSHIP.md) for the path-by-path responsibility map.

## Branch protection truth

Repository law and GitHub enforcement are separate things. The current read-only evidence is recorded in [Branch Protection Status](docs/BRANCH-PROTECTION-STATUS.md). The branch-protection API returned HTTP 403 to the connected integration, while the visible rulesets endpoint returned an empty list. Therefore protection is **NOT VERIFIED**; this document does not claim that protection is definitely enabled or definitely absent.

## Non-goals

- No changes to GitHub branch-protection settings, rulesets, repository permissions or CODEOWNERS policy.
- No deployment, release, publication, workflow dispatch, secret-store access or credential rotation.
- No scan of Git history or remote secret stores.
- No claim of zero secrets, complete security certification or production readiness.
- No change to DAI numbering, the Master Blueprint, IQRA namespace or Mother PR #53.

## Verification

Run locally or in CI:

```bash
python -m unittest -v test_amanah_check
python amanah_check.py
```

The CI result applies only to the exact commit tested. Review the report and limitations before making a security decision.

---

**BISMILLAH FIRST. TRUTH ALWAYS. HUMILITY BEFORE ALLAH.**  
**Name → Function → Evidence.**
