// coverage.js — what the evidence covers: a task × AI-role matrix and two small bar charts over the arms.
// Free terms (a value the taxonomy's option list does not carry, written as "other: …") fold into one
// "other" row or column; the tooltip names the terms behind it.
import { svgIn, widthOf, block, legend, describeCount } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;
const optionSet = (table, column) => new Set(((table && table.col(column) && table.col(column).options) || []).map((o) => o.value || o.code));

export function drawMatrix(root, model, { tips, tables, labelOf }) {
  root.innerHTML = "";
  const state = { by: "estimates" };
  const body0 = block(root, "Tasks and the role the AI played", "Dot size: the number of main estimates, or of studies, for arms with that AI role on tasks of that label. Terms outside the taxonomy's lists are gathered under “other”. Hover for the papers.");
  const ctl = document.createElement("div"); ctl.className = "controls";
  ctl.innerHTML = `<button class="seg on" data-by="estimates">main estimates</button><button class="seg" data-by="studies">studies</button>`;
  body0.appendChild(ctl);
  const body = document.createElement("div"); body.style.overflowX = "auto"; body0.appendChild(body);
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.by = b.dataset.by; ctl.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); draw(); }));
  draw();
  function draw() {
  body.innerHTML = "";
  const taskOpts = optionSet(tables.entries, "task_label"), roleOpts = optionSet(tables.arms, "ai_role");
  const fold = (v, opts) => (v && opts.has(v) ? v : "other");
  const cells = new Map();
  for (const d of model.rows) {
    if (d.role !== "main" || !d.arm) continue;
    const roleRaw = code(d.arm.get("ai_role")) || "none", taskRaw = d.taskLabel || "other";
    const role = fold(roleRaw, roleOpts), task = fold(taskRaw, taskOpts);
    const k = `${task}|${role}`;
    if (!cells.has(k)) cells.set(k, { task, role, n: 0, papers: new Set(), arms: new Map(), terms: new Set() });
    const c = cells.get(k); c.n++; c.papers.add(d.study); c.arms.set(`${d.rec.id}|${d.arm.get("arm_id")}`, d.arm);
    if (task === "other" && taskRaw !== "other") c.terms.add(`task: ${taskRaw}`);
    if (role === "other" && roleRaw !== "other") c.terms.add(`role: ${roleRaw}`);
  }
  for (const c of cells.values()) c.v = state.by === "studies" ? c.papers.size : c.n;
  const total = (f, v) => d3.sum([...cells.values()].filter((c) => c[f] === v), (c) => c.v);
  const last = (a, b, f) => (a === "other") - (b === "other") || total(f, b) - total(f, a);     // "other" last, then by count
  const tasks = [...new Set([...cells.values()].map((c) => c.task))].sort((a, b) => last(a, b, "task"));
  const roles = [...new Set([...cells.values()].map((c) => c.role))].sort((a, b) => last(a, b, "role"));
  const W = Math.min(900, widthOf(body)), left = Math.min(220, W * 0.3), top = 64, cw = Math.min(170, Math.max(84, (W - left - 10) / Math.max(1, roles.length))), rh = 40;
  const H = top + tasks.length * rh + 10;
  const svg = svgIn(body, Math.max(W, left + roles.length * cw + 10), H, "tasks by AI role");
  const x = (r) => left + roles.indexOf(r) * cw + cw / 2, y = (t) => top + tasks.indexOf(t) * rh + rh / 2;
  const rmax = Math.min(16, rh / 2 - 3), size = d3.scaleSqrt().domain([0, d3.max([...cells.values()], (c) => c.v) || 1]).range([3, rmax]);
  const name = (table, column, v) => (v === "other" ? "other" : labelOf(table, column, v));
  svg.append("g").selectAll("line").data(tasks).join("line").attr("class", "grid").attr("x1", left - 4).attr("x2", W).attr("y1", (t) => y(t) + rh / 2).attr("y2", (t) => y(t) + rh / 2);
  const wrap = (s, max) => { const out = [], words = s.split(" "); let line = ""; for (const w of words) { if ((line + " " + w).trim().length > max && line) { out.push(line); line = w; } else line = (line + " " + w).trim(); } if (line) out.push(line); return out.slice(0, 3); };
  svg.append("g").selectAll("text").data(roles).join("text").attr("class", "label").attr("x", x).attr("y", top - 12).attr("text-anchor", "middle")
    .each(function (r) { const t = d3.select(this), lines = wrap(name(tables.arms, "ai_role", r), Math.max(10, cw / 7)); lines.forEach((l, i) => t.append("tspan").attr("x", x(r)).attr("dy", i === 0 ? `${-(lines.length - 1) * 1.15}em` : "1.15em").text(l)); });
  svg.append("g").selectAll("text").data(tasks).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (t) => y(t) + 4).text((t) => name(tables.entries, "task_label", t))
    .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 12 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
  const dots = svg.append("g").selectAll("circle").data([...cells.values()]).join("circle").attr("class", "mark")
    .attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.v)).attr("fill", "var(--c1)");
  svg.append("g").selectAll("text").data([...cells.values()].filter((c) => size(c.v) >= 9)).join("text").attr("class", "label").attr("x", (c) => x(c.role)).attr("y", (c) => y(c.task) + 4).attr("text-anchor", "middle").style("pointer-events", "none").text((c) => c.v);
  tips.mark(dots, (c) => {
    const d = describeCount(`${name(tables.entries, "task_label", c.task)} · ${name(tables.arms, "ai_role", c.role)}`, state.by === "studies" ? "studies" : "main estimates", c.v, [...c.papers],
      [...c.arms.values()].slice(0, 3).map((a) => ({ unit: "arms", row: a.i })), [{ column: "ai_role", label: "AI role", value: c.role }, { column: "ai_model", label: "AI model", value: null }]);
    if (c.terms.size) d.note = `Terms: ${[...c.terms].join("; ")}. ${d.note || ""}`;
    return d;
  });
  legend(body, [{ label: state.by === "studies" ? "number of studies (area)" : "number of main estimates (area)", colour: "var(--c1)", round: true }]);
  }
}

// one bar per option: how many papers have at least one arm with that value
export function drawBars(root, model, { tips, tables, labelOf }) {
  root.innerHTML = "";
  const specs = [
    { title: "Who did the tasks", field: "sample_population_type" },
    { title: "Expertise of the sample", field: "sample_expertise" },
  ];
  for (const sp of specs) { sp.card = document.createElement("div"); sp.card.className = "card"; root.appendChild(sp.card); }   // all cards first: the grid sets their width
  for (const sp of specs) {
    const body = block(sp.card, sp.title, "Papers with at least one arm of this kind.");
    const groups = new Map();
    for (const a of tables.arms.rows) {
      const v = code(a.get(sp.field)); if (!v) continue;
      if (!groups.has(v)) groups.set(v, { papers: new Set(), rows: [] });
      const g = groups.get(v); g.papers.add(a.get("_study")); if (g.rows.length < 3) g.rows.push({ unit: "arms", row: a.i });
    }
    const data = [...groups.entries()].map(([v, g]) => ({ v, n: g.papers.size, g })).sort((a, b) => b.n - a.n);
    if (!data.length) { body.innerHTML = `<p class="muted small">Nothing recorded.</p>`; continue; }
    const W = Math.min(520, widthOf(body)), left = Math.min(230, W * 0.56), rh = 26, H = data.length * rh + 24;
    const svg = svgIn(body, W, H, sp.title);
    const x = d3.scaleLinear().domain([0, d3.max(data, (d) => d.n)]).range([0, W - left - 36]);
    const row = svg.append("g").selectAll("g").data(data).join("g").attr("transform", (d, i) => `translate(0,${i * rh})`);
    row.append("text").attr("class", "rowlabel").attr("x", 4).attr("y", rh / 2 + 4).text((d) => labelOf(tables.arms, sp.field, d.v))
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 10 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    const bars = row.append("rect").attr("class", "mark").attr("x", left).attr("y", 5).attr("height", rh - 10).attr("rx", 3).attr("width", (d) => Math.max(2, x(d.n))).attr("fill", "var(--c1)");
    row.append("text").attr("class", "label").attr("x", (d) => left + Math.max(2, x(d.n)) + 6).attr("y", rh / 2 + 4).text((d) => d.n);
    tips.mark(bars, (d) => describeCount(`${sp.title}: ${labelOf(tables.arms, sp.field, d.v)}`, "papers", d.n, [...d.g.papers], d.g.rows, [{ column: sp.field, label: sp.title, value: d.v }]));
  }
}
