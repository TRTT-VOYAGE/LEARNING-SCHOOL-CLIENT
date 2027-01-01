from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class BonduBrandingTests(unittest.TestCase):
    def test_logo_is_used_in_website_and_quiz_headers(self):
        website = (ROOT / "index.html").read_text(encoding="utf-8")
        quiz = (ROOT / "quiz.html").read_text(encoding="utf-8")
        logo = ROOT / "assets/TRTT-DIAMOND-LOGO-01.png"
        self.assertTrue(logo.is_file())
        self.assertIn('src="assets/TRTT-DIAMOND-LOGO-01.png"', website)
        self.assertIn('src="assets/TRTT-DIAMOND-LOGO-01.png"', quiz)
        self.assertIn('alt="TRTT DIAMOND crown and diamond logo"', website)
        self.assertIn('alt="TRTT DIAMOND crown and diamond logo"', quiz)

    def test_headers_keep_dark_gold_identity_and_mobile_logo_size(self):
        app_css = (ROOT / "assets/app.css").read_text(encoding="utf-8")
        quiz_css = (ROOT / "assets/bondu-quiz.css").read_text(encoding="utf-8")
        self.assertIn(".brand-logo", app_css)
        self.assertIn("#090909", app_css)
        self.assertIn(".quiz-brand-logo", quiz_css)
        self.assertIn("#e5b84b", quiz_css)
        self.assertIn("@media(max-width:600px)", quiz_css)

if __name__ == "__main__":
    unittest.main()
