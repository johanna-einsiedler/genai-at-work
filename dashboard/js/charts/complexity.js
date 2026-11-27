// complexity.js — the task-complexity section of the analysis page (the user, 27 Nov 2026): (a) the four dimensions as the
// pairwise judge read them, (b) how the tasks spread on each, (c) two dimensions against each other with the medians as the
// cross, one dot per study or per task, (d) the ranking within one task type. The positions come from
// scripts/dashboard/complexity_data.py (a Bradley–Terry fit of the model's pairwise judgments on neutral task cards); the task
// types from the task_types sidecar where it has the task, else the release's label.
import { svgIn, widthOf, esc, findings, legend, tailRank, about, lc } from "./shared.js";
import { classifyDirection } from "./radial.js";
import { pickHeadlines } from "../derive.js";
import { modeRows } from "./effects.js";

const d3 = window.d3;
const DIMS = ["K", "G", "I", "R"];
let rankLabel = null;

// one record per task with its study, its task type and its positions
function tasksOf(cx, model, tables, taskTypes) {
  const byRid = new Map(model.papers.filter((p) => p.rid).map((p) => [p.rid, p]));
  const types = new Set((taskTypes && taskTypes.task_types) || ["single_task", "bundle", "general_work"]);
  const dropped = model.dropped || {};
  return cx.tasks.filter((t) => !dropped[t.rid]).map((t) => {
    const p = byRid.get(t.rid);
    const tt = taskTypes && taskTypes.tasks ? taskTypes.tasks[`${t.rid}|${t.task}`] : null;
    let label;
    if (tt && tt.entry_type) label = tt.task_label || (tt.entry_type === "bundle" || tt.entry_type === "general_work" ? tt.entry_type : types.has(tt.entry_type) ? "other" : "not_a_task");
    else { const e = p && p.tasks.find((x) => x.get("task_id") === t.task); label = e ? String(e.get("task_label") || "other").replace(/^other:\s*/, "") : "other"; }
    return { ...t, study: p ? p.study : t.rid, title: p ? p.title : "", label, components: tt ? tt.components || [] : [] };
  }).filter((t) => t.label !== "not_a_task");
}

const dimTitle = (cx, c) => (cx.dims.find((d) => d.code === c) || {}).title || c;
const posText = (v) => `${v > 0 ? "+" : ""}${v.toFixed(2)}`;

function describeTask(t, cx, labelName) {
  return {
    title: `${t.study} · ${t.name}`,
    subtitle: `${labelName(t.label)}${t.components && t.components.length ? `: ${t.components.map(labelName).join(", ")}` : ""} · rank ${t.rank} of ${cx.tasks.length}`,
    values: DIMS.map((c) => ({ label: dimTitle(cx, c), text: `${posText(t[c])} ± ${t[c + "_se"].toFixed(2)}` })).concat([{ label: "mean", text: posText(t.mean) }]),
    note: [t.what ? `What was done: ${t.what}` : "", t.who ? `Who did it: ${t.who}` : ""].filter(Boolean).join("\n") || undefined,
  };
}

// (a) the four dimensions: one paragraph and a line per dimension, the full rubric and the method in a fold (the user, 27 Nov 2026)
function drawDefs(root, cx) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "The four dimensions"; root.appendChild(h);
  const intro = document.createElement("p"); intro.className = "cx-intro";
  intro.innerHTML = `Each task is placed on four dimensions of complexity, by a model comparing tasks two at a time. A task's <b>position</b> on a dimension says how much more or less complex it is than the other ${cx.tasks.length} tasks: 0 is the centre, and a task one unit higher is judged the more complex one in about three comparisons out of four. A task is more complex when:`;
  root.appendChild(intro);
  const short = { K: "the task needs specialised knowledge, beyond what a first-year university student brings", G: "the way to a good result is hard to see, and a wrong route makes the task fail",
    I: "the task combines different kinds of work, and an early mistake is hard to spot and costly to undo", R: "the task needs much more than what is handed to the person: large materials to work through, special tools or context-specific knowledge" };
  const ul = document.createElement("ul"); ul.className = "cx-short";
  ul.innerHTML = cx.dims.map((d) => `<li><b>${esc(d.title)}</b>: ${esc(d.short || short[d.code] || "")}.</li>`).join("");
  root.appendChild(ul);
  const det = document.createElement("details"); det.className = "about cx-full";
  const tidy = (s) => { s = String(s || "").replace(/\*([^*]+)\*/g, "$1").trim(); return s.charAt(0).toUpperCase() + s.slice(1); };
  det.innerHTML = `<summary>The full definitions and how the positions were made</summary>`
    + `<p>Each task's card says what was done, by whom, and quotes the passages of the paper a reader needs; it carries nothing of a model's reading. A model (${esc(cx.model)}) was shown two cards of different studies at a time and said, for each dimension, which task is the more complex one or that they are the same; every pair was judged in both orders, each task against about 16 others. A Bradley–Terry model turns the judgments into a position per task and dimension, with a standard error. These are the model's judgments; they have not yet been checked against people's.</p>`
    + `<div class="cx-defs">` + cx.dims.map((d) => `<div class="cx-def"><h4>${esc(d.title)}</h4>`
      + `<p><span class="cx-k">More complex</span>${esc(tidy(d.more))}</p><p><span class="cx-k">Less complex</span>${esc(tidy(d.less))}</p>`
      + `<p class="cx-stat">${d3.format(",")(d.comparisons)} comparisons · ${Math.round(100 * d.position_agreement)}% of pairs judged alike in both orders · median standard error ${d.median_se.toFixed(2)}</p></div>`).join("") + `</div>`;
  root.appendChild(det);
}

// (b) the spread on each dimension
function drawDist(root, cx, tasks, tips, labelName) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "How the tasks spread on each dimension"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const all = tasks.flatMap((t) => DIMS.map((c) => t[c]));
  const lo = Math.floor(d3.min(all) * 2) / 2, hi = Math.ceil(d3.max(all) * 2) / 2, step = 0.25;
  const W = widthOf(body), cols = W < 640 ? 2 : 4, pw = Math.floor((W - 8 * (cols - 1)) / cols) - 1, ph = 170;
  const wrap = document.createElement("div"); wrap.className = "cx-small"; wrap.style.gridTemplateColumns = `repeat(${cols}, minmax(0, 1fr))`; body.appendChild(wrap);
  const floor = {};
  for (const c of DIMS) {
    const vals = tasks.map((t) => t[c]); floor[c] = vals.filter((v) => v < d3.min(vals) + 0.5).length;
    const cell = document.createElement("div"); cell.className = "cx-cell"; wrap.appendChild(cell);
    const t = document.createElement("div"); t.className = "cx-celltitle"; t.textContent = { K: "Knowledge & education", G: "Goal & path", I: "Interdependence", R: "Resources & context" }[c]; cell.appendChild(t);
    const m = { l: 30, r: 6, t: 6, b: 24 };
    const svg = svgIn(cell, pw, ph, `${dimTitle(cx, c)}: distribution of ${tasks.length} task positions`);
    const x = d3.scaleLinear().domain([lo, hi]).range([m.l, pw - m.r]);
    const counts = d3.bin().domain([lo, hi]).thresholds(d3.range(lo, hi + 1e-9, step))(tasks.map((x0) => x0[c]));
    const y = d3.scaleLinear().domain([0, d3.max(counts, (b) => b.length) || 1]).nice().range([ph - m.b, m.t]);
    svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(4)).join("line").attr("x1", m.l).attr("x2", pw - m.r).attr("y1", (v) => y(v)).attr("y2", (v) => y(v));
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${ph - m.b})`).call(d3.axisBottom(x).ticks(6).tickSize(3));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(4).tickSize(0));
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", m.t).attr("y2", ph - m.b);
    const groups = counts.map((b) => ({ x0: b.x0, x1: b.x1, items: tasks.filter((t) => t[c] >= b.x0 && (t[c] < b.x1 || (b.x1 === hi && t[c] <= hi))) }));
    const bars = svg.append("g").selectAll("rect").data(groups.filter((g) => g.items.length)).join("rect").attr("class", "cx-bar")
      .attr("x", (g) => x(g.x0) + 0.5).attr("width", (g) => Math.max(1, x(g.x1) - x(g.x0) - 1)).attr("y", (g) => y(g.items.length)).attr("height", (g) => y(0) - y(g.items.length));
    tips.mark(bars, (g) => ({ title: `${dimTitle(cx, c)}: ${posText(g.x0)} to ${posText(g.x1)}`, values: [{ label: "tasks", value: g.items.length }],
      note: g.items.slice(0, 14).map((t) => `${t.study} · ${t.name} (${labelName(t.label)})`).join("\n") + (g.items.length > 14 ? `\n… and ${g.items.length - 14} more` : "") }));
  }
  const n = tasks.length, spread = DIMS.map((c) => ({ c, s: d3.deviation(tasks, (t) => t[c]) }));
  findings(root, `On knowledge and education, interdependence and resources and context, <b>${floor.K}, ${floor.I} and ${floor.R}</b> of the ${n} tasks sit within half a unit of the lowest position: the model rarely tells these tasks apart, so their order among themselves means little. Goal and path is spread more evenly (${floor.G} tasks near its floor).`,
    { key: "complexity.distribution", data: { tasks: n, near_floor: floor, sd: Object.fromEntries(spread.map((x) => [x.c, Math.round(100 * x.s) / 100])) } });
  about(root, "One histogram per dimension: how many tasks have a position in each band of 0.25. Hover a bar for its tasks. The positions are relative to this set of tasks: 0 is its centre, not a threshold of complexity.");
}

// (c) complexity against the effect on one outcome (the user, 27 Nov 2026): one dot per task, its complexity position across
// (the mean of the four dimensions or one of them), up the effect of the AI on the chosen outcome from the task's headline
// estimates (AI against no AI): in percent (the median of its estimates on the percent scale) or as the direction of its tested
// estimates (better when every one is significantly better, worse when every one is significantly worse, otherwise no clear or
// mixed). Colour is the task type.
const OUTCOMES = [["productivity_time", "Time saved"], ["productivity_quality", "Output quality"]];
let xBy = "mean", outKind = "productivity_time", effMode = "direction";
const pctTxt = (v) => `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`;
const DIRS3 = [{ k: "worse", label: "Worse (p < 0.05)" }, { k: "mixed", label: "No clear or mixed effect" }, { k: "better", label: "Better (p < 0.05)" }];
function drawQuad(root, cx, tasks, tips, labelName, model, effRows, colour) {
  root.innerHTML = "";
  const outName = (OUTCOMES.find(([k]) => k === outKind) || [, outKind])[1];
  const h = document.createElement("h3"); h.textContent = "Task complexity and the effect of the AI"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const seg = (lab, items, cur, attr) => `<span class="ctllab">${lab}</span><div class="controls">` + items.map(([k, t]) => `<button type="button" class="seg${k === cur ? " on" : ""}" data-${attr}="${k}">${esc(t)}</button>`).join("") + `</div>`;
  const rowA = document.createElement("div"); rowA.className = "ctlrow"; rowA.innerHTML = seg("Outcome", OUTCOMES, outKind, "o") + seg("Effect as", [["direction", "direction (more tasks)"], ["pct", "percent change"], ["g", "Hedges' g (SD)"]], effMode, "e");
  const rowB = document.createElement("div"); rowB.className = "ctlrow"; rowB.innerHTML = seg("Complexity", [["mean", "Mean of the four"], ...DIMS.map((c) => [c, dimTitle(cx, c)])], xBy, "x");
  body.append(rowA, rowB);
  const redraw = () => drawQuad(root, cx, tasks, tips, labelName, model, effRows, colour);
  rowA.querySelectorAll("button[data-o]").forEach((b) => b.addEventListener("click", () => { outKind = b.dataset.o; redraw(); }));
  rowA.querySelectorAll("button[data-e]").forEach((b) => b.addEventListener("click", () => { effMode = b.dataset.e; redraw(); }));
  rowB.querySelectorAll("button[data-x]").forEach((b) => b.addEventListener("click", () => { xBy = b.dataset.x; redraw(); }));
  // the task's estimates of the chosen kind
  const byTitle = new Map(model.papers.filter((p) => p.rid).map((p) => [p.title, p.rid]));
  // the headline estimates: in percent, among the estimates on the percent or standardised scale (effects.js modeRows); as a direction,
  // among every tested estimate, as the count figure picks them (radial.js rowsForKind)
  const dirHead = () => {
    const ev = model.rows.filter((d) => d.role !== "reference" && d.findingType === outKind && classifyDirection(d) !== null);
    const hd = new Set(pickHeadlines(ev.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
    return ev.filter((d) => hd.has(d.i));
  };
  // Hedges' g (the user, 27 Nov 2026): a reported standardised difference (d or g), Hedges' g from both arms' means, SDs and n, or a
  // regression coefficient the paper reports in SD units; sign turned so that positive = the AI arm better; only randomised and
  // quasi-experiments whose unit of analysis is the individual (aggregate outcomes have smaller SDs and look larger in SD units)
  const fv = (x) => (x && typeof x === "object" ? x.value : x);
  const EXPERIMENT = /rct$|quasi_experiment|randomized experiment/;
  const gOf = (d) => {
    if (d.g && d.g.v != null) return d.g.v;
    const ev = Number(d.row.get("effect_value"));
    if (d.effType === "regression_coefficient" && /^(sds?|standard deviations?|sd units?)$/i.test((d.effUnits || "").trim()) && Number.isFinite(ev)) return ev * (d.direction === "down" ? -1 : 1);
    return null;
  };
  const gOk = (d) => EXPERIMENT.test(String(fv((d.fields || {}).research_design) || "")) && String(fv((d.fields || {}).unit_of_analysis) || "") === "individual";
  const gHead = () => {
    const ev = model.rows.filter((d) => d.role !== "reference" && d.findingType === outKind && gOf(d) != null);
    const hd = new Set(pickHeadlines(ev.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
    return ev.filter((d) => hd.has(d.i));
  };
  const gAll = effMode === "g" ? gHead() : [];
  const gLeft = gAll.filter((d) => !gOk(d));
  const est = new Map();
  for (const d of (effMode === "pct" ? effRows : effMode === "g" ? gAll.filter(gOk) : dirHead())) {
    if (d.findingType !== outKind) continue;
    const k = `${byTitle.get(d.title)}:${d.task}`; if (!est.has(k)) est.set(k, []); est.get(k).push(d);
  }
  const xv = (t) => (xBy === "mean" ? t.mean : t[xBy]);
  const units = [];
  for (const t of tasks) {
    const ds = est.get(`${t.rid}:${t.task}`) || [];
    if (effMode === "pct") {
      const ps = ds.filter((d) => d.pct);
      if (ps.length) units.push({ ...t, y: d3.median(ps, (d) => d.pct.v), n: ps.length, rows: ps });
    } else if (effMode === "g") {
      if (ds.length) units.push({ ...t, y: d3.median(ds, gOf), n: ds.length, rows: ds });
    } else {
      const tested = ds.filter((d) => ["improved", "null", "worse"].includes(classifyDirection(d)));
      if (!tested.length) continue;
      const cs = tested.map(classifyDirection);
      const dir = cs.every((c) => c === "improved") ? "better" : cs.every((c) => c === "worse") ? "worse" : "mixed";
      units.push({ ...t, dir, n: tested.length, nb: cs.filter((c) => c === "improved").length, nw: cs.filter((c) => c === "worse").length, rows: tested });
    }
  }
  if (!units.length) { body.insertAdjacentHTML("beforeend", `<p class="muted small">No task has a headline estimate of ${esc(outName.toLowerCase())} ${effMode === "pct" ? "on the percent scale" : effMode === "g" ? "as a standardised difference in an experiment at the individual level" : "with a test"}.</p>`); return; }
  const numeric = effMode !== "direction";
  const W = Math.min(980, widthOf(body)), H = numeric ? Math.min(560, Math.max(360, W * 0.55)) : 330, m = { l: numeric ? 64 : 170, r: 18, t: 16, b: 46 };
  const svg = svgIn(body, W, H, `${outName} against task complexity: ${units.length} tasks`);
  const ext = d3.extent(tasks, xv), x = d3.scaleLinear().domain([ext[0] - 0.2, ext[1] + 0.2]).range([m.l, W - m.r]);
  svg.append("g").attr("class", "grid").selectAll("line.gx").data(x.ticks(8)).join("line").attr("x1", (v) => x(v)).attr("x2", (v) => x(v)).attr("y1", m.t).attr("y2", H - m.b);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.b})`).call(d3.axisBottom(x).ticks(8).tickSize(3));
  svg.append("text").attr("class", "axistitle").attr("x", W - m.r).attr("y", H - 6).attr("text-anchor", "end").text(`${xBy === "mean" ? "complexity, mean of the four dimensions" : dimTitle(cx, xBy)} → more complex`);
  svg.append("line").attr("class", "cx-median").attr("x1", x(d3.median(tasks, xv))).attr("x2", x(d3.median(tasks, xv))).attr("y1", m.t).attr("y2", H - m.b);
  let yOf;
  if (effMode === "g") {
    const M = Math.min(3, Math.max(1, Math.ceil(d3.max(units, (u) => Math.abs(u.y)) * 2) / 2));
    const y = d3.scaleLinear().domain([-M, M]).range([H - m.b, m.t]).clamp(true);
    const ticks = d3.range(-M, M + 1e-9, M > 2 ? 1 : 0.5);
    svg.append("g").attr("class", "grid").selectAll("line.gy").data(ticks).join("line").attr("x1", m.l).attr("x2", W - m.r).attr("y1", (v) => y(v)).attr("y2", (v) => y(v));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}`).tickSize(3));
    svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", W - m.r).attr("y1", y(0)).attr("y2", y(0));
    svg.append("text").attr("class", "axistitle").attr("transform", `translate(14,${m.t}) rotate(-90)`).attr("text-anchor", "end").text(`${outName.toLowerCase()} with the AI, Hedges' g (SD) →`);
    yOf = (u) => y(u.y);
  } else if (effMode === "pct") {
    const M = Math.min(200, Math.max(50, d3.max(units, (u) => Math.abs(u.y))));
    const y = d3.scaleSymlog().constant(10).domain([-M, M]).range([H - m.b, m.t]).clamp(true);
    const ticks = [-200, -100, -50, -20, 0, 20, 50, 100, 200].filter((t) => Math.abs(t) <= M);
    svg.append("g").attr("class", "grid").selectAll("line.gy").data(ticks).join("line").attr("x1", m.l).attr("x2", W - m.r).attr("y1", (v) => y(v)).attr("y2", (v) => y(v));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(3));
    svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", W - m.r).attr("y1", y(0)).attr("y2", y(0));
    svg.append("text").attr("class", "axistitle").attr("transform", `translate(14,${m.t}) rotate(-90)`).attr("text-anchor", "end").text(`${outName.toLowerCase()} with the AI, % vs the reference arm →`);
    yOf = (u) => y(u.y);
  } else {
    const band = d3.scaleBand().domain(DIRS3.map((d) => d.k).reverse()).range([m.t, H - m.b]).padding(0.12);
    svg.append("g").selectAll("rect.cx-band").data(DIRS3).join("rect").attr("class", "band").attr("x", m.l).attr("width", W - m.l - m.r)
      .attr("y", (d) => band(d.k)).attr("height", band.bandwidth()).attr("fill", (d, i) => (i % 2 ? "var(--surface-2)" : "transparent"));
    svg.append("g").selectAll("text.cx-bandlab").data(DIRS3).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (d) => band(d.k) + band.bandwidth() / 2 + 4)
      .text((d) => `${d.label} · ${units.filter((u) => u.dir === d.k).length}`);
    yOf = (u) => band(u.dir) + band.bandwidth() * (0.18 + 0.64 * hashUnit(`${u.rid}:${u.task}`));
  }
  const dots = svg.append("g").selectAll("circle").data(units).join("circle").attr("class", "mark")
    .attr("cx", (u) => x(xv(u))).attr("cy", yOf).attr("r", 5.5).attr("fill", (u) => colour.of(u.label)).style("fill-opacity", 0.9);
  tips.mark(dots, (u) => {
    const d = describeTask(u, cx, labelName);
    d.values = [{ label: xBy === "mean" ? "complexity, mean" : dimTitle(cx, xBy), text: posText(xv(u)) },
      effMode === "g" ? { label: `${outName.toLowerCase()}, g`, text: `${u.y > 0 ? "+" : ""}${u.y.toFixed(2)} SD` + (u.n > 1 ? ` (median of ${u.n})` : "") }
      : effMode === "pct" ? { label: outName.toLowerCase(), text: pctTxt(u.y) + (u.n > 1 ? ` (median of ${u.n})` : "") }
        : { label: outName.toLowerCase(), text: `${DIRS3.find((x0) => x0.k === u.dir).label}: ${u.nb} better, ${u.nw} worse of ${u.n} tested` }];
    d.rows = u.rows.slice(0, 6).map((r) => ({ unit: "results", row: r.i, study: u.study }));
    d.columns = [{ column: "effect_value", label: "reported effect" }, { column: "p_value", label: "p" }];
    return d;
  });
  const keys = colour.keys.filter((k) => k !== "other" && units.some((u) => u.label === k));
  const rest = [...new Set(units.filter((u) => !keys.includes(u.label)).map((u) => labelName(u.label)))];
  legend(root, keys.map((k) => ({ label: labelName(k), colour: colour.of(k), round: true }))
    .concat(rest.length ? [{ label: `other task types (${rest.join(", ")})`, colour: colour.of("__none__"), round: true }] : []));
  // the paragraph: the more against the less complex half of the tasks shown
  const med = d3.median(units, xv), hi = units.filter((u) => xv(u) > med), lo = units.filter((u) => xv(u) <= med);
  const cName = xBy === "mean" ? "mean complexity" : lc(dimTitle(cx, xBy));
  let text, data;
  if (effMode === "g") {
    const rho = spearman(units.map(xv), units.map((u) => u.y)), gt = (v) => `${v > 0 ? "+" : ""}${v.toFixed(2)}`;
    text = `<b>${units.length}</b> of the ${tasks.length} tasks have a headline estimate of ${outName.toLowerCase()} as a standardised difference from a randomised or quasi-experiment at the individual level${gLeft.length ? ` (${gLeft.length} such estimates from other designs or from teams are left out)` : ""}. The median is g = ${gt(d3.median(units, (u) => u.y))}; the more complex half by ${cName} has a median of ${gt(d3.median(hi, (u) => u.y))}, the less complex half ${gt(d3.median(lo, (u) => u.y))} (rank correlation ${rho.toFixed(2)}).`;
    data = { outcome: outKind, mode: "g", tasks: units.length, left_out: gLeft.length, x: xBy, spearman: Math.round(100 * rho) / 100, median_g: d3.median(units, (u) => u.y), more_complex_median: d3.median(hi, (u) => u.y), less_complex_median: d3.median(lo, (u) => u.y) };
  } else if (effMode === "pct") {
    const rho = spearman(units.map(xv), units.map((u) => u.y));
    text = `<b>${units.length}</b> of the ${tasks.length} tasks have a headline estimate of ${outName.toLowerCase()} on the percent scale. The more complex half by ${cName} has a median change of ${pctTxt(d3.median(hi, (u) => u.y))}, the less complex half ${pctTxt(d3.median(lo, (u) => u.y))} (rank correlation ${rho.toFixed(2)}).`;
    data = { outcome: outKind, mode: "pct", tasks: units.length, x: xBy, spearman: Math.round(100 * rho) / 100, more_complex_median: d3.median(hi, (u) => u.y), less_complex_median: d3.median(lo, (u) => u.y) };
  } else {
    const share = (us) => (us.length ? `${Math.round(100 * us.filter((u) => u.dir === "better").length / us.length)}%` : "—");
    text = `<b>${units.length}</b> of the ${tasks.length} tasks have a tested headline estimate of ${outName.toLowerCase()}: ${units.filter((u) => u.dir === "better").length} better with the AI, ${units.filter((u) => u.dir === "mixed").length} no clear or mixed, ${units.filter((u) => u.dir === "worse").length} worse. In the more complex half by ${cName}, ${share(hi)} were better; in the less complex half, ${share(lo)}.`;
    data = { outcome: outKind, mode: "direction", tasks: units.length, x: xBy, counts: Object.fromEntries(DIRS3.map((d) => [d.k, units.filter((u) => u.dir === d.k).length])), more_complex_better: share(hi), less_complex_better: share(lo) };
  }
  findings(root, text + " A description of the papers' estimates, not a test.", { key: "complexity.effects", data });
  about(root, `Each dot is a task: across, its complexity position (0 = the centre of the ${tasks.length} tasks; the dashed line is their median); up, the effect of the AI on ${outName.toLowerCase()} from the task's headline estimates, AI against no AI. `
    + (effMode === "g" ? "As Hedges' g: the difference between the AI arm and the no-AI arm in standard deviations of the outcome (0.2 is usually read as small, 0.5 as medium, 0.8 as large), from a d or g the paper reports, from both arms' means, SDs and sizes (Hedges' small-sample correction applied), or from a regression coefficient the paper gives in SD units; the median where a task has several. Only randomised and quasi-experiments whose unit is the individual: outcomes of teams, firms or platforms vary less, so the same gain looks larger in SD units. A homogeneous sample (one occupation) also has a smaller spread than a crowd sample. Time saved is better read in percent; few time estimates come in SD units."
      : effMode === "pct" ? "In percent: the median of its estimates on the percent scale; the axis is compressed beyond ±20% and clamped at the edge. Many quality estimates are regression coefficients or differences on rating scales and have no percent; switch to direction to see those tasks."
      : "As a direction: better when every tested estimate is significantly better (p < 0.05), worse when every one is significantly worse, otherwise no clear or mixed; dots are spread within their band only to keep them apart.") + " Colour is the task type.");
}
function hashUnit(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return ((h >>> 0) % 1000) / 1000; }
function spearman(a, b) { const ra = rankOf(a), rb = rankOf(b), ma = d3.mean(ra), mb = d3.mean(rb); return d3.sum(ra, (v, i) => (v - ma) * (rb[i] - mb)) / Math.sqrt(d3.sum(ra, (v) => (v - ma) ** 2) * d3.sum(rb, (v) => (v - mb) ** 2)) || 0; }
function rankOf(xs) { const o = xs.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]); const r = new Array(xs.length); o.forEach(([, i], k) => { r[i] = k; }); return r; }

// (d) the ranking within one task type
function drawRank(root, cx, tasks, tips, labelName) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "Ranking within a task type"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const groups = d3.groups(tasks, (t) => t.label).sort((a, b) => tailRank(a[0]) - tailRank(b[0]) || b[1].length - a[1].length);
  if (!rankLabel || !groups.some(([k]) => k === rankLabel)) rankLabel = groups[0][0];
  const ctl = document.createElement("div"); ctl.className = "ctlrow";
  ctl.innerHTML = `<span class="ctllab">Task type</span><select class="seg" aria-label="task type">`
    + groups.map(([k, ts]) => `<option value="${esc(k)}"${k === rankLabel ? " selected" : ""}>${esc(labelName(k))} (${ts.length} ${ts.length === 1 ? "task" : "tasks"})</option>`).join("") + `</select>`;
  body.appendChild(ctl);
  ctl.querySelector("select").addEventListener("change", (e) => { rankLabel = e.target.value; drawRank(root, cx, tasks, tips, labelName); });
  const rows = (groups.find(([k]) => k === rankLabel) || [null, []])[1].slice().sort((a, b) => b.mean - a.mean);
  const ext = d3.extent(tasks.flatMap((t) => DIMS.flatMap((c) => [t[c] - t[c + "_se"], t[c] + t[c + "_se"]])));
  const W = Math.min(980, widthOf(body)), narrow = W < 700, left = narrow ? 150 : Math.min(300, W * 0.3), cols = [...DIMS, "mean"];
  const gap = 10, pw = (W - left - gap * (cols.length - 1)) / cols.length, rowH = 22, top = 34, bottom = 26, H = top + bottom + rows.length * rowH;
  const svg = svgIn(body, W, H, `Ranking within ${labelName(rankLabel)}: ${rows.length} tasks`);
  const yOf = (i) => top + i * rowH + rowH / 2;
  svg.append("g").selectAll("rect.band").data(rows.filter((_, i) => i % 2)).join("rect").attr("class", "band").attr("x", 0).attr("width", W)
    .attr("y", (t) => yOf(rows.indexOf(t)) - rowH / 2).attr("height", rowH).attr("fill", "var(--surface-2)");
  svg.append("g").selectAll("text.rowlabel").data(rows).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (t, i) => yOf(i) + 4)
    .text((t, i) => `${i + 1}. ${t.study} · ${t.name}`)
    .each(function () { const s0 = d3.select(this); let s = s0.text(); while (this.getComputedTextLength() > left - 12 && s.length > 8) { s = s.slice(0, -4); s0.text(s + "…"); } });
  cols.forEach((c, k) => {
    const x0 = left + k * (pw + gap), x = d3.scaleLinear().domain([Math.floor(ext[0]), Math.ceil(ext[1])]).range([x0 + 4, x0 + pw - 4]);
    const g = svg.append("g");
    g.append("text").attr("class", "cx-coltitle").attr("x", x0 + 4).attr("y", 14).text({ K: "Knowledge", G: "Goal & path", I: "Interdependence", R: "Resources", mean: "Mean of the four" }[c]);
    g.append("g").attr("class", "grid").selectAll("line").data(x.ticks(4)).join("line").attr("x1", (v) => x(v)).attr("x2", (v) => x(v)).attr("y1", top - 6).attr("y2", H - bottom);
    g.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(4).tickSize(3));
    g.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top - 6).attr("y2", H - bottom);
    if (c !== "mean") g.selectAll("line.ci").data(rows).join("line").attr("class", "ci").attr("x1", (t) => x(t[c] - t[c + "_se"])).attr("x2", (t) => x(t[c] + t[c + "_se"])).attr("y1", (t, i) => yOf(i)).attr("y2", (t, i) => yOf(i));
    const dots = g.selectAll("circle").data(rows).join("circle").attr("class", c === "mean" ? "mark cx-mean" : "mark").attr("cx", (t) => x(t[c])).attr("cy", (t, i) => yOf(i)).attr("r", 3.8)
      .attr("fill", c === "mean" ? "var(--stroke)" : "var(--blue)");
    tips.mark(dots, (t) => describeTask(t, cx, labelName));
  });
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} tasks as a table</summary><div class="tablewrap"><table><thead><tr><th>Rank here</th><th>Rank of ${cx.tasks.length}</th><th>Study</th><th>Task</th>${DIMS.map((c) => `<th>${esc(dimTitle(cx, c))}</th>`).join("")}<th>Mean</th></tr></thead><tbody>`
    + rows.map((t, i) => `<tr><td class="n">${i + 1}</td><td class="n">${t.rank}</td><td>${esc(t.study)}</td><td>${esc(t.name)}</td>${DIMS.map((c) => `<td class="n">${posText(t[c])} ± ${t[c + "_se"].toFixed(2)}</td>`).join("")}<td class="n">${posText(t.mean)}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
  about(root, "The tasks of the chosen type, ranked by the mean of their four positions. Each column is one dimension on the same scale for every task type, so a type's tasks can be read against the whole set; the line is ±1 standard error of the position. The rank of all tasks is in the table and on hover.");
}

export function drawComplexity(roots, ctx) {
  const { cx, model, tables, taskTypes, tips, colour, labelName } = ctx;
  if (!cx || !cx.tasks || !cx.tasks.length) { for (const r of Object.values(roots)) if (r) r.innerHTML = `<p class="muted small">No complexity positions in this release yet.</p>`; return; }
  const tasks = tasksOf(cx, model, tables, taskTypes);
  const fig = (el, draw) => { if (!el) return; try { draw(el); } catch (e) { console.error("complexity:", e); el.innerHTML = `<p class="muted small">This figure could not be drawn; reload the page.</p>`; } };
  fig(roots.defs, (el) => drawDefs(el, cx));
  fig(roots.dist, (el) => drawDist(el, cx, tasks, tips, labelName));
  const effRows = modeRows(ctx.effModel || model, { mode: "main" });                 // the headline estimates, AI against no AI
  fig(roots.quad, (el) => drawQuad(el, cx, tasks, tips, labelName, ctx.effModel || model, effRows, colour));
  fig(roots.rank, (el) => drawRank(el, cx, tasks, tips, labelName));
}
