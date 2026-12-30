# TRTT Language v1 — The Falcon-Fire Language

TRTT is a tiny, experimental, emoji-token programming language with a Python
interpreter. This first version is deliberately small: it demonstrates a
strict grammar, deterministic output, and a required end-of-program seal.

## Quick start

Requires Python 3.10+ and no third-party packages.

```sh
cd experiments/trtt-language
python trtt.py hello.trtt
python -m unittest discover -s tests -v
```

The test suite includes 11 checks covering the grammar, seal handling, and
valid, missing, malformed, tampered, and incorrectly keyed HMAC signatures.

Expected output:

```text
OWNER: ABU TAHER
HUMAN LEADS
AI: AI ASSISTS
VALUE: 7429
GITHUB PROVES
SEAL OK 🔥🦅👑💎🤖🦅🔥
```

## v1 grammar

A source file must begin with `🔥 START` and end with the exact seal
`🔥🦅👑💎🤖🦅🔥`. Directives are case-sensitive and must match exactly:

| Token | Meaning |
|---|---|
| `👑 OWNER "name"` | Declares the displayed owner label |
| `🦅 SAY "text"` | Prints text |
| `🤖 ASSIST "text"` | Prints an AI-assistance label |
| `💎 VALUE integer` | Prints an integer value |
| `🔏 SIGNATURE "64-hex-digits"` | Optional HMAC-SHA256 signature; final directive before the seal |

Unknown directives, malformed values, a missing start marker, or a changed seal
stop execution. The interpreter does not execute Python or shell code embedded
in a TRTT file.

## Seal versus identity

The visible emoji seal is a syntax/integrity marker, **not proof of authorship**.
Anyone who can edit a file can copy the visible seal. The `OWNER` directive is
also a display label, not an authenticated identity.

For authenticated integrity, v1 supports an optional HMAC-SHA256 signature.
Keep the secret outside the repository:

```sh
export TRTT_HMAC_KEY='use-a-long-random-secret-kept-outside-git'
```

The signature is calculated over every nonblank source line before the
signature directive, joined with LF and ending in LF. Run signed files with
`python trtt.py signed.trtt --require-signature`. Never commit the HMAC key.
For public verification without sharing a secret, a future version should use
public-key signatures (for example Ed25519).

## Scope and status

This is an experimental v1 language prototype, not a production language,
sandbox, cryptographic identity system, or GitHub-recognized language. The
repository path is an incubator location; it does not create a separate
`TRTT-LANGUAGE` GitHub repository.
