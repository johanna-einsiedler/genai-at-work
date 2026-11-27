// load.js — the release, its tables, the sidecar and the derived model, for every page of the site.
import { loadRelease } from "../lib/metalens-dash.js";
import { buildModel, counts, labelFor, code } from "./derive.js";
import { acronyms } from "./charts/shared.js";

const FULL = /^(|full sample|all|overall|pooled|whole sample|entire sample|all participants|total)$/i;

export async function loadAll() {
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
  const model = buildModel(release, tables, studies);
  const tDesc = (descriptions && descriptions.tasks) || {}, oDesc = (descriptions && descriptions.outcomes) || {};
  for (const d of model.rows) {
    d.subgroupRow = !FULL.test(d.subgroup.trim());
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
  return { cfg, release, meta, tables, studies, subgroups, model, counts: counts(model), labelOf, pretty };
}

export function statusLine(ctx) {
  const { meta, cfg } = ctx, cred = meta.credibility || {}, rel = meta.release || {}, ds = meta.dataset || {};
  const dsUrl = cfg.dataset_public === false ? null : ((meta.evidence_policy || {}).dataset_url || ds.url || ds.published_url || cfg.dataset_url);
  return { cred, rel, ds, dsUrl };
}
