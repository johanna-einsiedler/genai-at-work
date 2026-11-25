// radial.js — performance effects by task type: all studies by direction (improved / null / worse),
// or filtered to percent-change studies as a horizontal bar + dot plot (default) or concentric plot.
import { svgIn, widthOf, hash01, block, legend, countLine, pctText, describeEstimate, describeCount, summarizeList, esc, findings, median, lc, ridOf, estId, round1, rowOut } from "./shared.js";
import { pickHeadlines } from "../derive.js";

const d3 = window.d3;
const RINGS = [-20, 0, 20, 50, 100];
let outcomesExpanded = false;
let tasksExpanded = false;
let scaleMode = "all"; // "all" (direction across all studies) | "pct" (percent-change studies only)
let chartView = "bar"; // "bar" (default) | "radial" — applies when scaleMode === "pct"
let countMode = "estimates"; // "estimates" | "studies": one unit per study × task type, by the direction of all its estimates (the user, 25 Nov 2026)

// the study × task-type units of the "count studies once" view: a unit is improved when every tested estimate is significantly
// better, worse when every one is significantly worse, null when none is significant, mixed otherwise, notest when none has a test
function studyUnits(rs) {
  const by = new Map();
  for (const d of rs) { const k = `${d.study}|${d.taskLabel || "other"}`; if (!by.has(k)) by.set(k, []); by.get(k).push(d); }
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

function classifyDirection(d) {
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
  const { head, rows: rows0 } = rowsForKind(kind, scaleMode);
  const byStudy = isAll && countMode === "studies";
  const rows = byStudy ? studyUnits(rows0) : rows0;             // one unit per study × task type when counting studies once
  const allScaleStudies = new Set(rowsForKind(kind, "all").rows.map((d) => d.study)).size;
  const pctScaleStudies = new Set(rowsForKind(kind, "pct").rows.map((d) => d.study)).size;

  const isBar = chartView === "bar";
  const caption = isAll
    ? `All ${kindLabel.toLowerCase()} estimates (including Likert/rating scales and regression coefficients), classified by direction and statistical significance at p < 0.05. Switch to “Percent change (%)” to filter to studies on a ratio/percent scale.`
    : (isBar
      ? (isTime
        ? "Main time estimates on a percent/ratio scale, as the share of time saved against the reference arm (right of 0% = more time saved; left of 0% = the AI arm took longer). The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are other time outcomes."
        : `${kindLabel} estimates on a percent/ratio scale, as the percent change against the reference arm in the better direction (right of 0% = the AI arm did better; left of 0% = it did worse). The bar is the task type's median over its headline estimates; large dots are headline estimates, small dots are other estimates of this kind.`)
      : (isTime
        ? "Main time estimates on a percent/ratio scale, as the share of time saved against the reference arm (outer = more time saved; inside the dashed ring the AI arm took longer). The wedge is the sector's median over its headline estimates; large dots are headline estimates, small dots are other time outcomes."
        : `${kindLabel} estimates on a percent/ratio scale, as the percent change against the reference arm in the better direction (outer = the AI arm did better; inside the dashed ring it did worse). The wedge is the sector's median over its headline estimates; large dots are headline estimates, small dots are other estimates of this kind.`));

  const body = block(root, `${kindLabel}, by task type`, caption);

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

  // Scale filter (All studies vs Percent-change studies) + chart view toggle when in % mode
  const viewCtl = document.createElement("div"); viewCtl.className = "controls";
  viewCtl.innerHTML =
    `<button class="seg${isAll ? " on" : ""}" type="button" data-scale="all">All studies (${allScaleStudies})</button>`
    + `<button class="seg${!isAll ? " on" : ""}" type="button" data-scale="pct">Percent-change studies only (${pctScaleStudies})</button>`
    + (!isAll
      ? `<span style="width:12px"></span><button class="seg${isBar ? " on" : ""}" type="button" data-view="bar">Bar chart</button><button class="seg${!isBar ? " on" : ""}" type="button" data-view="radial">Concentric plot</button>`
      : `<span style="width:12px"></span><button class="seg${!byStudy ? " on" : ""}" type="button" data-count="estimates">Count estimates</button><button class="seg${byStudy ? " on" : ""}" type="button" data-count="studies">Count each study once</button>`);
  viewCtl.querySelectorAll("button[data-scale]").forEach((b) => b.addEventListener("click", () => { scaleMode = b.dataset.scale; drawRadial(root, model, opts); }));
  viewCtl.querySelectorAll("button[data-view]").forEach((b) => b.addEventListener("click", () => { chartView = b.dataset.view; drawRadial(root, model, opts); }));
  viewCtl.querySelectorAll("button[data-count]").forEach((b) => b.addEventListener("click", () => { countMode = b.dataset.count; drawRadial(root, model, opts); }));
  if (byStudy) { const note = document.createElement("p"); note.className = "muted small"; note.textContent = "Each study counts once per task type: improved when every tested estimate is significantly better, worse when every one is significantly worse, no clear effect when none is significant, mixed when they point both ways; a study without any test counts as no test. A study with many estimates no longer outweighs one with few."; body.appendChild(note); }
  body.appendChild(viewCtl);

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
      const n = (k, rs = rows) => rs.filter((d) => classifyDirection(d) === k).length;
      const share = named.filter(([, rs]) => rs.length >= 3).map(([k, rs]) => ({ k, m: rs.length, i: n("improved", rs) })).sort((a, b) => b.i / b.m - a.i / a.m || b.m - a.m);
      let html = byStudy
        ? `Counting each study once per task type, of the <b>${rows.length} study × task-type units</b> of ${what} from ${new Set(rows.map((d) => d.study)).size} studies, <b>${n("improved")}</b> have every tested estimate significantly better (p < 0.05), ${n("null")} none significant, ${n("mixed")} point both ways, ${n("worse")} have every one significantly worse, and ${n("notest")} report no test.`
        : `Of the <b>${rows.length} ${which}estimates</b> of ${what} from ${new Set(rows.map((d) => d.study)).size} studies, <b>${n("improved")}</b> show the AI arm significantly better (p < 0.05), ${n("null")} show no clear difference, ${n("worse")} show it significantly worse, and ${n("notest")} report no test.`;
      const a = share[0], b = share[share.length - 1];
      if (share.length >= 2 && a.i / a.m !== b.i / b.m) html += ` Among task types with three or more estimates, the share significantly better is highest for ${lc(taskName(a.k))} (${a.i} of ${a.m}) and lowest for ${lc(taskName(b.k))} (${b.i} of ${b.m}).`;
      findings(root, html, { key: regKey, data: {
        kind, label: kindLabel, scale: "all estimates, by direction and significance", mode: state.mode, estimates: rows.length, studies: new Set(rows.map((d) => d.study)).size,
        significantly_better: n("improved"), no_clear_difference: n("null"), significantly_worse: n("worse"), no_test: n("notest"),
        by_task_type: named.map(([k, rs]) => ({ task_type: k, label: taskName(k), estimates: rs.length, significantly_better: n("improved", rs), no_clear_difference: n("null", rs), significantly_worse: n("worse", rs), no_test: n("notest", rs) })),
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
    // Legend at top so colours are clear before reading the bars
    legend(body, TIERS.map((t) => ({ label: t.label, colour: t.colour })));
    const W = Math.min(920, widthOf(body)), left = Math.min(250, Math.max(140, W * 0.3)), right = 54, top = 12, bottom = 34, rowH = 40;
    const H = top + bottom + sectors.length * rowH;
    const svg = svgIn(body, W, H, `${kindLabel} direction by task type`);
    const maxN = d3.max(sectors, ([, rs]) => rs.length) || 1;
    const x = d3.scaleLinear().domain([0, maxN]).nice().range([left, W - right]);
    const ticks = x.ticks(Math.min(6, maxN));
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat(d3.format("d")).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text(byStudy ? "studies →" : "estimates →");
    svg.append("g").selectAll("line").data(sectors.slice(1)).join("line").attr("class", "grid")
      .attr("x1", 0).attr("x2", W - right).attr("y1", (s, i) => top + (i + 1) * rowH).attr("y2", (s, i) => top + (i + 1) * rowH);

    // row labels (clicking "Other" expands)
    svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "rowlabel")
      .attr("x", 6).attr("y", (s, i) => top + i * rowH + 16)
      .style("cursor", (s) => (s[0] === OTHER_TASK ? "pointer" : null))
      .on("click", (ev, s) => { if (s[0] === OTHER_TASK) { tasksExpanded = true; drawRadial(root, model, opts); } })
      .each(function (s) {
        const el = d3.select(this), ns = new Set(s[1].map((d) => d.study)).size, ne = s[1].length;
        let base = taskName(s[0]);
        const titleSpan = el.append("tspan").attr("x", 6).text(base);
        while (titleSpan.node().getComputedTextLength() > left - 14 && base.length > 6) {
          base = base.slice(0, -4);
          titleSpan.text(base + "…");
        }
        el.append("tspan").attr("x", 6).attr("dy", "1.25em").attr("class", "axistitle")
          .text(left < 190 ? `${ns} st. · ${ne} est.` : `${ns} stud${ns === 1 ? "y" : "ies"} · ${ne} estimate${ne === 1 ? "" : "s"}`);   // short on a phone
      });

    // stacked segments per task type
    const segs = [];
    sectors.forEach(([task, rs], i) => {
      let cur = 0;
      for (const tier of TIERS) {
        const items = rs.filter((d) => classifyDirection(d) === tier.key);
        if (!items.length) continue;
        segs.push({ task, tier, items, i, x0: cur, x1: cur + items.length, total: rs.length });
        cur += items.length;
      }
    });
    const rects = svg.append("g").selectAll("rect").data(segs).join("rect")
      .attr("class", "mark")
      .attr("x", (s) => x(s.x0))
      .attr("width", (s) => Math.max(1, x(s.x1) - x(s.x0)))
      .attr("y", (s) => top + s.i * rowH + 9)
      .attr("height", rowH - 18)
      .attr("rx", 2)
      .attr("fill", (s) => s.tier.colour);
    tips.mark(rects, (s) => {
      const papers = [...new Set(s.items.map((d) => d.study))];
      const pct = Math.round((100 * s.items.length) / s.total);
      const pctItems = s.items.filter((d) => d.pct);
      const pctStudies = new Set(pctItems.map((d) => d.study)).size;
      const otherStudies = Math.max(0, papers.length - pctStudies);
      const tasksIncluded = summarizeList(s.items.map((d) => d.taskName), 6);
      const hows = summarizeList(s.items.map((d) => d.howMeasured), 5);
      const parts = [];
      if (tasksIncluded) parts.push(`Tasks included: ${tasksIncluded}`);
      if (pctItems.length) {
        const lo = d3.min(pctItems, (d) => d.pct.v), hi = d3.max(pctItems, (d) => d.pct.v);
        parts.push(`Range on % scale (${pctStudies} ${pctStudies === 1 ? "study" : "studies"}): ${pctText(lo)} to ${pctText(hi)}`);
      }
      if (otherStudies > 0) parts.push(`Scale mix: ${pctStudies} on %/ratio scale · ${otherStudies} on Likert/rating or other scales`);
      if (hows) parts.push(`How measured: ${hows}`);
      parts.push(`Studies: ${summarizeList(papers, 6)}`);
      const d = describeCount(
        `${taskName(s.task)} · ${s.tier.label}`,
        "estimates",
        `${s.items.length} (${pct}%)`,
        papers,
        s.items.slice(0, 3).map((it) => ({ unit: "results", row: it.i })),
        [{ column: "measure", label: "Outcome", value: null }]
      );
      d.values = [{ label: "estimates", value: `${s.items.length} (${pct}%)` }, { label: "studies", value: papers.length }];
      d.note = parts.join("\n");
      return d;
    });
    // percentage improved label at right end of each bar
    svg.append("g").selectAll("text").data(sectors).join("text").attr("class", "axistitle")
      .attr("x", (s) => x(s[1].length) + 6).attr("y", (s, i) => top + i * rowH + rowH / 2 + 4)
      .text((s) => {
        const imp = s[1].filter((d) => classifyDirection(d) === "improved").length;
        return `${Math.round((100 * imp) / s[1].length)}% +`;
      });

    addTasksToggle();
    countLine(body, `${rows.length} ${kindLabel.toLowerCase()} ${byStudy ? "study × task-type units" : "estimates"} from ${new Set(rows.map((d) => d.study)).size} studies (${pctScaleStudies} of ${allScaleStudies} studies also have a % / ratio-scale effect).`);
    const tierLabel = Object.fromEntries(TIERS.map((t) => [t.key, t.label]));
    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>The ${rows.length} ${byStudy ? "study × task-type units" : "estimates"} as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task</th><th>Task type</th><th>Outcome</th><th>Direction</th><th>As reported</th><th>p</th><th>Headline</th></tr></thead><tbody>`
      + rows.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(d.taskName)}</td><td>${esc(labelOf(tables.entries, "task_label", d.taskLabel || "other"))}</td><td>${esc(d.measure)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}</td><td>${esc(tierLabel[classifyDirection(d)] || "")}</td><td class="n">${esc(d.effReported)} ${esc(d.effUnits)}</td><td class="n">${esc(d.p)}</td><td>${head.has(d.i) ? "yes" : ""}</td></tr>`).join("") + "</tbody></table></div>";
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
