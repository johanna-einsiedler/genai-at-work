// fold.js — the Experimental Evidence page shows its first section in full and every later one as its heading, which unfolds
// on a click (the user, 5 Dec 2026: "try only the first part shown on the page, the rest as headlines that open").
// A folded section keeps its width (css: no display:none), so its figures are drawn at their size while folded and are ready
// the moment it opens. A link to a section or to anything inside one (the jump bar, a shared #address) opens it.
(function () {
  const sections = [...document.querySelectorAll("main > section[id]")].slice(1);
  const open = (sec, on) => {
    sec.classList.toggle("open", on);
    const h = sec.querySelector(":scope > .wrap > h2");
    if (h) h.setAttribute("aria-expanded", String(on));
  };
  for (const sec of sections) {
    const h = sec.querySelector(":scope > .wrap > h2");
    if (!h) continue;
    sec.classList.add("fold");
    h.setAttribute("role", "button");
    h.setAttribute("tabindex", "0");
    h.insertAdjacentHTML("beforeend", '<span class="fold-hint" aria-hidden="true"></span>');
    open(sec, false);
    h.addEventListener("click", () => open(sec, !sec.classList.contains("open")));
    h.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(sec, !sec.classList.contains("open")); } });
  }
  // a hash that points into a folded section opens it, then scrolls to the target
  const follow = () => {
    const id = decodeURIComponent(location.hash.slice(1));
    const el = id && document.getElementById(id);
    const sec = el && el.closest("section.fold");
    if (!sec) return;
    open(sec, true);
    requestAnimationFrame(() => el.scrollIntoView({ block: "start" }));
  };
  window.addEventListener("hashchange", follow);
  follow();
  window.__unfoldAll = () => sections.forEach((s) => open(s, true));   // for the headless tools that read every figure
})();
