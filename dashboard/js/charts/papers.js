// papers.js — one card per paper: design, tasks, arms and the main estimates as reported.
import { esc, fmt, pctText, gText, describeEstimate, armLabel } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;

const sig = (d) => {
  const p = parseFloat(String(d.p).replace(/[<>=*\s]/g, ""));
  if (/\*/.test(d.p) || (/^</.test(d.p.trim()) && p <= 0.05)) return true;
  if (Number.isFinite(p)) return p < 0.05;
  const x = d.pct || d.g; return !!(x && x.lo != null && x.hi != null && Math.sign(x.lo) === Math.sign(x.hi));
};
const tier = (d) => { const x = d.pct || d.g; if (!x) return "na"; if (!sig(d)) return "null"; return x.v > 0 ? "better" : x.v < 0 ? "worse" : "null"; };

export function drawPapers(root, model, { tips, tables, labelOf, studies }) {
  root.innerHTML = "";
  for (const p of model.papers) {
    const card = document.createElement("article"); card.className = "paper"; root.appendChild(card);
    const f = (k) => (p.fields && p.fields[k] && p.fields[k].value != null ? p.fields[k].value : null);
    const design = f("research_design") ? labelOf(null, "research_design", code(f("research_design")), studies) : null;
    const exp = f("experimental_design") ? labelOf(null, "experimental_design", code(f("experimental_design")), studies) : null;
    const refArm = p.arms.find((a) => a.get("is_baseline") === true);
    const period = [f("period_start_year"), f("period_end_year")].filter(Boolean);
    const line = [design, exp && exp !== "not applicable" ? exp : null, f("sample_size") ? `n = ${fmt(f("sample_size"))}` : null,
      period.length ? `${period[0]}${period[1] && period[1] !== period[0] ? "–" + period[1] : ""}` : null,
      refArm ? `reference arm: ${labelOf(tables.arms, "control_type", code(refArm.get("control_type")))}` : null].filter(Boolean).join(" · ");
    const authors = p.authors.length ? (p.authors.length > 3 ? `${p.authors[0]} et al.` : p.authors.join(", ")) : p.study;
    const link = p.doi ? `https://doi.org/${p.doi}` : null;
    const tasksHtml = p.tasks.map((t) => {
      const arms = p.arms.filter((a) => a.rec.id === t.rec.id).map((a) => `${esc(armLabel(a))}${a.get("n_arm") != null ? ` (n ${fmt(a.get("n_arm"))})` : ""}${code(a.get("ai_model")) ? `, ${esc(code(a.get("ai_model")))}` : ""}`).join(" · ");
      return `<li><b>${esc(t.get("task_name") || t.get("task_id"))}</b> <span class="pill blue">${esc(labelOf(tables.entries, "task_label", code(t.get("task_label"))))}</span>${code(t.get("soc_major_group")) && code(t.get("soc_major_group")) !== "not_applicable" ? `<span class="pill">${esc(labelOf(tables.entries, "soc_major_group", code(t.get("soc_major_group"))))}</span>` : ""}<div class="meta">${arms}</div></li>`;
    }).join("");
    // the main estimates: the full sample first, then subgroups; beyond twelve the rest fold away
    const mainAll = p.rows.filter((d) => d.role === "main").sort((a, b) => (a.subgroupRow ? 1 : 0) - (b.subgroupRow ? 1 : 0));
    const LIMIT = 12, main = mainAll.slice(0, LIMIT), rest = mainAll.slice(LIMIT);
    const thead = `<thead><tr><th>Outcome</th><th>Arms</th><th>As reported</th><th>% vs ref.</th><th>g</th><th>p</th></tr></thead>`;
    card.innerHTML = `<h3>${link ? `<a href="${esc(link)}" target="_blank" rel="noopener">${esc(p.title)}</a>` : esc(p.title)}</h3>
      <div class="line">${esc(authors)} · ${esc(p.journal || "")}${p.year ? ` · ${p.year}` : ""}${line ? `<br>${esc(line)}` : ""}</div>
      <ul class="tasks">${tasksHtml}</ul>
      <div class="meta" style="margin-bottom:6px">${mainAll.length} main estimates${p.rows.length > mainAll.length ? ` (${p.rows.length - mainAll.length} supporting, robustness and reference rows in the release)` : ""}</div>
      <div class="tablewrap"><table class="t-main">${thead}<tbody></tbody></table></div>
      ${rest.length ? `<details class="table"><summary>The other ${rest.length} main estimates</summary><div class="tablewrap"><table class="t-rest">${thead}<tbody></tbody></table></div></details>` : ""}
      <div class="tiers">Cell tint: <span class="sw" style="background:var(--better)"></span>AI arm better <span class="sw" style="background:var(--worse)"></span>AI arm worse <span class="sw" style="background:var(--null)"></span>no clear difference (p ≥ .05 or CI crosses 0) <span class="sw" style="background:var(--grey)"></span>not on a common scale</div>
      ${f("study_notes") ? `<p class="note">${esc(f("study_notes"))}</p>` : ""}`;
    const tr = d3.select(card).select("table.t-main tbody").selectAll("tr").data(main).join("tr");
    const tr2 = rest.length ? d3.select(card).select("table.t-rest tbody").selectAll("tr").data(rest).join("tr") : null;
    const html = (d) => `<td class="q">${esc(d.measure)}${d.unit ? ` <span class="muted">(${esc(d.unit)})</span>` : ""}${d.subgroup ? `<div class="meta">${esc(d.subgroup)}</div>` : ""}${d.horizon ? `<div class="meta">${esc(d.horizon)}</div>` : ""}</td>
      <td>${esc(d.row.get("arm"))} vs ${esc(d.row.get("vs_arm"))}</td>
      <td class="n">${esc(d.effReported || (d.row.get("mean") != null ? fmt(d.row.get("mean")) : "—"))}${d.effUnits ? ` <span class="muted">${esc(d.effUnits)}</span>` : ""}</td>
      <td class="n tier-${d.pct ? tier({ ...d, g: null }) : "na"}">${d.pct ? pctText(d.pct.v) : "—"}</td>
      <td class="n tier-${d.g ? tier({ ...d, pct: null }) : "na"}">${d.g ? gText(d.g.v) : "—"}</td>
      <td class="n">${esc(d.p || "—")}</td>`;
    tr.html(html); tips.mark(tr, (d) => describeEstimate(d, d.pct ? "pct" : d.g ? "g" : null, tables));
    if (tr2) { tr2.html(html); tips.mark(tr2, (d) => describeEstimate(d, d.pct ? "pct" : d.g ? "g" : null, tables)); }
    if (!main.length) d3.select(card).select(".tablewrap").remove();
  }
}
