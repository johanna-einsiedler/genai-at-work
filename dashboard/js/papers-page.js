// papers-page.js — the studies page: titles grouped by task type, then one block per study with its
// design facts and the link to its page (papers/<rid>.html), where its units, claims, evidence and
// its results as reported live.
import { tailRank } from "./charts/shared.js";
import { esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { studyHtml } from "./study.js";
import { code } from "./derive.js";

const $ = (s) => document.querySelector(s);
const anchor = (p, i) => `p-${p.rid || i}`;

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, studies, model, labelOf } = ctx;
  const { cred, rel, ds } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span><span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>`;
  const papers = model.papers.map((p, i) => ({ ...p, id: anchor(p, i) }));
  // the per-paper pages (papers/<rid>.html, built by scripts/dashboard/paper_pages.py), when present
  let pages = {};
  try { const r = await fetch("papers/pages.json"); if (r.ok) pages = await r.json(); } catch (e) { /* none built */ }
  const sc = studies;

  // by task type: a study under every task label it covers
  const byTask = new Map();
  for (const p of papers) for (const t of p.tasks) { const k = code(t.get("task_label")) || "other"; if (!byTask.has(k)) byTask.set(k, new Map()); byTask.get(k).set(p.id, p); }
  const groups = [...byTask.entries()].sort((a, b) => tailRank(a[0]) - tailRank(b[0]) || b[1].size - a[1].size || a[0].localeCompare(b[0]));   // the labels first, then bundles, general work, other, not a task
  $("#list").innerHTML = groups.map(([k, ps]) => `<div class="tgroup"><h3>${esc(labelOf(tables.entries, "task_label", k))} <span class="meta">${ps.size}</span></h3><ul>` +
    [...ps.values()].sort((a, b) => (a.year || 0) - (b.year || 0)).map((p) => `<li><a href="${esc(pages[p.rid] || "#" + p.id)}">${esc(p.title)}</a> <span class="meta">${esc(p.study)}</span></li>`).join("") + "</ul></div>").join("");

  // one block per study: the facts and the link to its page
  const root = $("#cards"); root.innerHTML = "";
  for (const p of papers) {
    const art = document.createElement("article"); art.className = "paper"; art.id = p.id; root.appendChild(art);
    art.innerHTML = studyHtml(p, ctx, { tables: false, pageLink: pages[p.rid] || null });
  }
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}”.`;
  if (location.hash) { const el = document.querySelector(location.hash); if (el) el.scrollIntoView(); }
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}.</span>`; });
