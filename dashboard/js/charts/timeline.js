// timeline.js — papers over time: one lane per category of a dimension of the record (task label,
// research design, AI role, sample), one dot per paper at its publication month. A paper with
// several categories appears in each of its lanes. No stacking: the lanes share one time axis.
import { svgIn, widthOf, legend, countLine, colourScale, esc } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
const ym = (p) => (p.date && p.date.length >= 7 ? p.date.slice(0, 7) : (p.date || p.year) ? `${String(p.date || p.year).slice(0, 4)}-07` : null);   // a year alone sits in July
const monthLabel = (k) => `${MONTHS[+k.slice(5, 7) - 1]} ’${k.slice(2, 4)}`;
const nextMonth = (k) => { let y = +k.slice(0, 4), m = +k.slice(5, 7) + 1; if (m > 12) { m = 1; y++; } return `${y}-${String(m).padStart(2, "0")}`; };

export function drawTimeline(root, model, { tables, labelOf, studies, tips }) {
  root.innerHTML = "";
  const dims = {
    task: { label: "Task", of: (p) => [...new Set(p.tasks.map((t) => code(t.get("task_label")) || "other"))], name: (k) => labelOf(tables.entries, "task_label", k), note: "a paper with several task types has a dot in each of their lanes" },
    design: { label: "Research design", of: (p) => [code((p.fields.research_design || {}).value) || "not recorded"], name: (k) => labelOf(null, "research_design", k, studies), note: "" },
    role: { label: "AI role", of: (p) => [...new Set(p.arms.filter((a) => a.get("is_baseline") !== true).map((a) => code(a.get("ai_role")) || "none"))], name: (k) => labelOf(tables.arms, "ai_role", k), note: "a paper with several AI roles among its treatment arms has a dot in each of their lanes" },
    sample: { label: "Sample", of: (p) => [...new Set(p.arms.map((a) => code(a.get("sample_population_type"))).filter(Boolean))], name: (k) => labelOf(tables.arms, "sample_population_type", k), note: "a paper with several population types among its arms has a dot in each of their lanes" },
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
    const keys = [], per = papers.map((p) => { const ks = dim.of(p); keys.push(...ks); return { p, ks }; });
    const colour = colourScale(keys);
    const catOf = (k) => (colour.keys.includes(k) ? k : "other");
    const lanes = colour.keys;                                                 // most papers first, "other" last
    const laneName = (k) => (k === "other" ? `other (${colour.folded.map(dim.name).join(", ")})` : dim.name(k));
    const months = []; if (papers.length) { let k = d3.min(papers, ym), end = d3.max(papers, ym); while (k <= end && months.length < 120) { months.push(k); k = nextMonth(k); } }
    const W = Math.min(980, widthOf(body)), left = Math.min(210, Math.max(120, W * 0.24)), right = 16, top = 8, bottom = 48, band = 32;
    const H = top + lanes.length * band + bottom;
    const svg = svgIn(body, W, H, "papers over time");
    const x = d3.scalePoint().domain(months).range([left + 8, W - right]).padding(0.5);
    const y = d3.scaleBand().domain(lanes).range([top, top + lanes.length * band]);
    svg.append("g").attr("class", "grid").selectAll("line").data(months.filter((m, i) => i % 3 === 0)).join("line").attr("x1", (m) => x(m)).attr("x2", (m) => x(m)).attr("y1", top).attr("y2", top + lanes.length * band);
    svg.append("g").selectAll("line.sep").data(lanes).join("line").attr("class", "grid").attr("x1", 0).attr("x2", W).attr("y1", (k) => y(k) + band).attr("y2", (k) => y(k) + band);
    svg.append("g").selectAll("text").data(lanes).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (k) => y(k) + band / 2 + 4)
      .text((k) => (k === "other" ? "other" : dim.name(k))).each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 10 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    const every = Math.max(1, Math.ceil(months.length / Math.max(6, W / 70)));
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${top + lanes.length * band})`)
      .call(d3.axisBottom(x).tickValues(months.filter((m, i) => i % every === 0)).tickFormat(monthLabel).tickSize(3))
      .selectAll("text").attr("transform", "translate(0,8) rotate(-40)").attr("text-anchor", "end").attr("dx", "-4").attr("dy", "2");
    // one dot per paper and lane; the dots of one month and lane sit on a small grid so none hides another
    const pts = per.flatMap(({ p, ks }) => [...new Set(ks.map(catOf))].map((k) => ({ p, k, ks, m: ym(p) })));
    for (const [, g] of d3.groups(pts, (d) => `${d.k}|${d.m}`)) {
      g.sort((a, b) => a.p.study.localeCompare(b.p.study));
      const n = g.length, perCol = 3, cols = Math.ceil(n / perCol);
      g.forEach((d, i) => { const col = Math.floor(i / perCol), row = i % perCol, rows = Math.min(perCol, n - col * perCol); d.dx = (col - (cols - 1) / 2) * 9; d.dy = (row - (rows - 1) / 2) * 8.5; });
    }
    const dots = svg.append("g").selectAll("circle").data(pts).join("circle").attr("class", "mark")
      .attr("cx", (d) => x(d.m) + d.dx).attr("cy", (d) => y(d.k) + band / 2 + d.dy).attr("r", 4.2).attr("fill", (d) => colour.of(d.k));
    tips.mark(dots, (d) => ({ title: `${d.p.study} · ${monthLabel(d.m)}`, subtitle: d.p.title,
      values: [{ label: dim.label, text: d.ks.map((k) => (colour.keys.includes(k) ? dim.name(k) : `${dim.name(k)} (other)`)).join(", ") }],
      rows: d.p.tasks.length && d.p.tasks[0].i != null ? [{ unit: "entries", row: d.p.tasks[0].i }] : [] }));
    legend(body, lanes.map((k) => ({ label: laneName(k), colour: colour.of(k), round: true })));
    countLine(body, `${papers.length} papers by publication month${yearOnly ? ` (${yearOnly} dated by year only, placed in July)` : ""}, one dot per paper in each lane it belongs to${dim.note ? `; ${dim.note}` : ""}.`);
  }
}
