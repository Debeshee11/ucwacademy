/* Phone helpers: back-to-top, offline notice, tap the active tab to go to the top, keyboard-aware tab bar, iPhone install hint. */
import { h } from "./dom.js";
const get = k => { try { return localStorage.getItem(k); } catch { return null; } }, set = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
const reduce = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const toTop = () => scrollTo({ top: 0, behavior: reduce() ? "auto" : "smooth" });

export function initMobile() {
  /* 1. Back to top on long pages */
  const up = h("button", { class: "m-up", type: "button", "aria-label": "Back to top", hidden: true, onclick: toTop }, "↑");
  document.body.append(up);
  let tick = false;
  addEventListener("scroll", () => { if (tick) return; tick = true; requestAnimationFrame(() => { tick = false; up.hidden = scrollY < innerHeight * 1.6; }); }, { passive: true });
  addEventListener("hashchange", () => { up.hidden = true; });

  /* 2. Offline / back online notice */
  const note = h("div", { class: "m-off", role: "status", hidden: true });
  document.body.append(note);
  let t;
  const say = (msg, ok) => { note.textContent = msg; note.className = "m-off" + (ok ? " ok" : ""); note.hidden = false; clearTimeout(t); if (ok) t = setTimeout(() => { note.hidden = true; }, 2600); };
  addEventListener("offline", () => say("You are offline. Lessons you opened before still work.", false));
  addEventListener("online", () => say("Back online.", true));
  if (!navigator.onLine) say("You are offline. Lessons you opened before still work.", false);

  /* 3. Tap the tab you are on: back to the top of that page */
  document.addEventListener("click", e => {
    const a = e.target.closest?.(".tabs a"); if (!a) return;
    const hr = a.getAttribute("href") || "";
    if (a.getAttribute("aria-current") === "page" && (location.hash || "#/") === hr) { e.preventDefault(); toTop(); }
  });

  /* 4. Hide the tab bar while the keyboard is open so it never covers what you type */
  document.addEventListener("focusin", e => { if (e.target.matches?.("input:not([type=checkbox]):not([type=radio]):not([type=range]),textarea,select")) document.body.classList.add("kb-open"); });
  document.addEventListener("focusout", () => { setTimeout(() => { if (!document.activeElement?.matches?.("input,textarea,select")) document.body.classList.remove("kb-open"); }, 80); });

  /* 5. iPhone: one gentle hint to add the site to the Home Screen (second visit onwards, once) */
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) && !navigator.standalone && !matchMedia("(display-mode: standalone)").matches;
  const visits = (+get("uc.visits") || 0) + 1; set("uc.visits", String(visits));
  if (ios && visits >= 3 && !get("uc.a2hs")) {
    setTimeout(() => {
      const bar = h("div", { class: "m-a2hs", role: "region", "aria-label": "Add to Home Screen" },
        h("span", {}, "Open faster: tap ", h("b", {}, "Share"), ", then ", h("b", {}, "Add to Home Screen"), "."),
        h("button", { type: "button", "aria-label": "Dismiss" }, "×"));
      const close = e => { try { e && e.preventDefault(); e && e.stopPropagation(); } catch (_) {} try { set("uc.a2hs", "1"); } catch (_) {} bar.remove(); };
      bar.addEventListener("click", close); bar.addEventListener("touchend", close, { passive: false });
      setTimeout(() => { try { set("uc.a2hs", "1"); } catch (_) {} bar.remove(); }, 9000);
      document.body.append(bar);
    }, 4000);
  }
}
