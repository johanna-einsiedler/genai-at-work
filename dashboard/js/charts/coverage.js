// coverage.js — what the evidence covers: a task × AI-role matrix and four small bar charts.
import { svgIn, widthOf, block, legend, describeCount, esc } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;

export function drawMatrix(root, model, { tips, tables, labelOf }) {
  root.innerHTML = "";
  const body = block(root, "Tasks and the role the AI played", "Dot size: the number of main estimates for arms with that AI role on tasks of that label. Hover for the papers.");
  const cells = new Map();
  for (const d of model.rows) {
    if (d.role !== "main" || !d.arm) continue;
    const role = code(d.arm.get("ai_role")) || "none", task = d.taskLabel || "other";
    const k = `${task}|${role}`;
    if (!cells.has(k)) cells.set(k, { task, role, n: 0, papers: new Set(), arms: new Map() });
    const c = cells.get(k); c.n++; c.papers.add(d.study); c.arms.set(`${d.rec.id}|${d.arm.get("arm_id")}`, d.arm);
  }
  const tasks = [...new Set([...cells.values()].map((c) => c.task))].sort((a, b) => d3.sum([...cells.values()].filter((c) => c.task === b), (c) => c.n) - d3.sum([...cells.values()].filter((c) => c.task === a), (c) => c.n));
  const roles = [...new Set([...cells.values()].map((c) => c.role))].sort((a, b) => d3.sum([...cells.values()].filter((c) => c.role === b), (c) => c.n) - d3.sum([...cells.values()].filter((c) => c.role === a), (c) => c.n));
  const W = Math.min(900, widthOf(body)), left = Math.min(220, W * 0.3), top = 64, cw = Math.min(170, Math.max(90, (W - left - 10) / Math.max(1, roles.length))), rh = 40;
  const H = top + tasks.length * rh + 10;
  const svg = svgIn(body, W, H, "tasks by AI role");
  const x = (r) => left + roles.indexOf(r) * cw + cw / 2, y = (t) => top + tasks.indexOf(t) * rh + rh / 2;
  const rmax = Math.min(16, rh / 2 - 3), size = d3.scaleSqrt().domain([0, d3.max([...cells.values()], (c) => c.n) || 1]).range([3, rmax]);
  svg.append("g").selectAll("line").data(tasks).join("line").attr("class", "grid").attr("x1", left - 4).attr("x2", W).attr("y1", (t) => y(t) + rh / 2).attr("y2", (t) => y(t) + rh / 2);
  const wrap = (s, max) => { const out = [], words = s.split(" "); let line = ""; for (const w of words) { if ((line + " " + w).trim().length > max && line) { out.push(line); line = w; } else line = (line + " " + w).trim(); } if (line) out.push(line); return out.slice(0, 3); };
  svg.append("g").selectAll("text").data(roles).join("text").attr("class", "label").attr("x", x).attr("y", top - 12).attr("text-anchor", "middle")
    .each(function (r) { const t = d3.select(this), lines = wrap(labelOf(tables.arms, "ai_role", r), Math.max(10, cw / 7)); lines.forEach((l, i) => t.append("tspan").attr("x", x(r)).attr("dy", i === 0 ? `${-(lines.length - 1) * 1.15}em` : "1.15em").text(l)); });
  svg.append("g").selectAll("text").data(tasks).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (t) => y(t) + 4).text((t) => labelOf(tables.entries, "task_label", t));
  const dots = svg.append("g").selectAll("circle").data([...cells.values()]).join("circle").attr("class", "mark")
    .attr("cx", (c) => x(c.role)).attr("cy", (c) => y(c.task)).attr("r", (c) => size(c.n)).attr("fill", "var(--c1)");
  svg.append("g").selectAll("text").data([...cells.values()].filter((c) => size(c.n) >= 9)).join("text").attr("class", "label").attr("x", (c) => x(c.role)).attr("y", (c) => y(c.task) + 4).attr("text-anchor", "middle").style("pointer-events", "none").text((c) => c.n);
  tips.mark(dots, (c) => describeCount(`${labelOf(tables.entries, "task_label", c.task)} · ${labelOf(tables.arms, "ai_role", c.role)}`, "main estimates", c.n, [...c.papers],
    [...c.arms.values()].slice(0, 3).map((a) => ({ unit: "arms", row: a.i })), [{ column: "ai_role", label: "AI role", value: c.role }, { column: "ai_model", label: "AI model", value: null }]));
  legend(body, [{ label: "number of main estimates (area)", colour: "var(--c1)", round: true }]);
}

// one bar per option: how many papers have at least one unit with that value
export function drawBars(root, model, { tips, tables, labelOf, studies }) {
  root.innerHTML = "";
  const specs = [
    { title: "Research design", from: "studies", field: "research_design" },
    { title: "What the reference arm got", from: "arms", field: "control_type", only: (a) => a.get("is_baseline") === true },
    { title: "Who did the tasks", from: "arms", field: "sample_population_type" },
    { title: "Expertise of the sample", from: "arms", field: "sample_expertise" },
  ];
  for (const sp of specs) { sp.card = document.createElement("div"); sp.card.className = "card"; root.appendChild(sp.card); }   // all cards first: the grid sets their width
  for (const sp of specs) {
    const card = sp.card;
    const body = block(card, sp.title, sp.from === "studies" ? "Per paper. From the import files: these study-level fields are not part of the release yet." : "Papers with at least one arm of this kind.");
    const groups = new Map();                                     // option → {papers:Set, rows:[]}
    if (sp.from === "studies") {
      for (const p of model.papers) {
        const f = p.fields && p.fields[sp.field]; const v = f && f.value != null ? code(f.value) : null; if (!v) continue;
        if (!groups.has(v)) groups.set(v, { papers: new Set(), rows: [], quotes: [] });
        const g = groups.get(v); g.papers.add(p.study); if (f.quote) g.quotes.push(`${p.study}: “${f.quote.slice(0, 160)}${f.quote.length > 160 ? "…" : ""}” (p. ${f.page})`);
      }
    } else {
      for (const a of tables.arms.rows) {
        if (sp.only && !sp.only(a)) continue;
        const v = code(a.get(sp.field)); if (!v) continue;
        if (!groups.has(v)) groups.set(v, { papers: new Set(), rows: [], quotes: [] });
        const g = groups.get(v); g.papers.add(a.get("_study")); if (g.rows.length < 3) g.rows.push({ unit: "arms", row: a.i });
      }
    }
    const data = [...groups.entries()].map(([v, g]) => ({ v, n: g.papers.size, g })).sort((a, b) => b.n - a.n);
    if (!data.length) { body.innerHTML = `<p class="muted small">Nothing recorded.</p>`; continue; }
    const W = Math.min(520, widthOf(body)), left = Math.min(230, W * 0.56), rh = 26, H = data.length * rh + 24;
    const svg = svgIn(body, W, H, sp.title);
    const x = d3.scaleLinear().domain([0, d3.max(data, (d) => d.n)]).range([0, W - left - 36]);
    const row = svg.append("g").selectAll("g").data(data).join("g").attr("transform", (d, i) => `translate(0,${i * rh})`);
    row.append("text").attr("class", "rowlabel").attr("x", 4).attr("y", rh / 2 + 4).text((d) => labelOf(sp.from === "studies" ? null : tables.arms, sp.field, d.v, studies))
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 10 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    const bars = row.append("rect").attr("class", "mark").attr("x", left).attr("y", 5).attr("height", rh - 10).attr("rx", 3).attr("width", (d) => Math.max(2, x(d.n))).attr("fill", "var(--c1)");
    row.append("text").attr("class", "label").attr("x", (d) => left + Math.max(2, x(d.n)) + 6).attr("y", rh / 2 + 4).text((d) => d.n);
    tips.mark(bars, (d) => sp.from === "studies"
      ? { title: `${sp.title}: ${labelOf(null, sp.field, d.v, studies)}`, values: [{ label: "papers", value: d.n }], note: d.g.quotes.join(" · ") || `Papers: ${[...d.g.papers].join("; ")}` }
      : describeCount(`${sp.title}: ${labelOf(tables.arms, sp.field, d.v)}`, "papers", d.n, [...d.g.papers], d.g.rows, [{ column: sp.field, label: sp.title, value: d.v }]));
  }
}
