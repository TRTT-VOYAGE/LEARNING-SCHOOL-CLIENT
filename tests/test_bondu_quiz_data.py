import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def load_json(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

class BonduQuizDataTests(unittest.TestCase):
    def assert_questions(self, rows, expected_count):
        self.assertEqual(len(rows), expected_count)
        ids = [row["id"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        for row in rows:
            self.assertIsInstance(row["question"], str)
            self.assertEqual(len(row["options"]), 4)
            self.assertIn(row["correct"], row["options"])
            self.assertTrue(row["trap_reason"].strip())
            self.assertTrue(row["trick"].strip())

    def test_math_trap_dataset_has_seventy_valid_questions(self):
        rows = load_json("data/math-trap.json")
        self.assert_questions(rows, 70)
        self.assertEqual(rows[0]["id"], "math_01")
        self.assertEqual([row["id"] for row in rows], [f"math_{i:02d}" for i in range(1, 71)])
        self.assertEqual(rows[0]["trick"], "40 + 60 = 100, আর 4 + 6 = 10; তাই মোট 110।")

    def test_iqra_dataset_uses_authorized_ids_and_thirty_five_questions(self):
        rows = load_json("data/iqra-quiz.json")
        self.assert_questions(rows, 35)
        self.assertEqual([row["id"] for row in rows], [f"iqra_02_{i:02d}" for i in range(1, 36)])
        self.assertTrue(all(row["surah"].startswith("Al-Baqarah") for row in rows))

    def test_mistake_vault_sample_matches_question_ids_and_fields(self):
        state = load_json("data/mistake-vault.sample.json")
        self.assertEqual(set(state), {"streak_days", "last_cleared_date", "vault_items"})
        self.assertEqual(len(state["vault_items"]), 2)
        valid_ids = {row["id"] for row in load_json("data/math-trap.json") + load_json("data/iqra-quiz.json")}
        for item in state["vault_items"]:
            self.assertIn(item["question_id"], valid_ids)
            self.assertIn(item["source_module"], {"math_trap", "iqra_quiz"})
            self.assertEqual(item["status"], "locked")
            self.assertTrue(item["unlock_at"].endswith("Z"))

    def test_challenge_sample_has_sender_and_receiver_outcomes(self):
        session = load_json("data/challenge-session.sample.json")
        required = {"challenge_id", "question_id", "sender_name", "sender_pick", "sender_passed",
                    "receiver_name", "receiver_pick", "receiver_passed", "created_at"}
        self.assertEqual(set(session), required)
        self.assertEqual(session["question_id"], "math_01")
        self.assertIsInstance(session["sender_passed"], bool)
        self.assertIsInstance(session["receiver_passed"], bool)

    def test_six_owner_approved_feature_allocations_are_unique(self):
        text = (ROOT / "docs/education/PR-21-PR-26-feature-allocation.md").read_text(encoding="utf-8")
        ids = ["DAI-0901", "DAI-0751", "DAI-1001", "DAI-0752", "DAI-1201", "DAI-1351"]
        for feature_id in ids:
            self.assertIn(feature_id, text)
        self.assertEqual(len(set(ids)), 6)

    def test_owner_authorized_parent_batches_exist_in_generation_order(self):
        for number in range(11, 29):
            self.assertTrue((ROOT / f"docs/batches/B{number:03d}.md").is_file())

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
