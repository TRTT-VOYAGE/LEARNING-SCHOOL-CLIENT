"""Regression tests for the browser-local Vault and Challenge ES modules."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "Node.js is required to exercise the browser ES modules")
class VaultChallengeRegressionTests(unittest.TestCase):
    def run_node(self, script):
        result = subprocess.run(
            [NODE, "--input-type=module", "-e", script],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        return result.stdout.strip()

    def test_ref_id_regex_validation(self):
        script = """
          import * as v from './js/vault.js';
          globalThis.localStorage = { value: null, getItem(){ return this.value; }, setItem(k,x){ this.value=x; } };
          v.initVault();
          if (!v.saveGem('iqra_02_01','IQRA','Al-Baqarah 1')) throw Error('valid IQRA rejected');
          if (!v.saveGem('math_03_24','MATH','Multiplication')) throw Error('valid MATH rejected');
          for (const id of ['IQRA-13','math_3_24','iqra_02_1','math_03_1234','iqra_02_01_extra']) {
            let rejected=false; try { v.saveGem(id,'TEST','Invalid'); } catch { rejected=true; }
            if (!rejected) throw Error('invalid ref_id accepted: '+id);
          }
          if (v.getVaultState().saved_gems.length !== 2) throw Error('unexpected saved gem count');
        """
        self.run_node(script)

    def test_share_payload_zero_pii(self):
        script = """
          import * as v from './js/vault.js';
          globalThis.localStorage = { value: null, getItem(){ return this.value; }, setItem(k,x){ this.value=x; } };
          v.initVault();
          v.updateVaultStats({total_solved:17,current_streak:4,best_streak:4});
          v.unlockBadge('DIAMOND_STARTER');
          const link=v.generateShareLink('https://example.test/vault.html?email=private#profile');
          const url=new URL(link);
          if ([...url.searchParams.keys()].join(',') !== 'share' || url.hash) throw Error('share URL retained unrelated parameters');
          const payload=JSON.parse(atob(url.searchParams.get('share').replace(/-/g,'+').replace(/_/g,'/')));
          if (Object.keys(payload).sort().join(',') !== 'badges,score,streak') throw Error('unexpected share keys');
          if (payload.score!==17 || payload.streak!==4 || payload.badges[0]!=='DIAMOND_STARTER') throw Error('share values mismatch');
          const before=JSON.stringify(v.getVaultState());
          const parsed=v.parseShareLink(url.search);
          if (!parsed || JSON.stringify(v.getVaultState())!==before) throw Error('share parse mutated local vault');
        """
        self.run_node(script)

    def test_daily_sprint_determinism(self):
        script = """
          import {getDailySprintQuestions,evaluateSprintResult} from './js/challenge.js';
          import * as v from './js/vault.js';
          globalThis.localStorage = { value: null, getItem(){ return this.value; }, setItem(k,x){ this.value=x; } };
          v.initVault();
          const pool=[
            {id:'math_03_24',category:'MATH',options:['a','b'],correct:'a'},
            {id:'math_03_25',category:'MATH',options:['a','b'],correct:'a'},
            {id:'math_03_26',category:'MATH',options:['a','b'],correct:'a'},
            {id:'iqra_02_01',category:'IQRA',options:['a','b'],correct:'a'},
            {id:'iqra_03_01',category:'IQRA',options:['a','b'],correct:'a'},
            {id:'iqra_29_01',category:'IQRA',options:['a','b'],correct:'a'}
          ];
          const a=getDailySprintQuestions(pool,'2027-01-01').map(q=>q.id);
          const b=getDailySprintQuestions(pool,'2027-01-01').map(q=>q.id);
          if (JSON.stringify(a)!==JSON.stringify(b) || a.length!==5) throw Error('selection is not deterministic');
          if (!a.some(id=>id.startsWith('math_')) || !a.some(id=>id.startsWith('iqra_'))) throw Error('selection is not mixed');
          const questions=getDailySprintQuestions(pool,'2027-01-01');
          const answers=questions.map(q=>q.correct);
          const first=evaluateSprintResult(answers,questions,'2027-01-01');
          const second=evaluateSprintResult(answers,questions,'2027-01-01');
          if (!first.passed || !first.streakUpdated || second.streakUpdated || v.getVaultState().stats.current_streak!==1) throw Error('daily streak is not idempotent');
          console.log(a.join(','));
        """
        ids = self.run_node(script)
        self.assertEqual(len(ids.split(",")), 5)
        self.assertEqual(ids, self.run_node("""
          import {getDailySprintQuestions} from './js/challenge.js';
          const pool=[
            {id:'math_03_24',category:'MATH',options:['a','b'],correct:'a'},
            {id:'math_03_25',category:'MATH',options:['a','b'],correct:'a'},
            {id:'math_03_26',category:'MATH',options:['a','b'],correct:'a'},
            {id:'iqra_02_01',category:'IQRA',options:['a','b'],correct:'a'},
            {id:'iqra_03_01',category:'IQRA',options:['a','b'],correct:'a'},
            {id:'iqra_29_01',category:'IQRA',options:['a','b'],correct:'a'}
          ];
          console.log(getDailySprintQuestions(pool,'2027-01-01').map(q=>q.id).join(','));
        """))

    def test_boss_mode_one_strike_rule(self):
        script = """
          import {createBossModeSession} from './js/challenge.js';
          import * as v from './js/vault.js';
          globalThis.localStorage = { value: null, getItem(){ return this.value; }, setItem(k,x){ this.value=x; } };
          v.initVault();
          const failed=createBossModeSession(10);
          const state=failed.submitAnswer(false);
          if (!state.isGameOver || state.lives!==0 || state.streak!==0) throw Error('one-strike rule failed');
          if (!failed.submitAnswer(true).isGameOver || failed.streak!==0) throw Error('game continued after strike');
          const winner=createBossModeSession(10);
          for(let i=0;i<10;i++) winner.submitAnswer(true);
          if (!winner.isWon || !winner.isGameOver || !v.getVaultState().unlocked_badges.includes('TRTT_CROWN')) throw Error('Crown did not unlock at ten');
        """
        self.run_node(script)


if __name__ == "__main__":
    unittest.main()
