// corpus.js — the section "The corpus": the tasks by the role the AI played (a matrix of circles) and the studies by who did the
// work, by their expertise and by research design (bars; a click on a bar filters the section). The numbers are computed in
// ../calc/corpus.js.
import { acronyms, svgIn, widthOf, block, legend, describeCount, summarizeList, findings, andList, lc, ridOf, notShown } from "./shared.js";
import { valueOf, taskRoleCells, mergeTasks, studiesBy, OTHER_BAR } from "../calc/corpus.js";
import { tailRank } from "../calc/common.js";

const d3 = window.d3;
const escHtml = (x) => String(x == null ? "" : x).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const optionSet = (table, column) => new Set(((table && table.col(column) && table.col(column).options) || []).map((o) => o.value || o.code));
const pretty = (v) => acronyms(String(v || "").replace(/^other:\s*/, "other: ").replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase()));

// a field the corpus can be read by: its name on the page, the category of an estimate, and the category's name
export const FIELDS = {
  task_label: { label: "Task", of: valueOf.task_label, name: (v, tables, labelOf) => labelOf(tables.entries, "task_label", v) },
  ai_role: { label: "AI role", of: valueOf.ai_role, name: (v, tables, labelOf) => labelOf(tables.arms, "ai_role", v) },
  sample_population_type: { label: "Who did the tasks", of: valueOf.sample_population_type, name: (v, tables, labelOf) => labelOf(tables.arms, "sample_population_type", v) },
  sample_expertise: { label: "Expertise", of: valueOf.sample_expertise, name: (v, tables, labelOf) => labelOf(tables.arms, "sample_expertise", v) },
  research_design: { label: "Research design", level: "study", of: valueOf.research_design, name: (v) => pretty(v) },
  scale: { label: "Scale", level: "study", of: valueOf.scale, name: (v) => pretty(v) },
  peer_reviewed: { label: "Peer review", level: "study", of: valueOf.peer_reviewed, name: (v) => (v === "yes" ? "Peer reviewed" : v === "no" ? "Not peer reviewed" : pretty(v)) },
  is_agentic: { label: "Agentic AI", of: valueOf.is_agentic, name: (v) => v },
};

let matrixExpanded = false;
let matrixYears = null;         // the years the timeline under the chart is set to, [first, last]; null = every year (the user, 3 Dec 2026)
let yearsFocus = null;          // the end of the timeline that had the keyboard before a redraw
// the studies with a page of their own (papers/<id>.html); until the list is in, a study with an id is linked
let pages = null;
fetch(new URL("../../papers/pages.json", import.meta.url), { cache: "no-cache" }).then((r) => (r.ok ? r.json() : {})).then((p) => { pages = new Set(Array.isArray(p) ? p : Object.keys(p)); }).catch(() => { pages = new Set(); });

// The chart of tasks by AI role. `full` is the view under the bar filters above it (a click on a bar of who did the tasks, their
// expertise or the design keeps only those studies here: the user, 3 Dec 2026); the timeline under the chart then keeps a span of
// years, set at both ends.
export function drawMatrix(root, full, opts) {
  const { tips, tables, labelOf, filtered, panel } = opts;
  root.innerHTML = "";
  const yearOf = new Map((full.papers || []).map((p) => [p.title, +String(p.date || p.year || "").slice(0, 4) || null]));
  const mainRows = full.rows.filter((d) => d.role === "main" && d.arm && !d.subgroupRow);
  // every year from the first to the last with a study, so the timeline has no gap; a span that covers them all is "every year"
  const dated = mainRows.filter((d) => yearOf.get(d.title)), y0 = d3.min(dated, (d) => yearOf.get(d.title)), y1 = d3.max(dated, (d) => yearOf.get(d.title));
  const studiesIn = (a, b) => new Set(dated.filter((d) => yearOf.get(d.title) >= a && yearOf.get(d.title) <= b).map((d) => d.study)).size;
  const perYear = y0 == null ? [] : d3.range(y0, y1 + 1).map((y) => [y, studiesIn(y, y)]);
  if (matrixYears) { const a = Math.max(matrixYears[0], y0), b = Math.min(matrixYears[1], y1); matrixYears = y0 == null || a > b || (a === y0 && b === y1) ? null : [a, b]; }
  const inYears = (d) => { const y = yearOf.get(d.title); return y != null && y >= matrixYears[0] && y <= matrixYears[1]; };
  const model = !matrixYears ? full : { ...full, rows: full.rows.filter((d) => d.role === "reference" || inYears(d)) };
  const years = () => drawYears(body, perYear, () => drawMatrix(root, full, opts), new Set(mainRows.map((d) => d.study)).size, studiesIn);
  const m = taskRoleCells(model, optionSet(tables.entries, "task_label"), optionSet(tables.arms, "ai_role"), ridOf(model));
  const { cells, studiesByTask: papersByTask, tasks: allTasks, roles, taskTotal, roleTotal } = m;

  const namedTasks = allTasks.filter((t) => tailRank(t) === 0);
  const groupTasks = allTasks.filter((t) => tailRank(t) > 0 && t !== "other");
  const canCollapse = namedTasks.length > 10;
  const collapsed = canCollapse && !matrixExpanded;
  const top10 = namedTasks.slice(0, 10);
  const restTasks = allTasks.filter((t) => !top10.includes(t) && !groupTasks.includes(t));

  const caption = (collapsed
    ? "Top 10 task types ranked by number of studies, with the rest grouped under Other. "
    : "All task types ranked by number of studies. ")
    + "Each row shows how many studies cover that task type; circles show the split of tasks with a main estimate across AI roles. The light circle counts every task, the dark circle inside it the tasks of studies that appeared in a peer-reviewed journal or conference. "
    + "Hover a circle for its studies; click it to keep the list open, where each study links to its page. A click on a bar in the three charts above keeps only those studies here; the timeline under the chart keeps the studies of the years chosen.";
  const body = block(root, "Tasks and the role the AI played", caption);
  body.style.overflowX = "auto";
  if (!allTasks.length) { body.innerHTML = `<p class="muted small">No main estimates under the current filter${matrixYears ? " in the years chosen" : ""}.</p>`; years(); return; }
  if (!filtered && !matrixYears) {
    const topTasks = allTasks.filter((t) => t !== "other").slice(0, 3).map((t) => `${lc(labelOf(tables.entries, "task_label", t))} (${papersByTask.get(t).size} studies)`);
    const byRole = roles.filter((r) => r !== "other" && r !== "none").map((r) => ({ r, n: m.tasksOfRole(r) })).sort((a, b) => b.n - a.n);
    findings(root, `The <b>${m.studies} studies</b> report main estimates for ${m.taskCount} tasks. The most-studied kinds of task are ${andList(topTasks)}.`
      + (byRole.length ? ` The most common role of the AI is ${lc(labelOf(tables.arms, "ai_role", byRole[0].r))} (${byRole[0].n} of the ${m.taskCount} tasks)${byRole[1] ? `, followed by ${lc(labelOf(tables.arms, "ai_role", byRole[1].r))} (${byRole[1].n})` : ""}.` : ""),
    { key: "covered.tasks_roles", data: {
      studies: m.studies, tasks: m.taskCount,
      by_task_type: allTasks.map((t) => { const cs = [...cells.values()].filter((c) => c.task === t); return { task_type: t, label: labelOf(tables.entries, "task_label", t), studies: papersByTask.get(t).size, tasks: taskTotal(t),
        tasks_by_ai_role: Object.fromEntries(roles.map((r) => [r, (cells.get(`${t}|${r}`) || { nt: 0 }).nt]).filter(([, n]) => n)), rids: [...new Set(cs.flatMap((c) => [...c.rids]))] }; }),
      by_ai_role: roles.map((r) => ({ ai_role: r, label: labelOf(tables.arms, "ai_role", r), tasks: roleTotal(r), studies: m.studiesOfRole(r) })),
    } });
  }
  // the line under the heading says what is shown (it is not the figure's statement of record). The chart holds a task only when
  // a study reports a main estimate for it on its whole sample, so it shows fewer studies and tasks than the page's first line
  // counts: the line says how many are not here and why (the user's question, 3 Dec 2026)
  {
    const everyRow = model.rows.filter((d) => d.role !== "reference");
    const outS = new Set(everyRow.map((d) => d.study)).size - m.studies, outT = new Set(everyRow.map((d) => `${d.rec.id}|${d.task}`)).size - m.taskCount;
    const p = document.createElement("p"); p.className = "findings";
    p.innerHTML = `Shown: <b>${m.studies} ${m.studies === 1 ? "study" : "studies"}</b> with main estimates for ${m.taskCount} ${m.taskCount === 1 ? "task" : "tasks"}`
      + (matrixYears ? `, published ${matrixYears[0] === matrixYears[1] ? `in ${matrixYears[0]}` : `from ${matrixYears[0]} to ${matrixYears[1]}`}` : "") + (filtered ? `, under the filter chosen above` : "") + "."
      + (outS > 0 || outT > 0 ? ` Not in this chart: ${[outS > 0 ? `${outS} ${outS === 1 ? "study" : "studies"}` : "", outT > 0 ? `${outT} ${outT === 1 ? "task" : "tasks"}` : ""].filter(Boolean).join(" and ")} with no main estimate on the whole sample (the estimates are for subgroups, or are not the paper's main specification).` : "");
    (root.querySelector("h3") || root.firstChild).after(p);
  }

  const OTHER_KEY = "__other_collapsed__";
  let tasks = allTasks;
  let vals = [...cells.values()];
  const rowStudies = new Map([...papersByTask.entries()].map(([k, s]) => [k, s.size]));

  if (collapsed) {
    tasks = [...top10, ...(restTasks.length ? [OTHER_KEY] : []), ...groupTasks];
    rowStudies.set(OTHER_KEY, new Set(restTasks.flatMap((t) => [...papersByTask.get(t)])).size);
    vals = mergeTasks(cells, restTasks, OTHER_KEY);
  }

  const W = Math.min(900, widthOf(body)), left = Math.min(270, W * 0.36), top = 64, cw = Math.min(170, Math.max(84, (W - left - 10) / Math.max(1, roles.length))), rh = 42;
  const H = top + tasks.length * rh + 10;
  const svg = svgIn(body, Math.max(W, left + roles.length * cw + 10), H, "tasks by AI role");
  const x = (r) => left + roles.indexOf(r) * cw + cw / 2, y = (t) => top + tasks.indexOf(t) * rh + rh / 2;
  const rmax = Math.min(17, rh / 2 - 3), size = d3.scaleSqrt().domain([0, d3.max(vals, (c) => c.nt) || 1]).range([3, rmax]);
  const name = (table, column, v) => (v === OTHER_KEY ? "Other" : v === "other" ? "Other" : labelOf(table, column, v));

  svg.append("g").selectAll("line").data(tasks).join("line").attr("class", "grid").attr("x1", left - 4).attr("x2", W).attr("y1", (t) => y(t) + rh / 2).attr("y2", (t) => y(t) + rh / 2);
  const wrap = (s, max) => { const out = [], words = s.split(" "); let line = ""; for (const w of words) { if ((line + " " + w).trim().length > max && line) { out.push(line); line = w; } else line = (line + " " + w).trim(); } if (line) out.push(line); return out.slice(0, 3); };
  svg.append("g").selectAll("text").data(roles).join("text").attr("class", "label").attr("x", x).attr("y", top - 12).attr("text-anchor", "middle")
    .each(function (r) { const t = d3.select(this), lines = wrap(name(tables.arms, "ai_role", r), Math.max(10, cw / 7)); lines.forEach((l, i) => t.append("tspan").attr("x", x(r)).attr("dy", i === 0 ? `${-(lines.length - 1) * 1.15}em` : "1.15em").text(l)); });

  svg.append("g").selectAll("text").data(tasks).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (t) => y(t) + 4)
    .style("cursor", (t) => (t === OTHER_KEY ? "pointer" : null))
    .on("click", (ev, t) => { if (t === OTHER_KEY) { matrixExpanded = true; drawMatrix(root, model, opts); } })
    .each(function (t) {
      const el = d3.select(this);
      const ns = rowStudies.get(t) || 0;
      const suffix = ` (${ns} ${ns === 1 ? "study" : "studies"})`;
      let base = name(tables.entries, "task_label", t);
      const mainSpan = el.append("tspan").text(base);
      el.append("tspan").attr("class", "axistitle").text(suffix);
      while (this.getComputedTextLength() > left - 12 && base.length > 6) {
        base = base.slice(0, -4);
        mainSpan.text(base + "…");
      }
    });

  // the quotes behind a cell, study by study (the user, 26 Nov 2026): every study's AI arms (at most two a study), each row
  // named after its study, so the pinned evidence lists a study and below it the quotes for its task type, AI role and model
  const evidenceRows = (c) => {
    const per = new Map();
    for (const [k, a] of c.arms) { const st = c.armStudy.get(k) || ""; if (!per.has(st)) per.set(st, []); if (per.get(st).length < 2) per.get(st).push({ unit: "arms", row: a.i, study: st }); }
    return [...per.keys()].sort((x, y) => x.localeCompare(y)).flatMap((st) => per.get(st));
  };
  const describe = (c) => {
    const d = describeCount(`${name(tables.entries, "task_label", c.task)} · ${name(tables.arms, "ai_role", c.role)}`, "tasks", c.nt, [...c.papers],
      evidenceRows(c), [{ column: "task_label", label: "Task type", value: c.task }, { column: "ai_role", label: "AI role", value: c.role }, { column: "ai_model", label: "AI model", value: null }]);
    d.maxQuotes = 30;
    d.values = [{ label: "tasks", value: c.nt }, { label: "of them in peer-reviewed studies", value: c.np }, { label: "studies", value: c.ns }];
    const parts = [];
    if (c.task === OTHER_KEY) parts.push(`Combines ${restTasks.length} other task types. Click “Other” or the button below to expand.`);
    if (c.taskNames.size) parts.push(`Tasks studied: ${summarizeList([...c.taskNames], 6)}`);
    if (c.papers.size) parts.push(`Studies: ${summarizeList([...c.papers], 6)}`);
    if (c.terms.size) parts.push(`Terms: ${[...c.terms].join("; ")}`);
    d.note = parts.join("\n");
    return d;
  };
  // two circles a cell, one inside the other (the user, 3 Dec 2026, in place of the bars by peer review): every task in a light
  // shade, the tasks of peer-reviewed studies in the full shade, both on the one area scale
  const circles = svg.append("g").selectAll("circle").data(vals).join("circle").attr("class", "mark").attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.nt)).attr("fill", "var(--c4)").attr("fill-opacity", 0.3);
  svg.append("g").selectAll("circle").data(vals.filter((c) => c.np > 0)).join("circle").attr("class", "mark").attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.np))
    .attr("fill", "var(--c4)").attr("fill-opacity", 0.95).attr("stroke", "none").style("pointer-events", "none");
  svg.append("g").selectAll("text").data(vals).join("text").attr("class", "label").attr("x", (c) => x(c.role) + size(c.nt) + 4).attr("y", (c) => y(c.task) + 4).style("pointer-events", "none").style("font-size", "11px").text((c) => `${c.nt}`);
  // on hover: the studies of the cell, by name. Pinned: the same list, each study a link to its page with its tasks beside it, and
  // the passages folded under it (the user, 3 Dec 2026: the evidence of a cell is first of all its studies)
  const studiesOf = (c) => [...c.papers].sort((a, b) => a.localeCompare(b));
  const hover = (c) => {
    const d = describe(c), ps = studiesOf(c);
    return { ...d, rows: [], columns: [], note: [c.task === OTHER_KEY ? `Combines ${restTasks.length} other task types.` : "",
      `Studies: ${ps.slice(0, 18).join("; ")}${ps.length > 18 ? ` and ${ps.length - 18} more` : ""}`, "Click to keep the list open: each study then links to its page."].filter(Boolean).join("\n") };
  };
  const pinCell = (c) => {
    const host = panel && document.querySelector(panel); if (!host) return;
    tips.hide(); tips.pin({ ...describe(c), note: c.terms.size ? `Terms: ${[...c.terms].join("; ")}` : undefined });
    const box = host.querySelector(".ml-panel"), title = box && box.querySelector(".ml-title"); if (!title) return;
    const ps = studiesOf(c), list = document.createElement("div"); list.className = "ml-studies";
    list.innerHTML = `<div class="ml-where">${ps.length === 1 ? "The study" : `The ${ps.length} studies`} of this cell. A name opens the study's page.</div><ul>` + ps.map((st) => {
      const id = c.page.get(st), ts = [...(c.byStudy.get(st) || [])];
      return `<li>${id && (!pages || pages.has(id)) ? `<a href="papers/${escHtml(id)}.html">${escHtml(st)}</a>` : escHtml(st)}${ts.length ? `<span class="ml-task"> · ${escHtml(summarizeList(ts, 3))}</span>` : ""}</li>`;
    }).join("") + `</ul>`;
    title.after(list);
    const evs = [...box.querySelectorAll(".ml-ev, .ml-policy")];
    if (evs.length) { const more = document.createElement("details"); more.className = "ml-more"; more.innerHTML = `<summary>The passages behind this cell</summary>`; evs[0].before(more); evs.forEach((e) => more.appendChild(e)); }
  };
  tips.mark(circles, hover);
  circles.on("click", (ev, c) => pinCell(c)).on("keydown", (ev, c) => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); pinCell(c); } });

  if (canCollapse) {
    const ctl = document.createElement("div"); ctl.className = "controls"; ctl.style.marginTop = "10px"; ctl.style.marginBottom = "4px";
    const btn = document.createElement("button"); btn.className = "seg"; btn.type = "button";
    btn.textContent = collapsed ? "Show more task types" : "Show fewer task types";
    btn.addEventListener("click", () => { matrixExpanded = !matrixExpanded; drawMatrix(root, model, opts); });
    ctl.appendChild(btn);
    body.appendChild(ctl);
  }
  legend(body, [{ label: "tasks with a main estimate (area)", colour: "color-mix(in srgb, var(--c4d) 30%, white)", round: true },
    { label: "of them in peer-reviewed studies", colour: "var(--c4)", round: true }]);
  years();
  // the studies of the view that the chart does not show, by reason (the user, 3 Dec 2026)
  {
    const rid = ridOf(model), inChart = new Set(vals.flatMap((c) => [...c.papers])), by = d3.group(model.rows.filter((d) => d.role !== "reference" && !inChart.has(d.study)), (d) => d.study);
    const g = { none: [], sub: [], arm: [] };
    for (const [st, rs] of by) {
      const mains = rs.filter((d) => d.role === "main"), it = { name: st, rid: rid(rs[0]) };
      (!mains.length ? g.none : mains.every((d) => d.subgroupRow) ? g.sub : g.arm).push(it);
    }
    notShown(root, [
      { reason: "Every main estimate is for a part of the sample (a subgroup), none for the whole", studies: g.sub },
      { reason: "No estimate is marked as the paper's main specification", studies: g.none },
      { reason: "The main estimates name no AI arm, so they have no AI role", studies: g.arm },
    ], new Set(model.rows.filter((d) => d.role !== "reference").map((d) => d.study)).size);
  }
}

// the timeline under the chart (the user, 3 Dec 2026): one bar a year of publication with its number of studies, and under the
// bars a rail with two handles, one for the first year shown and one for the last. It opens on every year, the whole rail
// selected; pulling a handle inward narrows the chart to those years. The handles stand on the edges between the years (0 … n), so
// they never meet: from 0 to n is every year, from i to i + 1 a single one. A click on a year's bar keeps that year alone.
function drawYears(body, perYear, again, total, studiesIn) {
  if (perYear.length < 2) return;
  const n = perYear.length, ys = perYear.map((d) => d[0]), max = d3.max(perYear, (d) => d[1]) || 1;
  const a0 = matrixYears ? ys.indexOf(matrixYears[0]) : 0, b0 = matrixYears ? ys.indexOf(matrixYears[1]) + 1 : n;
  const box = document.createElement("div"); box.className = "years";
  box.innerHTML = `<p class="ctllab">Studies by year of publication</p>`
    + `<div class="years-row">` + perYear.map(([y, k], i) => `<button type="button" class="years-stop" data-i="${i}" title="keep ${y} alone"><span class="years-n">${k}</span><span class="years-bar" style="height:${Math.max(3, Math.round(44 * k / max))}px"></span><span class="years-y">${y}</span></button>`).join("") + `</div>`
    + `<div class="years-track"><span class="years-rail"></span><span class="years-fill"></span>`
    + `<input type="range" class="years-end from" min="0" max="${n}" step="1" value="${a0}" aria-label="first year shown">`
    + `<input type="range" class="years-end to" min="0" max="${n}" step="1" value="${b0}" aria-label="last year shown"></div>`
    + `<p class="muted small years-say"></p>`;
  const from = box.querySelector(".from"), to = box.querySelector(".to"), fill = box.querySelector(".years-fill"), say = box.querySelector(".years-say");
  const paint = () => {
    const a = +from.value, b = +to.value, all = a === 0 && b === n;
    fill.style.left = `${(100 * a) / n}%`; fill.style.width = `${(100 * (b - a)) / n}%`;
    box.querySelectorAll(".years-stop").forEach((el) => el.classList.toggle("on", +el.dataset.i >= a && +el.dataset.i < b));
    from.setAttribute("aria-valuetext", String(ys[a])); to.setAttribute("aria-valuetext", String(ys[b - 1]));
    say.innerHTML = all ? `All <b>${total}</b> studies, ${ys[0]} to ${ys[n - 1]}. Pull either end of the bar inward to narrow the years, or click a year.`
      : `<b>${studiesIn(ys[a], ys[b - 1])}</b> ${studiesIn(ys[a], ys[b - 1]) === 1 ? "study" : "studies"} published ${b - a === 1 ? `in ${ys[a]}` : `from ${ys[a]} to ${ys[b - 1]}`}. <button type="button" class="more-btn years-all">show every year</button>`;
    const reset = say.querySelector(".years-all"); if (reset) reset.addEventListener("click", () => commit(0, n));
  };
  const commit = (a, b, focus) => { matrixYears = a === 0 && b === n ? null : [ys[a], ys[b - 1]]; yearsFocus = focus || null; again(); };
  from.addEventListener("input", () => { if (+from.value > +to.value - 1) from.value = +to.value - 1; paint(); });
  to.addEventListener("input", () => { if (+to.value < +from.value + 1) to.value = +from.value + 1; paint(); });
  from.addEventListener("change", () => commit(+from.value, +to.value, "from"));
  to.addEventListener("change", () => commit(+from.value, +to.value, "to"));
  box.querySelectorAll(".years-stop").forEach((el) => el.addEventListener("click", () => { const i = +el.dataset.i; if (a0 === i && b0 === i + 1) commit(0, n); else commit(i, i + 1); }));
  paint();
  body.appendChild(box);
  if (yearsFocus) { const el = box.querySelector(`.years-end.${yearsFocus}`); yearsFocus = null; if (el) el.focus({ preventScroll: true }); }
}

// one bar per option: how many studies have a contrast row with that value, under the other filters;
// a click keeps only those studies in every figure, a second click releases
// the bar charts of "The corpus": studies per kind of sample and per research design. A category with fewer than
// two studies folds into Other. A click on a bar keeps only those studies in the other charts of this section; the sections
// below always show every study (the user, 25 Nov 2026).
export function drawBars(root, model, { tables, labelOf, state, view, onToggle }) {
  root.innerHTML = "";
  const specs = [
    { title: "Who did the tasks", field: "sample_population_type" },
    { title: "Expertise of the sample", field: "sample_expertise" },
    { title: "Research design", field: "research_design", study: true },          // clickable like the other two (the user, 29 Nov 2026)
  ];                                                                               // peer review is the inner circle of the chart below since 3 Dec 2026
  // the studies behind a bar, on hover (the bars said "hover" and carried only the browser's slow title: the user, 3 Dec 2026)
  let tip = document.querySelector(".ml-tip.bar-tip");
  if (!tip) { tip = document.createElement("div"); tip.className = "ml-tip bar-tip"; tip.style.display = "none"; tip.style.pointerEvents = "none"; document.body.appendChild(tip); }
  const showTip = (ev, d) => {
    const ps = [...d.papers].sort((x, y) => x.localeCompare(y));
    tip.innerHTML = `<div class="ml-title">${escHtml(d.label)}</div><div class="ml-vals">${d.n} ${d.n === 1 ? "study" : "studies"}</div>`
      + `<div class="ml-note">${escHtml(ps.slice(0, 14).join("; "))}${ps.length > 14 ? ` and ${ps.length - 14} more` : ""}</div><div class="ml-note" style="opacity:.75">Click the bar to keep only these studies in the chart below.</div>`;
    tip.style.display = "block";
    const w = tip.offsetWidth, h = tip.offsetHeight, x = Math.min(window.innerWidth - w - 8, ev.clientX + 14), y = ev.clientY + 16 + h > window.innerHeight ? ev.clientY - h - 10 : ev.clientY + 16;
    tip.style.left = `${Math.max(8, x)}px`; tip.style.top = `${Math.max(8, y)}px`;
  };
  const hideTip = () => { tip.style.display = "none"; };
  for (const sp of specs) { sp.card = document.createElement("div"); sp.card.className = "card"; root.appendChild(sp.card); }
  for (const sp of specs) {
    const body = block(sp.card, sp.title, (sp.field === "peer_reviewed" ? "Studies by where they appeared when the search was run: a journal article or a conference paper, or a working paper, preprint, report or thesis. "
      : sp.study ? "Studies by the design recorded for their main comparison. " : "Studies with at least one AI arm of this kind. ")
      + "A kind with fewer than two studies is counted under Other. Hover a bar for its studies. Click a bar to keep only those studies in the chart below and in the two charts beside this one; click again to release.");
    const rows = view(sp.field).rows.filter((d) => d.role !== "reference");
    const named = (v) => FIELDS[sp.field].name(v, tables, labelOf);
    const bars = studiesBy(rows, sp.field, ridOf(model));
    const data = bars.data.map((d) => ({ ...d, label: d.v === OTHER_BAR ? `Other (${d.codes.map(named).join(", ")})` : named(d.v) }));
    if (!data.length) { body.innerHTML = `<p class="muted small">Nothing recorded.</p>`; continue; }
    {
      const N = bars.studies, top = data.filter((d) => d.v !== OTHER_BAR).slice(0, 3).map((d) => `${lc(d.label)} (${d.n})`);
      findings(sp.card, `${sp.field === "sample_expertise" ? "By expertise in the task's domain" : sp.field === "research_design" ? "By research design" : sp.field === "peer_reviewed" ? "By where the study appeared" : "By who did the work"}, the most common ${sp.study ? "kinds" : "samples"} are ${andList(top)}, out of ${N} studies; a study counts under each kind its AI arms have.`,
        { key: `covered.${sp.field}`, data: { field: sp.field, studies: N, categories: data.map((d) => ({ value: d.v === OTHER_BAR ? "other" : d.v, label: d.label, studies: d.n, rids: d.rids })) } });
    }
    const sel = state.filters[sp.field];
    const isSel = (d) => sel != null && (Array.isArray(sel) ? d.v === OTHER_BAR : d.v === sel);
    const W = Math.min(520, widthOf(body)), left = Math.min(230, W * 0.56), rh = 26, H = data.length * rh + 24;
    const svg = svgIn(body, W, H, sp.title);
    const x = d3.scaleLinear().domain([0, d3.max(data, (d) => d.n)]).range([0, W - left - 36]);
    const row = svg.append("g").selectAll("g").data(data).join("g").attr("transform", (d, i) => `translate(0,${i * rh})`).style("cursor", "pointer");
    row.append("text").attr("class", "rowlabel").attr("x", 4).attr("y", rh / 2 + 4).style("font-weight", (d) => (isSel(d) ? "600" : null)).text((d) => (d.v === OTHER_BAR ? "Other" : d.label))
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 10 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    row.append("rect").attr("class", "mark").attr("x", left).attr("y", 5).attr("height", rh - 10).attr("rx", 3).attr("width", (d) => Math.max(2, x(d.n)))
      .attr("fill", (d) => (isSel(d) ? "var(--c1d)" : sel != null ? "var(--grey)" : "var(--c1)"));
    row.append("text").attr("class", "label").attr("x", (d) => left + Math.max(2, x(d.n)) + 6).attr("y", rh / 2 + 4).text((d) => d.n);
    row.append("rect").attr("x", 0).attr("y", 0).attr("width", W).attr("height", rh).attr("fill", "transparent");      // the whole row takes the pointer
    row.on("mouseenter", showTip).on("mousemove", showTip).on("mouseleave", hideTip);
    row.on("click", (ev, d) => { hideTip(); onToggle(sp.field, d.v === OTHER_BAR ? d.codes : d.v); });
  }
}
