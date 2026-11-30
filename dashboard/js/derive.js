// derive.js — a Metalens release of the extraction preset as one row per estimate: the joins.
//
// The release has four units (entries = tasks, arms, outcomes, results); every row carries the system columns (_study,
// _title, _doi, _year, _journal, _entry, _status), the task's columns and its own. Arm fields are not on a result row, so
// results are joined to arms here, and each contrast to its reference row (same task, arm = vs_arm, outcome, subgroup,
// horizon, no vs_arm). No number is derived here: an estimate's role, its percent change against the reference arm, its
// standardised difference, its direction and test come from data/<release>/estimates.json, which
// scripts/dashboard/estimates.py computes once for the page and the pooled model alike.

const d3 = window.d3;

// One estimate per study × task, the page's own "headline" rule: among the rows given (main role, full sample,
// against the task's reference arm, on a common scale), (a) the task's primary horizon — the one
// the most outcome × arm pairs share; (b) the first treatment arm the paper defines (T1 before T2);
// (c) the first outcome the paper defines, work performance before behaviour, subjective reports
// and learning; (d) the first estimate id. Deterministic.
export const CLASS_RANK = { performance: 0, behaviour: 1, subjective: 2, learning: 3, labour_market: 4 };
const nat = (a, b) => String(a ?? "").localeCompare(String(b ?? ""), undefined, { numeric: true });
export function pickHeadlines(rows, byOutcome = false) {
  // papers with a headline file (load.js, from scripts/extraction/headlines.py) take its rows: one per outcome kind × task ×
  // arm pair, the abstract's claim deciding where it names one; the rule below serves the papers without one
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
const str = (v) => (v == null ? "" : String(v));
export const code = (v) => str(Array.isArray(v) ? v[0] : v).replace(/^other:\s*/, "").trim();   // "other: term" → term
const isReference = (r) => r.get("vs_arm") == null || r.get("vs_arm") === "";                  // a reference row has no reference arm of its own

const key = (rec, task, arm, outcome, subgroup, horizon) => [rec, task, arm, outcome, subgroup || "", horizon || ""].join("|");

// a label for an option code from a column's options, else the code with underscores as spaces
export function labelFor(table, column, value) {
  const c = table && table.col(column), v = code(value);
  const o = c && c.options && c.options.find((x) => x.value === v || x.code === v);
  return o ? (o.label || v) : v.replace(/_/g, " ");
}

export function buildModel(release, tables, studies, extra = {}) {
  const est = (extra.estimates && extra.estimates.rows) || {};       // scripts/dashboard/estimates.py: what is derived from each estimate
  const { results, arms, entries, outcomes } = tables;
  const armBy = new Map(), refBy = new Map(), outcomeBy = new Map();
  for (const a of arms.rows) armBy.set(`${a.rec.id}|${a.get("arm_id")}`, a);
  for (const o of outcomes.rows) outcomeBy.set(`${o.rec.id}|${o.get("outcome_id")}`, o);
  for (const r of results.rows) if (isReference(r))
    refBy.set(key(r.rec.id, r.get("task_id"), r.get("arm"), r.get("outcome"), r.get("subgroup"), r.get("horizon")), r);
  // arms in which no person did the work (participant type or control type ai_alone): every row with such an arm on either side
  // is left out — the analysis compares people working with the AI against people working without it (the user, 20 Nov 2026)
  const aiAlone = new Set(arms.rows.filter((a) => code(a.get("sample_population_type")) === "ai_alone" || code(a.get("control_type")) === "ai_alone")
    .map((a) => `${a.rec.id}|${a.get("arm_id")}`));
  const kept = results.rows.filter((r) => !aiAlone.has(`${r.rec.id}|${r.get("arm")}`) && !aiAlone.has(`${r.rec.id}|${r.get("vs_arm")}`));
  // one label per paper: papers that share an author-year label ("Zhang et al. (2026)" was three papers) get a, b, c after the
  // year, in the order they appeared (the sidecar's date, then the title) (the user's question, 26 Nov 2026)
  const sideDate = new Map(Object.values((studies && studies.studies) || {}).map((x) => [x.title || "", String(x.date || "")]));
  const titlesBy = new Map();
  for (const r of [...entries.rows, ...results.rows]) {
    const l = r.get("_study"), t = r.get("_title"); if (!l || !t) continue;
    if (!titlesBy.has(l)) titlesBy.set(l, new Set()); titlesBy.get(l).add(t);
  }
  const studyLabel = new Map();
  for (const [l, ts] of titlesBy) {
    const list = [...ts].sort((a, b) => (sideDate.get(a) || "").localeCompare(sideDate.get(b) || "") || a.localeCompare(b));
    list.forEach((t, i) => studyLabel.set(t, list.length < 2 ? l
      : /\((\d{4})\)\s*$/.test(l) ? l.replace(/\((\d{4})\)\s*$/, `($1${"abcdefghij"[i] || i + 1})`) : `${l} (${"abcdefghij"[i] || i + 1})`));
  }
  // one trial reported twice (same_study.SAME_TRIAL, through the exclusions sidecar): the member report takes the primary's study
  // label, so that every count of studies counts the trial once, and keeps its own label as the report (the user, 27 Nov 2026)
  const reportOf = new Map();
  for (const [m, x] of Object.entries((studies && studies.same_trial) || {})) {
    const mt = x.title, pt = x.primary_title;
    if (mt && pt && studyLabel.has(pt)) { reportOf.set(mt, studyLabel.get(mt) || mt); studyLabel.set(mt, studyLabel.get(pt)); }
  }
  const studyOf = (r) => studyLabel.get(r.get("_title")) || r.get("_study");
  const reportOfRow = (r) => reportOf.get(r.get("_title")) || null;

  const side = (x) => (x ? { v: x.v, lo: x.lo ?? null, hi: x.hi ?? null, how: x.how, cols: x.cols || [], refCols: x.ref_cols, raw: x.raw, flipped: !!x.flipped } : null);
  const rows = kept.map((r) => {
    const e = isReference(r) ? null : est[r.i] || {};
    const role = e ? e.role || "supporting" : "reference";
    const arm = armBy.get(`${r.rec.id}|${r.get("arm")}`), vs = armBy.get(`${r.rec.id}|${r.get("vs_arm")}`);
    const ref = e ? refBy.get(key(r.rec.id, r.get("task_id"), r.get("vs_arm"), r.get("outcome"), r.get("subgroup"), r.get("horizon"))) || null : null;
    return { row: r, i: r.i, paper: r.paper, rec: r.rec, role, arm, vs, ref,
      // from estimates.json: AI against no AI (the effects and who-benefits figures draw only these rows), the full sample, the
      // reference mean and where it is from, the effect in the paper's units in the better direction, the test and the direction,
      // the percent change and the standardised difference
      aiVsNoAi: !!(e && e.vs), full: e ? !!e.full : true, signUnverified: !!(e && e.sign_unverified), refFrom: (e && e.ref_from) || "", refMean: e && e.ref_mean != null ? e.ref_mean : null,
      native: e && e.native != null ? e.native : null, sig: e && e.sig != null ? e.sig : null, dir: (e && e.dir) || null,
      pct: side(e && e.pct), g: side(e && e.g),
      direction: code(r.get("direction")), effType: code(r.get("effect_type")), contrast: code(r.get("contrast_type")),
      isMain: r.get("is_main") === true, status: r.get("_status") || "unverified",
      study: studyOf(r), report: reportOfRow(r), title: r.get("_title"), task: r.get("task_id"), taskName: r.get("task_name"), taskLabel: code(r.get("task_label")),
      outcomeClass: code(r.get("outcome_class")), findingType: code(r.get("finding_type")), measure: str(r.get("measure")), unit: str(r.get("measure_unit")),
      subgroup: str(r.get("subgroup")), horizon: str(r.get("horizon")), effUnits: str(r.get("effect_units")), effReported: str(r.get("effect_reported")),
      p: str(r.get("p_reported")) || (r.get("p_value") != null ? String(r.get("p_value")) : ""), columns: [] };
  });

  // papers: one entry per record set (a paper = the rows' _title), with its tasks, arms and the sidecar study fields
  const papers = new Map();
  for (const e of entries.rows) {
    const t = e.get("_title"); if (!papers.has(t)) papers.set(t, { title: t, study: studyOf(e), report: reportOfRow(e), doi: e.get("_doi"), year: e.get("_year"), journal: e.get("_journal"), paper: e.paper, tasks: [], arms: [], rows: [], recIds: new Set() });
    const p = papers.get(t); p.tasks.push(e); p.recIds.add(e.rec.id);
  }
  for (const a of arms.rows) { const p = papers.get(a.get("_title")); if (p) p.arms.push(a); }
  for (const d of rows) { const p = papers.get(d.title); if (p) p.rows.push(d); }
  for (const p of papers.values()) {
    const rid = (studies && studies.studies) ? Object.keys(studies.studies).find((k) => (studies.studies[k].title || "") === p.title) : null;
    p.rid = rid; p.fields = rid ? studies.studies[rid].fields : {}; p.authors = rid ? (studies.studies[rid].authors || []) : [];
  }
  for (const d of rows) { const p = papers.get(d.title); d.fields = (p && p.fields) || {}; }   // the study's fields on every row, for the study-level filters and splits
  return { rows, papers: [...papers.values()].sort((a, b) => (a.year || 0) - (b.year || 0) || a.study.localeCompare(b.study)), armBy, outcomeBy,
    aiAloneLeftOut: results.rows.length - kept.length, aiAloneArms: aiAlone.size };
}
