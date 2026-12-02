// percent.js — the figure "Change against the reference arm, in percent": the headline estimates on the percent scale as a forest
// strip (forest.js), by kind of outcome or by task type within one kind. The numbers are computed in ../calc/percent.js.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, gText, describeEstimate, esc, findings, andList, lc, ridOf, round1, rowOut } from "./shared.js";
import { percentFigure } from "../calc/percent.js";
import { drawForest } from "./forest.js";
import { capture, settle } from "./motion.js";

const d3 = window.d3;

// draw one panel. rows: model rows that have d[panel]; yKey(d) groups them into bands.
export function drawPanel(root, rows, panel, { yKey, yLabel, colour, tips, tables, title, caption, axisTitle }) {
  const body = block(root, title, caption);
  if (!rows.length) { body.innerHTML = `<p class="muted small">No estimates on this scale yet.</p>`; return; }
  const groups = d3.groups(rows, yKey).sort((a, b) =>
    (a[0] === "__other_outcomes__" || a[0] === "other") - (b[0] === "__other_outcomes__" || b[0] === "other")
    || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
    || b[1].length - a[1].length
  );
  // each band grows with its number of estimates (more room to spread the dots), from 64 to 150 px
  const bandOf = (g) => Math.max(64, Math.min(150, 34 + 2.4 * g[1].length));
  const W = Math.min(980, widthOf(body)), left = Math.min(250, Math.max(140, W * 0.26)), right = 16, top = 10, bottom = 36;
  const H = top + bottom + d3.sum(groups, bandOf);
  const svg = svgIn(body, W, H, `${title}: ${rows.length} estimates`);
  const vals = rows.map((d) => d[panel].v);
  const x = panel === "pct"
    ? d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals)), Math.max(100, d3.max(vals))]).range([left, W - right]).clamp(true)
    : d3.scaleLinear().domain([Math.min(-1, d3.min(vals)), Math.max(1, d3.max(vals))]).nice().range([left, W - right]).clamp(true);
  const y0 = new Map(), bandH = new Map(); { let yy = top; for (const g of groups) { y0.set(g[0], yy); bandH.set(g[0], bandOf(g)); yy += bandOf(g); } }
  const y = (k) => y0.get(k);
  const ticks = panel === "pct" ? [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]) : x.ticks(6);
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
    .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => (panel === "pct" ? `${t > 0 ? "+" : ""}${t}%` : `${t > 0 ? "+" : ""}${t}`)).tickSize(4));
  svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text(axisTitle);
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").selectAll("line.sep").data(groups.slice(1)).join("line").attr("class", "grid").attr("x1", 0).attr("x2", W).attr("y1", (g) => y(g[0])).attr("y2", (g) => y(g[0]));
  svg.append("g").selectAll("text.rowlabel").data(groups).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (g) => y(g[0]) + 16)
    .each(function (g) {
      const el = d3.select(this), ns = new Set(g[1].map((d) => d.study)).size, ne = g[1].length;
      let base = yLabel(g[0]);
      const titleSpan = el.append("tspan").attr("x", 6).text(base);
      while (titleSpan.node().getComputedTextLength() > left - 14 && base.length > 6) { base = base.slice(0, -4); titleSpan.text(base + "…"); }
      el.append("tspan").attr("x", 6).attr("dy", "1.25em").attr("class", "axistitle")
        .text(`${ns} stud${ns === 1 ? "y" : "ies"} · ${ne} estimate${ne === 1 ? "" : "s"}`);
    });
  // marks: main estimates first (larger), the rest smaller; a stable jitter inside the band
  const jitter = (d) => (hash01(`${d.rec.id}|${d.row.get("estimate")}|${d.i}`) - 0.5) * (bandH.get(yKey(d)) - 18);
  const mid = (d) => y(yKey(d)) + bandH.get(yKey(d)) / 2;
  const sorted = [...rows].sort((a, b) => (a.role === "main") - (b.role === "main"));
  const g = svg.append("g");
  g.selectAll("line.ci").data(sorted.filter((d) => d.role === "main" && d[panel].lo != null && d[panel].hi != null)).join("line")
    .attr("class", "ci").attr("x1", (d) => x(d[panel].lo)).attr("x2", (d) => x(d[panel].hi))
    .attr("y1", (d) => mid(d) + jitter(d)).attr("y2", (d) => mid(d) + jitter(d));
  const dots = g.selectAll("circle").data(sorted).join("circle")
    .attr("class", (d) => `mark${d.role === "main" ? "" : " minor"}`)
    .attr("cx", (d) => x(d[panel].v)).attr("cy", (d) => mid(d) + jitter(d))
    .attr("r", (d) => (d.role === "main" ? 5.5 : 3.5)).attr("fill", (d) => colour.of(d.taskLabel));
  tips.mark(dots, (d) => describeEstimate(d, panel, tables));
  // table twin
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Outcome</th><th>Arms</th><th>${panel === "pct" ? "% vs reference" : "Hedges' g"}</th><th>As reported</th><th>p</th><th>Role</th></tr></thead><tbody>` +
    rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(d.measure)}${d.subgroup ? ` · ${esc(d.subgroup)}` : ""}</td><td>${esc(d.row.get("arm"))} vs ${esc(d.row.get("vs_arm"))}</td><td class="n">${panel === "pct" ? pctText(d[panel].v) : gText(d[panel].v)}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td class="n">${esc(d.p)}</td><td>${d.role}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}

let pctBy = "kind", pctKind = null;   // the rows: kinds of outcome, or task types within one kind (the user, 29 Nov 2026)
let moving = null;                    // where the dots stood when the reader regrouped the figure (motion.js), until it is drawn again

export function drawPercent(root, model, opts) {
  const { tips, tables, colour, classLabel, state } = opts;
  const taskLabel = (k) => (state.taskLabel ? state.taskLabel(k) : k);
  const fig = percentFigure(model, { mode: state.mode, by: pctBy, kind: pctKind });
  const rs = fig.rows, byType = !!fig.kind;
  if (pctBy === "type") pctKind = fig.kind;
  const what = state.mode === "main" ? "headline estimates (one per outcome kind, task and arm pair)" : state.mode === "estimates" ? "estimates (the papers' main specifications)" : "estimates, subgroup, supporting and robustness ones included";
  const title = "Change against the reference arm, in percent" + (byType ? ` · ${lc(classLabel(fig.kind))}, by task type` : "");
  const caption = "Reported percent changes; ratios of means or rates; mean differences, regression coefficients and differences-in-differences on the log of the outcome (exp(b) − 1), or in the outcome's units divided by the reference arm's mean (from the record, or read from the paper's text by a targeted pass); and the two arms' means. Odds ratios and effects in SD units have no percent. The axis is compressed beyond ±20%.";
  const axisTitle = "% change vs the reference arm →";
  const yLabel = byType ? taskLabel : (k) => classLabel(k);
  const grouped = byType ? "Grouped by task type, for one kind of outcome. Within a type, one line per study: a study with several headline estimates for the type has several dots on its line, joined by a grey bar, and the right column gives their range and number. "
    : "Grouped by the kind of outcome. Within a kind, one line per study and task type: a study with several headline estimates for the same task type and kind of outcome has several dots on its line, joined by a grey bar, and the right column gives their range and number. ";
  root.innerHTML = "";
  if (state.mode === "main" && rs.length <= 160)
    drawForest(root, rs, { yKey: fig.groupKey, yLabel, colour, tips, tables, title, taskTypeLabel: taskLabel, axisTitle,
      caption: grouped + "The thin line through a dot is the confidence interval where the paper reports one; the shaded bands mark the studies. " + caption });
  else drawPanel(root, rs, "pct", { yKey: fig.groupKey, yLabel, colour, tips, tables, title, caption, axisTitle });
  {
    const row = document.createElement("div"); row.className = "ctlrow";
    row.innerHTML = `<span class="ctllab">Rows</span><div class="controls"><button class="seg${pctBy === "kind" ? " on" : ""}" data-by="kind">kinds of outcome</button><button class="seg${pctBy === "type" ? " on" : ""}" data-by="type">task types, for one kind</button></div>`
      + (byType ? `<span class="ctllab">Outcome</span><div class="controls">${fig.top.map((x) => `<button class="seg${x.k === fig.kind ? " on" : ""}" data-kind="${esc(x.k)}">${esc(classLabel(x.k))} (${x.studies})</button>`).join("")}</div>` : "");
    // a regrouping keeps every dot in the reader's eye: each travels from where it stood to its new line (the user, 1 Dec 2026)
    row.querySelectorAll("button[data-by]").forEach((b) => b.addEventListener("click", () => { if (b.dataset.by === pctBy) return; moving = capture(root); pctBy = b.dataset.by; drawPercent(root, model, opts); }));
    row.querySelectorAll("button[data-kind]").forEach((b) => b.addEventListener("click", () => { if (b.dataset.kind === pctKind) return; moving = capture(root); pctKind = b.dataset.kind; drawPercent(root, model, opts); }));
    const body = root.querySelector(".body"); if (body) body.prepend(row); else root.appendChild(row);
  }
  const items = colour.keys.map((k) => ({ label: k === "other" ? "other" : (taskLabel(k) || k), colour: colour.of(k), round: true }));
  if (state.mode !== "main") items.push({ label: "the papers' main specification (large) · supporting, robustness or subgroup (small)", colour: "var(--grey)", round: true });
  legend(root, items);
  if (rs.length) {
    const short = state.mode === "main" ? "headline estimates" : state.mode === "estimates" ? "main-specification estimates" : "estimates";
    const stud = (n) => `${n} stud${n === 1 ? "y" : "ies"}`;
    const meds = (byType ? fig.types.slice(0, 4).map((x) => [x, taskLabel(x.k)]) : fig.kinds.slice(0, 3).map((x) => [x, classLabel(x.k)]))
      .map(([x, name]) => `${pctText(x.median)} for ${lc(name)} (${stud(x.studies)})`);
    const rid = ridOf(model);
    findings(root, `The AI arm did better in <b>${fig.favour} of the ${rs.length}</b> ${short}${byType ? ` of ${lc(classLabel(fig.kind))}` : ""} on the percent scale, from ${fig.studies} studies.`
      + (meds.length ? ` By ${byType ? "task type" : "kind of outcome"}, the median change is ${andList(meds)}.` : "")
      + " These are medians of the estimates as the papers report them, not pooled effects; the pooled estimates are in the figure above.",
    { key: "effects.percent", data: {
      mode: state.mode, what: short, estimates: rs.length, studies: fig.studies, favour_ai: fig.favour,
      by_kind: fig.kinds.map((x) => ({ kind: x.k, label: classLabel(x.k), estimates: x.estimates, studies: x.studies, median_pct: round1(x.median), favour_ai: x.favour })),
      rows: rs.map((d) => rowOut(d, rid(d))),
    } });
  }
  const skipped = fig.all.length - rs.length;
  countLine(root, `${rs.length} of ${fig.all.length} ${what} on this scale${skipped ? `; ${skipped} are in other units and appear on the paper cards` : ""}.`);
  if (moving) { const from = moving; moving = null; settle(root, from); }
}
