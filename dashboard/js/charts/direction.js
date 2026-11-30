// direction.js — the figure "Number of studies (or estimates) finding a positive or negative effect": one diverging bar per task
// type for one kind of outcome, significantly worse to the left of zero, significantly better to the right, no clear effect
// across it. The numbers are computed in ../calc/direction.js; this file draws them and writes the paragraph.
import { svgIn, widthOf, block, legend, countLine, pctText, describeCount, summarizeList, esc, findings, lc, ridOf, estId, round1, unitLabels } from "./shared.js";
import { directionFigure, groupSummary } from "../calc/direction.js";
import { directionOf, nStudies, tailRank as tail } from "../calc/common.js";

const d3 = window.d3;
let tasksExpanded = false;
let countMode = "studies"; // "studies" (the default since 25 Nov 2026, the user) | "estimates": one unit per study × task type, by the direction of all its estimates
export const countModeNow = () => countMode;
let groupsBy = "share";    // with a comparison on, the two groups are set side by side by "share" (significantly better) or "pct" (median change)

// the three directions, drawn outward from zero; `one` the colour without a split, `a`/`b` the dark and light shade of the two groups of a split
export const DIR = {
  improved: { label: "Better (p < 0.05)", short: "better", one: "var(--c1d)", a: "var(--c1d)", b: "var(--blue)" },
  null: { label: "No clear effect (p ≥ 0.05 / CI spans 0)", study: "No clear or mixed effect", short: "no clear effect", one: "var(--grey)", a: "var(--grey-deep)", b: "var(--null)" },
  worse: { label: "Worse (p < 0.05)", short: "worse", one: "var(--c5d)", a: "var(--c5d)", b: "var(--pink)" },
};

// a diverging bar per row: worse to the left of zero, better to the right, no clear effect as a band across zero;
// with a split, each part in a dark shade (the first group) and a light one (the second). sectors: [[key, rows]] of rows that
// carry a test; o: { label(k), sub(k, rows, leftWidth), split, tips, unit, describe(segment), onLabel(k), title } (the user, 25 Nov 2026)
export function drawDiverging(body, sectors, o) {
  const groups = o.split ? ["a", "b"] : [null];
  const of = (d) => (o.split ? o.split.of(d) : null);
  const pick = (rs, dir, g) => rs.filter((d) => directionOf(d) === dir && (!g || of(d) === g));
  const W = Math.min(920, widthOf(body)), left = Math.min(240, Math.max(120, W * 0.28)), pad = 30, right = 34, top = 10, bottom = 40, rowH = 40;
  const H = top + bottom + sectors.length * rowH;
  const svg = svgIn(body, W, H, o.title || "direction of the effects");
  const geo = sectors.map(([k, rs], i) => ({ k, rs, i, c: pick(rs, "null").length, w: pick(rs, "worse").length, b: pick(rs, "improved").length }));
  const m = Math.max(2, d3.max(geo, (g) => g.c / 2 + Math.max(g.w, g.b)) || 2);
  const x = d3.scaleLinear().domain([-m, m]).nice().range([left + pad, W - right]);
  const ticks = x.ticks(8).filter((t) => Number.isInteger(t));
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => d3.format("d")(Math.abs(t))).tickSize(4));
  svg.append("g").selectAll("line").data(geo.slice(1)).join("line").attr("class", "grid").attr("x1", 0).attr("x2", W - right).attr("y1", (g) => top + g.i * rowH).attr("y2", (g) => top + g.i * rowH);
  svg.append("text").attr("class", "axistitle").attr("x", x(0) - 8).attr("y", H - 6).attr("text-anchor", "end").text(o.leftLabel || "← AI arm worse");
  svg.append("text").attr("class", "axistitle").attr("x", x(0) + 8).attr("y", H - 6).text(o.rightLabel || `AI arm better (${o.unit || "estimates"}) →`);
  svg.append("g").selectAll("text").data(geo).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (g) => top + g.i * rowH + 16)
    .style("cursor", o.onLabel ? "pointer" : null).on("click", (ev, g) => o.onLabel && o.onLabel(g.k))
    .each(function (g) {
      const el = d3.select(this); let base = o.label(g.k);
      const t = el.append("tspan").attr("x", 6).text(base);
      while (t.node().getComputedTextLength() > left - 10 && base.length > 6) { base = base.slice(0, -4); t.text(base + "…"); }
      if (o.sub) el.append("tspan").attr("x", 6).attr("dy", "1.25em").attr("class", "axistitle").text(o.sub(g.k, g.rs, left));
    });
  const segs = [];
  for (const g of geo) {
    let p = -g.c / 2;
    for (const dir of ["null"]) for (const grp of groups) { const it = pick(g.rs, dir, grp); if (it.length) { segs.push({ ...g, dir, grp, items: it, x0: p, x1: p + it.length, total: g.rs.length }); p += it.length; } }
    p = -g.c / 2;
    for (const grp of groups) { const it = pick(g.rs, "worse", grp); if (it.length) { segs.push({ ...g, dir: "worse", grp, items: it, x0: p - it.length, x1: p, total: g.rs.length }); p -= it.length; } }
    p = g.c / 2;
    for (const grp of groups) { const it = pick(g.rs, "improved", grp); if (it.length) { segs.push({ ...g, dir: "improved", grp, items: it, x0: p, x1: p + it.length, total: g.rs.length }); p += it.length; } }
  }
  const rects = svg.append("g").selectAll("rect").data(segs).join("rect").attr("class", "mark")
    .attr("x", (s) => x(s.x0)).attr("width", (s) => Math.max(1, x(s.x1) - x(s.x0))).attr("y", (s) => top + s.i * rowH + 9).attr("height", rowH - 18).attr("rx", 2)
    .attr("fill", (s) => (s.grp ? DIR[s.dir][s.grp] : DIR[s.dir].one));
  if (o.tips && o.describe) o.tips.mark(rects, (s) => o.describe(s));
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top - 4).attr("y2", H - bottom).style("pointer-events", "none");
  svg.append("g").selectAll("text").data(geo.filter((g) => g.w)).join("text").attr("class", "axistitle").attr("text-anchor", "end")
    .attr("x", (g) => x(-g.c / 2 - g.w) - 4).attr("y", (g) => top + g.i * rowH + rowH / 2 + 4).text((g) => g.w);
  svg.append("g").selectAll("text").data(geo.filter((g) => g.b)).join("text").attr("class", "axistitle")
    .attr("x", (g) => x(g.c / 2 + g.b) + 4).attr("y", (g) => top + g.i * rowH + rowH / 2 + 4).text((g) => g.b);
}

// With a comparison on: which group does better (the user, 30 Nov 2026). One row for all task types and one per task type; on
// one axis, a dark marker for the first group and a light one for the second, at each group's share of units significantly
// better or at its median change in percent; the numbers at the right, the larger in bold. A group with fewer than three units
// in a row gets a small hollow marker and no bold. rows: [{ key, label, a, b }] with a and b from calc/direction.js groupSummary.
function drawGroups(host, rows, { split, by, unit, tips }) {
  const val = (g) => (by === "share" ? g.share : g.pct), cnt = (g) => (by === "share" ? g.n : g.pctN);
  rows = rows.filter((r) => val(r.a) != null || val(r.b) != null);
  if (!rows.length) { host.insertAdjacentHTML("beforeend", `<p class="muted small">Neither group has ${by === "share" ? "a tested unit" : "an estimate on the percent scale"} here.</p>`); return; }
  const fmt = (v) => (by === "share" ? `${Math.round(v)}%` : pctText(v));
  const W = Math.min(920, widthOf(host)), wide = W >= 640, left = Math.min(240, Math.max(120, W * 0.28)), right = wide ? 250 : 14, top = 22, bottom = 30, rowH = wide ? 30 : 46;
  const H = top + bottom + rows.length * rowH;
  const svg = svgIn(host, W, H, `The two groups side by side: ${by === "share" ? `share of ${unit} significantly better` : "median change in percent"}`);
  const vals = rows.flatMap((r) => [val(r.a), val(r.b)]).filter((v) => v != null);
  const x = (by === "share" ? d3.scaleLinear().domain([0, 100]) : d3.scaleLinear().domain([Math.min(-10, d3.min(vals)), Math.max(30, d3.max(vals))]).nice()).range([left + 12, W - right - 12]);
  const ticks = by === "share" ? [0, 25, 50, 75, 100] : x.ticks(6);
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => (by === "share" ? `${t}%` : `${t > 0 ? "+" : ""}${t}%`)).tickSize(4));
  if (by === "pct") svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top - 4).attr("y2", H - bottom);
  if (wide) svg.append("text").attr("class", "axistitle").attr("x", W - 4).attr("y", 12).attr("text-anchor", "end").text(`${split.a.label} · ${split.b.label}`);
  rows.forEach((r, i) => { r.y = top + i * rowH + (wide ? rowH / 2 : 16); });
  svg.append("g").selectAll("rect").data(rows.filter((_, i) => i % 2 === 1)).join("rect").attr("x", 0).attr("width", W).attr("y", (r) => r.y - (wide ? rowH / 2 : 16)).attr("height", rowH).attr("fill", "var(--surface-2)");
  // each group's numbers in words: the value and what it is out of
  const said = (g) => (val(g) == null ? "—" : by === "share" ? `${fmt(g.share)} (${g.better} of ${g.n})` : `${fmt(g.pct)} (${g.pctN})`);
  const few = (g) => cnt(g) < 3;                                         // too few to say which group does better
  const lead = (r) => (val(r.a) == null || val(r.b) == null || few(r.a) || few(r.b) || val(r.a) === val(r.b) ? null : val(r.a) > val(r.b) ? "a" : "b");
  const readout = (el, r) => { for (const g of ["a", "b"]) { el.append("tspan").style("font-weight", lead(r) === g ? "600" : null).style("fill", lead(r) === g ? "var(--ink)" : null).text(said(r[g])); if (g === "a") el.append("tspan").text("  ·  "); } };
  svg.append("g").selectAll("text").data(rows).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (r) => r.y + 4).style("font-weight", (r) => (r.key === "__all__" ? "600" : null))
    .each(function (r) { const t = d3.select(this); let s0 = r.label; t.text(s0); while (this.getComputedTextLength() > left - 4 && s0.length > 6) { s0 = s0.slice(0, -4); t.text(s0 + "…"); } });
  svg.append("g").selectAll("text").data(rows).join("text").attr("class", "axistitle").attr("x", wide ? W - 4 : 6).attr("y", (r) => (wide ? r.y + 4 : r.y + 20)).attr("text-anchor", wide ? "end" : "start")
    .each(function (r) { readout(d3.select(this), r); });
  svg.append("g").selectAll("line").data(rows.filter((r) => val(r.a) != null && val(r.b) != null)).join("line")
    .attr("x1", (r) => x(val(r.a))).attr("x2", (r) => x(val(r.b))).attr("y1", (r) => r.y).attr("y2", (r) => r.y).attr("stroke", "var(--stroke)")
    .attr("stroke-width", (r) => (few(r.a) || few(r.b) ? 1 : 1.6)).attr("stroke-opacity", (r) => (few(r.a) || few(r.b) ? 0.35 : 1));
  for (const g of ["a", "b"]) {
    const marks = svg.append("g").selectAll("circle").data(rows.filter((r) => val(r[g]) != null)).join("circle").attr("class", "mark")
      .attr("cx", (r) => x(val(r[g]))).attr("cy", (r) => r.y).attr("r", (r) => (few(r[g]) ? 4.5 : 6.5)).attr("fill", (r) => (few(r[g]) ? "var(--paper)" : DIR.improved[g]))
      .style("stroke", (r) => (few(r[g]) ? DIR.improved[g] : null)).style("stroke-width", (r) => (few(r[g]) ? 2 : null));
    if (tips) tips.mark(marks, (r) => {
      const d = describeCount(`${r.label} · ${split[g].label}`, by === "share" ? `${unit} significantly better` : "median change", said(r[g]), [...new Set(r[g].rows.map((u) => u.study))],
        r[g].rows.slice(0, 3).map((u) => ({ unit: "results", row: u.i })), [{ column: "measure", label: "Outcome", value: null }]);
      d.values = [{ label: `${unit} with a test`, value: r[g].n }, { label: "significantly better", value: `${r[g].better} (${r[g].n ? Math.round(r[g].share) : 0}%)` }, { label: "significantly worse", value: r[g].worse },
        { label: "median change, of those in percent", value: r[g].pct == null ? "—" : `${pctText(r[g].pct)} (${r[g].pctN})` }];
      return d;
    });
  }
}

const LABEL = { improved: "Improved (p < 0.05)", null: "No clear effect (p ≥ 0.05 / CI spans 0)", worse: "Worse (p < 0.05)", notest: "No test reported" };
const OTHER_TASK = "__other_tasks__";

export function drawDirection(root, model, opts) {
  const { tips, tables, labelOf, state, onOutcome } = opts;
  // a switch inside the figure redraws through the page (opts.redraw), which puts the section's own controls back into the card;
  // drawn alone, the figure redraws itself
  const again = opts.redraw || (() => drawDirection(root, model, opts));
  root.innerHTML = "";
  // a split (main.js SPLITS): two groups of arms, drawn in a dark and a light shade; arms in neither group leave the figure
  const split = opts.split || null;
  const fig = directionFigure(model, { outcome: state.outcome, mode: state.mode, countBy: countMode, split });
  const { kind, byStudy, tested, sectors: allSectors } = fig;
  state.outcome = kind;
  const rows = byStudy ? fig.rows.map(unitLabels) : fig.rows;
  const isTime = kind === "productivity_time";
  const kindLabel = isTime ? "Time saved" : labelOf(tables.results, "finding_type", kind);
  const unit = byStudy ? "studies" : "estimates";

  const caption = "Every estimate with a test, by task type: significantly worse to the left of zero, significantly better to the right, no clear effect across it (p < 0.05)."
    + (byStudy ? " Counted once per study and task type: better when every tested estimate is significantly better, worse when every one is significantly worse, otherwise no clear or mixed effect." : "")
    + (split ? ` With a comparison on, the first chart sets the two groups on one axis: each group's share of ${unit} significantly better, or its median change in percent (among those on the percent scale; the count in brackets); a small hollow marker stands on fewer than three. Almost every study belongs to one group only, so this sets studies of one kind against studies of another, which also differ in their tasks and designs; how two groups fare inside one study is in the section Who benefits.` : "");
  const body = block(root, `Number of ${unit} finding a positive or negative effect`, caption);
  { const h3 = root.querySelector(":scope > h3"); if (h3) h3.insertAdjacentHTML("beforeend", `<span class="h3sub"> · ${esc(kindLabel)}, by task type</span>`); }

  // two labelled rows, set apart (the user, 25 Nov 2026): which outcome (the five kinds with the most studies; no "other outcomes"),
  // then how the studies are counted
  if (onOutcome) {
    const row = document.createElement("div"); row.className = "ctlrow";
    const btnLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));
    row.innerHTML = `<span class="ctllab">Outcome</span><div class="controls">` + fig.kinds.filter((x) => x.kind !== "other" && x.kind !== "secondary_outcome").slice(0, 5)
      .map((x) => `<button class="seg${x.kind === kind ? " on" : ""}" data-kind="${esc(x.kind)}">${esc(btnLabel(x.kind))} (${x.studies} ${x.studies === 1 ? "study" : "studies"})</button>`).join("") + `</div>`;
    row.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => onOutcome(b.dataset.kind)));
    body.appendChild(row);
  }
  const viewRow = document.createElement("div"); viewRow.className = "ctlrow";
  viewRow.innerHTML = `<span class="ctllab">Count</span><div class="controls"><button class="seg${byStudy ? " on" : ""}" type="button" data-count="studies">Each study once</button><button class="seg${!byStudy ? " on" : ""}" type="button" data-count="estimates">Each estimate</button></div>`;
  viewRow.querySelectorAll("button[data-count]").forEach((b) => b.addEventListener("click", () => { countMode = b.dataset.count; again(); }));
  body.appendChild(viewRow);

  if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind under the current filter.</p>`; return; }

  // the labels fold beyond the tenth into Other; bundles, general work and the entries that are no task keep their own rows at the
  // bottom (the user, 27 Nov 2026)
  const groupRows = allSectors.filter(([k]) => tail(k) > 0 && k !== "other");
  const namedSectors = allSectors.filter(([k]) => tail(k) === 0);
  const canCollapseTasks = namedSectors.length > 10;
  const tasksCollapsed = canCollapseTasks && !tasksExpanded;
  const top10Keys = new Set(namedSectors.slice(0, 10).map(([k]) => k));
  const folded = allSectors.filter(([k]) => (tail(k) === 0 && !top10Keys.has(k)) || k === "other").flatMap(([, rs]) => rs);
  const sectors = tasksCollapsed ? [...namedSectors.slice(0, 10), ...(folded.length ? [[OTHER_TASK, folded]] : []), ...groupRows] : allSectors;
  const taskName = (k) => (k === OTHER_TASK || k === "other" ? "Other" : labelOf(tables.entries, "task_label", k));

  // one paragraph under the title, from the rows drawn (the user, 23 Nov 2026)
  {
    const which = state.mode === "main" ? "headline " : state.mode === "estimates" ? "main-specification " : "";
    const what = isTime ? "time saved" : kindLabel.toLowerCase();
    const named = allSectors.filter(([k]) => k !== "other");
    const rid = ridOf(model), n = fig.count;
    // with a split, each count is printed once per group on a box of the group's shade (the user, 25 Nov 2026)
    const S = (k) => (split
      ? ["a", "b"].map((g) => `<span class="gchip" style="background:${DIR[k][g]}">${esc(split[g].label)} <b>${n(k, tested, g)}</b></span>`).join(" ")
      : `<b>${n(k)}</b>`);
    const unitWord = byStudy ? "study × task-type units" : `${which}estimates`;
    let html = `Of the <b>${tested.length} ${unitWord}</b> of ${what} from ${fig.studies} studies that report a test${split ? `, split by ${esc(split.label)},` : ","} ${S("improved")} show the AI arm significantly better (p < 0.05), ${S("worse")} significantly worse and ${S("null")} ${byStudy ? "no clear or mixed effect" : "no clear difference"}. ${fig.noTest} more report no test and are not drawn.`;
    const groups = split ? groupSummary(rows, split) : null;
    if (groups && groups.a.n && groups.b.n) html += ` As shares: ${esc(split.a.label)} <b>${Math.round(groups.a.share)}%</b> significantly better (${groups.a.better} of ${groups.a.n}), ${esc(split.b.label)} <b>${Math.round(groups.b.share)}%</b> (${groups.b.better} of ${groups.b.n})`
      + (groups.a.pctN && groups.b.pctN ? `; the median change in percent is ${pctText(groups.a.pct)} (${groups.a.pctN}) against ${pctText(groups.b.pct)} (${groups.b.pctN}).` : ".")
      + " The two groups are different studies, not two parts of one sample.";
    const a = fig.share[0], b = fig.share[fig.share.length - 1];
    if (fig.share.length >= 2 && a.i / a.m !== b.i / b.m) html += ` Among task types with three or more, the share significantly better is highest for ${lc(taskName(a.k))} (${a.i} of ${a.m}) and lowest for ${lc(taskName(b.k))} (${b.i} of ${b.m}).`;
    findings(root, html, { key: `effects.direction.${kind}`, data: {
      kind, label: kindLabel, scale: "estimates with a test, by direction and significance", mode: state.mode, count: byStudy ? "study x task type" : "estimates",
      split: split ? split.label : null, estimates: tested.length, studies: fig.studies, no_test: fig.noTest,
      groups: groups ? Object.fromEntries(["a", "b"].map((g) => [split[g].label, { units: groups[g].n, studies: groups[g].studies, significantly_better: groups[g].better, significantly_worse: groups[g].worse,
        share_better_pct: groups[g].share == null ? null : Math.round(groups[g].share), median_pct: round1(groups[g].pct), on_percent_scale: groups[g].pctN }])) : null,
      significantly_better: n("improved"), no_clear_difference: n("null"), significantly_worse: n("worse"), 
      by_task_type: named.map(([k, rs]) => ({ task_type: k, label: taskName(k), estimates: rs.filter((d) => directionOf(d) !== "notest").length, significantly_better: n("improved", rs), no_clear_difference: n("null", rs), significantly_worse: n("worse", rs), no_test: rs.filter((d) => directionOf(d) === "notest").length })),
      rows: rows.map((d) => ({ id: estId(d, rid(d)), rid: rid(d), study: d.study, task_type: d.taskLabel || null, measure: d.measure, unit: d.unit || null, direction: directionOf(d), pct: d.pct ? round1(d.pct.v) : null, p: d.p || null })),
    } });
  }

  // with a comparison on: the two groups side by side first, then the counts
  if (split) {
    const h = document.createElement("h4"); h.className = "subfig"; h.textContent = groupsBy === "share" ? `Which group does better: share of ${unit} significantly better` : "Which group gains more: median change in percent";
    const ctl = document.createElement("div"); ctl.className = "ctlrow";
    ctl.innerHTML = `<span class="ctllab">Side by side</span><div class="controls"><button class="seg${groupsBy === "share" ? " on" : ""}" type="button" data-groups="share">share significantly better</button><button class="seg${groupsBy === "pct" ? " on" : ""}" type="button" data-groups="pct">median change in percent</button></div>`;
    ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { groupsBy = b.dataset.groups; again(); }));
    body.append(h, ctl);
    legend(body, ["a", "b"].map((g) => ({ label: split[g].label, colour: DIR.improved[g], round: true })));
    const box = document.createElement("div"); body.appendChild(box);
    drawGroups(box, [{ key: "__all__", label: "All task types", ...groupSummary(rows, split) }, ...sectors.map(([k, rs]) => ({ key: k, label: taskName(k), ...groupSummary(rs, split) }))], { split, by: groupsBy, unit, tips });
    countLine(body, `The larger of the two numbers is in bold where both groups have three ${unit} or more${groupsBy === "pct" ? " on the percent scale" : ""}; a small hollow marker stands on fewer than three, too few to say which group does better.`);
    const h2 = document.createElement("h4"); h2.className = "subfig"; h2.textContent = `The counts behind it: ${unit} by direction`; body.appendChild(h2);
  }
  // a diverging bar per task type; estimates without a test are left out of the drawing (the user, 25 Nov 2026)
  const dirs = ["improved", "null", "worse"];
  legend(body, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] })))
    : dirs.map((k) => ({ label: byStudy && DIR[k].study ? DIR[k].study : DIR[k].label, colour: DIR[k].one })));
  const keep = new Set(tested);
  const secs = sectors.map(([k, rs]) => [k, rs.filter((d) => keep.has(d))]).filter(([, rs]) => rs.length);
  drawDiverging(body, secs, {
    title: `${kindLabel} direction by task type`, split, tips, unit,
    label: (k) => taskName(k),
    sub: (k, rs, w) => { const ns = nStudies(rs); return w < 190 ? `${ns} st. · ${rs.length} ${byStudy ? "units" : "est."}` : `${ns} stud${ns === 1 ? "y" : "ies"} · ${rs.length} ${byStudy ? "units" : `estimate${rs.length === 1 ? "" : "s"}`}`; },
    onLabel: (k) => { if (k === OTHER_TASK) { tasksExpanded = true; again(); } },
    describe: (s) => {
      const papers = [...new Set(s.items.map((d) => d.study))];
      const pct = Math.round((100 * s.items.length) / s.total);
      const pctItems = s.items.filter((d) => d.pct);
      const parts = [];
      const tasksIncluded = summarizeList(s.items.map((d) => d.taskName), 6);
      if (tasksIncluded) parts.push(`Tasks included: ${tasksIncluded}`);
      if (pctItems.length) parts.push(`Range on % scale (${nStudies(pctItems)} studies): ${pctText(d3.min(pctItems, (d) => d.pct.v))} to ${pctText(d3.max(pctItems, (d) => d.pct.v))}`);
      const hows = summarizeList(s.items.map((d) => d.howMeasured), 5);
      if (hows) parts.push(`How measured: ${hows}`);
      parts.push(`Studies: ${summarizeList(papers, 6)}`);
      const d = describeCount(`${taskName(s.k)} · ${DIR[s.dir].label}${s.grp ? ` · ${split[s.grp].label}` : ""}`, unit, `${s.items.length} (${pct}%)`, papers,
        s.items.slice(0, 3).map((it) => ({ unit: "results", row: it.i })), [{ column: "measure", label: "Outcome", value: null }]);
      d.values = [{ label: unit, value: `${s.items.length} (${pct}%)` }, { label: "studies", value: papers.length }];
      d.note = parts.join("\n");
      return d;
    },
  });
  if (canCollapseTasks) {
    const ctl = document.createElement("div"); ctl.className = "controls"; ctl.style.marginTop = "10px"; ctl.style.marginBottom = "4px";
    const btn = document.createElement("button"); btn.className = "seg"; btn.type = "button";
    btn.textContent = tasksCollapsed ? "Show more task types" : "Show fewer task types";
    btn.addEventListener("click", () => { tasksExpanded = !tasksExpanded; again(); });
    ctl.appendChild(btn);
    body.appendChild(ctl);
  }
  countLine(body, `${tested.length} ${kindLabel.toLowerCase()} ${byStudy ? "study × task-type units" : "estimates"} with a test, from ${fig.studies} studies; ${fig.noTest} without a test are not drawn${split ? `; the split keeps the ${split.a.label} and the ${split.b.label}, other arms are left out` : ""}.`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} ${byStudy ? "study × task-type units" : "estimates"} as a table, those without a test included</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>Direction</th>${split ? "<th>Group</th>" : ""}<th>As reported</th><th>p</th></tr></thead><tbody>`
    + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td>${esc(LABEL[directionOf(d)] || "")}</td>${split ? `<td>${esc(split[split.of(d)] ? split[split.of(d)].label : "")}</td>` : ""}<td class="n">${esc(d.effReported || "")}</td><td class="n">${esc(d.p || "")}</td></tr>`).join("")
    + "</tbody></table></div>";
  body.appendChild(det);
}
