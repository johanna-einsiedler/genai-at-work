// over-time.js — the effects against time: one panel per performance outcome (time saved, output quality), one dot per
// estimate on the percent scale at the date its paper appeared (or, switched, the month its study started), and each
// year's median as a short line across that year. A date known only to the year sits mid-year, drawn hollow. The rows are
// the percent strip's (the same mode and filters), so the two figures always show the same estimates.
import { svgIn, widthOf, legend, countLine, pctText, describeEstimate, esc, findings, andList, median, lc, round1 } from "./shared.js";

const d3 = window.d3;
let basis = "published";          // "published" | "ran"
const KINDS = ["productivity_time", "productivity_quality"];      // the performance effects, as pooled; adoption, usage and the rest are not effects of this kind
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

// "2025-03-14" → {t: Date, exact: true}; "2025-03" → the 15th; "2025" → 1 July, not exact
function when(s) {
  const m = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?/.exec(String(s || ""));
  if (!m) return null;
  const y = +m[1], mo = m[2] ? +m[2] - 1 : 6, d = m[3] ? +m[3] : m[2] ? 15 : 1;
  return { t: new Date(Date.UTC(y, mo, d)), exact: !!m[2], year: y, text: m[3] ? s.slice(0, 10) : m[2] ? s.slice(0, 7) : String(y) };
}

export function drawOverTime(root, rows, model, { tips, tables, classLabel }) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "Effects over time"; root.appendChild(h);
  const cap = document.createElement("p"); cap.className = "caption";
  cap.textContent = "The time-saved and output-quality estimates of the percent strip above, placed at the date their paper appeared or, switched, at the month the study started; the line across each year is that year's median. A paper dated only by its year sits mid-year, drawn hollow. A description, not a trend test: papers differ in tasks, samples and the AI they used.";
  root.appendChild(cap);
  const paperOf = new Map(model.papers.map((p) => [p.title, p]));
  const dateOf = (d) => { const p = paperOf.get(d.title); return p ? when(basis === "ran" ? p.ran : (p.date || p.year)) : null; };
  const kindOf = (d) => d.findingType || d.outcomeClass || "other";
  const mine = rows.filter((d) => d.pct && KINDS.includes(kindOf(d)));                   // the estimates the panels can show
  const nRan = new Set(mine.filter((d) => { const p = paperOf.get(d.title); return p && p.ran; }).map((d) => d.title)).size;
  const nAll = new Set(mine.map((d) => d.title)).size;

  const ctl = document.createElement("div"); ctl.className = "controls";
  ctl.innerHTML = `<button class="seg${basis === "published" ? " on" : ""}" type="button" data-b="published">When the paper appeared</button>`
    + `<button class="seg${basis === "ran" ? " on" : ""}" type="button" data-b="ran">When the study started (${nRan} of ${nAll} studies)</button>`;
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { basis = b.dataset.b; drawOverTime(root, rows, model, { tips, tables, classLabel }); }));
  root.appendChild(ctl);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);

  const placed = rows.filter((d) => d.pct).map((d) => ({ d, w: dateOf(d) })).filter((x) => x.w);
  const kinds = KINDS.map((k) => [k, placed.filter((x) => kindOf(x.d) === k)]).filter(([, xs]) => xs.length);
  if (!kinds.length) { body.innerHTML = `<p class="muted small">No estimates with a date under the current filter.</p>`; return; }

  // the paragraph: per panel, the earlier half of the estimates in time against the later half
  const byYear = (xs) => d3.rollups(xs, (v) => ({ m: median(v.map((x) => x.d.pct.v)), n: v.length }), (x) => x.w.year).sort((a, b) => a[0] - b[0]);
  const label = (w) => (w.exact ? `${MONTHS[w.t.getUTCMonth()]} ${w.t.getUTCFullYear()}` : String(w.year));
  const halves = kinds.filter(([, xs]) => xs.length >= 6).map(([k, xs]) => {
    const o = [...xs].sort((a, b) => a.w.t - b.w.t), h = Math.floor(o.length / 2), early = o.slice(0, h), late = o.slice(h);
    return `for ${lc(classLabel(k))}, the earlier half of the estimates (${basis === "ran" ? "studies started" : "papers"} up to ${label(early[early.length - 1].w)}, ${early.length}) has a median of <b>${pctText(median(early.map((x) => x.d.pct.v)))}</b> and the later half (${late.length}) <b>${pctText(median(late.map((x) => x.d.pct.v)))}</b>`;
  });
  const half = (xs) => { const o = [...xs].sort((a, b) => a.w.t - b.w.t), h = Math.floor(o.length / 2); return xs.length >= 6 ? { earlier_half: { up_to: label(o[h - 1].w), estimates: h, median_pct: round1(median(o.slice(0, h).map((x) => x.d.pct.v))) }, later_half: { from: label(o[h].w), estimates: o.length - h, median_pct: round1(median(o.slice(h).map((x) => x.d.pct.v))) } } : {}; };
  findings(root, halves.length ? `Ordered by when the ${basis === "ran" ? "study started" : "paper appeared"}: ${andList(halves)}. Few estimates per year, many from a handful of studies: read it as a description of the papers so far, not as a trend.`
    : "Too few dated estimates under the current filter to compare earlier and later papers.",
  { key: "effects.over_time", data: { basis: basis === "ran" ? "the month the study started" : "the date the paper appeared",
    by_kind: kinds.map(([k, xs]) => ({ kind: k, label: classLabel(k), estimates: xs.length, studies: new Set(xs.map((x) => x.d.study)).size, by_year: byYear(xs).map(([y, o]) => ({ year: y, estimates: o.n, median_pct: round1(o.m) })), ...half(xs) })) } });

  const W = widthOf(body), cols = W >= 900 ? kinds.length : 1, gap = 22;
  const PW = Math.floor((W - gap * (cols - 1)) / cols), PH = 250, m = { l: 46, r: 10, t: 26, b: 30 };
  const all = placed.filter((x) => kinds.some(([k]) => k === kindOf(x.d)));
  const t0 = d3.min(all, (x) => x.w.t), t1 = d3.max(all, (x) => x.w.t);
  const x0 = new Date(Date.UTC(t0.getUTCFullYear(), 0, 1)), x1 = new Date(Date.UTC(t1.getUTCFullYear() + 1, 0, 1));
  const vals = all.map((x) => x.d.pct.v);
  const lo = Math.max(-80, Math.min(-50, d3.min(vals))), hi = Math.min(400, Math.max(100, d3.max(vals)));      // beyond these, a dot sits at the edge
  const grid = document.createElement("div"); grid.style.cssText = `display:grid;grid-template-columns:repeat(${cols},minmax(0,1fr));gap:${gap}px`;
  body.appendChild(grid);
  for (const [k, xs] of kinds) {
    const cell = document.createElement("div"); grid.appendChild(cell);
    const svg = svgIn(cell, PW, PH, `${classLabel(k)} over time`);
    const x = d3.scaleUtc().domain([x0, x1]).range([m.l, PW - m.r]);
    const y = d3.scaleSymlog().constant(10).domain([lo, hi]).range([PH - m.b, m.t]).clamp(true);
    const ticks = [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= y.domain()[0] && t <= y.domain()[1]);
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", (t) => y(t)).attr("y2", (t) => y(t));
    svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", y(0)).attr("y2", y(0));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(3));
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${PH - m.b})`).call(d3.axisBottom(x).ticks(d3.utcYear.every(1)).tickFormat(d3.utcFormat("%Y")).tickSize(3));
    svg.append("text").attr("class", "label").attr("x", m.l).attr("y", 14).style("font-weight", "600")
      .text(`${classLabel(k)} · ${new Set(xs.map((v) => v.d.study)).size} studies, ${xs.length} estimates`);
    // each year's median, a line across the year (two or more estimates)
    const meds = byYear(xs).filter(([, o]) => o.n >= 2);
    svg.append("g").selectAll("line.med").data(meds).join("line").attr("class", "med")
      .attr("x1", ([yr]) => x(new Date(Date.UTC(yr, 0, 15)))).attr("x2", ([yr]) => x(new Date(Date.UTC(yr, 11, 15))))
      .attr("y1", ([, o]) => y(o.m)).attr("y2", ([, o]) => y(o.m)).attr("stroke", "var(--ink)").attr("stroke-width", 2).attr("stroke-linecap", "round");
    svg.append("g").selectAll("text.med").data(meds).join("text").attr("class", "axistitle")
      .attr("x", ([yr]) => x(new Date(Date.UTC(yr, 6, 1)))).attr("y", ([, o]) => y(o.m) - 6).attr("text-anchor", "middle").style("pointer-events", "none")
      .text(([, o]) => pctText(o.m));
    const dots = svg.append("g").selectAll("circle").data(xs).join("circle")
      .attr("class", "mark")
      .attr("cx", (v) => x(v.w.t)).attr("cy", (v) => y(v.d.pct.v)).attr("r", 4)
      .attr("fill", (v) => (v.w.exact ? "var(--c1d)" : "var(--paper)")).attr("stroke", "var(--c1d)").attr("stroke-width", (v) => (v.w.exact ? 1 : 1.6))
      .attr("fill-opacity", 0.8);
    tips.mark(dots, (v) => describeEstimate(v.d, "pct", tables, { extraNote: `${basis === "ran" ? "Study started" : "Paper appeared"}: ${v.w.text}${v.w.exact ? "" : " (year only, placed mid-year)"}` }));
  }
  legend(root, [
    { label: "an estimate, the date known to the month or day", colour: "var(--c1d)", round: true },
    { label: "the date known only to the year (placed mid-year)", hollow: true, round: true },
    { label: "the year's median (two or more estimates)", colour: "var(--ink)" },
  ]);
  const shown = all, yearOnly = shown.filter((x) => !x.w.exact).length, edge = shown.filter((x) => x.d.pct.v < lo || x.d.pct.v > hi).length;
  const pool = rows.filter((d) => d.pct && KINDS.includes(kindOf(d))).length;
  countLine(root, `${shown.length} of ${pool} time-saved and output-quality estimates on the percent scale have a ${basis === "ran" ? "study start" : "publication date"}${yearOnly ? `; ${yearOnly} of them only a year` : ""}${edge ? `; ${edge} beyond the axis, drawn at its edge` : ""}. The other kinds of outcome are in the strip above.`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${shown.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Kind of outcome</th><th>Outcome</th><th>${basis === "ran" ? "Study started" : "Appeared"}</th><th>% vs reference</th></tr></thead><tbody>`
    + [...shown].sort((a, b) => a.w.t - b.w.t).map((v) => `<tr><td>${esc(v.d.study)}</td><td>${esc(classLabel(kindOf(v.d)))}</td><td>${esc(v.d.measure)}</td><td>${esc(v.w.text)}</td><td class="n">${pctText(v.d.pct.v)}</td></tr>`).join("")
    + "</tbody></table></div>";
  root.appendChild(det);
}
