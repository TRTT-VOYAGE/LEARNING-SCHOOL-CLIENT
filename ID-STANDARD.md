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

## Independent IQRA namespace — Owner-approved exception

- **Namespace:** `IQRA`, independent from the DAI Batch/Slot namespace.
- **First Feature ID:** `IQRA-0001` = the first IQRA journey Feature.
- Future Surah Features receive distinct sequential IDs in the `IQRA-xxxx` namespace when specified; never reuse or silently reassign an ID.
- **Work Package:** `IQRA-xxxx-WP01` through `IQRA-xxxx-WP20`, attached to exactly one IQRA Feature ID.
- **PR ID:** `IQRA-xxxx-Pnnn`; PR identity remains separate from Feature ID.
- **Batch / Slot / Origin Batch:** `N/A` for an Owner-approved standalone IQRA Feature. IQRA is outside B001–B100 and is not a DAI Slot.
- This is an explicit standalone-namespace exception, not a renumbering or expansion of the DAI Slot catalogue.
- DAI-0001–DAI-5000 and their B001–B100 origin mappings remain reserved for the existing Master Blueprint.
- Existing assignments remain unchanged: **B002-S009 / DAI-0060 = Al-Amanah**.
- Missing or ambiguous IQRA identity means BLOCKED; duplicate assignment means STOP.
- The Owner-approved namespace decision is the authority for this exception; any future change requires a new explicit Owner decision.

## Proof
- Initial IQRA Feature: `IQRA-0001`.
- Parent / permanent ledger: Mother PR #53.
- DAI Slot namespace and existing assignments preserved.
