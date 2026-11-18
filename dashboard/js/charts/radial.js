// radial.js — time saved by task type: one sector per task type around a circle, the estimates
// of time saved as dots along the radius (outer = more time saved), the sector's median as a wedge.
import { svgIn, widthOf, hash01, block, legend, countLine, pctText, describeEstimate, esc } from "./shared.js";
import { pickHeadlines } from "../derive.js";

const d3 = window.d3;
const RINGS = [-20, 0, 20, 50, 100];

export function drawRadial(root, model, { tips, tables, colour, labelOf, state, onOutcome }) {
  root.innerHTML = "";
  const kinds = d3.rollups(model.rows.filter((d) => d.role === "main" && !d.subgroupRow && d.pct), (v) => v.length, (d) => d.findingType || "other").sort((a, b) => b[1] - a[1]);
  if (!kinds.some((k) => k[0] === state.outcome)) state.outcome = kinds.length ? kinds[0][0] : "productivity_time";
  const kind = state.outcome, isTime = kind === "productivity_time";
  const kindLabel = labelOf(tables.results, "finding_type", kind);
  const every = model.rows.filter((d) => d.role !== "reference" && d.pct && (d.findingType || "other") === kind);
  const all = every.filter((d) => d.role === "main" && !d.subgroupRow);
  const head = new Set(pickHeadlines(every.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
  const rows = state.mode === "main" ? every.filter((d) => head.has(d.i)) : state.mode === "estimates" ? all : every;
  const body = block(root, isTime ? "Time saved, by task type" : `${kindLabel}, by task type`,
    isTime ? "Every main estimate of a time outcome, as the share of time saved against the reference arm (outer = more time saved; inside the dashed ring the AI arm took longer). "
      + "The wedge is the sector's median over its headline estimates, one per outcome kind, task and arm pair; the large dots are those headline estimates, the small ones the paper's other time outcomes."
      : `Every main estimate of a ${kindLabel.toLowerCase()} outcome, as the percent change against the reference arm in the better direction (outer = the AI arm did better; inside the dashed ring it did worse). `
      + "The wedge is the sector's median over its headline estimates, one per outcome kind, task and arm pair; the large dots are those headline estimates, the small ones the paper's other estimates of this kind.");
  if (onOutcome) {
    const ctl = document.createElement("div"); ctl.className = "controls";
    ctl.innerHTML = kinds.map(([k, n]) => `<button class="seg${k === kind ? " on" : ""}" data-kind="${esc(k)}">${esc(labelOf(tables.results, "finding_type", k))} (${n})</button>`).join("");
    ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => onOutcome(b.dataset.kind)));
    body.appendChild(ctl);
  }
  if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind on a common scale under the current filter.</p>`; return; }
  const sectors = d3.groups(rows, (d) => d.taskLabel || "other").sort((a, b) => b[1].length - a[1].length);
  const W = Math.min(760, widthOf(body)), wide = W >= 560, cx = W / 2, cy = W / 2, R = W / 2 - (wide ? 150 : 28), r0 = Math.max(44, W * 0.09);
  const svg = svgIn(body, W, W, "time saved by task type");
  const scale = d3.scaleSymlog().constant(10).domain([-50, 100]).range([r0, R]).clamp(true);
  const n = sectors.length, step = (2 * Math.PI) / n, gap = Math.min(0.06, step * 0.12);
  const a0 = (i) => -Math.PI / 2 + i * step + gap / 2, a1 = (i) => -Math.PI / 2 + (i + 1) * step - gap / 2;
  const arc = d3.arc();
  // rings (their labels come last, above the wedges)
  svg.append("g").selectAll("circle").data(RINGS).join("circle").attr("class", (t) => (t === 0 ? "zero" : "grid")).attr("cx", cx).attr("cy", cy).attr("r", scale).attr("fill", "none");
  // sector separators
  svg.append("g").selectAll("line").data(d3.range(n)).join("line").attr("class", "grid")
    .attr("x1", (i) => cx + r0 * Math.cos(a0(i) - gap / 2)).attr("y1", (i) => cy + r0 * Math.sin(a0(i) - gap / 2))
    .attr("x2", (i) => cx + R * Math.cos(a0(i) - gap / 2)).attr("y2", (i) => cy + R * Math.sin(a0(i) - gap / 2));
  // wedges: the median of the headline estimates in the sector
  const meds = sectors.map(([k, rs]) => { const hs = rs.filter((d) => head.has(d.i)); return d3.median(hs.length ? hs : rs, (d) => d.pct.v); });
  svg.append("g").selectAll("path").data(sectors).join("path").attr("class", "wedge").attr("transform", `translate(${cx},${cy})`)
    .attr("d", (s, i) => arc({ innerRadius: Math.min(scale(0), scale(meds[i])), outerRadius: Math.max(scale(0), scale(meds[i])), startAngle: a0(i) + Math.PI / 2, endAngle: a1(i) + Math.PI / 2 }))
    .attr("fill", (s, i) => (meds[i] >= 0 ? "var(--blue)" : "var(--pink)"));
  // outer arcs in the task colour, and the labels
  svg.append("g").selectAll("path").data(sectors).join("path").attr("transform", `translate(${cx},${cy})`)
    .attr("d", (s, i) => arc({ innerRadius: R + 6, outerRadius: R + 11, startAngle: a0(i) + Math.PI / 2, endAngle: a1(i) + Math.PI / 2 })).attr("fill", (s) => colour.of(s[0])).attr("stroke", "var(--stroke)").attr("stroke-width", 0.6);
  if (wide) {
    const lab = svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "label")
      .attr("transform", (s, i) => { const m = (a0(i) + a1(i)) / 2, r = R + 36; return `translate(${cx + r * Math.cos(m)},${cy + r * Math.sin(m)})`; })
      .attr("text-anchor", (s, i) => { const c = Math.cos((a0(i) + a1(i)) / 2); return c > 0.15 ? "start" : c < -0.15 ? "end" : "middle"; })
      .attr("dy", (s, i) => (Math.sin((a0(i) + a1(i)) / 2) < -0.6 ? "-0.9em" : Math.sin((a0(i) + a1(i)) / 2) > 0.6 ? "1.4em" : "0.35em"));
    const wrap = (t) => { const w = t.split(" "), out = []; let line = ""; for (const x of w) { if ((line + " " + x).trim().length > 16 && line) { out.push(line); line = x; } else line = (line + " " + x).trim(); } if (line) out.push(line); return out; };
    lab.each(function (s, i) {
      const t = d3.select(this), lines = wrap(labelOf(tables.entries, "task_label", s[0])), k = new Set(s[1].map((d) => d.study)).size;
      lines.forEach((l, j) => t.append("tspan").attr("x", 0).attr("dy", j ? "1.2em" : 0).text(l));
      t.append("tspan").attr("x", 0).attr("dy", "1.2em").attr("class", "axistitle").text(`${k} stud${k === 1 ? "y" : "ies"} · median ${pctText(meds[i])}`);
    });
  }
  // the dots
  const angle = (d, i) => a0(i) + (a1(i) - a0(i)) * (0.15 + 0.7 * hash01(`${d.rec.id}|${d.row.get("estimate")}|${d.i}`));
  const pts = sectors.flatMap(([k, rs], i) => rs.map((d) => ({ d, i })));
  const dots = svg.append("g").selectAll("circle").data(pts).join("circle")
    .attr("class", ({ d }) => `mark${d.status === "verified" ? "" : " unverified"}${head.has(d.i) ? "" : " minor"}`)
    .attr("cx", ({ d, i }) => cx + scale(d.pct.v) * Math.cos(angle(d, i))).attr("cy", ({ d, i }) => cy + scale(d.pct.v) * Math.sin(angle(d, i)))
    .attr("r", ({ d }) => (head.has(d.i) ? 5.5 : 3.2)).attr("fill", ({ i }) => colour.of(sectors[i][0]));
  tips.mark(dots, ({ d }) => describeEstimate(d, "pct", tables));
  svg.append("g").selectAll("text").data(RINGS).join("text").attr("class", "axistitle").attr("x", cx + 4).attr("y", (t) => cy - scale(t) - 3).text((t) => `${t > 0 ? "+" : ""}${t}%`);
  // centre
  const c = svg.append("text").attr("class", "label").attr("x", cx).attr("y", cy - 6).attr("text-anchor", "middle").style("font-family", "var(--serif)").style("font-size", wide ? "17px" : "13px");
  c.append("tspan").attr("x", cx).text(isTime ? "Time saved" : kindLabel);
  c.append("tspan").attr("x", cx).attr("dy", "1.2em").text("by task type");
  legend(body, sectors.map(([k, rs]) => ({ label: `${labelOf(tables.entries, "task_label", k)} (${rs.length})`, colour: colour.of(k), round: true }))
    .concat([{ label: "headline estimate (large) · other time outcomes (small)", colour: "var(--grey)", round: true }, { label: "not yet verified (dashed outline)", hollow: true, round: true }]));
  countLine(body, `${rows.length} ${isTime ? "time" : kindLabel.toLowerCase()} estimates from ${new Set(rows.map((d) => d.study)).size} studies; ${head.size} headline estimates (one per outcome kind, task and arm pair).`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>${isTime ? "Time saved" : "Change, better direction"}</th><th>As reported</th><th>Headline</th></tr></thead><tbody>`
    + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td class="n">${pctText(d.pct.v)}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td>${head.has(d.i) ? "yes" : ""}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}
