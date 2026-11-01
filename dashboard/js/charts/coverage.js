// coverage.js — what the evidence covers: a task × AI-role matrix (two circles per cell: tasks with a main
// estimate there, and studies) and two bar charts over the arms whose bars filter the page. Free terms
// (values the taxonomy's option lists do not carry, written "other: …") fold into one "other" row or column.
import { svgIn, widthOf, block, legend, describeCount, esc } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;
const optionSet = (table, column) => new Set(((table && table.col(column) && table.col(column).options) || []).map((o) => o.value || o.code));

// the fields a figure can filter on: how a contrast row carries them, and how a value is named
export const FIELDS = {
  task_label: { label: "Task", of: (d) => d.taskLabel || "other", name: (v, tables, labelOf) => labelOf(tables.entries, "task_label", v) },
  ai_role: { label: "AI role", of: (d) => (d.arm ? code(d.arm.get("ai_role")) || "none" : "none"), name: (v, tables, labelOf) => labelOf(tables.arms, "ai_role", v) },
  sample_population_type: { label: "Who did the tasks", of: (d) => (d.arm ? code(d.arm.get("sample_population_type")) : ""), name: (v, tables, labelOf) => labelOf(tables.arms, "sample_population_type", v) },
  sample_expertise: { label: "Expertise", of: (d) => (d.arm ? code(d.arm.get("sample_expertise")) : ""), name: (v, tables, labelOf) => labelOf(tables.arms, "sample_expertise", v) },
};

export function drawMatrix(root, model, { tips, tables, labelOf }) {
  root.innerHTML = "";
  const body = block(root, "Tasks and the role the AI played", "Two circles per cell: the larger, blue one counts the tasks (one per study and task) with a main estimate for an arm in that AI role; the smaller, pink one counts the studies. Terms outside the taxonomy's lists are gathered under “other”. Hover for the papers.");
  body.style.overflowX = "auto";
  const taskOpts = optionSet(tables.entries, "task_label"), roleOpts = optionSet(tables.arms, "ai_role");
  const fold = (v, opts) => (v && opts.has(v) ? v : "other");
  const cells = new Map();
  for (const d of model.rows) {
    if (d.role !== "main" || !d.arm || d.subgroupRow) continue;
    const roleRaw = FIELDS.ai_role.of(d), taskRaw = d.taskLabel || "other";
    const role = fold(roleRaw, roleOpts), task = fold(taskRaw, taskOpts);
    const k = `${task}|${role}`;
    if (!cells.has(k)) cells.set(k, { task, role, tasks: new Set(), papers: new Set(), arms: new Map(), terms: new Set() });
    const c = cells.get(k); c.tasks.add(`${d.rec.id}|${d.task}`); c.papers.add(d.study); c.arms.set(`${d.rec.id}|${d.arm.get("arm_id")}`, d.arm);
    if (task === "other" && taskRaw !== "other") c.terms.add(`task: ${taskRaw}`);
    if (role === "other" && roleRaw !== "other") c.terms.add(`role: ${roleRaw}`);
  }
  for (const c of cells.values()) { c.nt = c.tasks.size; c.ns = c.papers.size; }
  const total = (f, v) => d3.sum([...cells.values()].filter((c) => c[f] === v), (c) => c.nt);
  const last = (a, b, f) => (a === "other") - (b === "other") || total(f, b) - total(f, a);
  const tasks = [...new Set([...cells.values()].map((c) => c.task))].sort((a, b) => last(a, b, "task"));
  const roles = [...new Set([...cells.values()].map((c) => c.role))].sort((a, b) => last(a, b, "role"));
  if (!tasks.length) { body.innerHTML = `<p class="muted small">No main estimates under the current filter.</p>`; return; }
  const W = Math.min(900, widthOf(body)), left = Math.min(220, W * 0.3), top = 64, cw = Math.min(170, Math.max(84, (W - left - 10) / Math.max(1, roles.length))), rh = 42;
  const H = top + tasks.length * rh + 10;
  const svg = svgIn(body, Math.max(W, left + roles.length * cw + 10), H, "tasks by AI role");
  const x = (r) => left + roles.indexOf(r) * cw + cw / 2, y = (t) => top + tasks.indexOf(t) * rh + rh / 2;
  const rmax = Math.min(17, rh / 2 - 3), size = d3.scaleSqrt().domain([0, d3.max([...cells.values()], (c) => c.nt) || 1]).range([3, rmax]);
  const name = (table, column, v) => (v === "other" ? "other" : labelOf(table, column, v));
  svg.append("g").selectAll("line").data(tasks).join("line").attr("class", "grid").attr("x1", left - 4).attr("x2", W).attr("y1", (t) => y(t) + rh / 2).attr("y2", (t) => y(t) + rh / 2);
  const wrap = (s, max) => { const out = [], words = s.split(" "); let line = ""; for (const w of words) { if ((line + " " + w).trim().length > max && line) { out.push(line); line = w; } else line = (line + " " + w).trim(); } if (line) out.push(line); return out.slice(0, 3); };
  svg.append("g").selectAll("text").data(roles).join("text").attr("class", "label").attr("x", x).attr("y", top - 12).attr("text-anchor", "middle")
    .each(function (r) { const t = d3.select(this), lines = wrap(name(tables.arms, "ai_role", r), Math.max(10, cw / 7)); lines.forEach((l, i) => t.append("tspan").attr("x", x(r)).attr("dy", i === 0 ? `${-(lines.length - 1) * 1.15}em` : "1.15em").text(l)); });
  svg.append("g").selectAll("text").data(tasks).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (t) => y(t) + 4).text((t) => name(tables.entries, "task_label", t))
    .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 12 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
  const describe = (c, what, n) => {
    const d = describeCount(`${name(tables.entries, "task_label", c.task)} · ${name(tables.arms, "ai_role", c.role)}`, what, n, [...c.papers],
      [...c.arms.values()].slice(0, 3).map((a) => ({ unit: "arms", row: a.i })), [{ column: "ai_role", label: "AI role", value: c.role }, { column: "ai_model", label: "AI model", value: null }]);
    d.values = [{ label: "tasks", value: c.nt }, { label: "studies", value: c.ns }];
    if (c.terms.size) d.note = `Terms: ${[...c.terms].join("; ")}. ${d.note || ""}`;
    return d;
  };
  const vals = [...cells.values()];
  const big = svg.append("g").selectAll("circle").data(vals).join("circle").attr("class", "mark").attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.nt)).attr("fill", "var(--c1)").attr("fill-opacity", 0.75);
  const small = svg.append("g").selectAll("circle").data(vals).join("circle").attr("class", "mark").attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.ns)).attr("fill", "var(--c4)").attr("fill-opacity", 0.85);
  svg.append("g").selectAll("text").data(vals.filter((c) => size(c.nt) >= 11)).join("text").attr("class", "label").attr("x", (c) => x(c.role) + size(c.nt) + 3).attr("y", (c) => y(c.task) + 4).style("pointer-events", "none").style("font-size", "11px").text((c) => `${c.nt}·${c.ns}`);
  tips.mark(big, (c) => describe(c, "tasks", c.nt));
  tips.mark(small, (c) => describe(c, "studies", c.ns));
  legend(body, [{ label: "tasks with a main estimate (area)", colour: "var(--c1)", round: true }, { label: "studies (area)", colour: "var(--c4)", round: true }]);
}

// one bar per option: how many studies have a contrast row with that value, under the other filters;
// a click keeps only those studies in every figure, a second click releases
export function drawBars(root, model, { tables, labelOf, state, view, onToggle }) {
  root.innerHTML = "";
  const specs = [
    { title: "Who did the tasks", field: "sample_population_type" },
    { title: "Expertise of the sample", field: "sample_expertise" },
  ];
  for (const sp of specs) { sp.card = document.createElement("div"); sp.card.className = "card"; root.appendChild(sp.card); }
  for (const sp of specs) {
    const body = block(sp.card, sp.title, "Studies with at least one AI arm of this kind. Click a bar to keep only those studies in every figure on this page; click again to release.");
    const rows = view(sp.field).rows.filter((d) => d.role !== "reference");
    const groups = new Map();
    for (const d of rows) {
      const v = FIELDS[sp.field].of(d); if (!v) continue;
      if (!groups.has(v)) groups.set(v, new Set());
      groups.get(v).add(d.study);
    }
    const data = [...groups.entries()].map(([v, ps]) => ({ v, n: ps.size, papers: [...ps] })).sort((a, b) => b.n - a.n);
    if (!data.length) { body.innerHTML = `<p class="muted small">Nothing recorded.</p>`; continue; }
    const sel = state.filters[sp.field];
    const W = Math.min(520, widthOf(body)), left = Math.min(230, W * 0.56), rh = 26, H = data.length * rh + 24;
    const svg = svgIn(body, W, H, sp.title);
    const x = d3.scaleLinear().domain([0, d3.max(data, (d) => d.n)]).range([0, W - left - 36]);
    const row = svg.append("g").selectAll("g").data(data).join("g").attr("transform", (d, i) => `translate(0,${i * rh})`).style("cursor", "pointer");
    row.append("text").attr("class", "rowlabel").attr("x", 4).attr("y", rh / 2 + 4).style("font-weight", (d) => (d.v === sel ? "600" : null)).text((d) => labelOf(tables.arms, sp.field, d.v))
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 10 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    row.append("rect").attr("class", "mark").attr("x", left).attr("y", 5).attr("height", rh - 10).attr("rx", 3).attr("width", (d) => Math.max(2, x(d.n)))
      .attr("fill", (d) => (d.v === sel ? "var(--c1d)" : sel ? "var(--grey)" : "var(--c1)"));
    row.append("text").attr("class", "label").attr("x", (d) => left + Math.max(2, x(d.n)) + 6).attr("y", rh / 2 + 4).text((d) => d.n);
    row.append("title").text((d) => `${labelOf(tables.arms, sp.field, d.v)}: ${d.n} stud${d.n === 1 ? "y" : "ies"} — ${d.papers.join("; ")}`);
    row.on("click", (ev, d) => onToggle(sp.field, d.v));
  }
}
