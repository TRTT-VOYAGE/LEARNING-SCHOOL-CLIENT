🔥🦅👑💎🤖🦅🔥

# B002-S012 — Secret Handling Law

**Batch ID:** B002  
**Slot ID:** DAI-0063 (origin Batch: B002)  
**Work Package ID:** DAI-0063-WP04  
**Parent:** Permanent Mother PR #53  
**Target:** `main`  
**Status:** Proposed for Human Owner review; effective after Owner merge.

## 1. Purpose

Protect repository credentials, tokens, private keys and other secrets from accidental disclosure. This law defines safe handling, prevention, incident response and evidence requirements.

## 2. Absolute rule

- A secret MUST NEVER be committed to Git, even temporarily.
- Never put a real secret in source code, documentation, examples, tests, fixtures, issue comments, PR descriptions, commit messages, screenshots or logs.
- Never ask an Owner to paste a secret into chat.
- Use approved secret stores or local environment injection. In GitHub Actions, reference configured values through `secrets.NAME`; never print or echo them.
- Use clearly fake placeholders in examples, such as `YOUR_TOKEN_HERE`, and label them as placeholders.
