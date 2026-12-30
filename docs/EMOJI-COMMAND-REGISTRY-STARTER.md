# Emoji Command Registry — Starter Set

**Status:** Initial machine-readable starter registry; not the completed one-million-command catalogue.

- `data/emoji-command-registry.json`: 17 records (7 identity/signature signals and first 10 numbered commands).
- `schemas/emoji-command-registry.schema.json`: JSON Schema for the registry envelope and record fields.
- `scripts/validate_emoji_registry.py`: standard-library validator for required fields, unique IDs/emojis/names, permission classes, counts and governance invariants.

The emoji, canonical names and English meanings are imported from the published dictionary. Bangla meanings and action metadata are proposed translations/metadata, not separately Owner-approved amendments. `PUBLISHED_REFERENCE` identifies the source entry, not approval of newly drafted metadata. BOSS RULE remains governance metadata, not a command. Only IDs with actual records are assigned; one million is namespace capacity, not populated output.

Run from repository root:

```bash
python3 scripts/validate_emoji_registry.py
```

The validator is not yet wired into CI. No production command execution is implemented or claimed.

Next: review translations and metadata, then add further published dictionary records in distinct, reviewable increments. Do not create placeholder rows to inflate counts.
