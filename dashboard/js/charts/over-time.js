// over-time.js — the effects against time (the user, 25 Nov 2026): per kind of performance outcome (time saved, output quality)
// time runs along the axis; above, the cumulative count of estimates by direction (better, no clear effect, worse), one line per
// direction in the colours of the direction figure; below, the density of those estimates over time. Dates by when the paper
// appeared or, switched, when the study started. The same mode, the same comparison of two groups (the second group dashed) and
// the same "each study once" as the direction figure; estimates without a test are left out.
import { svgIn, widthOf, legend, countLine, findings, andList, lc, describeEstimate, esc, about } from "./shared.js";
import { classifyDirection, studyUnits, directionRows, DIR } from "./radial.js";

const d3 = window.d3;
let basis = "published";          // "published" | "ran"
let taskFilter = "";              // a task type, or "" for all (the user, 25 Nov 2026)
let countOT = "studies";          // this figure's own count: each study once, or each estimate
const KINDS = ["productivity_time", "productivity_quality"];
const DIRS = ["improved", "null", "worse"];
const MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

// "2025-03-14" → that day; "2025-03" → the 15th; "2025" → 1 July (year only)
function when(s) {
  const m = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?/.exec(String(s || ""));
  if (!m) return null;
  const y = +m[1], mo = m[2] ? +m[2] - 1 : 6, d = m[3] ? +m[3] : m[2] ? 15 : 1;
  return { t: new Date(Date.UTC(y, mo, d)), exact: !!m[2], year: y };
}
const monthText = (t) => `${MONTHS[t.getUTCMonth()]} ${t.getUTCFullYear()}`;

export function drawOverTime(root, model, opts) {
  const { tips, tables, classLabel, split, state } = opts;
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = `${countOT === "studies" ? "Studies" : "Estimates"} by direction of the effect, as they appeared`; root.appendChild(h);
  about(root, `Above, how many ${countOT === "studies" ? "studies (each counted once)" : "estimates"} of time saved and output quality had appeared by each date, by direction; below, how densely they arrived. Those without a test are left out.`);
  const paperOf = new Map(model.papers.map((p) => [p.title, p]));
  const dateOf = (d) => { const p = paperOf.get(d.title); return p ? when(basis === "ran" ? p.ran : (p.date || p.year)) : null; };
  const kindOf = (d) => d.findingType || "other";
  const byStudy = countOT === "studies";
  const dirs = DIRS;      // at study level no clear and mixed are one category (the user, 25 Nov 2026)
  const every = directionRows(model, KINDS, state.mode);
  const types = [...d3.rollup(every, (v) => new Set(v.map((d) => d.study)).size, (d) => d.taskLabel || "other")].filter(([k, ns]) => k !== "other" && ns >= 3).sort((a, b) => b[1] - a[1]);   // task types with three studies or more (the user, 26 Nov 2026)
  if (taskFilter && !types.some(([k]) => k === taskFilter)) taskFilter = "";
  const all = taskFilter ? every.filter((d) => (d.taskLabel || "other") === taskFilter) : every;
  const nRan = new Set(all.filter((d) => { const p = paperOf.get(d.title); return p && p.ran; }).map((d) => d.title)).size;
  const nAll = new Set(all.map((d) => d.title)).size;

  const ctl = document.createElement("div"); ctl.className = "ctlrow";
  ctl.innerHTML = `<span class="ctllab">Date</span><div class="controls"><button class="seg${basis === "published" ? " on" : ""}" type="button" data-b="published">When the paper appeared</button>`
    + `<button class="seg${basis === "ran" ? " on" : ""}" type="button" data-b="ran">When the study started (${nRan} of ${nAll} studies)</button></div>`;
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { basis = b.dataset.b; drawOverTime(root, model, opts); }));
  root.appendChild(ctl);
  const countRow = document.createElement("div"); countRow.className = "ctlrow";
  countRow.innerHTML = `<span class="ctllab">Count</span><div class="controls"><button class="seg${countOT === "studies" ? " on" : ""}" type="button" data-c="studies">Each study once</button><button class="seg${countOT !== "studies" ? " on" : ""}" type="button" data-c="estimates">Each estimate</button></div>`;
  countRow.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { countOT = b.dataset.c; drawOverTime(root, model, opts); }));
  root.appendChild(countRow);
  const taskRow = document.createElement("div"); taskRow.className = "ctlrow";
  taskRow.innerHTML = `<span class="ctllab">Task type</span><select class="seg" aria-label="task type"><option value="">all task types</option>`
    + types.map(([k, ns]) => `<option value="${esc(k)}"${k === taskFilter ? " selected" : ""}>${esc(opts.labelOf ? opts.labelOf(tables.entries, "task_label", k) : k)} (${ns} ${ns === 1 ? "study" : "studies"})</option>`).join("") + `</select>`;
  taskRow.querySelector("select").addEventListener("change", (e) => { taskFilter = e.target.value; drawOverTime(root, model, opts); });
  root.appendChild(taskRow);
  const groups = split ? ["a", "b"] : [null];
  legend(root, dirs.flatMap((k) => groups.map((g) => ({ label: g ? `${DIR[k].short} · ${split[g].label}${g === "b" ? " (dashed)" : ""}` : (byStudy && DIR[k].study ? DIR[k].study : DIR[k].label), colour: g ? DIR[k][g] : DIR[k].one }))));

  const unit = byStudy ? "studies" : "estimates";
  const panels = [];
  let untested = 0, undated = 0;
  for (const k of KINDS) {
    let rs = all.filter((d) => kindOf(d) === k && (!split || split.of(d)));
    if (byStudy) rs = studyUnits(rs, (d) => `${d.study}${split ? `|${split.of(d)}` : ""}`);
    const dated = rs.filter((d) => dateOf(d)); undated += rs.length - dated.length;
    const tested = dated.filter((d) => dirs.includes(classifyDirection(d)));
    untested += dated.length - tested.length;
    if (tested.length) panels.push({ k, pts: tested.map((d) => ({ d, w: dateOf(d), dir: classifyDirection(d), g: split ? split.of(d) : null })).sort((a, b) => a.w.t - b.w.t) });
  }
  if (!panels.length) { const p = document.createElement("p"); p.className = "muted small"; p.textContent = "No dated estimates with a test under the current settings."; root.appendChild(p); return; }

  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const W = widthOf(body), cols = W >= 900 ? panels.length : 1, gap = 24;
  const PW = Math.floor((W - gap * (cols - 1)) / cols), TOP = 210, BOT = 92, m = { l: 40, r: 54, t: 24, b: 24 };
  const grid = document.createElement("div"); grid.style.cssText = `display:grid;grid-template-columns:repeat(${cols},minmax(0,1fr));gap:${gap}px`;
  body.appendChild(grid);
  const allPts = panels.flatMap((p) => p.pts);
  const t0 = d3.utcMonth.floor(d3.min(allPts, (p) => p.w.t)), t1 = d3.utcMonth.ceil(d3.max(allPts, (p) => p.w.t));
  const lines = [], reg = [];
  for (const { k, pts } of panels) {
    const cell = document.createElement("div"); grid.appendChild(cell);
    const H = TOP + BOT + m.t + m.b + 18;
    const svg = svgIn(cell, PW, H, `${classLabel(k)} over time`);
    const x = d3.scaleUtc().domain([t0, t1]).range([m.l, PW - m.r]);
    svg.append("text").attr("class", "label").attr("x", m.l).attr("y", 14).style("font-weight", "600")
      .text(byStudy ? `${classLabel(k)} · ${pts.length} studies` : `${classLabel(k)} · ${new Set(pts.map((p) => p.d.study)).size} studies, ${pts.length} estimates`);
    // the cumulative counts, one step line per direction (and group)
    const series = dirs.flatMap((dir) => groups.map((g) => ({ dir, g, pts: pts.filter((p) => p.dir === dir && (!g || p.g === g)) }))).filter((s) => s.pts.length);
    const yTop = d3.scaleLinear().domain([0, d3.max(series, (s) => s.pts.length) || 1]).nice().range([m.t + TOP, m.t]);
    svg.append("g").attr("class", "grid").selectAll("line").data(yTop.ticks(4)).join("line").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", (t) => yTop(t)).attr("y2", (t) => yTop(t));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(yTop).ticks(4).tickFormat(d3.format("d")).tickSize(3));
    svg.append("text").attr("class", "axistitle").attr("x", m.l + 4).attr("y", m.t + 10).text(`${unit} so far`);
    const colourOf = (s) => (s.g || s.dir === "mixed" ? DIR[s.dir].a : DIR[s.dir].one);      // the pale yellow of mixed reads poorly as a line
    for (const s of series) {
      const steps = [{ t: t0, n: 0 }, ...s.pts.map((p, i) => ({ t: p.w.t, n: i + 1 })), { t: t1, n: s.pts.length }];
      svg.append("path").datum(steps).attr("fill", "none").attr("stroke", colourOf(s)).attr("stroke-width", 2.4).attr("stroke-dasharray", s.g === "b" ? "5 3" : null)
        .attr("d", d3.line().curve(d3.curveStepAfter).x((v) => x(v.t)).y((v) => yTop(v.n)));
      svg.append("text").attr("class", "axistitle").attr("x", PW - m.r + 4).attr("y", yTop(s.pts.length) + 4).text(s.pts.length);
      const dots = svg.append("g").selectAll("circle").data(s.pts.map((p, i) => ({ ...p, n: i + 1 }))).join("circle").attr("class", "mark")
        .attr("cx", (p) => x(p.w.t)).attr("cy", (p) => yTop(p.n)).attr("r", 2.6).attr("fill", colourOf(s)).attr("stroke", "none");
      if (tips) tips.mark(dots, (p) => describeEstimate(p.d._items ? p.d._items[0] : p.d, (p.d._items ? p.d._items[0] : p.d).pct ? "pct" : null, tables, { extraNote: `${basis === "ran" ? "Study started" : "Paper appeared"}: ${p.w.exact ? monthText(p.w.t) : p.w.year} · ${DIR[p.dir].label}` }));
    }
    // the density of the estimates over time, one curve per direction (a Gaussian kernel, two months wide; per month)
    const y0 = m.t + TOP + 18, months = d3.utcMonth.range(t0, d3.utcMonth.offset(t1, 1)), bw = 61 * 864e5;
    const dens = series.map((s) => ({ ...s, v: months.map((t) => ({ t, v: d3.sum(s.pts, (p) => Math.exp(-0.5 * ((t - p.w.t) / bw) ** 2)) / (bw / (30.4 * 864e5) * Math.sqrt(2 * Math.PI)) })) }));
    const yB = d3.scaleLinear().domain([0, d3.max(dens, (s) => d3.max(s.v, (v) => v.v)) || 1]).nice().range([y0 + BOT, y0]);
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(yB).ticks(2).tickSize(3));
    svg.append("text").attr("class", "axistitle").attr("x", m.l + 4).attr("y", y0 + 10).text(`${unit} per month`);
    for (const s of dens) {
      svg.append("path").datum(s.v).attr("fill", colourOf(s)).attr("fill-opacity", s.g === "b" ? 0.12 : 0.22).attr("stroke", colourOf(s)).attr("stroke-width", 1.4)
        .attr("stroke-dasharray", s.g === "b" ? "5 3" : null).attr("d", d3.area().curve(d3.curveBasis).x((v) => x(v.t)).y0(yB(0)).y1((v) => yB(v.v)));
    }
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${y0 + BOT})`).call(d3.axisBottom(x).ticks(d3.utcYear.every(1)).tickFormat(d3.utcFormat("%Y")).tickSize(3));
    // the paragraph: per kind, the counts by direction and the share better among the earlier and the later half
    const half = Math.floor(pts.length / 2), early = pts.slice(0, half), late = pts.slice(half);
    const share = (xs) => Math.round((100 * xs.filter((p) => p.dir === "improved").length) / Math.max(1, xs.length));
    const n = (dir) => pts.filter((p) => p.dir === dir).length;
    lines.push(`for ${lc(classLabel(k))}, ${n("improved")} significantly better, ${n("null")} ${byStudy ? "no clear or mixed effect" : "no clear effect"} and ${n("worse")} significantly worse; ${share(early)}% significantly better among the earlier half (up to ${monthText(early[early.length - 1].w.t)}) and ${share(late)}% among the later half`);
    reg.push({ kind: k, label: classLabel(k), [unit]: pts.length, significantly_better: n("improved"), no_clear_difference: n("null"), significantly_worse: n("worse"),
      earlier_half: { up_to: monthText(early[early.length - 1].w.t), [unit]: early.length, share_better_pct: share(early) }, later_half: { [unit]: late.length, share_better_pct: share(late) },
      by_year: d3.rollups(pts, (v) => ({ n: v.length, better: v.filter((p) => p.dir === "improved").length }), (p) => p.w.year).sort((a, b) => a[0] - b[0]).map(([y, o]) => ({ year: y, [unit]: o.n, significantly_better: o.better })) });
  }
  const taskWord = taskFilter ? ` For ${lc(opts.labelOf ? opts.labelOf(tables.entries, "task_label", taskFilter) : taskFilter)} tasks only.` : "";
  findings(root, `By the date the ${basis === "ran" ? "study started" : "paper appeared"}${taskWord ? "" : ""}: ${andList(lines)}.${taskWord} Few studies per month, many of them from a handful of papers: read it as a description of the papers so far, not as a trend.`,
    { key: "effects.over_time", data: { task_type: taskFilter || null, basis: basis === "ran" ? "the month the study started" : "the date the paper appeared", count: unit, split: split ? split.label : null, by_kind: reg } });
  countLine(root, `${panels.reduce((a, p) => a + p.pts.length, 0)} ${unit} with a test and a date${untested ? `; ${untested} without a test are left out` : ""}${undated ? `; ${undated} without a date` : ""}.`);
}
