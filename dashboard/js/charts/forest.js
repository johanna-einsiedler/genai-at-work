// forest.js — the percent-change estimates as a forest plot: one row per estimate, grouped by the kind
// of outcome and sorted by size within the group, the study · task · measure as the row label, the
// confidence interval as a line where the paper reports one, the zero rule down the plot. Nothing is pooled.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, describeEstimate, esc } from "./shared.js";

const d3 = window.d3;

export function drawForest(root, rows, { yKey, yLabel, colour, tips, tables, title, caption, axisTitle }) {
  const body = block(root, title, caption);
  if (!rows.length) { body.innerHTML = `<p class="muted small">No estimates on this scale yet.</p>`; return; }
  const groups = d3.groups(rows, yKey).sort((a, b) =>
    (a[0] === "__other_outcomes__" || a[0] === "other") - (b[0] === "__other_outcomes__" || b[0] === "other")
    || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
    || b[1].length - a[1].length
  );
  // within a kind of outcome the rows sit in study blocks, the studies ordered by their largest estimate
  for (const g of groups) {
    const best = d3.rollup(g[1], (v) => d3.max(v, (d) => d.pct.v), (d) => d.study);
    g[1].sort((a, b) => (best.get(b.study) - best.get(a.study)) || a.study.localeCompare(b.study) || b.pct.v - a.pct.v);
  }
  const W = Math.min(980, widthOf(body)), left = Math.min(330, Math.max(170, W * 0.36)), right = 16, top = 8, bottom = 36, rowH = 21, gap = 26;
  const H = top + bottom + rows.length * rowH + groups.length * gap;
  const svg = svgIn(body, W, H, `${title}: ${rows.length} estimates`);
  const vals = rows.map((d) => d.pct.v), los = rows.map((d) => d.pct.lo).filter((v) => v != null), his = rows.map((d) => d.pct.hi).filter((v) => v != null);
  const x = d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals), d3.min(los) ?? 0), Math.max(100, d3.max(vals), d3.max(his) ?? 0)]).range([left, W - right]).clamp(true);
  const ticks = [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]);
  // row positions: a group header, then its rows
  const pos = new Map(); let yy = top;
  const heads = [], bands = [];
  for (const [k, rs] of groups) {
    heads.push({ k, y: yy + gap - 8, n: rs.length, ns: new Set(rs.map((d) => d.study)).size }); yy += gap;
    let study = null, alt = 0, y0 = yy;
    for (const d of rs) {
      if (d.study !== study) { if (study !== null) bands.push({ study, y0, y1: yy, alt }); study = d.study; y0 = yy; alt ^= 1; }
      pos.set(d.i, yy + rowH / 2); yy += rowH;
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
  const labelOf = (d) => `${d.taskName || d.task} · ${d.measure}`;
  svg.append("g").selectAll("text.rowlabel").data(rows).join("text").attr("class", "rowlabel").attr("x", 10).attr("y", (d) => pos.get(d.i) + 4).text(labelOf)
    .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 18 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } });
  const g = svg.append("g");
  g.selectAll("line.ci").data(rows.filter((d) => d.pct.lo != null && d.pct.hi != null)).join("line").attr("class", "ci")
    .attr("x1", (d) => x(d.pct.lo)).attr("x2", (d) => x(d.pct.hi)).attr("y1", (d) => pos.get(d.i)).attr("y2", (d) => pos.get(d.i));
  const dots = g.selectAll("circle").data(rows).join("circle")
    .attr("class", (d) => `mark${d.status === "verified" ? "" : " unverified"}`)
    .attr("cx", (d) => x(d.pct.v)).attr("cy", (d) => pos.get(d.i)).attr("r", 5).attr("fill", (d) => colour.of(d.taskLabel));
  svg.append("g").selectAll("text.val").data(rows).join("text").attr("class", "axistitle").attr("x", W - right).attr("y", (d) => pos.get(d.i) + 4).attr("text-anchor", "end").style("pointer-events", "none")
    .text((d) => pctText(d.pct.v));
  tips.mark(dots, (d) => describeEstimate(d, "pct", tables));
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Outcome</th><th>Arms</th><th>% vs reference</th><th>CI</th><th>As reported</th><th>p</th><th>Status</th></tr></thead><tbody>` +
    rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(d.measure)}</td><td>${esc(d.row.get("arm"))} vs ${esc(d.row.get("vs_arm"))}</td><td class="n">${pctText(d.pct.v)}</td><td class="n">${d.pct.lo != null ? `${pctText(d.pct.lo)} to ${pctText(d.pct.hi)}` : ""}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td class="n">${esc(d.p)}</td><td>${d.status}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}
