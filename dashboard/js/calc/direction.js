// direction.js — the numbers of the figure "Number of studies (or estimates) finding a positive or negative effect".
//
// For one kind of outcome: every estimate of that kind with an effect to sign, under the figure's mode (headline estimates or
// all main specifications); with a comparison of two groups, only the arms in either group; counted per estimate, or once per
// study and task type (common.js studyUnits). Estimates without a test are counted but not drawn.
import { kindOf, nStudies, underMode, directionOf, isTested, studyUnits, tailRank, median } from "./common.js";

const d3 = window.d3;

// the estimates of some kinds of outcome that have a direction, under a mode
export function directionRows(model, kinds, mode) {
  const ev = model.rows.filter((d) => d.role !== "reference" && kinds.includes(kindOf(d)) && directionOf(d) != null);
  return kinds.flatMap((k) => underMode(ev.filter((d) => kindOf(d) === k), mode));
}

// opts: { outcome, mode, countBy: "studies" | "estimates", split: null | { of(d) -> "a" | "b" | null } }
export function directionFigure(model, { outcome, mode, countBy, split }) {
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  // the kinds of outcome by their number of studies; a spread has no better side to count (the user, 29 Nov 2026)
  const kinds = [...new Set(contrasts.map(kindOf))].map((k) => { const rs = directionRows(model, [k], mode); return { kind: k, studies: nStudies(rs), rows: rs.length }; })
    .filter((x) => x.studies > 0 && x.kind !== "performance_dispersion")
    .sort((a, b) => (a.kind === "other") - (b.kind === "other") || b.studies - a.studies || b.rows - a.rows);
  const kind = kinds.some((x) => x.kind === outcome) ? outcome : kinds.length ? kinds[0].kind : "productivity_time";
  const byStudy = countBy === "studies";
  let rows = directionRows(model, [kind], mode);
  if (split) rows = rows.filter((d) => split.of(d));
  // each study once, over all the types of task it covers (as the over-time figure counts; with a split, once per group): the
  // figure's totals when it counts studies. The chart is drawn by type of task, so there a study stands in every row it covers
  const whole = byStudy ? studyUnits(rows, (d) => `${d.study}${split ? `|${split.of(d)}` : ""}`) : null, wholeTested = whole ? whole.filter(isTested) : null;
  const countWhole = (dir, group = null) => (wholeTested || []).filter((d) => directionOf(d) === dir && (!group || split.of(d) === group)).length;
  if (byStudy) rows = studyUnits(rows, split ? (d) => `${d.study}|${d.taskLabel || "other"}|${split.of(d)}` : undefined);
  const tested = rows.filter(isTested), keep = new Set(tested);
  // by task type: the single-task labels by their number of studies, then bundles, general work, other
  const sectors = d3.groups(rows, (d) => d.taskLabel || "other").sort((a, b) => tailRank(a[0]) - tailRank(b[0]) || nStudies(b[1]) - nStudies(a[1]) || b[1].length - a[1].length);
  const count = (dir, rs = tested, group = null) => rs.filter((d) => directionOf(d) === dir && (!group || split.of(d) === group)).length;
  // the share significantly better by task type, among the types with three or more tested units
  const share = sectors.filter(([k]) => k !== "other").map(([k, rs]) => [k, rs.filter((d) => keep.has(d))]).filter(([, rs]) => rs.length >= 3)
    .map(([k, rs]) => ({ k, m: rs.length, i: count("improved", rs) })).sort((a, b) => b.i / b.m - a.i / a.m || b.m - a.m);
  return { kinds, kind, byStudy, rows, tested, noTest: rows.length - tested.length, studies: nStudies(tested), sectors, count, share, whole, wholeTested, countWhole };
}

// With a comparison of two groups on: what each group shows among some units (a task type's, or all). The tested units, how
// many are significantly better and worse, the share better, and the median change in percent of the units that have one.
// The groups are mostly different studies, so this sets one kind of study against another; it is no within-study contrast.
export function groupSummary(rows, split) {
  const one = (g) => {
    const rs = rows.filter((d) => split.of(d) === g && isTested(d)), pcts = rs.filter((d) => d.pct).map((d) => d.pct.v);
    const better = rs.filter((d) => directionOf(d) === "improved").length, worse = rs.filter((d) => directionOf(d) === "worse").length;
    return { rows: rs, n: rs.length, studies: nStudies(rs), better, worse, share: rs.length ? (100 * better) / rs.length : null, pct: median(pcts), pctN: pcts.length };
  };
  return { a: one("a"), b: one("b") };
}
