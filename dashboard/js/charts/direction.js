// direction.js — the figure "Number of studies (or estimates) finding a positive or negative effect" for one kind of outcome:
// the task types along the x axis, and for each three bars side by side: significantly better, no clear or mixed effect,
// significantly worse (drawGroupedBars; the user, 4 Dec 2026). Until then it was one diverging bar per task type
// (drawDiverging, which the figure of the other comparisons still uses). Task types with fewer than three studies are drawn
// together as Other. The numbers are computed in ../calc/direction.js; this file draws them and writes the paragraph.
import { svgIn, widthOf, block, legend, countLine, pctText, describeCount, summarizeList, esc, findings, lc, ridOf, estId, round1, unitLabels, notShown } from "./shared.js";
import { directionFigure, groupSummary, directionRows } from "../calc/direction.js";
import { directionOf, nStudies, kindOf, isTested, tailRank as tail } from "../calc/common.js";

const d3 = window.d3;
const MIN_STUDIES = 3;     // a task type with fewer studies in the figure has no bars of its own: it goes into Other
let countMode = "studies"; // "studies" (the default since 25 Nov 2026, the user) | "estimates": one unit per study × task type, by the direction of all its estimates
export const countModeNow = () => countMode;

// the three directions, drawn outward from zero; `one` the colour without a split, `a`/`b` the dark and light shade of the two groups of a split
export const DIR = {
  improved: { label: "Better (p < 0.05)", short: "better", one: "var(--c1d)", a: "var(--c1d)", b: "var(--blue)" },
  null: { label: "No clear effect (p ≥ 0.05 / CI spans 0)", study: "No clear or mixed effect", short: "no clear effect", one: "var(--grey)", a: "var(--grey-dark)", b: "var(--grey)" },      // two plain greys: the lilac grey of the second group read as the light pink (the user, 3 Dec 2026)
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
  // with a comparison on, each part of a bar carries its group's small drawing, where the part is wide enough (the user, 3 Dec 2026)
  if (o.split) {
    const ICO = 14;
    svg.append("g").attr("class", "seg-icons").selectAll("g").data(segs.filter((s) => s.grp && o.split[s.grp].icon && x(s.x1) - x(s.x0) >= ICO + 6)).join("g")
      .attr("transform", (s) => `translate(${(x(s.x0) + x(s.x1)) / 2 - ICO / 2},${top + s.i * rowH + 9 + (rowH - 18 - ICO) / 2}) scale(${ICO / 24})`)
      .html((s) => o.split[s.grp].icon);
  }
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top - 4).attr("y2", H - bottom).style("pointer-events", "none");
  svg.append("g").selectAll("text").data(geo.filter((g) => g.w)).join("text").attr("class", "axistitle").attr("text-anchor", "end")
    .attr("x", (g) => x(-g.c / 2 - g.w) - 4).attr("y", (g) => top + g.i * rowH + rowH / 2 + 4).text((g) => g.w);
  svg.append("g").selectAll("text").data(geo.filter((g) => g.b)).join("text").attr("class", "axistitle")
    .attr("x", (g) => x(g.c / 2 + g.b) + 4).attr("y", (g) => top + g.i * rowH + rowH / 2 + 4).text((g) => g.b);
}

// the task types along the x axis, three bars for each: better, no clear or mixed effect, worse; the height is the number of
// studies (or estimates). With a comparison on, each bar is stacked: the first group in the dark shade below, the second in
// the light one above. sectors: [[key, rows]] of rows that carry a test; o as for drawDiverging (label, sub, split, tips, unit, describe, title)
export function drawGroupedBars(body, sectors, o) {
  const groups = o.split ? ["a", "b"] : [null];
  const of = (d) => (o.split ? o.split.of(d) : null);
  const pick = (rs, dir, g) => rs.filter((d) => directionOf(d) === dir && (!g || of(d) === g));
  const DIRS = ["improved", "worse", "null"];                         // better, worse, then no clear or mixed effect (the user's order)
  // every type of task needs room for its name under its bars: on a narrow screen the figure keeps that width and scrolls
  // sideways inside its own box, the page does not
  const avail = widthOf(body), W = Math.min(920, Math.max(avail, 48 + sectors.length * 74)), scroll = W > avail;
  const m = { l: 38, r: 10, t: 36, b: 62 }, H = 280 + m.t + m.b;
  let host = body;
  if (scroll) { host = document.createElement("div"); host.className = "figscroll"; body.appendChild(host); }
  const svg = svgIn(host, W, H, o.title || "direction of the effects");
  if (scroll) svg.style("width", `${W}px`).style("max-width", "none");
  const x0 = d3.scaleBand().domain(sectors.map(([k]) => k)).range([m.l, W - m.r]).paddingInner(0.26).paddingOuter(0.1);
  const x1 = d3.scaleBand().domain(DIRS).range([0, x0.bandwidth()]).padding(0.1);
  const bars = sectors.flatMap(([k, rs]) => DIRS.map((dir) => ({ k, dir, rs, n: pick(rs, dir, null).length })));
  const y = d3.scaleLinear().domain([0, Math.max(2, d3.max(bars, (b) => b.n) || 2)]).nice().range([H - m.b, m.t]);
  const ticks = y.ticks(6).filter((t) => Number.isInteger(t));
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", m.l).attr("x2", W - m.r).attr("y1", (t) => y(t)).attr("y2", (t) => y(t));
  svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat(d3.format("d")).tickSize(4));
  svg.append("text").attr("class", "axistitle").attr("x", 4).attr("y", 11).text(`number of ${o.unit || "studies"}`);
  // the bars, stacked by group under a comparison
  const segs = [];
  for (const b of bars) {
    let at = 0;
    for (const grp of groups) { const it = pick(b.rs, b.dir, grp); if (it.length) { segs.push({ k: b.k, dir: b.dir, grp, items: it, y0: at, y1: at + it.length, total: b.rs.length }); at += it.length; } }
  }
  const bx = (s) => x0(s.k) + x1(s.dir);
  const rects = svg.append("g").selectAll("rect").data(segs).join("rect").attr("class", "mark")
    .attr("x", bx).attr("width", x1.bandwidth()).attr("y", (s) => y(s.y1)).attr("height", (s) => Math.max(1, y(s.y0) - y(s.y1))).attr("rx", 2)
    .attr("fill", (s) => (s.grp ? DIR[s.dir][s.grp] : DIR[s.dir].one));
  if (o.tips && o.describe) o.tips.mark(rects, (s) => o.describe(s));
  if (o.split) {                                                     // each part carries its group's small drawing where it is large enough
    const ICO = 14;
    svg.append("g").attr("class", "seg-icons").selectAll("g").data(segs.filter((s) => s.grp && o.split[s.grp].icon && x1.bandwidth() >= ICO + 4 && y(s.y0) - y(s.y1) >= ICO + 4)).join("g")
      .attr("transform", (s) => `translate(${bx(s) + x1.bandwidth() / 2 - ICO / 2},${(y(s.y0) + y(s.y1)) / 2 - ICO / 2}) scale(${ICO / 24})`).html((s) => o.split[s.grp].icon);
  }
  svg.append("g").selectAll("text").data(bars.filter((b) => b.n)).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
    .attr("x", (b) => x0(b.k) + x1(b.dir) + x1.bandwidth() / 2).attr("y", (b) => y(b.n) - 4).text((b) => b.n);
  svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", W - m.r).attr("y1", y(0)).attr("y2", y(0)).style("pointer-events", "none");
  // the names of the task types under their bars, on up to three lines
  svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "rowlabel").attr("text-anchor", "middle").each(function ([k, rs]) {
    const el = d3.select(this), cx = x0(k) + x0.bandwidth() / 2, room = x0.step() - 6, words = o.label(k).split(/\s+/), lines = [];
    const probe = el.append("tspan");
    for (const w of words) {                                         // greedy lines by measured width
      const cur = lines.length ? lines[lines.length - 1] : null;
      if (cur != null) { probe.text(`${cur} ${w}`); if (probe.node().getComputedTextLength() <= room) { lines[lines.length - 1] = `${cur} ${w}`; continue; } }
      lines.push(w);
    }
    probe.remove();
    const shown = lines.slice(0, 3); if (lines.length > 3) shown[2] = shown[2] + "…";
    shown.forEach((t, i) => el.append("tspan").attr("x", cx).attr("y", H - m.b + 16 + i * 14).text(t));
    if (o.sub) el.append("tspan").attr("x", cx).attr("y", H - m.b + 16 + shown.length * 14 + 1).attr("class", "axistitle").text(o.sub(k, rs, 120));
  });
  if (scroll) { const hint = document.createElement("p"); hint.className = "count"; hint.textContent = "The chart is wider than the screen: swipe it sideways."; body.appendChild(hint); }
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

  const caption = `For each type of task, three bars: the ${unit} in which the AI arm was significantly better (p < 0.05), those with no clear ${byStudy ? "or mixed " : ""}effect, and those in which it was significantly worse. Task types with fewer than ${MIN_STUDIES} studies${split ? " in the comparison" : ""} are drawn together as Other.`
    + (byStudy ? " Each study is counted once, and in the chart once under every type of task it covers: better when every tested estimate is significantly better, worse when every one is significantly worse, otherwise no clear or mixed effect." : " Each headline estimate is counted: one per outcome kind, task and arm pair.")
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
  // one setting with two choices (the user, 3 Dec 2026), in place of "headline or all main specifications" crossed with "each study once or each estimate"
  viewRow.innerHTML = `<span class="ctllab">Estimates</span><div class="controls"><button class="seg${byStudy ? " on" : ""}" type="button" data-count="studies">one per study and outcome kind</button><button class="seg${!byStudy ? " on" : ""}" type="button" data-count="estimates">headline estimates (one per outcome kind, task and arm pair)</button></div>`;
  viewRow.querySelectorAll("button[data-count]").forEach((b) => b.addEventListener("click", () => { countMode = b.dataset.count; again(); }));
  body.appendChild(viewRow);

  if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind under the current filter.</p>`; return; }

  // a type of task has bars of its own when at least three studies with a test stand in it; the others, and the label "other",
  // are drawn together as Other (the user, 4 Dec 2026). With a comparison on, the count is of the studies the comparison keeps, so
  // a type that falls under three joins Other. Before, the labels beyond the tenth folded into Other and could be shown again
  const keep = new Set(tested);
  const testedSectors = allSectors.map(([k, rs]) => [k, rs.filter((d) => keep.has(d))]).filter(([, rs]) => rs.length);
  const own = testedSectors.filter(([k, rs]) => k !== "other" && nStudies(rs) >= MIN_STUDIES), merged = testedSectors.filter(([k, rs]) => k === "other" || nStudies(rs) < MIN_STUDIES);
  const secs = [...own, ...(merged.length ? [[OTHER_TASK, merged.flatMap(([, rs]) => rs)]] : [])];
  const taskName = (k) => (k === OTHER_TASK || k === "other" ? "Other" : labelOf(tables.entries, "task_label", k));
  const inOther = merged.map(([k]) => (k === "other" ? "tasks filed as other" : taskName(k)));

  // one paragraph under the title, from the rows drawn (the user, 23 Nov 2026)
  {
    const which = state.mode === "main" ? "headline " : state.mode === "estimates" ? "main-specification " : "";
    const what = isTime ? "time saved" : kindLabel.toLowerCase();
    const named = allSectors.filter(([k]) => k !== "other");
    const rid = ridOf(model), n = fig.count;
    // with a split, each count is printed once per group on a box of the group's shade (the user, 25 Nov 2026). Counting studies, the
    // totals are studies (each once, as the over-time figure counts them); counting estimates, the headline estimates
    const nn = byStudy ? fig.countWhole : (k, g) => n(k, tested, g);
    const S = (k) => (split
      ? ["a", "b"].map((g) => `<span class="gchip" style="background:${DIR[k][g]}">${esc(split[g].label)} <b>${nn(k, g)}</b></span>`).join(" ")
      : `<b>${nn(k)}</b>`);
    // first who tested, then what was found (reworded on 3 Dec 2026, the user); then what the others report: an effect as a number,
    // with no p-value, standard error or interval in the record
    const lead = `<b>${fig.studies} studies</b> report a statistical test of the AI's effect on ${what}` + (byStudy ? "" : `, in <b>${tested.length} ${which}estimates</b>`);
    const untested = byStudy ? fig.whole.length - fig.wholeTested.length : fig.noTest;
    let html = `${lead}${split ? `, split by ${esc(split.label)}` : ""}${byStudy ? ". Each study counted once:" : ":"} ${S("improved")} show the AI arm significantly better (p < 0.05), ${S("worse")} significantly worse and ${S("null")} ${byStudy ? "no clear or mixed effect" : "no clear difference"}.`
      + (untested ? ` ${untested} more ${byStudy ? (untested === 1 ? "study gives" : "studies give") : (untested === 1 ? "estimate gives" : "estimates give")} the effect as a number with no test (no p-value, standard error or interval) and ${untested === 1 ? "is" : "are"} not drawn.` : "")
      + (byStudy && tested.length !== fig.wholeTested.length ? ` In the chart a study stands under every type of task it covers, ${tested.length} entries in all.` : "");
    const groups = split ? groupSummary(byStudy ? fig.whole : rows, split) : null;
    if (groups && groups.a.n && groups.b.n) html += ` As shares: ${esc(split.a.label)} <b>${Math.round(groups.a.share)}%</b> significantly better (${groups.a.better} of ${groups.a.n}), ${esc(split.b.label)} <b>${Math.round(groups.b.share)}%</b> (${groups.b.better} of ${groups.b.n})`
      + (groups.a.pctN && groups.b.pctN ? `; the median change in percent is ${pctText(groups.a.pct)} (${groups.a.pctN}) against ${pctText(groups.b.pct)} (${groups.b.pctN}).` : ".")
      + " The two groups are different studies, not two parts of one sample.";
    const a = fig.share[0], b = fig.share[fig.share.length - 1];
    if (fig.share.length >= 2 && a.i / a.m !== b.i / b.m) html += ` Among task types with three or more, the share significantly better is highest for ${lc(taskName(a.k))} (${a.i} of ${a.m}) and lowest for ${lc(taskName(b.k))} (${b.i} of ${b.m}).`;
    findings(root, html, { key: `effects.direction.${kind}`, data: {
      kind, label: kindLabel, scale: "estimates with a test, by direction and significance", mode: state.mode,
      count: byStudy ? "each study once (the totals); by task type a study stands in every row it covers (chart_entries)" : "headline estimates",
      split: split ? split.label : null, [byStudy ? "chart_entries" : "estimates"]: tested.length, studies: fig.studies, no_test: untested,
      groups: groups ? Object.fromEntries(["a", "b"].map((g) => [split[g].label, { units: groups[g].n, studies: groups[g].studies, significantly_better: groups[g].better, significantly_worse: groups[g].worse,
        share_better_pct: groups[g].share == null ? null : Math.round(groups[g].share), median_pct: round1(groups[g].pct), on_percent_scale: groups[g].pctN }])) : null,
      significantly_better: nn("improved"), no_clear_difference: nn("null"), significantly_worse: nn("worse"),

      by_task_type: named.map(([k, rs]) => ({ task_type: k, label: taskName(k), estimates: rs.filter((d) => directionOf(d) !== "notest").length, significantly_better: n("improved", rs), no_clear_difference: n("null", rs), significantly_worse: n("worse", rs), no_test: rs.filter((d) => directionOf(d) === "notest").length })),
      rows: rows.map((d) => ({ id: estId(d, rid(d)), rid: rid(d), study: d.study, task_type: d.taskLabel || null, measure: d.measure, unit: d.unit || null, direction: directionOf(d), pct: d.pct ? round1(d.pct.v) : null, p: d.p || null })),
    } });
  }

  // three bars per task type; estimates without a test are left out of the drawing (the user, 25 Nov 2026)
  const dirs = ["improved", "worse", "null"];
  legend(body, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] })))
    : dirs.map((k) => ({ label: byStudy && DIR[k].study ? DIR[k].study : DIR[k].label, colour: DIR[k].one })));
  drawGroupedBars(body, secs, {
    title: `${kindLabel}: ${unit} by direction and task type`, split, tips, unit,
    label: (k) => taskName(k),
    sub: (k, rs) => { const ns = nStudies(rs); return `${ns} stud${ns === 1 ? "y" : "ies"}`; },
    describe: (s) => {
      const papers = [...new Set(s.items.map((d) => d.study))];
      const pct = Math.round((100 * s.items.length) / s.total);
      const pctItems = s.items.filter((d) => d.pct);
      const parts = [];
      if (s.k === OTHER_TASK && inOther.length) parts.push(`Task types in Other (fewer than ${MIN_STUDIES} studies each): ${summarizeList(inOther, 12)}`);
      const tasksIncluded = summarizeList(s.items.map((d) => d.taskName), 6);
      if (tasksIncluded) parts.push(`Tasks included: ${tasksIncluded}`);
      if (pctItems.length) parts.push(`Range on % scale (${nStudies(pctItems)} studies): ${pctText(d3.min(pctItems, (d) => d.pct.v))} to ${pctText(d3.max(pctItems, (d) => d.pct.v))}`);
      const hows = summarizeList(s.items.map((d) => d.howMeasured), 5);
      if (hows) parts.push(`How measured: ${hows}`);
      parts.push(`Studies: ${summarizeList(papers, 6)}`);
      const d = describeCount(`${taskName(s.k)} · ${DIR[s.dir].label}${s.grp ? ` · ${split[s.grp].label}` : ""}`, unit, `${s.items.length} (${pct}%)`, papers,
        s.items.map((it) => ({ unit: "results", row: it.i, study: it.study })), [{ column: "measure", label: "Outcome", value: null }]);
      d.values = [{ label: unit, value: `${s.items.length} (${pct}%)` }, { label: "studies", value: papers.length }];
      d.note = parts.join("\n");
      return d;
    },
  });
  countLine(body, `${byStudy ? `${fig.studies} studies with a test of ${kindLabel.toLowerCase()}, drawn as ${tested.length} entries (one per study and type of task)` : `${tested.length} ${kindLabel.toLowerCase()} estimates with a test, from ${fig.studies} studies`}; ${fig.noTest} without a test are not drawn${inOther.length ? `; Other holds ${summarizeList(inOther.map(lc), 12)}` : ""}${split ? `; the split keeps the ${split.a.label} and the ${split.b.label}, other arms are left out` : ""}.`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} ${byStudy ? "entries (one per study and type of task)" : "estimates"} as a table, those without a test included</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>Direction</th>${split ? "<th>Group</th>" : ""}<th>As reported</th><th>p</th></tr></thead><tbody>`
    + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td>${esc(LABEL[directionOf(d)] || "")}</td>${split ? `<td>${esc(split[split.of(d)] ? split[split.of(d)].label : "")}</td>` : ""}<td class="n">${esc(d.effReported || "")}</td><td class="n">${esc(d.p || "")}</td></tr>`).join("")
    + "</tbody></table></div>";
  body.appendChild(det);

  // the studies this figure does not show, each under the first reason that applies (the user, 3 Dec 2026). `opts.full` is the
  // whole release: the figure itself gets only the comparisons of an AI arm with a no-AI reference on outcomes with a better side
  {
    const full = opts.full || model, rid = ridOf(full), page = new Map();
    for (const d of full.rows) if (d.role !== "reference" && !page.has(d.study)) page.set(d.study, rid(d));
    const names = (rs) => new Set(rs.map((d) => d.study)), item = (st) => ({ name: st, rid: page.get(st) });
    const every = names(full.rows.filter((d) => d.role !== "reference")), shown = names(tested.flatMap((u) => u._items || [u]));
    const ofKind = (m) => m.rows.filter((d) => d.role !== "reference" && kindOf(d) === kind);
    const headline = directionRows(model, [kind], state.mode);              // the headline estimates with an effect to sign, before a split
    const left = [...every].filter((st) => !shown.has(st)), taken = new Set();
    const take = (set) => { const out = left.filter((st) => !taken.has(st) && set.has(st)); out.forEach((st) => taken.add(st)); return out.map(item); };
    const what = isTime ? "time saved" : kindLabel.toLowerCase();
    const groups = [
      { reason: "Give the effect as a number, with no test: no p-value, standard error or interval in the record", studies: take(names(headline.filter((d) => !isTested(d) && (!split || split.of(d))))) },
      ...(split ? [{ reason: `In neither group of the comparison (${split.a.label}, ${split.b.label})`, studies: take(names(headline)) }] : []),
      { reason: `Report ${what} only for a part of the sample or in a supporting analysis, so no headline estimate`, studies: take(names(ofKind(model).filter((d) => directionOf(d) != null))) },
      { reason: `Report ${what} without an effect that can be signed for an AI arm against its reference`, studies: take(names(ofKind(model))) },
      { reason: `Report ${what} only in comparisons that are not AI against no AI (one AI against another, more against less use), or only on a measure with no better side`, studies: take(names(ofKind(full))) },
      { reason: `Do not report ${what}`, studies: take(every) },
    ];
    notShown(root, groups, every.size);
  }
}
