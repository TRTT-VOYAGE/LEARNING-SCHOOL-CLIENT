import unittest

from trtt import SEAL, TRTTError, parse


VALID = """🔥 START
👑 OWNER "ABU TAHER"
🦅 SAY "HUMAN LEADS"
🤖 ASSIST "AI ASSISTS"
💎 VALUE 7429
🦅 SAY "GITHUB PROVES"
🔥🦅👑💎🤖🦅🔥
"""


class TRTTParserTests(unittest.TestCase):
    def test_parses_all_commands(self):
        self.assertEqual(
            parse(VALID),
            [
                ("OWNER", "ABU TAHER"),
                ("SAY", "HUMAN LEADS"),
                ("ASSIST", "AI ASSISTS"),
                ("VALUE", "7429"),
                ("SAY", "GITHUB PROVES"),
            ],
        )

    def test_exact_seal_is_required(self):
        with self.assertRaisesRegex(TRTTError, "SEAL BROKEN"):
            parse(VALID.replace("💎🤖", "⭐🤖"))

    def test_start_marker_is_required(self):
        with self.assertRaisesRegex(TRTTError, "START missing"):
            parse(VALID.replace("🔥 START", "⭐ START", 1))

    def test_unknown_token_is_rejected(self):
        bad = VALID.replace('🦅 SAY "HUMAN LEADS"', '🦅 SPEAK "HUMAN LEADS"')
        with self.assertRaisesRegex(TRTTError, "UNKNOWN WORD"):
            parse(bad)

    def test_malformed_value_is_rejected(self):
        bad = VALID.replace("💎 VALUE 7429", "💎 VALUE 07")
        with self.assertRaisesRegex(TRTTError, "UNKNOWN WORD"):
            parse(bad)

    def test_signature_is_required_when_requested(self):
        with self.assertRaisesRegex(TRTTError, "SIGNATURE missing"):
            parse(VALID, require_signature=True)

    def test_signature_must_be_last_directive(self):
        bad = VALID.replace(
            '🦅 SAY "GITHUB PROVES"\n🔥🦅',
            '🔏 SIGNATURE "' + ("0" * 64) + '"\n🦅 SAY "GITHUB PROVES"\n🔥🦅',
        )
        with self.assertRaisesRegex(TRTTError, "final directive"):
            parse(bad)


if __name__ == "__main__":
    unittest.main()
