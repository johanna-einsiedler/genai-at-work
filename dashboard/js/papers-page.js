// papers-page.js — the studies page: titles grouped by task type, then one block per study with
// its design, its arms and its results as reported, one table per treatment arm.
import { createTips, esc, day, fmt } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { pctText, gText, describeEstimate, armLabel } from "./charts/shared.js";
import { code } from "./derive.js";

const d3 = window.d3;
const $ = (s) => document.querySelector(s);

const sig = (d) => {
  const p = parseFloat(String(d.p).replace(/[<>=*\s]/g, ""));
  if (/\*/.test(d.p) || (/^</.test(d.p.trim()) && p <= 0.05)) return true;
  if (Number.isFinite(p)) return p < 0.05;
  const x = d.pct || d.g; return !!(x && x.lo != null && x.hi != null && Math.sign(x.lo) === Math.sign(x.hi));
};
const tier = (d) => { const x = d.pct || d.g; if (!x) return "na"; if (!sig(d)) return "null"; return x.v > 0 ? "better" : x.v < 0 ? "worse" : "null"; };
const anchor = (p, i) => `p-${p.rid || i}`;

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, studies, model, labelOf } = ctx;
  const { cred, rel, ds } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span><span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>`;
  const tips = createTips({ release, panel: "#panel" });
  const papers = model.papers.map((p, i) => ({ ...p, id: anchor(p, i) }));
  // the per-paper pages (papers/<rid>.html, built by scripts/dashboard/paper_pages.py), when present
  let pages = {};
  try { const r = await fetch("papers/pages.json"); if (r.ok) pages = await r.json(); } catch (e) { /* none built */ }
  const sc = studies;

  // by task type: a study under every task label it covers
  const byTask = new Map();
  for (const p of papers) for (const t of p.tasks) { const k = code(t.get("task_label")) || "other"; if (!byTask.has(k)) byTask.set(k, new Map()); byTask.get(k).set(p.id, p); }
  const groups = [...byTask.entries()].sort((a, b) => b[1].size - a[1].size || a[0].localeCompare(b[0]));
  $("#list").innerHTML = groups.map(([k, ps]) => `<div class="tgroup"><h3>${esc(labelOf(tables.entries, "task_label", k))} <span class="meta">${ps.size}</span></h3><ul>` +
    [...ps.values()].sort((a, b) => (a.year || 0) - (b.year || 0)).map((p) => `<li><a href="#${p.id}">${esc(p.title)}</a> <span class="meta">${esc(p.study)}</span></li>`).join("") + "</ul></div>").join("");

  // one block per study
  const root = $("#cards"); root.innerHTML = "";
  for (const p of papers) {
    const art = document.createElement("article"); art.className = "paper"; art.id = p.id; root.appendChild(art);
    const f = (k) => (p.fields && p.fields[k] && p.fields[k].value != null && p.fields[k].value !== "" ? p.fields[k].value : null);
    const lab = (k) => (f(k) == null ? null : Array.isArray(f(k)) ? f(k).map((v) => labelOf(null, k, v, sc)).join(", ") : labelOf(null, k, f(k), sc));
    const period = [f("period_start_year"), f("period_end_year")].filter(Boolean);
    const facts = [["Design", lab("research_design")], ["Assignment", lab("experimental_design") === "Not applicable" ? null : lab("experimental_design")], ["Scale", lab("scale")],
      ["Unit of analysis", lab("unit_of_analysis")], ["Data", lab("data_source")], ["Sample size", f("sample_size") != null ? fmt(f("sample_size")) : null],
      ["Period", period.length ? `${period[0]}${period[1] && period[1] !== period[0] ? "–" + period[1] : ""}` : null],
      ["Preregistered", lab("preregistered")], ["Incentivised", lab("incentivized")], ["Vendor-affiliated", lab("vendor_affiliated")], ["Focus", lab("focus_topic")]].filter(([, v]) => v);
    const authors = p.authors.length ? (p.authors.length > 3 ? `${p.authors[0]} et al.` : p.authors.join(", ")) : p.study;
    const link = p.doi ? `https://doi.org/${p.doi}` : null;
    const quoteOf = (k) => (p.fields && p.fields[k] && p.fields[k].quote ? ` title="${esc(`p. ${p.fields[k].page}: “${p.fields[k].quote}”`)}"` : "");
    const keyOf = { Design: "research_design", Assignment: "experimental_design", Scale: "scale", "Unit of analysis": "unit_of_analysis", Data: "data_source", "Sample size": "sample_size", Preregistered: "preregistered", Incentivised: "incentivized", "Vendor-affiliated": "vendor_affiliated", Focus: "focus_topic" };
    let html = `<h3>${link ? `<a href="${esc(link)}" target="_blank" rel="noopener">${esc(p.title)}</a>` : esc(p.title)}</h3>
      <div class="line">${esc(authors)} · ${esc(p.journal || "")}${p.year ? ` · ${p.year}` : ""}${pages[p.rid] ? ` · <a href="${esc(pages[p.rid])}">the paper's page: units, claims and their chains →</a>` : ""}</div>
      <dl class="facts">${facts.map(([k, v]) => `<div${quoteOf(keyOf[k])}><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>`;
    for (const t of p.tasks) {
      const arms = p.arms.filter((a) => a.rec.id === t.rec.id);
      const ref = arms.find((a) => a.get("is_baseline") === true);
      html += `<h4 class="task">${esc(t.get("task_name") || t.get("task_id"))} <span class="pill blue">${esc(labelOf(tables.entries, "task_label", code(t.get("task_label"))))}</span>${code(t.get("soc_major_group")) && code(t.get("soc_major_group")) !== "not_applicable" ? `<span class="pill">${esc(labelOf(tables.entries, "soc_major_group", code(t.get("soc_major_group"))))}</span>` : ""}</h4>
        <div class="meta">${arms.map((a) => `${esc(armLabel(a))}${a.get("n_arm") != null ? ` (n ${fmt(a.get("n_arm"))})` : ""}${a.get("is_baseline") === true ? ` — reference: ${esc(labelOf(tables.arms, "control_type", code(a.get("control_type"))))}` : code(a.get("ai_model")) ? `, ${esc(code(a.get("ai_model")))}` : ""}`).join(" · ")}</div>`;
      for (const a of arms.filter((x) => x.get("is_baseline") !== true)) {
        const rows = p.rows.filter((d) => d.role === "main" && d.rec.id === t.rec.id && d.row.get("arm") === a.get("arm_id")).sort((x, y) => (x.subgroupRow ? 1 : 0) - (y.subgroupRow ? 1 : 0));
        if (!rows.length) continue;
        html += `<div class="armhead">${esc(armLabel(a))} vs ${esc(armLabel(p.arms.find((x) => x.rec.id === t.rec.id && x.get("arm_id") === rows[0].row.get("vs_arm")) || ref))} <span class="meta">${rows.length} main estimates</span></div>
          <div class="tablewrap"><table data-arm="${esc(a.get("arm_id"))}" data-task="${esc(t.rec.id)}"><thead><tr><th>Outcome</th><th>As reported</th><th>% vs ref.</th><th>g</th><th>p</th></tr></thead><tbody></tbody></table></div>`;
      }
    }
    html += `<div class="tiers">Cell tint: <span class="sw" style="background:var(--better)"></span>AI arm better <span class="sw" style="background:var(--worse)"></span>AI arm worse <span class="sw" style="background:var(--null)"></span>no clear difference (p ≥ .05 or CI crosses 0) <span class="sw" style="background:var(--grey)"></span>not on a common scale</div>
      ${f("study_notes") ? `<p class="note">${esc(f("study_notes"))}</p>` : ""}`;
    art.innerHTML = html;
    const rowHtml = (d) => `<td class="q">${esc(d.measure)}${d.unit ? ` <span class="muted">(${esc(d.unit)})</span>` : ""}${d.subgroupRow ? `<div class="meta">${esc(d.subgroup)}</div>` : ""}${d.horizon ? `<div class="meta">${esc(d.horizon)}</div>` : ""}</td>
      <td class="n">${esc(d.effReported || (d.row.get("mean") != null ? fmt(d.row.get("mean")) : "—"))}${d.effUnits ? ` <span class="muted">${esc(d.effUnits)}</span>` : ""}</td>
      <td class="n tier-${d.pct ? tier({ ...d, g: null }) : "na"}">${d.pct ? pctText(d.pct.v) : "—"}</td>
      <td class="n tier-${d.g ? tier({ ...d, pct: null }) : "na"}">${d.g ? gText(d.g.v) : "—"}</td>
      <td class="n">${esc(d.p || "—")}</td>`;
    for (const table of art.querySelectorAll("table[data-arm]")) {
      const rows = p.rows.filter((d) => d.role === "main" && d.rec.id === table.dataset.task && d.row.get("arm") === table.dataset.arm).sort((x, y) => (x.subgroupRow ? 1 : 0) - (y.subgroupRow ? 1 : 0));
      const tr = d3.select(table).select("tbody").selectAll("tr").data(rows).join("tr").html(rowHtml);
      tips.mark(tr, (d) => describeEstimate(d, d.pct ? "pct" : d.g ? "g" : null, tables));
    }
  }
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}”. Part of <a href="https://metalens.tech">metalens</a>.`;
  if (location.hash) { const el = document.querySelector(location.hash); if (el) el.scrollIntoView(); }
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}.</span>`; });
