// expertise.js — the numbers of the figure "Expertise and the AI": the same question asked two ways (the user, 30 Nov 2026 as a
// static pilot; a figure of the page since 1 Dec 2026).
//
// Within a study: the comparisons of "Who benefits" (calc/who-benefits.js skillComparisons, one per study and kind of outcome)
// that give the effect of the AI for a lower- and a higher-skilled part of the same sample in one unit; each study's two
// effects are divided by the larger of the two, so that studies with different measures share an axis.
// Across studies: the headline estimates of time saved and of output quality, one unit per study and task type (calc/direction.js),
// for the studies whose sample is expert and for those whose sample is not, on the percent scale. This second comparison sets
// different studies side by side; it is no contrast within a sample.
// By research design (the user, 3 Dec 2026): the same units, expert and non-expert samples compared within each design that has
// both; the gap of a design is the expert samples' median minus the others', in percentage points, and the design-adjusted gap is
// the mean of the designs' gaps weighted by 2 / (1/n_expert + 1/n_other), so that a design with few units on one side counts
// little. Designs with units on one side only drop out of the adjusted gap; they are counted.
import { subgroupRows, skillComparisons } from "./who-benefits.js";
import { directionFigure } from "./direction.js";
import { isTested, median, nStudies } from "./common.js";
import { valueOf } from "./corpus.js";

const d3 = window.d3;

export const KINDS = ["productivity_time", "productivity_quality"];
// expert samples against the others, as in the comparison of two groups of the effects section (main.js SPLITS.sample_expertise)
export const expertSplit = { of: (d) => { const v = valueOf.sample_expertise(d); return v === "expert" ? "a" : ["novice", "intermediate", "mixed"].includes(v) ? "b" : null; } };

export function expertiseFigure(model, subgroups, knownKinds) {
  const skill = skillComparisons(model, subgroupRows(model, "main"), subgroups, knownKinds);
  const pairs = skill.bells;                                          // both groups' effects in one unit: u.xl, u.xh in [−1, 1]
  const within = {
    comparisons: skill.units.length, studies: nStudies(skill.units), lower: skill.count("equalizing"), higher: skill.count("experts"), same: skill.count("null"),
    pairs, pairStudies: nStudies(pairs), medLow: median(pairs.map((u) => u.xl)), medHigh: median(pairs.map((u) => u.xh)),
  };
  const across = KINDS.map((kind) => {
    const fig = directionFigure(model, { outcome: kind, mode: "main", countBy: "studies", split: expertSplit });
    const units = fig.kind === kind ? fig.rows.filter((d) => isTested(d) && d.pct) : [];
    const one = (g) => { const us = units.filter((d) => expertSplit.of(d) === g); return { units: us, median: median(us.map((d) => d.pct.v)), studies: nStudies(us) }; };
    const byDesign = d3.groups(units.filter((d) => expertSplit.of(d)), (d) => valueOf.research_design(d) || "not coded").map(([design, us]) => {
      const e = us.filter((d) => expertSplit.of(d) === "a"), o = us.filter((d) => expertSplit.of(d) === "b");
      const side = (xs) => ({ units: xs, median: median(xs.map((d) => d.pct.v)), studies: nStudies(xs) });
      const E = side(e), O = side(o), both = e.length > 0 && o.length > 0;
      return { design, expert: E, other: O, both, gap: both ? E.median - O.median : null, weight: both ? 2 / (1 / e.length + 1 / o.length) : 0 };
    }).sort((a, b) => b.both - a.both || (b.expert.units.length + b.other.units.length) - (a.expert.units.length + a.other.units.length));
    const paired = byDesign.filter((x) => x.both), wsum = d3.sum(paired, (x) => x.weight);
    const ex = one("a"), ot = one("b");
    const adjusted = { gap: wsum ? d3.sum(paired, (x) => x.weight * x.gap) / wsum : null, designs: paired.length,
      units: d3.sum(paired, (x) => x.expert.units.length + x.other.units.length), unpaired: d3.sum(byDesign.filter((x) => !x.both), (x) => x.expert.units.length + x.other.units.length),
      crude: ex.median != null && ot.median != null ? ex.median - ot.median : null };
    return { kind, expert: ex, other: ot, byDesign, adjusted };
  });
  return { within, across };
}
