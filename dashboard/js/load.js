// load.js — the release, its tables, the sidecar and the derived model, for every page of the site.
import { loadRelease } from "../lib/metalens-dash.js";
import { buildModel, labelFor, code } from "./derive.js";
import { acronyms } from "./charts/shared.js";

export async function loadAll(opts = {}) {
  const DATA = new URL("../data/", import.meta.url);              // the same folder from index.html, papers.html and papers/<rid>.html
  const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
  // ?release=<folder under data/> shows another release (the headless dump of scripts/analysis/section_summary.py reads the
  // previous release this way; a reader can compare); the folder name only, nothing else is read from the query
  const q = new URLSearchParams(location.search).get("release");
  if (q && /^[\w.-]+$/.test(q)) cfg.release = q;
  const release = await loadRelease(new URL(cfg.release, DATA).href);
  const meta = release.meta;
  const tables = {};
  for (const u of meta.units) tables[u.id] = await release.table(u.id);
  let studies = null;
  try { const r = await fetch(new URL(`${cfg.release}/studies.json`, DATA), { cache: "no-cache" }); if (r.ok) studies = await r.json(); } catch (e) { /* no sidecar */ }
  let subgroups = {};
  try { const r = await fetch(new URL(`${cfg.release}/subgroups.json`, DATA), { cache: "no-cache" }); if (r.ok) subgroups = await r.json(); } catch (e) { /* no mapping yet */ }
  let headlines = null;                                            // scripts/extraction/headlines.py: one headline per outcome kind × task × arm pair, per paper
  try { const r = await fetch(new URL(`${cfg.release}/headlines.json`, DATA), { cache: "no-cache" }); if (r.ok) headlines = await r.json(); } catch (e) { /* no sidecar */ }
  let descriptions = null;                                         // plain-English task descriptions, samples and how_measured from estimands.json
  try { const r = await fetch(new URL(`${cfg.release}/descriptions.json`, DATA), { cache: "no-cache" }); if (r.ok) descriptions = await r.json(); } catch (e) { /* optional sidecar */ }
  let taskTypes = null;                                            // scripts/dashboard/task_types.py: the task types and labels of 26 Nov 2026
  try { const r = await fetch(new URL(`${cfg.release}/task_types.json`, DATA), { cache: "no-cache" }); if (r.ok) taskTypes = await r.json(); } catch (e) { /* optional sidecar */ }
  let complexity = null;                                           // scripts/dashboard/complexity_data.py: the pairwise complexity positions
  try { const r = await fetch(new URL(`${cfg.release}/complexity.json`, DATA), { cache: "no-cache" }); if (r.ok) complexity = await r.json(); } catch (e) { /* optional sidecar */ }
  let exclusions = null;                                           // scripts/dashboard/exclusions.py: papers the analysis leaves out, trials reported twice
  try { const r = await fetch(new URL(`${cfg.release}/exclusions.json`, DATA), { cache: "no-cache" }); if (r.ok) exclusions = await r.json(); } catch (e) { /* optional sidecar */ }
  // scripts/dashboard/estimates.py: every number derived from an estimate (role, percent change, direction, test); required
  const er = await fetch(new URL(`${cfg.release}/estimates.json`, DATA), { cache: "no-cache" });
  if (!er.ok) throw new Error(`${cfg.release}/estimates.json is missing: run python3 -m scripts.dashboard.estimates --release dashboard/data/${cfg.release}`);
  const estimates = await er.json();
  // a file of another release, or of other tables, would hand every row another row's numbers without a sign of it
  const nRows = tables.results && tables.results.rows ? tables.results.rows.length : null;
  if ((estimates.release && estimates.release !== cfg.release) || (estimates.results_rows != null && nRows != null && estimates.results_rows !== nRows))
    throw new Error(`${cfg.release}/estimates.json does not belong to this release's tables: run python3 -m scripts.dashboard.estimates --release dashboard/data/${cfg.release}`);
  // the papers the analysis leaves out (other reports of an included study, papers excluded on review) go before the model is built
  const dropped = { ...((exclusions && exclusions.dropped) || {}), ...((exclusions && exclusions.auto) || {}) };   // confirmed, and the automatic filter's
  const droppedTitles = new Set(Object.values(dropped).map((x) => x.title).filter(Boolean));
  if (droppedTitles.size) for (const t of Object.values(tables)) if (t && t.rows) t.rows = t.rows.filter((r) => !droppedTitles.has(r.get("_title")));
  if (studies) studies.same_trial = (exclusions && exclusions.same_trial) || {};
  // the reader's choice of papers (opts.papers: a Set of study ids, js/paper-filter.js): the papers on offer are listed first,
  // then every table keeps only the chosen ones, as with the exclusions, so that every figure is drawn from the same subset
  const titleOf = (rid) => (studies && studies.studies && studies.studies[rid] ? studies.studies[rid].title || "" : "");
  const onOffer = new Set(((tables.entries && tables.entries.rows) || []).map((r) => r.get("_title")).filter(Boolean));
  const ridByTitle = new Map(Object.keys((studies && studies.studies) || {}).map((k) => [titleOf(k), k]));
  const allPapers = [...onOffer].filter((t) => ridByTitle.has(t)).map((t) => {
    const s = studies.studies[ridByTitle.get(t)], au = s.authors || [];
    const who = au.length ? `${String(au[0]).split(",")[0].trim()}${au.length > 1 ? " et al." : ""}` : "";
    return { id: ridByTitle.get(t), title: t, meta: [who, s.date ? String(s.date).slice(0, 4) : ""].filter(Boolean).join(", ") };
  });
  const chosen = opts.papers ? new Set([...opts.papers].map(titleOf).filter(Boolean)) : null;
  if (chosen && chosen.size) for (const t of Object.values(tables)) if (t && t.rows) t.rows = t.rows.filter((r) => chosen.has(r.get("_title")));
  const model = buildModel(release, tables, studies, { estimates });
  model.dropped = dropped;
  model.chosen = chosen && chosen.size ? new Set(opts.papers) : null;    // study ids of the reader's choice, or null
  applyTaskTypes(model, tables, taskTypes);
  // the entries that are no work task (surveys and tests, the AI's own output, programme or market results, steps of another
  // entry, pooled analyses) leave every figure and count (the user, 27 Nov 2026); they stay in the records and on the study pages
  const notTask = (d) => d.taskLabel === "not_a_task";                       // the rows of every table answer the new label (applyTaskTypes)
  const outRows = model.rows.filter(notTask), outEntries = model.papers.flatMap((p) => p.tasks.filter((e) => e.get("task_label") === "not_a_task"));
  model.leftOut = { entries: outEntries.length, estimates: outRows.filter((d) => d.role !== "reference").length, papers: new Set(outEntries.map((e) => e.get("_title"))).size };
  if (outEntries.length) {
    model.rows = model.rows.filter((d) => !notTask(d));
    for (const p of model.papers) {
      p.rows = p.rows.filter((d) => !notTask(d));
      p.tasks = p.tasks.filter((e) => e.get("task_label") !== "not_a_task");
      p.arms = p.arms.filter((a) => a.get("task_label") !== "not_a_task");
    }
    model.papers = model.papers.filter((p) => p.tasks.length || p.rows.length);
  }
  const tDesc = (descriptions && descriptions.tasks) || {}, oDesc = (descriptions && descriptions.outcomes) || {};
  for (const d of model.rows) {
    d.subgroupRow = !d.full;
    const tKey = `${String(d.title || "").trim().toLowerCase()}|${d.task || ""}`;
    const td = tDesc[tKey];
    if (td) { d.taskDesc = td.desc || ""; d.taskSample = td.sample || ""; }
    const oid = d.row.get("outcome");
    const od = oDesc[`${String(d.title || "").trim().toLowerCase()}|${oid || ""}`];
    const oRow = model.outcomeBy && model.outcomeBy.get(`${d.rec.id}|${oid}`);
    d.howMeasured = (od && od.how) || (oRow ? String(oRow.get("how_measured") || "").trim() : "");
  }
  // d.headline: true/false when the paper has a headline file (the sidecar's rule), undefined otherwise (the page's own rule applies)
  const byRid = (headlines && headlines.papers) || {};
  for (const p of model.papers) {
    const h = p.rid ? byRid[p.rid] : null;
    if (!h) continue;
    const ids = new Set(h.headlines || []), ex = new Set(h.excluded || []);
    for (const d of p.rows) { const id = String(d.row.get("estimate") ?? ""); d.headline = ids.has(id); d.component = ex.has(id); }
  }
  model.headlines = headlines;
  // p.date: when the paper appeared (the sidecar's date, else none); p.ran: when its study started ("YYYY-MM" or "YYYY")
  const fv = (s, n) => { const x = s && s.fields && s.fields[n]; return x && typeof x === "object" && !Array.isArray(x) ? x.value : x; };
  for (const p of model.papers) {
    const s = studies && studies.studies && p.rid ? studies.studies[p.rid] : null;
    p.date = s && s.date ? s.date : null;
    const y = fv(s, "period_start_year"), mo = fv(s, "period_start_month");
    p.ran = Number.isInteger(y) && y > 1900 ? (Number.isInteger(mo) && mo >= 1 && mo <= 12 ? `${y}-${String(mo).padStart(2, "0")}` : `${y}`) : null;
  }
  const pretty = (s) => { s = String(s).replace(/^productivity_effect\s+/i, "Productivity: ").replace(/_/g, " "); return acronyms(s.charAt(0).toUpperCase() + s.slice(1)); };
  const labelOf = (table, column, value, sc) => {
    if (table) return pretty(labelFor(table, column, value));
    const lab = sc && sc.labels && sc.labels[column] && sc.labels[column].options && sc.labels[column].options[code(value)];
    return pretty(lab || String(code(value)));
  };
  return { cfg, release, meta, tables, studies, subgroups, model, labelOf, pretty, taskTypes, complexity, exclusions, allPapers };
}

export function statusLine(ctx) {
  const { meta, cfg } = ctx, cred = meta.credibility || {}, rel = meta.release || {}, ds = meta.dataset || {};
  const dsUrl = cfg.dataset_public === false ? null : ((meta.evidence_policy || {}).dataset_url || ds.url || ds.published_url || cfg.dataset_url);
  return { cred, rel, ds, dsUrl };
}

// The task types and labels of team_notes/task_labels.md (26 Nov 2026), from the sidecar, in place of the release's label: a
// single task takes its label; a bundle and general work take "bundle" and "general_work" (their parts in d.taskComponents);
// an entry that is no task takes "not_a_task". A task the sidecar does not settle keeps the release's label. The label names
// are added to the task_label columns so that every figure names the new codes.
export const TASK_GROUPS = { bundle: "Bundle of tasks", general_work: "General work", not_a_task: "Not a task" };
function applyTaskTypes(model, tables, tt) {
  if (!tt || !tt.tasks) return;
  const types = new Set(tt.task_types || ["single_task", "bundle", "general_work"]);
  // the label an entry answers with. A pooled entry (the paper's results over all its tasks) is no task, except for the kinds
  // of outcome the paper has no task-level estimate of (counts_for, scripts/dashboard/task_types.py): there it counts as a
  // bundle of the paper's tasks. kind = the row's finding type; a row without one (an entry, an arm) follows the entry.
  const labelOf = (x, kind) => x.task_label || (x.entry_type === "bundle" || x.entry_type === "general_work" ? x.entry_type
    : x.entry_type === "pooled" && (x.counts_for || []).length && (kind == null || x.counts_for.includes(kind)) ? "bundle"
    : types.has(x.entry_type) ? "other" : "not_a_task");
  for (const p of model.papers) {
    if (!p.rid) continue;
    for (const d of p.rows) {
      const t = tt.tasks[`${p.rid}|${d.task}`];
      if (!t || !t.entry_type) continue;
      d.entryType = t.entry_type; d.taskComponents = t.components || [];
      d.taskLabel = labelOf(t, d.findingType || "other");
    }
  }
  // the release rows themselves answer the new label, so that every page reading task_label from a row (the study list, the study
  // views) shows it too
  const ridOf = new Map(model.papers.filter((p) => p.rid).map((p) => [p.title, p.rid]));
  for (const t of Object.values(tables)) {
    if (!t || !t.col || !t.col("task_label")) continue;
    for (const r of t.rows) {
      const x = tt.tasks[`${ridOf.get(r.get("_title"))}|${r.get("task_id")}`];
      if (!x || !x.entry_type) continue;
      const kind = t.col("finding_type") ? (String(r.get("finding_type") || "").replace(/^other:\s*/, "").trim() || "other") : null;
      const code = labelOf(x, kind);
      const g = r.get; r.get = (n) => (n === "task_label" ? code : n === "entry_type" ? x.entry_type : g(n));
    }
  }
  const names = { ...(tt.labels || {}), ...TASK_GROUPS };
  for (const t of Object.values(tables)) {
    const c = t && t.col && t.col("task_label");
    if (c) c.options = [...(c.options || []).filter((o) => !((o.value || o.code) in names)), ...Object.entries(names).map(([value, label]) => ({ value, code: value, label }))];
  }
}
