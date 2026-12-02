// motion.js — a figure's marks keep their place in the reader's eye when the figure is regrouped (the user, 1 Dec 2026).
//
// A figure that is drawn again from scratch loses the link between a dot before and the same dot after. capture() notes where
// every mark stood on the screen, keyed by its estimate; settle(), called once the figure is drawn again, starts each mark
// where it stood and lets it travel to its new place, fades in what is new and fades out, as a ghost, what left. Everything
// around the marks (labels, bands, intervals) fades in under them. Nothing moves for a reader who asked for reduced motion.
const d3 = window.d3;
const MARKS = "svg.fig circle.mark";
const still = () => !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);

export function capture(root, sel = MARKS) {
  if (still()) return null;
  const at = new Map();
  for (const el of root.querySelectorAll(sel)) {
    const d = el.__data__; if (!d || d.i == null) continue;
    const b = el.getBoundingClientRect();
    at.set(d.i, { x: b.left + b.width / 2, y: b.top + b.height / 2, r: +el.getAttribute("r") || 5, fill: el.getAttribute("fill") });
  }
  return at.size ? { at, scrollX: window.scrollX, scrollY: window.scrollY } : null;
}

export function settle(root, from, sel = MARKS, { move = 750, fade = 350 } = {}) {
  if (!from || still()) return;
  const svg = root.querySelector("svg.fig"); if (!svg) return;
  const box = svg.getBoundingClientRect(), vb = svg.viewBox.baseVal, k = box.width ? vb.width / box.width : 1;
  // where a mark stood, in today's screen coordinates (the page may have scrolled when the card changed its height)
  const sx = window.scrollX - from.scrollX, sy = window.scrollY - from.scrollY;
  const marks = [...root.querySelectorAll(sel)], holders = new Set(marks.map((m) => m.parentNode));
  // what is not a mark fades in under the marks
  const rest = [...svg.children].filter((c) => !holders.has(c)).concat([...holders].flatMap((h) => [...h.children].filter((c) => !c.matches("circle.mark"))));
  d3.selectAll(rest).style("opacity", 0).transition().delay(fade).duration(fade).style("opacity", 1).on("end", function () { this.style.removeProperty("opacity"); });
  const seen = new Set();
  for (const el of marks) {
    const d = el.__data__; if (!d || d.i == null) continue;
    seen.add(d.i);
    const o = from.at.get(d.i), m = d3.select(el);
    if (!o) { m.style("opacity", 0).transition().delay(fade).duration(fade).style("opacity", 1).on("end", function () { this.style.removeProperty("opacity"); }); continue; }
    const b = el.getBoundingClientRect(), dx = (o.x - sx - (b.left + b.width / 2)) * k, dy = (o.y - sy - (b.top + b.height / 2)) * k;
    if (Math.abs(dx) + Math.abs(dy) < 0.5) continue;
    m.attr("transform", `translate(${dx},${dy})`).transition().duration(move).ease(d3.easeCubicInOut).attr("transform", "translate(0,0)").on("end", function () { this.removeAttribute("transform"); });
  }
  // the marks that left: a ghost where each stood, fading out
  const ghosts = d3.select(svg).append("g").attr("class", "ghosts").style("pointer-events", "none");
  for (const [i, o] of from.at) {
    if (seen.has(i)) continue;
    ghosts.append("circle").attr("class", "mark").attr("cx", (o.x - sx - box.left) * k).attr("cy", (o.y - sy - box.top) * k).attr("r", o.r).attr("fill", o.fill).style("fill-opacity", 0.85)
      .transition().duration(fade).style("opacity", 0).remove();
  }
  ghosts.transition().delay(fade + 50).remove();
}
