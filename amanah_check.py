"""Al-Amanah: bounded, dependency-free secret-pattern checks.

Scans Git-tracked files in the current working tree. It does not inspect Git
history, remote secret stores, untracked files, or every possible credential.
Matched values are deliberately never included in findings or console output.
"""
from __future__ import annotations

import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


EXPECTED_NODE_ID = "TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM"
NODE_MANIFEST = ".github/TRTT-SPIDER-WEB-NODE.yml"
EVIDENCE_FILES = (
    "AL-AMANAH.md",
    "OWNERSHIP.md",
    "docs/BRANCH-PROTECTION-STATUS.md",
)

_SECRET_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    (
        "private-key",
        re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    ),
    (
        "github-token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b"),
    ),
    ("aws-access-key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack-token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("google-api-key", re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b")),
    ("stripe-live-secret", re.compile(r"\bsk_live_[0-9A-Za-z]{20,}\b")),
    (
        "jwt-like-token",
        re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
    ),
    (
        "credential-assignment",
        re.compile(
            r"""(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|secret[_-]?key|password|passwd)\b\s*[:=]\s*["']?(?P<value>[A-Za-z0-9_./+=-]{24,})"""
        ),
    ),
    (
        "bearer-token",
        re.compile(r"(?i)\bBearer\s+(?P<value>[A-Za-z0-9._~+/-]{24,})"),
    ),
)

_SAFE_ENV_EXAMPLES = {".env.example", ".env.sample", ".env.template"}
_PRIVATE_FILE_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".p7b", ".p7c", ".jks", ".keystore", ".ppk"}


@dataclass(frozen=True, slots=True)
class Finding:
    path: str
    line: int
    rule: str


def _is_placeholder(value: str) -> bool:
    lowered = value.strip().lower()
    return (
        lowered in {"changeme", "change-me", "replace-me", "placeholder", "example", "dummy"}
        or lowered.startswith(("your_", "example_", "placeholder_", "replace_me_"))
    )


def scan_text(text: str) -> tuple[tuple[int, str], ...]:
    """Return (line number, rule) pairs without returning matched values."""
    findings: list[tuple[int, str]] = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        for rule, pattern in _SECRET_PATTERNS:
            match = pattern.search(line)
            if not match:
                continue
            value = match.groupdict().get("value")
            if value is not None and _is_placeholder(value):
                continue
            findings.append((line_number, rule))
    return tuple(findings)


def _sensitive_filename_rule(relative_path: str) -> str | None:
    name = Path(relative_path).name.lower()
    if name == ".env" or (name.startswith(".env.") and name not in _SAFE_ENV_EXAMPLES):
        return "sensitive-env-filename"
    if Path(name).suffix in _PRIVATE_FILE_SUFFIXES:
        return "private-key-or-keystore-filename"
    return None


def scan_paths(root: Path, relative_paths: Iterable[str]) -> tuple[Finding, ...]:
    """Scan supplied repository-relative paths; report paths and rules only."""
    findings: list[Finding] = []
    for relative in sorted(set(relative_paths)):
        filename_rule = _sensitive_filename_rule(relative)
        if filename_rule:
            findings.append(Finding(relative, 0, filename_rule))
            continue

        candidate = root / relative
        try:
            raw = candidate.read_bytes()
        except OSError:
            findings.append(Finding(relative, 0, "unreadable-file"))
            continue

        # Binary media is outside this text-pattern scanner's stated scope.
        if b"\x00" in raw:
            continue
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            findings.append(Finding(relative, 0, "unreadable-text-file"))
            continue

        for line_number, rule in scan_text(text):
            findings.append(Finding(relative, line_number, rule))
    return tuple(findings)


def tracked_paths(root: Path) -> tuple[str, ...]:
    """List Git-tracked paths; fail closed if Git cannot provide the inventory."""
    result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    return tuple(path for path in result.stdout.decode("utf-8").split("\x00") if path)


def check_identity_light(root: Path) -> bool:
    manifest = root / NODE_MANIFEST
    try:
        text = manifest.read_text(encoding="utf-8")
    except OSError:
        return False
    match = re.search(r'(?m)^\s*node_id:\s*["\']?([^"\'\s]+)', text)
    return bool(match and match.group(1) == EXPECTED_NODE_ID)


def check_evidence_light(root: Path) -> bool:
    for relative in EVIDENCE_FILES:
        if not (root / relative).is_file():
            return False
    try:
        status = (root / "docs/BRANCH-PROTECTION-STATUS.md").read_text(encoding="utf-8")
        law = (root / "AL-AMANAH.md").read_text(encoding="utf-8")
    except OSError:
        return False
    return (
        "NOT VERIFIED" in status
        and "403" in status
        and "rulesets" in status.lower()
        and "Three Lights" in law
    )


def main() -> int:
    root = Path(__file__).resolve().parent
    try:
        paths = tracked_paths(root)
        findings = scan_paths(root, paths)
    except (OSError, subprocess.CalledProcessError) as error:
        # Do not print command output or file contents; they may contain secrets.
        print(f"Function light: FAIL (tracked-file inventory unavailable: {type(error).__name__})")
        print("Identity light: " + ("PASS" if check_identity_light(root) else "FAIL"))
        print("Evidence light: " + ("PASS" if check_evidence_light(root) else "FAIL"))
        return 1

    identity_ok = check_identity_light(root)
    function_ok = not findings
    evidence_ok = check_evidence_light(root)

    print(f"Identity light: {'PASS' if identity_ok else 'FAIL'}")
    print(
        f"Function light: {'PASS' if function_ok else 'FAIL'} "
        f"({len(paths)} tracked paths inspected; binary media skipped)"
    )
    for finding in findings:
        # Never print the matched text or any credential value.
        print(f"  {finding.path}:{finding.line}: {finding.rule}")
    print(f"Evidence light: {'PASS' if evidence_ok else 'FAIL'}")

    if identity_ok and function_ok and evidence_ok:
        print(
            "PASS: Al-Amanah three lights. No configured secret pattern was found "
            "in scanned tracked text files; this is not a guarantee of absence."
        )
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())
