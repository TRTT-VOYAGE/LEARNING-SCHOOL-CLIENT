(function () {
  "use strict";
  const $ = id => document.getElementById(id);
  const bn = n => String(n).replace(/\d/g, d => "০১২৩৪৫৬৭৮৯"[Number(d)]);
  let pool = [], sprint = [], sprintAnswers = [], sprintIndex = 0, sprintTimer = null;
  let boss = null, bossQuestions = [], bossIndex = 0;
  async function loadPool() {
    const [math, iqra] = await Promise.all([window.TRTTQuizData.load("math"), window.TRTTQuizData.load("iqra")]);
    pool = math.map(q => Object.assign({ module: "math" }, q)).concat(iqra.map(q => Object.assign({ module: "iqra" }, q)));
    return pool;
  }
  function showQuestion(q, target, onPick) {
    $(target + "-question").textContent = q.question;
    const wrap = $(target + "-options"); wrap.replaceChildren();
    q.options.forEach(option => {
      const button = document.createElement("button"); button.type = "button";
      button.className = "challenge-option"; button.textContent = option;
      button.addEventListener("click", () => { [...wrap.children].forEach(b => b.disabled = true); onPick(option); });
      wrap.append(button);
    });
  }
  function formatTime(seconds) { return String(Math.floor(seconds / 60)).padStart(2, "0") + ":" + String(seconds % 60).padStart(2, "0"); }
  async function startSprint() {
    try {
      await loadPool();
      sprint = window.TRTTChallengeEngine.getDailySprintQuestions(pool, new Date().toISOString().slice(0, 10));
      sprintAnswers = []; sprintIndex = 0;
      if (sprintTimer) sprintTimer.stop();
      sprintTimer = window.TRTTChallengeEngine.startSprintTimer(300, left => $("sprint-timer").textContent = formatTime(left), finishSprint);
      $("sprint-status").textContent = "প্রশ্ন ১ / ৫";
      renderSprint();
    } catch (error) { $("sprint-status").textContent = error.message; }
  }
  function renderSprint() {
    const q = sprint[sprintIndex];
    showQuestion(q, "sprint", answer => {
      sprintAnswers[sprintIndex] = answer;
      $("sprint-status").textContent = answer === q.correct ? "সঠিক উত্তর!" : "ভুল উত্তর।";
      sprintIndex += 1;
      if (sprintIndex < 5) { $("sprint-status").textContent += " · পরের প্রশ্ন"; renderSprint(); }
      else finishSprint();
    });
  }
  function finishSprint() {
    if (!sprint.length) return;
    if (sprintTimer) { sprintTimer.stop(); sprintTimer = null; }
    while (sprintAnswers.length < 5) sprintAnswers.push(null);
    const result = window.TRTTChallengeEngine.evaluateSprintResult(sprintAnswers, sprint, new Date().toISOString().slice(0, 10));
    $("sprint-question").textContent = "Sprint সম্পন্ন";
    $("sprint-options").replaceChildren();
    $("sprint-status").textContent = "স্কোর " + bn(result.score) + "/৫ · " + (result.passed ? (result.streakUpdated ? "আজকের streak সুরক্ষিত 🔥" : "আজকের streak আগেই গণনা হয়েছে") : "৪টি সঠিক হয়নি; streak বাড়েনি।");
    sprint = [];
  }
  async function startBoss() {
    try {
      await loadPool();
      bossQuestions = pool.slice(); bossIndex = 0;
      boss = window.TRTTChallengeEngine.createBossModeSession(10);
      $("boss-status").textContent = "একটি ভুলেই game over. লক্ষ্য: ১০।";
      renderBoss();
    } catch (error) { $("boss-status").textContent = error.message; }
  }
  function renderBoss() {
    const q = bossQuestions[bossIndex % bossQuestions.length];
    showQuestion(q, "boss", answer => {
      const result = boss.answer(answer === q.correct);
      if (result.isWon) {
        $("boss-question").textContent = "👑 TRTT_CROWN unlocked!";
        $("boss-options").replaceChildren(); $("boss-status").textContent = "১০টি নির্ভুল উত্তর। অভিনন্দন!";
      } else if (result.isGameOver) {
        $("boss-question").textContent = "Boss Mode শেষ — এক strike!";
        $("boss-options").replaceChildren(); $("boss-status").textContent = "একটি ভুল উত্তর run reset করেছে। আবার চেষ্টা করো।";
      } else {
        $("boss-status").textContent = "সঠিক! " + bn(result.streak) + "/১০";
        bossIndex += 1; renderBoss();
      }
    });
  }
  $("start-sprint").addEventListener("click", startSprint);
  $("start-boss").addEventListener("click", startBoss);
})();