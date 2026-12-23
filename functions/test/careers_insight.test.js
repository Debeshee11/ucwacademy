const test = require("node:test"), assert = require("node:assert/strict");
const I = require("../lib/careers_insight"), C = require("../lib/careers_core");
const text = n => Array.from({ length: n }, (_, i) => "word" + i).join(" ");
const real = "At Physics Wallah our reporting ran on Excel and VBA macros, about 20 hours a week. I rebuilt it in SQL and Power BI in 6 weeks, cut the refresh to 40 minutes, and trained 4 colleagues. Nobody asked me to do it. I tracked the saved hours for 3 months and showed Rohan, our manager, a 85% drop in manual work. It taught me to measure before I automate.";
const base = (o = {}) => ({ role: "da", level: "job", status: "applied", created: Date.now() - 864e5, secs: 900, flags: [], elig: { gradYear: 2026, exp: "0", city: "Vadodara" }, edu: "MS University, B.Com, 2026", pay: { last: 0, exp: 30000 }, cv: { path: "cv/x/cv.pdf" }, links: { li: "https://linkedin.com/in/x" }, st: {}, say: { s1: real + " " + real, s3: "Our fund team lost a client in 2024, I called Meera at Axis and found the reason in 2 days. " + real, s4: "A book by Morgan Housel changed how I save: I moved 30% of my stipend into an SIP in 2023. " + real, da_case: "I would check duplicates, blank values and date formats, remove outliers, then reconcile the total to the source row count. First question: which client category shows the top growth trend. I would show a line chart in Excel with a pivot." }, ...o });
test("a careful application scores well and shows what it covers", () => {
  const r = I.analyseApp(base());
  assert.ok(r.score >= 60 && r.score <= 100, "score " + r.score); assert.equal(r.parts.reduce((t, p) => t + p.max, 0), 100);
  assert.ok(r.task.hit.includes("Checks for duplicates") && r.task.hit.includes("Picks a fitting chart")); assert.equal(r.writing.length, 4);
});
test("pasted, rushed, generic and inconsistent applications are caught", () => {
  const generic = "I am a passionate, hard-working team player and a fast learner who loves to leverage synergy in a dynamic ever-evolving world. ".repeat(8);
  const bad = base({ secs: 90, flags: ["Pasted text in s1, s3, s4, da_case", "Finished the form unusually fast"], edu: "Parul University, MBA, 2023", elig: { gradYear: 2026, exp: "0" }, pay: { last: 20000, exp: 45000 }, cv: { failed: true }, links: {}, say: { s1: generic, s3: generic, s4: generic, da_case: "I will do my best." } });
  const r = I.analyseApp(bad), good = I.analyseApp(base());
  assert.ok(r.score < 40 && r.score < good.score - 25, "score " + r.score);
  const t = r.checks.filter(c => !c.ok).map(c => c.t).join(" | ");
  assert.match(t, /Education line says 2023/); assert.match(t, /\+125% on last pay/); assert.match(t, /no work experience but reports a last pay/); assert.match(t, /whole form in 1m 30s/); assert.match(t, /Pasted text into 4 of 4/); assert.match(t, /share a lot of wording/); assert.match(t, /CV upload failed/);
  assert.ok(r.writing[0].generic >= 6);
});
test("every task has its expected points and role tasks work for all open roles", () => {
  for (const r of Object.keys(C.TASKS)) assert.ok(I.TASK_GROUPS[r].length >= 8);
  assert.equal(I.taskCoverage("rm", "I would listen to her worry, stay calm, explain that a correction is normal, link it to her goals and horizon, review her risk profile, keep her SIP, and follow up next week. No one can promise returns.").pct, 100);
  assert.equal(I.taskCoverage("xx", "a"), null);
});
test("pipeline insights: funnel, splits, pay and flags", () => {
  const now = Date.now(), done = n => Object.fromEntries(Array.from({ length: n }, (_, i) => [i + 1, { done: true, score: 60 + i }]));
  const apps = [base({ id: "1", status: "tested", st: done(5), comp: 70, src: "instagram", created: now }), base({ id: "2", status: "applied", created: now - 5 * 864e5, last: now - 5 * 864e5, flags: ["Pasted text in s1"] }), base({ id: "3", role: "er", level: "intern", status: "shortlisted", st: done(5), comp: 80, src: "", pay: { last: null, exp: 10000 }, elig: { city: "Pune", gradYear: 2025 }, flags: ["Lives in Pune; will relocate"], mkt: true })];
  const i = I.insights(apps, now);
  assert.equal(i.total, 3); assert.deepEqual(i.funnel.map(f => f.n), [3, 2, 2, 1, 0]);
  assert.equal(i.stuck, 1); assert.equal(i.waiting, 1); assert.ok(i.byRole.length === 2); assert.ok(i.bySource.some(s => s.k === "instagram") && i.bySource.some(s => s.k === "Direct"));
  assert.equal(i.pay.length, 2); assert.equal(i.pay.find(p => p.level === "Job").exp, 30000); assert.ok(i.flags.length === 2 && i.days.length === 14 && i.days[13].n === 1);
  assert.ok(i.byCity.some(c => c.k === "Pune") && i.byYear.length === 2); assert.equal(i.rates.mkt, 33); assert.ok(i.dist.reduce((t, d) => t + d.n, 0) === 3);
  assert.deepEqual(I.insights([], now).funnel.map(f => f.n), [0, 0, 0, 0, 0]);
});
