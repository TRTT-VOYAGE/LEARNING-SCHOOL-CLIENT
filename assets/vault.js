(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.TRTTVault = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  const STORAGE_KEY = "trtt_diamond_vault_v1";
  const SCHEMA_VERSION = 1;
  const REF_ID = /^(?:iqra_02_(?:0[1-9]|[1-9][0-9]{1,2})|math_(?:0[1-9]|[1-9][0-9]))$/;
  const BADGE_CODE = /^[A-Z0-9_]{2,40}$/;
  let storage = null;
  let state = emptyState();

  function emptyState() {
    return {
      schema_version: SCHEMA_VERSION,
      unlocked_badges: [],
      saved_gems: [],
      stats: { total_solved: 0, current_streak: 0, best_streak: 0 }
    };
  }

  function isValidRefId(refId) {
    return typeof refId === "string" && REF_ID.test(refId);
  }

  function copy(value) {
    return JSON.parse(JSON.stringify(value));
  }

  function safeStorage(candidate) {
    if (candidate) return candidate;
    try { return typeof localStorage !== "undefined" ? localStorage : null; }
    catch (_) { return null; }
  }

  function validState(value) {
    if (!value || value.schema_version !== SCHEMA_VERSION ||
        !Array.isArray(value.unlocked_badges) || !Array.isArray(value.saved_gems) ||
        !value.stats || typeof value.stats !== "object") return false;
    if (!["total_solved", "current_streak", "best_streak"].every(
      key => Number.isInteger(value.stats[key]) && value.stats[key] >= 0
    )) return false;
    return value.unlocked_badges.every(code => typeof code === "string" && BADGE_CODE.test(code)) &&
      value.saved_gems.every(gem => gem && isValidRefId(gem.ref_id) &&
        ["MATH", "IQRA"].includes(gem.category) &&
        typeof gem.title === "string" && typeof gem.saved_date === "string");
  }

  function persist() {
    if (!storage) return false;
    try { storage.setItem(STORAGE_KEY, JSON.stringify(state)); return true; }
    catch (_) { return false; }
  }

  function initVault(candidateStorage) {
    storage = safeStorage(candidateStorage);
    state = emptyState();
    if (storage) {
      try {
        const raw = storage.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (validState(parsed)) state = copy(parsed);
        }
      } catch (_) { state = emptyState(); }
    }
    return getVaultState();
  }

  function getVaultState() { return copy(state); }

  function saveGem(refId, category, title, savedDate) {
    if (!isValidRefId(refId)) throw new TypeError("Invalid ref_id");
    const expected = refId.startsWith("iqra_") ? "IQRA" : "MATH";
    const normalizedCategory = String(category || expected).toUpperCase();
    if (normalizedCategory !== expected) throw new TypeError("ref_id/category mismatch");
    const existing = state.saved_gems.find(gem => gem.ref_id === refId);
    if (existing) return copy(existing);
    const gem = {
      ref_id: refId,
      category: expected,
      title: String(title || refId).slice(0, 160),
      saved_date: savedDate || new Date().toISOString().slice(0, 10)
    };
    state.saved_gems.push(gem);
    persist();
    return copy(gem);
  }

  function unlockBadge(badgeCode) {
    const code = String(badgeCode || "").toUpperCase();
    if (!BADGE_CODE.test(code)) throw new TypeError("Invalid badge code");
    if (!state.unlocked_badges.includes(code)) state.unlocked_badges.push(code);
    persist();
    return state.unlocked_badges.slice();
  }

  function updateStats(patch) {
    ["total_solved", "current_streak", "best_streak"].forEach(key => {
      if (patch && Number.isInteger(patch[key]) && patch[key] >= 0) state.stats[key] = patch[key];
    });
    persist();
    return copy(state.stats);
  }

  function generateShareLink(snapshot, baseUrl) {
    const source = snapshot && typeof snapshot === "object" ? snapshot : state;
    const scoreValue = source.score !== undefined ? source.score :
      (source.stats && source.stats.total_solved) || 0;
    const score = Number.isFinite(Number(scoreValue)) ? Math.max(0, Math.floor(Number(scoreValue))) : 0;
    const badgeSource = Array.isArray(source.badges) ? source.badges : source.unlocked_badges || [];
    const badges = [...new Set(badgeSource.map(code => String(code).toUpperCase()).filter(code => BADGE_CODE.test(code)))];
    let url;
    try { url = new URL(baseUrl || "https://trtt.example/achievement.html"); }
    catch (_) { url = new URL("https://trtt.example/achievement.html"); }
    url.search = "";
    url.searchParams.set("score", String(score));
    url.searchParams.set("badges", badges.join(","));
    return url.toString();
  }

  function parseShareLink(input) {
    let params;
    try {
      if (typeof URLSearchParams !== "undefined" && input instanceof URLSearchParams) params = input;
      else if (input && input.searchParams) params = input.searchParams;
      else params = new URL(String(input || ""), "https://trtt.example").searchParams;
    } catch (_) {
      return Object.freeze({ type: "achievement-card", readOnly: true, score: 0, badges: [] });
    }
    const rawScore = Number(params.get("score") || 0);
    const score = Number.isFinite(rawScore) ? Math.max(0, Math.floor(rawScore)) : 0;
    const badges = [...new Set((params.get("badges") || "").split(",")
      .map(code => code.trim().toUpperCase()).filter(code => BADGE_CODE.test(code)))];
    return Object.freeze({
      type: "achievement-card",
      readOnly: true,
      score,
      badges: Object.freeze(badges)
    });
  }

  function exportVaultJSON() { return JSON.stringify(state, null, 2); }

  function importVaultJSON(jsonString) {
    let parsed;
    try { parsed = JSON.parse(jsonString); }
    catch (_) { throw new TypeError("Invalid Vault JSON"); }
    if (!validState(parsed)) throw new TypeError("Vault schema or ref_id validation failed");
    state = copy(parsed);
    persist();
    return getVaultState();
  }

  return {
    STORAGE_KEY, SCHEMA_VERSION, isValidRefId, initVault, getVaultState,
    saveGem, unlockBadge, updateStats, generateShareLink, parseShareLink,
    exportVaultJSON, importVaultJSON
  };
});
