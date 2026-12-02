/* UpperCrust Academy: boot and routes. */
import { questHome } from "./quest.js";
import { challenge } from "./challenge.js";
import { track, pop } from "./analytics.js";
import { incoming } from "./growth.js";
import { contactPage } from "./contact.js";
import { startTour, tourSeen } from "./tour.js";
import "./monitor.js";
import * as I18n from "./i18n.js";
import { reportError } from "./monitor.js";
import { legalPage, consentGate } from "./legal.js";
import { h, toast, clear } from "./dom.js";
import { loadData, loadTx } from "./data.js";
import { applyAudience } from "./audience.js";
import * as Store from "./store.js";
import * as Auth from "./auth.js";
import { needsVerify } from "./mobileverify.js";
import { frame, isAdmin, notFound } from "./ui.js";
import { renderLesson } from "./lesson.js";
import * as Q from "./quizzes.js";
import * as Home from "./home.js";
import * as Ac from "./academy.js";
import * as Syl from "./syllabus.js";
import * as P from "./practice.js";
import * as A from "./arena.js";
import * as K from "./unlock.js";
import * as PV from "./proveit.js";
import * as Cases from "./cases.js";
import * as Films from "./films.js";
import * as CaseHub from "./casehub.js";
import { initMobile } from "./mobile.js";
import * as C from "./credview.js";
import { board } from "./board.js";
import { review } from "./review.js";
import { fundData } from "./funddata.js";
import { loadLive } from "./holdings.js";
import * as Lib from "./library.js";
import { team } from "./team.js";
import { errorCard, accountWall, saveNudge } from "./ux.js";
import { admin } from "./admin.js";
import * as Careers from "./careers.js";
import * as CareersAdmin from "./careersadmin.js";
import * as Nism from "./nism.js";
import * as NismGuide from "./nismguide.js";
import { toolsPage, toolPage, toolById } from "./tools.js";
import { backend } from "./fb.js";
import { quotesPage } from "./quotes.js";
import { stories } from "./stories.js";
import { course as courseById } from "./data.js";

const root = document.getElementById("app");
const splash = () => h("div", { class: "splash", role: "status", "aria-label": "Loading" }, h("img", { src: "assets/mark.svg", alt: "UpperCrust Academy" }), h("div", { class: "splash-line" }, h("i")), h("p", { class: "splash-t" }, "Preparing your academy"));
const skip = h("button", { style: "position:absolute;left:-999px;top:8px;background:#fff;border:1px solid #DDD9D0;padding:8px 14px;border-radius:8px;z-index:99", on: { focus: e => (e.target.style.left = "8px"), blur: e => (e.target.style.left = "-999px"), click: () => document.getElementById("main")?.focus() } }, "Skip to content");
document.body.prepend(skip);
initMobile();

/* route table: [pattern, view, nav id, title, focus?] */
const ROUTES = [
  [/^$/, () => questHome(), "home", "Home"],
  [/^assess(?:\/([\w-]+))?$/, id => PV.assess(id), "assess", "Exams"],
  [/^courses$/, () => Ac.courses(), "home", "Courses"],
  [/^course\/([\w-]+)$/, id => Home.coursePage(id), "home", "Course"],
  [/^funddata$/, () => (isAdmin() ? fundData() : notFound("Only the administrator can open this.")), "", "Fund data"],
  [/^board$/, () => board(), "me", "Leaderboard", false, "The leaderboard shows learners by name, so it needs an account."],
  [/^review$/, () => review(), "me", "Review and rate", false, "Sign in to rate the Academy."],
  [/^funds$/, () => Lib.funds(), "desk", "Funds"],
  [/^fund\/([\w-]+)$/, id => Lib.fund(id), "desk", "Fund"],
  [/^indices$/, () => Lib.indices(), "desk", "Indices"],
  [/^index\/([\w-]+)$/, id => Lib.index(id), "desk", "Index"],
  [/^practice$/, () => P.practice(), "practice", "Practice"],
  [/^tools$/, () => (K.isOpen("tools") ? toolsPage() : K.lockPage(null, "tools")), "practice", "Money calculators"],
  [/^tool\/([\w-]+)$/, id => toolPage(id, courseById(toolById(id)?.course)?.title) || notFound("That calculator does not exist."), "practice", "Calculator"],
  [/^news$/, () => P.desk(), "desk", "News & Markets"],
  [/^desk$/, () => P.desk(), "desk", "News & Markets"],
  [/^quotes$/, () => quotesPage(), "practice", "Quote bank"],
  [/^quote\/([0-9a-f]{6})$/, id => quotesPage(id), "practice", "Quote bank"],
  [/^lab$/, () => P.lab(), "practice", "Client lab"],
  [/^lab\/([\w-]+)$/, id => P.labScenario(id), "practice", "Client lab"],
  [/^nism$/, () => Nism.hub(), "assess", "NISM prep"],
  [/^nism\/([\w-]+)$/, id => Nism.examPage(id), "assess", "NISM exam"],
  [/^cases$/, () => CaseHub.hub(), "cases", "Case studies"],
  [/^cases\/scams$/, () => Cases.hub("scams"), "cases", "Scams and frauds"],
  [/^cases\/files$/, () => Cases.hub(), "cases", "Case Files"],
  [/^cases\/business$/, () => Films.hub("business"), "cases", "Business stories"],
  [/^(?:cases\/shocks|cases\/films|films)$/, () => Films.hub("shocks"), "cases", "Money events"],
  [/^film\/([\w-]+)$/, id => Films.play(id), "cases", "Case film"],
  [/^me$/, () => C.me(), "me", "Progress"],
  [/^privacy$/, () => legalPage("privacy"), "", "Privacy notice"],
  [/^terms$/, () => legalPage("terms"), "", "Terms of use"],
  [/^disclosures$/, () => legalPage("disclosures"), "", "Disclosures"],
  [/^contact$/, () => contactPage(), "", "Contact us"],
  [/^cert\/([\w-]+)$/, id => C.cert(id), "me", "Certificate", false, "Certificates are issued to a named account."],
  [/^careers-admin$/, () => (isAdmin() ? CareersAdmin.page() : notFound("Only the administrator can open this.")), "", "Careers admin"],
  [/^admin$/, () => (isAdmin() ? admin() : notFound("Only the administrator can open this.")), "", "Admin"],
  [/^team$/, () => (isAdmin() ? team() : notFound("Only the administrator can open this.")), "", "Team"],
  /* full-screen routes draw into the root themselves */
  [/^challenge(?:\/([\w-]+))?$/, c => (c ? challenge(root, c) : K.guard("duel", () => challenge(root, c), root)), "", "Challenge a friend", true],
  [/^case\/([\w-]+)$/, id => Cases.play(root, id), "", "Case file", true],
  [/^stories$/, () => stories(root), "", "Stories", true],
  [/^story\/([\w-]+)$/, id => stories(root, id), "", "Stories", true],
  [/^lesson\/(\d+)$/, n => renderLesson(root, +n), "", "Lesson", true],
  [/^lesson\/(\d+)\/classic$/, n => renderLesson(root, +n, true), "", "Lesson", true],
  [/^quiz\/module\/([\w-]+)\/(\d+)$/, (c, i) => Q.moduleQuiz(root, c, +i), "", "Quiz", true],
  [/^quiz\/exam\/([\w-]+)(?:\/([bih]))?$/, (c, t) => Q.exam(root, c, t || "b"), "", "Exam", true, "Course exams are marked on our servers and lead to a certificate in your name, so they need an account. Lessons and practice quizzes stay open."],
  [/^syllabus\/([\w-]+)\/([bih])$/, (c, t) => Syl.syllabus(c, t), "courses", "Syllabus"],
  [/^nism\/([\w-]+)\/guide(?:\/(\d+))?$/, (id, n) => NismGuide.guide(root, id, +n || 0), "", "NISM guide", true],
  [/^nism\/([\w-]+)\/mock\/(\d)$/, (id, n) => Nism.mock(root, id, +n, /review=1/.test(location.hash)), "", "NISM mock", true, "Mock exams are marked on our servers and your scores are saved to your account. The study guides and unit notes stay open."],
  [/^quiz\/refresh\/([\w-]+)$/, c => Q.refresher(root, c), "", "Refresher", true, "Refreshers renew a certificate, so they need an account."],
  [/^game\/speed$/, () => A.speedRound(root), "", "Speed round", true],
  [/^game\/survive$/, () => K.guard("surv", () => A.survival(root), root), "", "Survival", true],
  [/^quiz\/drill\/([\w-]+)\/(\d+)$/, (c, i) => Q.drill(root, c, +i), "", "Train", true],
  [/^game\/rw$/, () => K.guard("rw", () => A.rightWrong(root), root), "", "Right or wrong", true],
  [/^quiz\/weak$/, () => Q.weak(root), "", "Weak-spot trainer", true],
  [/^quiz\/daily$/, () => Q.daily(root), "", "Daily five", true],
  [/^quiz\/revise$/, () => Q.revise(root), "", "Revise", true],
  [/^quiz\/fund(?:\/(ma|def))?$/, g => Q.fundQuiz(root, g), "", "Fund quiz", true],
  [/^quiz\/holdings(?:\/([\w-]+))?$/, f => Q.holdingsQuiz(root, f), "", "Holdings quiz", true],
  [/^quiz\/market$/, () => Q.marketQuiz(root), "", "Market quiz", true],
  [/^quiz\/index\/([\w-]+)$/, i => Q.indexQuiz(root, i), "", "Index quiz", true],
  [/^quiz\/place$/, () => Q.placement(root), "", "Placement test", true]
];

let ui = null;
function route() {
  if (/^#\/careers(\/|\?|$)/.test(location.hash)) { location.reload(); return; }   /* the careers pages are their own small app */
  const path = location.hash.replace(/^#\/?/, "").split("?")[0].replace(/\/$/, "");
  for (const [re, view, nav, title, focusRoute, acct] of ROUTES) {
    const m = path.match(re);
    if (!m) continue;
    /* A guest who opens something that needs an account sees why, and one button to sign in. Nothing else changes for them. */
    const walled = !!acct && Store.isGuest(), focus = focusRoute && !walled;
    document.title = `${title} · UpperCrust Academy`;
    { const [a, b] = path.split("/"); pop("page:" + (a || "home").replace(/[^\w-]/g, "")); if (b && /^(course|nism|fund|index)$/.test(a) && /^[\w-]{1,50}$/.test(b)) pop(a + ":" + b); }
    ui.show(!focus); ui.active(nav);
    try {
      const out = walled ? accountWall(title, acct) : view(...m.slice(1));
      if (!focus) { clear(root); if (out) root.append(out); if (!walled && nav === "home" && out) saveNudge(out); }
    } catch (e) {
      console.error(e); reportError(e);
      clear(root).append(h("main", { class: "wrap page stack" }, h("h1", { class: "h1" }, "Something went wrong."), h("p", { class: "mute" }, "Reload the page. If it keeps happening, tell the administrator."), h("a", { class: "btn primary", href: "#/" }, "Home")));
    }
    if (!focus) window.scrollTo(0, 0);
    setTimeout(() => { try { K.celebrate(); } catch {} }, 700);
    return;
  }
  ui.show(true); clear(root).append(notFound());
}

async function boot() {
  /* Someone who has signed in on this device before will need the database: start fetching that part of the SDK now, alongside everything else. */
  try { if (Object.keys(localStorage).some(k => /^one:v1:(?!guest$)/.test(k))) backend(); } catch {}
  const pub = location.hash.match(/^#\/verify\/([\w-]+)$/);
  if (pub) {
    document.title = "Verify · UpperCrust Academy";
    root.replaceChildren(C.verify(pub[1]));
    addEventListener("hashchange", () => location.reload());
    return;
  }
  if (/^#\/careers(\/|\?|$)/.test(location.hash)) {
    Careers.mount(root);
    return;
  }
  if (/^#\/contact$/.test(location.hash)) {
    document.title = "Contact us · UpperCrust Academy";
    root.replaceChildren(contactPage());
    addEventListener("hashchange", () => location.reload());
    return;
  }
  const legal = location.hash.match(/^#\/(privacy|terms|disclosures)$/);
  if (legal) {
    document.title = ({ terms: "Terms of use", disclosures: "Disclosures" }[legal[1]] || "Privacy notice") + " · UpperCrust Academy";
    root.replaceChildren(legalPage(legal[1]));
    addEventListener("hashchange", () => location.reload());
    return;
  }
  track("view", true);
  incoming();
  const user = await Auth.start();
  root.replaceChildren(splash());
  try {
    await Promise.all([loadData(), (user ? backend() : Promise.resolve()).then(() => Store.init(user))]);
    await loadLive();
  } catch (e) {
    console.error(e); reportError(e);
    root.replaceChildren(h("main", { class: "wrap page stack" }, errorCard(() => location.reload())));
    return;
  }
  /* One language everywhere: this browser's choice wins; a choice made on another device is picked up once. */
  const sl = Store.get().lang || "en";
  if (I18n.hasPref()) { if (sl !== I18n.getLang()) Store.setLang(I18n.getLang()); }
  else if (sl !== "en" && I18n.remember(sl)) { location.reload(); return; }
  await loadTx(I18n.getLang());
  applyAudience();
  document.addEventListener("one:syncerror", () => toast("Progress saved on this device only. We'll retry."));
  const np = Auth.takeProfile(); if (np) { const { fresh, ...prof } = np; Store.setProfile(prof); if (fresh) track("signup", true); }
  if (!user) {
    /* Guests go straight in. On a first visit to Home they pick who they are (or skip); a link to a lesson or course opens at once. */
    if (!Store.get().onb && !Object.keys(Store.get().done).length && /^#?\/?$/.test(location.hash)) await Auth.welcome({ guest: true });
    if (!Store.get().onb) Store.setOnboarded();
  } else {
  if (!Store.hasConsent()) await consentGate();
  if (!Store.get().onb && !Object.keys(Store.get().done).length) {
    const r = await Auth.welcome();
    Store.setOnboarded();
    if (r === "place") location.hash = "#/quiz/place";
  } else if (!Store.get().door || !Store.get().mobile || !Store.get().name || !Store.contactEmail() || needsVerify()) { await Auth.welcome(); }
  }
  ui = frame(route);
  incoming();
  document.addEventListener("one:tour", () => startTour(Store.uidNow()));
  /* Remember where a lesson was opened from, so Close and Finish return there. */
  let prevHash = location.hash;
  addEventListener("hashchange", () => { try { const nh = location.hash, inLesson = x => /^#\/(lesson|quiz)\//.test(x); if (inLesson(nh) && !inLesson(prevHash)) sessionStorage.setItem("uc.from", prevHash || "#/"); } catch {} prevHash = location.hash; });
  addEventListener("hashchange", route);
  document.addEventListener("one:rerender", route);
  route();
  /* The tour starts on arrival, as before. A guest who followed a link to a lesson, course or calculator is left to read it; they get the tour when they first reach Home. */
  const tourOk = () => !tourSeen(Store.uidNow()) && (user ? !/^#\/(lesson|quiz|syllabus|nism\/[\w-]+\/mock)/.test(location.hash) : /^#?\/?$/.test(location.hash));
  if (tourOk()) setTimeout(() => startTour(Store.uidNow()), 600);
  else if (!user) addEventListener("hashchange", function once() { if (tourOk()) { removeEventListener("hashchange", once); setTimeout(() => { if (tourOk()) startTour(Store.uidNow()); }, 600); } });
}
boot();

/* Offline and "add to home screen": the service worker keeps the app and every opened lesson on the device. */
if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost")) {
  addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
}
