// complexity.js — the task-complexity section of the analysis page (the user, 27 Nov 2026): (a) the four dimensions as the
// pairwise judge read them, (b) how the tasks spread on each, (c) two dimensions against each other with the medians as the
// cross, one dot per study or per task, (d) the ranking within one task type. The positions come from
// scripts/dashboard/complexity_data.py (a Bradley–Terry fit of the model's pairwise judgments on neutral task cards); the task
// types from the task_types sidecar where it has the task, else the release's label.
import { svgIn, widthOf, esc, findings, tailRank, about, lc } from "./shared.js";
import { modeRows } from "./effects.js";

const d3 = window.d3;
const DIMS = ["K", "G", "I", "R"];
let colourBy = "mean", rankLabel = null;

// one record per task with its study, its task type and its positions
function tasksOf(cx, model, tables, taskTypes) {
  const byRid = new Map(model.papers.filter((p) => p.rid).map((p) => [p.rid, p]));
  const types = new Set((taskTypes && taskTypes.task_types) || ["single_task", "bundle", "general_work"]);
  return cx.tasks.map((t) => {
    const p = byRid.get(t.rid);
    const tt = taskTypes && taskTypes.tasks ? taskTypes.tasks[`${t.rid}|${t.task}`] : null;
    let label;
    if (tt && tt.entry_type) label = tt.task_label || (tt.entry_type === "bundle" || tt.entry_type === "general_work" ? tt.entry_type : types.has(tt.entry_type) ? "other" : "not_a_task");
    else { const e = p && p.tasks.find((x) => x.get("task_id") === t.task); label = e ? String(e.get("task_label") || "other").replace(/^other:\s*/, "") : "other"; }
    return { ...t, study: p ? p.study : t.rid, title: p ? p.title : "", label, components: tt ? tt.components || [] : [] };
  });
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

// (a) the four dimensions
function drawDefs(root, cx) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "The four dimensions"; root.appendChild(h);
  const intro = document.createElement("p"); intro.className = "cx-intro";
  intro.innerHTML = `Each task's card says what was done, by whom, and quotes the passages of the paper a reader needs; it carries nothing of a model's reading. `
    + `A model (${esc(cx.model)}) was shown two cards of different studies at a time and said, for each dimension, which task is the more complex one or that they are the same; `
    + `every pair was judged in both orders, each task against about 16 others. A Bradley–Terry model turns the judgments into a <b>position</b> per task and dimension: `
    + `0 is the centre of the ${cx.tasks.length} tasks, and a task one unit higher than another is judged the more complex one in about three comparisons out of four. `
    + `These are the model's judgments; they have not yet been checked against people's.`;
  root.appendChild(intro);
  const grid = document.createElement("div"); grid.className = "cx-defs";
  const tidy = (s) => { s = String(s || "").replace(/\*([^*]+)\*/g, "$1").trim(); return s.charAt(0).toUpperCase() + s.slice(1); };
  grid.innerHTML = cx.dims.map((d) => `<div class="cx-def"><h4>${esc(d.title)}</h4>`
    + `<p><span class="cx-k">More complex</span>${esc(tidy(d.more))}</p><p><span class="cx-k">Less complex</span>${esc(tidy(d.less))}</p>`
    + `<p class="cx-stat">${d3.format(",")(d.comparisons)} comparisons · ${Math.round(100 * d.position_agreement)}% of pairs judged alike in both orders · median standard error ${d.median_se.toFixed(2)}</p></div>`).join("");
  root.appendChild(grid);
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

// (c) time saved against output quality, coloured by complexity (the user, 27 Nov 2026): one dot per task with a headline
// estimate of both, at the median of its headline estimates of each kind (percent change, positive = the AI arm better), zero
// as the cross; the colour is the task's complexity on a continuous scale, the mean of the four dimensions or one of them
function effectsByTask(model, effRows) {
  const byTitle = new Map(model.papers.filter((p) => p.rid).map((p) => [p.title, p.rid]));
  const out = new Map();
  for (const d of effRows) {
    if (!d.pct || (d.findingType !== "productivity_time" && d.findingType !== "productivity_quality")) continue;
    const rid = byTitle.get(d.title); if (!rid) continue;
    const k = `${rid}:${d.task}`; if (!out.has(k)) out.set(k, { time: [], quality: [] });
    out.get(k)[d.findingType === "productivity_time" ? "time" : "quality"].push(d);
  }
  return out;
}
const SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"];   // one hue, light to dark (dataviz blue ramp)
const pctTxt = (v) => `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`;
function drawQuad(root, cx, tasks, tips, labelName, model, effRows) {
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = "Time saved and output quality, by task complexity"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const measures = [["mean", "Mean of the four"], ...DIMS.map((c) => [c, dimTitle(cx, c)])];
  const ctl = document.createElement("div"); ctl.className = "ctlrow";
  ctl.innerHTML = `<span class="ctllab">Colour by</span><div class="controls">` + measures.map(([c, t]) => `<button type="button" class="seg${c === colourBy ? " on" : ""}" data-m="${c}">${esc(t)}</button>`).join("") + `</div>`;
  body.appendChild(ctl);
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { colourBy = b.dataset.m; drawQuad(root, cx, tasks, tips, labelName, model, effRows); }));
  const eff = effectsByTask(model, effRows);
  const units = tasks.map((t) => {
    const e = eff.get(`${t.rid}:${t.task}`);
    if (!e || !e.time.length || !e.quality.length) return null;
    return { ...t, tv: d3.median(e.time, (d) => d.pct.v), qv: d3.median(e.quality, (d) => d.pct.v), nt: e.time.length, nq: e.quality.length, rowsT: e.time, rowsQ: e.quality };
  }).filter(Boolean);
  if (!units.length) { body.insertAdjacentHTML("beforeend", `<p class="muted small">No task has a headline estimate of both time saved and output quality on the percent scale.</p>`); return; }
  const W = Math.min(980, widthOf(body)), H = Math.min(620, Math.max(380, W * 0.62)), m = { l: 72, r: 18, t: 18, b: 46 };
  const svg = svgIn(body, W, H, `Time saved against output quality: ${units.length} tasks, coloured by complexity`);
  // symmetric axes so that zero is the middle; compressed beyond ±20% like the percent strip; extremes clamped
  const M = Math.min(200, Math.max(50, d3.max(units, (u) => Math.max(Math.abs(u.tv), Math.abs(u.qv)))));
  const x = d3.scaleSymlog().constant(10).domain([-M, M]).range([m.l, W - m.r]).clamp(true), y = d3.scaleSymlog().constant(10).domain([-M, M]).range([H - m.b, m.t]).clamp(true);
  const ticks = [-200, -100, -50, -20, 0, 20, 50, 100, 200].filter((t) => Math.abs(t) <= M);
  svg.append("g").attr("class", "grid").selectAll("line.gx").data(ticks).join("line").attr("x1", (v) => x(v)).attr("x2", (v) => x(v)).attr("y1", m.t).attr("y2", H - m.b);
  svg.append("g").attr("class", "grid").selectAll("line.gy").data(ticks).join("line").attr("x1", m.l).attr("x2", W - m.r).attr("y1", (v) => y(v)).attr("y2", (v) => y(v));
  const fmt = (t) => `${t > 0 ? "+" : ""}${t}%`;
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.b})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat(fmt).tickSize(3));
  svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat(fmt).tickSize(3));
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", m.t).attr("y2", H - m.b);
  svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", W - m.r).attr("y1", y(0)).attr("y2", y(0));
  svg.append("text").attr("class", "axistitle").attr("x", W - m.r).attr("y", H - 6).attr("text-anchor", "end").text("time saved with the AI, % vs the reference arm →");
  svg.append("text").attr("class", "axistitle").attr("transform", `translate(14,${m.t}) rotate(-90)`).attr("text-anchor", "end").text("output quality with the AI, % →");
  const q = [{ hx: 1, hy: 1, t: "faster and better" }, { hx: 0, hy: 1, t: "slower, better" }, { hx: 0, hy: 0, t: "slower and worse" }, { hx: 1, hy: 0, t: "faster, worse" }]
    .map((d) => ({ ...d, n: units.filter((u) => (u.tv > 0) === !!d.hx && (u.qv > 0) === !!d.hy).length }));
  svg.append("g").selectAll("text.cx-q").data(q).join("text").attr("class", "cx-q")
    .attr("x", (d) => (d.hx ? W - m.r - 6 : m.l + 6)).attr("y", (d) => (d.hy ? m.t + 14 : H - m.b - 8)).attr("text-anchor", (d) => (d.hx ? "end" : "start"))
    .text((d) => `${d.t} · ${d.n} ${d.n === 1 ? "task" : "tasks"}`);
  // the colour: the chosen complexity measure over all tasks of the run, so a colour means the same position in every view
  const val = (t) => (colourBy === "mean" ? t.mean : t[colourBy]);
  const dom = d3.extent(tasks, val);
  const cont = d3.scaleLinear().domain(d3.range(SEQ.length).map((k) => dom[0] + (k / (SEQ.length - 1)) * (dom[1] - dom[0]))).range(SEQ).interpolate(d3.interpolateRgb);
  const dots = svg.append("g").selectAll("circle").data([...units].sort((a, b) => val(a) - val(b))).join("circle").attr("class", "mark")
    .attr("cx", (u) => x(u.tv)).attr("cy", (u) => y(u.qv)).attr("r", 6.5).attr("fill", (u) => cont(val(u)));
  tips.mark(dots, (u) => {
    const d = describeTask(u, cx, labelName);
    d.values = [{ label: "time saved", text: pctTxt(u.tv) + (u.nt > 1 ? ` (median of ${u.nt})` : "") }, { label: "quality", text: pctTxt(u.qv) + (u.nq > 1 ? ` (median of ${u.nq})` : "") },
      { label: colourBy === "mean" ? "complexity, mean" : dimTitle(cx, colourBy), text: posText(val(u)) }];
    d.rows = [...u.rowsT, ...u.rowsQ].slice(0, 6).map((r) => ({ unit: "results", row: r.i, study: u.study }));
    d.columns = [{ column: "effect_value", label: "reported effect" }, { column: "mean", label: "mean" }];
    return d;
  });
  // the colour key: a gradient from the least to the most complex task of the run
  const key = document.createElement("div"); key.className = "cx-key";
  key.innerHTML = `<span class="cx-keylab">${esc(colourBy === "mean" ? "Complexity, mean of the four" : dimTitle(cx, colourBy))}</span><span>less complex ${posText(dom[0])}</span>`
    + `<span class="cx-grad" style="background: linear-gradient(90deg, ${SEQ.join(", ")})"></span><span>${posText(dom[1])} more complex</span>`;
  root.appendChild(key);
  // the paragraph: the quadrants, and the effects of the more against the less complex half of these tasks
  const medC = d3.median(units, val), hi = units.filter((u) => val(u) > medC), lo = units.filter((u) => val(u) <= medC);
  const mt = (us, k) => pctTxt(d3.median(us, (u) => u[k]));
  findings(root, `<b>${units.length}</b> of the ${tasks.length} tasks have a headline estimate of both time saved and output quality. ${q[0].n} were faster and better with the AI, ${q[3].n} faster but worse, ${q[1].n} slower but better and ${q[2].n} slower and worse. `
    + `By ${colourBy === "mean" ? "the mean complexity" : lc(dimTitle(cx, colourBy))}, the more complex half has a median time saving of ${mt(hi, "tv")} and a median quality change of ${mt(hi, "qv")}, the less complex half ${mt(lo, "tv")} and ${mt(lo, "qv")}. These are medians of the papers' estimates, a description rather than a test.`,
    { key: "complexity.effects", data: { tasks: units.length, measure: colourBy, quadrants: q.map(({ t, n }) => ({ t, n })), more_complex: { n: hi.length, time: d3.median(hi, (u) => u.tv), quality: d3.median(hi, (u) => u.qv) }, less_complex: { n: lo.length, time: d3.median(lo, (u) => u.tv), quality: d3.median(lo, (u) => u.qv) } } });
  about(root, "Each dot is a task with at least one headline estimate of time saved and one of output quality on the percent scale (AI arm against the no-AI reference arm, positive = the AI arm did better); where a task has several, the dot sits at their median. Both axes are compressed beyond ±20% and clamped at the edge; the tooltip has the exact values. The colour is the task's complexity position, from light (least complex task of the run) to dark (most complex).");
}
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
  fig(roots.quad, (el) => drawQuad(el, cx, tasks, tips, labelName, ctx.effModel || model, effRows));
  fig(roots.rank, (el) => drawRank(el, cx, tasks, tips, labelName));
}
