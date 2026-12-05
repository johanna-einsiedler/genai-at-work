// other-comparisons.js — parked (the user, 25 Nov 2026: "off for now"): the comparisons that are not people with the AI against
// people without it, drawn like the direction figure. Not on the page: analysis.html has no #fx-other and main.js does not
// call it. To bring it back, add <div class="card" id="fx-other"> to the effects section and draw it from main.js with the
// rows whose aiVsNoAi is false.
import { block, legend, countLine, describeCount, summarizeList, findings, andList, lc, unitLabels } from "./shared.js";
import { directionRows } from "../calc/direction.js";
import { directionOf, studyUnits } from "../calc/common.js";
import { drawDiverging, DIR, countModeNow } from "./direction.js";

const d3 = window.d3;

// the comparisons that are not people with the AI against people without it (the user, 25 Nov 2026): for the outcome chosen above,
// one diverging bar per kind of comparison, counted as the direction figure counts (each study once by default)
const OTHER_LABEL = {
  ai_variant: "Same AI, a feature, prompt or interface changed",
  ai_vs_ai: "One AI against another",
  dose: "More against less use of the AI",
  association: "Users against non-users, not assigned",
  vs_benchmark: "Against an outside benchmark",
  human_ai_vs_ai: "People with the AI against the AI alone",
  interaction: "Differences between groups, not against no AI",
};
export function drawOtherComparisons(root, model, opts) {
  const { tips, tables, labelOf, state, split } = opts;
  root.innerHTML = "";
  const kind = state.outcome || "productivity_time";
  const kindLabel = kind === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", kind);
  const body = block(root, `${kindLabel}: the other comparisons`, "Comparisons that are not AI against no AI, drawn like the figure above. Better means the first-named condition did better: the changed version, the AI listed first, more use, the users. Estimates without a test are left out.");
  const byStudy = countModeNow() === "studies";
  const keyOf = (d) => (OTHER_LABEL[d.contrast] ? d.contrast : "other");
  const labelK = (k) => OTHER_LABEL[k] || "Other comparisons";
  let rs = directionRows(model, [kind], state.mode);
  if (split) rs = rs.filter((d) => split.of(d));
  if (byStudy) rs = studyUnits(rs, (d) => `${d.study}|${keyOf(d)}${split ? `|${split.of(d)}` : ""}`).map(unitLabels);
  const tested = rs.filter((d) => { const c = directionOf(d); return c && c !== "notest"; });
  const unit = byStudy ? "studies" : "estimates";
  if (!tested.length) {
    findings(root, `No other comparisons of ${lc(kindLabel)} report a test.`, { key: `effects.other.${kind}`, data: { kind, comparisons: [] } });
    body.innerHTML = `<p class="muted small">Nothing to draw for this outcome.</p>`; return;
  }
  const nS = (xs) => new Set(xs.map((d) => d.study)).size;
  const secs = d3.groups(tested, keyOf).sort((a, b) => (a[0] === "other") - (b[0] === "other") || nS(b[1]) - nS(a[1]) || b[1].length - a[1].length);
  const dirs = ["improved", "null", "worse"];
  legend(body, split ? dirs.flatMap((k) => ["a", "b"].map((g) => ({ label: `${DIR[k].short} · ${split[g].label}`, colour: DIR[k][g] }))) : dirs.map((k) => ({ label: byStudy && DIR[k].study ? DIR[k].study : DIR[k].label, colour: DIR[k].one })));
  drawDiverging(body, secs, {
    title: `${kindLabel}: other comparisons`, split, tips, unit, leftLabel: "← first-named worse", rightLabel: `first-named better (${unit}) →`,
    label: labelK,
    sub: (k, xs, w) => `${nS(xs)} stud${nS(xs) === 1 ? "y" : "ies"} · ${xs.length} ${byStudy ? "units" : (w < 190 ? "est." : "estimates")}`,
    describe: (s) => {
      const papers = [...new Set(s.items.map((d) => d.study))];
      const d = describeCount(`${labelK(s.k)} · ${DIR[s.dir].label}${s.grp ? ` · ${split[s.grp].label}` : ""}`, unit, `${s.items.length}`, papers,
        s.items.map((it) => ({ unit: "results", row: it.i, study: it.study })), [{ column: "measure", label: "Outcome", value: null }]);
      d.note = [`Tasks: ${summarizeList(s.items.map((x) => x.taskName), 6)}`, `Studies: ${summarizeList(papers, 6)}`].join("\n");
      return d;
    },
  });
  const better = (xs) => xs.filter((d) => directionOf(d) === "improved").length;
  findings(root, `Besides the comparisons of AI against no AI above, ${nS(tested)} studies compare ways of using the AI on ${lc(kindLabel)}: ${andList(secs.map(([k, xs]) => `${lc(labelK(k))} (${better(xs)} of ${xs.length} significantly better)`))}. These say which version or use of the AI works better, not what having the AI does.`,
    { key: `effects.other.${kind}`, data: { kind, label: kindLabel, count: unit, comparisons: secs.map(([k, xs]) => ({ comparison: k, label: labelK(k), [unit]: xs.length, studies: nS(xs), significantly_better: better(xs),
      significantly_worse: xs.filter((d) => directionOf(d) === "worse").length, no_clear_difference: xs.filter((d) => directionOf(d) === "null").length })) } });
  countLine(body, `${tested.length} ${byStudy ? "study units" : "estimates"} with a test from ${nS(tested)} studies; ${rs.length - tested.length} without a test are left out.`);
}
