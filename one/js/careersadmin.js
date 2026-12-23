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

export function page() {
  const host = h("div", { class: "stack stack-l" }), list = h("div", {}), panel = h("div", { class: "ca-panel" }), setup = h("div", {});
  const F = { status: "all", role: "", level: "", q: "" }; let rows = [], sel = new Set();
  const stat = h("div", { class: "ca-tiles" });
  async function load() {
    clear(list).append(h("p", { class: "mute" }, "Loading…"));
    try {
      const r = await call("careersAdminList", F); rows = r.rows; sel = new Set();
      clear(stat).append(tile(r.stats.total, "applications"), tile(r.stats.testing, "in the tests"), tile(r.stats.tested, "tests done, awaiting decision"), tile(r.stats.overdue, `past ${7} days, no decision`, r.stats.overdue ? "bad" : ""), tile(r.stats.shortlisted, "shortlisted or later"));
      draw(r);
    } catch (e) { clear(list).append(h("p", { class: "error" }, e.message), h("button", { class: "btn ghost sm", onclick: load }, "Retry")); }
  }
  function select(name, opts, key) { const s = h("select", { "aria-label": name, on: { change: () => { F[key] = s.value; load(); } } }, opts.map(([v, t]) => h("option", { value: v, ...(F[key] === v ? { selected: true } : {}) }, t))); return s; }
  const filters = h("div", { class: "ca-filters" },
    select("Status", [["all", "All statuses"], ["overdue", "Overdue"], ...Object.entries(STATUS)], "status"), select("Role", [["", "All roles"], ...Object.entries(ROLES)], "role"), select("Type", [["", "Intern and job"], ...Object.entries(LEVELS)], "level"),
    (() => { const i = h("input", { type: "search", placeholder: "Search name, email, phone", "aria-label": "Search", on: { keydown: e => { if (e.key === "Enter") { F.q = i.value; load(); } } } }); return i; })(),
    h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { e.currentTarget.disabled = true; try { const r = await call("careersAdminExport"); const a = h("a", { href: URL.createObjectURL(new Blob([r.csv], { type: "text/csv" })), download: "applications.csv" }); document.body.append(a); a.click(); a.remove(); } catch (er) { alert(er.message); } e.currentTarget.disabled = false; } } }, "Export CSV"));
  const bulk = h("div", { class: "ca-bulk", hidden: true });
  function drawBulk() { bulk.hidden = !sel.size; clear(bulk).append(h("b", {}, `${sel.size} selected`), ...["shortlisted", "interview", "hold", "rejected"].map(d => h("button", { class: "btn ghost sm", type: "button", on: { click: async () => { if (!confirm(`Mark ${sel.size} as ${STATUS[d]} and email them?`)) return; try { await call("careersAdminSet", { ids: [...sel], decision: d }); load(); } catch (e) { alert(e.message); } } } }, STATUS[d]))); }
  function draw(r) {
    clear(list).append(h("p", { class: "small mute" }, `Showing ${r.shown} of ${r.matched}. Overdue first, then best score.`), bulk,
      h("div", { class: "ca-scroll" }, h("table", { class: "ca-table" }, h("thead", {}, h("tr", {}, h("th", {}), ...["Candidate", "Role", "Status", "Stages", "Score", "Signals", "Applied"].map(t => h("th", {}, t)))),
        h("tbody", {}, rows.map(x => h("tr", { class: x.over ? "over" : "", tabindex: 0, on: { click: ev => { if (ev.target.type === "checkbox") return; open(x.id); }, keydown: ev => { if (ev.key === "Enter") open(x.id); } } },
          h("td", {}, h("input", { type: "checkbox", "aria-label": "Select " + x.name, on: { change: ev => { ev.target.checked ? sel.add(x.id) : sel.delete(x.id); drawBulk(); } } })),
          h("td", {}, h("b", {}, x.name), h("small", {}, x.email)), h("td", {}, ROLES[x.role], h("small", {}, LEVELS[x.level])), h("td", {}, pill(x.status), x.over ? h("small", { class: "bad" }, "overdue") : null),
          h("td", {}, `${x.done}/5`), h("td", {}, x.comp == null ? "–" : x.comp.toFixed(0)), h("td", {}, x.flags ? h("small", { class: "bad" }, x.flags + " flags") : "–"), h("td", {}, when(x.created), h("small", {}, ago(x.created)))))))));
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
      h("p", { class: "small" }, a.hasCv ? h("button", { class: "btn ghost sm", type: "button", on: { click: e => getFile("cv", e.currentTarget, (u, f) => { const x = h("a", { href: u, download: f.name, target: "_blank", rel: "noopener" }); document.body.append(x); x.click(); x.remove(); }) } }, "Open CV") : "No CV", " ", link(a.links?.li), " ", link(a.links?.gh), " ", link(a.links?.pf)),
      a.refNo ? h("p", { class: "small" }, h("b", {}, a.refNo), ` · ${a.pos || ""}`, a.elig?.gradYear ? ` · graduating ${a.elig.gradYear}` : "", a.elig?.certs ? ` · ${a.elig.certs}` : "", a.pay ? ` · last pay ₹${a.pay.last ?? "–"}/month · expects ₹${a.pay.exp ?? "–"}/month` : "") : null,
      (a.flags || []).length ? h("div", { class: "ca-x small" }, h("b", {}, "Flags for the team: "), (a.flags || []).map(f => h("span", { class: "bad" }, f + ". "))) : null,
      a.say && Object.keys(a.say).length ? h("details", { class: "ca-x" }, h("summary", {}, "Application answers (stories and role task)"), Object.entries(a.say).map(([k, t]) => h("div", {}, h("small", { class: "mute" }, k), h("pre", { class: "ca-text" }, t)))) : null,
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
  async function loadSetup() {
    try {
      const s = await call("careersBankStatus"), file = h("input", { type: "file", accept: ".json,application/json", hidden: true }), msg = h("p", { class: "small" });
      file.addEventListener("change", async () => { const f = file.files[0]; if (!f) return; try { const bank = JSON.parse(await f.text()); const r = await call("careersPutBank", { bank }); msg.textContent = `Saved: ${r.apt} aptitude, ${Object.values(r.tech).reduce((a, b) => a + b, 0)} role questions, ${r.sjt} scenarios.`; loadSetup(); } catch (e) { msg.textContent = "Could not upload: " + e.message; } });
      clear(setup).append(h("details", { class: "card ca-setup", open: !s.ready }, h("summary", {}, s.ready ? "Setup: ready" : "Setup: question bank missing"),
        h("p", { class: "small" }, h("b", {}, "Question bank: "), s.ready ? `uploaded ${ago(s.updated)}.` : "not uploaded. Upload careers-bank.json below. Candidates cannot start until it is."), h("button", { class: "btn ghost sm", type: "button", on: { click: () => file.click() } }, s.ready ? "Replace question bank" : "Upload question bank"), file, msg,
        h("p", { class: "small" }, h("b", {}, "AI marking of the work sample: "), s.ai ? "on" : "off (keyword first-pass only; a person confirms each score)."),
        h("p", { class: "small" }, h("b", {}, "Emails: "), `${s.mail.length} recent in the queue. They go out once the Firebase "Trigger Email" extension is installed (see CAREERS-SETUP.md). Until then, copy a candidate's link from their page.`),
        h("p", { class: "small" }, h("b", {}, "Reminders: "), "run this once a day. It sends reminders, closes stale applications and emails you the overdue list.", " ", h("button", { class: "btn ghost sm", type: "button", on: { click: async e => { e.target.disabled = true; try { const r = await call("careersDaily"); e.target.textContent = `Done: ${r.reminders} reminders, ${r.lapsed} closed, ${r.overdue} overdue`; } catch (x) { e.target.textContent = x.message; } } } }, "Run reminders now")),
        s.mail.length ? h("ul", { class: "ca-mail" }, s.mail.slice(0, 8).map(m => h("li", {}, `${m.kind} to ${m.to} · ${m.state} · ${ago(m.at)}`))) : null));
    } catch (e) { clear(setup).append(h("p", { class: "error" }, e.message)); }
  }
  host.append(h("section", { class: "stack stack-s" }, h("div", { class: "eyebrow gold" }, "Administrator"), h("h1", { class: "h1" }, "Careers pipeline"), h("p", { class: "mute" }, "Every applicant, every stage, and who is waiting on you. Share the apply link: ucwacademy.in/#/careers")), setup, stat, filters, list, panel);
  loadSetup(); load();
  return widePage(host);
}
