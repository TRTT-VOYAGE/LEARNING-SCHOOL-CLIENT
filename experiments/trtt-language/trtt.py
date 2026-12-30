#!/usr/bin/env python3
"""A small, strict interpreter for the emoji-token TRTT language."""

from __future__ import annotations

import argparse
import hashlib
import hmac
import os
import re
import sys
from pathlib import Path

SEAL = "🔥🦅👑💎🤖🦅🔥"
START = "🔥 START"
SIGNATURE_RE = re.compile(r'^🔏 SIGNATURE "([0-9a-f]{64})"$')
COMMANDS = (
    (re.compile(r'^👑 OWNER "([^"\r\n]+)"$'), "OWNER"),
    (re.compile(r'^🦅 SAY "([^"\r\n]*)"$'), "SAY"),
    (re.compile(r'^🤖 ASSIST "([^"\r\n]*)"$'), "ASSIST"),
    (re.compile(r"^💎 VALUE (-?(?:0|[1-9][0-9]*))$"), "VALUE"),
)


class TRTTError(Exception):
    """Raised when a TRTT source file is invalid or cannot be trusted."""


def _canonical_payload(lines: list[str], signature_index: int) -> bytes:
    return ("\n".join(lines[:signature_index]) + "\n").encode("utf-8")


def parse(source: str, *, require_signature: bool = False) -> list[tuple[str, str]]:
    # Keep line contents exact apart from surrounding whitespace; blank lines are ignored.
    lines = [line.strip() for line in source.splitlines() if line.strip()]
    if not lines or lines[-1] != SEAL:
        raise TRTTError("SEAL BROKEN. OWNER MISMATCH.")
    if lines[0] != START:
        raise TRTTError("ERROR: 🔥 START missing")

    body = lines[1:-1]
    signature_index = next(
        (i for i, line in enumerate(body) if line.startswith("🔏 SIGNATURE ")),
        None,
    )
    if signature_index is not None:
        match = SIGNATURE_RE.fullmatch(body[signature_index])
        if not match:
            raise TRTTError("ERROR: malformed signature")
        if signature_index != len(body) - 1:
            raise TRTTError("ERROR: signature must be the final directive before the seal")
        key = os.environ.get("TRTT_HMAC_KEY")
        if not key:
            raise TRTTError("ERROR: TRTT_HMAC_KEY is required to verify this signature")
        expected = hmac.new(
            key.encode("utf-8"),
            _canonical_payload(lines, signature_index + 1),
            hashlib.sha256,
        ).hexdigest()
        if not hmac.compare_digest(match.group(1), expected):
            raise TRTTError("ERROR: signature verification failed")
    elif require_signature:
        raise TRTTError("ERROR: signed source required; 🔏 SIGNATURE missing")

    commands: list[tuple[str, str]] = []
    for line in body[:signature_index] if signature_index is not None else body:
        for pattern, command in COMMANDS:
            match = pattern.fullmatch(line)
            if match:
                commands.append((command, match.group(1)))
                break
        else:
            raise TRTTError(f"UNKNOWN WORD: {line}")

    if not commands:
        raise TRTTError("ERROR: program contains no commands")
    return commands


def run(path: str | Path, *, require_signature: bool = False) -> list[str]:
    try:
        source = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise TRTTError(f"ERROR: cannot read source file: {exc}") from exc
    output: list[str] = []
    for command, value in parse(source, require_signature=require_signature):
        if command == "OWNER":
            output.append(f"OWNER: {value}")
        elif command == "SAY":
            output.append(value)
        elif command == "ASSIST":
            output.append(f"AI: {value}")
        elif command == "VALUE":
            output.append(f"VALUE: {value}")
    output.append(f"SEAL OK {SEAL}")
    return output


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a .trtt source file.")
    parser.add_argument("source", help="path to a .trtt source file")
    parser.add_argument(
        "--require-signature",
        action="store_true",
        help="reject unsigned programs and verify signed programs with TRTT_HMAC_KEY",
    )
    args = parser.parse_args()
    if not args.source.endswith(".trtt"):
        print("ERROR: source file must use the .trtt extension", file=sys.stderr)
        return 2
    try:
        for line in run(args.source, require_signature=args.require_signature):
            print(line)
    except TRTTError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
