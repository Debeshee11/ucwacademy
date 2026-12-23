/* Careers: the public application journey. Works without any sign-in. Each candidate gets a private link; everything is marked on the server.
   Pages: #/careers (roles), #/careers/apply, #/careers/me (your journey), #/careers/test/N (a timed stage). */
import { h, clear, icon } from "./dom.js";
import { fns, backend } from "./fb.js";
import { CONTACT_EMAIL } from "./config.js";

const ROLES = [
  { id: "er", name: "Equity Research", ic: "trend", line: "Read companies, build models, write notes people act on.", skills: "Financial statements, valuation, clear writing" },
  { id: "bd", name: "Business Development", ic: "team", line: "Open doors, build partnerships and grow the client base.", skills: "Outreach, pipeline maths, persuasion with integrity" },
  { id: "rm", name: "Relationship Manager", ic: "user", line: "Plan money with families and look after their long-term goals.", skills: "Client planning, products, ethics and communication" },
  { id: "ai", name: "AI Engineer", ic: "bolt", line: "Build the models and tools that make advice faster and safer.", skills: "Python, data, LLM systems, evaluation" },
  { id: "da", name: "Data Analyst", ic: "search", line: "Turn client and market data into answers the team can act on.", skills: "Excel, SQL, statistics, clear charts" }
];
/* Only these positions take applications right now (the server checks again). */
const OPEN = { er: ["intern", "job"], rm: ["intern", "job"], da: ["job"] };
const TASKS = {
  rm: { id: "rm_scenario", p: "A 55-year-old client calls, worried after a 12% market fall, and wants to withdraw all her mutual fund investments. What would you say to her?", min: 100, max: 300 },
  er: { id: "er_case", p: "Pick one listed Indian company you follow. In under 250 words: what does it do, what is one number from its last annual report that matters most, and would you buy, hold or avoid it, and why?", min: 150, max: 250 },
  da: { id: "da_case", p: "A manager gives you a sheet of 2,000 client transactions (date, client, amount, category). In under 250 words: how would you check it is clean, what is the first question you would answer from it, and what chart would you show the manager?", min: 150, max: 250 }
};
const STORIES = [
  { id: "s1", p: "Describe a project or task you started on your own, without being told to.", min: 80, max: 300 },
  { id: "s3", p: "Tell us about a risk you took. What did you get from it?", min: 80, max: 300 },
  { id: "s4", p: "What have you changed in your life after an experience, a realisation, a book or a mentor?", min: 80, max: 300 }
];
const wc = t => (String(t || "").trim().match(/[\p{L}\p{N}'’%.-]+/gu) || []).length;
const HOME = ["vadodara", "baroda"];
const iso = d => d.toISOString().slice(0, 10);
/* The same rules as the server, for an instant answer. The server decides. */
function checkLocal(level, a) {
  const city = String(a.city || "").trim().toLowerCase(), now = Date.now(), day = 864e5;
  if (!HOME.some(c => city.includes(c)) && a.relocate !== "yes") return "This role is based in Vadodara and needs you to be there, so we cannot take it forward unless you can relocate.";
  const gy = Number(a.gradYear); if (!(gy >= 2024 && gy <= 2027)) return "We are looking for graduates of 2024 to 2027 for this role.";
  if (a.office !== "yes") return "This role works from our Vadodara office on set days, so we cannot take it forward without that commitment.";
  if (level === "intern") { const f = Date.parse(a.from), t = Date.parse(a.to);
    if (!(f >= now - day) || !(t > f) || (t - f) / (7 * day) < 7.85) return "The internship must run at least 8 weeks, with a clear start and end date.";
    if (!(Number(a.hours) >= 40 && Number(a.hours) <= 60)) return "The internship is full-time, at least 40 hours a week."; }
  else if (!(Date.parse(a.join) >= now - day)) return "Please enter your earliest joining date, today or later.";
  return "";
}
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
  const cards = ROLES.filter(r => OPEN[r.id]).map(r => h("article", { class: "cr-role" },
    h("span", { class: "cr-ric" }, icon(r.ic, 26)), h("h3", {}, r.name), h("p", {}, r.line), h("small", {}, r.skills),
    h("div", { class: "cr-ra" }, (OPEN[r.id] || []).map((l, i) => h("a", { class: "btn " + (i ? "ghost" : "primary") + " sm", href: `#/careers/apply?role=${r.id}&level=${l}` }, LEVELS[l] === "Internship" ? "Internship" : "Full-time")))));
  const steps = STAGES.map((s, i) => h("li", {}, h("b", {}, String(i + 1)), h("div", {}, h("strong", {}, s[0]), h("span", {}, s[1])), h("em", {}, s[2] + " min")));
  const faq = [["How long does it take?", "About two hours in total. You do not have to do it in one sitting. Each stage is timed once you start it, and you can take the next stage whenever you are ready."],
    ["Will I hear back?", "Yes. Every application gets an acknowledgement, a status you can check at any time with your private link, and a decision within 7 days of finishing your last stage."],
    ["Is it fair?", "Everyone for the same role gets the same kind of questions, marked the same way, on our servers. People read the work samples and videos of shortlisted candidates."],
    ["What do I need?", "A phone or laptop, a stable connection, your CV (PDF or Word), and for the last stage a camera and microphone. If your camera does not work you can write your answers instead."],
    ["Can I use help or the internet?", "Please do the stages on your own, without help. We note when a page is left or text is pasted, and a person reviews anything unusual before it affects you."]]
    .map(([q, a]) => h("details", { class: "cr-q" }, h("summary", {}, q), h("p", {}, a)));
  return shell(
    h("section", { class: "cr-hero" }, h("p", { class: "cr-kick" }, "UpperCrust Wealth · Careers"), h("h1", {}, "Build your career with us. Every application gets an answer."),
      h("p", { class: "cr-lead" }, "Equity research, relationship management and data analysis, for interns and full-time hires. A short application, then five timed stages, a clear status, and a decision from a real person."),
      h("a", { class: "btn primary", href: "#/careers/apply" }, "Apply now"), h("a", { class: "cr-link", href: "#/careers/me" }, "Already applied? Continue")),
    h("section", {}, h("h2", { class: "cr-h" }, "Open roles"), h("div", { class: "cr-roles" }, cards)),
    h("section", {}, h("h2", { class: "cr-h" }, "How it works"), h("ol", { class: "cr-steps" }, steps), h("p", { class: "cr-sub" }, "Then we review everything, shortlist, and invite people to interviews.")),
    h("section", { class: "cr-acad" }, h("div", {}, h("small", {}, "From UpperCrust Academy"), h("h2", { class: "cr-h" }, "Prepare while you apply"), h("p", { class: "cr-sub" }, "UCW Careers is run by UpperCrust Academy, where students learn money, markets and advice through short lessons, daily practice and NISM exam prep. Using it is your choice and has no effect on your application.")),
      h("a", { class: "btn ghost", href: AC("practice"), target: "_blank", rel: "noopener" }, "See the Academy")),
    h("section", {}, h("h2", { class: "cr-h" }, "Questions"), h("div", {}, faq)));
}

/* ---------- apply: four short steps ---------- */
const DRAFT = "uc.apply";
function applyPage() {
  const q = qs(); let draft = {}; try { draft = JSON.parse(localStorage.getItem(DRAFT) || "{}"); } catch {}
  const v = draft.v || {};
  if (OPEN[q.role]) { v.role = q.role; v.level = OPEN[q.role].includes(q.level) ? q.level : OPEN[q.role][0]; }
  const t0 = Date.now() - (draft.secs || 0) * 1000, pasted = new Set(draft.pasted || []);
  let step = 1, cv = null;
  const save = () => { try { localStorage.setItem(DRAFT, JSON.stringify({ v, pasted: [...pasted], secs: Math.round((Date.now() - t0) / 1000) })); } catch {} };
  const err = h("div", {}), body = h("div", {}), bar = h("div", { class: "cr-prog" });
  const NAMES = ["Eligibility", "About you", "Your story", "Submit"];
  const paint = () => { bar.replaceChildren(...NAMES.map((n, i) => h("span", { class: i + 1 === step ? "on" : i + 1 < step ? "ok" : "" }, `${i + 1}. ${n}`)), h("small", { class: "cr-left" }, `About ${[2, 2, 6, 1][step - 1]} min left · saved on this device as you type`)); };
  const field = (id, label, o = {}) => { const el = h(o.tag || "input", { id, type: o.type || "text", autocomplete: o.ac || "off", maxlength: o.max || 120, placeholder: o.ph || "", ...(o.rows ? { rows: o.rows } : {}), ...(o.min ? { min: o.min } : {}) }); el.value = v[id] || ""; el.addEventListener("input", () => { v[id] = el.value; save(); if (o.on) o.on(el); }); return h("label", { class: "cr-f" }, h("span", {}, label, o.req ? h("i", {}, " *") : null), el); };
  const choice = (id, label, opts) => { const wrap = h("div", { class: "cr-seg", id, tabindex: "-1", role: "radiogroup", "aria-label": label }); const draw = () => wrap.replaceChildren(...opts.map(([k, t]) => h("button", { type: "button", role: "radio", "aria-checked": String(v[id] === k), class: v[id] === k ? "on" : "", on: { click: () => { v[id] = k; save(); draw(); if (id === "city") return; render(); } } }, t))); draw(); return h("div", { class: "cr-f" }, h("span", {}, label, h("i", {}, " *")), wrap); };
  const select = (id, label, opts) => { const el = h("select", { id }, h("option", { value: "" }, "Choose"), opts.map(([k, t]) => h("option", { value: k }, t))); el.value = v[id] || ""; el.addEventListener("change", () => { v[id] = el.value; save(); }); return h("label", { class: "cr-f" }, h("span", {}, label, h("i", {}, " *")), el); };
  const notMatch = msg => h("section", { class: "cr-done" }, h("h1", { class: "cr-h1" }, "Thank you for your interest"), h("p", { class: "cr-lead" }, msg), h("p", { class: "cr-sub" }, "This is only about this opening, not about you. We hope to see you again when another one fits."), h("a", { class: "btn primary", href: "#/careers" }, "See open roles"));
  const dictate = (ta, id) => { const SR = window.SpeechRecognition || window.webkitSpeechRecognition; if (!SR) return null; let r = null; const b = h("button", { type: "button", class: "btn ghost sm" }, "Speak instead");
    b.addEventListener("click", () => { if (r) { r.stop(); return; } r = new SR(); r.lang = "en-IN"; r.continuous = true; r.interimResults = false; r.onresult = e => { for (let i = e.resultIndex; i < e.results.length; i++) if (e.results[i].isFinal) { ta.value = (ta.value + " " + e.results[i][0].transcript).trim(); ta.dispatchEvent(new Event("input")); } }; r.onend = () => { r = null; b.textContent = "Speak instead"; }; try { r.start(); b.textContent = "Stop"; } catch { r = null; } }); return b; };
  const essay = (o) => { const ta = h("textarea", { id: o.id, rows: 6, maxlength: 2400, "aria-label": o.p }), cnt = h("small", { class: "cr-hint" }); ta.value = v[o.id] || "";
    const upd = () => { const n = wc(ta.value); cnt.textContent = `${n} words · write ${o.min} to ${o.max}`; cnt.className = "cr-hint " + (n >= o.min && n <= o.max ? "ok" : ""); };
    ta.addEventListener("input", () => { v[o.id] = ta.value; upd(); save(); }); ta.addEventListener("paste", () => { pasted.add(o.id); save(); }); upd();
    return h("label", { class: "cr-f" }, h("span", {}, o.p, h("i", {}, " *")), ta, h("div", { class: "cr-ess" }, cnt, dictate(ta, o.id))); };
  const s1 = () => { const lv = OPEN[v.role] || [], home = HOME.some(c => String(v.city || "").trim().toLowerCase().includes(c));
    return [
      h("fieldset", {}, h("legend", {}, "The role"),
        h("label", { class: "cr-f" }, h("span", {}, "Role", h("i", {}, " *")), (() => { const sel = h("select", { id: "role" }, h("option", { value: "" }, "Choose a role"), ROLES.filter(r => OPEN[r.id]).map(r => h("option", { value: r.id }, r.name))); sel.value = v.role || ""; sel.addEventListener("change", () => { v.role = sel.value; v.level = (OPEN[v.role] || [])[0] || ""; save(); render(); }); return sel; })()),
        lv.length > 1 ? choice("level", "Applying for", lv.map(k => [k, LEVELS[k]])) : lv.length ? h("p", { class: "small" }, `${LEVELS[lv[0]]} · Vadodara office`) : null),
      h("fieldset", {}, h("legend", {}, "A quick check (about a minute)"),
        field("city", "Which city do you live in now?", { req: 1, max: 60, ac: "address-level2", on: () => { const h2 = HOME.some(c => String(v.city || "").trim().toLowerCase().includes(c)); if (h2 !== home) render(); } }),
        v.city && !home ? choice("relocate", "Are you willing to relocate to Vadodara?", [["yes", "Yes"], ["no", "No"]]) : null,
        select("gradYear", "Graduation year (expected or completed)", [["2024", "2024"], ["2025", "2025"], ["2026", "2026"], ["2027", "2027"], ["0", "Another year"]]),
        v.level === "intern" ? [field("from", "Available from", { req: 1, type: "date", min: iso(new Date()) }), field("to", "Available until", { req: 1, type: "date", min: v.from || iso(new Date()) }), field("hours", "Hours per week you can commit (at least 40)", { req: 1, type: "number", max: 3 })] : null,
        v.level === "job" ? [field("join", "Earliest joining date", { req: 1, type: "date", min: iso(new Date()) }), select("exp", "Total work experience, including internships", [["0", "None"], ["u6", "Under 6 months"], ["6-12", "6 to 12 months"], ["1-2", "1 to 2 years"], ["2-3", "2 to 3 years"], ["3+", "3 years or more"]])] : null,
        choice("office", "This role is based at our Vadodara office on set office days. Can you commit to that?", [["yes", "Yes"], ["no", "No"]]),
        field("certs", "Certifications, if any (NISM, CFA, CA…)", { max: 80 }))]; };
  const s2 = () => { const file = h("input", { type: "file", id: "cv", accept: ".pdf,.doc,.docx,application/pdf", class: "cr-file" }), fn = h("small", { class: "cr-hint" }, cv ? cv.name : "PDF or Word, up to 4 MB.");
    file.addEventListener("change", () => { const f = file.files[0]; cv = null; if (!f) return; if (f.size > 4 * 1024 * 1024) { fn.textContent = "That file is larger than 4 MB. Please compress it."; fn.className = "cr-hint bad"; file.value = ""; return; } fn.className = "cr-hint ok"; fn.textContent = `${f.name} (${Math.round(f.size / 1024)} KB)`; cv = f; });
    return [h("fieldset", {}, h("legend", {}, "About you"), field("name", "Full name", { req: 1, ac: "name", max: 80 }), field("email", "Email", { req: 1, type: "email", ac: "email" }), field("phone", "Mobile number", { req: 1, type: "tel", ac: "tel", max: 20, ph: "+91 98765 43210" }), field("edu", "College, degree and year", { max: 120, ph: "e.g. MS University, B.Com, 2026" }), field("org", "Current employer (if any)", { max: 120 }), v.level === "job" ? field("payLast", "Last monthly pay in ₹ (0 if you have not worked yet)", { req: 1, type: "number", max: 8, ph: "e.g. 25000" }) : null, field("payExp", v.level === "job" ? "Expected monthly pay in ₹" : "Expected monthly stipend in ₹", { req: 1, type: "number", max: 8, ph: "e.g. 30000" })),
      h("fieldset", {}, h("legend", {}, "Your work"), h("label", { class: "cr-f" }, h("span", {}, "CV", h("i", {}, " *")), file, fn), field("li", "LinkedIn", { type: "url", max: 200, ph: "linkedin.com/in/you" }), field("gh", "GitHub, portfolio or published work", { type: "url", max: 200 }))]; };
  const s3 = () => [h("fieldset", {}, h("legend", {}, "Your story"), h("p", { class: "small" }, "There are no right answers. Write in your own words; you can speak instead of typing."), STORIES.map(essay)), h("fieldset", {}, h("legend", {}, "A short task for " + (ROLES.find(r => r.id === v.role) || {}).name), essay(TASKS[v.role]))];
  const consent = h("input", { type: "checkbox", id: "consent" }), mkt = h("input", { type: "checkbox", id: "mkt" }), hp = h("input", { id: "hp", tabindex: "-1", autocomplete: "off" });
  const s4 = () => [h("fieldset", {}, h("legend", {}, "Consent"),
    h("label", { class: "cr-cons" }, consent, h("span", {}, "I agree that UpperCrust Wealth may store and process my details, CV and answers to assess my application, keep them for 12 months, and contact me about this application. I can ask for deletion any time by emailing ", h("a", { href: "mailto:" + CONTACT_EMAIL }, CONTACT_EMAIL), ". See the ", h("a", { href: "#/privacy" }, "privacy notice"), ".")),
    h("label", { class: "cr-cons cr-opt" }, mkt, h("span", {}, "Optional: send me occasional learning tips and the date of the next internship season from UpperCrust Academy. You can say stop at any time.")),
    h("div", { class: "cr-hp", "aria-hidden": "true" }, hp))];
  const btn = h("button", { class: "btn primary", type: "button" }), back = h("button", { class: "btn ghost", type: "button", on: { click: () => { step--; clear(err); render(); } } }, "Back");
  const bad = (m, id) => { body.querySelectorAll(".cr-bad").forEach(x => x.classList.remove("cr-bad")); const el = id && body.querySelector("#" + id); if (el) { (el.closest(".cr-f") || el).classList.add("cr-bad"); el.scrollIntoView?.({ block: "center", behavior: "smooth" }); el.focus?.({ preventScroll: true }); } else err.scrollIntoView({ block: "center" }); clear(err).append(note("err", m)); return false; };
  const valid = () => {
    if (step === 1) {
      if (!OPEN[v.role]) return bad("Please choose a role.", "role");
      const need = [["city", v.city], ["gradYear", v.gradYear], ...(v.level === "intern" ? [["from", v.from], ["to", v.to], ["hours", v.hours]] : [["join", v.join], ["exp", v.exp]])];
      const miss = need.find(([, x]) => !x); if (miss) return bad("Please answer the highlighted question.", miss[0]);
      if (!HOME.some(c => String(v.city || "").trim().toLowerCase().includes(c)) && !v.relocate) return bad("Please tell us if you are willing to relocate to Vadodara.", "city");
      if (!v.office) return bad("Please tell us if you can commit to the office days.", "office");
      const m = checkLocal(v.level, { city: v.city, relocate: v.relocate, gradYear: v.gradYear, office: v.office, from: v.from, to: v.to, hours: v.hours, join: v.join });
      if (m) { body.replaceChildren(notMatch(m)); bar.replaceChildren(); btn.remove(); back.remove(); return false; }
    }
    if (step === 2) {
      if ((v.name || "").trim().length < 2) return bad("Please enter your full name.", "name");
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(v.email || "")) return bad("Please enter a valid email address.", "email");
      if (!/^\+?[0-9][0-9 -]{7,14}$/.test(v.phone || "")) return bad("Please enter a valid mobile number, for example +91 98765 43210.", "phone");
      if (!(Number(v.payExp) > 0)) return bad(v.level === "intern" ? "Please tell us the monthly stipend you expect." : "Please tell us the monthly pay you expect.", "payExp");
      if (!cv) return bad("Please upload your CV (PDF or Word, up to 4 MB). It helps us read your work.", "cv");
    }
    if (step === 3) for (const o of STORIES.concat(TASKS[v.role])) { const n = wc(v[o.id]); if (n < o.min || n > o.max) return bad(n < o.min ? `Please write at least ${o.min} words here. You have ${n}.` : `Please keep this under ${o.max} words. You have ${n}.`, o.id); }
    return true; };
  const submit = async () => { if (!consent.checked) return bad("Please tick the consent box to submit.", "consent"); btn.disabled = true; btn.textContent = "Submitting…";
    try { const b64 = await new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(String(r.result).replace(/^[^]*?;base64,/, "")); r.onerror = () => rej(new Error("Could not read that file.")); r.readAsDataURL(cv); });
      const say = {}; STORIES.concat(TASKS[v.role]).forEach(o => say[o.id] = v[o.id]);
      const out = await api("careersApply", { name: v.name, email: v.email, phone: v.phone, city: v.city, role: v.role, level: v.level, edu: v.edu, org: v.org, links: { li: v.li, gh: v.gh }, cv: { name: cv.name, b64 }, consent: true, mkt: mkt.checked, pay: { last: v.payLast, exp: v.payExp }, hp: hp.value, src: q.src || "",
        el: { city: v.city, relocate: v.relocate, gradYear: v.gradYear, office: v.office, from: v.from, to: v.to, hours: v.hours, join: v.join, exp: v.exp, certs: v.certs }, say, pasted: [...pasted], secs: Math.round((Date.now() - t0) / 1000) });
      if (out.notMatch) { body.replaceChildren(notMatch(out.message)); bar.replaceChildren(); btn.remove(); back.remove(); return; }
      try { localStorage.removeItem(DRAFT); } catch {}
      if (out.resent) return root().replaceChildren(done(null, v.email));
      if (out.link) store.set(out.link.split("t=")[1]);
      root().replaceChildren(done(out.link, v.email, out.refNo));
    } catch (e) { bad(e.message); btn.disabled = false; btn.textContent = "Submit application"; } };
  btn.addEventListener("click", () => { clear(err); if (step === 4) return submit(); if (valid()) { step++; render(); window.scrollTo(0, 0); } });
  function render() { paint(); back.hidden = step === 1; btn.textContent = step === 4 ? "Submit application" : "Continue"; body.replaceChildren(...[s1, s2, s3, s4][step - 1]()); }
  render();
  return shell(h("a", { class: "cr-back", href: "#/careers" }, icon("left", 16), "All roles"), h("h1", { class: "cr-h1" }, "Apply to UpperCrust"), h("p", { class: "cr-lead" }, "Four short steps, about ten minutes. Your answers are saved on this device as you go."), bar, h("form", { class: "cr-form", novalidate: true, on: { submit: e => e.preventDefault(), keydown: e => { if (e.key === "Enter" && e.target.tagName === "INPUT" && e.target.type !== "checkbox" && e.target.type !== "file") { e.preventDefault(); btn.click(); } } } }, body, err, h("div", { class: "cr-nav" }, back, btn)));
}
function done(link, email, ref) {
  const copy = h("button", { class: "btn ghost sm", type: "button", on: { click: async () => { try { await navigator.clipboard.writeText(link); copy.textContent = "Copied"; } catch { copy.textContent = "Select and copy"; } } } }, "Copy link");
  return shell(h("section", { class: "cr-done" }, h("span", { class: "cr-tick" }, icon("check", 34)), h("h1", { class: "cr-h1" }, link ? "Application received" : "You have already applied"), ref ? h("p", { class: "cr-sub" }, "Your reference: ", h("b", {}, ref)) : null,
    link ? h("p", { class: "cr-lead" }, "Thank you. Your private link is below. It is how you come back to take the stages and see your status.") : h("p", { class: "cr-lead" }, `We have emailed your link again to ${email}. Open it to continue where you left off.`),
    link ? h("div", { class: "cr-link-box" }, h("code", {}, link), copy) : null,
    link ? h("ol", { class: "cr-next" }, h("li", {}, h("b", {}, "Take the five stages. "), "Do them today or over a few days. Each stage is timed only once you press Begin."), h("li", {}, h("b", {}, "We review within a week. "), "Our team reads your form, your stage scores and your video together."), h("li", {}, h("b", {}, "You hear from us either way. "), "By email, and on your private page.")) : null,
    link ? [h("a", { class: "btn primary", href: "#/careers/me" }, "Start Stage 1"), h("p", { class: "cr-sub" }, "We have also emailed this link to " + email + ". Keep it safe, and do not share it.")] : null,
    h("aside", { class: "cr-prep" }, h("small", {}, "While you are here"), h("strong", {}, "Warm up before Stage 1"), h("p", {}, "UpperCrust Academy is where students learn money, markets and advice. Try five quick practice questions, and make an account if you want to keep your progress."),
      h("div", { class: "cr-ra" }, h("a", { class: "btn ghost sm", href: AC("quiz/daily"), target: "_blank", rel: "noopener" }, "Try the Daily five"), h("a", { class: "btn ghost sm", href: AC("signin"), target: "_blank", rel: "noopener" }, "Create your Academy account")))));
}

/* ---------- your journey ---------- */
async function portal() {
  const t = tokenNow(), box = h("div", {}, spin("Opening your application…"));
  if (!t) return shell(h("h1", { class: "cr-h1" }, "Continue your application"), h("p", { class: "cr-lead" }, "Open the private link we emailed you. If you have not applied yet, start here."), h("a", { class: "btn primary", href: "#/careers/apply" }, "Apply now"));
  api("careersGet", { t }).then(v => { let fl = ""; try { fl = sessionStorage.getItem("crFlash") || ""; sessionStorage.removeItem("crFlash"); } catch {} clear(box).append(journey(v, t, fl || undefined)); }).catch(e => clear(box).append(note("err", e.message), h("a", { class: "btn ghost", href: "#/careers" }, "Back")));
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
  const cvBox = v.cvMissing && ["applied", "testing", "tested"].includes(v.status) ? (() => { const f = h("input", { type: "file", accept: ".pdf,.doc,.docx,application/pdf", class: "cr-file" }), m = h("small", { class: "cr-hint" }, "PDF or Word, up to 4 MB.");
    f.addEventListener("change", async () => { const file = f.files[0]; if (!file) return; if (file.size > 4 * 1024 * 1024) { m.textContent = "That file is larger than 4 MB. Please compress it."; m.className = "cr-hint bad"; return; } m.className = "cr-hint"; m.textContent = "Uploading…";
      try { const b64 = await new Promise((res, rej) => { const r = new FileReader(); r.onload = () => res(String(r.result).replace(/^[^]*?;base64,/, "")); r.onerror = () => rej(new Error("Could not read that file.")); r.readAsDataURL(file); }); await api("careersAttachCv", { t, cv: { name: file.name, b64 } }); v.cvMissing = false; root().replaceChildren(shell(journey(v, t, "Thank you, your CV is saved."))); } catch (e) { m.className = "cr-hint bad"; m.textContent = e.message; } });
    return h("aside", { class: "cr-prep" }, h("small", {}, "One thing missing"), h("strong", {}, "Add your CV"), h("p", {}, "Your CV did not reach us. Add it here and we will have everything we need."), f, m); })() : null;
  return h("div", {}, msg ? note("ok", msg) : null, cvBox, h("p", { class: "cr-kick" }, `${v.roleName} · ${v.levelName}`), h("h1", { class: "cr-h1" }, `Hello, ${String(v.name).split(" ")[0]}`),
    h("div", { class: "cr-status " + (open ? "" : v.status) }, h("b", {}, open ? "Where you stand" : "Status"), h("p", {}, v.text)),
    open ? list : h("ol", { class: "cr-path" }, v.stages.filter(s => s.state === "done").map(s => h("li", { class: "done" }, h("span", { class: "cr-pn" }, icon("check", 18)), h("div", {}, h("strong", {}, s.name), h("span", {}, "Completed"))))),
    rules, prep, after, h("p", { class: "cr-sub" }, "Keep this link private. Anyone who has it can open your application."));
}

/* ---------- a timed stage ---------- */
async function testPage(n) {
  const t = tokenNow(), wrap = h("div", { class: "cr-run" }, spin("Preparing your stage…"));
  if (!t) { location.hash = "#/careers/me"; return wrap; }
  api("careersStart", { t, stage: n }).then(r => { if (r.expired) { exitFs(); try { sessionStorage.setItem("crFlash", "Time was up on Stage " + n + ", so we marked the answers you had saved."); } catch {} location.hash = "#/careers/me"; return; } clear(wrap).append(runner(n, t, r)); })
    .catch(e => { const id = String(t).split(".")[0], subj = encodeURIComponent(`Assessment problem, stage ${n}`), body = encodeURIComponent(`Hello,\n\nI had a problem in Stage ${n}.\nMessage shown: ${e.message}\nApplication id: ${id}\nBrowser: ${navigator.userAgent}\n\nPlease help.`);
      clear(wrap).append(shell(note("err", e.message), h("p", { class: "cr-sub" }, "If this keeps happening, it is on our side. Tell us and we will reset your stage."), h("div", { class: "cr-ra" }, h("a", { class: "btn primary", href: "#/careers/me" }, "Back to my application"), h("a", { class: "btn ghost", href: `mailto:${CONTACT_EMAIL}?subject=${subj}&body=${body}` }, "Tell us about the problem")))); });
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
    busy = true; ended = true; stop(); await send();
  }
  /* sending is retried on this same page, so a recorded video is never lost to a reload */
  async function send() {
    body.replaceChildren(spin("Submitting… please keep this page open."));
    try { const video = vid ? { b64: await blobB64(vid.blob), secs: vid.secs } : undefined; const r = await api("careersSubmit", { t, stage: n, answers: ans, text, flags, video }); try { localStorage.removeItem(lsKey); } catch {} exitFs();
      const msg = r.late ? "Time was up, so we marked what you had saved." : n < 5 ? `Stage ${n} submitted.` : "All stages complete. Thank you!"; clear(root()).append(shell(journey(r.view, t, msg))); }
    catch (e) { body.replaceChildren(note("err", e.message), h("p", { class: "small" }, vid ? "Your recording is still on this page. Do not close it. Check your internet connection, then press Try again." : "Your answers are saved. Check your internet connection, then press Try again."), h("div", { class: "cr-ra" }, h("button", { class: "btn primary", type: "button", on: { click: () => send() } }, "Try again"))); }
  }
  const toastMsg = m => { const x = h("p", { class: "cr-toast", role: "status" }, m); document.body.append(x); setTimeout(() => x.remove(), 3500); };
  if ((S.kind === "mcq" || S.kind === "apt" || S.kind === "tech" || S.kind === "beh") && !qlist.length) throw new Error("This stage has no questions yet. Your timer has not been used up. Please tell us.");
  draw();
  if (S.restarted) toastMsg("Your earlier attempt had no answers, so we started this stage again with a full clock.");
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
