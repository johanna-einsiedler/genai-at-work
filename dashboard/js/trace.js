// trace.js — what makes "every number is traceable" easy to find and to use (the user, 1 Dec 2026).
//
// traceHint(): one line above the figures saying what a mark does, in the words of the device: hover and click with a mouse,
// tap on a touch screen (the stylesheet shows the one that applies).
// tapNearest(): on a touch screen a tap pins the passage under the figure (the floating tooltip is off there, css/style.css),
// but a dot is a small target for a finger. A tap inside a figure that misses every mark goes to the nearest small mark within
// reach, as if it had been hit.
const REACH = 24, SMALL = 44;                                         // CSS px: how far a finger may miss; marks larger than this need no help

export function traceHint(before) {
  if (!before || document.querySelector(".trace-hint")) return null;
  const p = document.createElement("p"); p.className = "trace-hint wrap";
  p.innerHTML = `<i aria-hidden="true"></i><span class="by-mouse">Every dot and bar is traceable: hover one to see the passage the number was taken from, click to keep it open.</span>`
    + `<span class="by-touch">Every dot and bar is traceable: tap one to see the passage the number was taken from.</span>`;
  before.before(p);
  return p;
}

export function tapNearest(scope = document) {
  const coarse = window.matchMedia && window.matchMedia("(pointer: coarse)");
  scope.addEventListener("click", (ev) => {
    if (!coarse || !coarse.matches || !ev.isTrusted || !(ev.target instanceof Element) || ev.target.closest(".ml-mark, button, a, summary, input, select")) return;
    const svg = ev.target.closest("svg.fig"); if (!svg) return;
    let best = null, near = REACH;
    for (const m of svg.querySelectorAll(".ml-mark")) {
      const b = m.getBoundingClientRect(); if (b.width > SMALL || b.height > SMALL) continue;
      const d = Math.hypot(b.left + b.width / 2 - ev.clientX, b.top + b.height / 2 - ev.clientY);
      if (d < near) { near = d; best = m; }
    }
    if (!best) return;
    svg.querySelectorAll(".ml-mark.hover").forEach((m) => m.classList.remove("hover"));
    best.classList.add("hover");                                       // the mark the passage belongs to stays outlined
    best.dispatchEvent(new MouseEvent("click", { bubbles: true, clientX: ev.clientX, clientY: ev.clientY }));
  });
}
