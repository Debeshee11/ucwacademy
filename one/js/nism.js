/* NISM certification prep: exam hub, unit-by-unit syllabus with PDF guide, and five graded mocks per exam. */
import { h, icon, toast, fmtDate } from "./dom.js";
import * as Store from "./store.js";
import { shareNudge, challengeButton, versus } from "./growth.js";
import { widePage, bar } from "./ui.js";
import { fns } from "./fb.js";
import { track } from "./analytics.js";
import { getOne } from "./content.js";
import { ask } from "./ux.js";
let IDX = null; const EX = {};
const idx = async () => IDX || (IDX = await getOne("nism"));
const exam = async id => EX[id] || (EX[id] = await getOne(`nism/${id}`));
const pdfHref = e => `assets/nism/${e.id}-study-guide.pdf`;
const LEVELS = ["Foundation", "Core", "Applied", "Exam level", "Beyond exam"];
const mine = id => (Store.get().nm || {})[id] || {};
const fx = x => (Math.round(x * 100) / 100).toString();
const dlBtn = (e, cls = "btn primary") => h("a", { class: cls, href: pdfHref(e), download: `UpperCrust-Academy-${e.code.replace(/\s+/g, "-")}-Study-Guide.pdf` }, icon("print", 18), `Study guide PDF${e.pages ? " · " + e.pages + " pages" : ""}`);
const fail = box => box.replaceChildren(h("h1", { class: "h1" }, "Could not load."), h("p", { class: "lead" }, "Check your connection and try again."), h("a", { class: "btn primary", href: "#/nism" }, "NISM home"));

/* ——— hub ——— */
export function hub() {
  const box = h("div", { class: "stack stack-xl" }, h("p", { class: "mute" }, "Loading…"));
  idx().then(I => {
    const card = e => {
      if (e.soon) return h("div", { class: "nmc nmc-soon stack stack-s" }, h("div", { class: "row-flex between" }, h("span", { class: "nm-tag" }, e.code.replace("NISM Series ", "Series ")), h("span", { class: "pill" }, "Opening soon")), h("h3", { class: "nmc-t" }, e.title), h("p", { class: "small mute" }, e.blurb));
      const m = mine(e.id), done = Object.keys(m).filter(k => /^\d$/.test(k)).length, best = Math.max(-1, ...Object.values(m).filter(x => x && x.best != null).map(x => x.best));
      return h("div", { class: "nmc stack stack-s" },
        h("div", { class: "row-flex between" }, h("span", { class: "nm-tag" }, e.code.replace("NISM Series ", "Series ")), done ? h("span", { class: "pill ok" }, `${done}/5 mocks`) : h("span", { class: "pill" }, "5 mocks")),
        h("h3", { class: "nmc-t" }, e.title), h("p", { class: "small mute" }, e.blurb),
        h("div", { class: "nmc-s" }, h("span", {}, h("b", {}, e.qs), " questions"), h("span", {}, h("b", {}, e.mins), " min"), h("span", {}, h("b", {}, e.pass + "%"), " to pass"), h("span", {}, h("b", {}, e.units), " units")),
        best > -1 ? h("p", { class: "tiny" }, `Best mock score: ${fx(best)} / ${e.marks || e.qs}`) : null,
        h("div", { class: "row-flex" }, h("a", { class: "btn primary small", href: `#/nism/${e.id}` }, "Open"), dlBtn(e, "btn ghost small")));
    };
    box.replaceChildren(
      h("section", { class: "hero stack" }, h("div", { class: "eyebrow gold" }, "NISM certification prep"),
        h("h1", { class: "h1", style: "font-size:clamp(32px,5vw,50px)" }, "Pass your NISM exam with a syllabus you can actually use."),
        h("p", { class: "lead" }, "A deep study guide for every exam, to download, with the UpperCrust Academy branding, and five full-length mocks that get harder one by one."),
        h("div", { class: "stats" }, h("span", {}, h("b", {}, I.exams.filter(e => !e.soon).length), " exams"), h("span", {}, h("b", {}, I.exams.filter(e => !e.soon).length * 5), " full mocks"), h("span", {}, h("b", {}, I.exams.reduce((a, e) => a + (e.pages || 0), 0)), " pages of notes"), h("span", {}, h("b", {}, "Download"), " PDFs"))),
      ...I.tracks.map(t => h("section", { class: "stack" }, h("div", {}, h("h2", { class: "h2" }, t.name), h("p", { class: "mute" }, t.blurb)), h("div", { class: "cgrid" }, t.exams.map(id => I.exams.find(e => e.id === id)).filter(Boolean).map(card)))),
      h("p", { class: "small mute" }, "UpperCrust Academy material is independent exam-preparation content written against the published NISM syllabus outline. It is not NISM’s own workbook and is not endorsed by NISM or SEBI. Always read the latest official workbook."));
  }).catch(() => fail(box));
  return widePage(box);
}


/* ——— game plan: pace, negative-marking maths, study planner, exam-day checklist ——— */
const planKey = id => `nmplan:${id}`;
const planGet = id => { try { return localStorage.getItem(planKey(id)) || ""; } catch { return ""; } };
const planSet = (id, v) => { try { v ? localStorage.setItem(planKey(id), v) : localStorage.removeItem(planKey(id)); } catch { } };
function planRows(E, id, date, study) {
  const days = Math.ceil((new Date(date + "T00:00:00") - new Date(new Date().toDateString())) / 864e5);
  if (!(days > 0)) return { days, rows: [] };
  const left = E.units.filter(u => !study[`nism:${id}:${u.n}`]);
  const reserve = days >= 8 ? Math.min(5, Math.floor(days / 4)) : Math.min(1, days - 1);
  const avail = Math.max(0, days - reserve), rows = []; let d = 1;
  if (left.length && avail > 0) {
    const tw = left.reduce((a, u) => a + u.w, 0);
    if (avail >= left.length) {
      const raw = left.map(u => u.w / tw * avail), n = raw.map(x => Math.max(1, Math.floor(x)));
      let rem = avail - n.reduce((a, b) => a + b, 0);
      const order = raw.map((x, i) => [x - Math.floor(x), i]).sort((a, b) => b[0] - a[0]);
      for (let k = 0; rem > 0; k = (k + 1) % order.length) { n[order[k][1]]++; rem--; }
      while (n.reduce((a, b) => a + b, 0) > avail) { const i = n.indexOf(Math.max(...n)); n[i]--; }
      left.forEach((u, i) => { rows.push({ from: d, to: d + n[i] - 1, t: `Unit ${u.n} · ${u.title}`, w: u.w + "%" }); d += n[i]; });
    } else { rows.push({ from: 1, to: avail, t: `Cover ${left.length} units in ${avail} day${avail > 1 ? "s" : ""}: start with the heaviest`, w: left.slice().sort((a, b) => b.w - a.w).slice(0, 3).map(u => `Unit ${u.n}`).join(", ") }); d = avail + 1; }
  }
  if (reserve > 0) rows.push({ from: d, to: days, t: reserve > 1 ? "Mocks and revision: one mock a day, review every wrong answer" : "Mock and revision", w: "" });
  return { days, rows };
}
function gamePlan(E, id, study) {
  const secs = Math.round(E.mins * 60 / E.qs), neg = E.negf || 0, pass = E.passMarks || E.pass;
  const first = Math.round(E.mins * .75), rest = E.mins - first;
  const ev = k => { const p = 1 / (4 - k); return Math.round((p - (1 - p) * neg) * 1000) / 1000; };
  const out = h("div", { class: "stack stack-s" });
  const dateIn = h("input", { type: "date", class: "inp", value: planGet(id), min: new Date().toISOString().slice(0, 10) });
  const plan = h("div", { class: "stack stack-xs" });
  const paintPlan = () => {
    const v = dateIn.value; planSet(id, v);
    if (!v) return void plan.replaceChildren(h("p", { class: "small mute" }, "Pick your exam date and get a day-by-day plan, heaviest units first. Units you tick as studied drop out."));
    const { days, rows } = planRows(E, id, v, study);
    if (!(days > 0)) return void plan.replaceChildren(h("p", { class: "small mute" }, days === 0 ? "Exam day is today. Revise the formula sheet and your wrong answers only." : "That date has passed. Pick a new one."));
    plan.replaceChildren(h("p", { class: "small" }, h("b", {}, `${days} day${days > 1 ? "s" : ""} to go.`), " Study each unit once, then spend the last days on mocks."),
      h("div", { class: "nm-plan" }, rows.map(r => h("div", { class: "nm-pr" }, h("b", {}, r.from === r.to ? `Day ${r.from}` : `Day ${r.from}–${r.to}`), h("span", {}, r.t), r.w ? h("i", {}, r.w) : null))));
  };
  dateIn.addEventListener("change", paintPlan); paintPlan();
  const sec = (t, ...kids) => h("details", { class: "syl-d nm-u" }, h("summary", {}, h("span", { class: "syl-st" }, t)), h("div", { class: "syl-body stack stack-s" }, ...kids));
  out.append(
    sec("Pace: how to use the clock", h("p", {}, `You have about ${secs} seconds a question. Do a first pass in ${first} minutes: answer what you know, flag the rest. Use the last ${rest} minutes for flagged questions and a quick check.`),
      h("ul", { class: "facts" }, h("li", {}, "Never spend more than two minutes on one question in the first pass."), h("li", {}, "Read numerical questions twice: most wrong options are the traps the examiner expects."), h("li", {}, "Units with big weights deserve your calm, not your panic."))),
    sec("Negative marking: when to guess", neg ? h("div", { class: "stack stack-s" }, h("p", {}, `Each wrong answer costs ${neg} mark. Expected gain from a guess, per question:`),
      h("div", { class: "nm-kn" }, [0, 1, 2].map(k => h("span", {}, h("b", {}, (ev(k) >= 0 ? "+" : "") + ev(k).toFixed(2)), `${k} option${k === 1 ? "" : "s"} ruled out`))),
      h("p", { class: "small mute" }, "Rule of thumb: guess only after you have ruled out at least one option. A blind guess has almost no value.")) : h("p", {}, "There is no negative marking in this exam. Answer every question before you submit, even if you have to guess."),
      h("p", { class: "small mute" }, `Pass mark: ${pass} of ${E.marks || E.qs}.`)),
    sec("Study planner", h("label", { class: "small" }, "My exam date  ", dateIn), plan),
    sec("Last-week checklist and exam day", h("ul", { class: "facts" }, [...(E.checklist || []), "Carry the photo ID you registered with. No ID, no entry.", "Reach the test centre early and log in calmly.", "Do one full mock under timed conditions in the last week.", "Change an answer only when you find a clear reason."].map(t => h("li", {}, t))))
  );
  return h("section", { class: "stack" }, h("h2", { class: "h2" }, "Your game plan"), out);
}

/* ——— exam page ——— */
const vis = (v, uid) => {
  if (v[0] === "table") return h("div", { class: "nm-tbl" }, h("div", { class: "eyebrow" }, v[1]), h("table", {}, v[2].map((r, i) => h("tr", {}, r.map(c => h(i ? "td" : "th", {}, c))))));
  if (v[0] === "flow") return h("div", {}, h("div", { class: "eyebrow" }, v[1]), h("div", { class: "nm-flow" }, v[2].map((s, i) => h("span", {}, h("i", {}, i + 1), s))));
  if (v[0] === "formula") return h("div", { class: "nm-formula" }, h("b", {}, v[1]), v[2]);
  if (v[0] === "keynums") return h("div", { class: "nm-kn" }, v[1].map(([a, b]) => h("span", {}, h("b", {}, a), b)));
  if (v[0] === "note") return h("div", { class: "nm-note" }, h("b", {}, v[1]), v[2]);
  return null;
};
export function examPage(id) {
  const box = h("div", { class: "stack stack-xl" }, h("p", { class: "mute" }, "Loading…"));
  Promise.all([idx(), exam(id)]).then(([I, E]) => {
    const meta = I.exams.find(x => x.id === id), m = mine(id), study = Store.get().study || {};
    const studied = E.units.filter(u => study[`nism:${id}:${u.n}`]).length;
    const nextMock = [1, 2, 3, 4, 5].find(n => !m[n]) || 1;
    const unit = u => {
      const k = `nism:${id}:${u.n}`, on = !!study[k];
      return h("details", { class: "syl-d nm-u" + (on ? " is-done" : ""), id: `u${u.n}` },
        h("summary", {}, h("span", { class: "syl-n" }, String(u.n).padStart(2, "0")), h("span", { class: "syl-st" }, u.title), h("span", { class: "nm-wt" }, u.w + "%"), on ? h("span", { class: "pill ok" }, "Studied") : null),
        h("div", { class: "syl-body stack stack-s" },
          h("p", { class: "lead" }, u.overview), h("a", { class: "btn primary small", style: "align-self:flex-start", href: `#/nism/${id}/guide/${u.n}` }, icon("play", 16), "Play this unit, animated"),
          u.focus?.length ? h("div", { class: "stack stack-xs" }, h("div", { class: "eyebrow" }, "What the exam looks for"), h("ul", { class: "facts" }, u.focus.map(t => h("li", {}, t)))) : null,
          ...(u.visuals || []).map(v => vis(v)),
          h("div", { class: "eyebrow" }, `Concept cards · ${u.facts.length}`),
          h("div", { class: "nm-cards" }, u.facts.map((f, i) => h("div", { class: "nm-card" }, h("span", { class: "nm-cn" }, String(i + 1).padStart(2, "0")), h("div", {}, h("h4", {}, f[0]), h("p", {}, f[1]), h("p", { class: "nm-ex" }, h("b", {}, "Example "), f[2]), h("p", { class: "nm-wo" }, h("b", {}, "Watch out "), "Not true: " + f[3].charAt(0).toLowerCase() + f[3].slice(1)))))),
          h("div", { class: "row-flex between syl-act" }, h("label", { class: "syl-chk" }, h("input", { type: "checkbox", checked: on, on: { change: () => Store.toggleStudy(k) } }), " I've studied this unit"), h("a", { class: "small", href: pdfHref(meta), download: "" }, "Full PDF guide"))));
    };
    const mocks = [1, 2, 3, 4, 5].map(n => {
      const r = m[n];
      return h("div", { class: "nm-mock" + (r ? " done" : "") },
        h("div", { class: "nm-mn" }, n), h("div", { class: "nm-mi" }, h("b", {}, `Mock ${n} · ${LEVELS[n - 1]}`), h("span", { class: "small mute" }, r ? `Best ${fx(r.best)} / ${E.marks || E.qs} · ${r.att} attempt${r.att > 1 ? "s" : ""} · ${r.best >= E.passMarks ? "Passed" : "Below pass mark"}` : `${E.qs} questions · ${E.mins} minutes`),
          h("div", { class: "nm-dots", "aria-label": "Difficulty" }, [1, 2, 3, 4, 5].map(i => h("i", { class: i <= n ? "on" : "" })))),
        h("div", { class: "row-flex" }, h("a", { class: "btn small " + (r ? "ghost" : "primary"), href: `#/nism/${id}/mock/${n}` }, r ? "Retake" : "Start"), r?.last ? h("a", { class: "btn ghost small", href: `#/nism/${id}/mock/${n}?review=1` }, "Review") : null));
    });
    box.replaceChildren(
      h("section", { class: "hero stack" },
        h("a", { class: "small", href: "#/nism" }, icon("left", 16), "All NISM exams"),
        h("div", { class: "row-flex", style: "gap:10px" }, h("span", { class: "pill gold" }, E.code), h("span", { class: "pill" }, `${E.units.length} units`)),
        h("h1", { class: "h1", style: "font-size:clamp(30px,5vw,46px)" }, E.title), h("p", { class: "lead" }, E.blurb),
        h("div", { class: "stats" }, h("span", {}, h("b", {}, E.qs), " questions"), h("span", {}, h("b", {}, E.mins), " minutes"), h("span", {}, h("b", {}, E.pass + "%"), " to pass"), h("span", {}, h("b", {}, E.neg), " negative marking")),
        h("div", { class: "row-flex" }, h("a", { class: "btn primary", href: `#/nism/${id}/guide` }, icon("play", 18), "Animated guide"), dlBtn(meta, "btn ghost light"), h("a", { class: "btn ghost light", href: `#/nism/${id}/mock/${nextMock}` }, `Take Mock ${nextMock}`))),
      h("div", { class: "cols" },
        h("div", { class: "stack stack-l" },
          h("section", { class: "stack" }, h("h2", { class: "h2" }, "Where the marks are"), h("div", { class: "nm-w" }, E.units.map(u => h("a", { class: "nm-wr", href: `#/nism/${id}`, on: { click: ev => { ev.preventDefault(); const d = document.getElementById("u" + u.n); d.open = true; d.scrollIntoView({ behavior: "smooth", block: "start" }); } } }, h("span", { class: "nm-wl" }, `${u.n}. ${u.title}`), h("span", { class: "nm-wb" }, h("i", { style: `width:${u.w / Math.max(...E.units.map(x => x.w)) * 100}%` })), h("b", {}, u.w + "%"))))),
          gamePlan(E, id, study),
          h("section", { class: "stack" }, h("div", { class: "row-flex between" }, h("h2", { class: "h2" }, "Five mocks, rising difficulty"), h("span", { class: "small mute" }, "Negative marking: " + E.neg)), ...mocks),
          h("section", { class: "stack" }, h("div", { class: "row-flex between" }, h("h2", { class: "h2" }, "Study map"), h("button", { class: "btn ghost small", on: { click: ev => { const d = [...document.querySelectorAll(".nm-u")], o = d.some(x => !x.open); d.forEach(x => x.open = o); ev.currentTarget.textContent = o ? "Collapse all" : "Expand all"; } } }, "Expand all")),
            h("div", { class: "syl-meter" }, h("div", { class: "syl-meter-t" }, h("b", {}, `${studied} of ${E.units.length} units studied`), h("span", {}, studied === E.units.length ? "Syllabus complete. Go for Mock 3 and above." : "Tick each unit once you can explain it aloud.")), bar(studied / E.units.length * 100)),
            ...E.units.map(unit))),
        h("aside", {}, h("div", { class: "card stack" }, h("h3", { class: "h3" }, "How to prepare"),
          h("div", { class: "stack stack-s small" }, ["Download the PDF and read the first three pages.", "Study the biggest units first.", "Take Mock 1 after one pass through the guide.", "Move up a mock only when you clear the pass mark by 15 marks.", "Redo every wrong answer. Each one names its unit."].map((t, i) => h("div", { class: "row-flex", style: "gap:10px;align-items:flex-start;flex-wrap:nowrap" }, h("b", {}, i + 1 + "."), h("span", {}, t)))),
          dlBtn(meta, "btn primary block")))));
  }).catch(e => { console.error(e); fail(box); });
  return widePage(box);
}

/* ——— mock runner (full screen) ——— */

/* Backend calls. The server marks the mock and holds the answer keys. */
async function call(name, data) {
  const f = fns(); if (!f) throw new Error("The service could not be reached. Check your connection.");
  return (await f.httpsCallable(name)(data)).data;
}
const errText = e => (/unauthenticated/.test(e?.code || "") ? "Please sign in again." : /resource-exhausted/.test(e?.code || "") ? "Please wait a few seconds and try again." : /failed-precondition/.test(e?.code || "") ? (e.message || "This mock is not ready yet.") : /unavailable|network|deadline/.test(e?.code || e?.message || "") ? "No connection. Check your internet." : "Something went wrong. Try again.");
const withKeys = (M, key, why) => M.qs.forEach((q, i) => { q.a = key[i]; q.w = why[i]; });
const key = (id, n) => `nm:${id}:${n}`;
const ss = { get(k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch { } }, del(k) { try { sessionStorage.removeItem(k); } catch { } } };
let tick = null;
export function mock(root, id, n, review) {
  clearInterval(tick);
  root.replaceChildren(h("main", { class: "wrap page" }, h("p", { class: "mute" }, "Loading your mock…")));
  exam(id).then(E => {
    const M = E.mocks[n - 1] && { qs: E.mocks[n - 1] };
    if (!M) return void (location.hash = `#/nism/${id}`);
    if (review) {
      const r = (mine(id)[n] || {}).last;
      if (!r || !r.a) return void (location.hash = `#/nism/${id}`);
      return call("getReview", { examId: id, mock: n }).then(d => { withKeys(M, d.key, d.why); result(root, E, M, n, r, true); })
        .catch(e => root.replaceChildren(h("main", { class: "wrap page stack" }, h("h1", { class: "h1" }, "Could not load the review."), h("p", { class: "mute" }, errText(e)), h("a", { class: "btn primary", href: `#/nism/${id}` }, "Back"))));
    }
    const total = M.qs.length, saved = ss.get(key(id, n));
    const S = saved && saved.end > Date.now() ? saved : { a: Array(total).fill(null), f: [], cur: 0, end: Date.now() + E.mins * 60000, start: Date.now() };
    const save = () => ss.set(key(id, n), S);
    const left = () => Math.max(0, Math.round((S.end - Date.now()) / 1000));
    const clock = h("span", { class: "nm-clock" });
    const body = h("div", { class: "nm-q" }), pal = h("div", { class: "nm-pal" }), prog = h("span", { class: "nm-prog" });
    const fmtT = s => `${String(Math.floor(s / 3600)).padStart(1, "0")}:${String(Math.floor(s % 3600 / 60)).padStart(2, "0")}:${String(s % 60).padStart(2, "0")}`;
    let busy = false;
    async function finish(auto) {
      if (busy) return;
      const answered = S.a.filter(x => x != null).length;
      if (!auto && answered < total && !(await ask(`${total - answered} question${total - answered > 1 ? "s are" : " is"} unanswered. Submit anyway?`, { ok: "Submit", cancel: "Go back" }))) return;
      busy = true; clearInterval(tick);
      const secs = Math.round((Date.now() - S.start) / 1000);
      body.replaceChildren(h("p", { class: "lead" }, "Marking your mock…"), h("p", { class: "mute" }, "Please keep this page open."));
      try {
        const d = await call("submitMock", { examId: id, mock: n, answers: S.a, secs });
        ss.del(key(id, n)); window.onkeydown = null;
        const rec = { s: d.s, c: d.c, w: d.w, u: d.u, t: secs, d: Date.now(), un: d.un, a: S.a, f: S.f };
        Store.setMockResult(id, n, { att: d.att, best: d.best, last: rec, hist: [] });
        track("mock");
        withKeys(M, d.key, d.why); result(root, E, M, n, rec, false);
      } catch (e) {
        busy = false;
        body.replaceChildren(h("h2", { class: "h2" }, "Could not submit yet."), h("p", { class: "mute" }, errText(e)), h("p", { class: "mute" }, "Your answers are saved on this page. Try again when you are back online."),
          h("div", { class: "row-flex" }, h("button", { class: "btn primary", on: { click: () => finish(true) } }, "Try again"), h("button", { class: "btn ghost", on: { click: () => { paint(); if (left() > 0) tick = setInterval(upd, 1000); } } }, "Back to questions")));
      }
    }
    function paint() {
      const q = M.qs[S.cur], flagged = S.f.includes(S.cur);
      prog.textContent = `Question ${S.cur + 1} of ${total}${q.m > 1 ? " · " + q.m + " marks" : ""}`;
      const cs = q.c != null && E.cases && E.cases[n - 1] && E.cases[n - 1][q.c];
      body.replaceChildren(
        cs ? h("div", { class: "nm-case" }, h("div", { class: "eyebrow gold" }, `Case study ${q.c + 1}`), h("p", {}, cs)) : "",
        h("div", { class: "eyebrow" }, `Unit ${q.u} · ${E.units.find(u => u.n === q.u)?.title || ""}`),
        h("h2", { class: "nm-qt" }, q.p),
        h("div", { class: "nm-opts", role: "radiogroup" }, q.o.map((t, i) => h("button", { class: "nm-opt" + (S.a[S.cur] === i ? " on" : ""), role: "radio", "aria-checked": String(S.a[S.cur] === i), on: { click: () => { S.a[S.cur] = S.a[S.cur] === i ? null : i; save(); paint(); } } }, h("span", { class: "nm-l" }, "ABCD"[i]), h("span", {}, t)))),
        h("div", { class: "row-flex between nm-nav" },
          h("div", { class: "row-flex" }, h("button", { class: "btn ghost", disabled: S.cur === 0, on: { click: () => { S.cur--; save(); paint(); } } }, "Previous"), h("button", { class: "btn ghost", on: { click: () => { flagged ? S.f.splice(S.f.indexOf(S.cur), 1) : S.f.push(S.cur); save(); paint(); } } }, flagged ? "Unflag" : "Flag for review")),
          S.cur < total - 1 ? h("button", { class: "btn primary", on: { click: () => { S.cur++; save(); paint(); } } }, "Next") : h("button", { class: "btn primary", on: { click: () => finish(false) } }, "Submit mock")));
      pal.replaceChildren(...M.qs.map((_, i) => h("button", { class: "nm-pb" + (S.a[i] != null ? " a" : "") + (S.f.includes(i) ? " f" : "") + (i === S.cur ? " c" : ""), "aria-label": `Question ${i + 1}`, on: { click: () => { S.cur = i; save(); paint(); } } }, i + 1)));
    }
    const upd = () => { const s = left(); clock.textContent = fmtT(s); clock.classList.toggle("low", s < 600); if (s <= 0) finish(true); };
    root.replaceChildren(h("div", { class: "nm-run" },
      h("header", { class: "nm-top" }, h("a", { class: "nm-x", href: `#/nism/${id}`, "aria-label": "Leave mock", on: { click: async ev => { ev.preventDefault(); if (await ask("Leave this mock? Your answers are kept while this tab stays open.", { ok: "Leave", cancel: "Keep going" })) location.hash = `#/nism/${id}`; } } }, icon("x", 20)), h("div", { class: "nm-title" }, h("b", {}, `${E.code} · Mock ${n}`), h("span", {}, LEVELS[n - 1])), prog, clock, h("button", { class: "btn primary small", on: { click: () => finish(false) } }, "Submit")),
      h("div", { class: "nm-body" }, body, h("aside", { class: "nm-side" }, h("div", { class: "eyebrow" }, "Question palette"), pal, h("div", { class: "nm-key" }, h("span", { class: "a" }, "Answered"), h("span", { class: "f" }, "Flagged"), h("span", {}, "Not answered")), h("p", { class: "tiny mute" }, `Pass mark ${E.passMarks}. ${E.neg === "None" ? "No negative marking: attempt everything." : "Negative marking: " + E.neg + ". Skip when unsure."}`)))));
    paint(); upd(); tick = setInterval(() => { if (!document.querySelector(".nm-run")) return clearInterval(tick); upd(); }, 1000);
    window.onkeydown = ev => { if (busy || !document.querySelector(".nm-run") || /input|textarea/i.test(ev.target.tagName)) return; const k = ev.key; if ("1234".includes(k) && k.length === 1) { S.a[S.cur] = +k - 1; save(); paint(); } else if (k === "ArrowRight" && S.cur < total - 1) { S.cur++; save(); paint(); } else if (k === "ArrowLeft" && S.cur > 0) { S.cur--; save(); paint(); } };
  }).catch(e => { console.error(e); root.replaceChildren(h("main", { class: "wrap page stack" }, h("h1", { class: "h1" }, "Could not load this mock."), h("a", { class: "btn primary", href: `#/nism/${id}` }, "Back"))); });
}

function insight(E, r, total) {
  const neg = E.negf || 0, secs = r.t ? Math.round(r.t / total) : 0, per = Math.round(E.mins * 60 / total);
  const lost = Math.round(r.w * neg * 100) / 100, saved = Math.round((r.c) * 100) / 100;
  const lines = [];
  if (neg && r.w) lines.push(`Your ${r.w} wrong answers cost you ${fx(lost)} marks. Skipping them would have given about ${fx(r.s + lost)}. Guess only after ruling out an option.`);
  else if (!neg && r.u) lines.push(`There is no negative marking, yet you skipped ${r.u}. Answer every question.`);
  if (secs) lines.push(`You used about ${secs} seconds a question; the exam allows about ${per}. ${secs > per * 1.15 ? "Speed up on the first pass and flag hard ones." : secs < per * .5 ? "You finished fast. Use spare time to re-check flagged questions." : "Good pace."}`);
  if (r.u > total * .1) lines.push(`${r.u} questions skipped is a lot. Skip less, and eliminate options to improve your odds.`);
  return lines.length ? h("section", { class: "card stack stack-s" }, h("div", { class: "eyebrow gold" }, "What your result tells you"), ...lines.map(t => h("p", {}, t))) : null;
}
function result(root, E, M, n, r, isReview) {
  const total = M.qs.length, pass = r.s >= E.passMarks, mins = Math.round(r.t / 60);
  const units = Object.entries(r.un).map(([u, [c, t]]) => ({ u: +u, c, t, p: t ? c / t : 0, title: E.units.find(x => x.n === +u)?.title })).sort((a, b) => a.p - b.p);
  let filter = "all"; const list = h("div", { class: "stack" });
  const paintList = () => list.replaceChildren(...M.qs.map((q, i) => ({ q, i, a: r.a ? r.a[i] : null })).filter(({ q, i, a }) => filter === "all" || (filter === "wrong" && a != null && a !== q.a) || (filter === "skipped" && a == null) || (filter === "flag" && (r.f || []).includes(i))).map(({ q, i, a }) =>
    h("div", { class: "card stack stack-s nm-rv " + (a == null ? "skp" : a === q.a ? "ok" : "bad") }, h("div", { class: "eyebrow" }, `Q${i + 1} · Unit ${q.u} · ${a == null ? "Skipped" : a === q.a ? "Correct" : "Wrong"}`), h("p", { class: "nm-qt2" }, q.p),
      h("div", { class: "stack stack-xs" }, q.o.map((t, k) => h("div", { class: "nm-ro" + (k === q.a ? " right" : k === a ? " wrong" : "") }, h("b", {}, "ABCD"[k]), h("span", {}, t)))), h("p", { class: "small" }, h("b", {}, "Why: "), q.w))));
  const tabs = h("div", { class: "chips" }, [["all", "All"], ["wrong", "Wrong"], ["skipped", "Skipped"], ["flag", "Flagged"]].map(([k, l]) => h("button", { class: "chip" + (k === filter ? " on" : ""), on: { click: ev => { filter = k; tabs.querySelectorAll(".chip").forEach(b => b.classList.remove("on")); ev.currentTarget.classList.add("on"); paintList(); } } }, l)));
  paintList();
  root.replaceChildren(widePage(
    h("section", { class: "hero stack" }, h("a", { class: "small", href: `#/nism/${E.id}` }, icon("left", 16), E.title), h("div", { class: "eyebrow gold" }, `Mock ${n} · ${LEVELS[n - 1]}${isReview ? " · review" : ""}`),
      h("h1", { class: "h1", style: "font-size:clamp(34px,6vw,56px)" }, pass ? "You cleared it." : "Not there yet."),
      versus({ ex: E.id, n, sc: r.s, of: E.marks || total, name: E.title }),
      h("p", { class: "lead" }, `${fx(r.s)} / ${E.marks || total} marks. Pass mark ${E.passMarks}. ${pass ? (n < 5 ? `Move on to Mock ${n + 1}.` : "You are exam-ready. Book the real one.") : "Study the weak units below, then retake. Questions repeat across mocks, so read each explanation."}`),
      h("div", { class: "stats" }, h("span", {}, h("b", {}, r.c), " correct"), h("span", {}, h("b", {}, r.w), " wrong"), h("span", {}, h("b", {}, r.u), " skipped"), h("span", {}, h("b", {}, mins), " min used")),
      h("div", { class: "row-flex" }, h("a", { class: "btn primary", href: `#/nism/${E.id}/mock/${n}` }, "Retake"), challengeButton({ ex: E.id, n, sc: r.s, of: E.marks || total, name: E.title }), n < 5 ? h("a", { class: "btn ghost light", href: `#/nism/${E.id}/mock/${n + 1}` }, `Mock ${n + 1}`) : null, h("a", { class: "btn ghost light", href: `#/nism/${E.id}` }, "Exam page"))),
    insight(E, r, total),
    h("section", { class: "stack" }, h("h2", { class: "h2" }, "Unit-wise accuracy"), h("p", { class: "mute" }, "Weakest first. Revise these units before the next mock."),
      h("div", { class: "nm-w" }, units.map(x => h("a", { class: "nm-wr", href: `#/nism/${E.id}` }, h("span", { class: "nm-wl" }, `${x.u}. ${x.title}`), h("span", { class: "nm-wb " + (x.p < .5 ? "bad" : x.p < .7 ? "mid" : "") }, h("i", { style: `width:${x.p * 100}%` })), h("b", {}, `${x.c}/${x.t}`))))),
    h("section", { class: "stack" }, h("h2", { class: "h2" }, "Review every question"), tabs, list)));
  window.scrollTo(0, 0);
  if (pass && !isReview) shareNudge({ ex: E.id, n, sc: r.s, of: E.marks || total, name: E.title });
}
