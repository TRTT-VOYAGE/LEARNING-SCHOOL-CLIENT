import json
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run_node(source: str) -> None:
    result = subprocess.run(
        ["node", "-e", source],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode:
        raise AssertionError(result.stdout + result.stderr)


class VaultRegressionTests(unittest.TestCase):
    def test_ref_id_regex(self):
        run_node("""
          const vault = require('./assets/vault.js');
          const valid = ['iqra_02_01', 'iqra_02_255', 'math_01', 'math_11', 'math_99'];
          const invalid = ['math_03_24', 'math_100', 'iqra_02_0', 'iqra_03_01', 'iqra_02_1000', ''];
          if (!valid.every(vault.isValidRefId)) throw new Error('valid ref_id rejected');
          if (invalid.some(vault.isValidRefId)) throw new Error('invalid ref_id accepted');
        """)

    def test_share_link_no_pii(self):
        run_node("""
          const vault = require('./assets/vault.js');
          const link = vault.generateShareLink(
            {score: 17, badges: ['TRTT_CROWN']},
            'https://example.test/achievement.html'
          );
          const url = new URL(link);
          const keys = [...url.searchParams.keys()].sort();
          if (JSON.stringify(keys) !== JSON.stringify(['badges', 'score']))
            throw new Error('share link must contain only score and badges');
          const parsed = vault.parseShareLink(url.searchParams);
          if (!parsed.readOnly || parsed.type !== 'achievement-card')
            throw new Error('share link did not produce a read-only Achievement Card');
          if (parsed.score !== 17 || parsed.badges[0] !== 'TRTT_CROWN')
            throw new Error('Achievement Card values did not round-trip');
          const before = JSON.stringify(vault.getVaultState());
          vault.parseShareLink(url.searchParams);
          if (JSON.stringify(vault.getVaultState()) !== before)
            throw new Error('parsing a share link mutated local Vault state');
          if (link.includes('name=') || link.includes('email=') || link.includes('location='))
            throw new Error('PII-like query parameter found');
        """)


if __name__ == "__main__":
    unittest.main()
