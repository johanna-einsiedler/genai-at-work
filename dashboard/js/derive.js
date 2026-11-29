// derive.js — joins and derivations over a Metalens release of the extraction preset.
//
// The release has four units (entries = tasks, arms, outcomes, results); every row carries the
// system columns (_study, _title, _doi, _year, _journal, _entry, _status), the task's columns and
// its own. Arm fields are not on a result row, so results are joined to arms here; the reference
// row of a contrast (same task, arm = vs_arm, outcome, subgroup, horizon, no vs_arm) is found here
// too. Nothing is computed that the paper did not report, except the two normalisations below.

export const Z = 1.959964;
const d3 = window.d3;

// One estimate per study × task, the page's own "headline" rule: among the rows given (main role, full sample,
// against the task's reference arm, on a common scale), (a) the task's primary horizon — the one
// the most outcome × arm pairs share; (b) the first treatment arm the paper defines (T1 before T2);
// (c) the first outcome the paper defines, work performance before behaviour, subjective reports
// and learning; (d) the first estimate id. Deterministic, and the same rule in scripts/dashboard/check.py.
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
export const NOT_RATIO = /scale|likert|coefficient|\blog\b|\blog |standardi[sz]ed|\bsds?\b|index|z-?score|correlation|slope|grade|score|rating|points?\b/i;

const num = (v) => (typeof v === "number" && Number.isFinite(v) ? v : (typeof v === "string" && v.trim() !== "" && Number.isFinite(+v) ? +v : null));
const str = (v) => (v == null ? "" : String(v));
export const code = (v) => str(Array.isArray(v) ? v[0] : v).replace(/^other:\s*/, "").trim();   // "other: term" → term

// Hedges' g from two arms' mean, sd and n (J-corrected), as scripts/extraction/merge.py
export function hedgesG(m1, m2, s1, s2, n1, n2) {
  if ([m1, m2, s1, s2, n1, n2].some((x) => x == null) || n1 < 2 || n2 < 2) return null;
  const df = n1 + n2 - 2, sp = Math.sqrt(((n1 - 1) * s1 * s1 + (n2 - 1) * s2 * s2) / df);
  if (!(sp > 0)) return null;
  const j = 1 - 3 / (4 * df - 1), g = j * (m1 - m2) / sp;
  const se = Math.sqrt((n1 + n2) / (n1 * n2) + g * g / (2 * (n1 + n2)));
  return { g, lo: g - Z * se, hi: g + Z * se, se };
}

// the role of a result row: a reference row has no vs_arm; the rest say so in result_notes
export function roleOf(r) {
  if (r.get("vs_arm") == null || r.get("vs_arm") === "") return "reference";
  if (r.get("is_main") === true) return "main";
  const m = /^(?:\[runs:[\s\S]*?\]\s*)?(main|supporting|robustness)\b/i.exec(str(r.get("result_notes")));   // past the note of how the runs differed
  return m ? m[1].toLowerCase() : "supporting";
}

const key = (rec, task, arm, outcome, subgroup, horizon) => [rec, task, arm, outcome, subgroup || "", horizon || ""].join("|");

// a label for an option code from a column's options, else the code with underscores as spaces
export function labelFor(table, column, value) {
  const c = table && table.col(column), v = code(value);
  const o = c && c.options && c.options.find((x) => x.value === v || x.code === v);
  return o ? (o.label || v) : v.replace(/_/g, " ");
}

export function buildModel(release, tables, studies, extra = {}) {
  const refMeans = (extra.refMeans && extra.refMeans.means) || {};   // scripts/dashboard/ref_means.py: the targeted pass's reference means
  const normS = (x) => String(x == null ? "" : x).split(/\s+/).join(" ").trim().toLowerCase();
  const { results, arms, entries, outcomes } = tables;
  const armBy = new Map(), refBy = new Map(), outcomeBy = new Map();
  for (const a of arms.rows) armBy.set(`${a.rec.id}|${a.get("arm_id")}`, a);
  for (const o of outcomes.rows) outcomeBy.set(`${o.rec.id}|${o.get("outcome_id")}`, o);
  for (const r of results.rows) if (roleOf(r) === "reference")
    refBy.set(key(r.rec.id, r.get("task_id"), r.get("arm"), r.get("outcome"), r.get("subgroup"), r.get("horizon")), r);
  // arms in which no person did the work (participant type or control type ai_alone): every row with such an arm on either side
  // is left out — the analysis compares people working with the AI against people working without it (the user, 20 Nov 2026;
  // scripts/dashboard/check.py ai_alone_keys)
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

  const rows = kept.map((r) => {
    const role = roleOf(r);
    const arm = armBy.get(`${r.rec.id}|${r.get("arm")}`), vs = armBy.get(`${r.rec.id}|${r.get("vs_arm")}`);
    const ref = role === "reference" ? null : refBy.get(key(r.rec.id, r.get("task_id"), r.get("vs_arm"), r.get("outcome"), r.get("subgroup"), r.get("horizon"))) || null;
    const direction = code(r.get("direction")), sign = direction === "down" ? -1 : 1;
    const effType = code(r.get("effect_type")), ev = num(r.get("effect_value"));
    const lo = num(r.get("ci_low")), hi = num(r.get("ci_high"));
    const mean = num(r.get("mean")), sd = num(r.get("sd")), n = num(r.get("n"));
    let refMean = ref ? num(ref.get("mean")) : null, refSd = ref ? num(ref.get("sd")) : null, refN = ref ? num(ref.get("n")) : null, refFrom = refMean != null ? "record" : "";
    if (refMean == null && role !== "reference") {            // the reference mean the targeted pass read from the paper's text (29 Nov 2026)
      const rm = refMeans[[r.get("_title"), r.get("task_id"), r.get("vs_arm"), normS(r.get("measure")), normS(r.get("subgroup") || "full sample"), normS(r.get("horizon"))].join("|")];
      if (rm && rm.mean != null) { refMean = rm.mean; refSd = rm.sd ?? null; refN = rm.n ?? null; refFrom = "pass"; }
    }
    // AI against no AI (the user, 25 Nov 2026; scripts/dashboard/check.py is_ai_vs_no_ai): the contrast ai_vs_no_ai or pre_vs_post,
    // or an interaction whose reference arm is a no-AI arm; the effects and who-benefits figures draw only these rows
    const contrast = code(r.get("contrast_type"));
    const aiVsNoAi = role !== "reference" && (contrast === "ai_vs_no_ai" || contrast === "pre_vs_post"
      || (contrast === "interaction" && !!vs && ["no_ai_concurrent", "no_ai_prior", "no_ai_after", "placebo_tool"].includes(code(vs.get("control_type")))));
    const d = { row: r, i: r.i, paper: r.paper, rec: r.rec, role, arm, vs, ref, refFrom, refMean, direction, effType, contrast, aiVsNoAi,
      isMain: r.get("is_main") === true, status: r.get("_status") || "unverified",
      study: studyOf(r), report: reportOfRow(r), title: r.get("_title"), task: r.get("task_id"), taskName: r.get("task_name"), taskLabel: code(r.get("task_label")),
      outcomeClass: code(r.get("outcome_class")), findingType: code(r.get("finding_type")), measure: str(r.get("measure")), unit: str(r.get("measure_unit")),
      subgroup: str(r.get("subgroup")), horizon: str(r.get("horizon")), effUnits: str(r.get("effect_units")), effReported: str(r.get("effect_reported")),
      p: str(r.get("p_reported")) || (num(r.get("p_value")) != null ? String(r.get("p_value")) : ""),
      pct: null, g: null, columns: [] };
    if (role !== "reference") {
      // % change vs the reference arm. A derived % needs a ratio scale: counts, times, rates and
      // shares, not scores, scales, coefficients or logs — a reported percent change is always taken.
      const ratioScale = refMean != null && refMean > 0 && !NOT_RATIO.test(d.unit) && !NOT_RATIO.test(d.measure);
      // a sign the stating sentence contradicts, with no means to decide it: the printed value stays out of both panels until a coder looks
      const signOk = !/sign unverified/i.test(str(r.get("result_notes")));
      if (effType === "percent_change" && ev != null && signOk) {
        d.pct = { v: ev, lo, hi, how: "reported as a percent change", cols: ["effect_value", "ci_low", "ci_high"] };
      } else if (effType === "mean_difference" && ev != null && ratioScale && signOk) {
        const f = 100 / refMean;
        d.pct = { v: ev * f, lo: lo == null ? null : lo * f, hi: hi == null ? null : hi * f, how: refFrom === "pass" ? "mean difference ÷ the reference arm's mean (read from the paper's text by the targeted pass)" : "mean difference ÷ the reference arm's mean", cols: ["effect_value", "ci_low", "ci_high"], refCols: refFrom === "pass" ? [] : ["mean"] };
      } else if ((effType === "regression_coefficient" || effType === "difference_in_differences") && ev != null && ratioScale && signOk && !/^(sds?|standard deviations?|sd units?|log|logs|log points?)$/i.test(d.effUnits.trim())) {
        const f = 100 / refMean;                                          // a coefficient in the outcome's units, as meta.py pools it (29 Nov 2026)
        d.pct = { v: ev * f, lo: lo == null ? null : lo * f, hi: hi == null ? null : hi * f, how: `${effType === "regression_coefficient" ? "coefficient" : "difference-in-differences"} ÷ the reference arm's mean${refFrom === "pass" ? " (read from the paper's text by the targeted pass)" : ""}`, cols: ["effect_value", "ci_low", "ci_high"], refCols: refFrom === "pass" ? [] : ["mean"] };
      } else if (effType === "ratio" && ev != null && signOk) {
        d.pct = { v: (ev - 1) * 100, lo: lo == null ? null : (lo - 1) * 100, hi: hi == null ? null : (hi - 1) * 100, how: "ratio − 1", cols: ["effect_value", "ci_low", "ci_high"] };
      } else if (mean != null && ratioScale && (effType === "" || effType === "mean_difference")) {
        d.pct = { v: (mean - refMean) / refMean * 100, lo: null, hi: null, how: refFrom === "pass" ? "the two arms' means (the reference mean read from the paper's text by the targeted pass)" : "the two arms' means", cols: ["mean"], refCols: refFrom === "pass" ? [] : ["mean"] };
      }
      // standardised
      if (effType === "standardized_difference" && ev != null && signOk) {
        d.g = { v: ev, lo, hi, how: "reported as a standardised difference", cols: ["effect_value", "ci_low", "ci_high"] };
      } else {
        const hg = hedgesG(mean, refMean, sd, refSd, n, refN);
        if (hg) d.g = { v: hg.g, lo: hg.lo, hi: hg.hi, how: "Hedges' g from the two arms' mean, SD and n", cols: ["mean", "sd", "n"], refCols: ["mean", "sd", "n"] };
      }
      for (const k of ["pct", "g"]) if (d[k]) {
        d[k].raw = d[k].v; d[k].v *= sign;
        if (sign < 0) { const t = d[k].lo; d[k].lo = d[k].hi == null ? null : -d[k].hi; d[k].hi = t == null ? null : -t; }
        d[k].v = d[k].v == null ? null : d[k].v; d[k].flipped = sign < 0;
      }
    }
    return d;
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

export function counts(model) {
  const c = { rows: model.rows.length, reference: 0, main: 0, supporting: 0, robustness: 0, pct: 0, g: 0, pctBy: {}, gBy: {}, nativeOnly: 0 };
  for (const d of model.rows) {
    c[d.role] = (c[d.role] || 0) + 1;
    if (d.role === "reference") continue;
    if (d.pct) { c.pct++; c.pctBy[d.pct.how] = (c.pctBy[d.pct.how] || 0) + 1; }
    if (d.g) { c.g++; c.gBy[d.g.how] = (c.gBy[d.g.how] || 0) + 1; }
    if (!d.pct && !d.g) c.nativeOnly++;
  }
  return c;
}
