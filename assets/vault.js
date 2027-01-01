(function (root, factory) {
  const api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.TRTTVault = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";
  const STORAGE_KEY = "trtt_diamond_vault_v1";
  const REF_ID_RE = /^[a-z]+_\d{2}_\d{2,3}$/;
  const BADGES = new Set(["DIAMOND_STARTER", "IQRA_SEEKER", "MATH_ARCHITECT", "TRTT_CROWN"]);
  const DEFAULT_STATE = () => ({
    schema_version: "1.0.0",
    unlocked_badges: [],
    saved_gems: [],
    stats: { total_solved: 0, current_streak: 0, best_streak: 0 }
  });
  let memoryState = null;

  function storage() {
    try { return typeof localStorage !== "undefined" ? localStorage : null; }
    catch (_) { return null; }
  }
  function clone(value) { return JSON.parse(JSON.stringify(value)); }
  function validState(value) {
    if (!value || typeof value !== "object" || Array.isArray(value)) return false;
    if (value.schema_version !== "1.0.0" || !Array.isArray(value.unlocked_badges) ||
        !Array.isArray(value.saved_gems) || !value.stats || typeof value.stats !== "object") return false;
    const s = value.stats;
    if (![s.total_solved, s.current_streak, s.best_streak].every(n => Number.isSafeInteger(n) && n >= 0)) return false;
    if (!value.unlocked_badges.every(b => BADGES.has(b))) return false;
    return value.saved_gems.every(g => g && typeof g === "object" &&
      typeof g.ref_id === "string" && REF_ID_RE.test(g.ref_id) &&
      typeof g.category === "string" && typeof g.title === "string" &&
      typeof g.saved_date === "string" && !Number.isNaN(Date.parse(g.saved_date)));
  }
  function persist(state) {
    memoryState = clone(state);
    const store = storage();
    if (store) store.setItem(STORAGE_KEY, JSON.stringify(state));
    return clone(state);
  }
  function initVault() {
    const store = storage();
    if (store) {
      try {
        const raw = store.getItem(STORAGE_KEY);
        if (raw) {
          const parsed = JSON.parse(raw);
          if (validState(parsed)) { memoryState = clone(parsed); return clone(parsed); }
        }
      } catch (_) { /* recover with a clean local state */ }
    }
    const fresh = DEFAULT_STATE();
    return persist(fresh);
  }
  function current() {
    if (!memoryState) return initVault();
    return clone(memoryState);
  }
  function saveGem(refId, category, title) {
    if (typeof refId !== "string" || !REF_ID_RE.test(refId)) throw new TypeError("Invalid ref_id");
    if (typeof category !== "string" || !category.trim() || typeof title !== "string" || !title.trim())
      throw new TypeError("category and title are required");
    const state = current();
    if (state.saved_gems.some(g => g.ref_id === refId)) return state;
    state.saved_gems.push({ ref_id: refId, category: category.trim(), title: title.trim(), saved_date: new Date().toISOString() });
    return persist(state);
  }
  function unlockBadge(badgeCode) {
    if (!BADGES.has(badgeCode)) throw new TypeError("Unknown badge");
    const state = current();
    if (!state.unlocked_badges.includes(badgeCode)) state.unlocked_badges.push(badgeCode);
    return persist(state);
  }
  function encodeBase64Url(value) {
    const bytes = typeof TextEncoder !== "undefined" ? new TextEncoder().encode(value) : null;
    let base64;
    if (typeof Buffer !== "undefined") base64 = Buffer.from(value, "utf8").toString("base64");
    else if (bytes && typeof btoa === "function") {
      let binary = ""; bytes.forEach(b => binary += String.fromCharCode(b)); base64 = btoa(binary);
    } else throw new Error("Base64 encoding is unavailable");
    return base64.replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
  }
  function decodeBase64Url(value) {
    const normalized = value.replace(/-/g, "+").replace(/_/g, "/");
    const padded = normalized + "=".repeat((4 - normalized.length % 4) % 4);
    if (typeof Buffer !== "undefined") return Buffer.from(padded, "base64").toString("utf8");
    const binary = atob(padded);
    const bytes = Uint8Array.from(binary, c => c.charCodeAt(0));
    return new TextDecoder().decode(bytes);
  }
  function generateShareLink(baseUrl) {
    if (typeof baseUrl !== "string" || !baseUrl.trim()) throw new TypeError("baseUrl is required");
    const state = current();
    const payload = { score: state.stats.total_solved, streak: state.stats.current_streak, badges: state.unlocked_badges.slice() };
    const encoded = encodeBase64Url(JSON.stringify(payload));
    const url = new URL(baseUrl, typeof location !== "undefined" ? location.href : "https://example.invalid/");
    url.search = "";
    url.hash = "";
    url.searchParams.set("share", encoded);
    return url.toString();
  }
  function parseShareLink(searchString) {
    try {
      const params = new URLSearchParams(String(searchString || ""));
      const encoded = params.get("share");
      if (!encoded || !/^[A-Za-z0-9_-]+$/.test(encoded)) return null;
      const payload = JSON.parse(decodeBase64Url(encoded));
      if (!payload || typeof payload !== "object" || Array.isArray(payload)) return null;
      const keys = Object.keys(payload).sort();
      if (keys.join(",") !== "badges,score,streak") return null;
      if (!Number.isSafeInteger(payload.score) || payload.score < 0 ||
          !Number.isSafeInteger(payload.streak) || payload.streak < 0 ||
          !Array.isArray(payload.badges) || !payload.badges.every(b => BADGES.has(b))) return null;
      return Object.freeze({ score: payload.score, streak: payload.streak, badges: Object.freeze(payload.badges.slice()) });
    } catch (_) { return null; }
  }
  function updateStats(patch) {
    if (!patch || typeof patch !== "object" || Array.isArray(patch)) throw new TypeError("Stats patch is required");
    const state = current();
    ["total_solved", "current_streak", "best_streak"].forEach(key => {
      if (Object.prototype.hasOwnProperty.call(patch, key)) {
        const value = patch[key];
        if (!Number.isSafeInteger(value) || value < 0) throw new TypeError("Invalid stat: " + key);
        state.stats[key] = value;
      }
    });
    return persist(state);
  }
  function exportVaultJSON() { return JSON.stringify(current(), null, 2); }
  function importVaultJSON(jsonStr) {
    let parsed;
    try { parsed = JSON.parse(jsonStr); } catch (_) { throw new TypeError("Invalid JSON backup"); }
    if (!validState(parsed)) throw new TypeError("Invalid Vault schema");
    return persist(parsed);
  }
  function mountVaultUI(doc) {
    const d = doc || (typeof document !== "undefined" ? document : null);
    if (!d) return false;
    const state = current();
    const set = (id, value) => { const el = d.getElementById(id); if (el) el.textContent = String(value); };
    set("vault-solved", state.stats.total_solved);
    set("vault-streak", state.stats.current_streak + " 🔥");
    set("vault-gems-count", state.saved_gems.length);
    const badges = d.getElementById("vault-badges");
    if (badges) {
      badges.replaceChildren();
      BADGES.forEach(code => {
        const span = d.createElement("span");
        span.className = "trtt-badge" + (state.unlocked_badges.includes(code) ? "" : " locked");
        span.textContent = code;
        badges.append(span);
      });
    }
    const list = d.getElementById("vault-gem-list");
    if (list) {
      list.replaceChildren();
      state.saved_gems.forEach(gem => {
        const li = d.createElement("li"); li.className = "trtt-gem-item";
        const title = d.createElement("span"); title.textContent = gem.title;
        const id = d.createElement("span"); id.className = "trtt-gem-id"; id.textContent = gem.ref_id;
        li.append(title, id); list.append(li);
      });
    }
    const share = d.getElementById("btn-share-vault");
    if (share) share.addEventListener("click", async () => {
      const link = generateShareLink(d.location ? d.location.href.split("?")[0] : "https://example.invalid/vault.html");
      try { await navigator.clipboard.writeText(link); share.textContent = "লিংক কপি হয়েছে"; }
      catch (_) { const output = d.getElementById("vault-share-link"); if (output) output.value = link; }
    });
    const backup = d.getElementById("btn-export-vault");
    if (backup) backup.addEventListener("click", () => {
      const blob = new Blob([exportVaultJSON()], { type: "application/json" });
      const url = URL.createObjectURL(blob); const a = d.createElement("a");
      a.href = url; a.download = "trtt-diamond-vault-backup.json"; a.click(); URL.revokeObjectURL(url);
    });
    const incoming = parseShareLink(d.location ? d.location.search : "");
    const card = d.getElementById("shared-achievement");
    if (card && incoming) {
      card.hidden = false;
      const score = d.getElementById("shared-score"); if (score) score.textContent = incoming.score;
      const streak = d.getElementById("shared-streak"); if (streak) streak.textContent = incoming.streak;
      const sharedBadges = d.getElementById("shared-badges"); if (sharedBadges) sharedBadges.textContent = incoming.badges.join(", ") || "কোনো ব্যাজ নেই";
    }
    return true;
  }
  return { STORAGE_KEY, REF_ID_RE, BADGES: Array.from(BADGES), initVault, saveGem, unlockBadge,
    generateShareLink, parseShareLink, updateStats, exportVaultJSON, importVaultJSON, mountVaultUI };
});
