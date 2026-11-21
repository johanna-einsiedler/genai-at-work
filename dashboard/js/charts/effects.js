// effects.js — one dot per estimate, by outcome kind: a % panel and a standardised panel.
import { svgIn, widthOf, hash01, legend, block, countLine, pctText, gText, describeEstimate, esc } from "./shared.js";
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

let effectsExpanded = false;

export function drawEffects(roots, model, opts) {
  const { tips, tables, colour, classLabel, state } = opts;
  // main: one per outcome kind × task × arm pair (the headline rule); estimates: every main specification for the full
  // sample; all: those plus the subgroup, supporting and robustness estimates
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  let rows;
  if (state.mode === "all") rows = contrasts;
  else if (state.mode === "estimates") rows = contrasts.filter((d) => d.role === "main" && !d.subgroupRow);
  else { const h = new Set(pickHeadlines(contrasts.filter((d) => (d.pct || d.g) && (d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow)))).map((d) => d.i)); rows = contrasts.filter((d) => h.has(d.i)); }
  const what = state.mode === "main" ? "headline estimates (one per outcome kind, task and arm pair)" : state.mode === "estimates" ? "estimates (the papers' main specifications)" : "estimates, subgroup, supporting and robustness ones included";
  const pctRows = rows.filter((d) => d.pct), gRows = rows.filter((d) => d.g);
  const rawKey = (d) => d.findingType || d.outcomeClass || "other";
  const OTHER_OUT = "__other_outcomes__";
  for (const [root, panel, rs, title, caption, axisTitle] of [
    [roots.pct, "pct", pctRows, "Change against the reference arm, in percent", "Reported percent changes, mean differences divided by the reference arm's mean, and ratios. The axis is compressed beyond ±20%.", "% change vs the reference arm →"],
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
    const namedKinds = rankedKinds.filter(([k]) => k !== "other");
    const canCollapse = namedKinds.length > 5;
    const top5Set = new Set(namedKinds.slice(0, 5).map(([k]) => k));
    const yKey = (canCollapse && !effectsExpanded)
      ? (d) => { const k = rawKey(d); return top5Set.has(k) ? k : OTHER_OUT; }
      : rawKey;
    const yLabel = (k) => (k === OTHER_OUT || k === "other" ? "Other" : classLabel(k));

    if (panel === "pct" && state.mode === "main" && rs.length <= 160)
      drawForest(root, rs, { yKey, yLabel, colour, tips, tables, title, caption: "One row per main estimate, grouped by the kind of outcome and, within it, by study (the shaded bands; the study's name on hover); the line is the confidence interval where the paper reports one. " + caption, axisTitle });
    else drawPanel(root, rs, panel, { yKey, yLabel, colour, tips, tables, title, caption, axisTitle });
    if (canCollapse) {
      const ctl = document.createElement("div"); ctl.className = "controls"; ctl.style.marginTop = "10px"; ctl.style.marginBottom = "4px";
      const btn = document.createElement("button"); btn.className = "seg"; btn.type = "button";
      btn.textContent = effectsExpanded ? "Show fewer outcomes" : "Show more outcomes";
      btn.addEventListener("click", () => { effectsExpanded = !effectsExpanded; drawEffects(roots, model, opts); });
      ctl.appendChild(btn);
      root.appendChild(ctl);
    }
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

let subTab = "skill"; // "skill" | "occupation" | "other"
let subFilter = "all"; // "all" | "paired" | "interaction"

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
    ? "Merges studies reporting separate novice/expert subgroups and studies reporting skill/experience interactions, oriented to one convention: positive (right, blue) = equalizing (novices / lower-skilled gained more); negative (left, pink) = experts / higher-skilled gained more; lilac = no clear difference (p ≥ 0.05 or tied). High-minus-low interactions are multiplied by −1 so all signs align."
    : subTab === "occupation"
      ? "Effects by participant occupation or job role within each study (who did the task, not the task category). Values are scaled within each study so roles can be compared side by side; exact reported values are shown on the right."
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

  // TAB 1: Unified Skill & experience (paired subgroups + interactions on one convention)
  if (subTab === "skill") {
    const nPaired = new Set(unified.filter((u) => u.source === "paired").map((u) => u.study)).size;
    const nInter = new Set(unified.filter((u) => u.source === "interaction").map((u) => u.study)).size;
    const flt = document.createElement("div"); flt.className = "controls";
    flt.innerHTML =
      `<button class="seg${subFilter === "all" ? " on" : ""}" type="button" data-f="all">All combined (${skillStudies} studies)</button>`
      + `<button class="seg${subFilter === "paired" ? " on" : ""}" type="button" data-f="paired">Paired subgroups (${nPaired} studies)</button>`
      + `<button class="seg${subFilter === "interaction" ? " on" : ""}" type="button" data-f="interaction">Interactions / slopes (${nInter} studies)</button>`;
    flt.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { subFilter = b.dataset.f; drawSubgroups(root, model, opts); }));
    body.appendChild(flt);

    const items = subFilter === "all" ? unified : unified.filter((u) => u.source === subFilter);
    if (!items.length) { body.innerHTML += `<p class="muted small">No skill or experience comparisons under this filter.</p>`; return; }

    const nEq = items.filter((u) => u.dir === "equalizing").length;
    const nNull = items.filter((u) => u.dir === "null").length;
    const nExp = items.filter((u) => u.dir === "experts").length;
    const nStu = new Set(items.map((u) => u.study)).size;
    const summary = document.createElement("p");
    summary.className = "count";
    summary.style.margin = "0 0 10px";
    summary.innerHTML = `Across <strong>${items.length} comparisons (${nStu} studies)</strong>: <strong>${nEq} (${Math.round(100 * nEq / items.length)}%) equalizing</strong> (novices gained more) · <strong>${nNull}</strong> no clear difference · <strong>${nExp} (${Math.round(100 * nExp / items.length)}%)</strong> experts gained more.`;
    body.appendChild(summary);

    // Compact summary stacked bar
    const W = Math.min(960, widthOf(body));
    const barSvg = svgIn(body, W, 38, "Share of equalizing vs expert-favouring findings");
    const bx = d3.scaleLinear().domain([0, items.length]).range([0, W]);
    let cur = 0;
    for (const [cnt, col, lab] of [
      [nEq, "var(--better)", `Equalizing (${nEq})`],
      [nNull, "var(--null)", `No clear diff (${nNull})`],
      [nExp, "var(--worse)", `Experts + (${nExp})`],
    ]) {
      if (!cnt) continue;
      barSvg.append("rect").attr("x", bx(cur)).attr("width", Math.max(2, bx(cnt) - 1)).attr("y", 4).attr("height", 24).attr("rx", 3)
        .attr("fill", col).attr("stroke", "var(--stroke)").attr("stroke-width", 0.6);
      if (bx(cnt) > 85) {
        barSvg.append("text").attr("class", "label").attr("x", bx(cur + cnt / 2)).attr("y", 20).attr("text-anchor", "middle").style("font-size", "11.5px").text(lab);
      }
      cur += cnt;
    }

    // Study-by-study grouped diverging chart (study name once at the top of its block, outcomes indented below)
    const studyGroups = d3.groups(items, (u) => u.study).map(([study, us]) => {
      const score = d3.mean(us, (u) => (u.dir === "equalizing" ? 1 : u.dir === "experts" ? -1 : 0));
      return { study, us, score };
    }).sort((a, b) => (b.score - a.score) || (b.us.length - a.us.length) || a.study.localeCompare(b.study));

    const left = Math.min(310, Math.max(170, W * 0.34)), right = Math.min(200, Math.max(120, W * 0.22)), top = 22, bottom = 20, headH = 24, rowH = 26;
    const H = top + bottom + studyGroups.length * headH + items.length * rowH;
    const svg = svgIn(body, W, H, "Unified skill and experience comparison");
    const x = d3.scaleLinear().domain([-1.05, 1.05]).range([left, W - right]);
    svg.append("text").attr("class", "axistitle").attr("x", x(-0.55)).attr("y", 12).attr("text-anchor", "middle").text("← Experts gained more");
    svg.append("text").attr("class", "axistitle").attr("x", x(0.55)).attr("y", 12).attr("text-anchor", "middle").text("Novices gained more (equalizing) →");

    let yy = top;
    const laid = [], heads = [], bands = [];
    studyGroups.forEach((sg, idx) => {
      const y0 = yy;
      heads.push({ study: sg.study, y: yy + headH - 7, n: sg.us.length });
      yy += headH;
      for (const u of sg.us) {
        laid.push({ ...u, y: yy + rowH / 2 });
        yy += rowH;
      }
      bands.push({ y0, y1: yy, alt: idx % 2 === 1 });
    });

    svg.append("g").selectAll("rect.band").data(bands.filter((b) => b.alt)).join("rect")
      .attr("x", 0).attr("width", W).attr("y", (b) => b.y0).attr("height", (b) => b.y1 - b.y0).attr("fill", "var(--surface-2)");
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").selectAll("line.sep").data(bands.slice(1)).join("line").attr("class", "grid")
      .attr("x1", 0).attr("x2", W).attr("y1", (b) => b.y0).attr("y2", (b) => b.y0);

    // Study headers (shown once per study)
    svg.append("g").selectAll("text.head").data(heads).join("text").attr("class", "label")
      .attr("x", 6).attr("y", (h) => h.y).style("font-weight", "600").text((h) => h.study);

    // Indented outcome labels under each study
    svg.append("g").selectAll("text.rowlabel").data(laid).join("text").attr("class", "rowlabel")
      .attr("x", 16).attr("y", (u) => u.y + 4)
      .each(function (u) {
        const el = d3.select(this);
        let base = u.measure || u.taskName || "";
        const tag = ` · ${u.source}`;
        const t1 = el.append("tspan").text(base);
        el.append("tspan").attr("class", "axistitle").text(tag);
        while (this.getComputedTextLength() > left - 22 && base.length > 6) {
          base = base.slice(0, -4);
          t1.text(base + "…");
        }
      });

    const fillOf = (u) => (u.dir === "equalizing" ? "var(--better)" : u.dir === "experts" ? "var(--worse)" : "var(--null)");
    const bars = svg.append("g").selectAll("rect.bar").data(laid).join("rect")
      .attr("class", "mark")
      .attr("x", (u) => (u.dir === "null" ? x(0) - 6 : Math.min(x(0), x(u.normGap))))
      .attr("width", (u) => (u.dir === "null" ? 12 : Math.max(8, Math.abs(x(u.normGap) - x(0)))))
      .attr("y", (u) => u.y - 7).attr("height", 14).attr("rx", 3)
      .attr("fill", fillOf);
    tips.mark(bars, (u) => {
      const desc = describeEstimate(u.d, u.isPct ? "pct" : null, tables, {
        extraNote: `Split (${u.source}): ${u.note} · ${u.detail}${u.flipped ? " (oriented: + = equalizing)" : ""}`,
      });
      desc.values = [
        { label: "verdict", text: u.dir === "equalizing" ? "Equalizing (novices +)" : u.dir === "experts" ? "Experts +" : "No clear diff" },
        { label: "reported", text: u.detail },
      ];
      return desc;
    });

    // Right readout (single compact line per outcome)
    svg.append("g").selectAll("text.readout").data(laid).join("text").attr("class", "axistitle")
      .attr("x", W - right + 8).attr("y", (u) => u.y + 4)
      .each(function (u) {
        const el = d3.select(this);
        let txt = `${u.dir === "equalizing" ? "Equalizing" : u.dir === "experts" ? "Experts +" : "No diff"} · ${u.detail}`;
        el.text(txt);
        while (this.getComputedTextLength() > right - 12 && txt.length > 10) {
          txt = txt.slice(0, -4);
          el.text(txt + "…");
        }
      });

    legend(body, [
      { label: "Equalizing (novices / lower-skilled gained more)", colour: "var(--better)" },
      { label: "No clear difference (p ≥ 0.05 or tied)", colour: "var(--null)" },
      { label: "Experts / higher-skilled gained more", colour: "var(--worse)" },
    ]);
    countLine(body, `${items.length} skill/experience comparisons across ${nStu} studies (${nPaired} paired subgroup studies + ${nInter} interaction/slope studies).`);
    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>The ${items.length} comparisons as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Outcome</th><th>Type</th><th>Subgroup / interaction</th><th>Reported</th><th>Convention</th><th>Verdict</th></tr></thead><tbody>`
      + items.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure)}</td><td>${u.source}</td><td>${esc(u.note)}</td><td class="n">${esc(u.detail)}</td><td>${u.flipped ? "×−1 (High−Low)" : "as reported"}</td><td>${u.dir === "equalizing" ? "Equalizing (novices +)" : u.dir === "experts" ? "Experts +" : "No clear diff"}</td></tr>`).join("") + "</tbody></table></div>";
    body.appendChild(det);
    return;
  }

  // TAB 2: Occupation / role grouped by study
  if (subTab === "occupation") {
    if (!occRows.length) { body.innerHTML += `<p class="muted small">No occupation/role subgroup estimates under the current filter.</p>`; return; }
    // Group by study × measure × arm, keep one row per occupation role
    const studyBlocks = d3.groups(occRows, (d) => `${d.study} · ${d.measure}`).map(([k, rs]) => {
      const byRole = d3.rollups(rs, (v) => ({ d: v[0], eff: signedNative(v[0]) }), (d) => d.subgroup.trim())
        .filter(([, o]) => o.eff !== null);
      const maxAbs = d3.max(byRole, ([, o]) => Math.abs(o.eff.v)) || 1;
      return { key: k, study: rs[0].study, measure: rs[0].measure, roles: byRole.map(([role, o]) => ({ role, d: o.d, eff: o.eff, norm: o.eff.v / maxAbs })).sort((a, b) => b.eff.v - a.eff.v) };
    }).filter((b) => b.roles.length >= 1).sort((a, b) => b.roles.length - a.roles.length || a.study.localeCompare(b.study));

    const totalRows = d3.sum(studyBlocks, (b) => b.roles.length);
    const W = Math.min(960, widthOf(body)), left = Math.min(280, Math.max(150, W * 0.32)), right = 130, top = 10, bottom = 34, rowH = 24, gap = 26;
    const H = top + bottom + totalRows * rowH + studyBlocks.length * gap;
    const svg = svgIn(body, W, H, "Effects by occupation or role");
    const x = d3.scaleLinear().domain([-1.08, 1.08]).range([left, W - right]);
    const ticks = [-1, -0.5, 0, 0.5, 1];
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
      .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => (t === 0 ? "0" : t > 0 ? `+${t}` : `${t}`)).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end")
      .text("relative gain within study (0 = no effect, +1 = largest gain) →");

    let yy = top;
    const allItems = [];
    for (const blk of studyBlocks) {
      svg.append("text").attr("class", "label").attr("x", 6).attr("y", yy + gap - 8).style("font-weight", "600")
        .text(`${blk.study} — ${blk.measure}`.slice(0, 76));
      yy += gap;
      for (const r of blk.roles) {
        allItems.push({ ...r, y: yy + rowH / 2 });
        yy += rowH;
      }
    }
    svg.append("g").selectAll("text").data(allItems).join("text").attr("class", "rowlabel")
      .attr("x", 14).attr("y", (r) => r.y + 4).text((r) => r.role)
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 22 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    svg.append("g").selectAll("rect").data(allItems).join("rect")
      .attr("x", (r) => Math.min(x(0), x(r.norm)))
      .attr("width", (r) => Math.max(2, Math.abs(x(r.norm) - x(0))))
      .attr("y", (r) => r.y - 6).attr("height", 12).attr("rx", 2)
      .attr("fill", (r) => (r.norm >= 0 ? "var(--blue)" : "var(--pink)"))
      .attr("stroke", "var(--stroke)").attr("stroke-width", 0.5);
    const dots = svg.append("g").selectAll("circle").data(allItems).join("circle")
      .attr("class", "mark").attr("cx", (r) => x(r.norm)).attr("cy", (r) => r.y).attr("r", 4.5)
      .attr("fill", (r) => (r.norm >= 0 ? "var(--c1d)" : "var(--c5d)"));
    tips.mark(dots, (r) => describeEstimate(r.d, r.eff.isPct ? "pct" : null, tables));
    svg.append("g").selectAll("text").data(allItems).join("text").attr("class", "axistitle")
      .attr("x", W - right + 8).attr("y", (r) => r.y + 4).text((r) => r.eff.text);

    countLine(body, `${allItems.length} occupation/role estimates across ${occStudies} studies.`);
    return;
  }

  // TAB 3: Other subgroup splits (percent scale)
  if (!otherRows.length) { body.innerHTML += `<p class="muted small">No other subgroup estimates on the percent scale under the current filter.</p>`; return; }
  const subBox = document.createElement("div");
  body.appendChild(subBox);
  drawPanel(subBox, otherRows, "pct", { yKey: (d) => subCat(d, subgroups), yLabel: pretty, colour, tips, tables, title: "", caption: "", axisTitle: "% change vs the reference arm →" });
  legend(body, colour.keys.map((k) => ({ label: k === "other" ? "other" : (state.taskLabel ? state.taskLabel(k) : k), colour: colour.of(k), round: true })));
  countLine(body, `${otherRows.length} estimates across ${otherStudies} studies on the percent scale.`);
}

// how unequal the gains are across a paper's subgroups: per paper × outcome × arm × horizon × kind of
// split with two or more levels on the percent scale, a Gini coefficient over the levels' gains
// (equal weights; 0 = every level gains the same, 1 = one level takes all; undefined when some lose)
export function drawGini(root, model, { tips, tables, subgroups }) {
  root.innerHTML = "";
  const rows = model.rows.filter((d) => d.role !== "reference" && d.subgroupRow && d.pct && subKind(d, subgroups) !== "contrast");
  const groups = d3.groups(rows, (d) => `${d.rec.id}|${d.measure}|${d.horizon}|${d.row.get("arm")}|${subCat(d, subgroups)}`).filter((g) => new Set(g[1].map((d) => d.subgroup)).size >= 2);
  const wrapDet = document.createElement("details"); wrapDet.className = "table";
  wrapDet.innerHTML = `<summary>Advanced: How unequal the gains are across subgroups (Gini coefficient, ${groups.length} splits)</summary>`;
  const inner = document.createElement("div"); inner.style.marginTop = "12px";
  wrapDet.appendChild(inner);
  root.appendChild(wrapDet);
  const body = block(inner, "How unequal the gains are across subgroups", "One row per paper, outcome and kind of split with two or more subgroup levels on the percent scale, grouped by the kind of split and banded by study (the study on hover). The Gini coefficient over the levels' gains weights every level equally: 0 means every subgroup gains the same, 1 means one subgroup takes all. Rows where some subgroups lose have no Gini and show the gap between the largest and the smallest gain instead.");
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
    const W = Math.min(980, widthOf(root) - 48), left = Math.min(330, Math.max(170, W * 0.38)), right = 16, top = 8, bottom = 34, rowH = 22, gap = 26;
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
