// complexity-design.js — the figure "Complexity, research design and expertise" (the user, 3 Dec 2026): one block per research
// design, two columns for the less and the more complex half of the tasks. In each cell a square per task, coloured by the
// direction of the AI's effect on the chosen outcome, in a line for the tasks done by expert samples and one for the others;
// under them a mark per within-study comparison of lower- and higher-skilled workers, shaped by who gained more.
// The numbers are computed in ../calc/complexity-design.js.
import { svgIn, widthOf, esc, findings, legend, about } from "./shared.js";
import { DIR } from "./direction.js";
import { designComplexity, HALVES } from "../calc/complexity-design.js";

const d3 = window.d3;

const OUTCOMES = [["productivity_time", "Time saved"], ["productivity_quality", "Output quality"]];
const DIRS = [["better", DIR.improved.one, "Better (p < 0.05)"], ["mixed", DIR.null.one, "No clear or mixed effect"], ["worse", DIR.worse.one, "Worse (p < 0.05)"]];
const colourOf = Object.fromEntries(DIRS.map(([k, c]) => [k, c]));
const dirLabel = Object.fromEntries(DIRS.map(([k, , l]) => [k, l]));
const HALF_TITLE = { low: "Less complex half", high: "More complex half" };
const SKILL = {
  equalizing: { label: "lower-skilled gained more", shape: "circle", fill: "var(--stroke)" },
  experts: { label: "higher-skilled gained more", shape: "square", fill: "var(--stroke)" },
  null: { label: "no clear difference", shape: "circle", fill: "var(--paper)" },
  unclear: { label: "unclear", shape: "circle", fill: "var(--paper)" },
};
// the lines of a cell: the task's sample (expert, non-expert, not coded), then the within-study skill comparisons
const SUBROWS = [["expert", "Experts"], ["other", "Non-experts"], ["uncoded", "Not coded"], ["skill", "Skill split"]];
let outKind = "productivity_time";
// rows: one block over every design (complexity × expertise, the default) or one block per research design (the user, 3 Dec 2026)
let groupBy = "none";
const GROUPS = [["none", "Complexity × expertise"], ["design", "By research design"]];

export function drawComplexityDesign(root, opts) {
  const { cx, tasks, model, subgroups, tables, labelOf, tips, describeTask, labelName } = opts;
  root.innerHTML = "";
  const outName = OUTCOMES.find(([k]) => k === outKind)[1];
  const h = document.createElement("h3"); h.textContent = "Complexity, research design and expertise"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const ctl = document.createElement("div"); ctl.className = "ctlrow";
  ctl.innerHTML = `<span class="ctllab">Outcome</span><div class="controls">` + OUTCOMES.map(([k, t]) => `<button type="button" class="seg${k === outKind ? " on" : ""}" data-o="${k}">${esc(t)}</button>`).join("") + `</div>`
    + `<span class="ctllab">Rows</span><div class="controls">` + GROUPS.map(([k, t]) => `<button type="button" class="seg${k === groupBy ? " on" : ""}" data-g="${k}">${esc(t)}</button>`).join("") + `</div>`;
  body.appendChild(ctl);
  const redraw = () => drawComplexityDesign(root, opts);
  ctl.querySelectorAll("button[data-o]").forEach((b) => b.addEventListener("click", () => { outKind = b.dataset.o; redraw(); }));
  ctl.querySelectorAll("button[data-g]").forEach((b) => b.addEventListener("click", () => { groupBy = b.dataset.g; redraw(); }));

  const fig = designComplexity(model, tasks, subgroups, { outcome: outKind });
  if (!fig.units.length) { body.insertAdjacentHTML("beforeend", `<p class="muted small">No task with a complexity position has a tested headline estimate of ${esc(outName.toLowerCase())}.</p>`); return; }
  const designName = (k) => (k === "all" ? "All designs" : k === "randomized experiment" ? "Randomised, setting not coded" : String(labelOf(tables.results, "research_design", k) || k));

  // the layout: on a wide card the design's name stands left of its two cells; on a phone above them
  const W = Math.min(980, widthOf(body)), narrow = W < 640;
  const labelW = narrow ? 0 : 150, gap = 18, colW = (W - labelW - gap) / 2, subW = narrow ? 80 : 84;
  const S = 11, STEP = 14, perLine = Math.max(4, Math.floor((colW - subW - 6) / STEP));
  const lines = (n) => Math.max(1, Math.ceil(n / perLine));
  const itemsOf = (cell, k) => (k === "skill" ? cell.skill : cell[k]);
  const top = 34, designHead = narrow ? 22 : 0, pad = 8;
  const blocks = [];
  let y = top;
  for (const c of (groupBy === "design" ? fig.cells : [fig.all])) {
    const subs = SUBROWS.filter(([k]) => HALVES.some((hf) => itemsOf(c.halves[hf], k).length));
    const hs = subs.map(([k]) => Math.max(...HALVES.map((hf) => lines(itemsOf(c.halves[hf], k).length))) * STEP + 4);
    const height = Math.max(narrow ? 0 : 40, designHead + pad * 2 + hs.reduce((a, b) => a + b, 0));   // room for the name's two lines
    blocks.push({ c, subs, hs, y, height });
    y += height;
  }
  const H = y + 6;
  const svg = svgIn(body, W, H, `${outName} by research design and task complexity: ${fig.units.length} tasks`);
  const colX = (hf) => labelW + (hf === "low" ? 0 : colW + gap);
  // the column heads
  for (const hf of HALVES) {
    const n = fig.overall[hf].all.n;
    svg.append("text").attr("class", "cx-coltitle").attr("x", colX(hf) + 2).attr("y", 14).text(HALF_TITLE[hf]);
    svg.append("text").attr("class", "axistitle").attr("x", colX(hf) + 2).attr("y", 28).text(`${n} ${n === 1 ? "task" : "tasks"}`);
  }
  // the line between the halves; on a phone it stops at each design's name, which runs across both columns
  const midX = labelW + colW + gap / 2;
  const spans = narrow ? [[4, top - 4], ...blocks.map((b) => [b.y + designHead + 2, b.y + b.height])] : [[4, H - 4]];
  svg.append("g").selectAll("line").data(spans).join("line").attr("class", "cx-median").attr("x1", midX).attr("x2", midX).attr("y1", (s0) => s0[0]).attr("y2", (s0) => s0[1]);
  const squares = [], marks = [];
  blocks.forEach((b, i) => {
    if (i % 2 === 1) svg.append("rect").attr("x", 0).attr("width", W).attr("y", b.y).attr("height", b.height).attr("fill", "var(--surface-2)").lower();
    // a rule where the rows move to the next research design, as in the expertise figure
    if (i > 0) svg.append("line").attr("class", "group-rule").attr("x1", 0).attr("x2", W).attr("y1", b.y).attr("y2", b.y).attr("stroke", "var(--stroke)").attr("stroke-width", 1);
    const nTasks = HALVES.reduce((a, hf) => a + b.c.halves[hf].units.length, 0);
    const lab = svg.append("text").attr("class", "rowlabel").attr("x", 6).attr("y", b.y + (narrow ? 15 : pad + 10));
    lab.append("tspan").style("font-weight", "600").text(designName(b.c.design));
    if (narrow) lab.append("tspan").attr("class", "axistitle").attr("dx", 8).text(`${nTasks} ${nTasks === 1 ? "task" : "tasks"}`);
    else lab.append("tspan").attr("class", "axistitle").attr("x", 6).attr("dy", "1.35em").text(`${nTasks} ${nTasks === 1 ? "task" : "tasks"}`);
    let sy = b.y + designHead + pad;
    b.subs.forEach(([k, name], j) => {
      for (const hf of HALVES) {
        const x0 = colX(hf);
        svg.append("text").attr("class", "axistitle").attr("x", x0 + 2).attr("y", sy + S - 1).text(name);
        const items = itemsOf(b.c.halves[hf], k);
        if (!items.length) { svg.append("text").attr("class", "axistitle").attr("x", x0 + subW).attr("y", sy + S - 1).text("–"); continue; }
        const order = k === "skill" ? ["equalizing", "experts", "null", "unclear"] : DIRS.map(([d]) => d);
        const by = k === "skill" ? (s) => s.verdict : (u) => u.dir;
        items.slice().sort((a, z) => order.indexOf(by(a)) - order.indexOf(by(z)) || String(a.study).localeCompare(String(z.study))).forEach((it, n) => {
          const cx0 = x0 + subW + (n % perLine) * STEP, cy0 = sy + Math.floor(n / perLine) * STEP;
          (k === "skill" ? marks : squares).push({ it, x: cx0, y: cy0 });
        });
      }
      sy += b.hs[j];
    });
  });
  const sq = svg.append("g").selectAll("rect").data(squares).join("rect").attr("class", "mark")
    .attr("x", (m) => m.x).attr("y", (m) => m.y).attr("width", S).attr("height", S).attr("rx", 2)
    .attr("fill", (m) => colourOf[m.it.dir]).attr("stroke", "var(--stroke)").attr("stroke-width", 0.6);
  tips.mark(sq, (m) => {
    const u = m.it, d = describeTask(u, cx, labelName);
    d.values = [{ label: "research design", text: designName(u.design) }, { label: "complexity, mean", text: `${u.mean > 0 ? "+" : ""}${u.mean.toFixed(2)} (${u.half === "high" ? "more" : "less"} complex half)` },
      { label: "sample", text: u.sample === "a" ? "expert" : u.sample === "b" ? "novice, intermediate or mixed" : "not coded" },
      { label: outName.toLowerCase(), text: `${dirLabel[u.dir]}: ${u.nb} better, ${u.nw} worse of ${u.n} tested` }];
    d.rows = u.rows.slice(0, 6).map((r) => ({ unit: "results", row: r.i, study: u.study }));
    d.columns = [{ column: "effect_value", label: "reported effect" }, { column: "p_value", label: "p" }];
    return d;
  });
  const sk = svg.append("g").selectAll("g").data(marks).join("g").attr("class", "mark");
  sk.each(function (m) {
    const g = d3.select(this), st = SKILL[m.it.verdict] || SKILL.unclear;
    (st.shape === "square" ? g.append("rect").attr("x", m.x + 0.5).attr("y", m.y + 0.5).attr("width", S - 1).attr("height", S - 1).attr("rx", 1)
      : g.append("circle").attr("cx", m.x + S / 2).attr("cy", m.y + S / 2).attr("r", S / 2 - 0.5))
      .attr("fill", st.fill).attr("stroke", "var(--stroke)").attr("stroke-width", 1.2);
  });
  tips.mark(sk, (m) => {
    const s = m.it, st = SKILL[s.verdict] || SKILL.unclear;
    return {
      title: `${s.study} · ${s.task.name}`,
      subtitle: `${designName(s.design)} · ${s.half === "high" ? "more" : "less"} complex half`,
      values: [{ label: "measure", text: s.measure }, { label: s.source === "paired" ? "lower vs higher" : "interaction", text: s.detail }, { label: "groups", text: s.note }, { label: "verdict", text: st.label }],
      rows: (s.source === "paired" ? [s.lowD, s.highD] : [s.d]).map((r) => ({ unit: "results", row: r.i, study: s.study })),
      columns: [{ column: "effect_value", label: "reported effect" }, { column: "p_value", label: "p" }],
    };
  });

  legend(root, DIRS.map(([, c, l]) => ({ label: l, colour: c })));
  const lg = legend(root, [{ label: "lower-skilled gained more", colour: "var(--stroke)", round: true }, { label: "higher-skilled gained more", colour: "var(--stroke)" }, { label: "no clear difference", hollow: true, round: true }]);
  lg.classList.add("cx-skill-legend");

  // the paragraph: experts against the others in each half, then the within-study comparisons in each half
  const o = fig.overall, pc = (t) => (t.n ? `${t.better} of ${t.n}` : "none");
  const sk2 = (hf) => { const s = o[hf].skill; return s.n ? `${s.equalizing} lower-skilled, ${s.experts} higher-skilled${s.similar ? `, ${s.similar} no clear difference` : ""}` : "none"; };
  const text = `<b>${fig.units.length}</b> of the ${tasks.length} tasks with a complexity position have a tested headline estimate of ${esc(outName.toLowerCase())}. `
    + `In the more complex half, ${pc(o.high.expert)} tasks done by expert samples and ${pc(o.high.other)} done by non-expert samples were better with the AI; `
    + `in the less complex half, ${pc(o.low.expert)} and ${pc(o.low.other)}. `
    + `Where a study splits its own sample by skill (${fig.skill.length} ${fig.skill.length === 1 ? "comparison" : "comparisons"}), the group that gained more was, in the more complex half: ${sk2("high")}; in the less complex half: ${sk2("low")}.`;
  findings(root, text + " A description of the papers' estimates, not a test: designs, samples and complexity go together, so the cells do not separate them.",
    { key: "complexity.design", data: { outcome: outKind, tasks: fig.units.length, cut: Math.round(100 * fig.cut) / 100, overall: o,
      by_design: fig.cells.map((c) => ({ design: c.design, ...Object.fromEntries(HALVES.map((hf) => [hf, { tasks: c.halves[hf].units.length, better: c.halves[hf].units.filter((u) => u.dir === "better").length, skill_comparisons: c.halves[hf].skill.length }])) })) } });
  about(root, `Each square is a task with a complexity position. The two columns are the less and the more complex half of the ${tasks.length} tasks by the mean of the four dimensions (the cut is the median, ${fig.cut > 0 ? "+" : ""}${fig.cut.toFixed(2)}, the same for both outcomes). `
    + `A square's colour is the direction of the AI's effect on ${outName.toLowerCase()} from the task's headline estimates, AI against no AI: better when every tested estimate is significantly better (p < 0.05), worse when every one is significantly worse, otherwise no clear or mixed. `
    + `By default the rows hold every task together; "By research design" splits them into one block per design. `
    + `The squares are sorted into lines by the task's sample: expert, non-expert (novice, intermediate or mixed), or not coded. This compares different studies, not experts and novices doing the same task. `
    + `The round and square marks are that comparison within a study: a study that reports the effect for a lower- and a higher-skilled part of its own sample, or the difference between them, one per study and outcome as in "Who benefits". A filled circle means the lower-skilled gained more, a filled square the higher-skilled, a hollow circle no clear difference. `
    + `Hover a mark for the task and the estimates behind it.`);
}
