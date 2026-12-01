/* NISM animated guide: each unit plays as a short, tap-through lesson with Sarthi. Scenes animate in one by one (title, hook, ideas, diagrams, traps),
   then a quick check. Content comes from the same exam file as the PDF guide, so the two never disagree. */
import { h, icon } from "./dom.js";
import * as Store from "./store.js";
import { mascot } from "./mascot.js";
import { getOne } from "./content.js";

const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const art = (mood, view, px, pose) => { const d = h("div", { class: "gd-art" }); d.innerHTML = mascot({ mood, view, px, pose }); return d; };
const COIN = '<svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><circle cx="16" cy="16" r="14" fill="#F6B800" stroke="#3B3224" stroke-width="2"/><circle cx="16" cy="16" r="9" fill="none" stroke="#C98F00" stroke-width="2"/><path d="M11 11h10M11 15h10M14 11c4 0 5 4 1 6l5 4" fill="none" stroke="#3B3224" stroke-width="1.6" stroke-linecap="round"/></svg>';
const LS = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch {} } };
const first = d => { const t = d.split(/(?<=[a-z0-9)])\.\s+(?=[A-Z₹])/)[0].replace(/\.$/, ""); const w = t.split(" "); return (w.length > 24 ? w.slice(0, 22).join(" ").replace(/[,;]$/, "") + "…" : t) + (w.length > 24 ? "" : "."); };
const coin = (cls, style) => { const e = h("span", { class: cls, style }); e.innerHTML = COIN; return e; };
const st = o => Object.entries(o).map(([k, v]) => `${k}:${v}`).join(";");

/* types text out letter by letter; a tap finishes it */
function type(node, text, timers, speed = 16) {
  if (still) { node.textContent = text; return; }
  let i = 0; node.textContent = "";
  const t = setInterval(() => { node.textContent = text.slice(0, ++i); if (i >= text.length) clearInterval(t); }, speed);
  timers.push(t); node.addEventListener("click", () => { clearInterval(t); node.textContent = text; }, { once: true });
}
function count(node, to, timers, suffix = "", ms = 900) {
  if (still || !isFinite(to)) { node.textContent = to + suffix; return; }
  const t0 = performance.now(), t = setInterval(() => { const p = Math.min(1, (performance.now() - t0) / ms); node.textContent = Math.round(to * (1 - Math.pow(1 - p, 3))) + suffix; if (p >= 1) clearInterval(t); }, 30);
  timers.push(t);
}

/* ——— scenes ——— */
const S = {};
S.opener = (u, ctx) => { const n = h("b", {}, "0%"); setTimeout(() => count(n, u.w, ctx.timers, "%"), 250);
  return h("div", { class: "gd-sc gd-open" }, h("div", { class: "gd-ban" }, h("span", { class: "gd-pill" }, "UNIT " + String(u.n).padStart(2, "0")), h("h1", { class: "gd-h1" }, u.title),
    h("div", { class: "gd-wt" }, n, h("span", {}, "of the exam marks", h("br"), `about ${Math.max(1, Math.round(u.w / 100 * ctx.E.qs))} question${Math.round(u.w / 100 * ctx.E.qs) > 1 ? "s" : ""}`)), art("happy", "bust", 150)));
};
S.hook = (u, ctx) => { const p = h("p", { class: "gd-say-t" }); type(p, u.hook || u.overview, ctx.timers, 18);
  return h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "WHY THIS MATTERS"), h("div", { class: "gd-say" }, art("happy", "head", 84), h("div", { class: "gd-bub" }, p))); };
S.idea = u => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "THE BIG IDEA"), h("p", { class: "gd-lead gd-rise" }, u.overview),
  u.focus?.length ? h("div", { class: "gd-lab", style: "margin-top:18px" }, "WHAT THE EXAM LOOKS FOR") : null,
  h("ul", { class: "gd-tick" }, (u.focus || []).map((t, i) => h("li", { style: st({ "--i": i + 1 }) }, h("i", {}), h("span", {}, t)))));
S.flow = v => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "HOW IT FLOWS"), h("h2", { class: "gd-h2" }, v[1]),
  h("div", { class: "gd-flow" }, v[2].map((t, i) => h("div", { class: "gd-fs", style: st({ "--i": i }) }, h("div", { class: "gd-node" }, h("em", {}, i + 1), h("span", {}, t)), i < v[2].length - 1 ? h("i", { class: "gd-arr" }) : null)),
    coin("gd-coin", `--n:${v[2].length}`)));
S.table = v => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "COMPARE"), h("h2", { class: "gd-h2" }, v[1]),
  h("div", { class: "gd-tbl" }, v[2].map((r, i) => h("div", { class: "gd-tr" + (i ? "" : " is-h"), style: st({ "--i": i }), role: "row" }, r.map(c => h("div", {}, String(c)))))));
S.formula = v => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "FORMULA"), h("h2", { class: "gd-h2" }, v[1]), h("div", { class: "gd-formula" }, v[2]));
S.keynums = (v, ctx) => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "KEY NUMBERS"), h("div", { class: "gd-keys" }, v[1].map(([val, lab], i) => { const b = h("b", {}, String(val)), m = String(val).match(/^(\D*)(\d+(?:\.\d+)?)(.*)$/);
  if (m && !still) { const num = +m[2]; b.textContent = m[1] + "0" + m[3]; setTimeout(() => { const t0 = performance.now(), t = setInterval(() => { const p = Math.min(1, (performance.now() - t0) / 800); b.textContent = m[1] + (Number.isInteger(num) ? Math.round(num * p) : (num * p).toFixed(1)) + m[3]; if (p >= 1) clearInterval(t); }, 30); ctx.timers.push(t); }, 300 + i * 120); }
  return h("div", { class: "gd-key", style: st({ "--i": i }) }, b, h("span", {}, lab)); })));
S.note = v => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "NOTE"), h("div", { class: "gd-note gd-rise" }, h("b", {}, v[1]), h("p", {}, v[2])));
const md = t => { const f = document.createDocumentFragment(); String(t).split(/\*\*(.+?)\*\*/g).forEach((x, i) => f.append(i % 2 ? h("b", {}, x) : document.createTextNode(x))); return f; };
const NS = "http://www.w3.org/2000/svg", sv = (t, a = {}, ...k) => { const e = document.createElementNS(NS, t); for (const [x, y] of Object.entries(a)) e.setAttribute(x, y); k.forEach(c => c != null && e.append(c)); return e; };
const CC = ["#3D6A9E", "#F6B800", "#1FA45B", "#E5484D", "#8A5CC9"];
const chartEl = (b, i) => { const [, title, kind, xs, series, cap, xl, yl] = b, W = 560, H = 250, L = 58, R = 12, T = 14, B = 40, all = series.flatMap(s => s[1]);
  let lo = Math.min(0, ...all), hi = Math.max(0, ...all); if (hi === lo) hi = lo + 1; const pad = (hi - lo) * .08; if (hi > 0) hi += pad; if (lo < 0) lo -= pad;
  const X = j => kind === "bar" ? L + (j + .5) * (W - L - R) / xs.length : L + j * (W - L - R) / (xs.length - 1), Y = v => T + (hi - v) * (H - T - B) / (hi - lo);
  const g = sv("svg", { viewBox: `0 0 ${W} ${H}`, class: "gd-chsvg", role: "img", "aria-label": title });
  for (let t = 0; t <= 4; t++) { const v = lo + (hi - lo) * t / 4; g.append(sv("line", { x1: L, x2: W - R, y1: Y(v), y2: Y(v), stroke: "#E6DFCE" }), Object.assign(sv("text", { x: L - 6, y: Y(v) + 3, "text-anchor": "end", "font-size": 15, fill: "#7A6F5E" }), { textContent: (+v.toFixed(1)).toString() })); }
  g.append(sv("line", { x1: L, x2: W - R, y1: Y(0), y2: Y(0), stroke: "#3B3224", "stroke-width": 1.6 }));
  const step = Math.ceil(xs.length / 9); xs.forEach((x, j) => { if (j % step === 0 || kind === "bar") g.append(Object.assign(sv("text", { x: X(j), y: H - 14, "text-anchor": "middle", "font-size": 15, fill: "#3B3224" }), { textContent: String(x) })); });
  series.forEach(([nm, ys], k) => { if (kind === "bar") { const bw = (W - L - R) / xs.length / (series.length + 1);
      ys.forEach((v, j) => g.append(sv("rect", { x: X(j) - bw * series.length / 2 + k * bw, y: Math.min(Y(v), Y(0)), width: bw * .9, height: Math.abs(Y(v) - Y(0)), fill: CC[k % 5], stroke: "#3B3224", "stroke-width": 1.4, rx: 3, class: "gd-bar", style: `--i:${j}` })));
    } else g.append(sv("path", { d: ys.map((v, j) => (j ? "L" : "M") + X(j).toFixed(1) + " " + Y(v).toFixed(1)).join(" "), fill: "none", stroke: CC[k % 5], "stroke-width": 3.5, "stroke-linecap": "round", "stroke-linejoin": "round", pathLength: 1, class: "gd-line" })); });
  const lg = series.length > 1 ? h("div", { class: "gd-lg" }, series.map(([nm], k) => h("span", {}, h("i", { style: `background:${CC[k % 5]}` }), nm))) : null;
  return h("figure", { class: "gd-chart gd-rise2", style: st({ "--i": i }) }, h("figcaption", {}, title), g, lg, cap ? h("small", {}, cap) : null); };
const rich = (b, i) => { const st_ = { style: st({ "--i": i }) }, k = b[0];
  if (k === "p") return h("p", { class: "gd-rp gd-rise2", ...st_ }, md(b[1]));
  if (k === "ul") return h("ul", { class: "gd-rul" }, b[1].map((t, j) => h("li", { style: st({ "--i": i + j }) }, h("i", {}), h("span", {}, md(t)))));
  if (k === "tbl") return h("div", { class: "gd-tbl gd-wide" }, b[1].map((r, j) => h("div", { class: "gd-tr" + (j ? "" : " is-h"), style: st({ "--i": i + j }), role: "row" }, r.map(c => h("div", {}, md(c))))));
  if (k === "ex") return h("div", { class: "gd-wex gd-rise2", ...st_ }, h("b", {}, "WORKED EXAMPLE · " + b[1].toUpperCase()), h("p", {}, md(b[2])));
  if (k === "co") return h("div", { class: "gd-co gd-co-" + b[1] + " gd-rise2", ...st_ }, h("b", {}, b[2]), h("p", {}, md(b[3])));
  if (k === "fl") return h("div", { class: "gd-flow" }, b[2].map((t, j) => h("div", { class: "gd-fs", style: st({ "--i": j }) }, h("div", { class: "gd-node" }, h("em", {}, j + 1), h("span", {}, t)), j < b[2].length - 1 ? h("i", { class: "gd-arr" }) : null)), coin("gd-coin", `--n:${b[2].length}`));
  if (k === "ch") return chartEl(b, i);
  if (k === "st") return h("div", { class: "gd-story gd-rise2", ...st_ }, art("happy", "head", 50), h("div", {}, h("b", {}, "STORY TIME · " + b[1].toUpperCase()), h("p", {}, md(b[2]))));
  return null; };
S.read = (sec, i, total) => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, `CHAPTER · PART ${i} OF ${total}`), h("h2", { class: "gd-h2" }, sec.h), ...sec.blocks.map((b, j) => rich(b, j * 2 + 1)));
S.remember = u => h("div", { class: "gd-sc gd-rem" }, h("div", { class: "gd-bulb" }, h("i", {})), h("div", { class: "gd-lab" }, "REMEMBER IT LIKE THIS"), h("p", { class: "gd-big gd-rise" }, u.remember));
S.fact = (f, i, total, ctx) => { const [term, d, ex, mis] = f, defp = h("p", { class: "gd-def" }); setTimeout(() => type(defp, d, ctx.timers, 10), 420);
  const flip = h("button", { class: "gd-flip", type: "button", "aria-label": "Reveal the exam trap" }, h("span", { class: "gd-face gd-back" }, h("b", {}, "EXAM TRAP"), h("small", {}, "Tap to reveal the wrong idea")),
    h("span", { class: "gd-face gd-front" }, h("b", {}, "WRONG IDEA"), h("span", {}, mis), h("small", {}, "That is the trap the exam sets.")));
  flip.addEventListener("click", () => flip.classList.toggle("is-on"));
  return h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, `KEY TERM ${i} OF ${total}`), h("h2", { class: "gd-term" }, h("span", { class: "gd-no" }, String(i).padStart(2, "0")), term), defp,
    h("div", { class: "gd-ex" }, coin("gd-coinm"), h("div", {}, h("b", {}, "EXAMPLE"), h("p", {}, ex))), flip); };
function quiz(kind, item, ctx) {
  const ans = kind === "tf" ? [item.a] : [item.a], opts = kind === "tf" ? ["True", "False"] : item.o, right = kind === "tf" ? (item.a ? 0 : 1) : item.a;
  let skip; const fb = h("div", { class: "gd-fb", hidden: true }), box = h("div", { class: "gd-opts" + (kind === "tf" ? " is-tf" : "") }), mood = h("div", { class: "gd-qm" }); mood.append(art("think", "head", 64));
  opts.forEach((t, k) => box.append(h("button", { class: "gd-opt", type: "button", on: { click: () => {
    if (box.dataset.done) return; box.dataset.done = 1; const ok = k === right; ctx.score[ok ? "ok" : "bad"]++;
    [...box.children].forEach((b, j) => { b.disabled = true; if (j === right) b.classList.add("is-right"); else if (j === k) b.classList.add("is-wrong"); });
    mood.replaceChildren(art(ok ? "joy" : "warn", "head", 64)); skip?.remove(); fb.hidden = false; fb.className = "gd-fb " + (ok ? "ok" : "bad"); fb.replaceChildren(h("b", {}, ok ? "Correct." : "Not quite."), h("span", {}, " " + item.why)); ctx.unlock();
  } } }, h("span", {}, String.fromCharCode(65 + k)), t)));
  skip = h("button", { class: "gd-skip", type: "button", on: { click: () => { box.dataset.done = 1; skip.remove(); ctx.unlock(); } } }, "Not sure? Skip this one");
  return { gate: true, el: h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, kind === "tf" ? "TRUE OR FALSE?" : "EXAM-STYLE QUESTION"), h("div", { class: "gd-q" }, mood, h("p", {}, kind === "tf" ? item.s : item.q)), box, fb, skip) };
}
S.recap = u => h("div", { class: "gd-sc" }, h("div", { class: "gd-lab" }, "QUICK RECAP"), h("h2", { class: "gd-h2" }, "Everything in this unit, in one look."),
  h("div", { class: "gd-rc" }, u.facts.map((f, i) => h("div", { class: "gd-rr", style: st({ "--i": i }) }, h("b", {}, f[0]), h("span", {}, first(f[1]))))), h("p", { class: "gd-hint" }, "Screenshot this for revision. Next: quick checks."));
S.done = (u, ctx, id) => { const tot = ctx.score.ok + ctx.score.bad, nxt = ctx.E.units.find(x => x.n === u.n + 1), k = `nism:${id}:${u.n}`;
  if (!(Store.get().study || {})[k]) Store.toggleStudy(k);
  const conf = h("div", { class: "gd-conf", "aria-hidden": "true" }); if (!still) for (let i = 0; i < 18; i++) conf.append(h("i", { style: st({ "--x": (i * 37) % 100 + "%", "--d": (i % 6) * 0.18 + "s", "--r": (i * 53) % 360 + "deg" }) }));
  return h("div", { class: "gd-sc gd-fin" }, conf, art("joy", "bust", 170, "cheer"), h("h1", { class: "gd-h1" }, "Unit done."), h("p", { class: "gd-lead" }, tot ? `You got ${ctx.score.ok} of ${tot} quick checks right. ${ctx.score.ok >= tot * 0.8 ? "Sharp." : "Replay the unit once and the traps will stick."}` : "Marked as studied."),
    h("div", { class: "gd-acts" }, nxt ? h("a", { class: "btn primary", href: `#/nism/${id}/guide/${nxt.n}` }, `Next: ${nxt.title}`) : h("a", { class: "btn primary", href: `#/nism/${id}/mock/1` }, "Take Mock 1"),
      h("a", { class: "btn ghost", href: `#/nism/${id}/guide` }, "All units"), h("a", { class: "btn ghost", href: `#/nism/${id}` }, "Exam page")));
};

/* ——— the unit picker ——— */
function map(root, E, id) {
  const study = Store.get().study || {}, done = E.units.filter(u => study[`nism:${id}:${u.n}`]).length, nextU = E.units.find(u => !study[`nism:${id}:${u.n}`]) || E.units[0], resume = u => +LS.get(`uc.gd.${id}.${u.n}`) > 0 && !study[`nism:${id}:${u.n}`];
  root.replaceChildren(h("div", { class: "gd gd-mapw" }, h("div", { class: "gd-top" }, h("a", { class: "gd-x", href: `#/nism/${id}`, "aria-label": "Close" }, icon("left", 20)), h("b", {}, E.code)),
    h("div", { class: "gd-body" }, h("div", { class: "gd-sc" }, art("happy", "bust", 130), h("h1", { class: "gd-h1" }, E.title), h("p", { class: "gd-lead" }, `${done} of ${E.units.length} units played. Biggest marks first is the smart order.`),
      h("a", { class: "btn primary gd-go", href: `#/nism/${id}/guide/${nextU.n}` }, icon("play", 18), done ? (resume(nextU) ? "Resume: " : "Next up: ") + nextU.title : "Start with Unit 1"),
      h("div", { class: "gd-units" }, E.units.map((u, i) => h("a", { class: "gd-u" + (study[`nism:${id}:${u.n}`] ? " is-done" : ""), href: `#/nism/${id}/guide/${u.n}`, style: st({ "--i": i }) }, h("span", { class: "gd-un" }, study[`nism:${id}:${u.n}`] ? "✓" : String(u.n).padStart(2, "0")), h("span", { class: "gd-ut" }, u.title), h("span", { class: "gd-uw" }, resume(u) ? "Resume" : u.w + "%"), h("i", { class: "gd-ub", style: `--w:${Math.max(6, u.w * 6)}%` }))))))));
}

/* ——— the player ——— */
export function guide(root, id, n) {
  root.replaceChildren(h("div", { class: "gd" }, h("div", { class: "gd-body" }, h("p", { class: "mute", style: "padding:24px" }, "Loading…"))));
  getOne(`nism/${id}`).then(E => {
    if (!n) return map(root, E, id);
    const u = E.units.find(x => x.n === n); if (!u) return void (location.hash = `#/nism/${id}/guide`);
    const ctx = { E, timers: [], score: { ok: 0, bad: 0 }, unlock: () => { gate = false; next.disabled = false; } };
    const sc = [() => ({ el: S.opener(u, ctx) }), () => ({ el: S.hook(u, ctx) }), () => ({ el: S.idea(u) })];
    for (const v of u.visuals || []) if (S[v[0]]) sc.push(() => ({ el: S[v[0]](v, ctx) }));
    if (u.remember) sc.push(() => ({ el: S.remember(u) }));
    if (u.chapter?.length) { const secs = []; for (const b of u.chapter) { if (b[0] === "h") secs.push({ h: b[1], blocks: [] }); else (secs[secs.length - 1] || secs[secs.push({ h: "Overview", blocks: [] }) - 1]).blocks.push(b); } secs.forEach((x, i) => sc.push(() => ({ el: S.read(x, i + 1, secs.length) }))); }
    u.facts.forEach((f, i) => sc.push(() => ({ el: S.fact(f, i + 1, u.facts.length, ctx) })));
    sc.push(() => ({ el: S.recap(u) }));
    (u.tf || []).forEach(q => sc.push(() => quiz("tf", q, ctx)));
    (u.drill || []).forEach(q => sc.push(() => quiz("mc", q, ctx)));
    sc.push(() => ({ el: S.done(u, ctx, id) }));
    const RK = `uc.gd.${id}.${u.n}`; let at = -1, gate = false, told = false;
    const bar = h("div", { class: "gd-bar" }, sc.map(() => h("i", {}))), stage = h("div", { class: "gd-body" }), back = h("button", { class: "btn ghost", type: "button" }, icon("left", 18), "Back"), next = h("button", { class: "btn primary", type: "button" }, "Continue");
    const go = (d, abs) => { const to = abs != null ? abs : at + d; if (to < 0 || to >= sc.length || (d > 0 && gate)) return; ctx.timers.forEach(clearInterval); ctx.timers = []; at = to;
      const s = sc[at](); gate = !!s.gate; const el = s.el; el.classList.add("gd-in"); stage.replaceChildren(el); stage.scrollTop = 0;
      LS.set(RK, String(at >= sc.length - 1 ? 0 : at)); if (!told && at >= Math.floor(sc.length / 2) && at < sc.length - 2) { told = true; const t = h("div", { class: "gd-toast" }, art("joy", "head", 40), h("span", {}, "Halfway there. Nice pace.")); document.querySelector(".gd")?.append(t); setTimeout(() => t.remove(), 2400); }
      [...bar.children].forEach((b, i) => b.className = i < at ? "on" : i === at ? "cur" : ""); back.disabled = at === 0; next.disabled = gate; next.hidden = at === sc.length - 1; back.hidden = at === sc.length - 1; };
    next.addEventListener("click", () => go(1)); back.addEventListener("click", () => go(-1));
    let sx = null; stage.addEventListener("touchstart", e => { sx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener("touchend", e => { if (sx == null) return; const dx = e.changedTouches[0].clientX - sx; sx = null; if (Math.abs(dx) > 70) go(dx < 0 ? 1 : -1); }, { passive: true });
    const key = e => { if (!document.body.contains(stage)) return document.removeEventListener("keydown", key); if (e.key === "ArrowRight") go(1); if (e.key === "ArrowLeft") go(-1); }; document.addEventListener("keydown", key);
    root.replaceChildren(h("div", { class: "gd" + (LS.get("uc.gd.big") === "1" ? " is-big" : "") }, h("div", { class: "gd-top" }, h("a", { class: "gd-x", href: `#/nism/${id}/guide`, "aria-label": "All units" }, icon("left", 20)), bar, h("button", { class: "gd-aa", type: "button", "aria-label": "Bigger text", on: { click: ev => { const on = !document.querySelector(".gd").classList.toggle("is-big"); LS.set("uc.gd.big", on ? "0" : "1"); } } }, "Aa"), h("span", { class: "gd-uc" }, `${u.n}/${E.units.length}`)), stage, h("div", { class: "gd-nav" }, back, next)));
    const saved = +LS.get(RK) || 0; go(0, saved > 0 && saved < sc.length - 1 ? saved : 0);
  }).catch(e => { console.error(e); root.replaceChildren(h("main", { class: "wrap page stack" }, h("h1", { class: "h1" }, "Could not load the guide."), h("a", { class: "btn primary", href: `#/nism/${id}` }, "Back"))); });
}
