// complexity-design.js — the numbers of the figure "Complexity, research design and expertise" (the user, 3 Dec 2026): the tasks
// with a complexity position, split by the study's research design and by the more and the less complex half of the tasks, with
// the effect of the AI on one kind of outcome as a direction per task (calc/complexity.js taskEffects), and expertise two ways:
// across studies, by whether the task's sample is expert or not (calc/expertise.js expertSplit); within a study, the comparisons
// of a lower- and a higher-skilled part of the same sample (calc/who-benefits.js skillComparisons) on that task.
import { taskEffects } from "./complexity.js";
import { valueOf } from "./corpus.js";
import { expertSplit } from "./expertise.js";
import { subgroupRows, skillComparisons } from "./who-benefits.js";
import { median } from "./common.js";

const d3 = window.d3;
// the designs in the order of the figure: the randomised ones from the most to the least controlled, then the others
export const DESIGNS = ["lab_rct", "online_rct", "field_rct", "randomized experiment", "quasi_experiment", "natural_experiment", "observational"];
export const HALVES = ["low", "high"];
const KINDS = new Set(["productivity_time", "productivity_quality"]);

// the expertise of a task's sample: "a" expert, "b" novice, intermediate or mixed, null not coded or not applicable; where a
// task's rows disagree (several arms), the most frequent value
function sampleOf(rows) {
  const vs = rows.map((d) => expertSplit.of(d)).filter(Boolean);
  if (!vs.length) return null;
  return d3.greatest(d3.rollups(vs, (v) => v.length, (v) => v), (x) => x[1])[0];
}

// tasks: the tasks with a complexity position (charts/complexity.js tasksOf); outcome: productivity_time or productivity_quality
export function designComplexity(model, tasks, subgroups, { outcome }) {
  const cut = median(tasks.map((t) => t.mean));                     // the median of all the tasks shown, the same for both outcomes
  const halfOf = (t) => (t.mean > cut ? "high" : "low");
  const ridOf = new Map(model.papers.filter((p) => p.rid).map((p) => [p.title, p.rid]));
  const taskBy = new Map(tasks.map((t) => [`${t.rid}:${t.task}`, t]));

  const units = taskEffects(model, tasks, { outcome, as: "direction" }).units
    .map((u) => ({ ...u, design: valueOf.research_design(u.rows[0]) || "", half: halfOf(u), sample: sampleOf(u.rows) }));

  // the within-study skill comparisons of this outcome whose estimates belong to a task with a position: one per study and kind
  // of outcome, as in "Who benefits"; verdict equalizing (the lower-skilled gained more), experts, null (similar) or unclear
  const skill = skillComparisons(model, subgroupRows(model, "main"), subgroups, KINDS).units
    .filter((u) => u.kindFolded === outcome)
    .map((u) => ({ u, t: taskBy.get(`${ridOf.get(u.d.title)}:${u.d.task}`) }))
    .filter((x) => x.t)
    .map(({ u, t }) => ({ ...u, task: t, design: valueOf.research_design(u.d) || "", half: halfOf(t) }));

  const designs = DESIGNS.filter((k) => units.some((u) => u.design === k) || skill.some((s) => s.design === k))
    .concat([...new Set(units.map((u) => u.design))].filter((k) => k && !DESIGNS.includes(k)).sort());
  // one cell per design, and one over every design: the figure's default, complexity × expertise (the user, 3 Dec 2026)
  const cellOf = (design, inDesign) => ({
    design,
    halves: Object.fromEntries(HALVES.map((h) => {
      const us = units.filter((u) => inDesign(u.design) && u.half === h);
      return [h, { units: us, expert: us.filter((u) => u.sample === "a"), other: us.filter((u) => u.sample === "b"), uncoded: us.filter((u) => !u.sample),
        skill: skill.filter((s) => inDesign(s.design) && s.half === h) }];
    })),
  });
  const cells = designs.map((design) => cellOf(design, (d) => d === design));
  const all = cellOf("all", () => true);
  const tally = (us) => ({ n: us.length, better: us.filter((u) => u.dir === "better").length, mixed: us.filter((u) => u.dir === "mixed").length, worse: us.filter((u) => u.dir === "worse").length });
  const overall = Object.fromEntries(HALVES.map((h) => {
    const us = units.filter((u) => u.half === h), ss = skill.filter((s) => s.half === h);
    return [h, { all: tally(us), expert: tally(us.filter((u) => u.sample === "a")), other: tally(us.filter((u) => u.sample === "b")),
      skill: { n: ss.length, equalizing: ss.filter((s) => s.verdict === "equalizing").length, experts: ss.filter((s) => s.verdict === "experts").length,
        similar: ss.filter((s) => s.verdict === "null" || s.verdict === "unclear").length } }];
  }));
  return { cut, units, skill, cells, all, overall, noDesign: units.filter((u) => !u.design).length };
}
