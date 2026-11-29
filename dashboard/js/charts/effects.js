// effects.js — one dot per estimate, by outcome kind: a % panel and a standardised panel.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, gText, describeEstimate, esc, optionLabel, findings, andList, median, lc, ridOf, estId, round1, rowOut } from "./shared.js";
import { pickHeadlines } from "../derive.js";
import { drawForest } from "./forest.js";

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

let effectsExpanded = false;
let pctBy = "kind", pctKind = null;   // the percent strip's rows: kinds of outcome, or task types within one kind (the user, 29 Nov 2026)

// the estimates the effects figures show under the page's mode: main, one per outcome kind × task × arm pair (the headline
// rule); estimates, every main specification for the full sample; all, those plus the subgroup, supporting and robustness ones
export function modeRows(model, state) {
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  if (state.mode === "all") return contrasts;
  if (state.mode === "estimates") return contrasts.filter((d) => d.role === "main" && !d.subgroupRow);
  const h = new Set(pickHeadlines(contrasts.filter((d) => (d.pct || d.g) && (d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow)))).map((d) => d.i));
  return contrasts.filter((d) => h.has(d.i));
}

export function drawEffects(roots, model, opts) {
  const { tips, tables, colour, classLabel, state } = opts;
  const rows = modeRows(model, state);
  const what = state.mode === "main" ? "headline estimates (one per outcome kind, task and arm pair)" : state.mode === "estimates" ? "estimates (the papers' main specifications)" : "estimates, subgroup, supporting and robustness ones included";
  const pctRows = rows.filter((d) => d.pct), gRows = rows.filter((d) => d.g);
  const rawKey = (d) => d.findingType || d.outcomeClass || "other";
  const OTHER_OUT = "__other_outcomes__";
  for (let [root, panel, rs, title, caption, axisTitle] of [
    [roots.pct, "pct", pctRows, "Change against the reference arm, in percent", "Reported percent changes, ratios, and mean differences, regression coefficients and differences-in-differences in the outcome's units divided by the reference arm's mean (from the record, or read from the paper's text by a targeted pass). The axis is compressed beyond ±20%.", "% change vs the reference arm →"],
    [roots.g, "g", gRows, "Standardised differences", "Reported standardised differences and Hedges' g where both arms' mean, SD and n are printed.", "standardised difference (SD) →"],
  ]) {
    if (!root) continue;                                                   // the standardised panel is off (1 Nov 2026): too few estimates carry one
    root.innerHTML = "";
    // Rank outcome kinds by distinct studies then estimates; keep top 5 + Other by default
    const rankedKinds = d3.groups(rs, rawKey).sort((a, b) =>
      (a[0] === "other") - (b[0] === "other")
      || new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size
      || b[1].length - a[1].length
    );
    const namedKinds = rankedKinds.filter(([k]) => k !== "other" && k !== "performance_dispersion");   // a spread has no better side (the user, 29 Nov 2026)
    const canCollapse = namedKinds.length > 5;
    const top5Set = new Set(namedKinds.slice(0, 5).map(([k]) => k));
    // the five kinds with the most studies only; no "other outcomes" row or toggle (the user, 25 Nov 2026)
    const yKey = rawKey;
    const yLabel = (k) => classLabel(k);
    rs = rs.filter((d) => top5Set.has(rawKey(d)));
    // rows by task type within one kind of outcome (the user, 29 Nov 2026): the kind is chosen under the figure's paragraph
    const kindBtns = namedKinds.slice(0, 5);
    if (panel === "pct" && pctBy === "type" && !kindBtns.some(([k]) => k === pctKind)) pctKind = kindBtns.length ? kindBtns[0][0] : null;
    const byType = panel === "pct" && pctBy === "type" && !!pctKind;
    if (byType) rs = rs.filter((d) => rawKey(d) === pctKind);
    const yKey2 = byType ? (d) => d.taskLabel || "other" : yKey, yLabel2 = byType ? (k) => classLabelTask(k) : yLabel;
    const title2 = byType ? `${title} · ${lc(classLabel(pctKind))}, by task type` : title;
    const grouped = byType ? "Grouped by task type, for one kind of outcome. Within a type, one line per study: a study with several headline estimates for the type has several dots on its line, joined by a grey bar, and the right column gives their range and number. "
      : "Grouped by the kind of outcome. Within a kind, one line per study and task type: a study with several headline estimates for the same task type and kind of outcome has several dots on its line, joined by a grey bar, and the right column gives their range and number. ";

    if (panel === "pct" && state.mode === "main" && rs.length <= 160)
      drawForest(root, rs, { yKey: yKey2, yLabel: yLabel2, colour, tips, tables, title: title2, taskTypeLabel: classLabelTask, axisTitle,
        caption: grouped + "The thin line through a dot is the confidence interval where the paper reports one; the shaded bands mark the studies. " + caption });
    else drawPanel(root, rs, panel, { yKey: yKey2, yLabel: yLabel2, colour, tips, tables, title: title2, caption, axisTitle });
    if (panel === "pct") {
      const row = document.createElement("div"); row.className = "ctlrow";
      row.innerHTML = `<span class="ctllab">Rows</span><div class="controls"><button class="seg${pctBy === "kind" ? " on" : ""}" data-by="kind">kinds of outcome</button><button class="seg${pctBy === "type" ? " on" : ""}" data-by="type">task types, for one kind</button></div>`
        + (byType ? `<span class="ctllab">Outcome</span><div class="controls">${kindBtns.map(([k, ds]) => `<button class="seg${k === pctKind ? " on" : ""}" data-kind="${esc(k)}">${esc(classLabel(k))} (${new Set(ds.map((d) => d.study)).size})</button>`).join("")}</div>` : "");
      row.querySelectorAll("button[data-by]").forEach((b) => b.addEventListener("click", () => { pctBy = b.dataset.by; drawEffects(roots, model, opts); }));
      row.querySelectorAll("button[data-kind]").forEach((b) => b.addEventListener("click", () => { pctKind = b.dataset.kind; drawEffects(roots, model, opts); }));
      const body = root.querySelector(".body"); if (body) body.prepend(row); else root.appendChild(row);
    }
    const items = colour.keys.map((k) => ({ label: k === "other" ? "other" : (classLabelTask(k) || k), colour: colour.of(k), round: true }));
    if (state.mode !== "main") items.push({ label: "the papers' main specification (large) · supporting, robustness or subgroup (small)", colour: "var(--grey)", round: true });
    legend(root, items);
    if (panel === "pct" && rs.length) {
      const short = state.mode === "main" ? "headline estimates" : state.mode === "estimates" ? "main-specification estimates" : "estimates";
      const byKind = (byType ? d3.groups(rs, yKey2).sort((a, b) => new Set(b[1].map((d) => d.study)).size - new Set(a[1].map((d) => d.study)).size).slice(0, 4).map(([k, ds]) => [k, ds, classLabelTask(k)])
        : namedKinds.slice(0, 3).map(([k, ds]) => [k, ds, classLabel(k)])).map(([k, ds, name]) => `${pctText(median(ds.map((d) => d.pct.v)))} for ${lc(name)} (${new Set(ds.map((d) => d.study)).size} stud${new Set(ds.map((d) => d.study)).size === 1 ? "y" : "ies"})`);
      const rid = ridOf(model);
      findings(root, `The AI arm did better in <b>${rs.filter((d) => d.pct.v > 0).length} of the ${rs.length}</b> ${short}${byType ? ` of ${lc(classLabel(pctKind))}` : ""} on the percent scale, from ${new Set(rs.map((d) => d.study)).size} studies.`
        + (byKind.length ? ` By ${byType ? "task type" : "kind of outcome"}, the median change is ${andList(byKind)}.` : "")
        + " These are medians of the estimates as the papers report them, not pooled effects; the pooled estimates are in the figure above.",
      { key: "effects.percent", data: {
        mode: state.mode, what: short, estimates: rs.length, studies: new Set(rs.map((d) => d.study)).size, favour_ai: rs.filter((d) => d.pct.v > 0).length,
        by_kind: namedKinds.map(([k, ds]) => ({ kind: k, label: classLabel(k), estimates: ds.length, studies: new Set(ds.map((d) => d.study)).size, median_pct: round1(median(ds.map((d) => d.pct.v))), favour_ai: ds.filter((d) => d.pct.v > 0).length })),
        rows: rs.map((d) => rowOut(d, rid(d))),
      } });
    }
    const skipped = rows.length - rs.length;
    countLine(root, `${rs.length} of ${rows.length} ${what} on this scale${skipped ? `; ${skipped} are in other units and appear on the paper cards` : ""}.`);
  }
  function classLabelTask(k) { return state.taskLabel ? state.taskLabel(k) : k; }
}

// the subgroup category of a result row, from the subgroup taxonomy (labeling/taxonomy/subgroups.json)
const subCat = (d, subgroups) => { const m = subgroups && subgroups[d.subgroup.trim()]; return m ? m.category : "other"; };
const subKind = (d, subgroups) => { const m = subgroups && subgroups[d.subgroup.trim()]; return m ? m.kind : "level"; };
const pretty = (k) => String(k).replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());

let subTab = "skill"; // "skill" | "occupation" | "other"

const toNum = (v) => (typeof v === "number" && Number.isFinite(v) ? v : (typeof v === "string" && v.trim() !== "" && Number.isFinite(+v) ? +v : null));
const LOW_RE = /\b(low|below|novice|junior|never coded|bottom|q1|q25|pgy1)\b|less experienced|after 2016|<=|≤|<\s*10/i;
const HIGH_RE = /\b(high|above|advanced|senior|competent|top|q4|q75|pgy3)\b|prior 2016|>/i;
const LOW_FIRST_VS = /\b(low\s*skill|low|below|novice|junior|inexperienced|less experienced|never coded|bottom)\b[^]*?\bvs\.?\b/i;

function skillSide(label) {
  const s = String(label || "").trim();
  const isLow = LOW_RE.test(s);
  const isHigh = HIGH_RE.test(s) || (/\bexperienced\b/i.test(s) && !/less experienced/i.test(s));
  if (isLow && !isHigh) return "low";
  if (isHigh && !isLow) return "high";
  return null;
}

// Signed effect in the "better" direction in the paper's native unit (or % when available)
function signedNative(d) {
  const r = d.row;
  if (/sign unverified/i.test(String(r.get("result_notes") || ""))) return null;
  if (d.pct) return { v: d.pct.v, text: pctText(d.pct.v), isPct: true };
  const sign = d.direction === "down" ? -1 : 1;
  const ev = toNum(r.get("effect_value")), mean = toNum(r.get("mean")), refMean = d.ref ? toNum(d.ref.get("mean")) : null;
  const zero = d.effType === "ratio" ? 1 : 0;
  let raw = null;
  if (ev != null) raw = ev - zero;
  else if (mean != null && refMean != null) raw = mean - refMean;
  if (raw == null) return null;
  const v = raw * sign;
  const txt = d.effReported ? `${d.effReported}${d.effUnits ? " " + d.effUnits : ""}` : `${v > 0 ? "+" : ""}${Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2)}`;
  return { v, text: txt, isPct: false };
}

function sigOfRow(d) {
  const r = d.row;
  const zero = d.effType === "ratio" ? 1 : 0;
  const pv = toNum(r.get("p_value"));
  const pr = String(r.get("p_reported") || "").trim();
  const lo = toNum(r.get("ci_low")), hi = toNum(r.get("ci_high")), se = toNum(r.get("se")), ev = toNum(r.get("effect_value"));
  if (pv != null) return pv < 0.05;
  if (pr) {
    if (/n\.?\s*s\.?|not\s+sig|>\s*0?\.05|>\s*0?\.[1-9]/i.test(pr)) return false;
    if (/<\s*0?\.0[0-5]|<\s*\.0[0-5]|\*{2,3}|∗{2,3}/.test(pr)) return true;
    const m = pr.match(/([0-9]*\.[0-9]+)/);
    if (m) return parseFloat(m[1]) < 0.05;
  }
  if (lo != null && hi != null) return (lo > zero || hi < zero);
  if (ev != null && se != null && se > 0) return Math.abs((ev - zero) / se) >= 1.96;
  return null;
}

export function drawSubgroups(root, model, opts) {
  const { tips, tables, colour, state, subgroups } = opts;
  root.innerHTML = "";
  const allSubRows = model.rows.filter((d) => d.role !== "reference" && d.subgroupRow && (state.mode === "all" || d.role === "main"));
  if (!allSubRows.length) { root.innerHTML = `<h3>Who benefits</h3><p class="muted small">No subgroup estimates under the current filter.</p>`; return; }

  const isSkillCat = (d) => { const c = subCat(d, subgroups); return c === "skill_prior_performance" || c === "experience_tenure"; };
  const levelRows = allSubRows.filter((d) => subKind(d, subgroups) !== "contrast");

  // 1) Paired low-vs-high subgroup levels -> gap = (novice gain) - (expert gain)
  const pairedByKey = new Map();
  for (const d of levelRows.filter(isSkillCat)) {
    const sd = skillSide(d.subgroup);
    if (!sd) continue;
    const eff = signedNative(d);
    if (!eff) continue;
    const k = `${d.rec.id}|${d.measure}|${d.row.get("arm")}|${d.horizon || ""}`;
    if (!pairedByKey.has(k)) pairedByKey.set(k, { key: k, study: d.study, measure: d.measure, taskName: d.taskName, low: [], high: [] });
    pairedByKey.get(k)[sd].push({ d, eff });
  }
  const unified = [];
  const coveredKeys = new Set();
  for (const g of pairedByKey.values()) {
    if (!g.low.length || !g.high.length) continue;
    coveredKeys.add(`${g.study}|${g.measure}`);
    const lowItem = g.low[0], highItem = g.high[0];
    const lowV = d3.mean(g.low, (x) => x.eff.v), highV = d3.mean(g.high, (x) => x.eff.v);
    const gap = lowV - highV;
    const mag = Math.max(Math.abs(lowV), Math.abs(highV), 1e-9);
    const dir = Math.abs(gap) <= 1e-9 ? "null" : (gap > 0 ? "equalizing" : "experts");
    unified.push({
      source: "paired", study: g.study, measure: g.measure, taskName: g.taskName,
      kind: lowItem.d.findingType || lowItem.d.outcomeClass || "other", rec: lowItem.d.rec.id, role: lowItem.d.role,
      lowV, highV, lowD: lowItem.d, highD: highItem.d, lowLabel: lowItem.d.subgroup, highLabel: highItem.d.subgroup,
      bothPct: g.low.every((x) => x.eff.isPct) && g.high.every((x) => x.eff.isPct),
      sameUnit: [...g.low, ...g.high].every((x) => x.eff.isPct) || [...g.low, ...g.high].every((x) => !x.eff.isPct),
      d: lowItem.d, isPct: lowItem.eff.isPct && highItem.eff.isPct,
      dir, sig: null, normGap: Math.max(-1, Math.min(1, gap / (2 * mag) * 2)),
      detail: `${lowItem.eff.text} vs ${highItem.eff.text}`,
      note: `${lowItem.d.subgroup} vs ${highItem.d.subgroup}`,
      flipped: false,
    });
  }

  // 2) Skill/experience interactions & contrasts -> oriented to convention: positive = equalizing (novice - expert)
  const seenInt = new Set();
  for (const d of allSubRows.filter((r) => isSkillCat(r) && subKind(r, subgroups) === "contrast")) {
    const eff = signedNative(d);
    if (!eff) continue;
    const dedup = `${d.study}|${d.measure}`;
    if (coveredKeys.has(dedup) || seenInt.has(`${dedup}|${d.subgroup}`)) continue;
    seenInt.add(`${dedup}|${d.subgroup}`);
    const lowFirst = LOW_FIRST_VS.test(d.subgroup);
    // Standard convention in regressions is AI × HigherSkill or High vs Low -> multiply by -1 so positive = equalizing
    const oriented = lowFirst ? eff.v : -eff.v;
    const sig = sigOfRow(d);
    const dir = (oriented === 0 || sig === false) ? "null" : (oriented > 0 ? "equalizing" : "experts");
    unified.push({
      source: "interaction", study: d.study, measure: d.measure, taskName: d.taskName,
      kind: d.findingType || d.outcomeClass || "other", rec: d.rec.id, role: d.role, oriented,
      d, isPct: eff.isPct,
      dir, sig, normGap: dir === "null" ? 0 : (dir === "equalizing" ? 0.65 : -0.65),
      detail: `${eff.text}${lowFirst ? "" : " (×−1)"}`,
      note: d.subgroup,
      flipped: !lowFirst,
    });
  }

  // Sort: Equalizing first, then No clear difference, then Experts gained more
  const order = { equalizing: 0, null: 1, experts: 2 };
  unified.sort((a, b) => (order[a.dir] - order[b.dir]) || (b.normGap - a.normGap) || a.study.localeCompare(b.study));

  const skillStudies = new Set(unified.map((u) => u.study)).size;
  const occRows = levelRows.filter((d) => subCat(d, subgroups) === "occupation_role" && signedNative(d) !== null);
  const occStudies = new Set(occRows.map((d) => d.study)).size;
  const otherRows = levelRows.filter((d) => !isSkillCat(d) && subCat(d, subgroups) !== "occupation_role" && d.pct);
  const otherStudies = new Set(otherRows.map((d) => d.study)).size;

  const title = subTab === "skill"
    ? "Skill & experience: who gained more?"
    : subTab === "occupation"
      ? "Occupation / role: who did the task"
      : "Other subgroup splits (in percent)";
  const caption = subTab === "skill"
    ? "Who gained more from the AI: the lower-skilled or less experienced, or the higher-skilled or more experienced? One comparison per study and kind of outcome, on the study's headline measure where it has one. Where the paper reports both groups' effects in one unit, the two are drawn side by side, each row on its own scale; interactions and differences are listed with the direction the paper reports."
    : subTab === "occupation"
      ? "Effects by the participants' occupation or job role within each study (who did the task, not the task category): one line per study and outcome, a dot per role, coloured by the role's O*NET-SOC major group. Values are scaled within each study (+1 = its largest gain); the reported value is in each dot's tooltip."
      : "Remaining subgroup dimensions (education, gender, AI familiarity, expertise domain, firm/team, other) on the percent-change scale. Hover any dot for the paper and specific subgroup.";

  const body = block(root, title, caption);

  // Main category tabs
  const tabs = document.createElement("div"); tabs.className = "controls";
  tabs.innerHTML =
    `<button class="seg${subTab === "skill" ? " on" : ""}" type="button" data-tab="skill">Skill &amp; experience (${skillStudies} studies)</button>`
    + `<button class="seg${subTab === "occupation" ? " on" : ""}" type="button" data-tab="occupation">Occupation / role (${occStudies} studies)</button>`
    + `<button class="seg${subTab === "other" ? " on" : ""}" type="button" data-tab="other">Other splits (${otherStudies} studies)</button>`;
  tabs.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { subTab = b.dataset.tab; drawSubgroups(root, model, opts); }));
  body.appendChild(tabs);

  // TAB 1: skill & experience, one comparison per study × kind of outcome (the user, 23 Nov 2026). Kinds outside the
  // coded list fold into "other". The measure is the study's headline measure for that outcome where it has one, and a
  // pair of group levels beats an interaction. Pairs are drawn as dumbbells, each row on its own scale (the larger of
  // the two effects reaches the end of the axis; the numbers as reported on the right); interactions are listed.
  if (subTab === "skill") {
    const known = new Set(((tables.results.col && tables.results.col("finding_type")) || {}).options?.map((o) => o.value) || []);
    const fold = (k) => (known.has(k) ? k : "other");
    const headMeasures = new Set(model.rows.filter((d) => d.headline === true && d.role !== "reference").map((d) => `${d.rec.id}|${d.measure}`));
    const drawable = (u) => u.source === "paired" && u.sameUnit;      // both sides in one unit: a pair mixing % and seconds is listed
    const rank = (u) => [drawable(u) ? 0 : 1, headMeasures.has(`${u.rec}|${u.measure}`) ? 0 : 1, u.role === "main" ? 0 : 1, u.source === "paired" && u.bothPct ? 0 : 1];
    const cmp = (a, b) => { const ra = rank(a), rb = rank(b); for (let i = 0; i < ra.length; i++) if (ra[i] !== rb[i]) return ra[i] - rb[i]; return String(a.measure).localeCompare(String(b.measure)); };
    const units = d3.groups(unified, (u) => `${u.study}|${fold(u.kind)}`).map(([, us]) => us.slice().sort(cmp)[0]);
    const kindName = (k) => (k === "productivity_time" ? "time saved" : k === "other" ? "other outcome" : String(optionLabel(tables.results, "finding_type", k)).toLowerCase());
    const SIMILAR = 0.05;                                                 // a gap under 5% of the larger effect reads as similar
    units.forEach((u) => {
      if (u.source === "paired" && !u.sameUnit) {                        // % on one side, seconds on the other: only opposite signs decide
        u.verdict = u.lowV > 0 && u.highV <= 0 ? "equalizing" : u.highV > 0 && u.lowV <= 0 ? "experts" : "unclear"; return;
      }
      if (!drawable(u)) { u.verdict = u.dir; return; }
      const m = Math.max(Math.abs(u.lowV), Math.abs(u.highV)) || 1;
      u.xl = u.lowV / m; u.xh = u.highV / m; u.rel = (u.lowV - u.highV) / m;
      u.verdict = Math.abs(u.rel) < SIMILAR ? "null" : u.rel > 0 ? "equalizing" : "experts";
    });
    // the units as computed, for scripts that read the page headlessly (the complexity × expertise test, 28 Nov 2026)
    root.__units = units.map((u) => ({ study: u.study, rec: u.rec, title: u.d.title, task: u.d.task, taskName: u.taskName, measure: u.measure, kind: fold(u.kind), source: u.source, lowV: u.lowV, highV: u.highV, oriented: u.oriented,
      bothPct: u.bothPct, sameUnit: u.sameUnit, isPct: u.isPct, lowLabel: u.lowLabel, highLabel: u.highLabel, verdict: u.verdict, rel: u.rel, detail: u.detail, note: u.note, role: u.role }));
    const order = { equalizing: 0, null: 1, experts: 2, unclear: 3 };
    const bells = units.filter(drawable).sort((a, b) => (order[a.verdict] - order[b.verdict]) || (b.rel - a.rel) || a.study.localeCompare(b.study));
    const listed = units.filter((u) => !drawable(u)).sort((a, b) => (order[a.verdict] - order[b.verdict]) || a.study.localeCompare(b.study));
    const nStu = new Set(units.map((u) => u.study)).size;
    const n = (v) => units.filter((u) => u.verdict === v).length;
    const rid = ridOf(model);
    findings(root, `In <b>${n("equalizing")} of ${units.length}</b> comparisons from ${nStu} studies (one per study and kind of outcome), the lower-skilled or less experienced gained more from the AI; the higher-skilled or more experienced gained more in ${n("experts")}, and ${n("null")} show no clear difference${n("unclear") ? `; ${n("unclear")} cannot be compared, the two groups being reported in different units` : ""}. `
      + "Most papers report each group's effect without testing the gap between them, so this counts directions, not significant differences.",
    { key: "subgroups.skill", data: {
      comparisons: units.length, studies: nStu, lower_skilled_gained_more: n("equalizing"), higher_skilled_gained_more: n("experts"), no_clear_difference: n("null"), not_comparable: n("unclear"),
      units: units.map((u) => ({ id: estId(u.d, rid(u.d)), rid: rid(u.d), study: u.study, kind: u.kind, measure: u.measure, how: u.source === "paired" ? "both groups' effects" : "interaction or difference", groups: u.note, reported: u.detail, verdict: u.verdict })),
    } });
    const verdictText = (v) => (v === "equalizing" ? "lower-skilled gained more" : v === "experts" ? "higher-skilled gained more" : v === "unclear" ? "not comparable (units differ)" : "no clear difference");

    if (bells.length) {
      const h = document.createElement("h4"); h.style.cssText = "font:600 14px var(--sans);margin:18px 0 6px"; h.textContent = `Both groups' effect, as the paper reports it (${bells.length})`; body.appendChild(h);
      const W = Math.min(980, widthOf(body)), left = Math.min(330, Math.max(160, W * 0.34)), right = Math.min(260, Math.max(130, W * 0.26)), top = 22, bottom = 14, rowH = 30;
      const H = top + bottom + bells.length * rowH;
      const svg = svgIn(body, W, H, "The lower- and higher-skilled group's effect in each study");
      const x = d3.scaleLinear().domain([-1.08, 1.08]).range([left, W - right]);
      svg.append("text").attr("class", "axistitle").attr("x", x(-0.55)).attr("y", 12).attr("text-anchor", "middle").text("← worse with the AI");
      svg.append("text").attr("class", "axistitle").attr("x", x(0.55)).attr("y", 12).attr("text-anchor", "middle").text("better with the AI →");
      svg.append("text").attr("class", "axistitle").attr("x", W - 4).attr("y", 12).attr("text-anchor", "end").text("lower- vs higher-skilled, as reported");
      bells.forEach((u, i) => { u.y = top + i * rowH + rowH / 2; });
      svg.append("g").selectAll("rect.band").data(bells.filter((_, i) => i % 2 === 1)).join("rect")
        .attr("x", 0).attr("width", W).attr("y", (u) => u.y - rowH / 2).attr("height", rowH).attr("fill", "var(--surface-2)");
      svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
      const rowLabels = svg.append("g").selectAll("text.rowlabel").data(bells).join("text")
        .attr("class", "rowlabel ml-mark").attr("x", 6).attr("y", (u) => u.y + 4)
        .style("cursor", "help")
        .each(function (u) {
          const el = d3.select(this);
          el.append("tspan").style("font-weight", "600").text(u.study);
          const m = ` · ${kindName(u.kind)}`;
          const t2 = el.append("tspan").attr("class", "axistitle").text(m);
          if (this.getComputedTextLength() > left - 16) {
            t2.text(` · ${kindName(u.kind).split(/\s+/)[0]}`);
          }
        });
      tips.mark(rowLabels, (u) => describeEstimate(u.lowD, u.bothPct ? "pct" : null, tables, {
        extraNote: `Comparison: ${u.lowLabel} vs ${u.highLabel} (${u.detail}) · ${verdictText(u.verdict)}`,
      }));
      svg.append("g").selectAll("line.bell").data(bells).join("line")
        .attr("x1", (u) => x(u.xl)).attr("x2", (u) => x(u.xh)).attr("y1", (u) => u.y).attr("y2", (u) => u.y)
        .attr("stroke", "var(--stroke)").attr("stroke-width", 1.6);
      const lowDots = svg.append("g").selectAll("circle.low").data(bells).join("circle")
        .attr("cx", (u) => x(u.xl)).attr("cy", (u) => u.y).attr("r", 6).attr("fill", "var(--c1d)").attr("stroke", "var(--stroke)");
      const highDots = svg.append("g").selectAll("rect.high").data(bells).join("rect")
        .attr("x", (u) => x(u.xh) - 5.5).attr("y", (u) => u.y - 5.5).attr("width", 11).attr("height", 11).attr("rx", 1.5)
        .attr("fill", "var(--c5d)").attr("stroke", "var(--stroke)");
      tips.mark(lowDots, (u) => describeEstimate(u.lowD, u.bothPct ? "pct" : null, tables, { extraNote: `Lower-skilled or less experienced: ${u.lowLabel} · ${verdictText(u.verdict)}` }));
      tips.mark(highDots, (u) => describeEstimate(u.highD, u.bothPct ? "pct" : null, tables, { extraNote: `Higher-skilled or more experienced: ${u.highLabel} · ${verdictText(u.verdict)}` }));
      svg.append("g").selectAll("text.readout").data(bells).join("text").attr("class", "axistitle").attr("x", W - 4).attr("y", (u) => u.y + 4).attr("text-anchor", "end")
        .each(function (u) {
          const removal = /sign reversed/i.test(String(u.lowD.row.get("result_notes") || ""));
          const el = d3.select(this); let t = u.detail + (removal ? " (printed as the effect of losing the AI)" : u.lowD.direction === "down" ? " (lower is better)" : "");
          el.text(t);
          while (this.getComputedTextLength() > right - 10 && t.length > 8) { t = t.slice(0, -4); el.text(t + "…"); }
        });
      legend(body, [
        { label: "lower-skilled or less experienced (circle)", colour: "var(--c1d)", round: true },
        { label: "higher-skilled or more experienced (square)", colour: "var(--c5d)" },
      ]);
      countLine(body, "Each row has its own scale: the larger of the two effects reaches the end of the axis, so a row shows which group gained more and by how much relative to the other, not how large the effect is; the reported numbers are on the right. Where a study splits into more than two levels, each side is the mean of its levels. A gap under 5% of the larger effect counts as no clear difference; the papers rarely test the gap.");
    }

    if (listed.length) {
      const fold = document.createElement("details"); fold.className = "table"; fold.style.marginTop = "16px";
      fold.innerHTML = `<summary style="font:600 14px var(--sans);color:var(--ink)">Reported as an interaction, a difference, or in two different units (${listed.length})</summary>`;
      body.appendChild(fold);
      const chip = (v) => `<span style="display:inline-block;padding:1px 8px;border-radius:999px;border:1px solid var(--stroke);font-size:12px;white-space:nowrap;color:var(--ink);background:${v === "equalizing" ? "var(--better)" : v === "experts" ? "var(--worse)" : v === "unclear" ? "var(--paper)" : "var(--null)"}">${verdictText(v)}</span>`;
      const wrap = document.createElement("div"); wrap.className = "tablewrap";
      wrap.innerHTML = `<table><thead><tr><th>Study</th><th>Outcome</th><th>Split</th><th>Result</th><th>As reported</th></tr></thead><tbody>`
        + listed.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure || kindName(u.kind))}</td><td>${esc(u.source === "paired" ? `${u.lowLabel} vs ${u.highLabel}` : u.note)}</td><td>${chip(u.verdict)}</td><td class="n">${esc(u.detail)}</td></tr>`).join("")
        + `</tbody></table></div>`;
      fold.appendChild(wrap);
      countLine(fold, "Interactions are oriented so that a positive value means the lower-skilled gained more (×−1 marks a high-minus-low term turned round); an interaction with p ≥ 0.05 counts as no clear difference. A pair reported in two different units is compared only when the two effects have opposite signs.");
    }

    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>All ${unified.length} skill and experience comparisons behind these rows</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Outcome</th><th>Type</th><th>Subgroup / interaction</th><th>Reported</th><th>Convention</th><th>Verdict</th></tr></thead><tbody>`
      + unified.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure)}</td><td>${u.source}</td><td>${esc(u.note)}</td><td class="n">${esc(u.detail)}</td><td>${u.flipped ? "×−1 (High−Low)" : "as reported"}</td><td>${u.dir === "equalizing" ? "Equalizing (novices +)" : u.dir === "experts" ? "Experts +" : "No clear diff"}</td></tr>`).join("") + "</tbody></table></div>";
    body.appendChild(det);
    return;
  }

  // TAB 2: Occupation / role grouped by study
  if (subTab === "occupation") {
    if (!occRows.length) { body.innerHTML += `<p class="muted small">No occupation/role subgroup estimates under the current filter.</p>`; return; }
    // one outcome per paper and task — the one split by the most roles, a headline first on a tie — and one row per role; the rows
    // grouped by the O*NET-SOC major group of the role (labeling/taxonomy/subgroups.json, mapped by hand) (the user, 25 Nov 2026)
    const socOf = (d) => { const m = subgroups && subgroups[d.subgroup.trim()]; return (m && m.soc_group) || "Not mapped"; };
    const picked = [];
    for (const [, rs] of d3.groups(occRows, (d) => `${d.rec.id}|${d.task}`)) {
      const ms = d3.groups(rs, (d) => d.measure).map(([m, xs]) => ({ m, xs, roles: new Set(xs.map((d) => d.subgroup.trim())).size, head: xs.some((d) => d.headline === true) }))
        .sort((a, b) => b.roles - a.roles || b.head - a.head || a.m.localeCompare(b.m))[0];
      const effs = d3.rollups(ms.xs, (v) => v[0], (d) => d.subgroup.trim()).map(([role, d]) => ({ role, d, eff: signedNative(d) })).filter((x) => x.eff !== null);
      const maxAbs = d3.max(effs, (x) => Math.abs(x.eff.v)) || 1;
      for (const x of effs) picked.push({ ...x, norm: x.eff.v / maxAbs, study: x.d.study, measure: x.d.measure, soc: socOf(x.d) });
    }
    const nStudies = (xs) => new Set(xs.map((x) => x.study)).size;
    const groupsSoc = d3.groups(picked, (x) => x.soc).sort((a, b) => (/^Not /.test(a[0]) - /^Not /.test(b[0])) || nStudies(b[1]) - nStudies(a[1]) || a[0].localeCompare(b[0]));
    const papers = d3.groups(picked, (x) => `${x.study}|${x.measure}`);
    const multi = papers.filter(([, xs]) => xs.length >= 2);
    const same = multi.filter(([, xs]) => xs.every((x) => x.eff.v > 0) || xs.every((x) => x.eff.v < 0)).length;
    const rid = ridOf(model);
    findings(root, `${occStudies} ${occStudies === 1 ? "study splits" : "studies split"} their results by the participants' occupation or role. One outcome per paper and task is shown, the one split by the most roles, and the roles are grouped by O*NET-SOC major group: ${andList(groupsSoc.map(([g, xs]) => `${lc(g.replace(/ \(SOC [^)]*\)$/, ""))} (${nStudies(xs)} ${nStudies(xs) === 1 ? "study" : "studies"})`))}.`
      + (multi.length ? ` Of the ${multi.length} outcomes with two or more roles, every role moved in the same direction in <b>${same}</b>.` : ""),
    { key: "subgroups.occupation", data: {
      studies: occStudies, outcomes_shown: papers.length, outcomes_with_two_or_more_roles: multi.length, all_roles_same_direction: same,
      groups: groupsSoc.map(([g, xs]) => ({ soc_group: g, studies: nStudies(xs), roles: xs.map((x) => ({ rid: rid(x.d), study: x.study, measure: x.measure, role: x.role, id: estId(x.d, rid(x.d)), effect_as_reported: x.eff.text, v: round1(x.eff.v) })) })),
    } });
    // one line per study and outcome, a dot per role on it, the dot coloured by the role's O*NET-SOC major group (the user, 25 Nov 2026)
    const socKeys = groupsSoc.map(([g]) => g);
    const PAL = ["var(--c1d)", "var(--c6d)", "var(--c3d)", "var(--c7d)", "var(--c5d)", "var(--c9d)", "var(--c2d)", "var(--c8d)", "var(--c4d)", "var(--grey-deep)"];
    const socColour = (g) => (/^Not /.test(g) ? "var(--grey-deep)" : PAL[socKeys.indexOf(g) % PAL.length]);
    legend(body, socKeys.map((g) => ({ label: `${g} (${nStudies(groupsSoc.find(([k]) => k === g)[1])})`, colour: socColour(g), round: true })));
    const lines = papers.map(([k, xs]) => ({ k, study: xs[0].study, measure: xs[0].measure, roles: [...xs].sort((a, b) => a.norm - b.norm) }))
      .sort((a, b) => b.roles.length - a.roles.length || a.study.localeCompare(b.study));
    const W = Math.min(960, widthOf(body)), left = Math.min(280, Math.max(140, W * 0.3)), right = 24, top = 18, bottom = 34, rowH = 46;
    const H = top + bottom + lines.length * rowH;
    const svg = svgIn(body, W, H, "Effects by occupation or role");
    const x = d3.scaleLinear().domain([-1.08, 1.08]).range([left, W - right]);
    const ticks = [-1, -0.5, 0, 0.5, 1];
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom).style("pointer-events", "none");
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
      .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => (t === 0 ? "0" : t > 0 ? `+${t}` : `${t}`)).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text("relative gain within the study (0 = no effect, +1 = its largest gain) →");
    const allItems = [];
    lines.forEach((ln, i) => {
      const y = top + i * rowH + rowH / 2 + 4;
      const lab = svg.append("text").attr("class", "rowlabel").attr("x", 6).attr("y", y - 4);
      lab.append("tspan").attr("x", 6).text(ln.study);
      lab.append("tspan").attr("x", 6).attr("dy", "1.2em").attr("class", "axistitle").text(ln.measure.length > 38 ? ln.measure.slice(0, 36) + "…" : ln.measure);
      svg.append("line").attr("x1", x(ln.roles[0].norm)).attr("x2", x(ln.roles[ln.roles.length - 1].norm)).attr("y1", y).attr("y2", y).attr("stroke", "var(--stroke)").attr("stroke-width", 1.4).attr("stroke-opacity", 0.55);
      ln.roles.forEach((r, j) => allItems.push({ ...r, y, j }));
    });
    const dots = svg.append("g").selectAll("circle").data(allItems).join("circle").attr("class", "mark")
      .attr("cx", (r) => x(r.norm)).attr("cy", (r) => r.y).attr("r", 6).attr("fill", (r) => socColour(r.soc)).attr("stroke", "var(--paper)").attr("stroke-width", 1.5);
    tips.mark(dots, (r) => { const d = describeEstimate(r.d, r.eff.isPct ? "pct" : null, tables); d.note = [`Role: ${r.role} · ${r.soc}`, d.note].filter(Boolean).join("\n"); return d; });
    // the role's name beside its dot, above and below in turn so neighbours do not collide
    svg.append("g").selectAll("text").data(allItems).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
      .attr("x", (r) => x(r.norm)).attr("y", (r) => r.y + (r.j % 2 ? 17 : -10)).style("pointer-events", "none")
      .text((r) => (r.role.length > 18 ? r.role.slice(0, 16) + "…" : r.role));
    countLine(body, `${allItems.length} roles from ${papers.length} outcomes of ${occStudies} studies; the study's other outcomes split by role are on its page.`);
    return;
  }

  // TAB 3: Other subgroup splits (percent scale)
  if (!otherRows.length) { body.innerHTML += `<p class="muted small">No other subgroup estimates on the percent scale under the current filter.</p>`; return; }
  {
    const allCats = d3.groups(otherRows, (d) => subCat(d, subgroups)).map(([k, ds]) => ({ k, s: new Set(ds.map((d) => d.study)).size, n: ds.length, med: median(ds.map((d) => d.pct.v)) })).sort((a, b) => b.s - a.s);
    const cats = allCats.filter((c) => c.k !== "other").slice(0, 3);
    const rid = ridOf(model);
    findings(root, `${otherRows.filter((d) => d.pct.v > 0).length} of the ${otherRows.length} other subgroup estimates favour the AI arm, with a median of <b>${pctText(median(otherRows.map((d) => d.pct.v)))}</b>.`
      + (cats.length ? ` The most common splits are by ${andList(cats.map((c) => `${pretty(c.k).toLowerCase()} (${c.s} ${c.s === 1 ? "study" : "studies"}, median ${pctText(c.med)})`))}.` : "")
      + " A median over subgroups pools different studies and outcomes; read it as a description, not an effect.",
    { key: "subgroups.other", data: {
      estimates: otherRows.length, studies: otherStudies, favour_ai: otherRows.filter((d) => d.pct.v > 0).length, median_pct: round1(median(otherRows.map((d) => d.pct.v))),
      by_split: allCats.map((c) => ({ split: c.k, label: pretty(c.k), studies: c.s, estimates: c.n, median_pct: round1(c.med) })),
      rows: otherRows.map((d) => ({ ...rowOut(d, rid(d)), split: subCat(d, subgroups) })),
    } });
  }
  const subBox = document.createElement("div");
  body.appendChild(subBox);
  drawPanel(subBox, otherRows, "pct", { yKey: (d) => subCat(d, subgroups), yLabel: pretty, colour, tips, tables, title: "", caption: "", axisTitle: "% change vs the reference arm →" });
  legend(body, colour.keys.map((k) => ({ label: k === "other" ? "other" : (state.taskLabel ? state.taskLabel(k) : k), colour: colour.of(k), round: true })));
  countLine(body, `${otherRows.length} estimates across ${otherStudies} studies on the percent scale.`);
}
