// effects.js — one dot per estimate, by outcome kind: a % panel and a standardised panel.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, gText, describeEstimate, esc } from "./shared.js";
import { pickHeadlines } from "../derive.js";
import { drawForest } from "./forest.js";

const d3 = window.d3;

// draw one panel. rows: model rows that have d[panel]; yKey(d) groups them into bands.
export function drawPanel(root, rows, panel, { yKey, yLabel, colour, tips, tables, title, caption, axisTitle }) {
  const body = block(root, title, caption);
  if (!rows.length) { body.innerHTML = `<p class="muted small">No estimates on this scale yet.</p>`; return; }
  const groups = d3.groups(rows, yKey).sort((a, b) => b[1].length - a[1].length);
  const W = Math.min(980, widthOf(body)), left = Math.min(250, Math.max(140, W * 0.26)), right = 16, top = 10, bottom = 36, band = 40;
  const H = top + bottom + groups.length * band;
  const svg = svgIn(body, W, H, `${title}: ${rows.length} estimates`);
  const vals = rows.map((d) => d[panel].v);
  const x = panel === "pct"
    ? d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals)), Math.max(100, d3.max(vals))]).range([left, W - right]).clamp(true)
    : d3.scaleLinear().domain([Math.min(-1, d3.min(vals)), Math.max(1, d3.max(vals))]).nice().range([left, W - right]).clamp(true);
  const y = d3.scaleBand().domain(groups.map((g) => g[0])).range([top, H - bottom]);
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
  const jitter = (d) => (hash01(`${d.rec.id}|${d.row.get("estimate")}|${d.i}`) - 0.5) * (band - 14);
  const sorted = [...rows].sort((a, b) => (a.role === "main") - (b.role === "main"));
  const g = svg.append("g");
  g.selectAll("line.ci").data(sorted.filter((d) => d.role === "main" && d[panel].lo != null && d[panel].hi != null)).join("line")
    .attr("class", "ci").attr("x1", (d) => x(d[panel].lo)).attr("x2", (d) => x(d[panel].hi))
    .attr("y1", (d) => y(yKey(d)) + band / 2 + jitter(d)).attr("y2", (d) => y(yKey(d)) + band / 2 + jitter(d));
  const dots = g.selectAll("circle").data(sorted).join("circle")
    .attr("class", (d) => `mark${d.status === "verified" ? "" : " unverified"}${d.role === "main" ? "" : " minor"}`)
    .attr("cx", (d) => x(d[panel].v)).attr("cy", (d) => y(yKey(d)) + band / 2 + jitter(d))
    .attr("r", (d) => (d.role === "main" ? 5.5 : 3.5)).attr("fill", (d) => colour.of(d.taskLabel));
  tips.mark(dots, (d) => describeEstimate(d, panel, tables));
  // table twin
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Outcome</th><th>Arms</th><th>${panel === "pct" ? "% vs reference" : "Hedges' g"}</th><th>As reported</th><th>p</th><th>Role</th><th>Status</th></tr></thead><tbody>` +
    rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(d.measure)}${d.subgroup ? ` · ${esc(d.subgroup)}` : ""}</td><td>${esc(d.row.get("arm"))} vs ${esc(d.row.get("vs_arm"))}</td><td class="n">${panel === "pct" ? pctText(d[panel].v) : gText(d[panel].v)}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td class="n">${esc(d.p)}</td><td>${d.role}</td><td>${d.status}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}

export function drawEffects(roots, model, { tips, tables, colour, classLabel, state }) {
  // main: one per outcome kind × task × arm pair (the headline rule); estimates: every main specification for the full
  // sample; all: those plus the subgroup, supporting and robustness estimates
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  let rows;
  if (state.mode === "all") rows = contrasts;
  else if (state.mode === "estimates") rows = contrasts.filter((d) => d.role === "main" && !d.subgroupRow);
  else { const h = new Set(pickHeadlines(contrasts.filter((d) => (d.pct || d.g) && (d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow)))).map((d) => d.i)); rows = contrasts.filter((d) => h.has(d.i)); }
  const what = state.mode === "main" ? "headline estimates (one per outcome kind, task and arm pair)" : state.mode === "estimates" ? "estimates (the papers' main specifications)" : "estimates, subgroup, supporting and robustness ones included";
  const pctRows = rows.filter((d) => d.pct), gRows = rows.filter((d) => d.g);
  const yKey = (d) => d.findingType || d.outcomeClass || "other";
  for (const [root, panel, rs, title, caption, axisTitle] of [
    [roots.pct, "pct", pctRows, "Change against the reference arm, in percent", "Reported percent changes, mean differences divided by the reference arm's mean, and ratios. The axis is compressed beyond ±20%.", "% change vs the reference arm →"],
    [roots.g, "g", gRows, "Standardised differences", "Reported standardised differences and Hedges' g where both arms' mean, SD and n are printed.", "standardised difference (SD) →"],
  ]) {
    if (!root) continue;                                                   // the standardised panel is off (1 Nov 2026): too few estimates carry one
    root.innerHTML = "";
    if (panel === "pct" && state.mode === "main" && rs.length <= 160)
      drawForest(root, rs, { yKey, yLabel: classLabel, colour, tips, tables, title, caption: "One row per main estimate, grouped by the kind of outcome and, within it, by study (the shaded bands; the study's name on hover); the line is the confidence interval where the paper reports one. " + caption, axisTitle });
    else drawPanel(root, rs, panel, { yKey, yLabel: classLabel, colour, tips, tables, title, caption, axisTitle });
    const items = colour.keys.map((k) => ({ label: k === "other" ? `other (${colour.folded.map(classLabelTask).join(", ")})` : (classLabelTask(k) || k), colour: colour.of(k), round: true }));
    if (state.mode !== "main") items.push({ label: "the papers' main specification (large) · supporting, robustness or subgroup (small)", colour: "var(--grey)", round: true });
    items.push({ label: "not yet verified by a coder (dashed outline)", hollow: true, round: true });
    legend(root, items);
    const skipped = rows.length - rs.length;
    countLine(root, `${rs.length} of ${rows.length} ${what} on this scale${skipped ? `; ${skipped} are in other units and appear on the paper cards` : ""}.`);
  }
  function classLabelTask(k) { return state.taskLabel ? state.taskLabel(k) : k; }
}

// the subgroup category of a result row, from the subgroup taxonomy (labeling/taxonomy/subgroups.json)
const subCat = (d, subgroups) => { const m = subgroups && subgroups[d.subgroup.trim()]; return m ? m.category : "other"; };
const subKind = (d, subgroups) => { const m = subgroups && subgroups[d.subgroup.trim()]; return m ? m.kind : "level"; };
const pretty = (k) => String(k).replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());

export function drawSubgroups(root, model, { tips, tables, colour, state, subgroups }) {
  root.innerHTML = "";
  // one level of a split each ("Female", "Novices"); contrasts between levels ("Female vs Male") are left out here
  const rows = model.rows.filter((d) => d.role !== "reference" && d.subgroupRow && (state.mode === "all" || d.role === "main") && subKind(d, subgroups) !== "contrast");
  if (!rows.length) { root.innerHTML = `<h3>Subgroup estimates</h3><p class="muted small">No subgroup estimates under the current filter.</p>`; return; }
  const yKey = (d) => subCat(d, subgroups);
  const pctRows = rows.filter((d) => d.pct);
  drawPanel(root, pctRows, "pct", { yKey, yLabel: pretty, colour, tips, tables, title: "By kind of subgroup, in percent", caption: "Each band is a kind of split from the subgroup taxonomy (prior skill, education, gender, AI familiarity …); one dot per subgroup estimate, coloured by task type. Hover for the paper and the subgroup.", axisTitle: "% change vs the reference arm →" });
  legend(root, colour.keys.map((k) => ({ label: k === "other" ? "other" : (state.taskLabel ? state.taskLabel(k) : k), colour: colour.of(k), round: true })));
  countLine(root, `${rows.length} subgroup estimates: ${pctRows.length} in percent${rows.length - pctRows.length ? `, ${rows.length - pctRows.length} in other units (in the studies)` : ""}.`);
}

// how unequal the gains are across a paper's subgroups: per paper × outcome × arm × horizon × kind of
// split with two or more levels on the percent scale, a Gini coefficient over the levels' gains
// (equal weights; 0 = every level gains the same, 1 = one level takes all; undefined when some lose)
export function drawGini(root, model, { tips, tables, subgroups }) {
  root.innerHTML = "";
  const rows = model.rows.filter((d) => d.role !== "reference" && d.subgroupRow && d.pct && subKind(d, subgroups) !== "contrast");
  const groups = d3.groups(rows, (d) => `${d.rec.id}|${d.measure}|${d.horizon}|${d.row.get("arm")}|${subCat(d, subgroups)}`).filter((g) => new Set(g[1].map((d) => d.subgroup)).size >= 2);
  const body = block(root, "How unequal the gains are across subgroups", "One row per paper, outcome and kind of split with two or more subgroup levels on the percent scale, grouped by the kind of split and banded by study (the study on hover). The Gini coefficient over the levels' gains weights every level equally: 0 means every subgroup gains the same, 1 means one subgroup takes all. Rows where some subgroups lose have no Gini and show the gap between the largest and the smallest gain instead.");
  if (!groups.length) { body.innerHTML += `<p class="muted small">No paper reports the same outcome for two or more subgroup levels under the current filter.</p>`; return; }
  const lines = groups.map(([k, ds]) => {
    const by = d3.rollups(ds, (v) => d3.mean(v, (d) => d.pct.v), (d) => d.subgroup).sort((a, b) => b[1] - a[1]);
    const vals = by.map((x) => x[1]);
    return { k, d: ds[0], ds, by, cat: subCat(ds[0], subgroups), gap: d3.max(vals) - d3.min(vals), gini: gini(vals) };
  }).sort((a, b) => (b.gini ?? -1) - (a.gini ?? -1) || b.gap - a.gap);
  const withG = lines.filter((l) => l.gini != null), noG = lines.filter((l) => l.gini == null);
  if (withG.length) {
    // grouped by the kind of split, within it study blocks (shaded bands), as the forest plot
    const groups = d3.groups(withG, (l) => l.cat).sort((a, b) => b[1].length - a[1].length);
    for (const g of groups) { const best = d3.rollup(g[1], (v) => d3.max(v, (l) => l.gini), (l) => l.d.study); g[1].sort((a, b) => (best.get(b.d.study) - best.get(a.d.study)) || a.d.study.localeCompare(b.d.study) || b.gini - a.gini); }
    const W = Math.min(980, widthOf(body)), left = Math.min(330, Math.max(170, W * 0.38)), right = 16, top = 8, bottom = 34, rowH = 22, gap = 26;
    const H = top + bottom + withG.length * rowH + groups.length * gap;
    const svg = svgIn(body, W, H, "Gini of subgroup gains");
    const x = d3.scaleLinear().domain([0, 1]).range([left, W - right]);
    const pos = new Map(); let yy = top; const heads = [], bands = [];
    for (const [k, ls] of groups) {
      heads.push({ k, y: yy + gap - 8, n: ls.length }); yy += gap;
      let study = null, alt = 0, y0 = yy;
      for (const l of ls) { if (l.d.study !== study) { if (study !== null) bands.push({ study, y0, y1: yy, alt }); study = l.d.study; y0 = yy; alt ^= 1; } pos.set(l.k, yy + rowH / 2); yy += rowH; }
      if (study !== null) bands.push({ study, y0, y1: yy, alt });
    }
    svg.append("g").selectAll("rect.band").data(bands.filter((b) => b.alt)).join("rect").attr("x", 0).attr("width", W).attr("y", (b) => b.y0).attr("height", (b) => b.y1 - b.y0).attr("fill", "var(--surface-2)").append("title").text((b) => b.study);
    svg.append("g").attr("class", "grid").selectAll("line").data([0, 0.25, 0.5, 0.75, 1]).join("line").attr("x1", x).attr("x2", x).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues([0, 0.25, 0.5, 0.75, 1]).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text("Gini over the subgroups' gains →");
    svg.append("g").selectAll("text.head").data(heads).join("text").attr("class", "label").attr("x", 6).attr("y", (h) => h.y).style("font-weight", "600").text((h) => `${pretty(h.k)} (${h.n})`);
    svg.append("g").selectAll("line.sep").data(heads.slice(1)).join("line").attr("x1", 0).attr("x2", W).attr("y1", (h) => h.y - gap + 6).attr("y2", (h) => h.y - gap + 6).style("stroke", "var(--stroke)").style("stroke-width", 1);
    svg.append("g").selectAll("text.rowlabel").data(withG).join("text").attr("class", "rowlabel").attr("x", 10).attr("y", (l) => pos.get(l.k) + 4)
      .text((l) => `${l.d.taskName || l.d.task} · ${l.d.measure}`).each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 18 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } });
    svg.append("g").selectAll("line.stem").data(withG).join("line").attr("class", "ci").attr("x1", x(0)).attr("x2", (l) => x(l.gini)).attr("y1", (l) => pos.get(l.k)).attr("y2", (l) => pos.get(l.k));
    const dots = svg.append("g").selectAll("circle").data(withG).join("circle").attr("class", (l) => `mark${l.d.status === "verified" ? "" : " unverified"}`).attr("cx", (l) => x(l.gini)).attr("cy", (l) => pos.get(l.k)).attr("r", 5.5).attr("fill", "var(--c4)");
    svg.append("g").selectAll("text.val").data(withG).join("text").attr("class", "axistitle").attr("x", W - right).attr("y", (l) => pos.get(l.k) + 4).attr("text-anchor", "end").style("pointer-events", "none").text((l) => l.gini.toFixed(2));
    tips.mark(dots, (l) => ({ title: `${l.d.study} · ${l.d.measure}`, subtitle: `${pretty(l.cat)}: ${l.by.length} subgroup levels`, values: l.by.map(([s, v]) => ({ label: s, text: pctText(v) })),
      formula: `Gini ${l.gini.toFixed(2)} over the ${l.by.length} levels' percent gains, equal weights`, rows: l.ds.slice(0, 3).map((d) => ({ unit: "results", row: d.i })), columns: [{ column: "effect_value", label: "reported effect", value: null }, { column: "mean", label: "mean", value: null }] }));
  }
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${lines.length} rows as a table${noG.length ? ` (${noG.length} without a Gini: some subgroups lose)` : ""}</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Outcome</th><th>Kind of split</th><th>Subgroups, largest gain first</th><th>Gap</th><th>Gini</th></tr></thead><tbody>`
    + lines.map((l) => `<tr><td>${esc(l.d.study)}</td><td>${esc(l.d.measure)}${l.d.horizon ? ` · ${esc(l.d.horizon)}` : ""}</td><td>${esc(pretty(l.cat))}</td><td>${l.by.map(([s, v]) => `${esc(s)} <b>${pctText(v)}</b>`).join(" · ")}</td><td class="n">${pctText(l.gap)}</td><td class="n">${l.gini == null ? "—" : l.gini.toFixed(2)}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
  countLine(body, `${withG.length} paper × outcome × split combinations with a Gini${noG.length ? `, ${noG.length} more where some subgroups lose` : ""}.`);
}

// the spread of gains across a paper's subgroups: per paper × outcome × horizon × scale with two
// or more subgroup estimates, the gains sorted, the gap between the largest and the smallest,
// and a Gini coefficient over the gains (equal weights; 0 = every subgroup gains the same,
// 1 = one subgroup takes all; undefined when some subgroups lose, since a Gini needs non-negative values)
export function gini(values) {
  const v = values.filter((x) => x != null);
  if (v.length < 2 || v.some((x) => x < 0)) return null;
  const mu = d3.mean(v); if (!(mu > 0)) return null;
  let s = 0; for (const a of v) for (const b of v) s += Math.abs(a - b);
  return s / (2 * v.length * v.length * mu);
}

function drawSpread(root, rows, tips, tables) {
  const groups = d3.groups(rows, (d) => `${d.rec.id}|${d.measure}|${d.horizon}|${d.pct ? "pct" : "g"}|${d.row.get("arm")}`).filter((g) => new Set(g[1].map((d) => d.subgroup)).size >= 2);
  const body = block(root, "The spread of gains across subgroups", "One line per paper, outcome and arm with two or more subgroup estimates on the same scale. The gap is the largest minus the smallest gain; the Gini coefficient weights every subgroup equally and is left empty when some subgroups lose.");
  if (!groups.length) { body.innerHTML += `<p class="muted small">No paper reports the same outcome for two or more subgroups yet.</p>`; return; }
  const lines = groups.map(([k, ds]) => {
    const panel = ds[0].pct ? "pct" : "g", f = panel === "pct" ? pctText : gText;
    const by = d3.rollups(ds, (v) => d3.mean(v, (d) => d[panel].v), (d) => d.subgroup).sort((a, b) => b[1] - a[1]);
    const vals = by.map((x) => x[1]);
    return { k, d: ds[0], panel, f, by, gap: d3.max(vals) - d3.min(vals), gini: gini(vals), n: ds.length };
  }).sort((a, b) => (b.gini ?? -1) - (a.gini ?? -1) || b.gap - a.gap);
  const wrap = document.createElement("div"); wrap.className = "tablewrap";
  wrap.innerHTML = `<table class="gini"><thead><tr><th>Study · task</th><th>Outcome</th><th>Subgroups, largest gain first</th><th>Gap</th><th>Gini</th></tr></thead><tbody></tbody></table>`;
  body.appendChild(wrap);
  const tr = d3.select(wrap).select("tbody").selectAll("tr").data(lines).join("tr");
  tr.html((l) => `<td>${esc(l.d.study)} · ${esc(l.d.taskName)}<div class="meta">${esc(l.d.row.get("arm"))} vs ${esc(l.d.row.get("vs_arm"))}${l.d.horizon ? ` · ${esc(l.d.horizon)}` : ""}</div></td>
    <td>${esc(l.d.measure)}<div class="meta">${l.panel === "pct" ? "% vs reference" : "standardised"}</div></td>
    <td>${l.by.map(([s, v]) => `${esc(s)} <b>${l.f(v)}</b>`).join(" · ")}</td>
    <td class="n">${l.f(l.gap)}</td><td class="n">${l.gini == null ? "—" : l.gini.toFixed(2)}</td>`);
  tips.mark(tr, (l) => ({ title: `${l.d.study} · ${l.d.measure}`, values: l.by.map(([s, v]) => ({ label: s, text: l.f(v) })),
    formula: `Gini over the ${l.by.length} subgroup gains, equal weights${l.gini == null ? " (undefined: some subgroups lose)" : ""}`,
    rows: groups.find((g) => g[0] === l.k)[1].slice(0, 3).map((d) => ({ unit: "results", row: d.i })), columns: [{ column: "effect_value", label: "reported effect", value: null }, { column: "mean", label: "mean", value: null }] }));
}
