// radial.js — performance effects by task type: horizontal bar + dot plot (default) or concentric
// radial plot, one row/sector per task type, with the median over headline estimates as a bar/wedge.
import { svgIn, widthOf, hash01, block, legend, countLine, pctText, describeEstimate, esc } from "./shared.js";
import { pickHeadlines } from "../derive.js";

const d3 = window.d3;
const RINGS = [-20, 0, 20, 50, 100];
let outcomesExpanded = false;
let chartView = "bar"; // "bar" (default) | "radial"

export function drawRadial(root, model, opts) {
  const { tips, tables, colour, labelOf, state, onOutcome } = opts;
  root.innerHTML = "";

  const rowsForKind = (k) => {
    const ev = model.rows.filter((d) => d.role !== "reference" && d.pct && (d.findingType || "other") === k);
    const al = ev.filter((d) => d.role === "main" && !d.subgroupRow);
    const hd = new Set(pickHeadlines(ev.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
    const rs = state.mode === "main" ? ev.filter((d) => hd.has(d.i)) : state.mode === "estimates" ? al : ev;
    return { every: ev, all: al, head: hd, rows: rs };
  };

  // Rank outcome kinds by number of distinct studies (tie-break by estimate count)
  const rawKinds = [...new Set(model.rows.filter((d) => d.role !== "reference" && d.pct).map((d) => d.findingType || "other"))];
  const kinds = rawKinds
    .map((k) => {
      const { rows: rs } = rowsForKind(k);
      return [k, new Set(rs.map((d) => d.study)).size, rs.length];
    })
    .filter(([, ns]) => ns > 0)
    .sort((a, b) => (a[0] === "other") - (b[0] === "other") || b[1] - a[1] || b[2] - a[2]);

  if (!kinds.some((k) => k[0] === state.outcome)) state.outcome = kinds.length ? kinds[0][0] : "productivity_time";
  const kind = state.outcome, isTime = kind === "productivity_time";
  const kindLabel = labelOf(tables.results, "finding_type", kind);
  const { head, rows } = rowsForKind(kind);

  const isBar = chartView === "bar";
  const caption = isBar
    ? (isTime
      ? "Every main estimate of a time outcome, as the share of time saved against the reference arm (right of 0% = more time saved; left of 0% = the AI arm took longer). "
        + "The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are the paper's other time outcomes."
      : `Every main estimate of a ${kindLabel.toLowerCase()} outcome, as the percent change against the reference arm in the better direction (right of 0% = the AI arm did better; left of 0% = it did worse). `
        + "The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are the paper's other estimates of this kind.")
    : (isTime
      ? "Every main estimate of a time outcome, as the share of time saved against the reference arm (outer = more time saved; inside the dashed ring the AI arm took longer). "
        + "The wedge is the sector's median over its headline estimates, one per outcome kind, task and arm pair; the large dots are those headline estimates, the small ones the paper's other time outcomes."
      : `Every main estimate of a ${kindLabel.toLowerCase()} outcome, as the percent change against the reference arm in the better direction (outer = the AI arm did better; inside the dashed ring it did worse). `
        + "The wedge is the sector's median over its headline estimates, one per outcome kind, task and arm pair; the large dots are those headline estimates, the small ones the paper's other estimates of this kind.");

  const body = block(root, isTime ? "Time saved, by task type" : `${kindLabel}, by task type`, caption);

  // Outcome kind selector (top 5 by distinct studies + "Other outcomes" toggle)
  if (onOutcome) {
    const hasMore = kinds.length > 5;
    const shownKinds = (!hasMore || outcomesExpanded) ? kinds : kinds.slice(0, 5);
    const ctl = document.createElement("div"); ctl.className = "controls";
    const btnLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));
    ctl.innerHTML = shownKinds.map(([k, ns]) => `<button class="seg${k === kind ? " on" : ""}" data-kind="${esc(k)}">${esc(btnLabel(k))} (${ns} ${ns === 1 ? "study" : "studies"})</button>`).join("");
    ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => onOutcome(b.dataset.kind)));
    if (hasMore) {
      const more = document.createElement("button"); more.className = "seg"; more.type = "button";
      more.textContent = outcomesExpanded ? "Fewer outcomes" : "Other outcomes";
      more.addEventListener("click", () => { outcomesExpanded = !outcomesExpanded; drawRadial(root, model, opts); });
      ctl.appendChild(more);
    }
    body.appendChild(ctl);
  }

  // View toggle: Bar chart (default) vs Concentric plot
  const viewCtl = document.createElement("div"); viewCtl.className = "controls";
  viewCtl.innerHTML = `<button class="seg${isBar ? " on" : ""}" type="button" data-view="bar">Bar chart</button><button class="seg${!isBar ? " on" : ""}" type="button" data-view="radial">Concentric plot</button>`;
  viewCtl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { chartView = b.dataset.view; drawRadial(root, model, opts); }));
  body.appendChild(viewCtl);

  if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind on a common scale under the current filter.</p>`; return; }

  // Group by task type, ranked by distinct studies then estimates
  const sectors = d3.groups(rows, (d) => d.taskLabel || "other").sort((a, b) =>
    (a[0] === "other") - (b[0] === "other")
    || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
    || b[1].length - a[1].length
  );
  const meds = sectors.map(([, rs]) => { const hs = rs.filter((d) => head.has(d.i)); return d3.median(hs.length ? hs : rs, (d) => d.pct.v); });

  if (isBar) {
    const W = Math.min(920, widthOf(body)), left = Math.min(250, Math.max(140, W * 0.3)), right = 24, top = 12, bottom = 36, rowH = 44;
    const H = top + bottom + sectors.length * rowH;
    const svg = svgIn(body, W, H, `${isTime ? "time saved" : kindLabel} by task type`);
    const vals = rows.map((d) => d.pct.v);
    const x = d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals) || -50), Math.max(100, d3.max(vals) || 100)]).range([left, W - right]).clamp(true);
    const ticks = [-50, -20, 0, 20, 50, 100, 200].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]);
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
      .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end")
      .text(isTime ? "% time saved vs reference arm →" : "% change (better direction) vs reference arm →");
    // row separators
    svg.append("g").selectAll("line").data(sectors.slice(1)).join("line").attr("class", "grid")
      .attr("x1", 0).attr("x2", W - right).attr("y1", (s, i) => top + (i + 1) * rowH).attr("y2", (s, i) => top + (i + 1) * rowH);
    // row labels
    svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "rowlabel")
      .attr("x", 6).attr("y", (s, i) => top + i * rowH + 18)
      .each(function (s, i) {
        const el = d3.select(this), k = new Set(s[1].map((d) => d.study)).size;
        let base = labelOf(tables.entries, "task_label", s[0]);
        const titleSpan = el.append("tspan").attr("x", 6).text(base);
        while (titleSpan.node().getComputedTextLength() > left - 14 && base.length > 6) {
          base = base.slice(0, -4);
          titleSpan.text(base + "…");
        }
        el.append("tspan").attr("x", 6).attr("dy", "1.25em").attr("class", "axistitle")
          .text(`${k} stud${k === 1 ? "y" : "ies"} · median ${pctText(meds[i])}`);
      });
    // median bars from 0%
    svg.append("g").selectAll("rect").data(sectors).join("rect")
      .attr("x", (s, i) => Math.min(x(0), x(meds[i])))
      .attr("width", (s, i) => Math.max(2, Math.abs(x(meds[i]) - x(0))))
      .attr("y", (s, i) => top + i * rowH + 11)
      .attr("height", rowH - 22)
      .attr("rx", 3)
      .attr("fill", (s, i) => (meds[i] >= 0 ? "var(--blue)" : "var(--pink)"))
      .attr("fill-opacity", 0.85)
      .attr("stroke", "var(--stroke)").attr("stroke-width", 0.6);
    // dots
    const pts = sectors.flatMap(([, rs], i) => rs.map((d) => ({ d, i })));
    const jitter = (d) => (hash01(`${d.rec.id}|${d.row.get("estimate")}|${d.i}`) - 0.5) * (rowH - 18);
    const dots = svg.append("g").selectAll("circle").data(pts).join("circle")
      .attr("class", ({ d }) => `mark${d.status === "verified" ? "" : " unverified"}${head.has(d.i) ? "" : " minor"}`)
      .attr("cx", ({ d }) => x(d.pct.v))
      .attr("cy", ({ d, i }) => top + i * rowH + rowH / 2 + jitter(d))
      .attr("r", ({ d }) => (head.has(d.i) ? 5.5 : 3.2))
      .attr("fill", ({ i }) => colour.of(sectors[i][0]));
    tips.mark(dots, ({ d }) => describeEstimate(d, "pct", tables));
  } else {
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
  }

  legend(body, [
    { label: "median > 0% (better)", colour: "var(--blue)" },
    { label: "median < 0% (worse)", colour: "var(--pink)" },
    { label: "headline estimate (large) · other estimates (small)", colour: "var(--grey)", round: true },
    { label: "not yet verified (dashed outline)", hollow: true, round: true },
  ]);
  countLine(body, `${rows.length} ${isTime ? "time" : kindLabel.toLowerCase()} estimates from ${new Set(rows.map((d) => d.study)).size} studies; ${head.size} headline estimates (one per outcome kind, task and arm pair).`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>${isTime ? "Time saved" : "Change, better direction"}</th><th>As reported</th><th>Headline</th></tr></thead><tbody>`
    + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td class="n">${pctText(d.pct.v)}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td>${head.has(d.i) ? "yes" : ""}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}
