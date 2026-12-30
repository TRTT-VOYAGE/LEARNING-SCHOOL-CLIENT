import hashlib
import hmac
import os
import unittest
from unittest.mock import patch

from trtt import SEAL, TRTTError, parse


VALID = """🔥 START
👑 OWNER "ABU TAHER"
🦅 SAY "HUMAN LEADS"
🤖 ASSIST "AI ASSISTS"
💎 VALUE 7429
🦅 SAY "GITHUB PROVES"
🔥🦅👑💎🤖🦅🔥
"""


def signed_program(key="test-secret"):
    lines = VALID.splitlines()[:-1]
    payload = ("\n".join(lines) + "\n").encode("utf-8")
    signature = hmac.new(key.encode("utf-8"), payload, hashlib.sha256).hexdigest()
    return "\n".join(lines + [f'🔏 SIGNATURE "{signature}"', SEAL]) + "\n"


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

    def test_valid_hmac_signature_is_accepted(self):
        with patch.dict(os.environ, {"TRTT_HMAC_KEY": "test-secret"}):
            self.assertEqual(len(parse(signed_program(), require_signature=True)), 5)

    def test_hmac_signature_rejects_wrong_key(self):
        with patch.dict(os.environ, {"TRTT_HMAC_KEY": "wrong-secret"}):
            with self.assertRaisesRegex(TRTTError, "signature verification failed"):
                parse(signed_program(), require_signature=True)

    def test_hmac_signature_rejects_tampered_source(self):
        tampered = signed_program().replace("HUMAN LEADS", "HUMAN LEADS EDITED")
        with patch.dict(os.environ, {"TRTT_HMAC_KEY": "test-secret"}):
            with self.assertRaisesRegex(TRTTError, "signature verification failed"):
                parse(tampered, require_signature=True)

    def test_malformed_hmac_signature_is_rejected(self):
        malformed = signed_program().replace("🔏 SIGNATURE \"", "🔏 SIGNATURE \"") 
        malformed = malformed.replace(next(part for part in malformed.split('"') if len(part) == 64), "z" * 64)
        with patch.dict(os.environ, {"TRTT_HMAC_KEY": "test-secret"}):
            with self.assertRaisesRegex(TRTTError, "malformed signature"):
                parse(malformed, require_signature=True)


if __name__ == "__main__":
    unittest.main()
