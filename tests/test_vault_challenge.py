import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class VaultChallengeRegressionTests(unittest.TestCase):
    def run_node(self, script):
        result = subprocess.run(["node", "-e", script], cwd=ROOT, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        return result.stdout.strip()

    def test_ref_id_regex_validation(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          if(!v.REF_ID_RE.test('iqra_02_01') || !v.REF_ID_RE.test('math_03_24')) process.exit(1);
          if(v.REF_ID_RE.test('IQRA-13') || v.REF_ID_RE.test('math_3_24')) process.exit(2);
        """)

    def test_share_payload_zero_pii(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          global.localStorage={value:null,getItem(){return this.value},setItem(k,x){this.value=x}};
          v.initVault(); const state=JSON.parse(v.exportVaultJSON());
          state.stats.total_solved=8;state.stats.current_streak=3;state.unlocked_badges=['IQRA_SEEKER'];
          v.importVaultJSON(JSON.stringify(state));
          const link=v.generateShareLink('https://example.test/vault.html');
          const payload=v.parseShareLink(new URL(link).search);
          if(Object.keys(payload).sort().join(',')!=='badges,score,streak') process.exit(1);
          if(payload.score!==8||payload.streak!==3) process.exit(2);
          const before=global.localStorage.value;v.parseShareLink(new URL(link).search);
          if(before!==global.localStorage.value) process.exit(3);
        """)

    def test_daily_sprint_determinism(self):
        self.run_node("""
          const c=require('./assets/challenge.js');
          const pool=[];
          for(let i=1;i<=8;i++){pool.push({id:'math_'+String(i).padStart(2,'0'),module:'math',correct:'A'});pool.push({id:'iqra_02_'+String(i).padStart(2,'0'),module:'iqra',correct:'B'});}
          const selected=c.getDailySprintQuestions(pool,'2027-01-01');
          const a=selected.map(q=>q.id);
          const b=c.getDailySprintQuestions(pool,'2027-01-01').map(q=>q.id);
          if(a.length!==5||JSON.stringify(a)!==JSON.stringify(b)||!a.some(x=>x.startsWith('math_'))||!a.some(x=>x.startsWith('iqra_')))process.exit(1);
          const v=require('./assets/vault.js');
          global.localStorage={data:{},getItem(k){return this.data[k]||null},setItem(k,x){this.data[k]=x}};
          global.TRTTVault=v;v.initVault();
          const answers=selected.map(q=>q.correct);
          const first=c.evaluateSprintResult(answers,c.getDailySprintQuestions(pool,'2027-01-01'),'2027-01-01');
          const second=c.evaluateSprintResult(answers,c.getDailySprintQuestions(pool,'2027-01-01'),'2027-01-01');
          if(!first.passed||!first.streakUpdated||second.streakUpdated||v.initVault().stats.current_streak!==1)process.exit(2);
        """)

    def test_boss_mode_one_strike_rule(self):
        self.run_node("""
          const v=require('./assets/vault.js');
          global.localStorage={value:null,getItem(){return this.value},setItem(k,x){this.value=x}};
          global.TRTTVault=v;v.initVault();
          let boss=require('./assets/challenge.js').createBossModeSession(10,v);
          boss.answer(true);const lost=boss.answer(false);
          if(!lost.isGameOver||lost.lives!==0||lost.streak!==0)process.exit(1);
          boss.reset();for(let i=0;i<10;i++)boss.answer(true);
          if(!boss.isWon||!v.initVault().unlocked_badges.includes('TRTT_CROWN'))process.exit(2);
        """)

if __name__ == "__main__":
    unittest.main()
