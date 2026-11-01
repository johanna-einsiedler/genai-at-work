// timeline-bars.js — papers over time as stacked bars, the layout of the earlier site: the dimension buttons
// above, the legend as a row, one bar per publication month segmented by task label, research design,
// AI role or sample, every month on the axis. (The lanes version is charts/timeline.js.)
import { svgIn, widthOf, legend, countLine, colourScale, esc } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const ym = (p) => (p.date && p.date.length >= 7 ? p.date.slice(0, 7) : (p.date || p.year) ? `${String(p.date || p.year).slice(0, 4)}-07` : null);
const monthLabel = (k) => `${MONTHS[+k.slice(5, 7) - 1]} ’${k.slice(2, 4)}`;
const nextMonth = (k) => { let y = +k.slice(0, 4), m = +k.slice(5, 7) + 1; if (m > 12) { m = 1; y++; } return `${y}-${String(m).padStart(2, "0")}`; };

export function drawTimelineBars(root, model, { tables, labelOf, studies, tips }) {
  root.innerHTML = "";
  const dims = {
    task: { label: "Task", of: (p) => [...new Set(p.tasks.map((t) => code(t.get("task_label")) || "other"))], name: (k) => labelOf(tables.entries, "task_label", k), note: "a paper counts once per task type it covers, so the bars can sum higher than the paper count" },
    design: { label: "Research design", of: (p) => [code((p.fields.research_design || {}).value) || "not recorded"], name: (k) => labelOf(null, "research_design", k, studies), note: "" },
    role: { label: "AI role", of: (p) => [...new Set(p.arms.filter((a) => a.get("is_baseline") !== true).map((a) => code(a.get("ai_role")) || "none"))], name: (k) => labelOf(tables.arms, "ai_role", k), note: "a paper counts once per AI role among its treatment arms" },
    sample: { label: "Sample", of: (p) => [...new Set(p.arms.map((a) => code(a.get("sample_population_type"))).filter(Boolean))], name: (k) => labelOf(tables.arms, "sample_population_type", k), note: "a paper counts once per population type among its arms" },
  };
  const state = { dim: "task" };
  const head = document.createElement("div"); head.innerHTML = `<div class="eyebrow" style="margin-bottom:6px">Papers over time</div><div class="controls" id="tl-controls"></div>`;
  root.appendChild(head);
  const body = document.createElement("div"); root.appendChild(body);
  const ctl = head.querySelector("#tl-controls");
  ctl.innerHTML = Object.entries(dims).map(([k, d]) => `<button class="seg${k === state.dim ? " on" : ""}" data-dim="${k}">${esc(d.label)}</button>`).join("");
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.dim = b.dataset.dim; ctl.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); draw(); }));
  draw();

  function draw() {
    body.innerHTML = "";
    const dim = dims[state.dim];
    const papers = model.papers.filter((p) => ym(p));
    const yearOnly = papers.filter((p) => !(p.date && p.date.length >= 7)).length;
    const keys = [], cells = new Map();                                    // month → category → papers
    for (const p of papers) for (const k of dim.of(p)) { keys.push(k); const m = ym(p); if (!cells.has(m)) cells.set(m, new Map()); const c = cells.get(m); if (!c.has(k)) c.set(k, []); c.get(k).push(p); }
    const colour = colourScale(keys);
    const months = []; if (papers.length) { let k = d3.min(papers, ym), end = d3.max(papers, ym); while (k <= end && months.length < 120) { months.push(k); k = nextMonth(k); } }
    const cats = colour.keys.map((k) => (k === "other" ? "other" : k));
    const catOf = (k) => (colour.keys.includes(k) ? k : "other");
    const stacks = months.map((m) => { const c = cells.get(m) || new Map(); const seg = {}; for (const [k, ps] of c) seg[catOf(k)] = (seg[catOf(k)] || []).concat(ps); return { m, seg }; });
    const leg = legend(body, colour.keys.map((k) => ({ label: k === "other" ? `other (${colour.folded.map(dim.name).join(", ")})` : dim.name(k), colour: colour.of(k) })));
    leg.style.margin = "4px 0 10px";
    const W = Math.min(1060, widthOf(body)), left = 44, right = 10, top = 10, bottom = 58, H = 300;
    const svg = svgIn(body, W, H, "papers over time");
    const x = d3.scaleBand().domain(months).range([left, W - right]).paddingInner(0.25);
    const ymax = Math.max(2, d3.max(stacks, (s) => d3.sum(Object.values(s.seg), (v) => v.length)) || 0);
    const y = d3.scaleLinear().domain([0, ymax]).nice().range([H - bottom, top]);
    svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(Math.min(ymax, 6))).join("line").attr("x1", left).attr("x2", W - right).attr("y1", y).attr("y2", y);
    svg.append("g").attr("class", "axis").attr("transform", `translate(${left},0)`).call(d3.axisLeft(y).ticks(Math.min(ymax, 6)).tickFormat(d3.format("d")).tickSize(3));
    svg.append("text").attr("class", "axistitle").attr("transform", `translate(11,${(top + H - bottom) / 2}) rotate(-90)`).attr("text-anchor", "middle").text("↑ papers");
    const every = Math.max(1, Math.ceil(months.length / Math.max(6, W / 34)));
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
      .call(d3.axisBottom(x).tickValues(months.filter((m, i) => i % every === 0)).tickFormat(monthLabel).tickSize(3))
      .selectAll("text").attr("transform", "translate(0,6) rotate(-45)").attr("text-anchor", "end").attr("dx", "-4").attr("dy", "2");
    const segs = [];
    for (const s of stacks) { let y0 = 0; for (const k of cats) { const ps = s.seg[k]; if (!ps || !ps.length) continue; segs.push({ m: s.m, k, ps, y0, y1: y0 + ps.length }); y0 += ps.length; } }
    const marks = svg.append("g").selectAll("rect").data(segs).join("rect").attr("class", "mark")
      .attr("x", (d) => x(d.m)).attr("width", x.bandwidth()).attr("y", (d) => y(d.y1)).attr("height", (d) => Math.max(1, y(d.y0) - y(d.y1) - 1))
      .attr("rx", 0).attr("fill", (d) => colour.of(d.k)).style("stroke", "none");   // the stylesheet strokes every .mark; the bars go without
    tips.mark(marks, (d) => ({ title: `${monthLabel(d.m)} · ${d.k === "other" ? "other" : dim.name(d.k)}`, values: [{ label: "papers", value: d.ps.length }],
      note: d.ps.map((p) => `${p.study}: ${p.title}`).join(" · ") }));
    countLine(body, `${papers.length} papers by publication month${yearOnly ? ` (${yearOnly} dated by year only, placed in July)` : ""}${dim.note ? `; ${dim.note}` : ""}.`);
  }
}
