const STORAGE_KEY = "trtt_diamond_vault_v1";
const REF_ID_PATTERN = /^[a-z]+_\d{2}_\d{2,3}$/;
const VALID_BADGES = new Set(["DIAMOND_STARTER", "IQRA_SEEKER", "MATH_ARCHITECT", "TRTT_CROWN"]);
const DEFAULT_STATE = Object.freeze({
  schema_version: "1.0.0",
  unlocked_badges: [],
  saved_gems: [],
  stats: { total_solved: 0, current_streak: 0, best_streak: 0 },
  last_sprint_date: null
});
let memoryState = null;

function clone(value) {
  return JSON.parse(JSON.stringify(value));
}
function storage() {
  try {
    return typeof globalThis.localStorage !== "undefined" ? globalThis.localStorage : null;
  } catch {
    return null;
  }
}
function normalizeState(candidate) {
  if (!candidate || typeof candidate !== "object" || Array.isArray(candidate)) throw new TypeError("Invalid vault state");
  if (candidate.schema_version !== "1.0.0") throw new TypeError("Unsupported vault schema");
  if (!Array.isArray(candidate.unlocked_badges) || !Array.isArray(candidate.saved_gems)) throw new TypeError("Invalid vault collections");
  const badges = [...new Set(candidate.unlocked_badges)];
  if (badges.some((badge) => !VALID_BADGES.has(badge))) throw new TypeError("Unknown badge");
  const gems = candidate.saved_gems.map((gem) => {
    if (!gem || typeof gem !== "object" || !REF_ID_PATTERN.test(gem.ref_id || "")) throw new TypeError("Invalid gem ref_id");
    if (typeof gem.category !== "string" || typeof gem.title !== "string" || typeof gem.saved_date !== "string") throw new TypeError("Invalid gem fields");
    return { ref_id: gem.ref_id, category: gem.category, title: gem.title, saved_date: gem.saved_date };
  });
  const stats = candidate.stats || {};
  for (const key of ["total_solved", "current_streak", "best_streak"]) {
    if (!Number.isSafeInteger(stats[key] ?? 0) || (stats[key] ?? 0) < 0) throw new TypeError("Invalid stats");
  }
  return {
    schema_version: "1.0.0",
    unlocked_badges: badges,
    saved_gems: gems,
    stats: {
      total_solved: stats.total_solved ?? 0,
      current_streak: stats.current_streak ?? 0,
      best_streak: stats.best_streak ?? 0
    },
    last_sprint_date: typeof candidate.last_sprint_date === "string" ? candidate.last_sprint_date : null
  };
}
function persist() {
  const target = storage();
  if (target) {
    try { target.setItem(STORAGE_KEY, JSON.stringify(memoryState)); } catch { /* private browsing / quota: keep in-memory state */ }
  }
}
export function initVault() {
  const target = storage();
  if (target) {
    try {
      const raw = target.getItem(STORAGE_KEY);
      memoryState = raw ? normalizeState(JSON.parse(raw)) : clone(DEFAULT_STATE);
    } catch {
      memoryState = clone(DEFAULT_STATE);
    }
  } else if (!memoryState) {
    memoryState = clone(DEFAULT_STATE);
  }
  persist();
  return clone(memoryState);
}
export function getVaultState() {
  if (!memoryState) initVault();
  return clone(memoryState);
}
export function saveGem(refId, category, title) {
  if (typeof refId !== "string" || !REF_ID_PATTERN.test(refId)) throw new TypeError("Invalid ref_id format");
  if (typeof category !== "string" || !category.trim() || typeof title !== "string" || !title.trim()) throw new TypeError("Category and title are required");
  if (!memoryState) initVault();
  if (memoryState.saved_gems.some((gem) => gem.ref_id === refId)) return false;
  memoryState.saved_gems.push({
    ref_id: refId,
    category: category.trim(),
    title: title.trim(),
    saved_date: new Date().toISOString().slice(0, 10)
  });
  persist();
  notifyVaultUI();
  return true;
}
export function unlockBadge(badgeCode) {
  if (!VALID_BADGES.has(badgeCode)) throw new TypeError("Unknown badge code");
  if (!memoryState) initVault();
  if (memoryState.unlocked_badges.includes(badgeCode)) return false;
  memoryState.unlocked_badges.push(badgeCode);
  persist();
  notifyVaultUI();
  return true;
}
export function updateVaultStats(patch = {}) {
  if (!memoryState) initVault();
  const next = { ...memoryState.stats };
  for (const key of ["total_solved", "current_streak", "best_streak"]) {
    if (patch[key] !== undefined) {
      if (!Number.isSafeInteger(patch[key]) || patch[key] < 0) throw new TypeError("Invalid stat: " + key);
      next[key] = patch[key];
    }
  }
  memoryState.stats = next;
  if (patch.last_sprint_date !== undefined) memoryState.last_sprint_date = patch.last_sprint_date;
  persist();
  notifyVaultUI();
  return getVaultState();
}
function encodeBase64Url(text) {
  const bytes = new TextEncoder().encode(text);
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/g, "");
}
function decodeBase64Url(value) {
  if (!/^[A-Za-z0-9_-]+$/.test(value)) throw new TypeError("Invalid share encoding");
  const padded = value.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - value.length % 4) % 4);
  const binary = atob(padded);
  const bytes = Uint8Array.from(binary, (char) => char.charCodeAt(0));
  return new TextDecoder().decode(bytes);
}
export function generateShareLink(baseUrl) {
  const state = getVaultState();
  const payload = {
    score: state.stats.total_solved,
    streak: state.stats.current_streak,
    badges: [...state.unlocked_badges]
  };
  const encoded = encodeBase64Url(JSON.stringify(payload));
  const url = new URL(baseUrl, typeof location !== "undefined" ? location.href : "https://example.invalid/");
  url.search = "";
  url.hash = "";
  url.searchParams.set("share", encoded);
  return url.toString();
}
export function parseShareLink(searchString) {
  try {
    const params = searchString instanceof URLSearchParams ? searchString : new URLSearchParams(String(searchString || ""));
    const values = params.getAll("share");
    if (values.length !== 1) return null;
    const payload = JSON.parse(decodeBase64Url(values[0]));
    if (!payload || typeof payload !== "object" || Array.isArray(payload)) return null;
    const keys = Object.keys(payload).sort();
    if (keys.join(",") !== "badges,score,streak") return null;
    if (!Number.isSafeInteger(payload.score) || payload.score < 0 || !Number.isSafeInteger(payload.streak) || payload.streak < 0) return null;
    if (!Array.isArray(payload.badges) || payload.badges.some((badge) => typeof badge !== "string" || !VALID_BADGES.has(badge))) return null;
    return Object.freeze({ score: payload.score, streak: payload.streak, badges: Object.freeze([...payload.badges]) });
  } catch {
    return null;
  }
}
export function exportVaultJSON() {
  return JSON.stringify(getVaultState(), null, 2);
}
export function importVaultJSON(jsonStr) {
  const parsed = JSON.parse(jsonStr);
  const validated = normalizeState(parsed);
  memoryState = validated;
  persist();
  notifyVaultUI();
  return getVaultState();
}
function element(id) {
  return typeof document === "undefined" ? null : document.getElementById(id);
}
function notifyVaultUI() {
  if (typeof document !== "undefined") renderVaultUI();
}
function renderVaultUI() {
  const state = getVaultState();
  const solved = element("vault-solved");
  const streak = element("vault-streak");
  const gemsCount = element("vault-gems-count");
  if (solved) solved.textContent = String(state.stats.total_solved);
  if (streak) streak.textContent = String(state.stats.current_streak) + " 🔥";
  if (gemsCount) gemsCount.textContent = String(state.saved_gems.length);
  const badgesNode = element("vault-badges");
  if (badgesNode) {
    badgesNode.replaceChildren();
    for (const badge of ["DIAMOND_STARTER", "IQRA_SEEKER", "MATH_ARCHITECT", "TRTT_CROWN"]) {
      const item = document.createElement("span");
      item.className = "trtt-badge" + (state.unlocked_badges.includes(badge) ? "" : " locked");
      item.textContent = badge;
      badgesNode.append(item);
    }
  }
  const gemList = element("vault-gem-list");
  if (gemList) {
    gemList.replaceChildren();
    for (const gem of state.saved_gems) {
      const item = document.createElement("li");
      item.className = "trtt-gem-item";
      const title = document.createElement("span");
      title.textContent = gem.title;
      const ref = document.createElement("span");
      ref.className = "trtt-gem-id";
      ref.textContent = gem.ref_id;
      item.append(title, ref);
      gemList.append(item);
    }
    if (!state.saved_gems.length) {
      const empty = document.createElement("li");
      empty.className = "trtt-gem-item";
      empty.textContent = "এখনো কোনো Gem সংরক্ষণ করা হয়নি।";
      gemList.append(empty);
    }
  }
}
export function bindVaultUI() {
  if (typeof document === "undefined") return false;
  renderVaultUI();
  const shareButton = element("btn-share-vault");
  if (shareButton && !shareButton.dataset.vaultBound) {
    shareButton.dataset.vaultBound = "true";
    shareButton.addEventListener("click", async () => {
      const base = location.origin + location.pathname;
      const link = generateShareLink(base);
      try {
        await navigator.clipboard.writeText(link);
        shareButton.textContent = "✅ Link Copied (No-PII)";
      } catch {
        if (typeof window.prompt === "function") window.prompt("Copy your Zero-PII Achievement Link:", link);
      }
    });
  }
  const exportButton = element("btn-export-vault");
  if (exportButton && !exportButton.dataset.vaultBound) {
    exportButton.dataset.vaultBound = "true";
    exportButton.addEventListener("click", () => {
      const blob = new Blob([exportVaultJSON()], { type: "application/json" });
      const objectUrl = URL.createObjectURL(blob);
      const anchor = document.createElement("a");
      anchor.href = objectUrl;
      anchor.download = "trtt-vault-backup-" + new Date().toISOString().slice(0, 10) + ".json";
      anchor.click();
      URL.revokeObjectURL(objectUrl);
    });
  }
  return true;
}
export const VAULT_STORAGE_KEY = STORAGE_KEY;
export const VAULT_REF_ID_PATTERN = REF_ID_PATTERN;
