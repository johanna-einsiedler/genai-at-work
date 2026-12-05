// landing.js — the home page: the release's status line and the papers over time.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { drawTimelineBars } from "./charts/timeline-bars.js";

const $ = (s) => document.querySelector(s);

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, model, labelOf } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : ""}`;
  overview(ctx);
  const tips = createTips({ release, panel: "#home-panel" });
  drawTimelineBars($("#home-timeline"), model, { tables, labelOf, studies: ctx.studies, tips });
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit.`;
}

// The overview tiles: every number comes from the release, as the chart below it does.
function overview({ model }) {
  const years = model.papers.map((p) => +String(p.year || p.date || "").slice(0, 4)).filter(Boolean);
  const fmt = (n) => n.toLocaleString("en-GB");
  const stats = {
    studies: fmt(new Set(model.papers.map((p) => p.study)).size),      // studies, not papers: two reports of one study count once, as on the Experimental Evidence page
    years: years.length ? (Math.min(...years) === Math.max(...years) ? String(years[0]) : `${Math.min(...years)}–${Math.max(...years)}`) : "–",
    tasks: fmt(model.papers.reduce((s, p) => s + p.tasks.length, 0)),
  };    // the number of estimates left the tiles on 4 Dec 2026 (the user); the labour-market studies' tile is filled by js/home_labor.js
  for (const [k, v] of Object.entries(stats)) { const el = document.querySelector(`[data-stat="${k}"]`); if (el) el.textContent = v; }
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}.</span>`; });
