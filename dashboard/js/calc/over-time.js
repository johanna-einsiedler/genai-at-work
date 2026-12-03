// over-time.js — the numbers of the figure "Studies (or estimates) by direction of the effect, as they appeared".
//
// For time saved and output quality: the headline estimates with a test (as the direction figure picks them), each dated by when
// its paper appeared or by when its study started, counted per estimate or once per study; per kind of outcome the cumulative
// count by direction, and the share significantly better among the earlier and the later half.
import { kindOf, nStudies, directionOf, studyUnits, median } from "./common.js";
import { directionRows } from "./direction.js";

const d3 = window.d3;
const KINDS = ["productivity_time", "productivity_quality"];
export const DIRS = ["improved", "null", "worse"];      // at study level no clear and mixed are one category (the user, 25 Nov 2026)

// "2025-03-14" → that day; "2025-03" → the 15th; "2025" → 1 July (year only)
export function when(s) {
  const m = /^(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?/.exec(String(s || ""));
  if (!m) return null;
  const y = +m[1], mo = m[2] ? +m[2] - 1 : 6, d = m[3] ? +m[3] : m[2] ? 15 : 1;
  return { t: new Date(Date.UTC(y, mo, d)), exact: !!m[2], year: y };
}

// opts: { mode, basis: "published" | "ran", task: a task type or "", countBy: "studies" | "estimates", split }
export function overTime(model, { mode, basis, task, countBy, split }) {
  const paperOf = new Map(model.papers.map((p) => [p.title, p]));
  const dateOf = (d) => { const p = paperOf.get(d.title); return p ? when(basis === "ran" ? p.ran : (p.date || p.year)) : null; };
  const every = directionRows(model, KINDS, mode);
  // the task types with three studies or more can be shown on their own (the user, 26 Nov 2026)
  const types = [...d3.rollup(every, (v) => nStudies(v), (d) => d.taskLabel || "other")].filter(([k, ns]) => k !== "other" && ns >= 3).sort((a, b) => b[1] - a[1]);
  if (task && !types.some(([k]) => k === task)) task = "";
  const all = task ? every.filter((d) => (d.taskLabel || "other") === task) : every;
  const byStudy = countBy === "studies";
  const share = (xs) => Math.round((100 * xs.filter((p) => p.dir === "improved").length) / Math.max(1, xs.length));
  const panels = [];
  let untested = 0, undated = 0;
  for (const k of KINDS) {
    let rs = all.filter((d) => kindOf(d) === k && (!split || split.of(d)));
    if (byStudy) rs = studyUnits(rs, (d) => `${d.study}${split ? `|${split.of(d)}` : ""}`);
    const dated = rs.filter((d) => dateOf(d)); undated += rs.length - dated.length;
    const tested = dated.filter((d) => DIRS.includes(directionOf(d)));
    untested += dated.length - tested.length;
    if (!tested.length) continue;
    const pts = tested.map((d) => ({ d, w: dateOf(d), dir: directionOf(d), g: split ? split.of(d) : null })).sort((a, b) => a.w.t - b.w.t);
    const half = Math.floor(pts.length / 2), early = pts.slice(0, half), late = pts.slice(half);
    panels.push({ k, pts, count: (dir) => pts.filter((p) => p.dir === dir).length,
      early: { n: early.length, share: share(early), upTo: early.length ? early[early.length - 1].w.t : null }, late: { n: late.length, share: share(late) },
      byYear: d3.rollups(pts, (v) => ({ n: v.length, better: v.filter((p) => p.dir === "improved").length }), (p) => p.w.year).sort((a, b) => a[0] - b[0]),
      // per year, the points by direction (the bar figure under the lines, the user, 3 Dec 2026)
      byYearDir: d3.rollups(pts, (v) => Object.fromEntries(DIRS.map((dir) => [dir, v.filter((p) => p.dir === dir)])), (p) => p.w.year).sort((a, b) => a[0] - b[0]) });
  }
  return { types, task, byStudy, panels, untested, undated,
    nRan: new Set(all.filter((d) => { const p = paperOf.get(d.title); return p && p.ran; }).map((d) => d.title)).size, nAll: new Set(all.map((d) => d.title)).size };
}

// The size of the effect year by year (the user, 3 Dec 2026): for time saved and output quality, the headline estimates with a
// percent change in the better direction (positive = the AI arm did better; for time, it took less), dated as above; counted per
// estimate, or once per study (the study's value is the median of its estimates, common.js studyUnits). A test is not needed.
// Per year: the median, the quartiles and the number of points.
export function effectByYear(model, { mode, basis, task, countBy }) {
  const paperOf = new Map(model.papers.map((p) => [p.title, p]));
  const dateOf = (d) => { const p = paperOf.get(d.title); return p ? when(basis === "ran" ? p.ran : (p.date || p.year)) : null; };
  const every = directionRows(model, KINDS, mode);
  const types = [...d3.rollup(every, (v) => nStudies(v), (d) => d.taskLabel || "other")].filter(([k, ns]) => k !== "other" && ns >= 3).sort((a, b) => b[1] - a[1]);
  if (task && !types.some(([k]) => k === task)) task = "";
  const all = task ? every.filter((d) => (d.taskLabel || "other") === task) : every;
  const byStudy = countBy === "studies";
  const panels = [];
  let noPct = 0, undated = 0;
  for (const k of KINDS) {
    let rs = all.filter((d) => kindOf(d) === k);
    if (byStudy) rs = studyUnits(rs, (d) => d.study);
    const withPct = rs.filter((d) => d.pct && Number.isFinite(d.pct.v)); noPct += rs.length - withPct.length;
    const dated = withPct.filter((d) => dateOf(d)); undated += withPct.length - dated.length;
    if (!dated.length) continue;
    const pts = dated.map((d) => ({ d, w: dateOf(d), v: d.pct.v })).sort((a, b) => a.w.t - b.w.t);
    const years = d3.rollups(pts, (v) => {
      const xs = v.map((p) => p.v).sort(d3.ascending);
      return { pts: v, n: v.length, studies: nStudies(v.map((p) => p.d)), median: d3.quantileSorted(xs, 0.5), q1: d3.quantileSorted(xs, 0.25), q3: d3.quantileSorted(xs, 0.75) };
    }, (p) => p.w.year).sort((a, b) => a[0] - b[0]);
    panels.push({ k, pts, years, median: median(pts.map((p) => p.v)) });
  }
  return { types, task, byStudy, panels, noPct, undated,
    nRan: new Set(all.filter((d) => { const p = paperOf.get(d.title); return p && p.ran; }).map((d) => d.title)).size, nAll: new Set(all.map((d) => d.title)).size };
}
