import json
import pathlib
import subprocess
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
VAULT_JS = ROOT / "assets" / "vault.js"

class VaultStateRegressionTests(unittest.TestCase):
    def run_node(self, script):
        result = subprocess.run(["node", "-e", script], cwd=ROOT, text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        return result.stdout.strip()

    def test_ref_id_regex_validation(self):
        output = self.run_node("""
          const v=require('./assets/vault.js');
          if(!v.REF_ID_RE.test('iqra_02_01') || !v.REF_ID_RE.test('math_03_24')) process.exit(1);
          if(v.REF_ID_RE.test('IQRA-13') || v.REF_ID_RE.test('math_3_24')) process.exit(2);
        """)
        self.assertEqual(output, "")

    def test_share_payload_zero_pii(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          global.localStorage={value:null,getItem(){return this.value},setItem(k,x){this.value=x}};
          v.initVault();
          let state=JSON.parse(v.exportVaultJSON());
          state.stats.total_solved=17;state.stats.current_streak=4;state.unlocked_badges=['DIAMOND_STARTER'];
          v.importVaultJSON(JSON.stringify(state));
          const link=v.generateShareLink('https://example.test/vault.html?user=private#profile');
          const parsedUrl=new URL(link);if([...parsedUrl.searchParams.keys()].join(',')!=='share'||parsedUrl.hash)process.exit(4);
          const payload=v.parseShareLink(new URL(link).search);
          if(JSON.stringify(Object.keys(payload).sort())!==JSON.stringify(['badges','score','streak'])) process.exit(1);
          if(payload.score!==17 || payload.streak!==4 || JSON.stringify(payload.badges)!=='["DIAMOND_STARTER"]') process.exit(2);
          const before=global.localStorage.value;v.parseShareLink(new URL(link).search);
          if(before!==global.localStorage.value) process.exit(3);
        """)
        self.assertTrue(True)

    def test_duplicate_gems_and_badges_are_idempotent(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          global.localStorage={value:null,getItem(){return this.value},setItem(k,x){this.value=x}};
          v.initVault();v.saveGem('iqra_02_255','IQRA','Ayatul Kursi');v.saveGem('iqra_02_255','IQRA','duplicate');
          v.unlockBadge('DIAMOND_STARTER');v.unlockBadge('DIAMOND_STARTER');
          const s=v.initVault();if(s.saved_gems.length!==1||s.unlocked_badges.length!==1)process.exit(1);
        """)
        self.assertTrue(True)

    def test_import_rejects_invalid_schema(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          global.localStorage={value:null,getItem(){return this.value},setItem(k,x){this.value=x}};
          v.initVault();let failed=false;
          try{v.importVaultJSON(JSON.stringify({schema_version:'2.0.0'}))}catch(e){failed=true}
          if(!failed)process.exit(1);
        """)
        self.assertTrue(True)

if __name__ == "__main__":
    unittest.main()
