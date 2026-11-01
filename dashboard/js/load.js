// load.js — the release, its tables, the sidecar and the derived model, for every page of the site.
import { loadRelease } from "../lib/metalens-dash.js";
import { buildModel, counts, labelFor, code } from "./derive.js";

const FULL = /^(|full sample|all|overall|pooled|whole sample|entire sample|all participants|total)$/i;

export async function loadAll() {
  const DATA = new URL("../data/", import.meta.url);              // the same folder from index.html, papers.html and papers/<rid>.html
  const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
  const release = await loadRelease(new URL(cfg.release, DATA).href);
  const meta = release.meta;
  const tables = {};
  for (const u of meta.units) tables[u.id] = await release.table(u.id);
  let studies = null;
  try { const r = await fetch(new URL(`${cfg.release}/studies.json`, DATA), { cache: "no-cache" }); if (r.ok) studies = await r.json(); } catch (e) { /* no sidecar */ }
  let subgroups = {};
  try { const r = await fetch(new URL(`${cfg.release}/subgroups.json`, DATA), { cache: "no-cache" }); if (r.ok) subgroups = await r.json(); } catch (e) { /* no mapping yet */ }
  const model = buildModel(release, tables, studies);
  for (const d of model.rows) d.subgroupRow = !FULL.test(d.subgroup.trim());
  for (const p of model.papers) { const s = studies && studies.studies && p.rid ? studies.studies[p.rid] : null; p.date = s && s.date ? s.date : null; }
  const pretty = (s) => { s = String(s).replace(/^productivity_effect\s+/i, "Productivity: ").replace(/_/g, " "); return s.charAt(0).toUpperCase() + s.slice(1); };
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
