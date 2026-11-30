// complexity.js — the numbers of the figure "Task complexity and the effect of the AI": per task, the effect of the AI on one
// kind of outcome from the task's headline estimates (AI against no AI), set against the task's complexity position. The
// positions themselves come from data/<release>/complexity.json (scripts/dashboard/complexity_data.py, the pairwise ranking).
import { headlines, directionOf } from "./common.js";
import { modeRows } from "./percent.js";

const d3 = window.d3;
const fv = (x) => (x && typeof x === "object" ? x.value : x);

// A standardised difference for this figure (the user, 27 Nov 2026): the estimate's own (reported, or Hedges' g from both arms'
// means, SDs and n), else a regression coefficient the paper gives in SD units, signed so that positive means the AI arm did
// better. Only randomised and quasi-experiments whose unit of analysis is the individual are kept: aggregate outcomes have
// smaller SDs and look larger in SD units.
const gOf = (d) => {
  if (d.g && d.g.v != null) return d.g.v;
  const ev = Number(d.row.get("effect_value"));
  if (d.effType === "regression_coefficient" && /^(sds?|standard deviations?|sd units?)$/i.test((d.effUnits || "").trim()) && Number.isFinite(ev)) return ev * (d.direction === "down" ? -1 : 1);
  return null;
};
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

// Spearman's rank correlation (ranks by order, ties not averaged)
const rankOf = (xs) => { const o = xs.map((v, i) => [v, i]).sort((a, b) => a[0] - b[0]); const r = new Array(xs.length); o.forEach(([, i], k) => { r[i] = k; }); return r; };
export function spearman(a, b) {
  const ra = rankOf(a), rb = rankOf(b), ma = d3.mean(ra), mb = d3.mean(rb);
  return d3.sum(ra, (v, i) => (v - ma) * (rb[i] - mb)) / Math.sqrt(d3.sum(ra, (v) => (v - ma) ** 2) * d3.sum(rb, (v) => (v - mb) ** 2)) || 0;
}
