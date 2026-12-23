/* Careers: how to judge an application. Pure functions, no database, unit-tested.
   analyseApp(a)  -> one candidate: a 0-100 "application fit" guide, the parts it is made of, writing analysis, consistency checks.
   insights(apps) -> the whole pipeline: funnel, splits by role / source / city / year, pay, flags, scores.
   This is a guide for a person who decides. It never accepts or rejects anyone by itself. */
const C = require("./careers_core");

const wordsOf = t => String(t || "").toLowerCase().match(/[a-z0-9\u0900-\u0aff'’%.-]+/g) || [];
const sentencesOf = t => String(t || "").split(/[.!?\n]+/).map(s => s.trim()).filter(s => s.split(/\s+/).length > 2);
const median = xs => { const s = xs.filter(Number.isFinite).sort((a, b) => a - b); if (!s.length) return null; const m = s.length >> 1; return s.length % 2 ? s[m] : Math.round(((s[m - 1] + s[m]) / 2) * 100) / 100; };
const avg = xs => { const s = xs.filter(Number.isFinite); return s.length ? Math.round((s.reduce((a, b) => a + b, 0) / s.length) * 10) / 10 : null; };
const pct = (n, d) => d ? Math.round((n / d) * 100) : 0;
const clamp = (x, lo, hi) => Math.max(lo, Math.min(hi, x));

/* what a good answer to each role task mentions: groups of words, a group counts once if any word is found */
const TASK_GROUPS = {
  da: [
    ["Checks for duplicates", /duplicat|dedup/], ["Handles blanks and nulls", /blank|missing|null|empty|n\/a/], ["Fixes formats and types", /format|data type|text to|standardi[sz]|consisten|clean/],
    ["Looks for outliers or errors", /outlier|anomal|error|wrong|invalid|negative/], ["Reconciles totals or counts", /reconcil|total|sum|count|row|match|compare|validate|verify|cross-?check/],
    ["Names a clear first question", /trend|top|average|mean|growth|compare|segment|per client|by category|which client|highest|lowest/], ["Picks a fitting chart", /line chart|bar chart|bar|line|pie|histogram|scatter|chart|graph|dashboard|visual/],
    ["Names a tool", /excel|sql|python|power ?bi|tableau|pivot|google sheets|pandas/]],
  er: [
    ["Says what the company does", /business|segment|product|customers|sells|manufactur|operates|serves|revenue from/], ["Uses a real number", /\d+(\.\d+)?\s?(%|cr|crore|lakh|x|bn|billion|million)|₹\s?\d|rs\.?\s?\d/], ["Looks at profit or margin", /profit|margin|ebitda|pat\b|earnings|eps/],
    ["Looks at growth", /growth|cagr|yoy|year[- ]on[- ]year|grew|increase/], ["Looks at debt or cash", /debt|leverage|cash flow|cash|interest cover|borrow/], ["Uses a return or valuation measure", /roe|roce|p\/e|pe ratio|valuation|price to|ev\/|book value|dividend/],
    ["Names a risk", /risk|competition|regulat|cyclical|commodity|dependence|concentration|slowdown/], ["Gives a clear call with a reason", /\b(buy|hold|avoid|sell|accumulate)\b.*\b(because|since|as|due to|reason)\b|\bbecause\b/]],
  rm: [
    ["Listens first and acknowledges worry", /listen|understand|empath|worr|concern|fear|anxious|i hear|it is natural|natural to/], ["Stays calm, does not argue", /calm|reassur|patient|gently|respect/], ["Explains that falls are normal", /correction|volatil|cycle|fall|normal|temporary|history|recover|bounce|past crashes|2008|2020|covid/],
    ["Links to her goals and time horizon", /goal|horizon|long[- ]term|retire|child|education|years|time frame|timeline/], ["Mentions risk profile or diversification", /risk profile|diversif|asset allocation|debt|balanced|allocation/], ["Suggests a step other than full withdrawal", /sip|stay invested|partial|rebalanc|switch|pause|review|plan|meet|discuss|hold on|wait/],
    ["Offers follow-up and clear next step", /follow[- ]?up|call you|meeting|review|next week|schedule|touch|send you|check in/], ["Honest, no promises of returns", /no guarantee|cannot promise|can't promise|not guarantee|no one can|uncertain|honest/]]
};
const GENERIC = /passionate|hard[- ]?working|team player|fast learner|self[- ]?motivated|go[- ]?getter|dynamic|synerg|leverage|in today'?s (fast|digital|competitive)|i am writing to|delve|tapestry|testament|navigate the (complex|ever)|ever[- ]evolving|results[- ]driven|think outside the box|out of the box|detail[- ]oriented/g;

/* one written answer */
function writing(q, text, pasted) {
  const t = String(text || ""), w = wordsOf(t), n = w.length, ss = sentencesOf(t);
  const nums = (t.match(/\d+(?:[.,]\d+)?\s?(?:%|k|cr|crore|lakh|hours?|hrs?|weeks?|months?|years?|x)?/gi) || []).length;
  const caps = (t.replace(/(^|[.!?]\s+)[A-Z]/g, "$1_").match(/\b[A-Z][a-zA-Z]{2,}\b/g) || []).filter(x => !/^(The|And|But|This|That|When|With|Then|Also|Our|Their|There|These|Those|Because|After|Before|While|What|Why|How|Who|Which|Since|Once|From|Into|Over|Under)$/.test(x)).length;
  const specifics = nums + caps, uniq = n ? new Set(w).size / n : 0, I = w.filter(x => x === "i" || x === "my" || x === "me").length, we = w.filter(x => x === "we" || x === "our" || x === "us").length;
  const generic = (t.match(GENERIC) || []).length;
  return { id: q.id, q: q.p, words: n, min: q.min, max: q.max, inRange: n >= q.min && n <= q.max, sentences: ss.length, avgSentence: ss.length ? Math.round((n / ss.length) * 10) / 10 : 0,
    unique: Math.round(uniq * 100), numbers: nums, names: caps, specifics, ownership: I + we ? Math.round((I / (I + we)) * 100) : null, generic, pasted: !!pasted };
}
const jaccard = (a, b) => { const A = new Set(wordsOf(a)), B = new Set(wordsOf(b)); if (!A.size || !B.size) return 0; let i = 0; A.forEach(x => B.has(x) && i++); return i / (A.size + B.size - i); };

function taskCoverage(role, text) {
  const g = TASK_GROUPS[role]; if (!g) return null;
  const t = String(text || "").toLowerCase(), hit = [], miss = [];
  g.forEach(([label, re]) => (re.test(t) ? hit : miss).push(label));
  return { hit, miss, pct: pct(hit.length, g.length) };
}
const yearsIn = s => (String(s || "").match(/\b(20[0-3]\d)\b/g) || []).map(Number);
const mmss = s => `${Math.floor(s / 60)}m ${String(s % 60).padStart(2, "0")}s`;
const FIT_FLAG = /^(Finished the form|Pasted text)/;

function analyseApp(a) {
  a = a || {}; const say = a.say || {}, pasted = new Set(((a.flags || []).find(f => /^Pasted text in /.test(f)) || "").replace("Pasted text in ", "").split(/,\s*/).filter(Boolean));
  const task = C.TASKS[a.role], qs = C.STORIES.concat(task ? [task] : []);
  const wr = qs.map(q => writing(q, say[q.id], pasted.has(q.id)));
  const stories = wr.filter(x => /^s\d/.test(x.id)), taskW = wr.find(x => task && x.id === task.id);
  const cov = taskCoverage(a.role, task ? say[task.id] : "");

  /* consistency checks: each is ok / watch, with a plain sentence */
  const checks = [], add = (ok, t) => checks.push({ ok: !!ok, t });
  const gy = Number(a.elig?.gradYear), ey = yearsIn(a.edu);
  if (ey.length) add(ey.includes(gy), ey.includes(gy) ? `Education line (${a.edu}) matches graduation year ${gy}.` : `Education line says ${ey.join(", ")} but graduation year given is ${gy || "none"}. Ask which is right.`);
  const last = a.pay?.last, exp = a.pay?.exp;
  if (exp != null) {
    if (last > 0) { const hike = Math.round(((exp - last) / last) * 100); add(hike <= 50, hike <= 50 ? `Expects ${hike >= 0 ? "+" : ""}${hike}% on last pay.` : `Expects +${hike}% on last pay (₹${last} to ₹${exp} a month). Check how they justify it.`); }
    if (String(a.elig?.exp) === "0" && last > 0) add(false, `Says no work experience but reports a last pay of ₹${last} a month. Check for internships.`);
    if (a.level === "job" && exp > 60000) add(false, `Expected pay ₹${exp} a month is high for a fresher role.`);
  }
  if (a.secs) add(a.secs >= 420, a.secs >= 420 ? `Took ${mmss(a.secs)} to fill the form.` : `Filled the whole form in ${mmss(a.secs)}. The writing alone should take longer. Check for pasted or prepared text.`);
  const pn = [...pasted]; add(pn.length === 0, pn.length ? `Pasted text into ${pn.length} of ${qs.length} written answers.` : "All written answers were typed or spoken.");
  const sim = []; for (let i = 0; i < stories.length; i++) for (let j = i + 1; j < stories.length; j++) { const s = jaccard(say[stories[i].id], say[stories[j].id]); if (s > 0.45) sim.push(`${stories[i].id} and ${stories[j].id}`); }
  if (stories.length) add(!sim.length, sim.length ? `Answers ${sim.join("; ")} share a lot of wording.` : "The three stories are different from one another.");
  add(!!a.cv?.path, a.cv?.path ? "CV uploaded." : a.cv?.failed ? "CV upload failed. Ask for it by email, or the candidate can add it from their link." : "No CV.");
  add(!!(a.links?.li || a.links?.gh || a.links?.pf), a.links?.li || a.links?.gh || a.links?.pf ? "Has a LinkedIn or work link." : "No LinkedIn, GitHub or portfolio link.");
  if (a.elig?.certs) add(true, `Certification: ${a.elig.certs}.`);

  /* the guide score: 100 points */
  const flagsFit = (a.flags || []).filter(f => !FIT_FLAG.test(f)).length;
  const pFit = clamp(20 - flagsFit * 4, 0, 20);
  const pTask = Math.round(((cov ? cov.pct : 0) / 100) * (taskW && taskW.inRange ? 30 : 24));
  const storyPts = stories.map(s => (s.inRange ? 0.2 : 0) + clamp(s.specifics / 4, 0, 1) * 0.4 + clamp((s.unique - 40) / 25, 0, 1) * 0.2 + (s.generic === 0 ? 0.2 : s.generic === 1 ? 0.1 : 0));
  const pStory = stories.length ? Math.round((storyPts.reduce((x, y) => x + y, 0) / stories.length) * 25) : 0;
  const pAuth = clamp(15 - pn.length * 3 - (a.secs && a.secs < 150 ? 6 : a.secs && a.secs < 420 ? 3 : 0) - (sim.length ? 4 : 0), 0, 15);
  const pDone = (a.cv?.path ? 4 : 0) + (a.links?.li || a.links?.gh || a.links?.pf ? 3 : 0) + (a.edu ? 1 : 0) + (a.org || a.elig?.certs ? 2 : 0);
  const parts = [
    { l: "Fit with the role's conditions", s: pFit, max: 20, n: flagsFit ? `${flagsFit} flag${flagsFit > 1 ? "s" : ""} to discuss` : "No flags" },
    { l: "Role task: what the answer covers", s: pTask, max: 30, n: cov ? `${cov.hit.length} of ${cov.hit.length + cov.miss.length} expected points` : "no task" },
    { l: "Stories: specific and original", s: pStory, max: 25, n: stories.length ? `${avg(stories.map(s => s.specifics))} specifics a story on average` : "" },
    { l: "Own work: typed, not pasted, took time", s: pAuth, max: 15, n: pn.length ? `${pn.length} pasted` : "typed or spoken" },
    { l: "Complete profile: CV, links, education", s: pDone, max: 10, n: "" }];
  const score = parts.reduce((t, p) => t + p.s, 0);
  return { score, band: score >= 70 ? "Strong" : score >= 50 ? "Review closely" : "Weak", parts, checks, writing: wr, task: cov, watch: checks.filter(c => !c.ok).length };
}

/* the whole pipeline */
function insights(apps, now = Date.now()) {
  apps = apps || []; const N = apps.length, day = 864e5;
  const done = a => Object.values(a.st || {}).filter(x => x.done).length;
  const started = apps.filter(a => done(a) > 0 || a.status === "testing").length;
  const finished = apps.filter(a => done(a) >= 5).length;
  const SL = ["shortlisted", "interview", "offer"], shortl = apps.filter(a => SL.includes(a.status)).length, offers = apps.filter(a => a.status === "offer").length;
  const funnel = [["Applied", N], ["Started the tests", started], ["Finished all 5 stages", finished], ["Shortlisted or later", shortl], ["Offer", offers]].map(([l, n]) => ({ l, n, p: pct(n, N) }));
  const stages = C.STAGES.map(s => { const sc = apps.map(a => a.st?.[s.n]).filter(x => x?.done); return { n: s.n, name: s.name, done: sc.length, p: pct(sc.length, N), avg: avg(sc.map(x => x.score)) }; });
  const split = (keyFn, top) => { const m = new Map(); apps.forEach(a => { const k = keyFn(a); if (k == null || k === "") return; (m.get(k) || m.set(k, []).get(k)).push(a); }); return [...m.entries()].map(([k, xs]) => ({ k, n: xs.length, fit: avg(xs.map(x => x._fit)), comp: avg(xs.map(x => x.comp)), short: xs.filter(x => SL.includes(x.status)).length })).sort((a, b) => b.n - a.n).slice(0, top || 12); };
  apps.forEach(a => { try { a._fit = a.say ? analyseApp(a).score : null; } catch { a._fit = null; } });
  const cityKey = a => { const c = String(a.elig?.city || a.city || "").trim().toLowerCase(); if (!c) return "Not given"; return /vadodara|baroda/.test(c) ? "Vadodara" : c.replace(/\b\w/g, m => m.toUpperCase()).slice(0, 24); };
  const byRole = split(a => `${C.ROLES[a.role] || a.role} · ${a.level === "intern" ? "Internship" : "Job"}`);
  const pay = ["intern", "job"].map(l => { const xs = apps.filter(a => a.level === l && a.pay); return { level: l === "intern" ? "Internship" : "Job", n: xs.length, last: median(xs.map(a => a.pay.last).filter(x => x > 0)), exp: median(xs.map(a => a.pay.exp)), lo: Math.min(...xs.map(a => a.pay.exp).filter(Number.isFinite)), hi: Math.max(...xs.map(a => a.pay.exp).filter(Number.isFinite)) }; }).filter(p => p.n);
  const flagCount = new Map(); apps.forEach(a => (a.flags || []).forEach(f => { const k = f.replace(/\d{4}-\d\d-\d\d/, "").replace(/Lives in .*; will relocate/, "Lives outside Vadodara, will relocate").replace(/Pasted text in .*/, "Pasted text in answers").replace(/Holds a finance certification:.*/, "Holds a finance certification"); flagCount.set(k, (flagCount.get(k) || 0) + 1); }));
  const flags = [...flagCount.entries()].map(([k, n]) => ({ k, n, p: pct(n, N) })).sort((a, b) => b.n - a.n).slice(0, 8);
  const fits = apps.map(a => a._fit).filter(x => x != null), dist = [["80 to 100", 80, 101], ["60 to 79", 60, 80], ["40 to 59", 40, 60], ["Under 40", 0, 40]].map(([l, lo, hi]) => ({ l, n: fits.filter(x => x >= lo && x < hi).length }));
  const days = Array.from({ length: 14 }, (_, i) => { const d0 = new Date(now - (13 - i) * day); d0.setHours(0, 0, 0, 0); const s = d0.getTime(); return { d: d0.toLocaleDateString("en-IN", { day: "numeric", month: "short" }), n: apps.filter(a => a.created >= s && a.created < s + day).length }; });
  const stuck = apps.filter(a => ["applied"].includes(a.status) && done(a) === 0 && now - a.created > 3 * day).length;
  const dropped = apps.filter(a => ["applied", "testing"].includes(a.status) && now - (a.last || a.created) > 7 * day).length;
  const graded = apps.filter(a => a.say);
  const out = {
    total: N, withForm: graded.length, funnel, stages, byRole, bySource: split(a => a.src || "Direct"), byCity: split(cityKey, 8), byYear: split(a => a.elig?.gradYear ? String(a.elig.gradYear) : ""), pay, flags, dist,
    avgFit: avg(fits), avgComp: avg(apps.map(a => a.comp)), medianSecs: median(graded.map(a => a.secs).filter(x => x > 0)),
    rates: { cv: pct(apps.filter(a => a.cv?.path).length, N), cvFailed: apps.filter(a => a.cv?.failed).length, links: pct(apps.filter(a => a.links?.li || a.links?.gh || a.links?.pf).length, N), paste: pct(graded.filter(a => (a.flags || []).some(f => /^Pasted/.test(f))).length, graded.length), rush: pct(graded.filter(a => (a.flags || []).some(f => /unusually fast/.test(f))).length, graded.length), mkt: pct(apps.filter(a => a.mkt).length, N), relocating: pct(apps.filter(a => cityKey(a) !== "Vadodara").length, N) },
    days, stuck, dropped, waiting: apps.filter(a => a.status === "tested").length
  };
  apps.forEach(a => { delete a._fit; });
  return out;
}

module.exports = { analyseApp, insights, writing, taskCoverage, TASK_GROUPS };
