// explore.js — the numbers of the Exploratory tab (the user, 1 Dec 2026): a request (which estimates, filtered by what, grouped
// by what, on which measure) computed with the rules the page's own figures use, so that a request for one of those figures
// gives that figure's numbers. A language model may write the request; it never computes or states a number.
//
// The rules, in order:
//   1. Only comparisons of people with the AI against people without it, on outcomes that have a better direction (main.js).
//   2. The estimates are picked first (the headline estimate per outcome kind, task and arm pair; or every main
//      specification; or all), over the whole corpus, as on the analysis page. A filter then says which of them are shown: it
//      never changes which estimate is a study's headline.
//   3. A row of a figure never mixes kinds of outcome: the rows are the kinds, or the request names one kind.
//   4. percent: the estimates with a percent change (the ladder of scripts/dashboard/estimates.py), their median per group.
//      direction: one unit per study and task type (and group), better when every tested estimate is significantly better
//      (common.js studyUnits); units without a test are counted but not shown.
//      studies: the studies with a main full-sample estimate, per category.
import { underMode, nStudies, median, studyUnits, directionOf, isTested, kindOf } from "./common.js";
import { kindKey } from "./percent.js";

const d3 = window.d3;

export const ROWS = { headline: "main", main: "estimates", all: "all" };     // the request's word -> the page's mode
export const MEASURES = { percent: ["strip", "table"], direction: ["direction", "table"], studies: ["bars", "table"] };   // measure -> its charts, the first the default
export const ALL = "__all__";                                                // the one group of a request without a grouping
const NO_SIDE = new Set(["other", "performance_dispersion"]);                // as calc/percent.js: no kind, and a spread has no better side
const lastKeys = (k) => (k === "other" || k === "" || k === "__other__" ? 1 : 0);

// F: the fields (explore/spec.js fieldsOf): F[name].of(d) is a row's category under the field
export function runRequest(model, req, F) {
  const mode = ROWS[req.rows] || "main";
  const pass = (d) => (req.where || []).every((w) => w.in.includes(F[w.field].of(d)));
  const groupOf = req.group_by ? F[req.group_by].of : () => ALL;
  const core = model.rows.filter((d) => d.role !== "reference" && d.aiVsNoAi && !d.neutral);
  const notes = ["Only comparisons of people working with the AI against people working without it, on outcomes that have a better direction."];
  notes.push(mode === "main" ? "The headline estimate per outcome kind, task and arm pair, picked before any filter."
    : mode === "estimates" ? "Every main-specification estimate for the full sample." : "Every estimate: subgroup, supporting and robustness rows included.");
  let kind = req.outcome || null, rows = [], groups = [], totals = {}, ungrouped = 0, byKind = false;
  const grouped = (rs) => { const keep = rs.filter((d) => groupOf(d)); ungrouped = rs.length - keep.length; return keep; };
  const order = (gs, size) => gs.sort((a, b) => lastKeys(a.key) - lastKeys(b.key) || size(b) - size(a) || b.rows.length - a.rows.length || String(a.key).localeCompare(String(b.key)));

  if (req.measure === "percent") {
    let rs = underMode(mode === "main" ? core.filter((d) => d.pct || d.g) : core, mode).filter((d) => d.pct);
    byKind = req.group_by === "outcome_kind" && !kind;
    if (byKind) {
      const kinds = d3.groups(rs, kindKey).filter(([k]) => !NO_SIDE.has(k)).sort((a, b) => nStudies(b[1]) - nStudies(a[1]) || b[1].length - a[1].length).slice(0, 5).map(([k]) => k);
      rs = rs.filter((d) => kinds.includes(kindKey(d)));
      notes.push("The five kinds of outcome with the most studies; a measure of spread has no better side and is left out.");
    } else {
      kind = kind || "productivity_time";
      rs = rs.filter((d) => kindKey(d) === kind);
    }
    rows = grouped(rs.filter(pass));
    groups = order(d3.groups(rows, groupOf).map(([key, ds]) => ({ key, rows: ds, estimates: ds.length, studies: nStudies(ds), median: median(ds.map((d) => d.pct.v)), favour: ds.filter((d) => d.pct.v > 0).length })), (g) => g.studies);
    totals = { estimates: rows.length, studies: nStudies(rows), favour: rows.filter((d) => d.pct.v > 0).length, median: median(rows.map((d) => d.pct.v)) };
    notes.push("Medians of the estimates as the papers report them, not pooled effects.");
  } else if (req.measure === "direction") {
    kind = kind || "productivity_time";
    const picked = grouped(underMode(core.filter((d) => kindOf(d) === kind && directionOf(d) != null), mode).filter(pass));
    const units = studyUnits(picked, (d) => `${d.study}|${d.taskLabel || "other"}|${groupOf(d)}`);
    rows = units.filter(isTested);
    const n = (us, dir) => us.filter((d) => directionOf(d) === dir).length;
    groups = order(d3.groups(rows, groupOf).map(([key, us]) => ({ key, rows: us, units: us.length, studies: nStudies(us), better: n(us, "improved"), worse: n(us, "worse"), unclear: n(us, "null") })), (g) => g.studies);
    totals = { units: rows.length, studies: nStudies(rows), better: n(rows, "improved"), worse: n(rows, "worse"), unclear: n(rows, "null"), no_test: units.length - rows.length };
    notes.push("Counted once per study and task type: better when every tested estimate is significantly better (p < 0.05), worse when every one is significantly worse, otherwise no clear or mixed effect.");
  } else {                                                                   // studies
    let rs = core.filter((d) => d.role === "main" && !d.subgroupRow);
    if (kind) rs = rs.filter((d) => kindKey(d) === kind);
    rows = grouped(rs.filter(pass));
    groups = order(d3.groups(rows, groupOf).map(([key, ds]) => ({ key, rows: ds, studies: nStudies(ds), estimates: ds.length })), (g) => g.studies);
    totals = { studies: nStudies(rows), estimates: rows.length };
    notes.push("A study counts under every category its main full-sample estimates have, so the categories can add up to more than the number of studies.");
  }
  if (ungrouped) notes.push(`${ungrouped} ${req.measure === "direction" ? "estimates" : "estimates"} have no value for the grouping and are left out.`);
  return { request: req, mode, measure: req.measure, kind, byKind, groupOf, rows, groups, totals, notes, ungrouped };
}
