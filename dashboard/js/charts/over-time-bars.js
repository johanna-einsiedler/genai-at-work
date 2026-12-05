// over-time-bars.js — a second figure of the effects against time (the user, 3 Dec 2026), under the cumulative lines, per kind of
// performance outcome (time saved, output quality) and year. By default the size of the effect: the median change in percent of the
// year's studies or estimates as a bar, each one a dot behind it, the quartiles as a whisker (the user asked for the average effect
// year by year, not the number of papers; the median only, and the date the paper appeared only, both 3 Dec 2026). Switched to counts: a bar per direction of the effect, in the colours of the direction
// figure, as a number or as the share of the year. The numbers are computed in ../calc/over-time.js.
import { svgIn, widthOf, legend, countLine, findings, andList, lc, describeCount, describeEstimate, summarizeList, pctText, hash01, esc, about } from "./shared.js";
import { overTime, effectByYear, DIRS } from "../calc/over-time.js";
import { DIR } from "./direction.js";

const d3 = window.d3;
let show = "size";                // "size": the change in percent; "count": the number by direction
const basis = "published";        // the date the paper appeared (the date the study started left on 3 Dec 2026, the user)
let taskFilter = "";              // a task type, or "" for all
let countBy = "studies";          // each study once, or each estimate
let scale = "n";                  // counts: "n", the number per year; "share", the share of the year's studies or estimates
const thisYear = new Date().getUTCFullYear();
const yearText = (yr) => (yr === thisYear ? `${yr} so far` : String(yr));

export function drawOverTimeBars(root, model, opts) {
  const { tables, state } = opts;
  root.innerHTML = "";
  const unit = countBy === "studies" ? "studies" : "estimates";
  const size = show === "size";
  const h = document.createElement("h3");
  h.textContent = size ? "Size of the effect, year by year" : `${countBy === "studies" ? "Studies" : "Estimates"} by direction of the effect, year by year`;
  root.appendChild(h);
  about(root, size
    ? `For each year, the median change in time saved and in output quality when people worked with the AI, in percent of the reference arm, in the better direction: above zero the AI arm did better (for time, it took less). Each dot is ${countBy === "studies" ? "a study (the median of its headline estimates)" : "a headline estimate"}; the whisker spans the middle half of the year's values. Only estimates that the release puts on the percent scale are drawn.`
    : `For each year, how many ${countBy === "studies" ? "studies (each counted once)" : "estimates"} of time saved and output quality found the AI arm significantly better, found no clear difference, or found it significantly worse. Those without a test are left out.`);
  const fig = size ? effectByYear(model, { mode: state.mode, basis, task: taskFilter, countBy }) : overTime(model, { mode: state.mode, basis, task: taskFilter, countBy, split: null });
  const { types } = fig;
  taskFilter = fig.task;
  const again = () => drawOverTimeBars(root, model, opts);

  const row = (label, html) => { const r = document.createElement("div"); r.className = "ctlrow"; r.innerHTML = `<span class="ctllab">${label}</span>${html}`; root.appendChild(r); return r; };
  const seg = (on, attr, v, text) => `<button class="seg${on ? " on" : ""}" type="button" data-${attr}="${v}">${text}</button>`;
  const wire = (r, attr, set) => r.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { set(b.dataset[attr]); again(); }));
  wire(row("Show", `<div class="controls">${seg(size, "v", "size", "Size of the effect")}${seg(!size, "v", "count", "Number by direction")}</div>`), "v", (v) => { show = v; });
  wire(row("Count", `<div class="controls">${seg(countBy === "studies", "c", "studies", "Each study once")}${seg(countBy !== "studies", "c", "estimates", "Each estimate")}</div>`), "c", (v) => { countBy = v; });
  if (!size) wire(row("Bars", `<div class="controls">${seg(scale === "n", "s", "n", "Number")}${seg(scale === "share", "s", "share", "Share of the year")}</div>`), "s", (v) => { scale = v; });
  row("Task type", `<select class="seg" aria-label="task type"><option value="">all task types</option>`
    + types.map(([k, ns]) => `<option value="${esc(k)}"${k === taskFilter ? " selected" : ""}>${esc(opts.labelOf ? opts.labelOf(tables.entries, "task_label", k) : k)} (${ns} ${ns === 1 ? "study" : "studies"})</option>`).join("") + `</select>`)
    .querySelector("select").addEventListener("change", (e) => { taskFilter = e.target.value; again(); });
  (size ? drawSize : drawCount)(root, fig, opts, unit);
}

// the panels side by side on a wide screen, one under the other on a narrow one
function panelGrid(root, n) {
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const W = widthOf(body), cols = W >= 900 ? n : 1, gap = 24;
  const grid = document.createElement("div"); grid.style.cssText = `display:grid;grid-template-columns:repeat(${cols},minmax(0,1fr));gap:${gap}px`;
  body.appendChild(grid);
  return { grid, PW: Math.floor((W - gap * (cols - 1)) / cols) };
}

// the size of the effect: per year a bar to the median change in percent, the dots of the year's values, the quartiles
function drawSize(root, fig, opts, unit) {
  const { tips, tables, classLabel } = opts;
  const { byStudy, panels, noPct, undated } = fig;
  legend(root, [{ label: "Median change, AI arm better", colour: DIR.improved.one }, { label: "Median change, AI arm worse", colour: DIR.worse.one },
    { label: byStudy ? "One study" : "One estimate", colour: "var(--grey-dark)" }]);
  if (!panels.length) { const p = document.createElement("p"); p.className = "muted small"; p.textContent = "No dated estimates on the percent scale under the current settings."; root.appendChild(p); return; }
  const { grid, PW } = panelGrid(root, panels.length);
  const PH = 260, m = { l: 48, r: 12, t: 34, b: 40 };
  const [y0, y1] = d3.extent(panels.flatMap((p) => p.years.map(([y]) => y)));
  const years = d3.range(y0, y1 + 1);
  // one axis for both panels; on a log-like scale, since a few changes run to several hundred percent
  const vals = panels.flatMap((p) => p.pts.map((q) => q.v));
  const lo = Math.min(-50, d3.min(vals)), hi = Math.max(100, d3.max(vals));
  const ticks = [-80, -50, -20, 0, 20, 50, 100, 200, 400, 800].filter((t) => t >= lo && t <= hi);
  const avg = (o) => o.median;
  const lines = [], reg = [];
  for (const pn of panels) {
    const { k, pts } = pn;
    const byYear = new Map(pn.years);
    const cell = document.createElement("div"); grid.appendChild(cell);
    const svg = svgIn(cell, PW, PH + m.t + m.b, `${classLabel(k)}: change in percent by year`);
    svg.append("text").attr("class", "label").attr("x", m.l).attr("y", 14).style("font-weight", "600")
      .text(byStudy ? `${classLabel(k)} · ${pts.length} studies` : `${classLabel(k)} · ${new Set(pts.map((p) => p.d.study)).size} studies, ${pts.length} estimates`);
    const x = d3.scaleBand().domain(years).range([m.l, PW - m.r]).paddingInner(0.3).paddingOuter(0.15);
    const y = d3.scaleSymlog().constant(10).domain([lo, hi]).range([m.t + PH, m.t]);
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", (t) => y(t)).attr("y2", (t) => y(t));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).tickValues(ticks).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(3));
    svg.append("text").attr("class", "axistitle").attr("x", m.l + 4).attr("y", m.t - 6).text("median change, % (better direction)");
    svg.append("line").attr("class", "zero").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", y(0)).attr("y2", y(0));
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${m.t + PH})`).call(d3.axisBottom(x).tickFormat(yearText).tickSize(0).tickPadding(6));
    // the year's count under its label, since a median of two is not a median of forty
    svg.append("g").selectAll("text").data(years.filter((yr) => byYear.has(yr))).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
      .attr("x", (yr) => x(yr) + x.bandwidth() / 2).attr("y", m.t + PH + 30).style("fill", "var(--grey-deep)").text((yr) => `n = ${byYear.get(yr).n}`);
    const ys = years.filter((yr) => byYear.has(yr)).map((yr) => ({ yr, ...byYear.get(yr) }));
    const bars = svg.append("g").selectAll("rect").data(ys).join("rect").attr("class", "mark")
      .attr("x", (o) => x(o.yr)).attr("width", x.bandwidth())
      .attr("y", (o) => Math.min(y(0), y(avg(o)))).attr("height", (o) => Math.abs(y(avg(o)) - y(0)))
      .attr("fill", (o) => (avg(o) >= 0 ? DIR.improved.one : DIR.worse.one)).attr("fill-opacity", 0.55).attr("stroke", "none");
    // the dots, spread across the bar by a fixed jitter so they do not move between draws
    const dots = svg.append("g").selectAll("circle").data(pts).join("circle").attr("class", "mark")
      .attr("cx", (p) => x(p.w.year) + x.bandwidth() * (0.18 + 0.64 * hash01(`${p.d.study}|${p.d.i}|${k}`))).attr("cy", (p) => y(p.v)).attr("r", 2.8)
      .attr("fill", "var(--grey-dark)").attr("fill-opacity", 0.7).attr("stroke", "var(--paper, #fff)").attr("stroke-width", 0.6);
    // the quartiles as a whisker, and the average as a line across the bar with its value
    const wx = (o) => x(o.yr) + x.bandwidth() / 2;
    svg.append("g").selectAll("line").data(ys.filter((o) => o.n >= 3)).join("line").attr("x1", wx).attr("x2", wx).attr("y1", (o) => y(o.q1)).attr("y2", (o) => y(o.q3))
      .attr("stroke", "var(--ink, #1f1f1f)").attr("stroke-width", 1.4);
    svg.append("g").selectAll("line").data(ys).join("line").attr("x1", (o) => x(o.yr)).attr("x2", (o) => x(o.yr) + x.bandwidth()).attr("y1", (o) => y(avg(o))).attr("y2", (o) => y(avg(o)))
      .attr("stroke", "var(--ink, #1f1f1f)").attr("stroke-width", 2);
    svg.append("g").selectAll("text").data(ys).join("text").attr("class", "label").attr("text-anchor", "middle").style("font-weight", "600")
      .attr("x", wx).attr("y", (o) => (avg(o) >= 0 ? Math.min(y(avg(o)), o.n >= 3 ? y(o.q3) : Infinity) - 5 : Math.max(y(avg(o)), o.n >= 3 ? y(o.q1) : -Infinity) + 13)).text((o) => pctText(avg(o)));
    if (tips) {
      tips.mark(bars, (o) => {
        const papers = [...new Set(o.pts.map((p) => p.d.study))];
        const d = describeCount(`${classLabel(k)} · ${o.yr}`, "median change", pctText(avg(o)), papers, [], []);
        d.values = [{ label: "median change", value: pctText(o.median) },
          { label: "middle half", value: o.n >= 3 ? `${pctText(o.q1)} to ${pctText(o.q3)}` : "—" }, { label: unit, value: o.n }];
        d.note = `Studies: ${summarizeList(papers, 8)}`;
        return d;
      });
      tips.mark(dots, (p) => {
        const first = p.d._items ? (p.d._items.find((q) => q.pct) || p.d._items[0]) : p.d;
        return describeEstimate(first, "pct", tables, { extraNote: `${yearText(p.w.year)} · ${byStudy && p.d._items && p.d._items.length > 1 ? `the study's median over ${p.d._items.filter((q) => q.pct).length} estimates: ${pctText(p.v)}` : pctText(p.v)}` });
      });
    }
    lines.push(`for ${lc(classLabel(k))}, ${andList(ys.map((o) => `${pctText(avg(o))} in ${o.yr} (${o.n})`))}`);
    reg.push({ kind: k, label: classLabel(k), [unit]: pts.length, median_all_years_pct: pn.median,
      by_year: ys.map((o) => ({ year: o.yr, [unit]: o.n, studies: o.studies, median_pct: o.median, q1_pct: o.q1, q3_pct: o.q3 })) });
  }
  const taskWord = taskFilter ? ` For ${lc(opts.labelOf ? opts.labelOf(tables.entries, "task_label", taskFilter) : taskFilter)} tasks only.` : "";
  findings(root, `The median change by the year the paper appeared (number of ${unit} in brackets): ${andList(lines)}.${taskWord} These are the changes as the papers report them, not pooled estimates: the years hold different tasks, designs and models, and the early years few ${unit}, so a shift between years is not by itself a trend in the effect.`,
    { key: "effects.over_time", data: { task_type: taskFilter || null, basis: "the year the paper appeared", count: unit, average: "median", by_kind: reg } });
  const drawn = byStudy ? new Set(panels.flatMap((p) => p.pts.map((q) => q.d.study))).size : panels.reduce((a, p) => a + p.pts.length, 0);
  countLine(root, `${drawn} ${unit} with a change in percent and a date${byStudy && panels.length > 1 ? " (a study with both kinds of outcome is in both panels)" : ""}${noPct ? `; ${noPct} without a change in percent are left out` : ""}${undated ? `; ${undated} without a date` : ""}.`);
}

// the number by direction: a bar per direction in each year
function drawCount(root, fig, opts, unit) {
  const { tips, tables, classLabel } = opts;
  const { byStudy, panels, untested, undated } = fig;
  legend(root, DIRS.map((k) => ({ label: byStudy && DIR[k].study ? DIR[k].study : DIR[k].label, colour: DIR[k].one })));
  if (!panels.length) { const p = document.createElement("p"); p.className = "muted small"; p.textContent = "No dated estimates with a test under the current settings."; root.appendChild(p); return; }

  const { grid, PW } = panelGrid(root, panels.length);
  const PH = 240, m = { l: 40, r: 12, t: 34, b: 26 };
  // one set of years for every panel, so the panels line up
  const [y0, y1] = d3.extent(panels.flatMap((p) => p.byYearDir.map(([y]) => y)));
  const years = d3.range(y0, y1 + 1);
  const share = scale === "share";
  // in numbers, one y scale for every panel, so their heights compare
  const nMax = d3.max(panels, (p) => d3.max(p.byYearDir, ([, o]) => d3.max(DIRS, (dir) => o[dir].length))) || 1;
  const lines = [], reg = [];
  for (const pn of panels) {
    const { k, pts } = pn;
    const byYear = new Map(pn.byYearDir);
    const cell = document.createElement("div"); grid.appendChild(cell);
    const H = PH + m.t + m.b;
    const svg = svgIn(cell, PW, H, `${classLabel(k)} by year`);
    svg.append("text").attr("class", "label").attr("x", m.l).attr("y", 14).style("font-weight", "600")
      .text(byStudy ? `${classLabel(k)} · ${pts.length} studies` : `${classLabel(k)} · ${new Set(pts.map((p) => p.d.study)).size} studies, ${pts.length} estimates`);
    const x = d3.scaleBand().domain(years).range([m.l, PW - m.r]).paddingInner(0.22).paddingOuter(0.1);
    const xi = d3.scaleBand().domain(DIRS).range([0, x.bandwidth()]).padding(0.08);
    const y = d3.scaleLinear().domain([0, share ? 100 : nMax]).nice().range([m.t + PH, m.t]);
    svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(4)).join("line").attr("x1", m.l).attr("x2", PW - m.r).attr("y1", (t) => y(t)).attr("y2", (t) => y(t));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(4).tickFormat(share ? (v) => `${v}%` : d3.format("d")).tickSize(3));
    svg.append("text").attr("class", "axistitle").attr("x", m.l + 4).attr("y", m.t - 6).text(share ? `share of the year's ${unit}` : `${unit} that year`);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${m.t + PH})`)
      .call(d3.axisBottom(x).tickFormat(yearText).tickSize(0).tickPadding(6));
    const bars = years.flatMap((yr) => {
      const o = byYear.get(yr), tot = o ? d3.sum(DIRS, (dir) => o[dir].length) : 0;
      return DIRS.map((dir) => { const items = o ? o[dir] : []; return { k, yr, dir, items, tot, v: share ? (tot ? (100 * items.length) / tot : 0) : items.length }; });
    });
    const rects = svg.append("g").selectAll("rect").data(bars.filter((b) => b.items.length)).join("rect").attr("class", "mark")
      .attr("x", (b) => x(b.yr) + xi(b.dir)).attr("width", xi.bandwidth())
      .attr("y", (b) => y(b.v)).attr("height", (b) => y(0) - y(b.v)).attr("fill", (b) => DIR[b.dir].one).attr("stroke", "none");
    // the number on each bar, where it fits
    if (xi.bandwidth() >= 13) {
      svg.append("g").selectAll("text").data(bars.filter((b) => b.items.length)).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
        .attr("x", (b) => x(b.yr) + xi(b.dir) + xi.bandwidth() / 2).attr("y", (b) => y(b.v) - 3).text((b) => (share ? `${Math.round(b.v)}` : b.items.length));
    }
    // as shares, the year's total under its group, since a share of two is not a share of forty
    if (share) {
      svg.append("g").selectAll("text").data(years.filter((yr) => byYear.has(yr))).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
        .attr("x", (yr) => x(yr) + x.bandwidth() / 2).attr("y", m.t + PH - 4).style("fill", "var(--grey-deep)")
        .text((yr) => `n = ${d3.sum(DIRS, (dir) => byYear.get(yr)[dir].length)}`);
    }
    if (tips) {
      tips.mark(rects, (b) => {
        const first = (p) => (p.d._items ? p.d._items[0] : p.d);
        const papers = [...new Set(b.items.map((p) => p.d.study))];
        const d = describeCount(`${classLabel(b.k)} · ${b.yr} · ${byStudy && DIR[b.dir].study ? DIR[b.dir].study : DIR[b.dir].label}`, unit, b.items.length, papers,
          b.items.map((p) => ({ unit: "results", row: first(p).i, study: p.d.study })), [{ column: "measure", label: "Outcome", value: null }]);
        d.values = [{ label: unit, value: `${b.items.length} of ${b.tot} that year (${Math.round((100 * b.items.length) / b.tot)}%)` }, { label: "studies", value: papers.length }];
        d.note = `Studies: ${summarizeList(papers, 8)}`;
        return d;
      });
    }
    // the paragraph: per kind, the share significantly better year by year
    const yrs = pn.byYearDir.map(([yr, o]) => { const tot = d3.sum(DIRS, (dir) => o[dir].length); return { yr, tot, o, better: Math.round((100 * o.improved.length) / tot) }; });
    lines.push(`for ${lc(classLabel(k))}, ${andList(yrs.map((r) => `${r.better}% of ${r.tot} in ${r.yr}`))} were significantly better`);
    reg.push({ kind: k, label: classLabel(k), [unit]: pts.length,
      by_year: yrs.map((r) => ({ year: r.yr, [unit]: r.tot, significantly_better: r.o.improved.length, no_clear_difference: r.o.null.length, significantly_worse: r.o.worse.length, share_better_pct: r.better })) });
  }
  const taskWord = taskFilter ? ` For ${lc(opts.labelOf ? opts.labelOf(tables.entries, "task_label", taskFilter) : taskFilter)} tasks only.` : "";
  findings(root, `By the year the paper appeared: ${andList(lines)}.${taskWord} The early years hold few ${unit}, so their shares move a lot with one more or one less.`,
    { key: "effects.over_time_counts", data: { task_type: taskFilter || null, basis: "the year the paper appeared", count: unit, by_kind: reg } });
  const drawn = byStudy ? new Set(panels.flatMap((p) => p.pts.map((q) => q.d.study))).size : panels.reduce((a, p) => a + p.pts.length, 0);
  countLine(root, `${drawn} ${unit} with a test and a date${byStudy && panels.length > 1 ? " (a study with both kinds of outcome is in both panels)" : ""}${untested ? `; ${untested} without a test are left out` : ""}${undated ? `; ${undated} without a date` : ""}.`);
}
