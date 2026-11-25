// radial.js — performance effects by task type: all studies by direction (improved / null / worse),
// or filtered to percent-change studies as a horizontal bar + dot plot (default) or concentric plot.
import { svgIn, widthOf, hash01, block, legend, countLine, pctText, describeEstimate, describeCount, summarizeList, esc, findings, andList, median, lc, ridOf, estId, round1, rowOut } from "./shared.js";
import { pickHeadlines } from "../derive.js";

const d3 = window.d3;
const RINGS = [-20, 0, 20, 50, 100];
let tasksExpanded = false;
let scaleMode = "all"; // "all" (direction across all studies) | "pct" (percent-change studies only)
const chartView = "bar"; // the concentric plot is gone (the user, 25 Nov 2026)
let countMode = "studies"; // "studies" (the default since 25 Nov 2026, the user) | "estimates": one unit per study × task type, by the direction of all its estimates

// the study × task-type units of the "count studies once" view: a unit is improved when every tested estimate is significantly
// better, worse when every one is significantly worse, null when none is significant, mixed otherwise, notest when none has a test
export const countModeNow = () => countMode;
// the rows the direction view draws for some kinds of outcome, under the page's mode (headline, main specifications, all)
export function directionRows(model, kinds, mode) {
  const kindOf = (d) => d.findingType || "other";
  const ev = model.rows.filter((d) => d.role !== "reference" && kinds.includes(kindOf(d)) && classifyDirection(d) !== null);
  if (mode === "all") return ev;
  if (mode === "estimates") return ev.filter((d) => d.role === "main" && !d.subgroupRow);
  return kinds.flatMap((k) => {
    const evk = ev.filter((d) => kindOf(d) === k);
    const hd = new Set(pickHeadlines(evk.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
    return evk.filter((d) => hd.has(d.i));
  });
}
export function studyUnits(rs, keyOf = (d) => `${d.study}|${d.taskLabel || "other"}`) {
  const by = new Map();
  for (const d of rs) { const k = keyOf(d); if (!by.has(k)) by.set(k, []); by.get(k).push(d); }
  return [...by.values()].map((items) => {
    const dirs = items.map((d) => classifyDirection(d)).filter(Boolean), tested = dirs.filter((x) => x !== "notest");
    const dir = !tested.length ? "notest" : tested.every((x) => x === "improved") ? "improved" : tested.every((x) => x === "worse") ? "worse" : tested.every((x) => x === "null") ? "null" : "mixed";
    const n = (k) => dirs.filter((x) => x === k).length, pcts = items.filter((d) => d.pct).map((d) => d.pct.v), f = items[0];
    return { ...f, _dir: dir, _items: items, taskName: items.length === 1 ? f.taskName : `${new Set(items.map((d) => d.taskName)).size} tasks`,
      measure: `${items.length} estimate${items.length === 1 ? "" : "s"}: ${summarizeList(items.map((d) => d.measure), 3)}`, howMeasured: summarizeList(items.map((d) => d.howMeasured), 3),
      horizon: "", p: "", effReported: `${n("improved")} better · ${n("null")} no difference · ${n("worse")} worse · ${n("notest")} no test`,
      pct: pcts.length ? { ...f.pct, v: median(pcts), lo: null, hi: null, how: "median of the study's estimates" } : null };
  });
}

const toNum = (v) => (typeof v === "number" && Number.isFinite(v) ? v : (typeof v === "string" && v.trim() !== "" && Number.isFinite(+v) ? +v : null));

// the four directions, drawn outward from zero; `one` the colour without a split, `a`/`b` the dark and light shade of the two groups of a split
export const DIR = {
  improved: { label: "Better (p < 0.05)", short: "better", one: "var(--c1d)", a: "var(--c1d)", b: "var(--blue)" },
  null: { label: "No clear effect (p ≥ 0.05 / CI spans 0)", short: "no clear effect", one: "var(--grey)", a: "var(--grey-deep)", b: "var(--null)" },
  mixed: { label: "Mixed (a study's estimates point both ways)", short: "mixed", one: "var(--yellow)", a: "var(--c7d)", b: "var(--yellow)" },
  worse: { label: "Worse (p < 0.05)", short: "worse", one: "var(--c5d)", a: "var(--c5d)", b: "var(--pink)" },
};

// a diverging bar per row: worse to the left of zero, better to the right, no clear effect (and mixed) as a band across zero;
// with a split, each part in a dark shade (the first group) and a light one (the second). sectors: [[key, rows]] of rows that
// carry a test; o: { label(k), sub(k, rows, leftWidth), split, tips, unit, describe(segment), onLabel(k), title } (the user, 25 Nov 2026)
export function drawDiverging(body, sectors, o) {
  const groups = o.split ? ["a", "b"] : [null];
  const of = (d) => (o.split ? o.split.of(d) : null);
  const pick = (rs, dir, g) => rs.filter((d) => classifyDirection(d) === dir && (!g || of(d) === g));
  const W = Math.min(920, widthOf(body)), left = Math.min(240, Math.max(120, W * 0.28)), pad = 30, right = 34, top = 10, bottom = 40, rowH = 40;
  const H = top + bottom + sectors.length * rowH;
  const svg = svgIn(body, W, H, o.title || "direction of the effects");
  const geo = sectors.map(([k, rs], i) => ({ k, rs, i, c: pick(rs, "null").length + pick(rs, "mixed").length, w: pick(rs, "worse").length, b: pick(rs, "improved").length }));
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
    for (const dir of ["null", "mixed"]) for (const grp of groups) { const it = pick(g.rs, dir, grp); if (it.length) { segs.push({ ...g, dir, grp, items: it, x0: p, x1: p + it.length, total: g.rs.length }); p += it.length; } }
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

export function classifyDirection(d) {
  if (d._dir !== undefined) return d._dir;                       // a study × task-type unit of the "count studies once" view
  const r = d.row;
  if (/sign unverified/i.test(String(r.get("result_notes") || ""))) return null;
  const sign = d.direction === "down" ? -1 : 1;
  const ev = toNum(r.get("effect_value")), mean = toNum(r.get("mean")), refMean = d.ref ? toNum(d.ref.get("mean")) : null;
  const zero = d.effType === "ratio" ? 1 : 0;
  let raw = null;
  if (ev != null) raw = ev - zero;
  else if (mean != null && refMean != null) raw = mean - refMean;
  if (raw == null) return null;
  const better = raw * sign;

  let sig = null;
  const pv = toNum(r.get("p_value"));
  const pr = String(r.get("p_reported") || "").trim();
  const lo = toNum(r.get("ci_low")), hi = toNum(r.get("ci_high")), se = toNum(r.get("se"));
  if (pv != null) {
    sig = pv < 0.05;
  } else if (pr) {
    if (/n\.?\s*s\.?|not\s+sig|>\s*0?\.05|>\s*0?\.[1-9]/i.test(pr)) sig = false;
    else if (/<\s*0?\.0[0-5]|<\s*\.0[0-5]|\*{2,3}/.test(pr)) sig = true;
    else {
      const m = pr.match(/([0-9]*\.[0-9]+)/);
      if (m) sig = parseFloat(m[1]) < 0.05;
    }
  }
  if (sig === null && lo != null && hi != null) sig = (lo > zero || hi < zero);
  if (sig === null && ev != null && se != null && se > 0) sig = Math.abs((ev - zero) / se) >= 1.96;

  if (better === 0 || sig === false) return "null";
  if (sig === true) return better > 0 ? "improved" : "worse";
  return "notest";
}

const TIERS = [
  { key: "improved", label: "Improved (p < 0.05)", colour: "var(--better)" },
  { key: "null", label: "No clear effect (p ≥ 0.05 / CI spans 0)", colour: "var(--null)" },
  { key: "mixed", label: "Mixed (a study's estimates point both ways)", colour: "var(--yellow)" },
  { key: "worse", label: "Worse (p < 0.05)", colour: "var(--worse)" },
  { key: "notest", label: "No test reported", colour: "var(--grey)" },
];

export function drawRadial(root, model, opts) {
  const { tips, tables, colour, labelOf, state, onOutcome } = opts;
  root.innerHTML = "";
  const isAll = scaleMode === "all";

  const rowsForKind = (k, mode = scaleMode) => {
    const ev = model.rows.filter((d) =>
      d.role !== "reference"
      && (d.findingType || "other") === k
      && (mode === "pct" ? !!d.pct : classifyDirection(d) !== null)
    );
    const al = ev.filter((d) => d.role === "main" && !d.subgroupRow);
    const hd = new Set(pickHeadlines(ev.filter((d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow))).map((d) => d.i));
    const rs = state.mode === "main" ? ev.filter((d) => hd.has(d.i)) : state.mode === "estimates" ? al : ev;
    return { every: ev, all: al, head: hd, rows: rs };
  };

  // Rank outcome kinds by number of distinct studies (tie-break by estimate count)
  const rawKinds = [...new Set(model.rows.filter((d) => d.role !== "reference").map((d) => d.findingType || "other"))];
  const kinds = rawKinds
    .map((k) => {
      const { rows: rs } = rowsForKind(k, scaleMode);
      return [k, new Set(rs.map((d) => d.study)).size, rs.length];
    })
    .filter(([, ns]) => ns > 0)
    .sort((a, b) => (a[0] === "other") - (b[0] === "other") || b[1] - a[1] || b[2] - a[2]);

  if (!kinds.some((k) => k[0] === state.outcome)) state.outcome = kinds.length ? kinds[0][0] : "productivity_time";
  const kind = state.outcome, isTime = kind === "productivity_time";
  const kindLabel = isTime ? "Time saved" : labelOf(tables.results, "finding_type", kind);
  const { head, rows: rowsK } = rowsForKind(kind, scaleMode);
  const byStudy = isAll && countMode === "studies";
  // a split (main.js SPLITS): two groups of arms, drawn in a dark and a light shade; arms in neither group leave the figure
  const split = isAll && opts.split ? opts.split : null;
  const rows0 = split ? rowsK.filter((d) => split.of(d)) : rowsK;
  const rows = byStudy ? studyUnits(rows0, split ? (d) => `${d.study}|${d.taskLabel || "other"}|${split.of(d)}` : undefined) : rows0;   // one unit per study × task type when counting studies once
  const allScaleStudies = new Set(rowsForKind(kind, "all").rows.map((d) => d.study)).size;
  const pctScaleStudies = new Set(rowsForKind(kind, "pct").rows.map((d) => d.study)).size;

  const isBar = chartView === "bar";
  const caption = isAll
    ? `All ${kindLabel.toLowerCase()} estimates (including Likert/rating scales and regression coefficients), classified by direction and statistical significance at p < 0.05. “Percent-change studies only” keeps the studies whose estimates can be read as a percent change.`
    : (isBar
      ? (isTime
        ? "Main time estimates on a percent/ratio scale, as the share of time saved against the reference arm (right of 0% = more time saved; left of 0% = the AI arm took longer). The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are other time outcomes."
        : `${kindLabel} estimates on a percent/ratio scale, as the percent change against the reference arm in the better direction (right of 0% = the AI arm did better; left of 0% = it did worse). The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are other estimates of this kind.`)
      : (isTime
        ? "Main time estimates on a percent/ratio scale, as the share of time saved against the reference arm (outer = more time saved; inside the dashed ring the AI arm took longer). The wedge is the sector's median over its headline estimates; large dots are headline estimates, small dots are other time outcomes."
        : `${kindLabel} estimates on a percent/ratio scale, as the percent change against the reference arm in the better direction (outer = the AI arm did better; inside the dashed ring it did worse). The wedge is the sector's median over its headline estimates; large dots are headline estimates, small dots are other estimates of this kind.`));

  const body = block(root, `${kindLabel}, by task type`, caption);

  // two labelled rows, set apart (the user, 25 Nov 2026): which outcome (the five kinds with the most studies; no "other outcomes"),
  // then which studies and how they are counted (no concentric plot)
  if (onOutcome) {
    const row = document.createElement("div"); row.className = "ctlrow";
    const btnLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));
    row.innerHTML = `<span class="ctllab">Outcome</span><div class="controls">` + kinds.filter(([k]) => k !== "other").slice(0, 5)
      .map(([k, ns]) => `<button class="seg${k === kind ? " on" : ""}" data-kind="${esc(k)}">${esc(btnLabel(k))} (${ns} ${ns === 1 ? "study" : "studies"})</button>`).join("") + `</div>`;
    row.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => onOutcome(b.dataset.kind)));
    body.appendChild(row);
  }
  const viewRow = document.createElement("div"); viewRow.className = "ctlrow";
  viewRow.innerHTML = `<span class="ctllab">Studies</span><div class="controls">`
    + `<button class="seg${isAll ? " on" : ""}" type="button" data-scale="all">All studies (${allScaleStudies})</button>`
    + `<button class="seg${!isAll ? " on" : ""}" type="button" data-scale="pct">Percent-change studies only (${pctScaleStudies})</button></div>`
    + (isAll ? `<span class="ctllab">Count</span><div class="controls"><button class="seg${byStudy ? " on" : ""}" type="button" data-count="studies">Each study once</button><button class="seg${!byStudy ? " on" : ""}" type="button" data-count="estimates">Each estimate</button></div>` : "");
  viewRow.querySelectorAll("button[data-scale]").forEach((b) => b.addEventListener("click", () => { scaleMode = b.dataset.scale; drawRadial(root, model, opts); }));
  viewRow.querySelectorAll("button[data-count]").forEach((b) => b.addEventListener("click", () => { countMode = b.dataset.count; drawRadial(root, model, opts); }));
  body.appendChild(viewRow);
  if (byStudy) { const note = document.createElement("p"); note.className = "muted small"; note.textContent = "Each study counts once per task type: better when every tested estimate is significantly better, worse when every one is significantly worse, no clear effect when none is significant, mixed when they point both ways. A study with many estimates no longer outweighs one with few."; body.appendChild(note); }

  if (!rows.length) { body.innerHTML += `<p class="muted small">No estimates of this kind under the current filter.</p>`; return; }

  // Group by task type, ranked by distinct studies then estimates; keep top 10 + Other by default
  const allSectors = d3.groups(rows, (d) => d.taskLabel || "other").sort((a, b) =>
    (a[0] === "other") - (b[0] === "other")
    || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
    || b[1].length - a[1].length
  );
  const OTHER_TASK = "__other_tasks__";
  const namedSectors = allSectors.filter(([k]) => k !== "other");
  const canCollapseTasks = namedSectors.length > 10;
  const tasksCollapsed = canCollapseTasks && !tasksExpanded;
  const top10Keys = new Set(namedSectors.slice(0, 10).map(([k]) => k));
  const sectors = tasksCollapsed
    ? [...namedSectors.slice(0, 10), [OTHER_TASK, allSectors.filter(([k]) => !top10Keys.has(k)).flatMap(([, rs]) => rs)]]
    : allSectors;
  const taskName = (k) => (k === OTHER_TASK || k === "other" ? "Other" : labelOf(tables.entries, "task_label", k));
  // one paragraph under the title, from the rows drawn (the user, 23 Nov 2026)
  {
    const which = state.mode === "main" ? "headline " : state.mode === "estimates" ? "main-specification " : "";
    const what = isTime ? "time saved" : kindLabel.toLowerCase();
    const named = allSectors.filter(([k]) => k !== "other");
    const rid = ridOf(model), regKey = `effects.direction.${kind}`;
    if (isAll) {
      const tested = rows.filter((d) => { const c = classifyDirection(d); return c && c !== "notest"; });
      const noTest = rows.length - tested.length;
      const n = (k, rs = tested, g = null) => rs.filter((d) => classifyDirection(d) === k && (!g || split.of(d) === g)).length;
      // with a split, each count is printed once per group on a box of the group's shade (the user, 25 Nov 2026)
      const S = (k) => (split
        ? ["a", "b"].map((g) => `<span class="gchip" style="background:${DIR[k][g]}">${esc(split[g].label)} <b>${n(k, tested, g)}</b></span>`).join(" ")
        : `<b>${n(k)}</b>`);
      const share = named.map(([k, rs]) => [k, rs.filter((d) => tested.includes(d))]).filter(([, rs]) => rs.length >= 3)
        .map(([k, rs]) => ({ k, m: rs.length, i: n("improved", rs) })).sort((a, b) => b.i / b.m - a.i / a.m || b.m - a.m);
      const unitWord = byStudy ? "study × task-type units" : `${which}estimates`;
      let html = `Of the <b>${tested.length} ${unitWord}</b> of ${what} from ${new Set(tested.map((d) => d.study)).size} studies that report a test${split ? `, split by ${esc(split.label)},` : ","} ${S("improved")} show the AI arm significantly better (p < 0.05), ${S("worse")} significantly worse and ${S("null")} no clear difference${byStudy ? `; in ${S("mixed")} the study's estimates point both ways` : ""}. ${noTest} more report no test and are not drawn.`;
      const a = share[0], b = share[share.length - 1];
      if (share.length >= 2 && a.i / a.m !== b.i / b.m) html += ` Among task types with three or more, the share significantly better is highest for ${lc(taskName(a.k))} (${a.i} of ${a.m}) and lowest for ${lc(taskName(b.k))} (${b.i} of ${b.m}).`;
      findings(root, html, { key: regKey, data: {
        kind, label: kindLabel, scale: "estimates with a test, by direction and significance", mode: state.mode, count: byStudy ? "study x task type" : "estimates",
        split: split ? split.label : null, estimates: tested.length, studies: new Set(tested.map((d) => d.study)).size, no_test: noTest,
        significantly_better: n("improved"), no_clear_difference: n("null"), significantly_worse: n("worse"), ...(byStudy ? { mixed: n("mixed") } : {}),
        by_task_type: named.map(([k, rs]) => ({ task_type: k, label: taskName(k), estimates: rs.length, significantly_better: n("improved", rs), no_clear_difference: n("null", rs), significantly_worse: n("worse", rs), no_test: rs.filter((d) => classifyDirection(d) === "notest").length })),
        rows: rows.map((d) => ({ id: estId(d, rid(d)), rid: rid(d), study: d.study, task_type: d.taskLabel || null, measure: d.measure, unit: d.unit || null, direction: classifyDirection(d), pct: d.pct ? round1(d.pct.v) : null, p: d.p || null })),
      } });
    } else {
      const hs = rows.filter((d) => head.has(d.i)), base = hs.length ? hs : rows;
      const meds = named.map(([k, rs]) => { const h = rs.filter((d) => head.has(d.i)), b = h.length ? h : rs; return { k, m: b.length, v: median(b.map((d) => d.pct.v)) }; }).filter((x) => x.m >= 3).sort((a, b) => b.v - a.v);
      let html = `The median ${hs.length ? "headline " : ""}estimate of ${what} is <b>${pctText(median(base.map((d) => d.pct.v)))}</b> against the reference arm (${base.length} estimates from ${new Set(base.map((d) => d.study)).size} studies); ${base.filter((d) => d.pct.v > 0).length} of the ${base.length} favour the AI arm.`;
      if (meds.length >= 2) html += ` Among task types with three or more estimates, the median is largest for ${lc(taskName(meds[0].k))} (${pctText(meds[0].v)}) and smallest for ${lc(taskName(meds[meds.length - 1].k))} (${pctText(meds[meds.length - 1].v)}).`;
      findings(root, html, { key: regKey, data: {
        kind, label: kindLabel, scale: "percent change against the reference arm", mode: state.mode, estimates: base.length, studies: new Set(base.map((d) => d.study)).size,
        median_pct: round1(median(base.map((d) => d.pct.v))), favour_ai: base.filter((d) => d.pct.v > 0).length,
        by_task_type: meds.map((x) => ({ task_type: x.k, label: taskName(x.k), estimates: x.m, median_pct: round1(x.v) })),
        rows: base.map((d) => rowOut(d, rid(d))),
      } });
    }
  }
  const addTasksToggle = () => {
    if (!canCollapseTasks) return;
    const ctl = document.createElement("div"); ctl.className = "controls"; ctl.style.marginTop = "10px"; ctl.style.marginBottom = "4px";
    const btn = document.createElement("button"); btn.className = "seg"; btn.type = "button";
    btn.textContent = tasksCollapsed ? "Show more task types" : "Show fewer task types";
    btn.addEventListener("click", () => { tasksExpanded = !tasksExpanded; drawRadial(root, model, opts); });
    ctl.appendChild(btn);
    body.appendChild(ctl);
  };

  if (isAll) {
    // a diverging bar per task type: worse to the left of zero, better to the right, no clear effect as a band across zero;
    // estimates without a test are left out of the drawing (the user, 25 Nov 2026)
    const dirs = byStudy ? ["improved", "null", "mixed", "worse"] : ["improved", "null", "worse"];
    legend(body, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] })))
      : dirs.map((k) => ({ label: DIR[k].label, colour: DIR[k].one })));
    const tested = rows.filter((d) => { const c = classifyDirection(d); return c && c !== "notest"; });
    const keep = new Set(tested);
    const secs = sectors.map(([k, rs]) => [k, rs.filter((d) => keep.has(d))]).filter(([, rs]) => rs.length);
    const unit = byStudy ? "studies" : "estimates";
    drawDiverging(body, secs, {
      title: `${kindLabel} direction by task type`, split, tips, unit,
      label: (k) => taskName(k),
      sub: (k, rs, w) => { const ns = new Set(rs.map((d) => d.study)).size; return w < 190 ? `${ns} st. · ${rs.length} ${byStudy ? "units" : "est."}` : `${ns} stud${ns === 1 ? "y" : "ies"} · ${rs.length} ${byStudy ? "units" : `estimate${rs.length === 1 ? "" : "s"}`}`; },
      onLabel: (k) => { if (k === OTHER_TASK) { tasksExpanded = true; drawRadial(root, model, opts); } },
      describe: (s) => {
        const papers = [...new Set(s.items.map((d) => d.study))];
        const pct = Math.round((100 * s.items.length) / s.total);
        const pctItems = s.items.filter((d) => d.pct);
        const parts = [];
        const tasksIncluded = summarizeList(s.items.map((d) => d.taskName), 6);
        if (tasksIncluded) parts.push(`Tasks included: ${tasksIncluded}`);
        if (pctItems.length) parts.push(`Range on % scale (${new Set(pctItems.map((d) => d.study)).size} studies): ${pctText(d3.min(pctItems, (d) => d.pct.v))} to ${pctText(d3.max(pctItems, (d) => d.pct.v))}`);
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
    addTasksToggle();
    countLine(body, `${tested.length} ${kindLabel.toLowerCase()} ${byStudy ? "study × task-type units" : "estimates"} with a test, from ${new Set(tested.map((d) => d.study)).size} studies; ${rows.length - tested.length} without a test are not drawn${split ? `; the split keeps the ${split.a.label} and the ${split.b.label}, other arms are left out` : ""}.`);
    const tierLabel = Object.fromEntries([...TIERS.map((t) => [t.key, t.label]), ["mixed", DIR.mixed.label]]);
    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>The ${rows.length} ${byStudy ? "study × task-type units" : "estimates"} as a table, those without a test included</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>Direction</th>${split ? "<th>Group</th>" : ""}<th>As reported</th><th>p</th></tr></thead><tbody>`
      + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td>${esc(tierLabel[classifyDirection(d)] || "")}</td>${split ? `<td>${esc(split[split.of(d)] ? split[split.of(d)].label : "")}</td>` : ""}<td class="n">${esc(d.effReported || "")}</td><td class="n">${esc(d.p || "")}</td></tr>`).join("")
      + "</tbody></table></div>";
    body.appendChild(det);
    return;
  }

  // Legend at top for % view too
  legend(body, [
    { label: "median > 0% (better)", colour: "var(--blue)" },
    { label: "median < 0% (worse)", colour: "var(--pink)" },
    { label: "headline estimate (large) · other estimates (small)", colour: "var(--grey)", round: true },
  ]);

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
    // row labels (clicking "Other" expands)
    svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "rowlabel")
      .attr("x", 6).attr("y", (s, i) => top + i * rowH + 18)
      .style("cursor", (s) => (s[0] === OTHER_TASK ? "pointer" : null))
      .on("click", (ev, s) => { if (s[0] === OTHER_TASK) { tasksExpanded = true; drawRadial(root, model, opts); } })
      .each(function (s, i) {
        const el = d3.select(this), k = new Set(s[1].map((d) => d.study)).size;
        let base = taskName(s[0]);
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
      .attr("class", ({ d }) => `mark${head.has(d.i) ? "" : " minor"}`)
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
        const t = d3.select(this), lines = wrap(taskName(s[0])), k = new Set(s[1].map((d) => d.study)).size;
        lines.forEach((l, j) => t.append("tspan").attr("x", 0).attr("dy", j ? "1.2em" : 0).text(l));
        t.append("tspan").attr("x", 0).attr("dy", "1.2em").attr("class", "axistitle").text(`${k} stud${k === 1 ? "y" : "ies"} · median ${pctText(meds[i])}`);
      });
    }
    // the dots
    const angle = (d, i) => a0(i) + (a1(i) - a0(i)) * (0.15 + 0.7 * hash01(`${d.rec.id}|${d.row.get("estimate")}|${d.i}`));
    const pts = sectors.flatMap(([k, rs], i) => rs.map((d) => ({ d, i })));
    const dots = svg.append("g").selectAll("circle").data(pts).join("circle")
      .attr("class", ({ d }) => `mark${head.has(d.i) ? "" : " minor"}`)
      .attr("cx", ({ d, i }) => cx + scale(d.pct.v) * Math.cos(angle(d, i))).attr("cy", ({ d, i }) => cy + scale(d.pct.v) * Math.sin(angle(d, i)))
      .attr("r", ({ d }) => (head.has(d.i) ? 5.5 : 3.2)).attr("fill", ({ i }) => colour.of(sectors[i][0]));
    tips.mark(dots, ({ d }) => describeEstimate(d, "pct", tables));
    svg.append("g").selectAll("text").data(RINGS).join("text").attr("class", "axistitle").attr("x", cx + 4).attr("y", (t) => cy - scale(t) - 3).text((t) => `${t > 0 ? "+" : ""}${t}%`);
    // centre
    const c = svg.append("text").attr("class", "label").attr("x", cx).attr("y", cy - 6).attr("text-anchor", "middle").style("font-family", "var(--serif)").style("font-size", wide ? "17px" : "13px");
    c.append("tspan").attr("x", cx).text(isTime ? "Time saved" : kindLabel);
    c.append("tspan").attr("x", cx).attr("dy", "1.2em").text("by task type");
  }

  addTasksToggle();
  countLine(body, `${rows.length} ${isTime ? "time saved" : kindLabel.toLowerCase()} estimates from ${pctScaleStudies} of ${allScaleStudies} studies (those on a % / ratio scale); ${head.size} headline estimates (one per outcome kind, task and arm pair).`);
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The ${rows.length} estimates as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>${isTime ? "Time saved" : "Change, better direction"}</th><th>As reported</th><th>Headline</th></tr></thead><tbody>`
    + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td class="n">${pctText(d.pct.v)}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td>${head.has(d.i) ? "yes" : ""}</td></tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}

// the comparisons that are not people with the AI against people without it (the user, 25 Nov 2026): for the outcome chosen above,
// one diverging bar per kind of comparison, counted as the direction figure counts (each study once by default)
const OTHER_LABEL = {
  ai_variant: "Same AI, a feature, prompt or interface changed",
  ai_vs_ai: "One AI against another",
  dose: "More against less use of the AI",
  association: "Users against non-users, not assigned",
  vs_benchmark: "Against an outside benchmark",
  human_ai_vs_ai: "People with the AI against the AI alone",
  interaction: "Differences between groups, not against no AI",
};
export function drawOtherComparisons(root, model, opts) {
  const { tips, tables, labelOf, state, split } = opts;
  root.innerHTML = "";
  const kind = state.outcome || "productivity_time";
  const kindLabel = kind === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", kind);
  const body = block(root, `${kindLabel}: the other comparisons`, "Comparisons that are not people with the AI against people without it, by what they compare, drawn as the figure above: worse to the left of zero, better to the right. Better means the first-named condition did better: the changed AI version, the AI listed first, more use, the users. Estimates without a test are left out.");
  const byStudy = countMode === "studies";
  const keyOf = (d) => (OTHER_LABEL[d.contrast] ? d.contrast : "other");
  const labelK = (k) => OTHER_LABEL[k] || "Other comparisons";
  let rs = directionRows(model, [kind], state.mode);
  if (split) rs = rs.filter((d) => split.of(d));
  if (byStudy) rs = studyUnits(rs, (d) => `${d.study}|${keyOf(d)}${split ? `|${split.of(d)}` : ""}`);
  const tested = rs.filter((d) => { const c = classifyDirection(d); return c && c !== "notest"; });
  const unit = byStudy ? "studies" : "estimates";
  if (!tested.length) {
    findings(root, `No other comparisons of ${lc(kindLabel)} report a test.`, { key: `effects.other.${kind}`, data: { kind, comparisons: [] } });
    body.innerHTML = `<p class="muted small">Nothing to draw for this outcome.</p>`; return;
  }
  const nS = (xs) => new Set(xs.map((d) => d.study)).size;
  const secs = d3.groups(tested, keyOf).sort((a, b) => (a[0] === "other") - (b[0] === "other") || nS(b[1]) - nS(a[1]) || b[1].length - a[1].length);
  const dirs = byStudy ? ["improved", "null", "mixed", "worse"] : ["improved", "null", "worse"];
  legend(body, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] }))) : dirs.map((k) => ({ label: DIR[k].label, colour: DIR[k].one })));
  drawDiverging(body, secs, {
    title: `${kindLabel}: other comparisons`, split, tips, unit, leftLabel: "← first-named worse", rightLabel: `first-named better (${unit}) →`,
    label: labelK,
    sub: (k, xs, w) => `${nS(xs)} stud${nS(xs) === 1 ? "y" : "ies"} · ${xs.length} ${byStudy ? "units" : (w < 190 ? "est." : "estimates")}`,
    describe: (s) => {
      const papers = [...new Set(s.items.map((d) => d.study))];
      const d = describeCount(`${labelK(s.k)} · ${DIR[s.dir].label}${s.grp ? ` · ${split[s.grp].label}` : ""}`, unit, `${s.items.length}`, papers,
        s.items.slice(0, 3).map((it) => ({ unit: "results", row: it.i })), [{ column: "measure", label: "Outcome", value: null }]);
      d.note = [`Tasks: ${summarizeList(s.items.map((x) => x.taskName), 6)}`, `Studies: ${summarizeList(papers, 6)}`].join("\n");
      return d;
    },
  });
  const better = (xs) => xs.filter((d) => classifyDirection(d) === "improved").length;
  findings(root, `Besides the comparisons of AI against no AI above, ${nS(tested)} studies compare ways of using the AI on ${lc(kindLabel)}: ${andList(secs.map(([k, xs]) => `${lc(labelK(k))} (${better(xs)} of ${xs.length} significantly better)`))}. These say which version or use of the AI works better, not what having the AI does.`,
    { key: `effects.other.${kind}`, data: { kind, label: kindLabel, count: unit, comparisons: secs.map(([k, xs]) => ({ comparison: k, label: labelK(k), [unit]: xs.length, studies: nS(xs), significantly_better: better(xs),
      significantly_worse: xs.filter((d) => classifyDirection(d) === "worse").length, no_clear_difference: xs.filter((d) => classifyDirection(d) === "null").length })) } });
  countLine(body, `${tested.length} ${byStudy ? "study units" : "estimates"} with a test from ${nS(tested)} studies; ${rs.length - tested.length} without a test are left out.`);
}
