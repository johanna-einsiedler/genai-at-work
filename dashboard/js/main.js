// main.js — the analysis page (analysis.html): load the release, derive, draw. Every number is a row
// of the release; hover a mark to see the passage it was read from, click to pin it under the figure.
// A click on a bar of "who did the tasks" or "expertise" filters every figure to those studies.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale } from "./charts/shared.js";
import { drawEffects, drawSubgroups, drawGini } from "./charts/effects.js";
import { drawRadial } from "./charts/radial.js";
import { drawMatrix, drawBars, FIELDS } from "./charts/coverage.js";

const $ = (s) => document.querySelector(s);

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, model, labelOf, subgroups } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  const state = { mode: "main", outcome: "productivity_time", filters: {}, taskLabel: (k) => labelOf(tables.entries, "task_label", k) };
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const classLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));

  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : ""}
    <span class="mono">${esc((rel.content_sha || "").slice(0, 10))}</span>`;

  // the view under the active filters: a contrast row passes when every filtered field matches
  // (except the field named, so a bar chart can keep all its own categories); reference rows stay
  const passes = (d, except) => Object.entries(state.filters).every(([f, v]) => f === except || FIELDS[f].of(d) === v);
  const view = (except) => {
    const rows = model.rows.filter((d) => d.role === "reference" || passes(d, except));
    const keep = new Set(rows.filter((d) => d.role !== "reference").map((d) => d.title));
    return { ...model, rows, papers: model.papers.filter((p) => keep.has(p.title)) };
  };
  const tipsOv = createTips({ release, panel: "#ov-panel" }), tipsFx = createTips({ release, panel: "#fx-panel" }), tipsSub = createTips({ release, panel: "#sub-panel" });
  const controls = $("#fx-controls");
  controls.innerHTML = `<button class="seg on" data-mode="main">headline estimate (one per outcome kind, task and arm pair)</button><button class="seg" data-mode="estimates">all estimates</button><button class="seg" data-mode="all">incl. subgroup and robustness estimates</button>`;
  controls.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.mode = b.dataset.mode; controls.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); redraw(); }));
  const toggle = (field, value) => { if (state.filters[field] === value) delete state.filters[field]; else state.filters[field] = value; redraw(); };

  function redraw() {
    const v = view();
    const contrasts = v.rows.filter((d) => d.role !== "reference"), main = contrasts.filter((d) => d.role === "main");
    const verified = tables.results.rows.filter((r) => r.get("_status") === "verified").length;
    const on = Object.keys(state.filters).length;
    $("#counts").textContent = `${v.papers.length} papers · ${new Set(contrasts.map((d) => `${d.rec.id}|${d.task}`)).size} tasks · ${contrasts.length} estimates, ${main.length} of them the papers' main specifications · ${Math.round(100 * verified / Math.max(1, tables.results.rows.length))}% of rows verified by a coder${on ? ` · filtered` : ""}`;
    const chips = $("#filters");
    chips.innerHTML = on ? Object.entries(state.filters).map(([f, val]) => `<button class="chip" data-field="${esc(f)}">${esc(FIELDS[f].label)}: ${esc(FIELDS[f].name(val, tables, labelOf))} ×</button>`).join("") + `<button class="chip clear">show all studies</button>` : "";
    chips.querySelectorAll("button[data-field]").forEach((b) => b.addEventListener("click", () => toggle(b.dataset.field, state.filters[b.dataset.field])));
    const clr = chips.querySelector(".clear"); if (clr) clr.addEventListener("click", () => { state.filters = {}; redraw(); });
    drawMatrix($("#matrix"), v, { tips: tipsOv, tables, labelOf });
    drawBars($("#bars"), model, { tables, labelOf, state, view, onToggle: toggle });
    drawRadial($("#fx-radial"), v, { tips: tipsFx, tables, colour, labelOf, state, onOutcome: (k) => { state.outcome = k; redraw(); } });
    drawEffects({ pct: $("#fx-pct"), g: null }, v, { tips: tipsFx, tables, colour, classLabel, state });
    drawSubgroups($("#sub"), v, { tips: tipsSub, tables, colour, state, subgroups });
    drawGini($("#sub-gini"), v, { tips: tipsSub, tables, subgroups });
  }
  redraw();
  drawMeta($("#fx-meta"), ctx);
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit. Part of <a href="https://metalens.tech">metalens</a>.`;
  window.__model = model;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });

// the pooled estimates of scripts/analysis/meta.py (dashboard/data/<release>/meta.json): a model over all
// studies, not a filtered view, so it sits outside the page's filters
async function drawMeta(root, ctx) {
  let meta = null;
  try { const r = await fetch(new URL(`${ctx.cfg.release}/meta.json`, new URL("../data/", import.meta.url)), { cache: "no-cache" }); if (r.ok) meta = await r.json(); } catch (e) { /* none yet */ }
  const pct = (v) => (v == null || Number.isNaN(v) ? "—" : `${v > 0 ? "+" : ""}${v.toFixed(1)}%`);
  const ci = (o) => `${pct(o.pct)} <span class="muted">[${pct(o.pct_low)}, ${pct(o.pct_high)}]</span>`;
  root.innerHTML = `<h3>Pooled estimates, with the dependence between a study's estimates modelled</h3>`;
  if (!meta) { root.innerHTML += `<p class="caption">No pooled estimates for this release yet (run scripts/analysis/meta.py).</p>`; return; }
  const kinds = Object.entries(meta.outcomes).filter(([, v]) => v.overall);
  const metaName = (k) => (k === "productivity_time" ? "Time saved" : k.replace(/_/g, " "));
  const skipped = Object.entries(meta.outcomes).filter(([, v]) => !v.overall).map(([k, v]) => `${esc(metaName(k))} (${v.rows_with_variance} of ${v.rows_on_scale} rows with a variance, ${v.studies_with_variance} studies)`);
  root.innerHTML += `<p class="caption">Every main full-sample estimate on the ratio scale enters as a log response ratio with the variance from its standard error, confidence interval, or the arms' SDs and n; rows without one are left out. Correlated-and-hierarchical effects model (estimates nested in studies, within-study sampling errors correlated at ρ = ${meta.rho}), fitted by REML; cluster-robust CR2 standard errors with Satterthwaite degrees of freedom on the study; PET-PEESE for small-study effects; one estimate per study as a check. Percent in the better direction: time saved for time outcomes. Not filtered by the bars above.</p>`;
  let html = `<div class="tablewrap"><table><thead><tr><th>Outcome · task type</th><th>Studies</th><th>Estimates</th><th>Pooled change</th><th>τ · ω (log scale)</th><th>df</th></tr></thead><tbody>`;
  for (const [k, v] of kinds) {
    const o = v.overall;
    html += `<tr><td><b>${esc(metaName(k))}</b>, all tasks</td><td class="n">${o.studies}</td><td class="n">${o.estimates}</td><td class="n">${ci(o)}</td><td class="n">${o.tau.toFixed(2)} · ${o.omega.toFixed(2)}</td><td class="n">${o.df.toFixed(1)}</td></tr>`;
    for (const t of v.by_task || []) html += `<tr><td style="padding-left:28px">${esc(ctx.labelOf(ctx.tables.entries, "task_label", t.task_label))}</td><td class="n">${t.studies}</td><td class="n">${t.estimates}</td><td class="n">${ci(t)}</td><td></td><td class="n">${t.df.toFixed(1)}</td></tr>`;
    const pp = v.pet_peese, one = v.one_per_study, rs = v.rho_sensitivity || {};
    html += `<tr><td style="padding-left:28px" class="muted">publication bias: PET-PEESE (${pp.used.toUpperCase()}), Egger p = ${pp.egger_p == null ? "—" : pp.egger_p.toFixed(2)}</td><td></td><td></td><td class="n">${pct(pp.corrected_pct)} <span class="muted">[${pct(pp.corrected_low)}, ${pct(pp.corrected_high)}]</span></td><td></td><td></td></tr>`;
    if (one) html += `<tr><td style="padding-left:28px" class="muted">one estimate per study (headline rule), random effects</td><td class="n">${one.studies}</td><td class="n">${one.studies}</td><td class="n">${ci(one)}</td><td class="n">${one.tau.toFixed(2)}</td><td></td></tr>`;
    html += `<tr><td style="padding-left:28px" class="muted">ρ = 0.3 / 0.9 instead of ${meta.rho}</td><td></td><td></td><td class="n">${pct(rs["0.3"] && rs["0.3"].pct)} / ${pct(rs["0.9"] && rs["0.9"].pct)}</td><td></td><td></td></tr>`;
  }
  html += `</tbody></table></div>`;
  root.innerHTML += html + (skipped.length ? `<p class="count">Too few studies with a variance for: ${skipped.join("; ")}.</p>` : "") + `<p class="count">Built ${esc((meta.built_at || "").slice(0, 10))}; the method in scripts/analysis/meta.py, self-tested on simulated data (95% intervals cover the truth in 95% of runs).</p>`;
}
