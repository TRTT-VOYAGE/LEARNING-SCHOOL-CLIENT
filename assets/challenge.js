(()=>{'use strict';if(typeof document==='undefined'||!document.getElementById('challenge-options'))return;const $=id=>document.getElementById(id);const params=new URLSearchParams(location.search),qid=params.get('challenge'),sender=params.get('from')||'বন্ধু',senderPick=params.get('pick')||'',module=params.get('module')==='iqra'?'iqra':'math';let question=null,receiverPick=null;const sessionKey='trtt-challenge-session-v1';const bn=n=>String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[Number(d)]);async function init(){try{const rows=await window.TRTTQuizData.load(module);question=rows.find(q=>q.id===qid);if(!question)throw new Error('Question not found');$('challenge-intro').textContent=sender+' তোমাকে এই ফাঁদে চ্যালেঞ্জ করেছে! তুমি কি পারবে?';$('challenge-question').textContent=question.question;$('challenge-ref').textContent=question.surah||question.category.replaceAll('_',' ');question.options.forEach(option=>{const b=document.createElement('button');b.className='option';b.textContent=option;b.addEventListener('click',()=>answer(option));$('challenge-options').append(b)})}catch(e){$('challenge-question').textContent='চ্যালেঞ্জটি পাওয়া যায়নি।';$('challenge-status').textContent='লিংক বা প্রশ্নের ID সঠিক নয়।';console.error(e)}}function answer(pick){if(receiverPick!==null)return;receiverPick=pick;const senderPassed=senderPick===question.correct,receiverPassed=pick===question.correct;[...$('challenge-options').children].forEach(b=>{b.disabled=true;if(b.textContent===question.correct)b.classList.add('correct');if(b.textContent===pick&&!receiverPassed)b.classList.add('wrong')});$('challenge-status').textContent=receiverPassed?'ফাঁদ জয়!':'ফাঁদে পা দিয়েছ!';$('sender-label').textContent=sender;$('receiver-label').textContent=$('receiver-name').value.trim()||'Friend';$('sender-result').textContent=senderPick+(senderPassed?' ✅ (ফাঁদ জয়)':' ❌ (ভুল উত্তর)');$('receiver-result').textContent=pick+(receiverPassed?' ✅ (ফাঁদ জয়)':' ❌ (ফাঁদে পা দিয়েছে!)');$('faceoff').hidden=false;const session={challenge_id:'ch_'+Date.now().toString().slice(-4),question_id:qid,sender_name:sender,sender_pick:senderPick,sender_passed:senderPassed,receiver_name:$('receiver-name').value.trim()||'Friend',receiver_pick:pick,receiver_passed:receiverPassed,created_at:new Date().toISOString()};localStorage.setItem(sessionKey,JSON.stringify(session));$('counter-challenge').addEventListener('click',counter)}async function counter(){const url=new URL('challenge.html',location.href);url.searchParams.set('challenge',qid);url.searchParams.set('from',$('receiver-name').value.trim()||'Friend');url.searchParams.set('pick',receiverPick);url.searchParams.set('module',module);try{await navigator.clipboard.writeText(url.toString());$('counter-status').textContent='পাল্টা চ্যালেঞ্জ লিংক কপি হয়েছে!'}catch{$('counter-status').textContent=url.toString()}}init()})();

(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.TRTTChallengeEngine = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";
  function hashDate(value) {
    if (typeof value !== "string" || !/^\d{4}-\d{2}-\d{2}$/.test(value) || Number.isNaN(Date.parse(value + "T00:00:00Z")))
      throw new TypeError("dateStr must be YYYY-MM-DD");
    let hash = 2166136261;
    for (let i = 0; i < value.length; i++) { hash ^= value.charCodeAt(i); hash = Math.imul(hash, 16777619); }
    return hash >>> 0;
  }
  function shuffle(items, seed) {
    const out = items.slice(); let state = seed >>> 0;
    for (let i = out.length - 1; i > 0; i--) {
      state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
      const j = state % (i + 1); [out[i], out[j]] = [out[j], out[i]];
    }
    return out;
  }
  function kindOf(q) {
    const raw = String(q.module || q.type || q.category || "");
    if (/iqra/i.test(raw) || /^iqra_/.test(String(q.id || "")) || q.surah) return "iqra";
    return "math";
  }
  function getDailySprintQuestions(questionPool, dateStr) {
    if (!Array.isArray(questionPool)) throw new TypeError("questionPool must be an array");
    const seed = hashDate(dateStr || new Date().toISOString().slice(0, 10));
    const math = shuffle(questionPool.filter(q => q && kindOf(q) === "math"), seed ^ 0x13579bdf);
    const iqra = shuffle(questionPool.filter(q => q && kindOf(q) === "iqra"), seed ^ 0x2468ace0);
    if (!math.length || !iqra.length) throw new RangeError("Daily Sprint requires both MATH and IQRA questions");
    const chosen = [];
    const mathCount = math.length >= 3 && iqra.length >= 2 ? 3 : 2;
    chosen.push(...math.slice(0, mathCount), ...iqra.slice(0, 5 - mathCount));
    if (chosen.length < 5) throw new RangeError("Daily Sprint requires at least five mixed questions");
    return shuffle(chosen, seed ^ 0xabcdef01).slice(0, 5).map(q => Object.assign({}, q));
  }
  function startSprintTimer(durationSec = 300, onTick, onExpire) {
    if (!Number.isInteger(durationSec) || durationSec < 1) throw new TypeError("durationSec must be a positive integer");
    let remaining = durationSec, stopped = false;
    if (typeof onTick === "function") onTick(remaining);
    const handle = setInterval(() => {
      if (stopped) return;
      remaining = Math.max(0, remaining - 1);
      if (typeof onTick === "function") onTick(remaining);
      if (remaining === 0) {
        stopped = true; clearInterval(handle);
        if (typeof onExpire === "function") onExpire();
      }
    }, 1000);
    return { stop() { if (!stopped) { stopped = true; clearInterval(handle); } }, getRemaining() { return remaining; } };
  }
  function evaluateSprintResult(userAnswers, sprintQuestions, dateStr) {
    if (!Array.isArray(userAnswers) || !Array.isArray(sprintQuestions) || sprintQuestions.length !== 5)
      throw new TypeError("Sprint requires five questions and an answer array");
    const score = sprintQuestions.reduce((total, q, i) => {
      const answer = userAnswers[i];
      const picked = answer && typeof answer === "object" ? (answer.answer ?? answer.pick) : answer;
      return total + (picked === q.correct ? 1 : 0);
    }, 0);
    const passed = score >= 4;
    const day = dateStr || new Date().toISOString().slice(0, 10);
    let streakUpdated = false;
    if (passed) {
      const vault = (typeof globalThis !== "undefined" && globalThis.TRTTVault) ||
        (typeof require === "function" ? require("./vault.js") : null);
      if (!vault) throw new Error("TRTTVault API is required for Sprint stats");
      const store = typeof localStorage !== "undefined" ? localStorage : null;
      const lastKey = "trtt_diamond_sprint_last_date_v1";
      const lastDate = store ? store.getItem(lastKey) : null;
      const state = vault.initVault();
      const nextStreak = lastDate === day ? state.stats.current_streak : state.stats.current_streak + 1;
      vault.updateStats({
        total_solved: state.stats.total_solved + score,
        current_streak: nextStreak,
        best_streak: Math.max(state.stats.best_streak, nextStreak)
      });
      if (store && lastDate !== day) store.setItem(lastKey, day);
      streakUpdated = lastDate !== day;
    }
    return { score, total: 5, passed, streakUpdated };
  }
  function createBossModeSession(targetStreak = 10, vaultApi) {
    if (!Number.isInteger(targetStreak) || targetStreak < 1) throw new TypeError("targetStreak must be positive");
    const vault = vaultApi || ((typeof globalThis !== "undefined" && globalThis.TRTTVault) ||
      (typeof require === "function" ? require("./vault.js") : null));
    let streak = 0, lives = 1, isGameOver = false, isWon = false;
    return {
      targetStreak, maxLives: 1,
      get streak() { return streak; }, get lives() { return lives; },
      get isGameOver() { return isGameOver; }, get isWon() { return isWon; },
      answer(isCorrect) {
        if (isGameOver || isWon) return { streak, lives, isGameOver, isWon };
        if (isCorrect) {
          streak += 1;
          if (streak >= targetStreak) {
            isWon = true;
            if (!vault) throw new Error("TRTTVault API is required to unlock TRTT_CROWN");
            vault.unlockBadge("TRTT_CROWN");
          }
        } else { lives = 0; isGameOver = true; streak = 0; }
        return { streak, lives, isGameOver, isWon };
      },
      reset() { streak = 0; lives = 1; isGameOver = false; isWon = false; }
    };
  }
  return { hashDate, getDailySprintQuestions, startSprintTimer, evaluateSprintResult, createBossModeSession };
});
