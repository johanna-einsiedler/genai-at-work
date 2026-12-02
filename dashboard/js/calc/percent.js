// percent.js — the numbers of the figure "Change against the reference arm, in percent".
//
// The estimates under the figure's mode (the headline estimates by default) that have a percent change (the ladder of
// scripts/dashboard/estimates.py), for the five kinds of outcome with the most studies; grouped by kind of outcome, or by
// task type within one kind. The medians are medians of the estimates as reported, not pooled effects.
import { underMode, nStudies, median } from "./common.js";

const d3 = window.d3;

export const kindKey = (d) => d.findingType || d.outcomeClass || "other";

// the contrast rows under a mode; the headline estimates are picked among the rows on the percent or standardised scale
export function modeRows(model, mode) {
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  return underMode(mode === "main" ? contrasts.filter((d) => d.pct || d.g) : contrasts, mode);
}

const stat = ([k, ds]) => ({ k, estimates: ds.length, studies: nStudies(ds), median: median(ds.map((d) => d.pct.v)), favour: ds.filter((d) => d.pct.v > 0).length });

// opts: { mode, by: "kind" | "type", kind: the kind of outcome whose task types are the rows when by is "type" }
export function percentFigure(model, { mode, by, kind }) {
  const all = modeRows(model, mode);
  const pctRows = all.filter((d) => d.pct);
  // the kinds of outcome by their number of studies; a spread has no better side (the user, 29 Nov 2026), and "other" is not a kind
  const kinds = d3.groups(pctRows, kindKey)
    .sort((a, b) => (a[0] === "other") - (b[0] === "other") || nStudies(b[1]) - nStudies(a[1]) || b[1].length - a[1].length)
    .filter(([k]) => k !== "other" && k !== "performance_dispersion");
  const top = kinds.slice(0, 5), topSet = new Set(top.map(([k]) => k));
  const one = by === "type" ? (top.some(([k]) => k === kind) ? kind : top.length ? top[0][0] : null) : null;
  const rows = pctRows.filter((d) => topSet.has(kindKey(d)) && (!one || kindKey(d) === one));
  const groupKey = one ? (d) => d.taskLabel || "other" : kindKey;
  return { all, rows, kind: one, groupKey, kinds: kinds.map(stat), top: top.map(stat),
    types: one ? d3.groups(rows, groupKey).sort((a, b) => nStudies(b[1]) - nStudies(a[1])).map(stat) : [],
    favour: rows.filter((d) => d.pct.v > 0).length, studies: nStudies(rows) };
}
