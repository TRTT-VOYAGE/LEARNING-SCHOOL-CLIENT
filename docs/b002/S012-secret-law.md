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

## 3. Local files and .gitignore

- Keep local environment files such as `.env`, `.env.local` and other secret-bearing `.env.*` files out of Git.
- Ignore private key and credential container files, including `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.jks`, `*.keystore` and `*.ppk`.
- Safe templates such as `.env.example`, `.env.sample` and `.env.template` may be committed only when they contain placeholders and no real credentials.
- A `.gitignore` rule is preventive, not proof: Git does not ignore a file that is already tracked. Check staged changes before every commit.
- Never use `git add -f` to force-add a secret or credential file.
- Do not commit credentials merely because a scanner reports PASS; automated detection is bounded and cannot guarantee absence of secrets.
