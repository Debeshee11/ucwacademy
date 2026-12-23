/* Careers: the pure rules. No database, no network, so every line can be unit-tested.
   Roles, the five stages, how questions are drawn and shuffled per candidate, how each stage is marked, and the status flow. */
const crypto = require("crypto");

const ROLES = { er: "Equity Research", bd: "Business Development", rm: "Relationship Manager", ai: "AI Engineer", da: "Data Analyst" };
const LEVELS = { intern: "Internship", job: "Full-time job" };
/* Open positions: which roles take applications, and at which level. Everything else is closed (old applications stay readable). */
const OPEN_POSITIONS = { er: ["intern", "job"], rm: ["intern", "job"], da: ["job"] };
const CODE = { er: "ER", rm: "RM", da: "DA", bd: "BD", ai: "AI" };
const positionId = (role, level) => `UC-${CODE[role] || "XX"}-${level === "intern" ? "INT" : "FT"}`;
const isOpen = (role, level) => !!(OPEN_POSITIONS[role] && OPEN_POSITIONS[role].includes(level));
const refOf = n => `UC-${new Date().getFullYear()}-${String(n).padStart(5, "0")}`;

/* ---- eligibility: must-have (stops the application), flag (continues, the team sees it) ---- */
const HOME_CITIES = ["vadodara", "baroda"];
const GRAD = { min: 2024, max: 2027 }, MIN_WEEKS = 8, MIN_HOURS = 40, MAX_JOIN_DAYS = 30;
const EXP = ["0", "u6", "6-12", "1-2", "2-3", "3+"];
const NOT_MATCH = {
  office: "This role works from our Vadodara office on set days, so we cannot take it forward without that commitment.",
  city: "This role is based in Vadodara and needs you to be there, so we cannot take it forward unless you can relocate.",
  grad: `We are looking for graduates of ${GRAD.min} to ${GRAD.max} for this role.`,
  window: `The internship must run at least ${MIN_WEEKS} weeks, with a clear start and end date.`,
  hours: `The internship is full-time, at least ${MIN_HOURS} hours a week.`
};
/* a: { city, relocate:"yes"|"no", gradYear, office:"yes"|"no", from, to, hours, join, exp, certs }. Returns { stop: "" | message, flags: [text] } */
function eligibility(role, level, a, now = Date.now()) {
  a = a || {}; const flags = [], day = 864e5;
  const city = String(a.city || "").trim().toLowerCase();
  const local = HOME_CITIES.some(c => city.includes(c));
  if (!local) { if (a.relocate !== "yes") return { stop: NOT_MATCH.city, flags }; flags.push(`Lives in ${a.city || "another city"}; will relocate`); }
  const gy = Number(a.gradYear); if (!Number.isInteger(gy) || gy < GRAD.min || gy > GRAD.max) return { stop: NOT_MATCH.grad, flags };
  if (a.office !== "yes") return { stop: NOT_MATCH.office, flags };
  if (level === "intern") {
    const f = Date.parse(a.from), t = Date.parse(a.to), hrs = Number(a.hours);
    if (!(f >= now - day) || !(t > f) || (t - f) / (7 * day) < MIN_WEEKS - 0.15) return { stop: NOT_MATCH.window, flags };
    if (!(hrs >= MIN_HOURS && hrs <= 60)) return { stop: NOT_MATCH.hours, flags };
  } else {
    const j = Date.parse(a.join); if (!(j >= now - day)) return { stop: "Please enter your earliest joining date, today or later.", flags };
    if ((j - now) / day > MAX_JOIN_DAYS) flags.push(`Earliest joining is more than ${MAX_JOIN_DAYS} days away`);
    if (!EXP.includes(String(a.exp))) return { stop: "Please choose your total work experience.", flags };
    if (["2-3", "3+"].includes(String(a.exp))) flags.push("2 or more years of experience for a fresher role");
  }
  if (/nism|cfa|cfp|ca\b|cs\b/i.test(String(a.certs || ""))) flags.push("Holds a finance certification: " + C_clean(a.certs));
  return { stop: "", flags };
}
const C_clean = s => String(s || "").replace(/[\u0000-\u001f\u007f]/g, " ").replace(/\s+/g, " ").trim().slice(0, 80);

/* The written part of the form: three short stories and one task per role (word ranges). */
const STORIES = [
  { id: "s1", p: "Describe a project or task you started on your own, without being told to.", min: 80, max: 300 },
  { id: "s3", p: "Tell us about a risk you took. What did you get from it?", min: 80, max: 300 },
  { id: "s4", p: "What have you changed in your life after an experience, a realisation, a book or a mentor?", min: 80, max: 300 }
];
const TASKS = {
  rm: { id: "rm_scenario", p: "A 55-year-old client calls, worried after a 12% market fall, and wants to withdraw all her mutual fund investments. What would you say to her?", min: 100, max: 300 },
  er: { id: "er_case", p: "Pick one listed Indian company you follow. In under 250 words: what does it do, what is one number from its last annual report that matters most, and would you buy, hold or avoid it, and why?", min: 150, max: 250 },
  da: { id: "da_case", p: "A manager gives you a sheet of 2,000 client transactions (date, client, amount, category). In under 250 words: how would you check it is clean, what is the first question you would answer from it, and what chart would you show the manager?", min: 150, max: 250 }
};

/* The five stages. cut = knock-out percentage (0 means no knock-out). w = weight in the composite. */
const STAGES = [
  { n: 1, k: "apt", name: "Aptitude", blurb: "Numbers, logic and reading. No calculator needed.", mins: 25, cut: 35, w: 20 },
  { n: 2, k: "tech", name: "Role knowledge", blurb: "Questions on the craft of the role you applied for.", mins: 30, cut: 40, w: 30 },
  { n: 3, k: "case", name: "Work sample", blurb: "One real-world task, answered in writing.", mins: 50, cut: 0, w: 25 },
  { n: 4, k: "beh", name: "Judgement and behaviour", blurb: "Workplace scenarios and two short stories from your life.", mins: 25, cut: 0, w: 15 },
  { n: 5, k: "vid", name: "Video introduction", blurb: "A short recording of up to two minutes, so we meet you.", mins: 15, cut: 0, w: 10 }
];
const GRACE_MS = 120e3;
const DRAW = {
  apt: { intern: { e: 9, m: 9 }, job: { e: 3, m: 8, h: 7 } },
  tech: { intern: { e: 8, m: 9, h: 3 }, job: { e: 3, m: 9, h: 8 } }
};
const SJT_COUNT = 10, PTS = { e: 1, m: 2, h: 3 };

/* ---- seeded randomness: the same candidate always gets the same paper and the same option order ---- */
function seedOf(s) { return crypto.createHash("sha256").update(String(s)).digest().readUInt32LE(0); }
function rng(seed) { let a = seedOf(seed) >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function shuffle(arr, seed) { const r = rng(seed), a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
const perm = (appId, qid, n) => shuffle([...Array(n).keys()], `${appId}|${qid}`);

const pick = (list, n, seed) => shuffle(list, seed).slice(0, n);
function drawIds(bank, appId, stageK, role, level) {
  if (stageK === "apt" || stageK === "tech") {
    const pool = stageK === "apt" ? bank.apt : (bank.tech[role] || []), want = DRAW[stageK][level];
    let ids = [];
    for (const d of Object.keys(want)) ids = ids.concat(pick(pool.filter(x => x.d === d), want[d], `${appId}|${stageK}|${d}`).map(x => x.id));
    return shuffle(ids, `${appId}|${stageK}|order`);
  }
  if (stageK === "beh") return pick(bank.sjt, SJT_COUNT, `${appId}|sjt`).map(x => x.id).concat(bank.star.map(x => x.id));
  return [];
}
const byId = (bank, role) => { const m = {}; for (const x of bank.apt.concat(bank.tech[role] || [], bank.sjt, bank.star)) m[x.id] = x; return m; };

/* What the candidate sees: no answers, options in their own order. */
function publicQuestion(item, appId) {
  if (item.t === "num") return { id: item.id, t: "num", p: item.p, u: item.unit || "" };
  if (item.o) { const pm = perm(appId, item.id, item.o.length); return { id: item.id, t: item.s ? "sjt" : "mcq", p: item.p, o: pm.map(i => item.o[i]) }; }
  return { id: item.id, t: "text", p: item.p };
}

/* ---- marking ---- */
const words = s => (String(s || "").trim().match(/[\p{L}\p{N}'’%.-]+/gu) || []).length;
function markMcqSet(items, appId, answers, weighted) {
  let got = 0, max = 0, right = 0, n = 0;
  for (const it of items) {
    const w = weighted ? (PTS[it.d] || 1) : 1; max += w; n++;
    const a = answers ? answers[it.id] : null;
    if (a == null || a === "") continue;
    if (it.t === "num") { const x = parseFloat(String(a).replace(/,/g, "")); if (Number.isFinite(x) && Math.abs(x - it.n) <= (it.tol || 0.005)) { got += w; right++; } continue; }
    const pm = perm(appId, it.id, it.o.length), i = Number(a);
    if (Number.isInteger(i) && i >= 0 && i < pm.length && pm[i] === 0) { got += w; right++; }
  }
  return { score: max ? Math.round((got / max) * 1000) / 10 : 0, right, n };
}
function markSjt(items, appId, answers) {
  let got = 0, max = 0;
  for (const it of items) {
    max += Math.max(...it.s);
    const a = answers ? answers[it.id] : null; if (a == null || a === "") continue;
    const pm = perm(appId, it.id, it.o.length), i = Number(a);
    if (Number.isInteger(i) && i >= 0 && i < pm.length) got += it.s[pm[i]];
  }
  return max ? (got / max) * 100 : 0;
}
/* Keyword coverage against the rubric: a transparent first-pass. A person (or the optional AI) confirms it. */
function markWritten(text, rubric, minWords) {
  const t = String(text || ""), low = t.toLowerCase(), wc = words(t);
  const dims = rubric.map(d => {
    let s;
    if (d.kw && d.kw.length) { const hit = d.kw.filter(k => low.includes(String(k).toLowerCase())); const need = Math.max(2, Math.ceil(d.kw.length * 0.4)); s = Math.min(1, hit.length / need); return { l: d.l, w: d.w, s: Math.round(s * 100), hit }; }
    const sentences = (t.match(/[.!?]+(\s|$)/g) || []).length; s = Math.min(1, wc / Math.max(1, minWords)) * (sentences >= 4 ? 1 : 0.7);
    return { l: d.l, w: d.w, s: Math.round(s * 100), hit: [] };
  });
  let score = dims.reduce((a, d) => a + d.w * d.s / 100, 0);
  if (wc < minWords * 0.6) score = Math.min(score, 40);
  if (wc === 0) score = 0;
  return { score: Math.round(score * 10) / 10, dims, wc };
}
function markStar(texts, stars) {
  const parts = stars.map((st, i) => { const t = String((texts || {})[st.id] || ""), low = t.toLowerCase(), wc = words(t), hit = (st.kw || []).filter(k => low.includes(k)).length;
    const len = Math.min(1, wc / 90), cov = Math.min(1, hit / 4); return wc === 0 ? 0 : Math.round((len * 0.6 + cov * 0.4) * 100); });
  return parts.length ? parts.reduce((a, b) => a + b, 0) / parts.length : 0;
}

/* Weighted over the stages that have a score. Video counts once a person has rated it. */
function composite(st) {
  let num = 0, den = 0;
  for (const s of STAGES) { const r = st && st[s.n]; if (r && typeof r.score === "number") { num += s.w * r.score; den += s.w; } }
  return den ? Math.round((num / den) * 10) / 10 : null;
}
const nextStage = st => { for (const s of STAGES) if (!(st && st[s.n] && st[s.n].done)) return s.n; return 0; };

/* Status values: applied, testing, tested, shortlisted, interview, offer, hold, rejected, closed (knocked out), lapsed (went quiet). */
const DECISIONS = ["shortlisted", "interview", "offer", "hold", "rejected"];
const OPEN = ["applied", "testing"];
const SLA_DAYS = 7;

const validEmail = e => /^[^@\s]{1,64}@[^@\s]{1,200}\.[^@\s]{2,}$/.test(e) && e.length <= 254;
const validPhone = p => /^\+?[0-9][0-9 -]{7,14}$/.test(p);
const cleanText = (s, n) => String(s == null ? "" : s).replace(/[\u0000-\u001f\u007f]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);
const cleanUrl = s => { s = cleanText(s, 200); if (!s) return ""; if (!/^https?:\/\//i.test(s)) s = "https://" + s; try { const u = new URL(s); return /^https?:$/.test(u.protocol) && u.hostname.includes(".") ? u.href : ""; } catch { return ""; } };

/* File type from the first bytes, not from the name the browser sent. */
function fileKind(buf) {
  if (buf.length > 4 && buf.slice(0, 4).toString("latin1") === "%PDF") return "pdf";
  if (buf.length > 4 && buf[0] === 0x50 && buf[1] === 0x4b) return "docx";
  if (buf.length > 8 && buf[0] === 0xD0 && buf[1] === 0xCF && buf[2] === 0x11 && buf[3] === 0xE0) return "doc";
  return "";
}
function videoKind(buf) { return buf.length > 4 && buf[0] === 0x1A && buf[1] === 0x45 && buf[2] === 0xDF && buf[3] === 0xA3 ? "webm" : buf.length > 12 && buf.slice(4, 8).toString("latin1") === "ftyp" ? "mp4" : ""; }

const newToken = () => crypto.randomBytes(24).toString("base64url");
const hashToken = t => crypto.createHash("sha256").update(String(t)).digest("hex");
const sameHash = (a, b) => { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); };

module.exports = { ROLES, LEVELS, OPEN_POSITIONS, positionId, isOpen, refOf, eligibility, STORIES, TASKS, GRAD, MIN_WEEKS, MIN_HOURS, STAGES, GRACE_MS, DRAW, SLA_DAYS, DECISIONS, OPEN, seedOf, rng, shuffle, perm, drawIds, byId, publicQuestion, words, markMcqSet, markSjt, markWritten, markStar, composite, nextStage, validEmail, validPhone, cleanText, cleanUrl, fileKind, videoKind, newToken, hashToken, sameHash };
