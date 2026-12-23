/* Careers admin: the pipeline. Every application, its scores, the CV, the video, and one-click decisions that email the candidate.
   Only the administrator can load any of this; the backend checks. */
import { h, clear } from "./dom.js";
import { widePage } from "./ui.js";
import { fns } from "./fb.js";

const ROLES = { er: "Equity Research", bd: "Business Development", rm: "Relationship Manager", ai: "AI Engineer", da: "Data Analyst" }, LEVELS = { intern: "Internship", job: "Job" };
const STAGES = ["Aptitude", "Role knowledge", "Work sample", "Behaviour", "Video"];
const STATUS = { applied: "Applied", testing: "Testing", tested: "Tests done", shortlisted: "Shortlisted", interview: "Interview", offer: "Offer", hold: "On hold", rejected: "Rejected", closed: "Knocked out", lapsed: "Lapsed" };
const call = async (name, data) => { const f = fns(); if (!f) throw new Error("Backend not reachable."); try { return (await f.httpsCallable(name)(data || {})).data; } catch (e) { throw new Error(/permission/.test(e?.code || "") ? "Only the administrator can see this." : e.message || "Failed."); } };
const when = t => t ? new Date(t).toLocaleDateString("en-IN", { day: "numeric", month: "short" }) : "";
const ago = t => { const d = Math.floor((Date.now() - t) / 86400e3); return d <= 0 ? "today" : d === 1 ? "1 day ago" : d + " days ago"; };
const tile = (v, l, cls) => h("div", { class: "ca-tile " + (cls || "") }, h("b", {}, String(v)), h("span", {}, l));
const pill = s => h("span", { class: "ca-pill " + s }, STATUS[s] || s);


/* ---------- judging aids: all figures come from the server (careers_insight.js) ---------- */
const EXP = { "0": "None", u6: "Under 6 months", "6-12": "6 to 12 months", "1-2": "1 to 2 years", "2-3": "2 to 3 years", "3+": "3 years or more" };
const dt = t => t ? new Date(t).toLocaleString("en-IN", { day: "numeric", month: "short", year: "numeric", hour: "numeric", minute: "2-digit" }) : "";
const mmss = n => n ? `${Math.floor(n / 60)} min ${String(n % 60).padStart(2, "0")} s` : "";
const bar = (label, n, max, right, cls) => h("div", { class: "ca-bar" }, h("span", { class: "ca-bl" }, label), h("span", { class: "ca-bt" }, h("i", { class: cls || "", style: `width:${max ? Math.max(2, Math.round((n / max) * 100)) : 0}%` })), h("span", { class: "ca-bn" }, right == null ? String(n) : right));
const money = n => n == null || !Number.isFinite(n) ? "–" : "₹" + Number(n).toLocaleString("en-IN");
function insightsPanel(i) {
  if (!i || !i.total) return h("p", { class: "small mute" }, "Insights appear once the first application arrives.");
  const split = (title, xs, note) => h("div", { class: "ca-ins" }, h("h4", {}, title), note ? h("small", { class: "mute" }, note) : null, xs.length ? xs.map(x => bar(x.k, x.n, xs[0].n, `${x.n}${x.fit != null ? ` · fit ${x.fit}` : ""}${x.short ? ` · ${x.short} short.` : ""}`)) : h("small", { class: "mute" }, "No data yet"));
  const tiles = h("div", { class: "ca-tiles" }, tile(i.avgFit ?? "–", "average application fit (0 to 100)"), tile(i.avgComp ?? "–", "average test score"), tile(i.medianSecs ? mmss(i.medianSecs) : "–", "median time to fill the form"), tile(i.waiting, "tests done, waiting for you", i.waiting ? "bad" : ""), tile(i.stuck, "applied, never started the tests (3+ days)", i.stuck ? "bad" : ""), tile(i.dropped, "gone quiet for 7+ days", i.dropped ? "bad" : ""));
  const maxDay = Math.max(1, ...i.days.map(d => d.n));
  return h("details", { class: "card ca-insights", open: true }, h("summary", {}, "Insights: how the pipeline is doing"), tiles,
    h("div", { class: "ca-grid" },
      h("div", { class: "ca-ins" }, h("h4", {}, "Funnel"), i.funnel.map(f => bar(f.l, f.n, i.funnel[0].n, `${f.n} · ${f.p}%`, "gold"))),
      h("div", { class: "ca-ins" }, h("h4", {}, "Tests: who completes each stage"), i.stages.map(s => bar(s.name, s.done, i.total, `${s.done} · ${s.p}%${s.avg != null ? ` · avg ${s.avg}` : ""}`, "gold"))),
      h("div", { class: "ca-ins" }, h("h4", {}, "Application fit"), h("small", { class: "mute" }, "How complete, specific and own the form answers look. A guide, never a verdict."), i.dist.map(d => bar(d.l, d.n, Math.max(1, ...i.dist.map(x => x.n)), String(d.n), d.l.startsWith("80") ? "ok" : d.l.startsWith("Under") ? "bad" : ""))),
      h("div", { class: "ca-ins" }, h("h4", {}, "Applications, last 14 days"), h("div", { class: "ca-spark" }, i.days.map(d => h("span", { title: `${d.d}: ${d.n}` }, h("i", { style: `height:${Math.max(4, Math.round((d.n / maxDay) * 100))}%` }), h("small", {}, d.n))))),
      split("By role", i.byRole, "n, average fit, shortlisted"), split("Where they heard of us", i.bySource), split("By city", i.byCity), split("By graduation year", i.byYear),
      h("div", { class: "ca-ins" }, h("h4", {}, "Pay they ask for, per month"), i.pay.length ? i.pay.map(p => h("p", { class: "small" }, h("b", {}, p.level + ": "), `median expects ${money(p.exp)} (range ${money(p.lo)} to ${money(p.hi)})`, p.last ? `, median last pay ${money(p.last)}` : "", ` · ${p.n} people`)) : h("small", { class: "mute" }, "No data yet")),
      h("div", { class: "ca-ins" }, h("h4", {}, "Most common flags"), i.flags.length ? i.flags.map(f => bar(f.k, f.n, i.flags[0].n, `${f.n} · ${f.p}%`, "bad")) : h("small", { class: "mute" }, "No flags yet")),
      h("div", { class: "ca-ins" }, h("h4", {}, "Quality of applications"), bar("Uploaded a CV", i.rates.cv, 100, i.rates.cv + "%", "gold"), bar("Gave a work link", i.rates.links, 100, i.rates.links + "%", "gold"), bar("Pasted text in answers", i.rates.paste, 100, i.rates.paste + "%", "bad"), bar("Finished the form very fast", i.rates.rush, 100, i.rates.rush + "%", "bad"), bar("Live outside Vadodara", i.rates.relocating, 100, i.rates.relocating + "%"), bar("Opted in to Academy updates", i.rates.mkt, 100, i.rates.mkt + "%"), i.rates.cvFailed ? h("small", { class: "bad" }, `${i.rates.cvFailed} CV uploads failed.`) : null)));
}
function scorecard(a) {
  const an = a.an; if (!an) return null;
  return h("section", { class: "ca-x ca-card" }, h("div", { class: "ca-sc" }, h("div", { class: "ca-ring " + (an.score >= 70 ? "hi" : an.score >= 50 ? "mid" : "lo") }, h("b", {}, String(an.score)), h("small", {}, "of 100")), h("div", {}, h("h3", {}, "Application fit: " + an.band), h("p", { class: "small mute" }, "A guide to where to look first, built from the form alone. It does not include the timed tests, and it never decides for you.")),
      a.refNo ? h("div", { class: "ca-ref" }, h("b", {}, a.refNo), h("small", {}, a.pos || "")) : null),
    an.parts.map(p => bar(p.l, p.s, p.max, `${p.s} / ${p.max}${p.n ? " · " + p.n : ""}`, p.s / p.max >= .7 ? "ok" : p.s / p.max >= .45 ? "gold" : "bad")),
    h("h4", {}, `Things to check (${an.watch} to look at)`), h("ul", { class: "ca-checks" }, [...an.checks].sort((x, y) => x.ok - y.ok).map(c => h("li", { class: c.ok ? "ok" : "watch" }, h("span", {}, c.ok ? "✓" : "!"), c.t))));
}
function fullApp(a) {
  const e = a.elig || {}, P = a.pay, L = a.links || {}, link = u => u ? h("a", { href: u, target: "_blank", rel: "noopener" }, u.replace(/^https?:\/\//, "").slice(0, 50)) : "–";
  const rows = [["Reference", a.refNo], ["Position", a.pos], ["Applied", dt(a.created)], ["Time to fill the form", mmss(a.secs)], ["Heard of us via", a.src || "Direct"], ["Email", a.email], ["Phone", a.phone],
    ["City now", e.city || a.city], ["Willing to relocate", e.relocate ? (e.relocate === "yes" ? "Yes" : "No") : ""], ["Graduation year", e.gradYear], ["Education", a.edu], ["Current employer", a.org], ["Total work experience", EXP[e.exp] || a.exp],
    ["Certifications", e.certs], a.level === "intern" ? ["Internship window", e.from ? `${e.from} to ${e.to}` : ""] : ["Earliest joining", e.join], a.level === "intern" ? ["Hours a week", e.hours] : null,
    ["Can commit to Vadodara office days", e.office ? (e.office === "yes" ? "Yes" : "No") : ""], ["Last pay", P ? (P.last == null ? "None" : money(P.last) + " a month") : ""], ["Expected pay", P ? money(P.exp) + " a month" : ""],
    ["LinkedIn", link(L.li)], ["GitHub or portfolio", link(L.gh || L.pf)], ["Consent given", a.consentAt ? dt(a.consentAt) : ""], ["Academy updates", a.mkt ? "Opted in" : "No"]].filter(Boolean).filter(r => r[1] !== "" && r[1] != null);
  return h("details", { class: "ca-x", open: true }, h("summary", {}, "The whole form, as the candidate filled it"), h("div", { class: "ca-kv" }, rows.map(([k, v]) => h("div", {}, h("small", {}, k), h("span", {}, v)))),
    (a.flags || []).length ? h("p", { class: "small" }, h("b", {}, "Flags for the team: "), a.flags.map(f => h("span", { class: "bad" }, f + ". "))) : null);
}
function writingBlock(a) {
  const an = a.an; if (!an || !a.say) return null; const qs = a.qs || {};
  return h("details", { class: "ca-x", open: true }, h("summary", {}, "Stories and role task, with analysis"),
    an.task ? h("div", { class: "ca-task" }, h("b", {}, `Role task covers ${an.task.hit.length} of ${an.task.hit.length + an.task.miss.length} expected points`), h("div", { class: "ca-chips" }, an.task.hit.map(t => h("span", { class: "ok" }, "✓ " + t)), an.task.miss.map(t => h("span", { class: "miss" }, "– " + t)))) : null,
    an.writing.map(w => h("div", { class: "ca-ans" }, h("p", { class: "small" }, h("b", {}, w.id.startsWith("s") ? "Story: " : "Role task: "), qs[w.id] || w.q),
      h("p", { class: "ca-m" }, h("span", { class: w.inRange ? "" : "bad" }, `${w.words} words (${w.min} to ${w.max})`), h("span", {}, `${w.specifics} specifics (${w.numbers} numbers, ${w.names} names)`), h("span", {}, `${w.unique}% varied wording`), w.generic ? h("span", { class: "bad" }, `${w.generic} stock phrase${w.generic > 1 ? "s" : ""}`) : h("span", {}, "no stock phrases"), w.ownership != null ? h("span", {}, `"I" vs "we": ${w.ownership}% I`) : null, w.pasted ? h("span", { class: "bad" }, "pasted") : h("span", {}, "typed or spoken")),
      h("pre", { class: "ca-text" }, a.say[w.id] || "(blank)"))));
}

export function page() {
  const host = h("div", { class: "stack stack-l" }), list = h("div", {}), panel = h("div", { class: "ca-panel" }), setup = h("div", {});
  const F = { status: "all", role: "", level: "", q: "" }; let sortBy = "pipeline"; let rows = [], sel = new Set();
  const stat = h("div", { class: "ca-tiles" }), insBox = h("div", {});
  const sortRows = () => { const f = { fit: (x, y) => (y.fit ?? -1) - (x.fit ?? -1), test: (x, y) => (y.comp ?? -1) - (x.comp ?? -1), new: (x, y) => y.created - x.created, watch: (x, y) => (y.flags || 0) - (x.flags || 0) }[sortBy]; if (f) rows.sort(f); };
  async function load() {
    clear(list).append(h("p", { class: "mute" }, "Loading…"));
    try {
      const r = await call("careersAdminList", F); rows = r.rows; sel = new Set(); sortRows(); clear(insBox).append(insightsPanel(r.ins));
      clear(stat).append(tile(r.stats.total, "applications"), tile(r.stats.testing, "in the tests"), tile(r.stats.tested, "tests done, awaiting decision"), tile(r.stats.overdue, `past ${7} days, no decision`, r.stats.overdue ? "bad" : ""), tile(r.stats.shortlisted, "shortlisted or later"));
      draw(r);
    } catch (e) { clear(list).append(h("p", { class: "error" }, e.message), h("button", { class: "btn ghost sm", onclick: load }, "Retry")); }
  }
  function select(name, opts, key) { const s = h("select", { "aria-label": name, on: { change: () => { F[key] = s.value; load(); } } }, opts.map(([v, t]) => h("option", { value: v, ...(F[key] === v ? { selected: true } : {}) }, t))); return s; }
  const filters = h("div", { class: "ca-filters" },
    select("Status", [["all", "All statuses"], ["overdue", "Overdue"], ...Object.entries(STATUS)], "status"), select("Role", [["", "All roles"], ...Object.entries(ROLES)], "role"), select("Type", [["", "Intern and job"], ...Object.entries(LEVELS)], "level"),
    (() => { const o = [["pipeline", "Sort: overdue, then test score"], ["fit", "Sort: best application fit"], ["test", "Sort: best test score"], ["new", "Sort: newest"], ["watch", "Sort: most flags"]]; const x = h("select", { "aria-label": "Sort", on: { change: () => { sortBy = x.value; sortRows(); draw({ shown: rows.length, matched: rows.length }); } } }, o.map(([v, t]) => h("option", { value: v }, t))); return x; })(),
    (() => { const i = h("input", { type: "search", placeholder: "Search name, email, phone", "aria-label": "Search", on: { keydown: e => { if (e.key === "Enter") { F.q = i.value; load(); } } } }); return i; })(),
    h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { e.currentTarget.disabled = true; try { const r = await call("careersAdminExport"); const a = h("a", { href: URL.createObjectURL(new Blob([r.csv], { type: "text/csv" })), download: "applications.csv" }); document.body.append(a); a.click(); a.remove(); } catch (er) { alert(er.message); } e.currentTarget.disabled = false; } } }, "Export CSV"));
  const bulk = h("div", { class: "ca-bulk", hidden: true });
  function drawBulk() { bulk.hidden = !sel.size; clear(bulk).append(h("b", {}, `${sel.size} selected`), ...["shortlisted", "interview", "hold", "rejected"].map(d => h("button", { class: "btn ghost sm", type: "button", on: { click: async () => { if (!confirm(`Mark ${sel.size} as ${STATUS[d]} and email them?`)) return; try { await call("careersAdminSet", { ids: [...sel], decision: d }); load(); } catch (e) { alert(e.message); } } } }, STATUS[d]))); }
  function draw(r) {
    clear(list).append(h("p", { class: "small mute" }, `Showing ${r.shown} of ${r.matched}. Overdue first, then best score.`), bulk,
      h("div", { class: "ca-scroll" }, h("table", { class: "ca-table" }, h("thead", {}, h("tr", {}, h("th", {}), ...["Candidate", "Role", "Status", "Stages", "Test score", "Fit", "Signals", "Applied"].map(t => h("th", {}, t)))),
        h("tbody", {}, rows.map(x => h("tr", { class: x.over ? "over" : "", tabindex: 0, on: { click: ev => { if (ev.target.type === "checkbox") return; open(x.id); }, keydown: ev => { if (ev.key === "Enter") open(x.id); } } },
          h("td", {}, h("input", { type: "checkbox", "aria-label": "Select " + x.name, on: { change: ev => { ev.target.checked ? sel.add(x.id) : sel.delete(x.id); drawBulk(); } } })),
          h("td", {}, h("b", {}, x.name), h("small", {}, x.email)), h("td", {}, ROLES[x.role], h("small", {}, LEVELS[x.level])), h("td", {}, pill(x.status), x.over ? h("small", { class: "bad" }, "overdue") : null),
          h("td", {}, `${x.done}/5`), h("td", {}, x.comp == null ? "–" : x.comp.toFixed(0)), h("td", {}, x.fit == null ? "–" : h("span", { class: "ca-fit " + (x.fit >= 70 ? "hi" : x.fit >= 50 ? "mid" : "lo") }, String(x.fit))), h("td", {}, x.flags ? h("small", { class: "bad" }, x.flags + " flags") : "–"), h("td", {}, when(x.created), h("small", {}, ago(x.created)))))))));
    drawBulk();
  }
  async function open(id) {
    clear(panel).append(h("p", { class: "mute" }, "Loading…")); panel.scrollIntoView?.({ behavior: "smooth", block: "start" });
    try { const a = await call("careersAdminGet", { id }); clear(panel).append(detail(a)); } catch (e) { clear(panel).append(h("p", { class: "error" }, e.message)); }
  }
  function detail(a) {
    const note = h("textarea", { rows: 2, maxlength: 800, placeholder: "Note for the team (and included in the email for shortlist, interview, offer and reject)" }), mail = h("input", { type: "checkbox", checked: true, id: "cm" });
    const act = async (decision, extra) => { if (decision && !confirm(`Mark ${a.name} as ${STATUS[decision] || decision}${mail.checked && decision !== "reopen" ? " and email them" : ""}?`)) return; try { await call("careersAdminSet", { id: a.id, decision, note: note.value, mail: mail.checked, ...extra }); load(); open(a.id); } catch (e) { alert(e.message); } };
    const sc = n => a.st?.[n]?.done ? (a.st[n].score == null ? "recorded" : Math.round(a.st[n].score) + "") : "–";
    const at = n => a.attempts?.[n]?.result || {};
    const link = u => u ? h("a", { href: u, target: "_blank", rel: "noopener" }, u.replace(/^https?:\/\//, "").slice(0, 46)) : null;
    const getFile = async (which, btn, then) => { btn.disabled = true; const t0 = btn.textContent; btn.textContent = "Loading…"; try { const f = await call("careersAdminFile", { id: a.id, which }); const bin = atob(f.b64), arr = new Uint8Array(bin.length); for (let i = 0; i < bin.length; i++) arr[i] = bin.charCodeAt(i); then(URL.createObjectURL(new Blob([arr], { type: f.type })), f); } catch (e) { alert(e.message); } btn.disabled = false; btn.textContent = t0; };
    const dims = (n) => (at(n).dims || []).map(d => h("li", {}, h("b", {}, Math.round(d.s) + "% "), d.l, d.hit?.length ? h("small", {}, " · matched: " + d.hit.join(", ")) : null));
    const flag = n => { const f = a.st?.[n]?.flags; return f && (f.blur || f.paste || f.fs || f.copy) ? h("small", { class: "bad" }, ` left page ${f.blur}×, pasted ${f.paste}×, exited full screen ${f.fs}×, copied ${f.copy}×`) : null; };
    return h("section", { class: "card stack stack-s ca-detail" },
      h("div", { class: "ca-dh" }, h("div", {}, h("h2", { class: "h2" }, a.name), h("p", { class: "small mute" }, `${ROLES[a.role]} · ${LEVELS[a.level]} · ${a.city || "city not given"} · applied ${when(a.created)}`)), pill(a.status), h("button", { class: "btn ghost sm", type: "button", on: { click: () => clear(panel) } }, "Close")),
      h("p", {}, h("a", { href: "mailto:" + a.email }, a.email), "  ·  ", h("a", { href: "tel:" + a.phone }, a.phone)),
      h("p", { class: "small" }, a.edu ? `Education: ${a.edu}. ` : "", a.org ? `Employer: ${a.org}. ` : "", a.exp ? `Experience: ${a.exp}.` : ""), a.why ? h("p", { class: "small" }, h("b", {}, "Why this role: "), a.why) : null,
      h("p", { class: "small" }, a.hasCv ? h("button", { class: "btn ghost sm", type: "button", on: { click: e => getFile("cv", e.currentTarget, (u, f) => { const x = h("a", { href: u, download: f.name, target: "_blank", rel: "noopener" }); document.body.append(x); x.click(); x.remove(); }) } }, "Open CV") : a.cvFailed ? h("span", { class: "bad" }, "CV upload failed. Ask for it by email, or the candidate can add it from their link.") : h("span", { class: "bad" }, "No CV"), " ", link(a.links?.li), " ", link(a.links?.gh), " ", link(a.links?.pf)),
      scorecard(a), fullApp(a), writingBlock(a),
      h("div", { class: "ca-scores" }, STAGES.map((s, i) => h("div", {}, h("small", {}, s), h("b", {}, sc(i + 1)), flag(i + 1))), h("div", { class: "tot" }, h("small", {}, "Composite"), h("b", {}, a.comp == null ? "–" : a.comp.toFixed(1)))),
      at(3).text ? h("details", { open: true, class: "ca-x" }, h("summary", {}, `Work sample (${at(3).wc} words)`), at(3).ai ? h("p", { class: "ca-ai" }, h("b", {}, `AI first-pass ${at(3).ai.score}: `), at(3).ai.summary, at(3).ai.concerns ? h("small", { class: "bad" }, " Concern: " + at(3).ai.concerns) : null) : h("p", { class: "small mute" }, "Keyword first-pass only (no AI key set). Read it and judge."), h("ul", { class: "ca-dims" }, dims(3)), h("pre", { class: "ca-text" }, at(3).text)) : null,
      at(4).texts ? h("details", { class: "ca-x" }, h("summary", {}, `Behaviour: judgement ${at(4).sjt}%, stories ${at(4).star}%`), Object.values(at(4).texts).map(t => h("pre", { class: "ca-text" }, t || "(blank)"))) : null,
      a.st?.[5]?.done ? h("div", { class: "ca-x" }, h("b", {}, "Video introduction"), a.hasVideo ? (() => { const box = h("div", {}); const b = h("button", { class: "btn primary sm", type: "button", on: { click: e => getFile("video", e.currentTarget, u => { box.replaceChildren(h("video", { src: u, controls: true, autoplay: true, playsinline: true, class: "ca-video" })); }) } }, "Load and play video"); box.append(b); return box; })() : null, at(5).text ? h("pre", { class: "ca-text" }, at(5).text) : null,
        h("div", { class: "ca-rate" }, h("span", {}, "Rate 1 to 5:"), [1, 2, 3, 4, 5].map(n => h("button", { class: "btn " + (a.st[5].rated === n ? "primary" : "ghost") + " sm", type: "button", on: { click: () => act("", { rating: n }) } }, String(n))))) : null,
      h("div", { class: "ca-x" }, h("b", {}, "Decision"), h("div", { class: "ca-btns" }, ["shortlisted", "interview", "offer", "hold", "rejected"].map(d => h("button", { class: "btn " + (a.dec === d ? "primary" : "ghost") + " sm", type: "button", on: { click: () => act(d) } }, STATUS[d]))), note, h("label", { class: "small" }, mail, " Email the candidate"),
        h("div", { class: "ca-btns" }, h("span", { class: "small mute" }, "Reopen a stage:"), [1, 2, 3, 4, 5].map(n => h("button", { class: "btn ghost sm", type: "button", disabled: !a.st?.[n]?.done, on: { click: () => act("reopen", { stage: n }) } }, STAGES[n - 1])))),
      h("div", { class: "ca-x small" }, h("b", {}, "Candidate's private link: "), h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { try { await navigator.clipboard.writeText(a.link); e.currentTarget.textContent = "Copied"; } catch { prompt("Copy this link", a.link); } } } }, "Copy link"), h("span", { class: "mute" }, " Use it to send by WhatsApp if email is not set up.")),
      (a.notes || []).length ? h("div", { class: "ca-x small" }, h("b", {}, "Notes"), a.notes.map(n => h("p", {}, `${when(n.t)} ${n.by}: ${n.n}`))) : null);
  }
  const healthOut = h("div", {}), repairOut = h("div", {});
  async function loadSetup() {
    try {
      const s = await call("careersBankStatus"), bad = (s.coverage || []).filter(c => !c.ready), file = h("input", { type: "file", accept: ".json,application/json", hidden: true }), msg = h("p", { class: "small" });
      file.addEventListener("change", async () => { const f = file.files[0]; if (!f) return; try { const bank = JSON.parse(await f.text()); const r = await call("careersPutBank", { bank }); msg.textContent = `Saved: ${r.apt} aptitude, ${Object.values(r.tech).reduce((a, b) => a + b, 0)} role questions, ${r.sjt} scenarios.`; loadSetup(); } catch (e) { msg.textContent = "Could not upload: " + e.message; } });
      clear(setup).append(h("details", { class: "card ca-setup", open: !s.ready || bad.length > 0 }, h("summary", {}, !s.ready ? "Setup: question bank missing" : bad.length ? `Setup: ${bad.length} position(s) cannot run all stages` : "Setup: ready"),
        bad.length ? h("div", { class: "note err" }, h("b", {}, "Candidates cannot start these yet. Upload the latest careers-bank.json:"), h("ul", {}, bad.map(c => h("li", {}, `${c.name} (${c.level === "job" ? "job" : "internship"}): ${c.problems.join(" ")}`)))) : null,
        h("p", { class: "small" }, h("b", {}, "Question bank: "), s.ready ? `uploaded ${ago(s.updated)}.` : "not uploaded. Upload careers-bank.json below. Candidates cannot start until it is."), h("button", { class: "btn ghost sm", type: "button", on: { click: () => file.click() } }, s.ready ? "Replace question bank" : "Upload question bank"), file, msg,
        h("p", { class: "small" }, h("b", {}, "AI marking of the work sample: "), s.ai ? "on" : "off (keyword first-pass only; a person confirms each score)."),
        h("p", { class: "small" }, h("b", {}, "Emails: "), `${s.mail.length} recent in the queue. They go out once the Firebase "Trigger Email" extension is installed (see CAREERS-SETUP.md). Until then, copy a candidate's link from their page.`),
        h("p", { class: "small" }, h("b", {}, "Reminders: "), "run this once a day. It sends reminders, closes stale applications and emails you the overdue list.", " ", h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { e.target.disabled = true; try { const r = await call("careersDaily"); e.target.textContent = `Done: ${r.reminders} reminders, ${r.lapsed} closed, ${r.overdue} overdue`; } catch (x) { e.target.textContent = x.message; } } } }, "Run reminders now")),
        h("p", { class: "small" }, h("b", {}, "Health check: "), "tests file storage and the question bank.", " ", h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { const b = e.target; b.disabled = true; b.textContent = "Checking…"; try { const r = await call("careersHealth"); b.textContent = r.storageOk ? "Storage OK. Check again" : "Storage is NOT saving files. Check again"; healthOut.replaceChildren(h("ul", {}, r.storage.map(x => h("li", {}, `${x.bucket}: ${x.ok ? "OK" : "failed: " + x.error}`))), r.storageOk ? null : h("p", { class: "small" }, "Files are being kept safely in the database meanwhile. Fix Firebase Storage (create the default bucket in the Storage tab, region asia-south1, and allow the service account) so CVs and videos go there.")); } catch (x) { b.textContent = x.message; } b.disabled = false; } } }, "Run health check"), healthOut),
        h("p", { class: "small" }, h("b", {}, "Repair: "), "finds candidates whose stage failed to load on our side (the clock ran out with nothing answered and they were marked zero), reopens them with a full clock and emails them.", " ", h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { const b = e.target; b.disabled = true; b.textContent = "Looking…"; try { const r = await call("careersAdminRepair", {}); if (!r.found) { b.textContent = "Nobody affected"; return; } repairOut.replaceChildren(h("p", { class: "small" }, `${r.found} candidate(s) affected:`), h("ul", {}, r.hits.map(x => h("li", {}, `${x.name} · ${x.role} · stage ${x.stage} (${x.stageName})`))), h("button", { class: "btn primary sm", type: "button", on: { click: async y => { y.target.disabled = true; y.target.textContent = "Fixing…"; try { const f = await call("careersAdminRepair", { apply: true }); y.target.textContent = `Reopened ${f.fixed} and emailed them`; load(); } catch (z) { y.target.textContent = z.message; } } } }, `Reopen all ${r.found} and email them`)); b.textContent = "Look again"; } catch (x) { b.textContent = x.message; } b.disabled = false; } } }, "Find affected candidates"), repairOut),
        s.mail.length ? h("ul", { class: "ca-mail" }, s.mail.slice(0, 8).map(m => h("li", {}, `${m.kind} to ${m.to} · ${m.state} · ${ago(m.at)}`))) : null));
    } catch (e) { clear(setup).append(h("p", { class: "error" }, e.message)); }
  }
  host.append(h("section", { class: "stack stack-s" }, h("div", { class: "eyebrow gold" }, "Administrator"), h("h1", { class: "h1" }, "Careers pipeline"), h("p", { class: "mute" }, "Every applicant, every stage, and who is waiting on you. Share the apply link: ucwacademy.in/#/careers")), setup, stat, insBox, filters, list, panel);
  loadSetup(); load();
  return widePage(host);
}
