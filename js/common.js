import { SONGS } from "./songs.js";
export { SONGS };

export const TEAM_COLORS = ["#ff7a1a", "#23d5c0", "#ffd23f", "#ff4f7b"];
export const TEAM_NAMES = ["Equipo Naranja", "Equipo Turquesa", "Equipo Limón", "Equipo Fresa"];

export const DEFAULT_SETTINGS = {
  mode: "all",          // all | decade | since2000 | before2000 | indie | mine
  decade: 2010,
  cardsToWin: 12,
  startTokens: 2,
  maxTokens: 5,
  exchangeCost: 3,      // tokens para canjear por una carta
  listenSeconds: 20,    // escucha antes de la cuenta atrás
  answerSeconds: 60,    // cuenta atrás
  startOffset: 30,      // segundo del vídeo en el que empieza a sonar
};

// ---------- Handicap por equipo ----------
// settings.hc[i] = { less: cartas menos para ganar, tokens: tokens extra al empezar,
//                    hint: none|artist|title|random, expert: también hay que acertar el cantante }
export const HINTS = { none: "Sin pista", artist: "Cantante", title: "Título", random: "Aleatoria" };
export function handicap(s, i) {
  const h = s?.hc?.[i] || {};
  const hint = HINTS[h.hint] ? h.hint : "none";
  return { less: Number(h.less) || 0, tokens: Number(h.tokens) || 0, hint, expert: !!h.expert };
}
export function cardsToWinFor(s, i) { return Math.max(3, s.cardsToWin - handicap(s, i).less); }
export function hintText(song, hint) {
  if (hint === "artist") return `Cantante: ${song.artist}`;
  if (hint === "title") return `Título: ${song.title}`;
  return "";
}
// Etiquetas cortas para la tele y el móvil
export function handicapBadges(s, i) {
  const h = handicap(s, i), out = [];
  if (h.less) out.push(`🎯 ${cardsToWinFor(s, i)} cartas`);
  if (h.tokens) out.push(`🪙 +${h.tokens}`);
  if (h.hint !== "none") out.push(`💡 ${h.hint === "random" ? "Pista" : "Pista: " + HINTS[h.hint].toLowerCase()}`);
  if (h.expert) out.push("🎓 Experto");
  return out;
}

export const MODES = {
  all: "Todas las canciones",
  decade: "Por décadas",
  before2000: "Clásicos: años 80 y 90",
  since2000: "Desde el año 2000",
  indie: "Solo indie y nuevas voces",
  mine: "Solo las de mis listas",
};
export const DECADES = [1980, 1990, 2000, 2010, 2020];

export const songById = (id) => SONGS[id];
export const arr = (x) => (Array.isArray(x) ? x.filter((v) => v != null) : x ? Object.values(x) : []);

// Icono de disco para las cartas (sustituye a la bandera de EuroBongue)
export function discHTML(cls = "disc") {
  return `<svg class="${cls}" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#1b0f08"/><circle cx="32" cy="32" r="23" fill="none" stroke="#3a2618" stroke-width="1.5"/><circle cx="32" cy="32" r="17" fill="none" stroke="#3a2618" stroke-width="1.5"/><circle cx="32" cy="32" r="11" fill="var(--disc, #ff7a1a)"/><circle cx="32" cy="32" r="2.5" fill="#1b0f08"/></svg>`;
}

export function decadeText(song) { return `Años ${String(Math.floor(song.year / 10) * 10).slice(2)}`; }

export function deckFor(settings) {
  return SONGS.filter((s) => {
    if (!(s.yt && s.yt.length) && !s.pv && !s.sp) return false; // tiene que poder sonar
    switch (settings.mode) {
      case "since2000": return s.year >= 2000;
      case "before2000": return s.year < 2000;
      case "indie": return s.tag === "indie";
      case "mine": return !!(s.src && s.src.length);
      case "decade": return s.year >= settings.decade && s.year < settings.decade + 10;
      default: return true;
    }
  }).map((s) => s.id);
}

export function shuffle(a) {
  a = a.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

// Ordena la línea temporal por año (los empates se quedan en el orden en que llegaron).
export function insertSorted(timeline, id) {
  const y = SONGS[id].year;
  const t = timeline.slice();
  let i = t.findIndex((c) => SONGS[c].year > y);
  if (i === -1) i = t.length;
  t.splice(i, 0, id);
  return t;
}

// ¿Es correcto colocar la carta `id` en el hueco `slot` (0..n)? Mismo año = vale cualquier orden.
export function slotIsCorrect(timeline, slot, id) {
  if (slot == null || slot < 0 || slot > timeline.length) return false;
  const y = SONGS[id].year;
  const prev = slot > 0 ? SONGS[timeline[slot - 1]].year : -Infinity;
  const next = slot < timeline.length ? SONGS[timeline[slot]].year : Infinity;
  return prev <= y && y <= next;
}

// ---------- Comparación tolerante de textos ----------
export function norm(s) {
  return (s || "")
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .replace(/ß/g, "ss").replace(/ø/g, "o").replace(/æ/g, "ae").replace(/ð/g, "d").replace(/þ/g, "th")
    .toLowerCase().replace(/&/g, " and ")
    .replace(/[^a-z0-9]+/g, " ")
    .replace(/\s+/g, " ").trim()
    .replace(/^(the|el|la|los|las|le|les|il) (?=\S)/, "");
}

function lev(a, b) {
  const m = a.length, n = b.length;
  if (!m) return n; if (!n) return m;
  let prev = Array.from({ length: n + 1 }, (_, j) => j);
  for (let i = 1; i <= m; i++) {
    const cur = [i];
    for (let j = 1; j <= n; j++) {
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    }
    prev = cur;
  }
  return prev[n];
}

function close(a, b) {
  if (!a || !b) return false;
  if (a === b) return true;
  const sim = 1 - lev(a, b) / Math.max(a.length, b.length);
  if (sim >= 0.75) return true;
  // contener la parte principal (p. ej. "Euphoria" para "Euphoria (Remix)")
  return Math.min(a.length, b.length) >= 4 && (a.includes(b) || b.includes(a)) &&
         Math.min(a.length, b.length) / Math.max(a.length, b.length) >= 0.5;
}

export function matchTitle(guess, title) {
  const g = norm(guess);
  if (!g) return false;
  const t = norm(title);
  const main = norm(title.replace(/\(.*?\)/g, "").split(":")[0]);
  return close(g, t) || close(g, main);
}

export function matchArtist(guess, artist) {
  const g = norm(guess);
  if (!g) return false;
  if (close(g, norm(artist))) return true;
  // vale con acertar uno de los artistas principales ("Ell & Nikki", "Mahmood & Blanco"...)
  const pieces = artist.split(/\s*(?:&|,|\bfeat\.?|\bft\.?|\band\b|\by\b)\s*/i).map(norm).filter((p) => p.length >= 3);
  return pieces.some((p) => close(g, p));
}

// Las dos apps pueden compartir la misma base de datos de Firebase: cada sala dice de qué juego es.
export const APP_ID = "hitsmovidon";
export const APP_NAME = "HitsMovidón";
export const LOGO = `Hits<span>Movidón</span>`;

// ---------- Utilidades ----------
export function roomFromURL() {
  return (new URLSearchParams(location.search).get("room") || "").toUpperCase().replace(/[^A-Z]/g, "");
}

export function escapeHTML(s) {
  return String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
}

let wakeLock = null;
export async function keepAwake() {
  try {
    if ("wakeLock" in navigator && document.visibilityState === "visible") {
      wakeLock = await navigator.wakeLock.request("screen");
    }
  } catch { /* no disponible */ }
}
document.addEventListener("visibilitychange", () => { if (document.visibilityState === "visible" && wakeLock) keepAwake(); });

// Versión del juego: súbela (y la de version.json) en cada publicación.
export const VERSION = 2;
const APP_FILES = ["index.html", "tv.html", "play.html", "css/style.css", "js/tv.js", "js/play.js", "js/common.js",
  "js/songs.js", "js/db.js", "js/firebase-config.js", "manifest.webmanifest"];

// Pregunta al servidor qué versión hay publicada (sin caché).
export async function publishedVersion() {
  try { return (await (await fetch("version.json", { cache: "no-store" })).json()).version; }
  catch (e) { return null; }
}

// Fuerza al navegador a bajar de nuevo todos los archivos y recarga la página.
export async function updateAndReload() {
  await Promise.all(APP_FILES.map((f) => fetch(f, { cache: "reload" }).catch(() => {})));
  location.reload();
}

// Al abrir la página: si lo publicado es más nuevo que lo que tiene el navegador, se actualiza sola.
export async function selfUpdate() {
  const v = await publishedVersion();
  if (v && v > VERSION && sessionStorage.getItem("hm-updated") !== String(v)) {
    sessionStorage.setItem("hm-updated", String(v)); // evita bucles si algo sigue en caché
    await updateAndReload();
    return true;
  }
  return false;
}

export function localBanner(db) {
  if (db.mode !== "local") return;
  const b = document.createElement("div");
  b.className = "local-banner";
  b.textContent = "Modo local de pruebas: solo funciona entre pestañas de este navegador. Configura Firebase para jugar con móviles.";
  document.body.appendChild(b);
}
