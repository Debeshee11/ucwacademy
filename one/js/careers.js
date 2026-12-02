/* Careers: the public application journey. Works without any sign-in. Each candidate gets a private link; everything is marked on the server.
   Pages: #/careers (roles), #/careers/apply, #/careers/me (your journey), #/careers/test/N (a timed stage). */
import { h, clear, icon } from "./dom.js";
import { fns, backend } from "./fb.js";
import { CONTACT_EMAIL } from "./config.js";

const ROLES = [
  { id: "er", name: "Equity Research", ic: "trend", line: "Read companies, build models, write notes people act on.", skills: "Financial statements, valuation, clear writing" },
  { id: "bd", name: "Business Development", ic: "team", line: "Open doors, build partnerships and grow the client base.", skills: "Outreach, pipeline maths, persuasion with integrity" },
  { id: "rm", name: "Relationship Manager", ic: "user", line: "Plan money with families and look after their long-term goals.", skills: "Client planning, products, ethics and communication" },
  { id: "ai", name: "AI Engineer", ic: "bolt", line: "Build the models and tools that make advice faster and safer.", skills: "Python, data, LLM systems, evaluation" }
];
const LEVELS = { intern: "Internship", job: "Full-time job" };
const STAGES = [
  ["Aptitude", "Numbers, logic and reading", 25], ["Role knowledge", "Questions on the craft of your role", 30], ["Work sample", "One real task, answered in writing", 50],
  ["Judgement and behaviour", "Workplace scenarios and two short stories", 25], ["Video introduction", "A short recording so we can meet you", 15]
];
/* Soft pointers into the Academy. Guests can open all of these without an account. */
const AC = p => `./#/${p}${p.includes("?") ? "&" : "?"}from=careers`;
const PREP = {
  1: () => ({ t: "Warm up your numbers", d: "Five quick questions a day keep percentages and ratios fresh. No account needed.", a: AC("quiz/daily"), b: "Try the Daily five" }),
  2: r => ({ er: { t: "Brush up on research", d: "The Research Analyst (NISM XV) prep covers valuation, ratios and the rules analysts follow.", a: AC("nism/nism-xv"), b: "Open Research Analyst prep" },
    bd: { t: "Learn the products you will pitch", d: "Mutual Fund Distributor prep covers the products, the rules and what you may and may not say to clients.", a: AC("nism/nism-v-a"), b: "Open Distributor prep" },
    rm: { t: "Know your client toolkit", d: "Investment Adviser prep covers risk profiling, goals, suitability and tax.", a: AC("nism/nism-x-a"), b: "Open Adviser prep" },
    ai: { t: "See the domain you will build for", d: "Practice questions on how money, risk and advice work, so your models make sense to the people who use them.", a: AC("practice"), b: "Open Practice" } }[r]),
  3: r => ({ t: r === "er" ? "Practise reading numbers" : "Practise real client situations", d: r === "er" ? "Money calculators to test ratios and returns by hand." : "Short client scenarios in the Client lab. Think, answer, compare.", a: AC(r === "er" ? "tools" : "lab"), b: r === "er" ? "Open calculators" : "Open Client lab" }),
  4: () => ({ t: "Practise good judgement", d: "Client lab scenarios are built around the same trade-offs: honesty, suitability and speaking up.", a: AC("lab"), b: "Open Client lab" })
};
const KEY = "uc.ctok";
const store = { get: () => { try { return localStorage.getItem(KEY) || ""; } catch { return ""; } }, set: v => { try { localStorage.setItem(KEY, v); } catch {} } };

async function api(name, data) {
  await backend(); const f = fns(); if (!f) throw new Error("We could not reach the server. Check your connection and try again.");
  try { return (await f.httpsCallable(name)(data)).data; }
  catch (e) { throw new Error(e && e.message && !/^internal$/i.test(e.message) ? e.message : "Something went wrong. Please try again."); }
}
const qs = () => { const q = {}; (location.hash.split("?")[1] || "").split("&").filter(Boolean).forEach(p => { const [k, v] = p.split("="); q[k] = decodeURIComponent(v || ""); }); return q; };
const tokenNow = () => { const t = qs().t || store.get(); if (qs().t) store.set(qs().t); return t; };

/* ---------- shell ---------- */
const shell = (...kids) => h("div", { class: "cr" },
  h("header", { class: "cr-top" }, h("a", { class: "brand", href: "#/careers" }, h("img", { src: "assets/mark.svg", alt: "", width: 28, height: 28 }), h("span", { class: "bt" }, h("b", {}, "UCW"), h("i", {}, "Careers"))),
    h("a", { class: "cr-home", href: "./#/?from=careers" }, "UpperCrust Academy")),
  h("main", { class: "cr-main", id: "main" }, kids),
  h("footer", { class: "cr-foot" }, h("span", {}, "Every application gets a reply."), h("a", { href: "mailto:" + CONTACT_EMAIL }, CONTACT_EMAIL), h("a", { href: "#/privacy" }, "Privacy"), h("a", { href: "./#/?from=careers" }, "A part of UpperCrust Academy")));
const note = (kind, text) => h("p", { class: "cr-note " + kind, role: kind === "err" ? "alert" : "status" }, text);
const spin = t => h("p", { class: "cr-wait" }, h("i", { class: "cr-dot" }), t || "Loading…");

/* ---------- landing ---------- */
function landing() {
  const cards = ROLES.map(r => h("article", { class: "cr-role" },
    h("span", { class: "cr-ric" }, icon(r.ic, 26)), h("h3", {}, r.name), h("p", {}, r.line), h("small", {}, r.skills),
    h("div", { class: "cr-ra" }, h("a", { class: "btn primary sm", href: `#/careers/apply?role=${r.id}&level=intern` }, "Internship"), h("a", { class: "btn ghost sm", href: `#/careers/apply?role=${r.id}&level=job` }, "Full-time"))));
  const steps = STAGES.map((s, i) => h("li", {}, h("b", {}, String(i + 1)), h("div", {}, h("strong", {}, s[0]), h("span", {}, s[1])), h("em", {}, s[2] + " min")));
  const faq = [["How long does it take?", "About two hours in total. You do not have to do it in one sitting. Each stage is timed once you start it, and you can take the next stage whenever you are ready."],
    ["Will I hear back?", "Yes. Every application gets an acknowledgement, a status you can check at any time with your private link, and a decision within 7 days of finishing your last stage."],
    ["Is it fair?", "Everyone for the same role gets the same kind of questions, marked the same way, on our servers. People read the work samples and videos of shortlisted candidates."],
    ["What do I need?", "A phone or laptop, a stable connection, your CV (PDF or Word), and for the last stage a camera and microphone. If your camera does not work you can write your answers instead."],
    ["Can I use help or the internet?", "Please do the stages on your own, without help. We note when a page is left or text is pasted, and a person reviews anything unusual before it affects you."]]
    .map(([q, a]) => h("details", { class: "cr-q" }, h("summary", {}, q), h("p", {}, a)));
  return shell(
    h("section", { class: "cr-hero" }, h("p", { class: "cr-kick" }, "UpperCrust Wealth · Careers"), h("h1", {}, "Build your career with us. Every application gets an answer."),
      h("p", { class: "cr-lead" }, "Equity research, business development, relationship management and AI engineering, for interns and full-time hires. Five short stages, a clear status, and a decision from a real person."),
      h("a", { class: "btn primary", href: "#/careers/apply" }, "Apply now"), h("a", { class: "cr-link", href: "#/careers/me" }, "Already applied? Continue")),
    h("section", {}, h("h2", { class: "cr-h" }, "Open roles"), h("div", { class: "cr-roles" }, cards)),
    h("section", {}, h("h2", { class: "cr-h" }, "How it works"), h("ol", { class: "cr-steps" }, steps), h("p", { class: "cr-sub" }, "Then we review everything, shortlist, and invite people to interviews.")),
    h("section", { class: "cr-acad" }, h("div", {}, h("small", {}, "From UpperCrust Academy"), h("h2", { class: "cr-h" }, "Prepare while you apply"), h("p", { class: "cr-sub" }, "UCW Careers is run by UpperCrust Academy, where students learn money, markets and advice through short lessons, daily practice and NISM exam prep. Using it is your choice and has no effect on your application.")),
      h("a", { class: "btn ghost", href: AC("practice"), target: "_blank", rel: "noopener" }, "See the Academy")),
    h("section", {}, h("h2", { class: "cr-h" }, "Questions"), h("div", {}, faq)));
}

/* ---------- apply ---------- */
function applyPage() {
  const q = qs(), st = { role: ROLES.some(r => r.id === q.role) ? q.role : "", level: LEVELS[q.level] ? q.level : "", cv: null };
  const err = h("div", {}), btn = h("button", { class: "btn primary", type: "submit" }, "Submit application");
  const inp = (id, label, o = {}) => h("label", { class: "cr-f" }, h("span", {}, label, o.req ? h("i", {}, " *") : null), h(o.tag || "input", { id, name: id, type: o.type || "text", autocomplete: o.ac || "off", maxlength: o.max || 120, placeholder: o.ph || "", ...(o.req ? { required: true } : {}), ...(o.rows ? { rows: o.rows } : {}) }));
  const sel = h("select", { id: "role", required: true }, h("option", { value: "" }, "Choose a role"), ROLES.map(r => h("option", { value: r.id, ...(r.id === st.role ? { selected: true } : {}) }, r.name)));
  const lv = h("div", { class: "cr-seg", role: "radiogroup", "aria-label": "Type" }, Object.entries(LEVELS).map(([k, v]) => h("button", { type: "button", role: "radio", "aria-checked": String(k === st.level), class: k === st.level ? "on" : "", on: { click: ev => { st.level = k; lv.querySelectorAll("button").forEach(b => { b.classList.remove("on"); b.setAttribute("aria-checked", "false"); }); ev.currentTarget.classList.add("on"); ev.currentTarget.setAttribute("aria-checked", "true"); } } }, v)));
  const file = h("input", { type: "file", id: "cv", accept: ".pdf,.doc,.docx,application/pdf", class: "cr-file" }), fnote = h("small", { class: "cr-hint" }, "PDF or Word, up to 4 MB.");
  file.addEventListener("change", () => { const f = file.files[0]; st.cv = null; if (!f) return; if (f.size > 4 * 1024 * 1024) { fnote.textContent = "That file is larger than 4 MB. Please compress it or upload a shorter CV."; fnote.className = "cr-hint bad"; file.value = ""; return; } fnote.className = "cr-hint ok"; fnote.textContent = `${f.name} (${Math.round(f.size / 1024)} KB)`; st.cv = f; });
  const consent = h("input", { type: "checkbox", id: "consent" }), mkt = h("input", { type: "checkbox", id: "mkt" });
  const form = h("form", { class: "cr-form", novalidate: true, on: { submit: async ev => {
    ev.preventDefault(); clear(err); const v = id => (form.querySelector("#" + id)?.value || "").trim();
    const role = sel.value, level = st.level;
    if (!role || !level) return err.append(note("err", "Please choose a role and whether it is an internship or a full-time job."));
    if (v("name").length < 2) return err.append(note("err", "Please enter your full name."));
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v("email"))) return err.append(note("err", "Please enter a valid email address."));
    if (!/^\+?[0-9][0-9 -]{7,14}$/.test(v("phone"))) return err.append(note("err", "Please enter a valid mobile number."));
    if (!st.cv) return err.append(note("err", "Please upload your CV. It helps us read your work."));
    if (!consent.checked) return err.append(note("err", "Please tick the consent box to continue."));
    btn.disabled = true; btn.textContent = "Submitting…";
    try {
      const b64 = await new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(String(r.result).replace(/^[^]*?;base64,/, "")); r.onerror = () => rej(new Error("Could not read that file.")); r.readAsDataURL(st.cv); });
      const out = await api("careersApply", { name: v("name"), email: v("email"), phone: v("phone"), city: v("city"), role, level, edu: v("edu"), org: v("org"), exp: v("exp"), why: v("why"), links: { li: v("li"), gh: v("gh"), pf: v("pf") }, cv: { name: st.cv.name, b64 }, consent: true, mkt: mkt.checked, hp: v("hp"), src: q.src || "" });
      if (out.resent) return root().replaceChildren(done(null, v("email")));
      if (out.link) store.set(out.link.split("t=")[1]);
      root().replaceChildren(done(out.link, v("email")));
    } catch (e) { err.append(note("err", e.message)); btn.disabled = false; btn.textContent = "Submit application"; }
  } } },
    h("fieldset", {}, h("legend", {}, "The role"), h("label", { class: "cr-f" }, h("span", {}, "Role", h("i", {}, " *")), sel), h("div", { class: "cr-f" }, h("span", {}, "Applying for", h("i", {}, " *")), lv)),
    h("fieldset", {}, h("legend", {}, "About you"), inp("name", "Full name", { req: 1, ac: "name", max: 80 }), inp("email", "Email", { req: 1, type: "email", ac: "email", max: 120 }), inp("phone", "Mobile number", { req: 1, type: "tel", ac: "tel", max: 20, ph: "+91 98765 43210" }), inp("city", "City", { ac: "address-level2", max: 60 }),
      inp("edu", "College, degree and year", { max: 120, ph: "e.g. NMIMS, B.Com, 2026" }), inp("org", "Current employer (if any)", { max: 120 }), inp("exp", "Years of experience", { max: 40, ph: "0 for freshers" })),
    h("fieldset", {}, h("legend", {}, "Your work"), h("label", { class: "cr-f" }, h("span", {}, "CV", h("i", {}, " *")), file, fnote), inp("li", "LinkedIn", { type: "url", max: 200, ph: "linkedin.com/in/you" }), inp("gh", "GitHub or project link", { type: "url", max: 200 }), inp("pf", "Portfolio, blog or published work", { type: "url", max: 200 }),
      inp("why", "In two lines: why this role?", { tag: "textarea", rows: 3, max: 600 })),
    h("div", { class: "cr-hp", "aria-hidden": "true" }, h("input", { id: "hp", tabindex: "-1", autocomplete: "off" })),
    h("label", { class: "cr-cons" }, consent, h("span", {}, "I agree that UpperCrust Wealth may store and process my details, CV and test results to assess my application, as set out in the ", h("a", { href: "#/privacy" }, "privacy notice"), ".")),
    h("label", { class: "cr-cons cr-opt" }, mkt, h("span", {}, "Optional: send me occasional learning tips and the date of the next internship season from UpperCrust Academy. You can say stop at any time.")),
    err, btn);
  return shell(h("a", { class: "cr-back", href: "#/careers" }, icon("left", 16), "All roles"), h("h1", { class: "cr-h1" }, "Apply to UCW Careers"), h("p", { class: "cr-lead" }, "It takes five minutes. Then you will get a private link to take the five stages at your own pace."), form);
}
function done(link, email) {
  const copy = h("button", { class: "btn ghost sm", type: "button", on: { click: async () => { try { await navigator.clipboard.writeText(link); copy.textContent = "Copied"; } catch { copy.textContent = "Select and copy"; } } } }, "Copy link");
  return shell(h("section", { class: "cr-done" }, h("span", { class: "cr-tick" }, icon("check", 34)), h("h1", { class: "cr-h1" }, link ? "Application received" : "You have already applied"),
    link ? h("p", { class: "cr-lead" }, "Thank you. Your private link is below. It is how you come back to take the stages and see your status.") : h("p", { class: "cr-lead" }, `We have emailed your link again to ${email}. Open it to continue where you left off.`),
    link ? h("div", { class: "cr-link-box" }, h("code", {}, link), copy) : null,
    link ? [h("a", { class: "btn primary", href: "#/careers/me" }, "Start Stage 1"), h("p", { class: "cr-sub" }, "We have also emailed this link to " + email + ". Keep it safe, and do not share it.")] : null,
    h("aside", { class: "cr-prep" }, h("small", {}, "While you are here"), h("strong", {}, "Warm up before Stage 1"), h("p", {}, "UpperCrust Academy is where students learn money, markets and advice. Try five quick practice questions, and make an account if you want to keep your progress."),
      h("div", { class: "cr-ra" }, h("a", { class: "btn ghost sm", href: AC("quiz/daily"), target: "_blank", rel: "noopener" }, "Try the Daily five"), h("a", { class: "btn ghost sm", href: AC("signin"), target: "_blank", rel: "noopener" }, "Create your Academy account")))));
}

/* ---------- your journey ---------- */
async function portal() {
  const t = tokenNow(), box = h("div", {}, spin("Opening your application…"));
  if (!t) return shell(h("h1", { class: "cr-h1" }, "Continue your application"), h("p", { class: "cr-lead" }, "Open the private link we emailed you. If you have not applied yet, start here."), h("a", { class: "btn primary", href: "#/careers/apply" }, "Apply now"));
  api("careersGet", { t }).then(v => clear(box).append(journey(v, t))).catch(e => clear(box).append(note("err", e.message), h("a", { class: "btn ghost", href: "#/careers" }, "Back")));
  return shell(box);
}
function journey(v, t, msg) {
  const next = v.stages.find(s => s.state === "open"), rules = h("div", { class: "cr-rules", hidden: true });
  const showRules = s => { rules.hidden = false; clear(rules).append(h("h3", {}, `Before you start Stage ${s.n}: ${s.name}`),
    h("ul", {}, h("li", {}, `You have ${s.mins} minutes. The clock starts when you press Begin and keeps running if you close the page.`), h("li", {}, "Your answers save as you go. If the page reloads, reopen your link and carry on within the time."),
      h("li", {}, "Do this on your own, without help or other tabs. We record when the page is left or text is pasted."), s.n === 5 ? h("li", {}, "Allow the camera and microphone when asked. If they are unavailable you can write your answers instead.") : h("li", {}, "There is no negative marking. Answer everything you can.")),
    h("div", { class: "cr-ra" }, h("button", { class: "btn primary", type: "button", on: { click: () => { try { if (!matchMedia("(pointer:coarse)").matches && s.n < 5) document.documentElement.requestFullscreen?.().catch(() => {}); } catch {} location.hash = `#/careers/test/${s.n}?t=${encodeURIComponent(t)}`; } } }, "Begin now"), h("button", { class: "btn ghost", type: "button", on: { click: () => { rules.hidden = true; } } }, "Not yet"))); rules.scrollIntoView?.({ behavior: "smooth", block: "center" }); };
  const list = h("ol", { class: "cr-path" }, v.stages.map(s => h("li", { class: s.state }, h("span", { class: "cr-pn" }, s.state === "done" ? icon("check", 18) : String(s.n)),
    h("div", {}, h("strong", {}, s.name), h("span", {}, s.blurb), h("em", {}, s.mins + " min")), s.state === "open" ? h("button", { class: "btn primary sm", type: "button", on: { click: () => showRules(s) } }, "Start") : s.state === "done" ? h("small", { class: "cr-ok" }, "Done") : h("small", { class: "cr-lk" }, icon("lock", 14)))));
  const open = ["applied", "testing"].includes(v.status);
  const pr = open && next && PREP[next.n] ? PREP[next.n](v.role) : null;
  const prep = pr ? h("aside", { class: "cr-prep" }, h("small", {}, "Prepare, at your own pace"), h("strong", {}, pr.t), h("p", {}, pr.d), h("a", { class: "btn ghost sm", href: pr.a, target: "_blank", rel: "noopener" }, pr.b)) : null;
  const closed = ["closed", "lapsed", "rejected"].includes(v.status);
  const after = open ? null : h("aside", { class: "cr-prep" }, h("small", {}, closed ? "Keep growing" : "While you wait"),
    h("strong", {}, closed ? "Build the skills and come back stronger" : "Make good use of the wait"),
    h("p", {}, closed ? "UpperCrust Academy has short lessons, practice and certificates in money, markets and advice. Many of our best applicants return after a season of practice." : "UpperCrust Academy has short lessons and daily practice in money, markets and advice. Five minutes a day adds up."),
    h("div", { class: "cr-ra" }, h("a", { class: "btn primary sm", href: AC(""), target: "_blank", rel: "noopener" }, "Explore the Academy"), h("a", { class: "btn ghost sm", href: AC("quiz/daily"), target: "_blank", rel: "noopener" }, "Try the Daily five")));
  return h("div", {}, msg ? note("ok", msg) : null, h("p", { class: "cr-kick" }, `${v.roleName} · ${v.levelName}`), h("h1", { class: "cr-h1" }, `Hello, ${String(v.name).split(" ")[0]}`),
    h("div", { class: "cr-status " + (open ? "" : v.status) }, h("b", {}, open ? "Where you stand" : "Status"), h("p", {}, v.text)),
    open ? list : h("ol", { class: "cr-path" }, v.stages.filter(s => s.state === "done").map(s => h("li", { class: "done" }, h("span", { class: "cr-pn" }, icon("check", 18)), h("div", {}, h("strong", {}, s.name), h("span", {}, "Completed"))))),
    rules, prep, after, h("p", { class: "cr-sub" }, "Keep this link private. Anyone who has it can open your application."));
}

/* ---------- a timed stage ---------- */
async function testPage(n) {
  const t = tokenNow(), wrap = h("div", { class: "cr-run" }, spin("Preparing your stage…"));
  if (!t) { location.hash = "#/careers/me"; return wrap; }
  api("careersStart", { t, stage: n }).then(r => { if (r.expired) { exitFs(); location.hash = "#/careers/me"; return; } clear(wrap).append(runner(n, t, r)); })
    .catch(e => clear(wrap).append(shell(note("err", e.message), h("a", { class: "btn primary", href: "#/careers/me" }, "Back to my application"))));
  return wrap;
}
const exitFs = () => { try { if (document.fullscreenElement) document.exitFullscreen(); } catch {} };

function runner(n, t, S) {
  const name = STAGES[n - 1][0], off = Date.now() - S.now, end = S.endsAt + off;
  const flags = { blur: 0, paste: 0, fs: 0, copy: 0 }, ans = { ...(S.saved || {}) }; delete ans._text; let text = (S.saved && S.saved._text) || "", cur = 0, busy = false, dirty = false, ended = false;
  const lsKey = `uc.cr.${n}.${t.slice(0, 12)}`; try { const L = JSON.parse(localStorage.getItem(lsKey) || "null"); if (L && L.end === S.endsAt) { Object.assign(ans, L.ans || {}); if (L.text && L.text.length > text.length) text = L.text; } } catch {}
  const clock = h("b", { class: "cr-clock", role: "timer", "aria-live": "off" }, "--:--"), body = h("div", { class: "cr-qbody" }), pal = h("div", { class: "cr-pal", role: "group", "aria-label": "Question palette" });
  const qlist = S.questions || [], flagged = new Set();
  const persist = () => { dirty = true; try { localStorage.setItem(lsKey, JSON.stringify({ end: S.endsAt, ans, text })); } catch {} };
  const save = async () => { if (!dirty || ended) return; dirty = false; try { await api("careersSave", { t, stage: n, answers: ans, text, flags }); } catch { dirty = true; } };
  const timer = setInterval(() => { const left = Math.max(0, end - Date.now()), m = Math.floor(left / 60000), s = Math.floor(left % 60000 / 1000); clock.textContent = `${m}:${String(s).padStart(2, "0")}`; clock.className = "cr-clock" + (left < 120000 ? " low" : ""); if (left <= 0 && !ended) submit(true); if (!document.querySelector(".cr-run")) stop(); }, 500);
  const autosave = setInterval(save, 15000);
  const onVis = () => { if (document.hidden && !ended) { flags.blur++; dirty = true; } };
  const onBlur = () => { if (!ended && !document.hidden) { flags.blur++; dirty = true; } };
  const onFs = () => { if (!document.fullscreenElement && !ended && flags.fs < 50 && n < 5 && !matchMedia("(pointer:coarse)").matches) { flags.fs++; dirty = true; warn.hidden = false; } };
  const onCopy = () => { flags.copy++; dirty = true; };
  document.addEventListener("visibilitychange", onVis); addEventListener("blur", onBlur); document.addEventListener("fullscreenchange", onFs); document.addEventListener("copy", onCopy);
  const stop = () => { clearInterval(timer); clearInterval(autosave); document.removeEventListener("visibilitychange", onVis); removeEventListener("blur", onBlur); document.removeEventListener("fullscreenchange", onFs); document.removeEventListener("copy", onCopy); };
  const warn = h("p", { class: "cr-warn", hidden: true }, "Please stay on this page and in full screen. Leaving is recorded for the reviewer.");
  const pasteHook = ev => { flags.paste++; dirty = true; };

  const answered = q => ans[q.id] !== undefined && ans[q.id] !== "";
  function drawPal() { clear(pal).append(...qlist.map((q, i) => h("button", { type: "button", class: (answered(q) ? "a " : "") + (flagged.has(i) ? "f " : "") + (i === cur ? "c" : ""), "aria-label": `Question ${i + 1}${answered(q) ? ", answered" : ""}`, on: { click: () => { cur = i; draw(); } } }, String(i + 1)))); }
  function draw() {
    clear(body);
    if (S.kind === "case") {
      const ta = h("textarea", { class: "cr-ta", rows: 16, placeholder: "Write your answer here…", "aria-label": "Your answer", maxlength: 8000, on: { input: () => { text = ta.value; count(); persist(); }, paste: pasteHook } }, text), cnt = h("small", { class: "cr-count" });
      const count = () => { const w = (text.trim().match(/\S+/g) || []).length; cnt.textContent = `${w} words · aim for ${S.minWords} to ${S.maxWords}`; cnt.className = "cr-count" + (w < S.minWords * .6 ? " low" : w > S.maxWords * 1.3 ? " high" : " ok"); }; count();
      body.append(h("div", { class: "cr-case" }, h("div", { class: "cr-brief" }, h("h2", {}, "The task"), brief(S.prompt)), h("div", {}, ta, cnt)));
    } else if (S.kind === "video") { body.append(videoUI()); }
    else { const q = qlist[cur]; body.append(h("div", { class: "cr-qc" }, h("p", { class: "cr-qn" }, `Question ${cur + 1} of ${qlist.length}`, q.t === "sjt" ? " · choose the MOST effective action" : ""), h("h2", { class: "cr-qt", "data-q": q.id }, q.p),
      q.t === "text" ? (() => { const ta = h("textarea", { class: "cr-ta", rows: 8, placeholder: "Write your answer here (aim for about 90 to 150 words)…", maxlength: 6000, on: { input: () => { ans[q.id] = ta.value; persist(); drawPal(); }, paste: pasteHook } }, ans[q.id] || ""); return ta; })()
        : h("div", { class: "cr-opts", role: "radiogroup" }, q.o.map((o, i) => h("button", { type: "button", role: "radio", "aria-checked": String(ans[q.id] === i), class: "cr-opt" + (ans[q.id] === i ? " on" : ""), on: { click: () => { ans[q.id] = i; persist(); draw(); } } }, h("b", {}, "ABCD"[i]), h("span", {}, o)))),
      h("div", { class: "cr-nav" }, h("button", { class: "btn ghost sm", type: "button", disabled: cur === 0, on: { click: () => { cur--; draw(); } } }, "Previous"),
        h("button", { class: "btn ghost sm", type: "button", on: { click: () => { flagged.has(cur) ? flagged.delete(cur) : flagged.add(cur); drawPal(); draw(); } } }, flagged.has(cur) ? "Unflag" : "Flag for review"),
        cur < qlist.length - 1 ? h("button", { class: "btn primary sm", type: "button", on: { click: () => { cur++; draw(); } } }, "Next") : h("button", { class: "btn primary sm", type: "button", on: { click: () => submit(false) } }, "Finish")))); }
    if (qlist.length) drawPal();
  }

  /* video: record in the browser, upload once. Falls back to writing. */
  let vid = null;
  function videoUI() {
    const wrapV = h("div", { class: "cr-vid" }), prompts = h("ol", { class: "cr-vp" }, (S.prompts || []).map(p => h("li", {}, p))), msg = h("p", { class: "cr-hint" }, "Press Start camera. You can record again if you are not happy. Maximum two minutes."), tb = h("textarea", { class: "cr-ta", rows: 7, placeholder: "No camera? Write your answers to the three prompts here (at least 60 words).", maxlength: 3000, on: { input: () => { text = tb.value; persist(); }, paste: pasteHook } }, text);
    const video = h("video", { class: "cr-video", playsinline: true, muted: true, autoplay: true }), actions = h("div", { class: "cr-ra" }); let stream = null, rec = null, chunks = [], tmr = null, t0 = 0;
    const off = () => { try { stream && stream.getTracks().forEach(x => x.stop()); } catch {} };
    const btns = (...b) => clear(actions).append(...b);
    const startCam = async () => { try { stream = await navigator.mediaDevices.getUserMedia({ video: { width: 640, height: 480, facingMode: "user" }, audio: true }); video.srcObject = stream; video.muted = true; video.play().catch(() => {}); msg.textContent = "Ready. Press Record and speak to the camera."; btns(h("button", { class: "btn primary", type: "button", on: { click: startRec } }, "Record")); } catch { msg.textContent = "The camera or microphone is not available. Please write your answers in the box below instead."; msg.className = "cr-hint bad"; btns(h("button", { class: "btn ghost", type: "button", on: { click: startCam } }, "Try again")); } };
    const startRec = () => { chunks = []; const types = ["video/webm;codecs=vp8,opus", "video/webm", "video/mp4"], mt = types.find(x => window.MediaRecorder && MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(x)) || ""; try { rec = new MediaRecorder(stream, { ...(mt ? { mimeType: mt } : {}), videoBitsPerSecond: 250000, audioBitsPerSecond: 40000 }); } catch { msg.textContent = "Recording is not supported on this browser. Please write your answers instead."; msg.className = "cr-hint bad"; return; }
      rec.ondataavailable = e => { if (e.data && e.data.size) chunks.push(e.data); }; rec.onstop = () => { clearInterval(tmr); const blob = new Blob(chunks, { type: rec.mimeType || "video/webm" }); vid = { blob, secs: Math.min(120, Math.round((Date.now() - t0) / 1000)) }; off(); video.srcObject = null; video.src = URL.createObjectURL(blob); video.muted = false; video.controls = true; msg.textContent = `Recorded ${vid.secs} seconds. Watch it, then submit, or record again.`; btns(h("button", { class: "btn ghost", type: "button", on: { click: () => { vid = null; video.controls = false; video.removeAttribute("src"); startCam(); } } }, "Record again")); };
      rec.start(1000); t0 = Date.now(); btns(h("button", { class: "btn primary", type: "button", on: { click: () => rec.state !== "inactive" && rec.stop() } }, "Stop")); tmr = setInterval(() => { const s = Math.round((Date.now() - t0) / 1000); msg.textContent = `Recording… ${s}s of 120s`; if (s >= 120 && rec.state !== "inactive") rec.stop(); }, 500); };
    btns(h("button", { class: "btn primary", type: "button", on: { click: startCam } }, "Start camera"));
    wrapV.append(h("div", { class: "cr-brief" }, h("h2", {}, "Say hello"), prompts), h("div", {}, video, msg, actions, h("details", { class: "cr-q" }, h("summary", {}, "No camera? Write instead"), tb)));
    wrapV._off = off; return wrapV;
  }
  const blobB64 = b => new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(String(r.result).replace(/^[^]*?;base64,/, "")); r.onerror = rej; r.readAsDataURL(b); });
  async function submit(auto) {
    if (busy) return; if (!auto) { const left = qlist.filter(q => !answered(q)).length; if (S.kind === "case" && (text.trim().match(/\S+/g) || []).length < 20 || S.kind === "video" && !vid && (text.trim().match(/\S+/g) || []).length < 60) { toastMsg(S.kind === "video" ? "Record your video or write at least 60 words first." : "Please write your answer first."); return; } if (left && !confirm(`${left} question${left === 1 ? "" : "s"} unanswered. Submit anyway?`)) return; }
    busy = true; ended = true; stop(); body.replaceChildren(spin("Submitting… please keep this page open."));
    try { const video = vid ? { b64: await blobB64(vid.blob), secs: vid.secs } : undefined; const r = await api("careersSubmit", { t, stage: n, answers: ans, text, flags, video }); try { localStorage.removeItem(lsKey); } catch {} exitFs();
      const msg = r.late ? "Time was up, so we marked what you had saved." : n < 5 ? `Stage ${n} submitted.` : "All stages complete. Thank you!"; clear(root()).append(shell(journey(r.view, t, msg))); }
    catch (e) { busy = false; ended = false; body.replaceChildren(note("err", e.message), h("button", { class: "btn primary", type: "button", on: { click: () => { stopAndRetry(); } } }, "Try again")); }
  }
  const stopAndRetry = () => location.reload();
  const toastMsg = m => { const x = h("p", { class: "cr-toast", role: "status" }, m); document.body.append(x); setTimeout(() => x.remove(), 3500); };
  draw();
  return h("div", { class: "cr-rw" }, h("header", { class: "cr-rbar" }, h("div", {}, h("small", {}, `Stage ${n} of 5`), h("strong", {}, name)), clock, S.kind === "case" || S.kind === "video" ? h("button", { class: "btn primary sm", type: "button", on: { click: () => submit(false) } }, "Submit") : null),
    warn, h("div", { class: "cr-rmain" + (qlist.length ? "" : " solo") }, body, qlist.length ? h("aside", { class: "cr-side" }, h("small", {}, "Questions"), pal, h("p", { class: "cr-key" }, h("span", { class: "a" }, "Answered"), h("span", { class: "f" }, "Flagged"))) : null));
}

/* The task text: paragraphs wrap; aligned tables of figures stay aligned and scroll sideways on a small screen. */
const brief = txt => h("div", { class: "cr-bt" }, String(txt).split(/\n\s*\n/).map(b => /\S {3,}\S/.test(b) ? h("pre", { class: "cr-tbl" }, b.replace(/^\n+|\s+$/g, "")) : h("p", {}, b.trim())));

/* ---------- mounting ---------- */
let rootEl = null; const root = () => rootEl;
export function mount(el) {
  rootEl = el; document.body.classList.add("cr-body");
  const go = async () => {
    const sub = (location.hash.replace(/^#\/careers\/?/, "").split("?")[0] || "").replace(/\/$/, ""), m = sub.match(/^test\/([1-5])$/);
    document.title = "UCW Careers · UpperCrust Wealth"; window.scrollTo(0, 0);
    if (!m) exitFs();
    let view;
    try { view = m ? await testPage(+m[1]) : sub === "apply" ? applyPage() : sub === "me" ? await portal() : landing(); } catch (e) { console.error(e); view = shell(note("err", "Something went wrong. Please reload.")); }
    el.replaceChildren(m && view.classList?.contains("cr-run") ? view : view);
  };
  addEventListener("hashchange", () => { if (/^#\/careers(\/|\?|$)/.test(location.hash)) go(); else location.reload(); });
  go();
}
