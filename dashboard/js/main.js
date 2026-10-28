// main.js — load the release, derive, draw. Every number on the page is a row of the release;
// hover a mark to see the passage it was read from, click to pin it under the figure.
import { loadRelease, createTips, esc, day, fmt } from "../lib/metalens-dash.js";
import { buildModel, counts, labelFor, code } from "./derive.js";
import { colourScale, legend } from "./charts/shared.js";
import { drawEffects, drawSubgroups } from "./charts/effects.js";
import { drawMatrix, drawBars } from "./charts/coverage.js";
import { drawPapers } from "./charts/papers.js";

const $ = (s) => document.querySelector(s);
const FULL = /^(|full sample|all|overall|pooled|whole sample|entire sample|all participants|total)$/i;

async function main() {
  const cfg = await (await fetch("data/config.json", { cache: "no-cache" })).json();
  const release = await loadRelease(`data/${cfg.release}`);
  const meta = release.meta;
  const tables = {};
  for (const u of meta.units) tables[u.id] = await release.table(u.id);
  let studies = null;
  try { const r = await fetch(`data/${cfg.release}/studies.json`, { cache: "no-cache" }); if (r.ok) studies = await r.json(); } catch (e) { /* no sidecar */ }
  const model = buildModel(release, tables, studies);
  for (const d of model.rows) d.subgroupRow = !FULL.test(d.subgroup.trim());
  const labelOf = (table, column, value, sc) => {
    if (table) return labelFor(table, column, value);
    const lab = sc && sc.labels && sc.labels[column] && sc.labels[column].options && sc.labels[column].options[code(value)];
    return lab || String(code(value)).replace(/_/g, " ");
  };
  const c = counts(model);
  const state = { all: false, taskLabel: (k) => labelOf(tables.entries, "task_label", k) };
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const pretty = (s) => { s = String(s).replace(/^productivity_effect\s+/i, "Productivity: ").replace(/_/g, " "); return s.charAt(0).toUpperCase() + s.slice(1); };
  const classLabel = (k) => pretty(labelOf(tables.results, "finding_type", k));
  state.taskLabel = (k) => pretty(labelOf(tables.entries, "task_label", k));

  // hero status
  const cred = meta.credibility || {}, rel = meta.release || {}, ds = meta.dataset || {};
  const dsUrl = cfg.dataset_public === false ? null : ((meta.evidence_policy || {}).dataset_url || ds.url || ds.published_url || cfg.dataset_url);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : `<span>cut from the model's records on a local Metalens, before the coders' verification</span>`}
    <span class="mono">${esc((rel.content_sha || "").slice(0, 10))}</span>`;

  // overview tiles
  const contrasts = model.rows.filter((d) => d.role !== "reference");
  const years = model.papers.map((p) => p.year).filter(Boolean);
  const countries = new Set(); for (const a of tables.arms.rows) for (const x of ([].concat(a.get("countries") || []))) if (x) countries.add(String(x));
  const verified = tables.results.rows.filter((r) => r.get("_status") === "verified").length;
  const tiles = [
    ["papers", model.papers.length, "blue"], ["tasks", tables.entries.rows.length, ""], ["arms", tables.arms.rows.length, ""],
    ["outcomes", tables.outcomes ? tables.outcomes.rows.length : "—", ""], ["estimates", contrasts.length, "green"], ["main estimates", c.main, ""],
    ["rows verified", `${Math.round(100 * verified / Math.max(1, tables.results.rows.length))}%`, verified ? "green" : "pink"],
    ["years", years.length ? `${Math.min(...years)}–${Math.max(...years)}` : "—", ""],
  ];
  $("#tiles").innerHTML = tiles.map(([l, v, k]) => `<div class="tile ${k}"><div class="v">${esc(v)}</div><div class="l">${esc(l)}</div></div>`).join("");

  // sections
  const tipsFx = createTips({ release, panel: "#fx-panel" }), tipsSub = createTips({ release, panel: "#sub-panel" }), tipsCards = createTips({ release, panel: "#cards-panel" }), tipsCov = createTips({ release, panel: "#fx-panel" });
  drawMatrix($("#matrix"), model, { tips: tipsCov, tables, labelOf });
  drawBars($("#bars"), model, { tips: tipsCov, tables, labelOf, studies });
  const controls = $("#fx-controls");
  controls.innerHTML = `<button class="seg on" data-all="0">main estimates</button><button class="seg" data-all="1">all estimates</button>`;
  const redraw = () => {
    drawEffects({ pct: $("#fx-pct"), g: $("#fx-g") }, model, { tips: tipsFx, tables, colour, classLabel, state });
    drawSubgroups($("#sub"), model, { tips: tipsSub, tables, colour, state });
  };
  controls.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.all = b.dataset.all === "1"; controls.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); redraw(); }));
  redraw();
  drawPapers($("#cards"), model, { tips: tipsCards, tables, labelOf, studies });

  // methods
  const how = Object.entries(c.pctBy).map(([k, v]) => `${v} ${k}`).join(", ");
  const howG = Object.entries(c.gBy).map(([k, v]) => `${v} ${k}`).join(", ");
  $("#methods-body").innerHTML = `
    <div class="steps">
      <div class="step"><div class="k">1</div><b>Search and screening.</b> Papers found across sources, screened on the abstract and the full text against four criteria (an AI treatment, a work outcome, per-person or per-team measurement, a comparison design).</div>
      <div class="step"><div class="k">2</div><b>Four-pass extraction.</b> A model transcribes every table, figure and text number as printed; lists the tasks, arms, outcomes and estimands; maps each estimand to the estimates the paper reports; and codes the study, task and arm variables. The abstract is withheld.</div>
      <div class="step"><div class="k">3</div><b>Checks.</b> Every quote is located in the PDF and every number is checked to be in its quote; failures are listed for review.</div>
      <div class="step"><div class="k">4</div><b>Coders.</b> Two coders define the tasks, arms and outcomes from the evidence alone, match the model's estimands to them and accept or reject each estimate. Verified rows appear filled; unverified rows hollow.</div>
      <div class="step"><div class="k">5</div><b>Release.</b> The dataset is frozen as a Metalens release (tables and the evidence behind each cell); this page reads that release and nothing else.</div>
    </div>
    <h3>What is derived here</h3>
    <p>The release carries numbers as printed. This page derives two things for the figures. <b>Percent change</b> against the reference arm: ${esc(how) || "—"}; a percent change is derived only for outcomes on a ratio scale (counts, times, rates, shares), never for scores, rating scales, coefficients or logs. <b>Standardised difference</b>: ${esc(howG) || "—"}. For outcomes where lower is better (time, errors) the sign is flipped, so positive always means the AI arm did better; the tooltip states the printed value. ${c.nativeOnly} estimates in other units (regression coefficients, differences-in-differences, interactions, scores) are not plotted; they are on the paper cards as reported. Nothing is pooled across papers.</p>
    <h3>Status</h3>
    <p>${esc(cred.label || "")}: ${fmt(cred.audited)} of ${fmt(cred.n_records)} records verified by a human. ${esc(rel.notes || "")}</p>
    <h3>Cite</h3>
    <div class="citebox">${esc(ds.citation || `${ds.title || "Dataset"} (release v${rel.number}). Metalens.`)}${rel.doi ? `\nhttps://doi.org/${esc(rel.doi)}` : ""}</div>`;
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit. Part of <a href="https://metalens.tech">metalens</a>.`;
  console.table({ rows: c.rows, reference: c.reference, main: c.main, supporting: c.supporting, robustness: c.robustness, pct: c.pct, g: c.g, nativeOnly: c.nativeOnly });
  window.__model = model;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
