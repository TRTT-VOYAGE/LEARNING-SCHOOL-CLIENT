"""Unit tests for Al-Amanah's identity, scanner and evidence lights."""
from pathlib import Path
import tempfile
import unittest

from amanah_check import (
    check_evidence_light,
    check_identity_light,
    scan_paths,
    scan_text,
)


class SecretPatternTests(unittest.TestCase):
    def test_detects_github_token_without_returning_the_value(self) -> None:
        token = "gh" + "p_" + ("A" * 30)
        findings = scan_text("token = " + token)
        self.assertEqual(findings, ((1, "github-token"),))
        self.assertNotIn(token, repr(findings))

    def test_detects_generic_credential_assignment(self) -> None:
        sample = "api_key = " + ("A" * 28)
        self.assertEqual(scan_text(sample), ((1, "credential-assignment"),))

    def test_detects_private_key_header(self) -> None:
        header = "-----BEGIN " + "RSA PRIVATE KEY" + "-----"
        self.assertEqual(scan_text(header), ((1, "private-key"),))

    def test_placeholder_assignment_is_not_reported(self) -> None:
        sample = "password = your_placeholder_value_123"
        self.assertEqual(scan_text(sample), ())

    def test_sensitive_env_filename_is_reported_without_reading_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / ".env").write_text("do not read", encoding="utf-8")
            findings = scan_paths(root, [".env"])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].rule, "sensitive-env-filename")
        self.assertEqual(findings[0].line, 0)


class ThreeLightsTests(unittest.TestCase):
    def test_name_light_matches_this_repository(self) -> None:
        root = Path(__file__).resolve().parent
        self.assertTrue(check_identity_light(root))

    def test_function_light_scans_a_file_and_never_returns_secret_text(self) -> None:
        token = "gh" + "p_" + ("B" * 30)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "sample.txt").write_text("credential " + token, encoding="utf-8")
            findings = scan_paths(root, ["sample.txt"])
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].path, "sample.txt")
        self.assertNotIn(token, repr(findings))

    def test_evidence_light_has_the_required_records(self) -> None:
        root = Path(__file__).resolve().parent
        self.assertTrue(check_evidence_light(root))


if __name__ == "__main__":
    unittest.main()
