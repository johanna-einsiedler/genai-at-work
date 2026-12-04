// home_labor.js — the home page's short overview of the labour-market studies (the user, 4 Dec 2026): four counts and one
// chart, from the file the Labor Market Impacts page draws from (data/labor_market/t3_genai.json). The chart keeps that
// page's rule (labor_market.js studyBuckets): a study counts once per kind of outcome, by the direction of its findings
// there: loss, gain or no clear change when they agree, "mixed or descriptive" when they point different ways or only
// describe a share. Findings about AI-specific jobs or skills are left out, as that page does by default. The names of the
// kinds of outcome are the page's own (js/labor_shared.js).
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const BUCKETS = [["loss", "Contraction / loss", "var(--worse)"], ["null", "No clear change", "var(--null)"], ["gain", "Expansion / gain", "var(--better)"], ["other", "Mixed or descriptive", "var(--grey)"]];
const MIN_STUDIES = 3;           // a kind of outcome with fewer studies is not a row of its own

function bucketOf(dirs) {
  const loss = dirs.has("contraction_or_loss"), gain = dirs.has("expansion_or_gain"), none = dirs.has("no_clear_change");
  return loss + gain + none > 1 ? "other" : loss ? "loss" : gain ? "gain" : none ? "null" : "other";
}

async function main() {
  const host = document.getElementById("home-lm-outcomes");
  const r = await fetch(new URL("../data/labor_market/t3_genai.json", import.meta.url), { cache: "no-cache" });
  if (!r.ok) throw new Error(`the labour-market data answered ${r.status}`);
  const d = await r.json(), labels = (window.LM_SHARED || {}).LABELS || {};
  const years = d.papers.map((p) => +String(p.pub_date || "").slice(0, 4)).filter(Boolean);
  const counts = { home_lm_studies: d.papers.length, home_lm_findings: d.findings.length, home_lm_countries: d.meta.n_countries,
    home_lm_years: years.length ? (Math.min(...years) === Math.max(...years) ? String(years[0]) : `${Math.min(...years)}–${Math.max(...years)}`) : "–" };
  for (const [k, v] of Object.entries(counts)) document.querySelectorAll(`[data-count="${k}"]`).forEach((el) => { el.textContent = typeof v === "number" ? v.toLocaleString("en-GB") : v; });
  const top = document.querySelector('[data-stat="lm_studies"]'); if (top) top.textContent = d.papers.length.toLocaleString("en-GB");
  if (!host) return;
  // per kind of outcome: study -> the directions of its findings there
  const by = new Map();
  for (const f of d.findings) {
    if (f.job_scope === "ai_specific_jobs_or_skills") continue;      // the page's own default (labor_market.js state.aiskill): demand for AI skills is not a change in the jobs AI touches
    if (!by.has(f.type)) by.set(f.type, new Map());
    const m = by.get(f.type); if (!m.has(f.pid)) m.set(f.pid, new Set()); m.get(f.pid).add(f.econ_dir);
  }
  const rows = [...by].filter(([type]) => type !== "other").map(([type, m]) => {
    const c = { loss: 0, null: 0, gain: 0, other: 0 };
    for (const dirs of m.values()) c[bucketOf(dirs)]++;
    return { type, label: labels[type] || type.replace(/_/g, " "), n: m.size, c };
  }).filter((x) => x.n >= MIN_STUDIES).sort((a, b) => b.n - a.n);
  const max = Math.max(...rows.map((x) => x.n), 1);
  host.innerHTML = `<h3>What the studies find, by kind of outcome</h3>`
    + `<p class="caption">Number of studies. A study counts once per kind of outcome, by the direction its findings there point for workers. Findings about AI-specific jobs or skills are left out, as on the Labor Market Impacts page; kinds of outcome with fewer than ${MIN_STUDIES} studies are not shown.</p>`
    + `<div class="legend" style="margin-bottom:12px">${BUCKETS.map(([, name, col]) => `<span><i class="sw" style="background:${col}"></i>${esc(name)}</span>`).join("")}</div>`
    + `<div class="hlm-rows">${rows.map((x) => `<div class="hlm-row"><span class="hlm-name">${esc(x.label)}</span><span class="hlm-bar" style="width:${(100 * x.n / max).toFixed(2)}%">`
      + BUCKETS.filter(([k]) => x.c[k]).map(([k, name, col]) => `<span class="hlm-seg" style="flex:${x.c[k]} 1 0;background:${col}" title="${esc(x.label)}: ${x.c[k]} of ${x.n} studies, ${esc(name.toLowerCase())}">${x.c[k]}</span>`).join("")
      + `</span><span class="hlm-n">${x.n}</span></div>`).join("")}</div>`
    + `<p class="count">${d.papers.length} studies with ${d.findings.length.toLocaleString("en-GB")} findings; a study can have findings on several kinds of outcome.</p>`;
}

main().catch((e) => { console.error(e); const h = document.getElementById("home-lm-outcomes"); if (h) h.innerHTML = `<p class="note">The labour-market overview could not be loaded.</p>`; });
