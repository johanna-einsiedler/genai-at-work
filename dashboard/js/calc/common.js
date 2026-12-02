// common.js — the rules more than one figure uses: which estimates are the headline ones, the direction of an estimate and of a
// study's estimates, the median. The numbers of a single estimate (its percent change, its test, its direction) are not computed
// here: they come with the row, from scripts/dashboard/estimates.py.

const d3 = window.d3;

export const kindOf = (d) => d.findingType || "other";
// task types after the labels (the user, 27 Nov 2026): the single-task labels by size, then bundles, general work, other and the
// entries that are no task
export const tailRank = (k) => ({ bundle: 1, general_work: 2, other: 3, not_a_task: 4 }[k] || 0);
export const nStudies = (rows) => new Set(rows.map((d) => d.study)).size;
export const pctText = (v) => (v == null ? "—" : `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`);
export const median = (xs) => { const v = xs.filter((x) => x != null && Number.isFinite(x)).sort((a, b) => a - b); if (!v.length) return null; const m = v.length >> 1; return v.length % 2 ? v[m] : (v[m - 1] + v[m]) / 2; };

// One estimate per study × task, the page's own headline rule for the papers without a headline file: among the rows given
// (main role, full sample), (a) the task's primary horizon — the one the most outcome × arm pairs share; (b) the first
// treatment arm the paper defines (T1 before T2); (c) the first outcome the paper defines, work performance before behaviour,
// subjective reports and learning; (d) the first estimate id. Deterministic.
const CLASS_RANK = { performance: 0, behaviour: 1, subjective: 2, learning: 3, labour_market: 4 };
const nat = (a, b) => String(a ?? "").localeCompare(String(b ?? ""), undefined, { numeric: true });
function pickHeadlines(rows, byOutcome = false) {
  // papers with a headline file (load.js, from scripts/extraction/headlines.py) take its rows: one per outcome kind × task ×
  // arm pair, the abstract's claim deciding where it names one; the rule above serves the papers without one
  const out = rows.filter((d) => d.headline === true);
  rows = rows.filter((d) => d.headline === undefined);
  for (const [, rs] of d3.groups(rows, (d) => `${d.rec.id}|${d.task}${byOutcome ? `|${d.row.get("outcome")}` : ""}`)) {
    const hz = d3.rollups(rs, (v) => new Set(v.map((d) => `${d.row.get("outcome")}|${d.row.get("arm")}`)).size, (d) => d.horizon)
      .sort((a, b) => b[1] - a[1])[0][0];
    const cand = rs.filter((d) => d.horizon === hz).sort((a, b) => nat(a.row.get("arm"), b.row.get("arm"))
      || (CLASS_RANK[a.outcomeClass] ?? 9) - (CLASS_RANK[b.outcomeClass] ?? 9) || nat(a.row.get("outcome"), b.row.get("outcome")) || nat(a.row.get("estimate"), b.row.get("estimate")));
    out.push(cand[0]);
  }
  return out;
}
// the rows a headline is picked among: the release's headline rows where the paper has a headline file, else its main
// full-sample rows
const candidate = (d) => d.headline === true || (d.headline === undefined && d.role === "main" && !d.subgroupRow);
// the headline estimates among some rows
export function headlines(rows) {
  const ids = new Set(pickHeadlines(rows.filter(candidate)).map((d) => d.i));
  return rows.filter((d) => ids.has(d.i));
}
// some contrast rows under a figure's mode: "main", the headline estimates; "estimates", every main specification for the full
// sample; "all", those plus the subgroup, supporting and robustness rows
export function underMode(rows, mode) {
  if (mode === "all") return rows;
  if (mode === "estimates") return rows.filter((d) => d.role === "main" && !d.subgroupRow);
  return headlines(rows);
}

// the direction of an estimate: improved or worse when the paper's test rejects at 5%, null (no clear effect) when it does not,
// notest when the row carries no test; no value when the row has no effect to sign. A unit of several estimates carries _dir.
export const directionOf = (d) => (d._dir !== undefined ? d._dir : d.dir);
export const isTested = (d) => { const c = directionOf(d); return !!c && c !== "notest"; };

// several estimates counted once (by default per study and task type): improved when every tested estimate is significantly
// better, worse when every one is significantly worse, otherwise no clear or mixed effect (null), and notest when none has a test
export function studyUnits(rows, keyOf = (d) => `${d.study}|${d.taskLabel || "other"}`) {
  const by = new Map();
  for (const d of rows) { const k = keyOf(d); if (!by.has(k)) by.set(k, []); by.get(k).push(d); }
  return [...by.values()].map((items) => {
    const dirs = items.map(directionOf).filter(Boolean), tested = dirs.filter((x) => x !== "notest");
    const dir = !tested.length ? "notest" : tested.every((x) => x === "improved") ? "improved" : tested.every((x) => x === "worse") ? "worse" : "null";
    const pcts = items.filter((d) => d.pct).map((d) => d.pct.v);
    return { ...items[0], _dir: dir, _items: items, _n: Object.fromEntries(["improved", "null", "worse", "notest"].map((k) => [k, dirs.filter((x) => x === k).length])),
      pct: pcts.length ? { ...items[0].pct, v: median(pcts), lo: null, hi: null, how: "median of the study's estimates" } : null };
  });
}
