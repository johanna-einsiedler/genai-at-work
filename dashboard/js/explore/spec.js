// spec.js — the building blocks of the Exploratory tab (the user, 1 Dec 2026): the fields a request may filter and group
// by, the request, its validation, and its reading in plain words. A planner (a language model, behind the proxy) returns
// nothing but a request of this shape; calc/explore.js computes it and charts/explore.js draws it.
//
//   { rows:     "headline" | "main" | "all",
//     where:    [{ field, in: [values] }],          every condition must hold
//     outcome:  a kind of outcome, or null,
//     group_by: a field, or null,
//     measure:  "percent" | "direction" | "studies",
//     chart:    one of the measure's charts (calc/explore.js MEASURES),
//     title:    a short title for the figure }
import { FIELDS as CORPUS } from "../charts/corpus.js";
import { acronyms } from "../charts/shared.js";
import { kindKey } from "../calc/percent.js";
import { nStudies } from "../calc/common.js";
import { ROWS, MEASURES } from "../calc/explore.js";
import { code } from "../derive.js";

const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);
const pretty = (v) => acronyms(String(v || "").replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase()));
const ofStudy = (name) => (d) => code(fv((d.fields || {})[name])) || "";

// the fields: its name on the page, a row's category under it, a category's name, and what it is a property of
export function fieldsOf(ctx) {
  const { tables, labelOf } = ctx;
  const F = { outcome_kind: { label: "Kind of outcome", level: "outcome", of: kindKey, name: (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k)) } };
  for (const [k, f] of Object.entries(CORPUS)) F[k] = { label: f.label, level: f.level || "arm", of: f.of, name: (v) => f.name(v, tables, labelOf) };
  F.task_label.level = "task";
  for (const [k, label] of [["preregistered", "Preregistered"], ["incentivized", "Performance incentives"], ["vendor_affiliated", "Vendor affiliated"], ["unit_of_analysis", "Unit of analysis"]])
    F[k] = { label, level: "study", of: ofStudy(k), name: pretty };
  F.year = { label: "Year of the paper", level: "study", of: (d) => String((d.paper && d.paper.year) || ""), name: (v) => String(v) };
  return F;
}

// the categories each field takes among the comparisons the tab draws, with their number of studies: the closed lists a
// request's values must come from
export function valuesOf(model, F) {
  const core = model.rows.filter((d) => d.role !== "reference" && d.aiVsNoAi && !d.neutral);
  const out = {};
  for (const [k, f] of Object.entries(F)) {
    const by = new Map();
    for (const d of core) { const v = f.of(d); if (!v) continue; if (!by.has(v)) by.set(v, []); by.get(v).push(d); }
    out[k] = [...by.entries()].map(([v, ds]) => ({ v, label: f.name(v), studies: nStudies(ds) })).sort((a, b) => b.studies - a.studies || String(a.v).localeCompare(String(b.v)));
  }
  return out;
}

// a request made whole and checked against the fields and their values; what is wrong is said in words a planner can act on
export function validate(req, F, values) {
  const errors = [], r = { rows: "headline", where: [], outcome: null, group_by: null, measure: "percent", chart: null, title: "", ...(req && typeof req === "object" ? req : {}) };
  if (!(r.rows in ROWS)) errors.push(`rows must be one of ${Object.keys(ROWS).join(", ")}`);
  if (!(r.measure in MEASURES)) errors.push(`measure must be one of ${Object.keys(MEASURES).join(", ")}`);
  else if (!MEASURES[r.measure].includes(r.chart)) r.chart = MEASURES[r.measure][0];
  if (r.group_by != null && !F[r.group_by]) errors.push(`group_by names no field: ${r.group_by}`);
  if (!Array.isArray(r.where)) { errors.push("where must be a list"); r.where = []; }
  for (const w of r.where) {
    if (!w || !F[w.field]) { errors.push(`a filter names no field: ${w && w.field}`); continue; }
    if (!Array.isArray(w.in) || !w.in.length) { errors.push(`the filter on ${w.field} lists no value`); continue; }
    const known = new Set(values[w.field].map((x) => x.v));
    const bad = w.in.filter((v) => !known.has(v));
    if (bad.length) errors.push(`the filter on ${w.field} has values the data do not: ${bad.join(", ")}`);
  }
  if (r.outcome != null && !values.outcome_kind.some((x) => x.v === r.outcome)) errors.push(`outcome names no kind of outcome: ${r.outcome}`);
  if (r.measure === "percent" && r.group_by === "outcome_kind") r.outcome = null;           // the rows are the kinds
  else if (r.measure !== "studies" && !r.outcome) r.outcome = "productivity_time";          // a row never mixes kinds: one kind, time saved unless another is named
  if (r.measure === "direction" && !r.group_by) r.group_by = "task_label";
  r.title = String(r.title || "").slice(0, 120);
  return { ok: !errors.length, errors, request: r };
}

// a request in plain words, for the fold "How this was computed"
export function inWords(r, F) {
  const which = { headline: "The headline estimates (one per outcome kind, task and arm pair)", main: "Every main-specification estimate", all: "Every estimate, subgroup and robustness rows included" }[r.rows];
  const kind = r.outcome ? ` of ${F.outcome_kind.name(r.outcome).toLowerCase()}` : "";
  const filt = (r.where || []).map((w) => `${F[w.field].label.toLowerCase()} is ${w.in.map((v) => F[w.field].name(v)).join(" or ")}`);
  const by = r.group_by ? `, grouped by ${F[r.group_by].label.toLowerCase()}` : "";
  const what = { percent: "the change against the reference arm in percent, with the median per group", direction: "how many study and task-type units find the AI arm significantly better, worse, or neither", studies: "the number of studies per category" }[r.measure];
  return `${which}${kind}${filt.length ? `, where ${filt.join(" and ")}` : ""}${by}: ${what}.`;
}
