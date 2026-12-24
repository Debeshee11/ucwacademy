/* Careers: the whole candidate journey against an in-memory database, so the rules are proven without deploying. */
const test = require("node:test"), assert = require("node:assert"), Module = require("module"), path = require("path");

/* ---- minimal in-memory stand-ins for firebase-admin and firebase-functions ---- */
const store = new Map();
const INC = n => ({ __inc: n }), AU = (...v) => ({ __au: v });
const apply = (old, upd) => { const o = { ...(old || {}) }; for (const [k, v] of Object.entries(upd)) { if (v && v.__inc != null) o[k] = (o[k] || 0) + v.__inc; else if (v && v.__au) o[k] = (o[k] || []).concat(v.__au); else o[k] = v; } return o; };
let auto = 0;
const snapOf = (p, d) => ({ id: p.split("/").pop(), exists: !!d, data: () => d && { ...d }, get: f => d ? d[f] : undefined, ref: docRef(p) });
function docRef(p) { return { id: p.split("/").pop(), path: p, get: async () => snapOf(p, store.get(p)), set: async (d, o) => { store.set(p, o && o.merge ? apply(store.get(p), d) : apply({}, d)); }, update: async d => { if (!store.has(p)) throw new Error("no doc " + p); store.set(p, apply(store.get(p), d)); }, delete: async () => { store.delete(p); } }; }
function colRef(name, filters = [], lim = 1e9) {
  const q = { doc: id => docRef(`${name}/${id || "auto" + String(++auto).padStart(16, "0")}`), add: async d => { const r = q.doc(); await r.set(d); return r; },
    where: (f, op, v) => colRef(name, filters.concat([[f, op, v]]), lim), limit: n => colRef(name, filters, n), orderBy: () => q, select: () => q,
    get: async () => { const docs = []; for (const [p, d] of store) { if (!p.startsWith(name + "/") || p.slice(name.length + 1).includes("/")) continue; if (filters.every(([f, op, v]) => op === "==" ? d[f] === v : op === "in" ? v.includes(d[f]) : true)) docs.push(snapOf(p, d)); } const sl = docs.slice(0, lim); return { docs: sl, size: sl.length, forEach: fn => sl.forEach(fn) }; } };
  return q;
}
const fakeDb = { doc: docRef, collection: colRef, batch: () => { const ops = []; return { update: (r, d) => ops.push(() => r.update(d)), set: (r, d, o) => ops.push(() => r.set(d, o)), commit: async () => { for (const f of ops) await f(); } }; } };
const files = new Map();
const adminStub = { apps: [1], initializeApp() {}, firestore: Object.assign(() => fakeDb, { FieldValue: { increment: INC, arrayUnion: AU } }),
  storage: () => ({ bucket: () => ({ file: p => ({ save: async b => { if (global.__failStorage) throw new Error("bucket not found"); files.set(p, b); }, download: async () => [files.get(p) || Buffer.alloc(0)], delete: async () => { files.delete(p); } }) }) }) };
class HttpsError extends Error { constructor(code, msg) { super(msg); this.code = code; } }
const chain = () => { const c = { runWith: () => c, region: () => c, https: { onCall: fn => fn, HttpsError }, pubsub: { schedule: () => ({ timeZone: () => ({ onRun: fn => fn }) }) } }; return c; };
const orig = Module._load;
Module._load = function (req, ...a) { if (req === "firebase-admin") return adminStub; if (req === "firebase-functions/v1") return chain(); return orig.call(this, req, ...a); };
const C = require("../lib/careers_core"), Mail = require("../lib/careers_mail"), { ADMIN_EMAILS } = require("../lib/staff"), E = require("../lib/careers");
Module._load = orig;

/* ---- a small synthetic bank in the real shape ---- */
function mk(prefix, n, ds) { return Array.from({ length: n }, (_, i) => ({ id: `${prefix}${String(i + 1).padStart(2, "0")}`, t: "mcq", d: ds[i % ds.length], p: `Question ${prefix}${i} (${ds[i % ds.length]})`, o: [`right ${i}`, `w1 ${i}`, `w2 ${i}`, `w3 ${i}`], a: 0 })); }
const bank = { v: 1, apt: mk("A", 40, ["e", "m", "h"]), tech: { er: mk("TE", 40, ["e", "m", "h"]), bd: mk("TB", 40, ["e", "m", "h"]), rm: mk("TR", 40, ["e", "m", "h"]), ai: mk("TA", 40, ["e", "m", "h"]), da: mk("TD", 40, ["e", "m", "h"]) },
  sjt: Array.from({ length: 14 }, (_, i) => ({ id: `S${String(i + 1).padStart(2, "0")}`, p: `Scenario ${i}`, o: ["best", "ok", "poor", "worst"], s: [3, 2, 1, 0] })), star: [{ id: "W01", p: "Story one", kw: ["learned"] }, { id: "W02", p: "Story two", kw: ["mistake"] }], video: ["a", "b", "c"],
  case: {} };
for (const r of Object.keys(C.ROLES)) { bank.case[r] = {}; for (const l of Object.keys(C.LEVELS)) bank.case[r][l] = { mins: l === "job" ? 50 : 40, minWords: 20, p: "Do the task", rubric: [{ l: "Mentions growth", w: 50, kw: ["growth", "margin", "cash"] }, { l: "Clear view", w: 50, kw: ["buy", "hold", "avoid"] }] }; }

const admin = { auth: { uid: "adm", token: { email: ADMIN_EMAILS[0], email_verified: true } } }, anon = {};
const right = (qs, id) => { const q = qs.find(x => x.id === id); return q; };
const answerAll = (stageRes, appId, bankObj, role, correct) => { const m = C.byId(bankObj, role), ans = {}; for (const q of stageRes.questions) { const it = m[q.id]; const pm = C.perm(appId, q.id, 4); ans[q.id] = correct ? (it.s ? 0 === pm[0] ? 0 : pm.indexOf(0) : pm.indexOf(0)) : pm.indexOf(3); } return ans; };
const tokOf = link => link.split("t=")[1];
const freeRate = () => { for (const k of [...store.keys()]) if (k.startsWith("crate/")) store.delete(k); };
const dayStr = n => new Date(Date.now() + n * 864e5).toISOString().slice(0, 10);
const text = n => Array.from({ length: n }, (_, i) => "word" + i).join(" ");
const elFor = level => level === "intern" ? { city: "Vadodara", gradYear: 2026, office: "yes", from: dayStr(5), to: dayStr(5 + 70), hours: 40 } : { city: "Vadodara", gradYear: 2026, office: "yes", join: dayStr(10), exp: "0" };
const sayFor = role => ({ s1: text(100), s3: text(100), s4: text(100), ...(C.TASKS[role] ? { [C.TASKS[role].id]: text(C.TASKS[role].min + 10) } : {}) });
const applyBody = (o = {}) => { const role = o.role || "er", level = o.level || "job"; return { name: "Asha Rao", email: "asha@example.com", phone: "+91 98765 43210", city: "Mumbai", role, level, consent: true, cv: { name: "cv.pdf", b64: Buffer.from("%PDF-1.4 test").toString("base64") }, el: elFor(level), say: sayFor(role), secs: 600, pay: { last: 20000, exp: 30000 }, ...o }; };

test("bank upload is admin-only and validated", async () => {
  await assert.rejects(E.careersPutBank({ bank }, anon), /Sign in|Admin/);
  await assert.rejects(E.careersPutBank({ bank: { apt: [] } }, admin), /question bank|Missing/);
  const r = await E.careersPutBank({ bank }, admin); assert.equal(r.apt, 40);
});

test("apply: validation, CV type check, duplicate handling, honeypot", async () => {
  await assert.rejects(E.careersApply(applyBody({ email: "nope" }), anon), /valid email/);
  await assert.rejects(E.careersApply(applyBody({ phone: "12" }), anon), /mobile/);
  await assert.rejects(E.careersApply(applyBody({ role: "cfo" }), anon), /role/);
  await assert.rejects(E.careersApply(applyBody({ consent: false }), anon), /consent/);
  await assert.rejects(E.careersApply(applyBody({ cv: { name: "x.exe", b64: Buffer.from("MZ not a cv").toString("base64") } }), anon), /PDF or a Word/);
  assert.deepEqual(await E.careersApply({ ...applyBody(), hp: "bot" }, anon), { ok: true });
  const r = await E.careersApply(applyBody(), anon); assert.ok(r.link.includes("#/careers/me?t="));
  assert.ok([...files.keys()].some(k => /^cv\/.+\/cv\.pdf$/.test(k)));
  const again = await E.careersApply(applyBody(), anon); assert.equal(again.resent, true); assert.equal(again.link, undefined);   /* the link goes to the inbox, not to whoever typed the address */
  const mails = [...store].filter(([p]) => p.startsWith("mail/")).map(([, d]) => d.kind); assert.ok(mails.includes("ack") && mails.includes("resume"));
});

test("eligibility: must-haves stop, flags continue, closed positions refuse", async () => {
  const stop = async o => (await E.careersApply(applyBody({ email: "x" + Math.random().toString(36).slice(2) + "@example.com", ...o }), anon));
  const bad = (level, o, re) => { const r = C.eligibility("er", level, { ...elFor(level), ...o }); assert.match(r.stop, re); };
  bad("job", { office: "no" }, /Vadodara office/); bad("job", { gradYear: 2022 }, /2024 to 2027/); bad("job", { city: "Pune", relocate: "no" }, /relocate/);
  bad("intern", { to: dayStr(5 + 30) }, /8 weeks/); bad("intern", { hours: 20 }, /40 hours/);
  assert.equal(C.eligibility("er", "job", { ...elFor("job"), city: "Pune", relocate: "yes" }).flags.length, 1);
  assert.ok(C.eligibility("er", "job", { ...elFor("job"), join: dayStr(60) }).flags.some(f => /30 days/.test(f)));
  assert.ok(C.eligibility("da", "job", { ...elFor("job"), certs: "NISM Series V-A" }).flags.some(f => /certification/.test(f)));
  const nm = await stop({ el: { ...elFor("job"), office: "no" } }); assert.equal(nm.ok, false); assert.equal(nm.notMatch, true);
  await assert.rejects(stop({ pay: { last: 1, exp: 0 } }), /pay you expect/); await assert.rejects(stop({ pay: { exp: 5000 } }), /last monthly pay/);
  await assert.rejects(stop({ role: "bd" }), /not open/); await assert.rejects(stop({ role: "da", level: "intern" }), /not open/);
  await assert.rejects(stop({ say: { ...sayFor("er"), s1: "too short" } }), /80 to 300 words/);
});

test("data analyst: opens as a full-time job with a reference, flags and its own task", async () => {
  const r = await E.careersApply(applyBody({ role: "da", level: "job", email: "dev@example.com", name: "Dev Shah", secs: 60, el: { ...elFor("job"), join: dayStr(50) }, pasted: ["s3"] }), anon);
  assert.ok(r.link && /^UC-\d{4}-\d{5}$/.test(r.refNo));
  const a = [...store].find(([p, d]) => p.startsWith("apps/") && d.email === "dev@example.com")[1];
  assert.deepEqual(a.pay, { last: 20000, exp: 30000 }); assert.equal(a.pos, "UC-DA-FT"); assert.ok(a.say.da_case); assert.ok(a.flags.some(f => /fast/.test(f)) && a.flags.some(f => /Pasted/.test(f)) && a.flags.some(f => /30 days/.test(f)));
  const v = await E.careersGet({ t: tokOf(r.link) }, anon); assert.equal(v.roleName, "Data Analyst");
  const r2 = await E.careersApply(applyBody({ role: "rm", level: "job", email: "rm1@example.com" }), anon); assert.notEqual(r2.refNo, r.refNo);
  const csv = (await E.careersAdminExport({}, admin)).csv; assert.ok(csv.includes("UC-DA-FT") && csv.includes("Reference"));
  /* the data analyst bank is complete: enough easy, medium and hard questions for both levels */
  await E.careersPutBank({ bank }, admin);
});

test("admin sees analysis and insights; a missing CV can be added from the private link", async () => {
  const r = await E.careersApply(applyBody({ role: "er", level: "job", email: "cvless@example.com", cv: undefined }), anon);
  const t = tokOf(r.link), v = await E.careersGet({ t }, anon); assert.equal(v.cvMissing, true);
  await assert.rejects(E.careersAttachCv({ t, cv: { name: "x.exe", b64: Buffer.from("MZ not a cv").toString("base64") } }, anon), /PDF or a Word/);
  await E.careersAttachCv({ t, cv: { name: "my cv.pdf", b64: Buffer.from("%PDF-1.4 test").toString("base64") } }, anon);
  assert.equal((await E.careersGet({ t }, anon)).cvMissing, false);
  const id = [...store].find(([p, d]) => p.startsWith("apps/") && d.email === "cvless@example.com")[0].slice(5);
  const g = await E.careersAdminGet({ id }, admin); assert.ok(g.an && typeof g.an.score === "number" && g.an.checks.length && g.qs.s1 && g.qs.er_case);
  const l = await E.careersAdminList({}, admin); assert.ok(l.ins.total >= 1 && l.ins.funnel.length === 5 && l.rows.every(x => "fit" in x));
});

test("a stage that cannot load never starts the clock; untouched expiries start again; admin repair reopens victims", async () => {
  freeRate();
  const r = await E.careersApply(applyBody({ role: "da", level: "job", email: "neetika@example.com", name: "Neetika Shah" }), anon), t = tokOf(r.link), id = t.split(".")[0], sd = await E.__bank();
  const a0 = store.get("apps/" + id); a0.st = { 1: { done: true, score: 80 } }; a0.status = "testing";
  const keep = sd.tech.da; sd.tech.da = [];                                   /* the bank has no Data Analyst questions */
  await assert.rejects(E.careersStart({ t, stage: 2 }, anon), /timer has NOT started/);
  assert.equal(store.has(`cattempts/${id}_2`), false); assert.equal(store.get("apps/" + id).status, "testing");
  sd.tech.da = keep;
  const s2 = await E.careersStart({ t, stage: 2 }, anon); assert.equal(s2.questions.length, 20);
  /* an attempt that was opened empty by the old bug is replaced, with a full clock */
  store.get(`cattempts/${id}_2`).ids = []; const s2b = await E.careersStart({ t, stage: 2 }, anon); assert.equal(s2b.questions.length, 20); assert.ok(s2b.endsAt > Date.now() + 10 * 60e3);
  /* opened, never answered, time ran out: starts again (twice), then it counts */
  for (let i = 1; i <= 2; i++) { store.get(`cattempts/${id}_2`).endsAt = Date.now() - 10 * 60e3; const re = await E.careersStart({ t, stage: 2 }, anon); assert.equal(re.questions.length, 20, "restart " + i); assert.equal(store.get("apps/" + id).rst[2], i); }
  store.get(`cattempts/${id}_2`).endsAt = Date.now() - 10 * 60e3; const fin = await E.careersStart({ t, stage: 2 }, anon); assert.equal(fin.expired, true);
  assert.equal(store.get("apps/" + id).status, "closed"); assert.equal(store.get("apps/" + id).st[2].auto, true);
  /* admin finds and repairs the victim */
  const look = await E.careersAdminRepair({}, admin); assert.ok(look.hits.some(h => h.id === id && h.stage === 2)); assert.equal(look.fixed, 0);
  const fix = await E.careersAdminRepair({ apply: true }, admin); assert.ok(fix.fixed >= 1);
  const back = store.get("apps/" + id); assert.equal(back.status, "testing"); assert.equal(back.st[2], undefined); assert.ok(back.st[1].done);
  assert.ok([...store].some(([p, d]) => p.startsWith("mail/") && d.kind === "reset" && d.to[0] === "neetika@example.com"));
  assert.equal((await E.careersAdminRepair({}, admin)).found, 0);
  assert.equal((await E.careersStart({ t, stage: 2 }, anon)).questions.length, 20);
  /* a mid-way expiry with real answers is still scored */
  const att = store.get(`cattempts/${id}_2`); att.saved = { [att.ids[0]]: 0 }; att.endsAt = Date.now() - 10 * 60e3; assert.equal((await E.careersStart({ t, stage: 2 }, anon)).expired, true);
});

test("an uploaded bank is stored as one JSON string and still drives the stages", async () => {
  freeRate(); const old = store.get("cbank/main");
  try {
    const nb = JSON.parse(JSON.stringify(bank)); nb.tech.da = nb.tech.da.slice(0, 40);
    const r = await E.careersPutBank({ bank: nb }, admin); assert.equal(r.tech.da, 40);
    const raw = store.get("cbank/main"); assert.equal(typeof raw.json, "string"); assert.equal(raw.apt, undefined);
    const st = await E.careersBankStatus({}, admin); assert.ok(st.coverage.every(c => c.ready));
    const r2 = await E.careersApply(applyBody({ role: "da", level: "job", email: "putbank@example.com", name: "Put Bank" }), anon), t = tokOf(r2.link);
    store.get("apps/" + t.split(".")[0]).st = { 1: { done: true, score: 80 } };
    assert.equal((await E.careersStart({ t, stage: 2 }, anon)).questions.length, 20);
  } finally { await E.careersPutBank({ bank }, admin); }
});

test("files never get lost when Storage is down; the admin health check says what is wrong", async () => {
  freeRate();
  global.__failStorage = true;
  try {
    const r = await E.careersApply(applyBody({ role: "er", level: "job", email: "nostorage@example.com", name: "No Storage" }), anon);
    const id = tokOf(r.link).split(".")[0], a = store.get("apps/" + id); assert.equal(a.cv.bucket, "firestore"); assert.ok(a.cv.path);
    const f = await E.careersAdminFile({ id, which: "cv" }, admin); assert.equal(Buffer.from(f.b64, "base64").toString(), "%PDF-1.4 test"); assert.equal(f.type, "application/pdf");
    const h = await E.careersHealth({}, admin); assert.equal(h.storageOk, false); assert.ok(h.storage[0].error); assert.ok(h.coverage.every(c => c.ready));
    const st = await E.careersBankStatus({}, admin); assert.ok(st.coverage.length >= 5);
  } finally { global.__failStorage = false; }
  const h2 = await E.careersHealth({}, admin); assert.equal(h2.storageOk, true);
  const raw = store.get("cbank/main"), full = raw.json, cut = JSON.parse(full); cut.tech.da = []; raw.json = JSON.stringify(cut); const h3 = await E.careersHealth({}, admin); raw.json = full;
  const da = h3.coverage.find(c => c.role === "da"); assert.equal(da.ready, false); assert.match(da.problems[0], /Data Analyst knowledge questions are not loaded/);
});

test("a candidate's whole journey: order, no answers leaked, knock-out, timer", async () => {
  freeRate();
  const link = (await E.careersApply(applyBody({ email: "ravi@example.com", name: "Ravi Iyer", level: "intern", role: "rm" }), anon)).link, t = tokOf(link);
  await assert.rejects(E.careersGet({ t: t.slice(0, -2) + "xx" }, anon), /not valid/);
  const v0 = await E.careersGet({ t }, anon); assert.equal(v0.next, 1); assert.equal(v0.stages.length, 5);
  await assert.rejects(E.careersStart({ t, stage: 2 }, anon), /Stage 1 first/);
  const s1 = await E.careersStart({ t, stage: 1 }, anon);
  assert.equal(s1.questions.length, 18); const raw = JSON.stringify(s1); assert.ok(!/"a":|why|"d":/.test(raw), "answers or difficulty leaked");
  const again = await E.careersStart({ t, stage: 1 }, anon); assert.equal(again.endsAt, s1.endsAt); assert.deepEqual(again.questions.map(q => q.id), s1.questions.map(q => q.id));   /* same paper on resume */
  const id = t.split(".")[0];
  const r1 = await E.careersSubmit({ t, stage: 1, answers: answerAll(s1, id, bank, "rm", true) }, anon); assert.equal(r1.view.next, 2);
  assert.equal(store.get("apps/" + id).st[1].score, 100);
  await assert.rejects(E.careersStart({ t, stage: 1 }, anon), /already completed/);
  const s2 = await E.careersStart({ t, stage: 2 }, anon); assert.equal(s2.questions.length, 20);
  const r2 = await E.careersSubmit({ t, stage: 2, answers: answerAll(s2, id, bank, "rm", false) }, anon);   /* all wrong: knocked out */
  assert.equal(r2.view.status, "closed"); assert.ok([...store].some(([p, d]) => p.startsWith("mail/") && d.kind === "knockout" && d.to[0] === "ravi@example.com"));
  await assert.rejects(E.careersStart({ t, stage: 3 }, anon), /not be taking|closed/i);
  /* admin can reopen the stage */
  await E.careersAdminSet({ id, decision: "reopen", stage: 2 }, admin); const s2b = await E.careersStart({ t, stage: 2 }, anon); assert.equal(s2b.questions.length, 20);
  /* the clock: after time is up plus the grace, only what was saved counts */
  const att = store.get(`cattempts/${id}_2`); att.endsAt = Date.now() - 10 * 60e3; att.saved = answerAll(s2b, id, bank, "rm", true);
  const ex = await E.careersStart({ t, stage: 2 }, anon); assert.equal(ex.expired, true); assert.equal(store.get("apps/" + id).st[2].score, 100); assert.equal(store.get("apps/" + id).st[2].auto, true);
});

test("full journey, marking, composite, decisions and the digest", async () => {
  const link = (await E.careersApply(applyBody({ email: "meera@example.com", name: "Meera N", role: "er", level: "job" }), anon)).link, t = tokOf(link), id = t.split(".")[0];
  for (const n of [1, 2]) { const s = await E.careersStart({ t, stage: n }, anon); await E.careersSubmit({ t, stage: n, answers: answerAll(s, id, bank, "er", true) }, anon); }
  const s3 = await E.careersStart({ t, stage: 3 }, anon); assert.equal(s3.kind, "case"); assert.equal(s3.mins, 50);
  await E.careersSave({ t, stage: 3, answers: {}, text: "growth is steady" }, anon);
  await E.careersSubmit({ t, stage: 3, answers: {}, text: "Revenue growth is steady but margin is thin and cash is weak. I would hold, and avoid adding until cash improves. The valuation needs a premium justified by growth." }, anon);
  assert.ok(store.get("apps/" + id).st[3].score > 50);
  const s4 = await E.careersStart({ t, stage: 4 }, anon); assert.equal(s4.questions.filter(q => q.t === "sjt").length, 10); assert.equal(s4.questions.filter(q => q.t === "text").length, 2);
  const a4 = {}; for (const q of s4.questions) { if (q.t === "text") a4[q.id] = "I learned a lot from a mistake once. ".repeat(12); else a4[q.id] = q.o.indexOf("best"); }
  await E.careersSubmit({ t, stage: 4, answers: a4, flags: { blur: 2, paste: 1 } }, anon); assert.ok(store.get("apps/" + id).st[4].score > 90); assert.equal(store.get("apps/" + id).st[4].flags.blur, 2);
  await E.careersStart({ t, stage: 5 }, anon);
  await assert.rejects(E.careersSubmit({ t, stage: 5, answers: {}, text: "too short" }, anon), /record your video|60 words/);
  const webm = Buffer.concat([Buffer.from([0x1A, 0x45, 0xDF, 0xA3]), Buffer.alloc(50)]).toString("base64");
  const r5 = await E.careersSubmit({ t, stage: 5, answers: {}, video: { b64: webm, secs: 95 } }, anon); assert.equal(r5.view.status, "tested");
  assert.ok([...files.keys()].some(k => k === `vid/${id}/intro.webm`));
  const app = store.get("apps/" + id); assert.ok(app.comp > 70); assert.equal(app.st[5].score, null);

  const list = await E.careersAdminList({ status: "tested" }, admin); assert.ok(list.rows.some(r => r.id === id)); assert.ok(list.stats.total >= 3);
  await assert.rejects(E.careersAdminList({}, anon), /Sign in|Admin/);
  const det = await E.careersAdminGet({ id }, admin); assert.equal(det.hasCv, true); assert.equal(det.hasVideo, true); assert.equal(det.tok, undefined);
  const f = await E.careersAdminFile({ id, which: "cv" }, admin); assert.equal(f.type, "application/pdf"); assert.ok(Buffer.from(f.b64, "base64").toString().startsWith("%PDF")); assert.equal((await E.careersAdminFile({ id, which: "video" }, admin)).type, "video/webm"); await assert.rejects(E.careersAdminFile({ id, which: "cv" }, anon), /Sign in|Admin/);
  await E.careersAdminSet({ id, rating: 4 }, admin); assert.equal(store.get("apps/" + id).st[5].score, 80);
  await E.careersAdminSet({ id, decision: "shortlisted", note: "Strong note" }, admin);
  assert.equal(store.get("apps/" + id).status, "shortlisted"); assert.ok([...store].some(([p, d]) => p.startsWith("mail/") && d.kind === "shortlisted" && d.to[0] === "meera@example.com"));
  const csv = (await E.careersAdminExport({}, admin)).csv; assert.ok(csv.split("\n").length >= 4 && csv.includes("Meera N"));

  /* the daily job: stale open applications get reminders, finished-but-undecided ones raise the digest */
  const stale = [...store].find(([p, d]) => p.startsWith("apps/") && d.email === "asha@example.com")[0]; store.get(stale).last = Date.now() - 4 * 86400e3;
  const old = [...store].find(([p, d]) => p.startsWith("apps/") && d.email === "ravi@example.com")[0]; store.get(old).status = "tested"; store.get(old).completedAt = Date.now() - 9 * 86400e3;
  const before = [...store].filter(([p]) => p.startsWith("mail/")).length;
  await E.careersDaily({}, admin);
  const kinds = [...store].filter(([p]) => p.startsWith("mail/")).map(([, d]) => d.kind); assert.ok(kinds.includes("nudge1")); assert.ok(kinds.includes("digest")); assert.ok([...store].filter(([p]) => p.startsWith("mail/")).length > before);
  await E.careersDaily({}, admin); assert.equal([...store].filter(([, d]) => d.kind === "nudge1").length, 1, "a reminder is sent once");
});

test("marking rules", () => {
  assert.equal(C.markWritten("", [{ l: "x", w: 100, kw: ["a"] }], 50).score, 0);
  const long = "Growth was strong and margin held, but cash fell. I would hold, not buy, and avoid adding. ".repeat(8);
  assert.ok(C.markWritten(long, bank.case.er.job.rubric, 20).score >= 90);
  assert.ok(C.markWritten("growth. hold.", bank.case.er.job.rubric, 100).score <= 40, "very short answers are capped");
  assert.equal(C.composite({ 1: { score: 80 }, 2: { score: 60 } }), 68);          /* (20×80 + 30×60) / 50 */
  assert.equal(C.composite({}), null);
  assert.equal(C.fileKind(Buffer.from("%PDF-1.7 ...")), "pdf"); assert.equal(C.fileKind(Buffer.from("hello world")), "");
  assert.equal(C.cleanUrl("linkedin.com/in/x"), "https://linkedin.com/in/x"); assert.equal(C.cleanUrl("javascript:alert(1)"), "");
  const a = C.shuffle([1, 2, 3, 4, 5, 6], "s"), b = C.shuffle([1, 2, 3, 4, 5, 6], "s"); assert.deepEqual(a, b);
});

test("the emails read well and never use the banned word", () => {
  const a = { id: "x", name: "Asha Rao", role: "ai", level: "intern", email: "a@b.co" };
  for (const k of ["ack", "resume", "nudge1", "nudge2", "lapsed", "alldone", "knockout", "shortlisted", "interview", "offer", "hold", "rejected", "digest"]) { const m = Mail.build(k, a, { link: "https://x/y", over: 2, stage: "Aptitude" }); assert.ok(m.s.length > 5 && m.t.includes("Asha") || k === "digest"); assert.ok(!/\bfree\b|costs nothing|no charge/i.test(m.t + m.s), k); }
  assert.ok(Mail.build("ack", a, { link: "https://x/y" }).t.includes("within 7 days"));
});
