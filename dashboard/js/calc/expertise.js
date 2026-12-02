// expertise.js — the numbers of the figure "Expertise and the AI": the same question asked two ways (the user, 30 Nov 2026 as a
// static pilot; a figure of the page since 1 Dec 2026).
//
// Within a study: the comparisons of "Who benefits" (calc/who-benefits.js skillComparisons, one per study and kind of outcome)
// that give the effect of the AI for a lower- and a higher-skilled part of the same sample in one unit; each study's two
// effects are divided by the larger of the two, so that studies with different measures share an axis.
// Across studies: the headline estimates of time saved and of output quality, one unit per study and task type (calc/direction.js),
// for the studies whose sample is expert and for those whose sample is not, on the percent scale. This second comparison sets
// different studies side by side; it is no contrast within a sample.
import { subgroupRows, skillComparisons } from "./who-benefits.js";
import { directionFigure } from "./direction.js";
import { isTested, median, nStudies } from "./common.js";
import { valueOf } from "./corpus.js";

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
    return { kind, expert: one("a"), other: one("b") };
  });
  return { within, across };
}
