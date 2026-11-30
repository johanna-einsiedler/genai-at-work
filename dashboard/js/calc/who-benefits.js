// who-benefits.js — the numbers of the section "Who benefits": the estimates a paper reports for a part of its sample.
//
// Three views of the main subgroup estimates (AI against no AI), by the kind of split the paper made (the subgroup taxonomy,
// data/<release>/subgroups.json): skill and experience, as one comparison per study and kind of outcome of which group gained
// more; occupation or role, as one outcome per paper and task with a value per role; and the other splits on the percent scale.
import { nStudies, median, pctText } from "./common.js";

const d3 = window.d3;

const entry = (d, subgroups) => (subgroups && subgroups[d.subgroup.trim()]) || null;
export const subCat = (d, subgroups) => { const m = entry(d, subgroups); return m ? m.category : "other"; };
const subKind = (d, subgroups) => { const m = entry(d, subgroups); return m ? m.kind : "level"; };       // a level of a split, or a contrast of two levels
const isSkill = (d, subgroups) => { const c = subCat(d, subgroups); return c === "skill_prior_performance" || c === "experience_tenure"; };

// which side of a skill or experience split a subgroup's label names
// (plurals and run-together names count: "novices", "LowSkill producers"; "inexperienced" and "less than six months" are low)
const LOW_RE = /\b(low|lower|below|novices?|juniors?|inexperienced|never coded|bottom|q1|q25|pgy1)\b|\blow[- ]?skill|less (experienced|skilled)|less than|after 2016|<=|≤|<\s*\d/i;
const HIGH_RE = /\b(high|higher|above|advanced|seniors?|competent|top|q4|q75|pgy3)\b|\bhigh[- ]?skill|more (experienced|skilled)|more than|prior 2016|>/i;
const LOW_FIRST_VS = /\b(low[- ]?skill\w*|low|lower|below|novices?|juniors?|inexperienced|less (experienced|skilled)|never coded|bottom|q1)\b[^]*?\bvs\.?\b/i;
function skillSide(label) {
  const s = String(label || "").trim();
  const isLow = LOW_RE.test(s);
  const isHigh = HIGH_RE.test(s) || (/\bexperienced\b/i.test(s) && !/less experienced/i.test(s));
  if (isLow && !isHigh) return "low";
  if (isHigh && !isLow) return "high";
  return null;
}

// the effect in the better direction: in percent where the estimate has one, else in the paper's own unit
function signedNative(d) {
  if (d.signUnverified) return null;
  if (d.pct) return { v: d.pct.v, text: pctText(d.pct.v), isPct: true };
  if (d.native == null) return null;
  const v = d.native;
  const txt = d.effReported ? `${d.effReported}${d.effUnits ? " " + d.effUnits : ""}` : `${v > 0 ? "+" : ""}${Math.abs(v) >= 10 ? v.toFixed(1) : v.toFixed(2)}`;
  return { v, text: txt, isPct: false };
}

// the subgroup estimates: main specifications unless the mode is "all"
export const subgroupRows = (model, mode) => model.rows.filter((d) => d.role !== "reference" && d.subgroupRow && (mode === "all" || d.role === "main"));

// Skill and experience. (1) Where a paper reports the effect for a lower and a higher group, the pair: the gap is the lower
// group's gain minus the higher group's (the mean of the levels on each side where a split has more than two). (2) Where it
// reports an interaction or a difference between the groups, that term, turned so that positive means the lower group gained
// more; one with p >= 0.05 counts as no clear difference. Then one comparison per study and kind of outcome: a pair in one
// unit before a pair in two units or an interaction, the study's headline measure first, a main estimate first. A pair's
// verdict: a gap under 5% of the larger of the two effects is no clear difference; a pair reported in two different units is
// compared only when the two effects have opposite signs.
const SIMILAR = 0.05;
export function skillComparisons(model, rows, subgroups, knownKinds) {
  const levels = rows.filter((d) => subKind(d, subgroups) !== "contrast");
  const paired = new Map();
  for (const d of levels.filter((x) => isSkill(x, subgroups))) {
    const sd = skillSide(d.subgroup);
    if (!sd) continue;
    const eff = signedNative(d);
    if (!eff) continue;
    const k = `${d.rec.id}|${d.measure}|${d.row.get("arm")}|${d.horizon || ""}`;
    if (!paired.has(k)) paired.set(k, { key: k, study: d.study, measure: d.measure, taskName: d.taskName, low: [], high: [] });
    paired.get(k)[sd].push({ d, eff });
  }
  const unified = [], covered = new Set();
  for (const g of paired.values()) {
    if (!g.low.length || !g.high.length) continue;
    covered.add(`${g.study}|${g.measure}`);
    const lowItem = g.low[0], highItem = g.high[0];
    const lowV = d3.mean(g.low, (x) => x.eff.v), highV = d3.mean(g.high, (x) => x.eff.v);
    const gap = lowV - highV, mag = Math.max(Math.abs(lowV), Math.abs(highV), 1e-9);
    unified.push({
      source: "paired", study: g.study, measure: g.measure, taskName: g.taskName,
      kind: lowItem.d.findingType || lowItem.d.outcomeClass || "other", rec: lowItem.d.rec.id, role: lowItem.d.role,
      lowV, highV, lowD: lowItem.d, highD: highItem.d, lowLabel: lowItem.d.subgroup, highLabel: highItem.d.subgroup,
      bothPct: g.low.every((x) => x.eff.isPct) && g.high.every((x) => x.eff.isPct),
      sameUnit: [...g.low, ...g.high].every((x) => x.eff.isPct) || [...g.low, ...g.high].every((x) => !x.eff.isPct),
      d: lowItem.d, isPct: lowItem.eff.isPct && highItem.eff.isPct,
      dir: Math.abs(gap) <= 1e-9 ? "null" : (gap > 0 ? "equalizing" : "experts"), sig: null, normGap: Math.max(-1, Math.min(1, gap / (2 * mag) * 2)),
      detail: `${lowItem.eff.text} vs ${highItem.eff.text}`, note: `${lowItem.d.subgroup} vs ${highItem.d.subgroup}`, flipped: false,
    });
  }
  const seen = new Set();
  for (const d of rows.filter((r) => isSkill(r, subgroups) && subKind(r, subgroups) === "contrast")) {
    const eff = signedNative(d);
    if (!eff) continue;
    const dedup = `${d.study}|${d.measure}`;
    if (covered.has(dedup) || seen.has(`${dedup}|${d.subgroup}`)) continue;
    seen.add(`${dedup}|${d.subgroup}`);
    const lowFirst = LOW_FIRST_VS.test(d.subgroup);
    const oriented = lowFirst ? eff.v : -eff.v;                       // a regression's term is usually AI × higher skill: turned round
    const dir = (oriented === 0 || d.sig === false) ? "null" : (oriented > 0 ? "equalizing" : "experts");
    unified.push({
      source: "interaction", study: d.study, measure: d.measure, taskName: d.taskName,
      kind: d.findingType || d.outcomeClass || "other", rec: d.rec.id, role: d.role, oriented,
      d, isPct: eff.isPct, dir, sig: d.sig, normGap: dir === "null" ? 0 : (dir === "equalizing" ? 0.65 : -0.65),
      detail: `${eff.text}${lowFirst ? "" : " (×−1)"}`, note: d.subgroup, flipped: !lowFirst,
    });
  }
  const first = { equalizing: 0, null: 1, experts: 2, unclear: 3 };
  unified.sort((a, b) => (first[a.dir] - first[b.dir]) || (b.normGap - a.normGap) || a.study.localeCompare(b.study));

  const fold = (k) => (knownKinds.has(k) ? k : "other");
  const headMeasures = new Set(model.rows.filter((d) => d.headline === true && d.role !== "reference").map((d) => `${d.rec.id}|${d.measure}`));
  const drawable = (u) => u.source === "paired" && u.sameUnit;      // both sides in one unit
  const rank = (u) => [drawable(u) ? 0 : 1, headMeasures.has(`${u.rec}|${u.measure}`) ? 0 : 1, u.role === "main" ? 0 : 1, u.source === "paired" && u.bothPct ? 0 : 1];
  // after the rank: the measure's name, then the order of the rows in the release, so that which comparison stands for a study
  // never depends on which way it points (the list above is sorted by direction)
  const cmp = (a, b) => { const ra = rank(a), rb = rank(b); for (let i = 0; i < ra.length; i++) if (ra[i] !== rb[i]) return ra[i] - rb[i]; return String(a.measure).localeCompare(String(b.measure)) || a.d.i - b.d.i; };
  const units = d3.groups(unified, (u) => `${u.study}|${fold(u.kind)}`).map(([, us]) => us.slice().sort(cmp)[0]);
  for (const u of units) {
    u.kindFolded = fold(u.kind);
    if (u.source === "paired" && !u.sameUnit) { u.verdict = u.lowV > 0 && u.highV <= 0 ? "equalizing" : u.highV > 0 && u.lowV <= 0 ? "experts" : "unclear"; continue; }
    if (!drawable(u)) { u.verdict = u.dir; continue; }
    const m = Math.max(Math.abs(u.lowV), Math.abs(u.highV)) || 1;
    u.xl = u.lowV / m; u.xh = u.highV / m; u.rel = (u.lowV - u.highV) / m;
    u.verdict = Math.abs(u.rel) < SIMILAR ? "null" : u.rel > 0 ? "equalizing" : "experts";
  }
  return { unified, units, studies: nStudies(unified), count: (v) => units.filter((u) => u.verdict === v).length,
    bells: units.filter(drawable).sort((a, b) => (first[a.verdict] - first[b.verdict]) || (b.rel - a.rel) || a.study.localeCompare(b.study)),
    listed: units.filter((u) => !drawable(u)).sort((a, b) => (first[a.verdict] - first[b.verdict]) || a.study.localeCompare(b.study)) };
}

// Occupation or role: one outcome per paper and task — the one split by the most roles, a headline first on a tie — with one
// value per role, scaled within the outcome (+1 = its largest gain); the roles grouped by O*NET-SOC major group.
export function occupationSplit(rows, subgroups) {
  const occ = rows.filter((d) => subKind(d, subgroups) !== "contrast" && subCat(d, subgroups) === "occupation_role" && signedNative(d) !== null);
  const socOf = (d) => { const m = entry(d, subgroups); return (m && m.soc_group) || "Not mapped"; };
  const picked = [];
  for (const [, rs] of d3.groups(occ, (d) => `${d.rec.id}|${d.task}`)) {
    const ms = d3.groups(rs, (d) => d.measure).map(([m, xs]) => ({ m, xs, roles: new Set(xs.map((d) => d.subgroup.trim())).size, head: xs.some((d) => d.headline === true) }))
      .sort((a, b) => b.roles - a.roles || b.head - a.head || a.m.localeCompare(b.m))[0];
    const effs = d3.rollups(ms.xs, (v) => v[0], (d) => d.subgroup.trim()).map(([role, d]) => ({ role, d, eff: signedNative(d) })).filter((x) => x.eff !== null);
    const maxAbs = d3.max(effs, (x) => Math.abs(x.eff.v)) || 1;
    for (const x of effs) picked.push({ ...x, norm: x.eff.v / maxAbs, study: x.d.study, measure: x.d.measure, soc: socOf(x.d) });
  }
  const groups = d3.groups(picked, (x) => x.soc).sort((a, b) => (/^Not /.test(a[0]) - /^Not /.test(b[0])) || nStudies(b[1]) - nStudies(a[1]) || a[0].localeCompare(b[0]));
  const outcomes = d3.groups(picked, (x) => `${x.study}|${x.measure}`);
  const multi = outcomes.filter(([, xs]) => xs.length >= 2);
  return { rows: occ, studies: nStudies(occ), picked, groups, outcomes, multi,
    sameDirection: multi.filter(([, xs]) => xs.every((x) => x.eff.v > 0) || xs.every((x) => x.eff.v < 0)).length };
}

// The other splits (education, gender, AI familiarity, firm or team, other), for the estimates on the percent scale.
export function otherSplits(rows, subgroups) {
  // a variant of the whole sample ("matched sample", "Full sample (controlled for time)": kind full_sample in the taxonomy) is no split
  const rs = rows.filter((d) => !["contrast", "full_sample"].includes(subKind(d, subgroups)) && !isSkill(d, subgroups) && subCat(d, subgroups) !== "occupation_role" && d.pct);
  const cats = d3.groups(rs, (d) => subCat(d, subgroups)).map(([k, ds]) => ({ k, s: nStudies(ds), n: ds.length, med: median(ds.map((d) => d.pct.v)) })).sort((a, b) => b.s - a.s);
  return { rows: rs, studies: nStudies(rs), cats, favour: rs.filter((d) => d.pct.v > 0).length, median: median(rs.map((d) => d.pct.v)) };
}
