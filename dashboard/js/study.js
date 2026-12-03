// study.js — one study's block: its title line, its design facts, its tasks and arms, and (when asked)
// its main estimates as reported, one table per treatment arm, with the quote tooltips. Shared by the
// studies page (facts only, linking to the study's page) and the study pages (everything).
import { esc, fmt } from "../lib/metalens-dash.js";
import { pctText, gText, describeEstimate, armLabel, tailRank, SLOTS, OTHER } from "./charts/shared.js";
import { code } from "./derive.js";

const d3 = window.d3;

// the tint of a cell: better or worse only where the paper's own test rejects at 5% (d.sig, from estimates.json: the one rule
// the direction figure uses too)
export const tier = (d) => { const x = d.pct || d.g; if (!x || d.neutral) return "na"; if (d.sig !== true) return "null"; return x.v > 0 ? "better" : x.v < 0 ? "worse" : "null"; };

const KEY = { Design: "research_design", Identification: "identification_strategy", Assignment: "experimental_design", Scale: "scale", "Unit of analysis": "unit_of_analysis", Data: "data_source", "Sample size": "sample_size",
  Period: "period_start_year", Preregistered: "preregistered", Incentivised: "incentivized", "Vendor-affiliated": "vendor_affiliated", Focus: "focus_topic", "Also on": "focus_topic_secondary" };

// the html of one study: facts always; with `tables`, the tasks, arms and the empty result tables that fillTables completes
export function studyHtml(p, ctx, { tables = true, pageLink = null, title = true, facts: showFacts = true } = {}) {
  const { tables: T, labelOf, studies: sc } = ctx;
  const f = (k) => (p.fields && p.fields[k] && p.fields[k].value != null && p.fields[k].value !== "" ? p.fields[k].value : null);
  const lab = (k) => (f(k) == null ? null : Array.isArray(f(k)) ? f(k).map((v) => labelOf(null, k, v, sc)).join(", ") : labelOf(null, k, f(k), sc));
  const period = [f("period_start_year"), f("period_end_year")].filter(Boolean);
  const facts = [["Design", lab("research_design")], ["Identification", lab("identification_strategy")], ["Assignment", lab("experimental_design") === "Not applicable" ? null : lab("experimental_design")], ["Scale", lab("scale")],
    ["Unit of analysis", lab("unit_of_analysis")], ["Data", lab("data_source")], ["Sample size", f("sample_size") != null ? fmt(f("sample_size")) : null],
    ["Period", period.length ? `${period[0]}${period[1] && period[1] !== period[0] ? "–" + period[1] : ""}` : null],
    ["Preregistered", lab("preregistered")], ["Incentivised", lab("incentivized")], ["Vendor-affiliated", lab("vendor_affiliated")], ["Focus", lab("focus_topic")], ["Also on", lab("focus_topic_secondary")]].filter(([, v]) => v);
  const authors = p.authors.length ? (p.authors.length > 3 ? `${p.authors[0]} et al.` : p.authors.join(", ")) : p.study;
  const doi = p.doi ? `https://doi.org/${p.doi}` : null;
  const quoteOf = (k) => (p.fields && p.fields[k] && p.fields[k].quote ? ` title="${esc(`p. ${p.fields[k].page}: “${p.fields[k].quote}”`)}"` : "");
  let html = "";
  if (title) {
    html += `<h3>${pageLink ? `<a href="${esc(pageLink)}">${esc(p.title)}</a>` : esc(p.title)}</h3>
      <div class="line">${esc(authors)} · ${esc(p.journal || "")}${p.year ? ` · ${p.year}` : ""}${doi ? ` · <a href="${esc(doi)}" target="_blank" rel="noopener">doi</a>` : ""}</div>`;
  }
  if (showFacts) html += `<dl class="facts">${facts.map(([k, v]) => `<div${quoteOf(KEY[k])}><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>`;   // the study page shows them in its own section (the user, 25 Nov 2026)
  if (pageLink) html += `<p class="open"><a class="button" href="${esc(pageLink)}">Open the study page: its units, the abstract's claims and their chains, the evidence on each task →</a></p>`;
  if (!tables) return html;
  for (const t of p.tasks) {
    const arms = p.arms.filter((a) => a.rec.id === t.rec.id);
    const ref = arms.find((a) => a.get("is_baseline") === true);
    html += `<div class="taskblock"><h4 class="task">${esc(t.get("task_id"))} · ${esc(t.get("task_name") || t.get("task_id"))} <span class="pill blue">${esc(labelOf(T.entries, "task_label", code(t.get("task_label"))))}</span>${code(t.get("soc_major_group")) && code(t.get("soc_major_group")) !== "not_applicable" ? ` <span class="pill">SOC ${esc(labelOf(T.entries, "soc_major_group", code(t.get("soc_major_group"))))}</span>` : ""}</h4>
      <div class="meta">${arms.map((a) => `${esc(armLabel(a))}${a.get("n_arm") != null ? ` (n ${fmt(a.get("n_arm"))})` : ""}${a.get("is_baseline") === true ? ` — reference: ${esc(labelOf(T.arms, "control_type", code(a.get("control_type"))))}` : ""}`).join(" · ")}</div>`;
    for (const a of arms.filter((x) => x.get("is_baseline") !== true)) {
      const all = p.rows.filter((d) => d.role === "main" && d.rec.id === t.rec.id && d.row.get("arm") === a.get("arm_id"));
      for (const vs of [...new Set(all.map((d) => String(d.row.get("vs_arm") ?? "")))]) {
        const rows = all.filter((d) => String(d.row.get("vs_arm") ?? "") === vs);
        html += `<div class="armhead">${esc(armLabel(a))} vs ${esc(armLabel(p.arms.find((x) => x.rec.id === t.rec.id && x.get("arm_id") === vs) || ref))} <span class="meta">${rows.length} main estimates</span></div>
        <div class="tablewrap"><table data-arm="${esc(a.get("arm_id"))}" data-vs="${esc(vs)}" data-task="${esc(t.rec.id)}"><thead><tr><th>Outcome</th><th>As reported</th><th>% vs ref.</th><th>g</th><th>p</th></tr></thead><tbody></tbody></table></div>`;
      }
    }
    html += `</div>`;
  }
  html += `<div class="tiers">Cell tint: <span class="sw" style="background:var(--better)"></span>AI arm better <span class="sw" style="background:var(--worse)"></span>AI arm worse <span class="sw" style="background:var(--null)"></span>no significant difference <span class="sw" style="background:var(--grey)"></span>not on that scale. Hover a cell for the passage it was read from.</div>
    ${f("study_notes") ? `<p class="note">${esc(f("study_notes"))}</p>` : ""}`;
  return html;
}

// the rows of every result table in `art`, with the tooltips
export function fillTables(art, p, ctx, tips) {
  const rowHtml = (d) => `<td class="q">${esc(d.measure)}${d.unit ? ` <span class="muted">(${esc(d.unit)})</span>` : ""}${d.subgroupRow ? `<div class="meta">${esc(d.subgroup)}</div>` : ""}${d.horizon ? `<div class="meta">${esc(d.horizon)}</div>` : ""}</td>
    <td class="n">${esc(d.effReported || (d.row.get("mean") != null ? fmt(d.row.get("mean")) : "—"))}${d.effUnits ? ` <span class="muted">${esc(d.effUnits)}</span>` : ""}</td>
    <td class="n tier-${d.pct ? tier({ ...d, g: null }) : "na"}">${d.pct ? pctText(d.pct.v) : "—"}</td>
    <td class="n tier-${d.g ? tier({ ...d, pct: null }) : "na"}">${d.g ? gText(d.g.v) : "—"}</td>
    <td class="n">${esc(d.p || "—")}</td>`;
  for (const table of art.querySelectorAll("table[data-arm]")) {
    const all = p.rows.filter((d) => d.role === "main" && d.rec.id === table.dataset.task && d.row.get("arm") === table.dataset.arm
      && (table.dataset.vs === undefined || String(d.row.get("vs_arm") ?? "") === table.dataset.vs)).sort((x, y) => (x.subgroupRow ? 1 : 0) - (y.subgroupRow ? 1 : 0));
    // only the estimates the analysis figures use (the release's headline rule) are listed; the others are counted (the user, 25 Nov 2026)
    const rows = all.filter((d) => d.headline !== false);
    const tr = d3.select(table).select("tbody").selectAll("tr").data(rows).join("tr").html(rowHtml);
    tips.mark(tr, (d) => describeEstimate(d, d.pct ? "pct" : d.g ? "g" : null, ctx.tables));
    if (all.length > rows.length) d3.select(table).select("tbody").append("tr").html(`<td colspan="5" class="muted small">${all.length - rows.length} more main estimate${all.length - rows.length === 1 ? "" : "s"} of this arm are not in the analysis figures (subgroup-only, variant or pooled contrasts); section 3 of this page, Main estimates, lists them.</td>`);
  }
}

// the Database page's facets of a study (js/papers-page.js): per filter a Map of option code → label. A value the
// release's options do not list ("other: …", free text) counts as Other.
export function studyFacets(p, ctx) {
  const { tables: T, labelOf, studies: sc } = ctx;
  const field = (k) => { const x = p.fields && p.fields[k]; const v = x && typeof x === "object" && !Array.isArray(x) ? x.value : x; return v == null || v === "" ? [] : Array.isArray(v) ? v : [v]; };
  const opts = (k) => (sc && sc.labels && sc.labels[k] && sc.labels[k].options) || {};
  const coded = (k) => {
    const m = new Map();
    for (const v of field(k)) { const c = code(v) in opts(k) && code(v) !== "" ? code(v) : "other"; m.set(c, labelOf(null, k, c, sc)); }
    return m;
  };
  const task = new Map();
  for (const t of p.tasks) { const k = code(t.get("task_label")) || "other"; task.set(k, labelOf(T.entries, "task_label", k)); }
  const pr = field("peer_reviewed")[0], peer = new Map(pr === "yes" ? [["yes", "Peer reviewed"]] : pr === "no" ? [["no", "Not peer reviewed"]] : []);
  return { task, design: coded("research_design"), data: coded("data_source"), level: coded("unit_of_analysis"), peer };
}

// a task type's tint, the same on the Database page and the study pages: the task types in the order of the filter
// (the figures' order, then by the number of studies), one pastel slot each, grey past the ninth
export function taskColours(ctx) {
  const m = new Map();
  for (const p of ctx.model.papers) for (const [c, l] of studyFacets(p, ctx).task) { if (!m.has(c)) m.set(c, { code: c, label: l, n: 0 }); m.get(c).n++; }
  const order = [...m.values()].sort((a, b) => tailRank(a.code) - tailRank(b.code) || b.n - a.n || a.label.localeCompare(b.label));
  return new Map(order.map((o, i) => [o.code, i < SLOTS.length ? SLOTS[i] : OTHER]));
}

// one study as a card of the Database page: title (to its page), authors and year, its task types as tags, the coded design
// facts, and where it appeared. `colour` gives a task type's tint. On the study's own page (title: false) the card leaves
// out the title and authors, which the page's header shows.
export function studyCard(p, ctx, { pageLink = null, facets, colour = () => "var(--grey)", title: showTitle = true } = {}) {
  const { labelOf, studies: sc } = ctx;
  const f = (k) => (p.fields && p.fields[k] && p.fields[k].value != null && p.fields[k].value !== "" ? p.fields[k].value : null);
  const lab = (k) => (f(k) == null ? null : Array.isArray(f(k)) ? f(k).map((v) => labelOf(null, k, v, sc)).join(", ") : labelOf(null, k, f(k), sc));
  const quoteOf = (k) => (p.fields && p.fields[k] && p.fields[k].quote ? ` title="${esc(`p. ${p.fields[k].page}: “${p.fields[k].quote}”`)}"` : "");
  const period = [f("period_start_year"), f("period_end_year")].filter(Boolean);
  const facts = [["Design", "research_design", lab("research_design")], ["Identification", "identification_strategy", lab("identification_strategy")],
    ["Data", "data_source", lab("data_source")], ["Level", "unit_of_analysis", lab("unit_of_analysis")],
    ["Sample size", "sample_size", f("sample_size") > 0 ? fmt(f("sample_size")) : null],   // -1 codes "not known"
    ["Period", "period_start_year", period.length ? `${period[0]}${period[1] && period[1] !== period[0] ? "–" + period[1] : ""}` : null]].filter(([, , v]) => v);
  const a = p.authors || [];
  const authors = a.length ? (a.length > 3 ? `${a[0]} et al.` : a.length > 1 ? `${a.slice(0, -1).join(", ")} and ${a[a.length - 1]}` : a[0]) : p.study;
  const doi = p.doi ? `https://doi.org/${p.doi}` : null;
  const pr = f("peer_reviewed");
  const title = pageLink ? `<a href="${esc(pageLink)}">${esc(p.title)}</a>` : esc(p.title);
  return (showTitle ? `<h4 class="db-card-t">${title}</h4>
    <div class="db-card-by">${esc(authors)}${p.year ? ` · ${p.year}` : ""}</div>` : "") + `
    <div class="db-tags">${[...facets.task].map(([c, l]) => `<span class="db-tag" style="--tag:${colour(c)}">${esc(l)}</span>`).join("")}</div>
    <dl class="db-facts">${facts.map(([k, key, v]) => `<div${quoteOf(key)}><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>
    <div class="db-card-foot">${p.journal ? `<span>${esc(p.journal)}</span>` : ""}${pr === "yes" ? `<span class="db-pr">Peer reviewed</span>` : pr === "no" ? `<span class="db-pr no">Not peer reviewed</span>` : ""}${doi ? `<a href="${esc(doi)}" target="_blank" rel="noopener">DOI ↗</a>` : ""}${pageLink ? `<a class="db-open" href="${esc(pageLink)}">Study page →</a>` : ""}</div>`;
}
