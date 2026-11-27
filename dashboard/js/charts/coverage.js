// coverage.js — what the evidence covers: a task × AI-role matrix (two circles per cell: tasks with a main
// estimate there, and studies) and two bar charts over the arms whose bars filter the page. Free terms
// (values the taxonomy's option lists do not carry, written "other: …") fold into one "other" row or column.
import { acronyms, tailRank, svgIn, widthOf, block, legend, describeCount, summarizeList, esc, findings, andList, lc, ridOf } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;
const optionSet = (table, column) => new Set(((table && table.col(column) && table.col(column).options) || []).map((o) => o.value || o.code));

// the fields a figure can filter on: how a contrast row carries them, and how a value is named
export const FIELDS = {
  task_label: { label: "Task", of: (d) => d.taskLabel || "other", name: (v, tables, labelOf) => labelOf(tables.entries, "task_label", v) },
  ai_role: { label: "AI role", of: (d) => (d.arm ? code(d.arm.get("ai_role")) || "none" : "none"), name: (v, tables, labelOf) => labelOf(tables.arms, "ai_role", v) },
  sample_population_type: { label: "Who did the tasks", of: (d) => (d.arm ? code(d.arm.get("sample_population_type")) : ""), name: (v, tables, labelOf) => labelOf(tables.arms, "sample_population_type", v) },
  sample_expertise: { label: "Expertise", of: (d) => (d.arm ? code(d.arm.get("sample_expertise")) : ""), name: (v, tables, labelOf) => labelOf(tables.arms, "sample_expertise", v) },
  // study-level fields (the sidecar's study record, on every row as d.fields) and the arm's agentic flag (the user, 25 Nov 2026)
  research_design: { label: "Research design", level: "study", of: (d) => code(fv((d.fields || {}).research_design)) || "", name: (v) => pretty(v) },
  scale: { label: "Scale", level: "study", of: (d) => code(fv((d.fields || {}).scale)) || "", name: (v) => pretty(v) },
  is_agentic: { label: "Agentic AI", of: (d) => (d.arm ? (fv(d.arm.get("is_agentic")) === true ? "agentic" : "not agentic") : ""), name: (v) => v },
};
const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);
const pretty = (v) => acronyms(String(v || "").replace(/^other:\s*/, "other: ").replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase()));

let matrixExpanded = false;

export function drawMatrix(root, model, opts) {
  const { tips, tables, labelOf } = opts;
  root.innerHTML = "";
  const taskOpts = optionSet(tables.entries, "task_label"), roleOpts = optionSet(tables.arms, "ai_role");
  const fold = (v, optSet) => (v && optSet.has(v) ? v : "other");
  const rid = ridOf(model);
  const cells = new Map();
  for (const d of model.rows) {
    if (d.role !== "main" || !d.arm || d.subgroupRow) continue;
    const roleRaw = FIELDS.ai_role.of(d), taskRaw = d.taskLabel || "other";
    const role = fold(roleRaw, roleOpts), task = fold(taskRaw, taskOpts);
    const k = `${task}|${role}`;
    if (!cells.has(k)) cells.set(k, { task, role, tasks: new Set(), taskNames: new Set(), papers: new Set(), rids: new Set(), arms: new Map(), armStudy: new Map(), terms: new Set() });
    const c = cells.get(k); c.tasks.add(`${d.rec.id}|${d.task}`); if (d.taskName) c.taskNames.add(d.taskName); c.papers.add(d.study); c.arms.set(`${d.rec.id}|${d.arm.get("arm_id")}`, d.arm); c.armStudy.set(`${d.rec.id}|${d.arm.get("arm_id")}`, d.study);
    if (rid(d)) c.rids.add(rid(d));
    if (task === "other" && taskRaw !== "other") c.terms.add(`task: ${taskRaw}`);
    if (role === "other" && roleRaw !== "other") c.terms.add(`role: ${roleRaw}`);
  }
  const papersByTask = new Map();
  for (const c of cells.values()) {
    c.nt = c.tasks.size; c.ns = c.papers.size;
    if (!papersByTask.has(c.task)) papersByTask.set(c.task, new Set());
    for (const p of c.papers) papersByTask.get(c.task).add(p);
  }
  const taskTotal = (v) => d3.sum([...cells.values()].filter((c) => c.task === v), (c) => c.nt);
  const roleTotal = (v) => d3.sum([...cells.values()].filter((c) => c.role === v), (c) => c.nt);
  const allTasks = [...papersByTask.keys()].sort((a, b) =>
    tailRank(a) - tailRank(b)
    || papersByTask.get(b).size - papersByTask.get(a).size
    || taskTotal(b) - taskTotal(a)
  );
  const roles = [...new Set([...cells.values()].map((c) => c.role))].sort((a, b) => (a === "other") - (b === "other") || roleTotal(b) - roleTotal(a));

  // the labels fold beyond the tenth into Other; bundles, general work and entries that are no task keep their own rows at the
  // bottom (the user, 27 Nov 2026)
  const namedTasks = allTasks.filter((t) => tailRank(t) === 0);
  const groupTasks = allTasks.filter((t) => tailRank(t) > 0 && t !== "other");
  const canCollapse = namedTasks.length > 10;
  const collapsed = canCollapse && !matrixExpanded;
  const top10 = namedTasks.slice(0, 10);
  const restTasks = allTasks.filter((t) => !top10.includes(t) && !groupTasks.includes(t));

  const caption = collapsed
    ? "Top 10 task types ranked by number of studies, with the rest grouped under Other. Each row shows how many studies cover that task type; circles show the split of tasks with a main estimate across AI roles. Hover any circle for the papers."
    : "All task types ranked by number of studies. Each row shows how many studies cover that task type; circles show the split of tasks with a main estimate across AI roles. Hover any circle for the papers.";
  const body = block(root, "Tasks and the role the AI played", caption);
  body.style.overflowX = "auto";
  if (!allTasks.length) { body.innerHTML = `<p class="muted small">No main estimates under the current filter.</p>`; return; }
  {
    const taskKeys = new Set([...cells.values()].flatMap((c) => [...c.tasks])), studies = new Set([...cells.values()].flatMap((c) => [...c.papers]));
    const topTasks = allTasks.filter((t) => t !== "other").slice(0, 3).map((t) => `${lc(labelOf(tables.entries, "task_label", t))} (${papersByTask.get(t).size} studies)`);
    const byRole = roles.filter((r) => r !== "other" && r !== "none").map((r) => ({ r, n: new Set([...cells.values()].filter((c) => c.role === r).flatMap((c) => [...c.tasks])).size })).sort((a, b) => b.n - a.n);
    findings(root, `The <b>${studies.size} studies</b> report main estimates for ${taskKeys.size} tasks. The most-studied kinds of task are ${andList(topTasks)}.`
      + (byRole.length ? ` The most common role of the AI is ${lc(labelOf(tables.arms, "ai_role", byRole[0].r))} (${byRole[0].n} of the ${taskKeys.size} tasks)${byRole[1] ? `, followed by ${lc(labelOf(tables.arms, "ai_role", byRole[1].r))} (${byRole[1].n})` : ""}.` : ""),
    { key: "covered.tasks_roles", data: {
      studies: studies.size, tasks: taskKeys.size,
      by_task_type: allTasks.map((t) => { const cs = [...cells.values()].filter((c) => c.task === t); return { task_type: t, label: labelOf(tables.entries, "task_label", t), studies: papersByTask.get(t).size, tasks: taskTotal(t),
        tasks_by_ai_role: Object.fromEntries(roles.map((r) => [r, (cells.get(`${t}|${r}`) || { nt: 0 }).nt]).filter(([, n]) => n)), rids: [...new Set(cs.flatMap((c) => [...c.rids]))] }; }),
      by_ai_role: roles.map((r) => ({ ai_role: r, label: labelOf(tables.arms, "ai_role", r), tasks: roleTotal(r), studies: new Set([...cells.values()].filter((c) => c.role === r).flatMap((c) => [...c.papers])).size })),
    } });
  }

  const OTHER_KEY = "__other_collapsed__";
  let tasks = allTasks;
  let vals = [...cells.values()];
  const rowStudies = new Map([...papersByTask.entries()].map(([k, s]) => [k, s.size]));

  if (collapsed) {
    tasks = [...top10, ...(restTasks.length ? [OTHER_KEY] : []), ...groupTasks];
    const restSet = new Set(restTasks);
    const otherPapers = new Set();
    for (const t of restTasks) for (const p of papersByTask.get(t)) otherPapers.add(p);
    rowStudies.set(OTHER_KEY, otherPapers.size);
    const agg = new Map();
    const kept = [];
    for (const c of cells.values()) {
      if (!restSet.has(c.task)) { kept.push(c); continue; }
      if (!agg.has(c.role)) agg.set(c.role, { task: OTHER_KEY, role: c.role, tasks: new Set(), taskNames: new Set(), papers: new Set(), arms: new Map(), armStudy: new Map(), terms: new Set() });
      const a = agg.get(c.role);
      for (const tk of c.tasks) a.tasks.add(tk);
      for (const tn of c.taskNames) a.taskNames.add(tn);
      for (const p of c.papers) a.papers.add(p);
      for (const [ak, av] of c.arms) a.arms.set(ak, av);
      for (const [ak, av] of c.armStudy) a.armStudy.set(ak, av);
      for (const tm of c.terms) a.terms.add(tm);
    }
    for (const a of agg.values()) { a.nt = a.tasks.size; a.ns = a.papers.size; }
    vals = kept.concat([...agg.values()]);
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
    d.values = [{ label: "tasks", value: c.nt }, { label: "studies", value: c.ns }];
    const parts = [];
    if (c.task === OTHER_KEY) parts.push(`Combines ${restTasks.length} other task types. Click “Other” or the button below to expand.`);
    if (c.taskNames.size) parts.push(`Tasks studied: ${summarizeList([...c.taskNames], 6)}`);
    if (c.papers.size) parts.push(`Studies: ${summarizeList([...c.papers], 6)}`);
    if (c.terms.size) parts.push(`Terms: ${[...c.terms].join("; ")}`);
    d.note = parts.join("\n");
    return d;
  };
  const circles = svg.append("g").selectAll("circle").data(vals).join("circle").attr("class", "mark").attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.nt)).attr("fill", "var(--c4)").attr("fill-opacity", 0.85);
  svg.append("g").selectAll("text").data(vals).join("text").attr("class", "label").attr("x", (c) => x(c.role) + size(c.nt) + 4).attr("y", (c) => y(c.task) + 4).style("pointer-events", "none").style("font-size", "11px").text((c) => `${c.nt}`);
  tips.mark(circles, (c) => describe(c));

  if (canCollapse) {
    const ctl = document.createElement("div"); ctl.className = "controls"; ctl.style.marginTop = "10px"; ctl.style.marginBottom = "4px";
    const btn = document.createElement("button"); btn.className = "seg"; btn.type = "button";
    btn.textContent = collapsed ? "Show more task types" : "Show fewer task types";
    btn.addEventListener("click", () => { matrixExpanded = !matrixExpanded; drawMatrix(root, model, opts); });
    ctl.appendChild(btn);
    body.appendChild(ctl);
  }
  legend(body, [{ label: "tasks with a main estimate (area)", colour: "var(--c4)", round: true }]);
}

// one bar per option: how many studies have a contrast row with that value, under the other filters;
// a click keeps only those studies in every figure, a second click releases
// the bar charts of "The corpus": studies per kind of sample and per research design. A category with fewer than
// two studies folds into Other. A click on a bar keeps only those studies in the other charts of this section; the sections
// below always show every study (the user, 25 Nov 2026).
const OTHER_BAR = "__other__";
export function drawBars(root, model, { tables, labelOf, state, view, onToggle }) {
  root.innerHTML = "";
  const specs = [
    { title: "Who did the tasks", field: "sample_population_type" },
    { title: "Expertise of the sample", field: "sample_expertise" },
    { title: "Research design", field: "research_design", study: true, alone: true },
  ];
  for (const sp of specs) { sp.card = document.createElement("div"); sp.card.className = "card"; root.appendChild(sp.card); }
  for (const sp of specs) {
    const body = block(sp.card, sp.title, (sp.study ? "Studies by the design recorded for their main comparison. " : "Studies with at least one AI arm of this kind. ")
      + "A kind with fewer than two studies is counted under Other." + (sp.alone ? "" : ` Click a bar to keep only those studies in the chart beside it (${sp.field === "sample_expertise" ? "who did the tasks" : "expertise"}); click again to release.`));
    const rows = (sp.alone ? model : view(sp.field)).rows.filter((d) => d.role !== "reference");          // research design: never filtered
    const rid = ridOf(model);
    const groups = new Map(), grids = new Map();
    for (const d of rows) {
      const v = FIELDS[sp.field].of(d); if (!v) continue;
      if (!groups.has(v)) { groups.set(v, new Set()); grids.set(v, new Set()); }
      groups.get(v).add(d.study); if (rid(d)) grids.get(v).add(rid(d));
    }
    const named = (v) => FIELDS[sp.field].name(v, tables, labelOf);
    let data = [...groups.entries()].map(([v, ps]) => ({ v, n: ps.size, papers: [...ps], label: named(v) }));
    const small = data.filter((d) => d.n < 2 || /^other\b/i.test(String(d.v)));
    if (small.length) {
      const ps = new Set(small.flatMap((d) => d.papers));
      data = data.filter((d) => !small.includes(d)).concat([{ v: OTHER_BAR, codes: small.map((d) => d.v), n: ps.size, papers: [...ps], label: `Other (${small.map((d) => d.label).join(", ")})` }]);
    }
    data.sort((a, b) => (a.v === OTHER_BAR) - (b.v === OTHER_BAR) || b.n - a.n);
    if (!data.length) { body.innerHTML = `<p class="muted small">Nothing recorded.</p>`; continue; }
    {
      const N = new Set(data.flatMap((d) => d.papers)).size, top = data.filter((d) => d.v !== OTHER_BAR).slice(0, 3).map((d) => `${lc(d.label)} (${d.n})`);
      findings(sp.card, `${sp.field === "sample_expertise" ? "By expertise in the task's domain" : sp.field === "research_design" ? "By research design" : "By who did the work"}, the most common ${sp.study ? "kinds" : "samples"} are ${andList(top)}, out of ${N} studies; a study counts under each kind its AI arms have.`,
        { key: `covered.${sp.field}`, data: { field: sp.field, studies: N, categories: data.map((d) => ({ value: d.v === OTHER_BAR ? "other" : d.v, label: d.label, studies: d.n, rids: d.v === OTHER_BAR ? [] : [...(grids.get(d.v) || [])] })) } });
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
    row.append("title").text((d) => `${d.label}: ${d.n} stud${d.n === 1 ? "y" : "ies"} — ${d.papers.join("; ")}`);
    if (!sp.alone) row.on("click", (ev, d) => onToggle(sp.field, d.v === OTHER_BAR ? d.codes : d.v)); else row.style("cursor", null);
  }
}
