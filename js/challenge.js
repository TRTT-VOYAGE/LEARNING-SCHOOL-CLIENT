import { initVault, getVaultState, updateVaultStats, unlockBadge } from "./vault.js";

function hashString(value) {
  let hash = 2166136261;
  for (let i = 0; i < value.length; i += 1) {
    hash ^= value.charCodeAt(i);
    hash = Math.imul(hash, 16777619);
  }
  return hash >>> 0;
}
function seededShuffle(items, seed) {
  const result = [...items];
  let state = seed >>> 0;
  for (let i = result.length - 1; i > 0; i -= 1) {
    state = (Math.imul(state, 1664525) + 1013904223) >>> 0;
    const j = state % (i + 1);
    [result[i], result[j]] = [result[j], result[i]];
  }
  return result;
}
function questionCategory(question) {
  const id = String(question && question.id || "");
  if (id.startsWith("math_")) return "MATH";
  if (id.startsWith("iqra_")) return "IQRA";
  return String(question && (question.category || question.module) || "").toUpperCase();
}
export function getDailySprintQuestions(questionPool, dateStr) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(String(dateStr || ""))) throw new TypeError("dateStr must be YYYY-MM-DD");
  const pool = Array.isArray(questionPool) ? questionPool.filter((question) =>
    question && /^[a-z]+_\d{2}_\d{2,3}$/.test(String(question.id || "")) &&
    Array.isArray(question.options) && question.options.length >= 2 &&
    typeof (question.correctAnswer ?? question.correct) === "string"
  ) : [];
  const math = pool.filter((question) => questionCategory(question) === "MATH");
  const iqra = pool.filter((question) => questionCategory(question) === "IQRA");
  if (math.length < 2 || iqra.length < 2 || pool.length < 5) throw new RangeError("Daily Sprint needs at least 2 MATH and 2 IQRA questions, 5 total");
  const seed = hashString(dateStr);
  const pickedMath = seededShuffle(math, seed ^ 0x13579bdf).slice(0, 2);
  const pickedIqra = seededShuffle(iqra, seed ^ 0x2468ace0).slice(0, 2);
  const chosenIds = new Set([...pickedMath, ...pickedIqra].map((question) => question.id));
  const fifth = seededShuffle(pool.filter((question) => !chosenIds.has(question.id)), seed ^ 0x9e3779b9)[0];
  return seededShuffle([...pickedMath, ...pickedIqra, fifth], seed ^ 0xa5a5a5a5);
}
export function startSprintTimer(durationSec = 300, onTick = () => {}, onExpire = () => {}) {
  if (!Number.isSafeInteger(durationSec) || durationSec < 0) throw new TypeError("durationSec must be a non-negative integer");
  let remaining = durationSec;
  let timer = null;
  let stopped = false;
  const finish = () => {
    if (stopped) return;
    stopped = true;
    if (timer !== null) clearInterval(timer);
    onTick(0);
    onExpire();
  };
  onTick(remaining);
  if (remaining === 0) {
    finish();
  } else {
    timer = setInterval(() => {
      remaining -= 1;
      if (remaining <= 0) finish();
      else onTick(remaining);
    }, 1000);
  }
  return function cancelSprintTimer() {
    stopped = true;
    if (timer !== null) clearInterval(timer);
  };
}
export function evaluateSprintResult(userAnswers, sprintQuestions, dateStr) {
  if (!Array.isArray(sprintQuestions) || sprintQuestions.length !== 5) throw new TypeError("Sprint must contain exactly five questions");
  if (!/^\d{4}-\d{2}-\d{2}$/.test(String(dateStr || ""))) throw new TypeError("dateStr must be YYYY-MM-DD");
  const answers = Array.isArray(userAnswers) ? userAnswers : sprintQuestions.map((question) => userAnswers && userAnswers[question.id]);
  const score = sprintQuestions.reduce((total, question, index) => {
    const correct = question.correctAnswer ?? question.correct;
    return total + (answers[index] === correct ? 1 : 0);
  }, 0);
  const passed = score >= 4;
  const state = getVaultState();
  const alreadyCounted = state.last_sprint_date === dateStr;
  let streakUpdated = false;
  if (passed && !alreadyCounted) {
    const current = state.stats.current_streak + 1;
    updateVaultStats({
      total_solved: state.stats.total_solved + score,
      current_streak: current,
      best_streak: Math.max(state.stats.best_streak, current),
      last_sprint_date: dateStr
    });
    streakUpdated = true;
  } else {
    updateVaultStats({ total_solved: state.stats.total_solved + score });
  }
  return { score, total: 5, passed, streakUpdated, currentStreak: getVaultState().stats.current_streak };
}
export function createBossModeSession(targetStreak = 10) {
  if (!Number.isSafeInteger(targetStreak) || targetStreak < 1) throw new TypeError("targetStreak must be a positive integer");
  let streak = 0;
  let lives = 1;
  let isGameOver = false;
  let isWon = false;
  const session = {
    maxLives: 1,
    get streak() { return streak; },
    get lives() { return lives; },
    get isGameOver() { return isGameOver; },
    get isWon() { return isWon; },
    submitAnswer(isCorrect) {
      if (isGameOver) return this.snapshot();
      if (isCorrect === true) {
        streak += 1;
        if (streak >= targetStreak) {
          isWon = true;
          isGameOver = true;
          unlockBadge("TRTT_CROWN");
        }
      } else {
        lives = 0;
        streak = 0;
        isGameOver = true;
      }
      return this.snapshot();
    },
    snapshot() {
      return { maxLives: 1, lives, streak, isGameOver, isWon, targetStreak };
    }
  };
  return session;
}
function byId(id) {
  return typeof document === "undefined" ? null : document.getElementById(id);
}
function formatTime(seconds) {
  return String(Math.floor(seconds / 60)).padStart(2, "0") + ":" + String(seconds % 60).padStart(2, "0");
}
function getPool() {
  return Array.isArray(globalThis.TRTT_QUESTION_POOL) ? globalThis.TRTT_QUESTION_POOL : [];
}
export function bindChallengeUI() {
  if (typeof document === "undefined") return false;
  const sprintButton = byId("btn-start-sprint");
  const bossButton = byId("btn-start-boss");
  const timerDisplay = byId("sprint-timer-display");
  let cancelTimer = null;
  if (sprintButton && !sprintButton.dataset.challengeBound) {
    sprintButton.dataset.challengeBound = "true";
    sprintButton.addEventListener("click", () => {
      const pool = getPool();
      let questions;
      try { questions = getDailySprintQuestions(pool, new Date().toISOString().slice(0, 10)); }
      catch (error) {
        const status = byId("sprint-status");
        if (status) status.textContent = error.message;
        return;
      }
      const optionsNode = byId("sprint-options");
      const questionNode = byId("sprint-question");
      const statusNode = byId("sprint-status");
      const answers = [];
      let index = 0;
      if (cancelTimer) cancelTimer();
      const finish = () => {
        if (cancelTimer) cancelTimer();
        const result = evaluateSprintResult(answers, questions, new Date().toISOString().slice(0, 10));
        if (statusNode) statusNode.textContent = "ফলাফল: " + result.score + "/5 · " + (result.passed ? "PASS — স্ট্রিক আপডেট হয়েছে" : "আরও অনুশীলন করো");
        if (questionNode) questionNode.textContent = "Daily Sprint সম্পন্ন";
        if (optionsNode) optionsNode.replaceChildren();
      };
      const showQuestion = () => {
        if (index >= questions.length) { finish(); return; }
        const question = questions[index];
        if (questionNode) questionNode.textContent = (index + 1) + "/5 · " + question.prompt;
        if (optionsNode) {
          optionsNode.replaceChildren();
          question.options.forEach((option) => {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "trtt-option";
            button.textContent = option;
            button.addEventListener("click", () => {
              if (answers[index] !== undefined) return;
              answers[index] = option;
              index += 1;
              showQuestion();
            });
            optionsNode.append(button);
          });
        }
      };
      if (statusNode) statusNode.textContent = "প্রতিটি প্রশ্নের একটি উত্তর বেছে নাও।";
      cancelTimer = startSprintTimer(300, (remaining) => {
        if (timerDisplay) timerDisplay.textContent = formatTime(remaining);
      }, finish);
      showQuestion();
    });
  }
  if (bossButton && !bossButton.dataset.challengeBound) {
    bossButton.dataset.challengeBound = "true";
    bossButton.addEventListener("click", () => {
      const pool = getPool();
      if (!pool.length) {
        const status = byId("boss-status");
        if (status) status.textContent = "Question pool পাওয়া যায়নি।";
        return;
      }
      initVault();
      const session = createBossModeSession(10);
      const ordered = [...pool].sort((a, b) => String(a.id).localeCompare(String(b.id)));
      let index = 0;
      const questionNode = byId("boss-question");
      const optionsNode = byId("boss-options");
      const statusNode = byId("boss-status");
      const show = () => {
        if (session.isGameOver) {
          if (statusNode) statusNode.textContent = session.isWon ? "👑 TRTT_CROWN unlocked!" : "একটি ভুলেই Boss Run শেষ। আবার চেষ্টা করো।";
          if (questionNode) questionNode.textContent = session.isWon ? "Boss defeated!" : "Game Over";
          if (optionsNode) optionsNode.replaceChildren();
          return;
        }
        const question = ordered[index % ordered.length];
        if (questionNode) questionNode.textContent = (session.streak + 1) + "/10 · " + question.prompt;
        if (optionsNode) {
          optionsNode.replaceChildren();
          question.options.forEach((option) => {
            const button = document.createElement("button");
            button.type = "button";
            button.className = "trtt-option";
            button.textContent = option;
            button.addEventListener("click", () => {
              const result = session.submitAnswer(option === (question.correctAnswer ?? question.correct));
              index += 1;
              if (statusNode && !result.isGameOver) statusNode.textContent = "🔥 Streak " + result.streak + "/10 · 1 life";
              show();
            });
            optionsNode.append(button);
          });
        }
      };
      if (statusNode) statusNode.textContent = "একটি ভুল মানেই Game Over।";
      show();
    });
  }
  return true;
}
