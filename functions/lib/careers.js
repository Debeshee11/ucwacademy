/* Careers: apply, five timed stages, marking, emails, reminders and the admin pipeline.
   Everything is marked on the server. The question bank (with answers) lives in Firestore (cbank/main), uploaded by the admin, never in the public repository.
   Candidates have no login: each gets a private link carrying an unguessable token. */
const { functions, admin, db, FV, makeR, fail, needAdmin } = require("./common");
const { ADMIN_EMAILS } = require("./staff");
const C = require("./careers_core");
const Insight = require("./careers_insight");
const Mail = require("./careers_mail");
const { ai } = require("./careers_ai");

const R = makeR({ timeoutSeconds: 60 });
const RBIG = makeR({ timeoutSeconds: 120, memory: "512MB" });
const DAY = 86400e3;

/* ---- the question bank ---- */
let bankCache = null;
/* The bank is stored as one JSON string (no index limits, no nested-array limits); older uploads were stored as fields and still load. */
exports.__bank = () => loadBank(); /* for tests */
const bankFrom = s => { const d = s.data(); return d && typeof d.json === "string" ? JSON.parse(d.json) : d; };
async function loadBank() {
  if (bankCache && Date.now() - bankCache.t < 10 * 60e3) return bankCache.b;
  const s = await db.doc("cbank/main").get();
  if (!s.exists) fail("failed-precondition", "The assessments are being prepared. Please try again soon.");
  bankCache = { b: bankFrom(s), t: Date.now() }; return bankCache.b;
}
function bankOk(b) {
  const mcq = x => Array.isArray(x.o) && x.o.length === 4 && new Set(x.o).size === 4 && typeof x.p === "string" && x.a === 0 && ["e", "m", "h"].includes(x.d);
  if (!b || !Array.isArray(b.apt) || !b.apt.every(mcq) || !b.tech || !Array.isArray(b.sjt) || !Array.isArray(b.star) || !Array.isArray(b.video) || !b.case) return "Not a careers question bank.";
  for (const r of Object.keys(C.ROLES)) { if (!Array.isArray(b.tech[r]) || !b.tech[r].every(mcq)) return `Missing or broken questions for ${r}.`; for (const l of Object.keys(C.LEVELS)) if (!b.case[r] || !b.case[r][l] || !Array.isArray(b.case[r][l].rubric)) return `Missing work sample for ${r} ${l}.`; }
  for (const k of Object.keys(C.DRAW)) for (const l of Object.keys(C.LEVELS)) for (const d of Object.keys(C.DRAW[k][l])) { const pool = k === "apt" ? b.apt : null; if (pool && pool.filter(x => x.d === d).length < C.DRAW[k][l][d]) return `Not enough ${d} aptitude questions.`; if (!pool) for (const r of Object.keys(C.ROLES)) if (b.tech[r].filter(x => x.d === d).length < C.DRAW[k][l][d]) return `Not enough ${d} questions for ${r}.`; }
  if (b.sjt.length < 10 || !b.sjt.every(x => Array.isArray(x.s) && x.s.length === 4 && Array.isArray(x.o) && x.o.length === 4)) return "Judgement scenarios are broken.";
  return "";
}

/* ---- mail queue: documents in "mail" are sent by the Firebase "Trigger Email" extension once it is installed ---- */
async function queueMail(kind, a, x = {}) {
  const m = Mail.build(kind, a, x);
  await db.collection("mail").add({ to: [x.to || a.email], message: { subject: m.s, text: m.t, html: Mail.html(m.t) }, kind, appId: a.id || x.appId || "", created: Date.now() });
}

/* ---- identify a candidate from their link ---- */
async function who(t) {
  t = String(t || ""); const i = t.indexOf(".");
  if (i < 6 || i > 40 || t.length > 120) fail("permission-denied", "This link is not valid.");
  const id = t.slice(0, i), tok = t.slice(i + 1);
  if (!/^[A-Za-z0-9]{10,40}$/.test(id)) fail("permission-denied", "This link is not valid.");
  const ref = db.doc("apps/" + id), s = await ref.get();
  if (!s.exists || !C.sameHash(s.get("tok") || "", tok)) fail("permission-denied", "This link is not valid.");
  return { ref, a: { id, ...s.data() } };
}
const strip = a => { const { tok, ...r } = a; return r; };
const intFlag = n => Math.max(0, Math.min(999, Math.floor(Number(n) || 0)));
const cleanFlags = f => ({ blur: intFlag(f?.blur), paste: intFlag(f?.paste), fs: intFlag(f?.fs), copy: intFlag(f?.copy) });
const bucket = () => { try { return admin.storage().bucket(); } catch { return admin.storage().bucket("ucwacademy.firebasestorage.app"); } };
async function putFile(path, buf, contentType) {
  let err;
  for (const n of [null, "ucwacademy.firebasestorage.app", "ucwacademy.appspot.com"]) {
    try { const b = n ? admin.storage().bucket(n) : bucket(); await b.file(path).save(buf, { contentType, resumable: false }); return n || b.name; } catch (e) { err = e; }
  }
  throw err;
}

/* Files: Storage first; if Storage refuses (not set up, rules, quota), keep the file in Firestore in 700 KB pieces so nothing a candidate sends is ever lost. */
const CHUNK = 700000, bkey = path => require("crypto").createHash("sha1").update(path).digest("hex").slice(0, 20);
async function saveBlob(path, buf, contentType) {
  try { return await putFile(path, buf, contentType); }
  catch (e) {
    console.error("Storage failed, keeping the file in Firestore:", path, e.message);
    const b64 = buf.toString("base64"), n = Math.ceil(b64.length / CHUNK) || 1, k = bkey(path), batch = db.batch();
    if (n > 12) throw e;
    for (let i = 0; i < n; i++) batch.set(db.doc(`cblob/${k}_${i}`), { path, i, n, d: b64.slice(i * CHUNK, (i + 1) * CHUNK), at: Date.now() });
    await batch.commit(); return "firestore";
  }
}
async function readBlob(path, bn) {
  if (bn === "firestore") {
    const k = bkey(path), first = await db.doc(`cblob/${k}_0`).get(); if (!first.exists) fail("not-found", "The file is missing.");
    const n = first.get("n"), parts = [first.get("d")];
    for (let i = 1; i < n; i++) parts.push((await db.doc(`cblob/${k}_${i}`).get()).get("d") || "");
    return Buffer.from(parts.join(""), "base64");
  }
  return (await (bn ? admin.storage().bucket(bn) : bucket()).file(path).download())[0];
}
/* anything unexpected becomes a calm message; the real error goes to the logs */
const guard = fn => async (data, ctx) => {
  try { return await fn(data, ctx); }
  catch (e) { if (e instanceof functions.https.HttpsError) throw e; console.error("careers error:", e && e.stack || e); fail("unavailable", "Something went wrong on our side, not yours. Your answers are safe. Please press Try again in a moment."); }
};

/* ---------------- APPLY ---------------- */
exports.careersApply = R.https.onCall(async (data, ctx) => {
  if (data?.hp) return { ok: true };                                   /* the hidden field: a robot filled it */
  const name = C.cleanText(data?.name, 80), email = C.cleanText(data?.email, 254).toLowerCase(), phone = C.cleanText(data?.phone, 20), city = C.cleanText(data?.city, 60);
  const role = String(data?.role || ""), level = String(data?.level || "");
  if (name.length < 2) fail("invalid-argument", "Please enter your full name.");
  if (!C.validEmail(email)) fail("invalid-argument", "Please enter a valid email address.");
  if (!C.validPhone(phone)) fail("invalid-argument", "Please enter a valid mobile number.");
  if (!C.ROLES[role] || !C.LEVELS[level]) fail("invalid-argument", "Please choose a role and whether it is an internship or a job.");
  if (data?.consent !== true) fail("invalid-argument", "Please tick the consent box so we can process your application.");
  if (!C.isOpen(role, level)) fail("failed-precondition", "This position is not open for applications right now. Please check the open roles.");

  /* eligibility is decided here again: the browser check is only for speed */
  const el = data?.el && typeof data.el === "object" ? data.el : {};
  const elig = { city: C.cleanText(el.city || city, 60), relocate: el.relocate === "yes" ? "yes" : "no", gradYear: Number(el.gradYear), office: el.office === "yes" ? "yes" : "no", from: C.cleanText(el.from, 10), to: C.cleanText(el.to, 10), hours: Number(el.hours), join: C.cleanText(el.join, 10), exp: C.cleanText(el.exp, 6), certs: C.cleanText(el.certs, 80) };
  const payNum = x => { if (x === undefined || x === null || String(x).trim() === "") return null; const n = Math.round(Number(String(x ?? "").replace(/[, ₹]/g, ""))); return Number.isFinite(n) && n >= 0 && n <= 5000000 ? n : null; };
  if (payNum(data?.pay?.exp) == null || payNum(data?.pay?.exp) === 0) fail("invalid-argument", "Please enter the monthly pay you expect, in rupees.");
  if (level === "job" && payNum(data?.pay?.last) == null) fail("invalid-argument", "Please enter your last monthly pay in rupees (0 if you have not worked yet).");
  const chk = C.eligibility(role, level, elig);
  if (chk.stop) return { ok: false, notMatch: true, message: chk.stop };

  /* the written part: three stories and one task, with word ranges */
  const say = {}, task = C.TASKS[role], paste = [];
  for (const q of C.STORIES.concat(task ? [{ id: task.id, min: task.min, max: task.max, p: task.p }] : [])) {
    const t = C.cleanText(data?.say?.[q.id], 2400), w = C.words(t);
    if (w < q.min || w > q.max + 20) fail("invalid-argument", `Please write ${q.min} to ${q.max} words for: "${q.p.slice(0, 50)}…" (you wrote ${w}).`);
    say[q.id] = t; if (Array.isArray(data?.pasted) && data.pasted.includes(q.id)) paste.push(q.id);
  }
  const secs = Math.max(0, Math.min(36000, Math.round(Number(data?.secs) || 0))), rush = secs > 0 && secs < 150;

  /* limits: a few applications a day from one network, and one live application per email and role */
  const ip = String(ctx.rawRequest?.ip || ""), day = new Date().toISOString().slice(0, 10), rk = db.doc(`crate/${require("crypto").createHash("sha256").update(ip + day).digest("hex").slice(0, 24)}`);
  const rs = await rk.get(); if ((rs.exists ? rs.get("n") : 0) >= 8) fail("resource-exhausted", "Too many applications from this network today. Please try again tomorrow.");
  await rk.set({ n: FV.increment(1), day }, { merge: true });
  const dup = await db.collection("apps").where("email", "==", email).get();
  const mine = dup.docs.find(d => d.get("role") === role && Date.now() - d.get("created") < 90 * DAY && !["lapsed", "closed", "rejected"].includes(d.get("status")));
  if (mine) { const a = { id: mine.id, ...mine.data() }; await queueMail("resume", a, { link: Mail.link(a.id, a.tok) }); return { ok: true, resent: true }; }

  /* the CV */
  let cv = null;
  if (data?.cv?.b64) {
    const b64 = String(data.cv.b64); if (b64.length > 5.6e6) fail("invalid-argument", "The CV must be smaller than 4 MB.");
    const buf = Buffer.from(b64, "base64"), kind = C.fileKind(buf);
    if (!kind) fail("invalid-argument", "Please upload your CV as a PDF or a Word file.");
    cv = { kind, size: buf.length, name: C.cleanText(data.cv.name, 80) || "cv." + kind, _buf: buf };
  }
  await db.doc("cmeta/seq").set({ n: FV.increment(1) }, { merge: true });
  const refNo = C.refOf((await db.doc("cmeta/seq").get()).get("n") || 1);
  const ref = db.collection("apps").doc(), tok = C.newToken();
  if (cv) { const path = `cv/${ref.id}/cv.${cv.kind}`; try { const bn = await saveBlob(path, cv._buf, { pdf: "application/pdf", docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", doc: "application/msword" }[cv.kind]); cv = { path, bucket: bn, kind: cv.kind, size: cv.size, name: cv.name }; } catch (e) { console.error("CV upload failed", e.message); cv = { failed: true, kind: cv.kind, size: cv.size, name: cv.name }; } }
  const links = { li: C.cleanUrl(data?.links?.li), gh: C.cleanUrl(data?.links?.gh), pf: C.cleanUrl(data?.links?.pf) };
  const a = { name, email, phone, city, role, level, edu: C.cleanText(data?.edu, 120), org: C.cleanText(data?.org, 120), exp: C.cleanText(data?.exp, 40), why: C.cleanText(data?.why, 600), links, mkt: data?.mkt === true, cv, src: C.cleanText(data?.src, 40), pay: { last: payNum(data?.pay?.last), exp: payNum(data?.pay?.exp) }, elig, flags: chk.flags.concat(rush ? ["Finished the form unusually fast"] : [], paste.length ? [`Pasted text in ${paste.join(", ")}`] : []), say, pos: C.positionId(role, level), refNo, secs, consentAt: Date.now(), status: "applied", st: {}, nudges: 0, tok, created: Date.now(), last: Date.now() };
  await ref.set(a);
  const link = Mail.link(ref.id, tok);
  await queueMail("ack", { ...a, id: ref.id }, { link });
  return { ok: true, link, refNo };
});

/* ---------------- CANDIDATE VIEW ---------------- */
const STATUS_TEXT = {
  applied: "Application received. Start with Stage 1.", testing: "In progress. Pick up where you left off.",
  tested: `All stages complete. Our team reviews every application and replies within ${C.SLA_DAYS} days.`,
  shortlisted: "You are shortlisted. Our team will contact you shortly.", interview: "You are invited to an interview. Check your email.",
  offer: "We would like to take this forward with you. Check your email.", hold: "Your application is on hold while we review it against the openings available.",
  rejected: "We will not be moving ahead with this application. Thank you for the effort.", closed: "We will not be taking this application further after the last stage.", lapsed: "This application was closed after a period of no activity. You are welcome to apply again."
};
function view(a) {
  const st = a.st || {}, nxt = C.nextStage(st), open = C.OPEN.includes(a.status);
  return { id: a.id, name: a.name, role: a.role, roleName: C.ROLES[a.role], level: a.level, levelName: C.LEVELS[a.level], status: a.status, text: STATUS_TEXT[a.status] || "", next: open ? nxt : 0,
    stages: C.STAGES.map(s => ({ n: s.n, name: s.name, blurb: s.blurb, mins: s.n === 3 ? (a.level === "job" ? 50 : 40) : s.mins, state: st[s.n]?.done ? "done" : !open ? "locked" : s.n === nxt ? "open" : "locked" })), created: a.created, cvMissing: !a.cv?.path };
}
exports.careersGet = R.https.onCall(async (data) => { const { a } = await who(data?.t); return view(a); });

/* a candidate whose CV did not upload (or who forgot it) adds it from their private link */
exports.careersAttachCv = R.https.onCall(async (data) => {
  const { a } = await who(data?.t);
  const b64 = String(data?.cv?.b64 || ""); if (!b64) fail("invalid-argument", "Please choose your CV file.");
  if (b64.length > 5.6e6) fail("invalid-argument", "The CV must be smaller than 4 MB.");
  const buf = Buffer.from(b64, "base64"), kind = C.fileKind(buf); if (!kind) fail("invalid-argument", "Please upload your CV as a PDF or a Word file.");
  const path = `cv/${a.id}/cv.${kind}`;
  let bn; try { bn = await saveBlob(path, buf, { pdf: "application/pdf", docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", doc: "application/msword" }[kind]); } catch (e) { console.error("CV re-upload failed", e.message); fail("unavailable", "We could not save the file just now. Please try again in a minute, or email it to us."); }
  await db.doc("apps/" + a.id).update({ cv: { path, bucket: bn, kind, size: buf.length, name: C.cleanText(data?.cv?.name, 80) || "cv." + kind }, last: Date.now() });
  return { ok: true };
});

/* ---------------- STAGES ---------------- */
function publicStage(bank, a, n, att) {
  const stage = C.STAGES[n - 1], k = stage.k;
  if (k === "case") { const c = bank.case[a.role][a.level]; return { kind: "case", prompt: c.p, mins: c.mins, minWords: c.minWords, maxWords: c.minWords * 2 }; }
  if (k === "vid") return { kind: "video", prompts: bank.video, mins: stage.mins, maxSecs: 120 };
  const m = C.byId(bank, a.role);
  return { kind: k, questions: att.ids.map(id => C.publicQuestion(m[id], a.id)) };
}
/* A stage is only started if it can be shown in full: the clock must never run on a broken page. */
function stageReady(bank, a, n) {
  const k = C.STAGES[n - 1].k, nm = C.ROLES[a.role] || a.role;
  if (k === "apt" || k === "tech") {
    const pool = k === "apt" ? (bank.apt || []) : ((bank.tech || {})[a.role] || []), want = C.DRAW[k][a.level] || {};
    for (const d of Object.keys(want)) if (pool.filter(x => x.d === d).length < want[d]) return `The ${k === "apt" ? "aptitude" : nm + " knowledge"} questions are not loaded yet.`;
  } else if (k === "case") { if (!bank.case?.[a.role]?.[a.level]?.p) return `The ${nm} work sample is not loaded yet.`; }
  else if (k === "beh") { if (!(bank.sjt || []).length || !(bank.star || []).length) return "The judgement scenarios are not loaded yet."; }
  else if (k === "vid") { if (!(bank.video || []).length) return "The video prompts are not loaded yet."; }
  return "";
}
const NOT_READY = why => `${why} Your timer has NOT started. We have been told, and will fix it quickly. Please try again later today.`;
const stageMins = (a, n, bank) => n === 3 ? bank.case[a.role][a.level].mins : C.STAGES[n - 1].mins;

exports.careersStart = RBIG.https.onCall(guard(async (data) => {
  const { a } = await who(data?.t), n = Number(data?.stage);
  if (!Number.isInteger(n) || n < 1 || n > 5) fail("invalid-argument", "Unknown stage.");
  if (!C.OPEN.includes(a.status)) fail("failed-precondition", STATUS_TEXT[a.status] || "This application is closed.");
  const st = a.st || {}; if (st[n]?.done) fail("failed-precondition", "You have already completed this stage.");
  for (let k = 1; k < n; k++) if (!st[k]?.done) fail("failed-precondition", `Please complete Stage ${k} first.`);
  const bank = await loadBank(), aref = db.doc(`cattempts/${a.id}_${n}`); let s = await aref.get(), healed = false; const now = Date.now();
  const why = stageReady(bank, a, n);
  if (s.exists && !s.get("submitted")) {
    const att = s.data(), untouched = !Object.keys(att.saved || {}).some(k => k !== "_text") && !String(att.saved?._text || "").trim();
    const broken = !(att.ids || []).length && C.STAGES[n - 1].k !== "case" && C.STAGES[n - 1].k !== "vid";
    if (broken || (now > att.endsAt + C.GRACE_MS && untouched && (a.rst?.[n] || 0) < 2)) {
      /* a stage that was opened but never answered (or one that never loaded) starts again with a full clock, up to twice */
      await aref.delete(); if (!broken) await db.doc("apps/" + a.id).update({ rst: { ...(a.rst || {}), [n]: (a.rst?.[n] || 0) + 1 } }); s = { exists: false }; healed = true;
    } else if (now > att.endsAt + C.GRACE_MS) { const r = await finish(a, n, att, att.saved || {}, att.sflags || {}, null, bank, true); return { expired: true, view: r.view }; }
    else return { now, endsAt: att.endsAt, startedAt: att.startedAt, saved: att.saved || {}, ...publicStage(bank, a, n, att) };
  }
  if (why) { console.error("careers: stage not ready", a.id, n, why); fail("failed-precondition", NOT_READY(why)); }
  const ids = C.drawIds(bank, a.id, C.STAGES[n - 1].k, a.role, a.level), mins = stageMins(a, n, bank);
  const att = { appId: a.id, n, ids, startedAt: now, endsAt: now + mins * 60e3, submitted: false, saved: {} };
  const pub = publicStage(bank, a, n, att); if (healed) pub.restarted = true;                       /* build the page first; only then start the clock */
  if (["apt", "tech", "beh"].includes(C.STAGES[n - 1].k) && !(pub.questions || []).length) fail("failed-precondition", NOT_READY("This stage has no questions yet."));
  await aref.set(att);
  await db.doc("apps/" + a.id).update({ status: "testing", last: now });
  return { now, endsAt: att.endsAt, startedAt: now, saved: {}, ...pub };
}));

exports.careersSave = R.https.onCall(guard(async (data) => {
  const { a } = await who(data?.t), n = Number(data?.stage), s = await db.doc(`cattempts/${a.id}_${n}`).get();
  if (!s.exists || s.get("submitted")) return { ok: false };
  const ans = {}, src = data?.answers && typeof data.answers === "object" ? data.answers : {};
  for (const id of Object.keys(src).slice(0, 40)) if (/^[A-Z][A-Za-z0-9]{1,6}$/.test(id)) ans[id] = typeof src[id] === "number" ? src[id] : C.cleanText(src[id], 6000);
  if (n === 3 || n === 5) { const t = String(data?.text || "").slice(0, 8000); ans._text = t; }
  await s.ref.update({ saved: ans, sflags: cleanFlags(data?.flags), savedAt: Date.now() });
  return { ok: true };
}));

/* Marks one stage and moves the application along. */
async function finish(a, n, att, answers, flags, extra, bank, auto) {
  const stage = C.STAGES[n - 1], k = stage.k, m = C.byId(bank, a.role), secs = Math.round((Math.min(Date.now(), att.endsAt + C.GRACE_MS) - att.startedAt) / 1000);
  let score = null, detail = {};
  const items = (att.ids || []).map(id => m[id]).filter(Boolean);
  if (k === "apt" || k === "tech") { const r = C.markMcqSet(items, a.id, answers, true); score = r.score; detail = { right: r.right, n: r.n }; }
  else if (k === "case") {
    const c = bank.case[a.role][a.level], text = String(answers._text || extra?.text || ""), h = C.markWritten(text, c.rubric, c.minWords);
    score = h.score; detail = { text, wc: h.wc, dims: h.dims, h: h.score };
    const g = await ai(a, c, text); if (g) { score = Math.round((0.7 * g.score + 0.3 * h.score) * 10) / 10; detail.ai = g; }
  } else if (k === "beh") {
    const sj = items.filter(x => x.s), stars = items.filter(x => !x.s), a1 = C.markSjt(sj, a.id, answers), a2 = C.markStar(answers, stars);
    score = Math.round((0.7 * a1 + 0.3 * a2) * 10) / 10; detail = { sjt: Math.round(a1), star: Math.round(a2), texts: Object.fromEntries(stars.map(x => [x.id, String(answers[x.id] || "")])) };
  } else if (k === "vid") {
    const text = C.cleanText(extra?.text || answers._text, 3000); let path = "", vsecs = 0, vbucket = "";
    if (extra?.video?.b64) {
      const b64 = String(extra.video.b64); if (b64.length > 7e6) fail("invalid-argument", "The video is too large. Please record a shorter one.");
      const buf = Buffer.from(b64, "base64"), vk = C.videoKind(buf); if (!vk) fail("invalid-argument", "The video could not be read. Please try again or write your answers instead.");
      path = `vid/${a.id}/intro.${vk}`; vbucket = await saveBlob(path, buf, vk === "webm" ? "video/webm" : "video/mp4"); vsecs = Math.min(120, Math.round(Number(extra.video.secs) || 0));
    }
    if (!path && C.words(text) < 60 && !auto) fail("invalid-argument", "Please record your video, or write at least 60 words in the box.");
    detail = { video: path, vbucket, vsecs, text, wc: C.words(text) }; score = null;            /* a person rates the video */
  }
  const now = Date.now(), st = { ...(a.st || {}), [n]: { done: true, score, at: now, secs, flags, auto: !!auto, d: detail } };
  let status = "testing", mailKind = null, mailX = {};
  if (stage.cut && score != null && score < stage.cut) { status = "closed"; mailKind = "knockout"; mailX = { stage: stage.name }; }
  else if (n === 5) { status = "tested"; mailKind = "alldone"; }
  const comp = C.composite(st);
  const upd = { st, comp, status, last: now }; if (status === "tested") upd.completedAt = now;
  const batch = db.batch();
  batch.update(db.doc("apps/" + a.id), upd);
  batch.update(db.doc(`cattempts/${a.id}_${n}`), { submitted: true, answers, result: { score, ...detail, flags }, at: now });
  batch.set(db.doc("cstats/main"), { ["s" + n]: FV.increment(1), ["fail" + n]: FV.increment(status === "closed" ? 1 : 0) }, { merge: true });
  await batch.commit();
  if (mailKind) await queueMail(mailKind, { ...a, id: a.id }, mailX);
  return { view: view({ ...a, st, status }) };
}
exports.careersSubmit = RBIG.https.onCall(guard(async (data) => {
  const { a } = await who(data?.t), n = Number(data?.stage);
  const s = await db.doc(`cattempts/${a.id}_${n}`).get();
  if (!s.exists) fail("failed-precondition", "Start this stage first.");
  const att = s.data(); if (att.submitted) return { view: view(a) };
  const late = Date.now() > att.endsAt + C.GRACE_MS + (n === 5 ? 10 * 60e3 : 0);   /* a recorded video may take a while to upload on a slow line */
  const src = data?.answers && typeof data.answers === "object" ? data.answers : {}, ans = {};
  for (const id of Object.keys(src).slice(0, 40)) if (/^[A-Z][A-Za-z0-9]{1,6}$/.test(id)) ans[id] = typeof src[id] === "number" ? src[id] : C.cleanText(src[id], 6000);
  if (n === 3) ans._text = String(data?.text || "").slice(0, 8000);
  const bank = await loadBank();
  /* after time is up, only what was saved before the clock ran out counts */
  const r = await finish(a, n, att, late ? (att.saved || {}) : ans, cleanFlags(data?.flags), late ? { text: att.saved?._text } : { text: data?.text, video: data?.video }, bank, late);
  return { view: r.view, late };
}));

/* ---------------- ADMIN ---------------- */
const row = a => { const st = a.st || {}, done = Object.keys(st).filter(k => st[k].done).length, over = a.status === "tested" && Date.now() - (a.completedAt || 0) > C.SLA_DAYS * DAY;
  const fl = Object.values(st).reduce((t, x) => t + (x.flags ? (x.flags.blur || 0) + (x.flags.paste || 0) + (x.flags.fs || 0) : 0), 0);
  return { id: a.id, name: a.name, email: a.email, phone: a.phone, role: a.role, level: a.level, status: a.status, created: a.created, last: a.last, comp: a.comp ?? null, done, over, flags: fl, dec: a.dec || "", cv: !!a.cv, fit: a.say ? Insight.analyseApp(a).score : null, ref: a.refNo || "" }; };

exports.careersAdminList = RBIG.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  let q = db.collection("apps"); const f = data || {};
  if (C.ROLES[f.role]) q = q.where("role", "==", f.role); if (C.LEVELS[f.level]) q = q.where("level", "==", f.level);
  const snap = await q.limit(3000).get();
  let rows = snap.docs.map(d => row({ id: d.id, ...d.data() }));
  if (f.status === "overdue") rows = rows.filter(r => r.over); else if (f.status && f.status !== "all") rows = rows.filter(r => r.status === f.status);
  const s = String(f.q || "").toLowerCase().trim(); if (s) rows = rows.filter(r => (r.name + " " + r.email + " " + r.phone).toLowerCase().includes(s));
  rows.sort((x, y) => (y.over - x.over) || ((y.comp ?? -1) - (x.comp ?? -1)) || (y.created - x.created));
  const all = snap.docs.map(d => d.data()), count = (fn) => all.filter(fn).length;
  const stats = { total: all.length, tested: count(x => x.status === "tested"), overdue: count(x => x.status === "tested" && Date.now() - (x.completedAt || 0) > C.SLA_DAYS * DAY), testing: count(x => ["applied", "testing"].includes(x.status)), shortlisted: count(x => ["shortlisted", "interview", "offer"].includes(x.status)) };
  return { rows: rows.slice(0, 500), shown: Math.min(rows.length, 500), matched: rows.length, stats, ins: Insight.insights(snap.docs.map(d => ({ id: d.id, ...d.data() }))) };
});

exports.careersAdminGet = RBIG.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const id = String(data?.id || ""), s = await db.doc("apps/" + id).get(); if (!s.exists) fail("not-found", "No such application.");
  const a = { id, ...s.data() }, out = strip(a), at = await db.collection("cattempts").where("appId", "==", id).get();
  out.attempts = {}; at.docs.forEach(d => { const x = d.data(); if (x.submitted) out.attempts[x.n] = { result: x.result || {}, secs: Math.round((x.at - x.startedAt) / 1000) }; });
  out.hasCv = !!a.cv?.path; out.cvFailed = !!a.cv?.failed; out.hasVideo = !!a.st?.[5]?.d?.video;
  out.link = Mail.link(id, a.tok); out.comp = a.comp ?? null; out.an = Insight.analyseApp(a); out.qs = Object.fromEntries(C.STORIES.concat(C.TASKS[a.role] ? [C.TASKS[a.role]] : []).map(q => [q.id, q.p]));
  return out;
});

/* Files are streamed through the backend, so no signed links or extra permissions are needed. */
exports.careersAdminFile = RBIG.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const id = String(data?.id || ""), s = await db.doc("apps/" + id).get(); if (!s.exists) fail("not-found", "No such application.");
  const p = data?.which === "video" ? s.get("st")?.[5]?.d?.video : s.get("cv")?.path; if (!p) fail("not-found", "Nothing was uploaded.");
  const bn = data?.which === "video" ? s.get("st")?.[5]?.d?.vbucket : s.get("cv")?.bucket; const buf = await readBlob(p, bn), ext = p.split(".").pop();
  return { b64: buf.toString("base64"), type: { pdf: "application/pdf", docx: "application/vnd.openxmlformats-officedocument.wordprocessingml.document", doc: "application/msword", webm: "video/webm", mp4: "video/mp4" }[ext] || "application/octet-stream", name: ext === "webm" || ext === "mp4" ? "intro." + ext : "cv." + ext };
});

const DEC_MAIL = { shortlisted: "shortlisted", interview: "interview", offer: "offer", hold: "hold", rejected: "rejected" };
exports.careersAdminSet = R.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const ids = (Array.isArray(data?.ids) ? data.ids : [data?.id]).map(String).slice(0, 200), dec = String(data?.decision || ""), note = C.cleanText(data?.note, 800), sendMail = data?.mail !== false;
  if (dec && !C.DECISIONS.includes(dec) && dec !== "reopen") fail("invalid-argument", "Unknown decision.");
  const rating = data?.rating == null ? null : Math.max(1, Math.min(5, Math.round(Number(data.rating))));
  let n = 0;
  for (const id of ids) {
    const ref = db.doc("apps/" + id), s = await ref.get(); if (!s.exists) continue;
    const a = { id, ...s.data() }, upd = { last: Date.now() };
    if (note && ids.length === 1) upd.notes = FV.arrayUnion({ t: Date.now(), by: ctx.auth.token.email || "", n: note });
    if (rating != null && a.st?.[5]?.done) { const st = { ...a.st }; st[5] = { ...st[5], score: rating * 20, rated: rating }; upd.st = st; upd.comp = C.composite(st); }
    if (dec === "reopen") { upd.status = "testing"; upd.nudges = 0; const st = { ...(a.st || {}) }; const n2 = Number(data?.stage); if (n2 >= 1 && n2 <= 5) { delete st[n2]; upd.st = st; upd.comp = C.composite(st); await db.doc(`cattempts/${id}_${n2}`).delete().catch(() => {}); } }
    else if (dec) { upd.status = dec; upd.dec = dec; upd.decidedAt = Date.now(); }
    await ref.update(upd); n++;
    if (dec && dec !== "reopen" && sendMail && DEC_MAIL[dec]) await queueMail(DEC_MAIL[dec], a, { note });
  }
  return { updated: n };
});

exports.careersAdminExport = RBIG.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const snap = await db.collection("apps").limit(5000).get(), q = s => `"${String(s ?? "").replace(/"/g, '""')}"`;
  const head = ["Name", "Email", "Phone", "City", "Role", "Level", "Status", "Decision", "Composite", "Aptitude", "Role knowledge", "Work sample", "Behaviour", "Video", "Applied", "CV", "LinkedIn", "GitHub", "Portfolio", "Academy updates OK", "Source", "Reference", "Position", "Flags", "Graduation year", "Last pay per month", "Expected pay per month"];
  const lines = [head.map(q).join(",")];
  snap.docs.forEach(d => { const a = d.data(), s = a.st || {}, g = n => s[n]?.score ?? ""; lines.push([a.name, a.email, a.phone, a.city, C.ROLES[a.role], C.LEVELS[a.level], a.status, a.dec || "", a.comp ?? "", g(1), g(2), g(3), g(4), g(5), new Date(a.created).toISOString().slice(0, 10), a.cv ? "yes" : "no", a.links?.li || "", a.links?.gh || "", a.links?.pf || "", a.mkt ? "yes" : "no", a.src || "", a.refNo || "", a.pos || "", (a.flags || []).join("; "), a.elig?.gradYear || "", a.pay?.last ?? "", a.pay?.exp ?? ""].map(q).join(",")); });
  return { csv: lines.join("\n"), rows: snap.size };
});

exports.careersPutBank = RBIG.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const b = data?.bank, why = bankOk(b); if (why) fail("invalid-argument", why);
  if (JSON.stringify(b).length > 900000) fail("invalid-argument", "File is too large.");
  try { await db.doc("cbank/main").set({ json: JSON.stringify(b), v: 2, updated: Date.now() }); } catch (e) { console.error("careersPutBank", e); fail("internal", "Could not save the question bank: " + String(e.message || e).slice(0, 200)); }
  bankCache = null;
  return { apt: b.apt.length, tech: Object.fromEntries(Object.keys(b.tech).map(k => [k, b.tech[k].length])), sjt: b.sjt.length };
});
/* which open positions can run all five stages with the stored bank? */
function coverage(bank) {
  const out = [];
  for (const r of Object.keys(C.OPEN_POSITIONS)) for (const l of C.OPEN_POSITIONS[r]) {
    const problems = bank ? [1, 2, 3, 4, 5].map(n => stageReady(bank, { role: r, level: l }, n)).filter(Boolean) : ["No question bank uploaded."];
    out.push({ role: r, name: C.ROLES[r], level: l, ready: !problems.length, problems });
  }
  return out;
}
exports.careersBankStatus = R.https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const s = await db.doc("cbank/main").get(), m = await db.collection("mail").orderBy("created", "desc").limit(30).get();
  return { ready: s.exists, coverage: coverage(s.exists ? bankFrom(s) : null), updated: s.exists ? s.get("updated") : 0, ai: !!process.env.ANTHROPIC_API_KEY, mail: m.docs.map(d => ({ id: d.id, to: (d.get("to") || [])[0], kind: d.get("kind"), at: d.get("created"), state: d.get("delivery")?.state || "queued" })) };
});

/* Candidates hurt by a stage that failed to load: the clock ran out with nothing answered and the stage was scored as zero.
   Run without apply to see who; with apply to reopen them from that stage with a full clock and tell them. */
exports.careersAdminRepair = RBIG.https.onCall(guard(async (data, ctx) => {
  needAdmin(ctx);
  const apply = data?.apply === true, sendMail = data?.mail !== false, now = Date.now(), hits = [];
  const snap = await db.collection("apps").limit(3000).get();
  for (const d of snap.docs) {
    const a = { id: d.id, ...d.data() }, st = a.st || {};
    for (const n of [1, 2, 3, 4, 5]) {
      const x = st[n]; if (!x?.done || !x.auto) continue;
      const t = await db.doc(`cattempts/${a.id}_${n}`).get(), ans = t.exists ? (t.get("answers") || {}) : {};
      if (!Object.keys(ans).some(k => k !== "_text") && !String(ans._text || "").trim()) { hits.push({ id: a.id, name: a.name, email: a.email, role: C.ROLES[a.role] || a.role, stage: n, stageName: C.STAGES[n - 1].name, status: a.status }); break; }
    }
  }
  let fixed = 0;
  if (apply) for (const h of hits) {
    const ref = db.doc("apps/" + h.id), a = { id: h.id, ...(await ref.get()).data() }, st = { ...(a.st || {}) };
    for (let k = h.stage; k <= 5; k++) { delete st[k]; await db.doc(`cattempts/${h.id}_${k}`).delete().catch(() => {}); }
    await ref.update({ st, comp: C.composite(st), status: "testing", nudges: 0, last: now, repaired: FV.increment(1) }); fixed++;
    if (sendMail) await queueMail("reset", a, { stage: C.STAGES[h.stage - 1].name, link: Mail.link(a.id, a.tok) });
  }
  /* attempts that were opened with no questions can never be completed */
  let cleaned = 0;
  if (apply) { const open = await db.collection("cattempts").where("submitted", "==", false).limit(2000).get(); for (const d of open.docs) { const x = d.data(), k = C.STAGES[(x.n || 1) - 1].k; if (["apt", "tech", "beh"].includes(k) && !(x.ids || []).length) { await d.ref.delete(); cleaned++; } } }
  return { found: hits.length, hits: hits.slice(0, 300), fixed, cleaned };
}));

/* a quick look at what can go wrong behind the scenes */
exports.careersHealth = RBIG.https.onCall(guard(async (data, ctx) => {
  needAdmin(ctx);
  const storage = [];
  for (const n of [null, "ucwacademy.firebasestorage.app", "ucwacademy.appspot.com"]) {
    try { const b = n ? admin.storage().bucket(n) : bucket(), f = b.file("health/ping.txt"); await f.save("ok", { resumable: false }); await f.delete().catch(() => {}); storage.push({ bucket: n || b.name, ok: true }); }
    catch (e) { storage.push({ bucket: n || "default", ok: false, error: String(e.message || e).slice(0, 160) }); }
  }
  const s = await db.doc("cbank/main").get();
  return { storage, storageOk: storage.some(x => x.ok), coverage: coverage(s.exists ? bankFrom(s) : null), at: Date.now() };
}));

/* ---------------- DAILY: reminders and the "nobody goes unanswered" digest ---------------- */
exports.careersDaily = functions.region("asia-south1").runWith({ timeoutSeconds: 300, memory: "512MB" }).https.onCall(async (data, ctx) => {
  needAdmin(ctx);
  const now = Date.now(); let n1 = 0, n2 = 0, lp = 0;
  const open = await db.collection("apps").where("status", "in", C.OPEN).limit(2000).get();
  for (const d of open.docs) {
    const a = { id: d.id, ...d.data() }, idle = now - (a.last || a.created), link = Mail.link(a.id, a.tok), nx = C.nextStage(a.st || {}), stg = C.STAGES[nx - 1];
    try {
      if (idle >= 15 * DAY && (a.nudges || 0) >= 2) { await d.ref.update({ status: "lapsed", last: now }); await queueMail("lapsed", a); lp++; }
      else if (idle >= 8 * DAY && (a.nudges || 0) < 2) { await d.ref.update({ nudges: 2 }); await queueMail("nudge2", a, { link }); n2++; }
      else if (idle >= 3 * DAY && (a.nudges || 0) < 1 && stg) { await d.ref.update({ nudges: 1 }); await queueMail("nudge1", a, { link, stage: stg.name, mins: stg.mins }); n1++; }
    } catch (e) { console.error("nudge failed", a.id, e.message); }
  }
  const done = await db.collection("apps").where("status", "==", "tested").limit(2000).get();
  const late = done.docs.filter(d => now - (d.get("completedAt") || 0) > C.SLA_DAYS * DAY);
  if (late.length && ADMIN_EMAILS[0]) await queueMail("digest", { name: "Admin", email: ADMIN_EMAILS[0], role: "er", level: "job" }, { to: ADMIN_EMAILS[0], over: late.length, list: late.slice(0, 15).map(d => `- ${d.get("name")} (${C.ROLES[d.get("role")]}, ${C.LEVELS[d.get("level")]})`).join("\n") });
  console.log("careersDaily", { n1, n2, lapsed: lp, overdue: late.length });
  return { reminders: n1 + n2, lapsed: lp, overdue: late.length };
});
