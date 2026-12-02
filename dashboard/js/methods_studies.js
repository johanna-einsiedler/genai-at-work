/* Methods & Studies — All studies & sources covered (#all-studies in methods.html).
   Renders:
     1. Adoption & Exposure sources (3 AI providers + 18 curated academic exposure indices)
     2. All included experimental studies (grouped by task type + full study cards linking to papers/<rid>.html)
*/
import { tailRank } from "./charts/shared.js";
import { esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { studyHtml } from "./study.js";
import { code } from "./derive.js";

const $ = (s) => document.querySelector(s);
const anchor = (p, i) => `p-${p.rid || i}`;

const ADOPTION_PROVIDERS = [
  {
    name: "Anthropic Economic Index (AEI R1–R6)",
    type: "Usage telemetry",
    time: "Feb 2025 – May 2026 (6 releases)",
    granularity: "8-digit O*NET-SOC → 6-digit SOC 2018 & 22 major groups",
    geo: "Global, 121 countries, 51 US states & subregions",
  },
  {
    name: "OpenAI Signals (R1–R2)",
    type: "Usage telemetry",
    time: "Jul 2024 – Sep 2026 (monthly & quarterly)",
    granularity: "165 O*NET IWAs → 795 civilian 6-digit SOCs (emp-weighted)",
    geo: "160 countries (94 with work IWAs), 51 US states",
  },
  {
    name: "Google ATLAS (v1)",
    type: "Usage telemetry",
    time: "Apr 2026 (1-month snapshot)",
    granularity: "Broad SOC XX-XXX0 (335 US / 375 Global) & 22 major groups",
    geo: "218 countries (occupation tables US & Global), 51 US states",
  },
];

async function renderAdoptionExposureSources() {
  const provHost = $("#sources-providers");
  const expHost = $("#sources-exposure");
  if (provHost) {
    provHost.innerHTML = `
      <div class="tablewrap">
        <table>
          <thead>
            <tr>
              <th>Provider / Release</th>
              <th>Time span</th>
              <th>Occupational granularity</th>
              <th>Geographic reach</th>
            </tr>
          </thead>
          <tbody>
            ${ADOPTION_PROVIDERS.map(p => `<tr>
              <td><strong>${esc(p.name)}</strong></td>
              <td>${esc(p.time)}</td>
              <td>${esc(p.granularity)}</td>
              <td>${esc(p.geo)}</td>
            </tr>`).join("")}
          </tbody>
        </table>
      </div>
    `;
  }

  if (!expHost) return;
  try {
    const res = await fetch("data/adoption/exposure_panel.json", { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const expData = await res.json();
    const measures = (expData.meta?.measures || []).filter(m => m.category !== "observed");
    const ordered = [
      ...measures.filter(m => m.era === "post_genai"),
      ...measures.filter(m => m.era === "pre_genai"),
      ...measures.filter(m => m.era === "robotics"),
    ];
    const eraBadge = era =>
      era === "post_genai" ? `<span class="era-pill post">Post-GenAI</span>`
      : era === "pre_genai" ? `<span class="era-pill pre">Pre-GenAI</span>`
      : `<span class="era-pill robo">Robotics</span>`;

    expHost.innerHTML = `
      <div class="tablewrap">
        <table>
          <thead>
            <tr>
              <th>Index</th>
              <th>Group</th>
              <th>Paper / Source</th>
              <th>Native taxonomy</th>
              <th>Scale</th>
            </tr>
          </thead>
          <tbody>
            ${ordered.map(m => `<tr>
              <td><strong>${esc(m.short_label)}</strong></td>
              <td>${eraBadge(m.era)}</td>
              <td>${esc(m.paper)}</td>
              <td><code>${esc((m.native_taxonomies || []).join(", "))}</code></td>
              <td>${esc(m.scale)}</td>
            </tr>`).join("")}
          </tbody>
        </table>
      </div>
      <p class="count">${ordered.length} theoretical exposure indices included (10 Post-GenAI, 6 Pre-GenAI, 2 Robotics). Hybrid observed-usage indices (such as Anthropic Observed Exposure, Massenkoff &amp; McCrory 2026) are stored in the raw archive but excluded from theoretical exposure comparisons to avoid circularity.</p>
    `;
  } catch (e) {
    expHost.innerHTML = `<p class="muted">Could not load exposure catalog (${esc(e.message)}).</p>`;
  }
}

async function renderExperimentalStudies() {
  const listHost = $("#list");
  const cardsHost = $("#cards");
  if (!listHost || !cardsHost) return;
  try {
    const ctx = await loadAll();
    const { meta, tables, model, labelOf } = ctx;
    const { cred, rel } = statusLine(ctx);
    const statusEl = $("#studies-status");
    if (statusEl) {
      statusEl.innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span><span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} experimental papers</span>`;
    }
    const papers = model.papers.map((p, i) => ({ ...p, id: anchor(p, i) }));
    let pages = {};
    try { const r = await fetch("papers/pages.json"); if (r.ok) pages = await r.json(); } catch (e) { /* none */ }

    const byTask = new Map();
    for (const p of papers) {
      for (const t of p.tasks) {
        const k = code(t.get("task_label")) || "other";
        if (!byTask.has(k)) byTask.set(k, new Map());
        byTask.get(k).set(p.id, p);
      }
    }
    const groups = [...byTask.entries()].sort((a, b) => tailRank(a[0]) - tailRank(b[0]) || b[1].size - a[1].size || a[0].localeCompare(b[0]));
    listHost.innerHTML = groups.map(([k, ps]) => `<div class="tgroup"><h3>${esc(labelOf(tables.entries, "task_label", k))} <span class="meta">${ps.size}</span></h3><ul>` +
      [...ps.values()].sort((a, b) => (a.year || 0) - (b.year || 0)).map((p) => `<li><a href="${esc(pages[p.rid] || "#" + p.id)}">${esc(p.title)}</a> <span class="meta">${esc(p.study)}</span></li>`).join("") + "</ul></div>").join("");

    cardsHost.innerHTML = "";
    for (const p of papers) {
      const art = document.createElement("article");
      art.className = "paper";
      art.id = p.id;
      cardsHost.appendChild(art);
      art.innerHTML = studyHtml(p, ctx, { tables: false, pageLink: pages[p.rid] || null });
    }
  } catch (e) {
    listHost.innerHTML = `<div class="err">Could not load experimental studies (${esc(e.message)}).</div>`;
  }
}

renderAdoptionExposureSources();
renderExperimentalStudies();
