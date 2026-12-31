# ID-STANDARD
Mother: B001 | One canonical identity, one meaning.
Rule: no reuse, no silent reassignment after PASS.

## Canonical identity
- Batch ID: B001 to B100.
- Slot ID: DAI-0001 to DAI-5000.
- Origin Batch: mandatory for every Slot.
- Work Package: DAI-xxxx-WP01 to DAI-xxxx-WP20.
- PR ID: Bxxx-Syyy-Pnnn.
- Branch: lowercase, scoped to one work package.

## Mapping laws
- Verify every Slot against the Master Blueprint.
- One Feature ID belongs to one Origin Batch.
- PR ID and Feature ID are separate namespaces.
- Work Package belongs to exactly one Feature ID.
- Parent identity must exist before child identity.
- Never allocate an ID by guess or convenience.
- Unused feature slots remain Unspecified.

- Missing or ambiguous identity means BLOCKED.
- Duplicate assignment means STOP.
- Owner verdict settles an identity conflict.

## Current approved example
- Batch: B002.
- Slot: DAI-0056 (origin Batch: B002).
- Work Package: DAI-0056-WP01.
- PR title: B002-S005-P001.
- Parent: Mother PR #53.

## Enforcement boundary
- This document defines the identity contract.
- Documentation alone does not prove CI enforcement.
- Automated validation requires its own tested implementation.

## Proof
- Existing example: B001-S008-P001, PR #146.
- Ideal first, convenience later.
