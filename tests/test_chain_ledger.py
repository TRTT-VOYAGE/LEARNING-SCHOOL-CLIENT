"""Structural integrity checks for the consolidated CHAIN PR register."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "docs" / "CHAIN-LEDGER.md"


class ChainLedgerRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.content = LEDGER.read_text(encoding="utf-8")
        start = cls.content.index("## 8. Consolidated CHAIN PR-1–PR-21 register")
        end = cls.content.index("### 8.1 Merge timestamps", start)
        cls.section = cls.content[start:end]
        cls.rows = [
            line for line in cls.section.splitlines()
            if re.match(r"^\| PR-\d+ \|", line)
        ]

    def test_register_has_exactly_twenty_one_sequential_rows(self) -> None:
        self.assertEqual(len(self.rows), 21)
        sequence = [int(line.split("|")[1].strip().removeprefix("PR-")) for line in self.rows]
        self.assertEqual(sequence, list(range(1, 22)))

    def test_each_sequence_links_to_the_expected_github_pr(self) -> None:
        for sequence, line in enumerate(self.rows, start=1):
            expected_pr = 190 + sequence + (1 if sequence >= 21 else 0)
            self.assertIn(f"/pull/{expected_pr})", line)

    def test_historical_stacked_merges_are_not_labelled_as_main_merges(self) -> None:
        for sequence in range(6, 11):
            row = self.rows[sequence - 1]
            self.assertIn("MERGED → stacked base", row)
            self.assertNotIn("MERGED → main", row)

    def test_open_child_prs_are_not_claimed_as_merged(self) -> None:
        for sequence in range(11, 22):
            self.assertIn("OPEN / UNMERGED", self.rows[sequence - 1])

    def test_pr20_self_reference_is_explicit(self) -> None:
        self.assertIn("SELF-REFERENTIAL", self.rows[19])
        self.assertIn("live PR metadata", self.rows[19])

    def test_pr21_self_reference_and_pending_checks_are_explicit(self) -> None:
        self.assertIn("SELF-REFERENTIAL", self.rows[20])
        self.assertIn("live PR metadata", self.rows[20])
        self.assertIn("pending", self.rows[20].lower())


if __name__ == "__main__":
    unittest.main()
