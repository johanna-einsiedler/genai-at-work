// complexity.js — the numbers of the figure "Task complexity and the effect of the AI": per task, the effect of the AI on one
// kind of outcome from the task's headline estimates (AI against no AI), set against the task's complexity position. The
// positions themselves come from data/<release>/complexity.json (scripts/dashboard/complexity_data.py, the pairwise ranking).
import { headlines, directionOf } from "./common.js";
import { modeRows } from "./percent.js";

const d3 = window.d3;
const fv = (x) => (x && typeof x === "object" ? x.value : x);

// A standardised difference (the estimate's g: reported, Hedges' g from both arms' means, SDs and n, or a regression coefficient
// in SD units) is used only from randomised and quasi-experiments whose unit of analysis is the individual (the user,
// 27 Nov 2026): aggregate outcomes have smaller SDs and look larger in SD units.
const gOf = (d) => (d.g && d.g.v != null ? d.g.v : null);
const EXPERIMENT = /rct$|quasi_experiment|randomized experiment/;
const individualExperiment = (d) => EXPERIMENT.test(String(fv((d.fields || {}).research_design) || "")) && String(fv((d.fields || {}).unit_of_analysis) || "") === "individual";

// tasks: the tasks with a complexity position ({ rid, task, … }); as: "pct" (the median of the task's headline estimates on the
// percent scale), "g" (the median standardised difference) or "direction" (better when every tested headline estimate is
// significantly better, worse when every one is significantly worse, otherwise mixed)
export function taskEffects(model, tasks, { outcome, as }) {
  const ridOf = new Map(model.papers.filter((p) => p.rid).map((p) => [p.title, p.rid]));
  const ofKind = model.rows.filter((d) => d.role !== "reference" && d.findingType === outcome);
  let rows, leftOut = [];
  if (as === "pct") rows = modeRows(model, "main").filter((d) => d.findingType === outcome);
  else if (as === "g") { const all = headlines(ofKind.filter((d) => gOf(d) != null)); leftOut = all.filter((d) => !individualExperiment(d)); rows = all.filter(individualExperiment); }
  else rows = headlines(ofKind.filter((d) => directionOf(d) !== null));
  const byTask = d3.group(rows, (d) => `${ridOf.get(d.title)}:${d.task}`);
  const units = [];
  for (const t of tasks) {
    const ds = byTask.get(`${t.rid}:${t.task}`) || [];
    if (as === "pct") {
      const ps = ds.filter((d) => d.pct);
      if (ps.length) units.push({ ...t, y: d3.median(ps, (d) => d.pct.v), n: ps.length, rows: ps });
    } else if (as === "g") {
      if (ds.length) units.push({ ...t, y: d3.median(ds, gOf), n: ds.length, rows: ds });
    } else {
      const tested = ds.filter((d) => ["improved", "null", "worse"].includes(directionOf(d)));
      if (!tested.length) continue;
      const cs = tested.map(directionOf);
      const dir = cs.every((c) => c === "improved") ? "better" : cs.every((c) => c === "worse") ? "worse" : "mixed";
      units.push({ ...t, dir, n: tested.length, nb: cs.filter((c) => c === "improved").length, nw: cs.filter((c) => c === "worse").length, rows: tested });
    }
  }
  return { units, leftOut };
}

// Spearman's rank correlation: tied values share the average of their ranks
const rankOf = (xs) => {
  const o = xs.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]), r = new Array(xs.length);
  for (let k = 0; k < o.length;) { let j = k; while (j + 1 < o.length && o[j + 1][0] === o[k][0]) j++; for (let m = k; m <= j; m++) r[o[m][1]] = (k + j) / 2; k = j + 1; }
  return r;
};
export function spearman(a, b) {
  const ra = rankOf(a), rb = rankOf(b), ma = d3.mean(ra), mb = d3.mean(rb);
  return d3.sum(ra, (v, i) => (v - ma) * (rb[i] - mb)) / Math.sqrt(d3.sum(ra, (v) => (v - ma) ** 2) * d3.sum(rb, (v) => (v - mb) ** 2)) || 0;
}
