// forest.js — the percent-change estimates as a forest plot, grouped by the kind of outcome: one line per study and task type
// within a kind, every estimate of that study, task type and kind a dot on the line (the user, 27 Nov 2026), the lines sorted by
// their largest estimate, the confidence interval as a line where the paper reports one, the zero rule down the plot. Nothing
// is pooled.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, describeEstimate, esc } from "./shared.js";

const d3 = window.d3;

export function drawForest(root, rows, { yKey, yLabel, colour, tips, tables, title, caption, axisTitle, taskTypeLabel }) {
  const body = block(root, title, caption);
  if (!rows.length) { body.innerHTML = `<p class="muted small">No estimates on this scale yet.</p>`; return; }
  const typeName = (k) => (taskTypeLabel ? taskTypeLabel(k || "other") : String(k || "other"));
  const groups = d3.groups(rows, yKey).sort((a, b) =>
    (a[0] === "__other_outcomes__" || a[0] === "other") - (b[0] === "__other_outcomes__" || b[0] === "other")
    || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
    || b[1].length - a[1].length
  );
  // within a kind of outcome: one line per study × task type, its estimates as dots; the lines in study blocks, the studies
  // ordered by their largest estimate, a study's lines by theirs
  const lineKey = (d) => `${d.study}|${d.taskLabel || "other"}`;
  const kinds = groups.map(([k, rs]) => {
    const lines = d3.groups(rs, lineKey).map(([lk, ds]) => ({ key: lk, study: ds[0].study, type: ds[0].taskLabel || "other", ds: ds.sort((a, b) => b.pct.v - a.pct.v),
      max: d3.max(ds, (d) => d.pct.v), names: [...new Set(ds.map((d) => d.taskName || d.task))] }));
    const best = d3.rollup(lines, (v) => d3.max(v, (l) => l.max), (l) => l.study);
    lines.sort((a, b) => (best.get(b.study) - best.get(a.study)) || a.study.localeCompare(b.study) || b.max - a.max);
    return { k, rs, lines };
  });
  const nLines = d3.sum(kinds, (g) => g.lines.length);
  const W = Math.min(980, widthOf(body)), left = Math.min(330, Math.max(170, W * 0.36)), right = 16, valW = 92, top = 8, bottom = 36, rowH = 22, gap = 26;
  const H = top + bottom + nLines * rowH + kinds.length * gap;
  const svg = svgIn(body, W, H, `${title}: ${rows.length} estimates on ${nLines} lines`);
  const vals = rows.map((d) => d.pct.v), los = rows.map((d) => d.pct.lo).filter((v) => v != null), his = rows.map((d) => d.pct.hi).filter((v) => v != null);
  const x = d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals), d3.min(los) ?? 0), Math.max(100, d3.max(vals), d3.max(his) ?? 0)]).range([left, W - right - valW]).clamp(true);
  const ticks = [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]);
  // line positions: a group header, then its lines
  const pos = new Map(), lineY = new Map(); let yy = top;
  const heads = [], bands = [], lines = [];
  for (const { k, rs, lines: ls } of kinds) {
    heads.push({ k, y: yy + gap - 8, n: rs.length, ns: new Set(rs.map((d) => d.study)).size }); yy += gap;
    let study = null, alt = 0, y0 = yy;
    for (const l of ls) {
      if (l.study !== study) { if (study !== null) bands.push({ study, y0, y1: yy, alt }); study = l.study; y0 = yy; alt ^= 1; }
      lineY.set(`${k}|${l.key}`, yy + rowH / 2); lines.push({ ...l, kind: k, y: yy + rowH / 2 });
      for (const d of l.ds) pos.set(d.i, yy + rowH / 2);
      yy += rowH;
    }
    if (study !== null) bands.push({ study, y0, y1: yy, alt });
  }
  svg.append("g").selectAll("rect.band").data(bands.filter((b) => b.alt)).join("rect").attr("class", "band").attr("x", 0).attr("width", W).attr("y", (b) => b.y0).attr("height", (b) => b.y1 - b.y0).attr("fill", "var(--surface-2)")
    .append("title").text((b) => b.study);
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
    .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(4));
  svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text(axisTitle);
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").selectAll("text.head").data(heads).join("text").attr("class", "label").attr("x", 6).attr("y", (h) => h.y).style("font-weight", "600")
    .each(function (h) {
      const el = d3.select(this);
      el.append("tspan").text(yLabel(h.k));
      el.append("tspan").attr("class", "axistitle").style("font-weight", "400")
        .text(` (${h.ns} stud${h.ns === 1 ? "y" : "ies"} · ${h.n} estimate${h.n === 1 ? "" : "s"})`);
    });
  svg.append("g").selectAll("line.sep").data(heads.slice(1)).join("line").attr("class", "sep").attr("x1", 0).attr("x2", W).attr("y1", (h) => h.y - gap + 6).attr("y2", (h) => h.y - gap + 6)
    .style("stroke", "var(--stroke)").style("stroke-width", 1);
  // the line's label: the study, then its task's name (or the task type when the line holds several tasks)
  const labelOf = (l) => `${l.study} · ${l.names.length === 1 ? l.names[0] : typeName(l.type)}`;
  svg.append("g").selectAll("text.rowlabel").data(lines).join("text").attr("class", "rowlabel").attr("x", 10).attr("y", (l) => l.y + 4).text(labelOf)
    .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 18 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } })
    .append("title").text((l) => `${l.study} · ${l.names.join("; ")} (${typeName(l.type)})`);
  // a faint rule joins the dots of a line with several estimates
  svg.append("g").selectAll("line.span").data(lines.filter((l) => l.ds.length > 1)).join("line").attr("class", "span")
    .attr("x1", (l) => x(d3.min(l.ds, (d) => d.pct.v))).attr("x2", (l) => x(l.max)).attr("y1", (l) => l.y).attr("y2", (l) => l.y)
    .style("stroke", "var(--muted)").style("stroke-opacity", 0.28).style("stroke-width", 4).style("stroke-linecap", "round");
  const g = svg.append("g");
  g.selectAll("line.ci").data(rows.filter((d) => d.pct.lo != null && d.pct.hi != null)).join("line").attr("class", "ci")
    .attr("x1", (d) => x(d.pct.lo)).attr("x2", (d) => x(d.pct.hi)).attr("y1", (d) => pos.get(d.i)).attr("y2", (d) => pos.get(d.i));
  const dots = g.selectAll("circle").data([...rows].sort((a, b) => pos.get(a.i) - pos.get(b.i))).join("circle")
    .attr("class", "mark")
    .attr("cx", (d) => x(d.pct.v)).attr("cy", (d) => pos.get(d.i)).attr("r", 5).attr("fill", (d) => colour.of(d.taskLabel))
    .style("fill-opacity", 0.85);
  // the value column: the estimate, or the range and the count when the line holds several
  svg.append("g").selectAll("text.val").data(lines).join("text").attr("class", "axistitle").attr("x", W - right).attr("y", (l) => l.y + 4).attr("text-anchor", "end").style("pointer-events", "none")
    .text((l) => (l.ds.length === 1 ? pctText(l.ds[0].pct.v) : `${pctText(d3.min(l.ds, (d) => d.pct.v))} to ${pctText(l.max)} (${l.ds.length})`));
  tips.mark(dots, (d) => describeEstimate(d, "pct", tables));
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Outcome</th><th>Arms</th><th>% vs reference</th><th>CI</th><th>As reported</th><th>p</th></tr></thead><tbody>` +
    rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(d.measure)}</td><td>${esc(d.row.get("arm"))} vs ${esc(d.row.get("vs_arm"))}</td><td class="n">${pctText(d.pct.v)}</td><td class="n">${d.pct.lo != null ? `${pctText(d.pct.lo)} to ${pctText(d.pct.hi)}` : ""}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td class="n">${esc(d.p)}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}
