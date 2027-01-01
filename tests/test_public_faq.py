"""Structural and truth-boundary checks for the public TRTT-BONDU FAQ."""

from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
FAQ = ROOT / "docs" / "TRTT-BONDU-FAQ.md"


class PublicFaqTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.content = FAQ.read_text(encoding="utf-8")

    def test_faq_has_clear_question_sections(self) -> None:
        headings = [
            line for line in self.content.splitlines()
            if line.startswith("## ")
        ]
        self.assertGreaterEqual(len(headings), 12)
        self.assertIn("## TRTT-BONDU কী?", headings)
        self.assertIn("## কে PR merge করেন?", headings)
        self.assertIn("## IQRA কী?", headings)

    def test_human_owner_authority_is_explicit(self) -> None:
        self.assertIn("Human Owner নিজে PR পর্যালোচনা ও merge করেন", self.content)
        self.assertIn("AI Owner নয়", self.content)

    def test_114_of_114_is_not_misrepresented_as_personal_completion(self) -> None:
        self.assertIn("কোনো ব্যক্তির পড়া, বোঝা, মুখস্থ করা বা আমল সম্পন্ন হওয়ার প্রমাণ নয়", self.content)

    def test_learning_notes_are_not_tafsir_or_fatwa(self) -> None:
        self.assertIn("এগুলো তাফসির, ফতোয়া", self.content)
        self.assertIn("যোগ্য আলেমের ব্যাখ্যার বিকল্প নয়", self.content)

    def test_production_and_secret_boundaries_are_explained(self) -> None:
        self.assertIn("কোনো production capability ঘোষণা করছে না", self.content)
        self.assertIn("password, API key, private token", self.content)


if __name__ == "__main__":
    unittest.main()
