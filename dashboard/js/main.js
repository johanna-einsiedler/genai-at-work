// main.js — the overview page: load the release, derive, draw. Every number is a row of the
// release; hover a mark to see the passage it was read from, click to pin it under the figure.
import { createTips, esc, day, fmt } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale } from "./charts/shared.js";
import { drawTimeline } from "./charts/timeline.js";
import { drawEffects, drawSubgroups } from "./charts/effects.js";
import { drawRadial } from "./charts/radial.js";
import { drawMatrix, drawBars } from "./charts/coverage.js";

const $ = (s) => document.querySelector(s);

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, studies, model, counts: c, labelOf } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  const state = { mode: "one", all: false, taskLabel: (k) => labelOf(tables.entries, "task_label", k) };
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const classLabel = (k) => labelOf(tables.results, "finding_type", k);

  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : `<span>cut from the model's records on a local Metalens, before the coders' verification</span>`}
    <span class="mono">${esc((rel.content_sha || "").slice(0, 10))}</span>`;

  const contrasts = model.rows.filter((d) => d.role !== "reference");
  const verified = tables.results.rows.filter((r) => r.get("_status") === "verified").length;
  $("#counts").textContent = `${model.papers.length} papers · ${tables.entries.rows.length} tasks · ${tables.arms.rows.length} arms · ${tables.outcomes ? tables.outcomes.rows.length : "—"} outcomes · ${contrasts.length} estimates, ${c.main} of them main · ${Math.round(100 * verified / Math.max(1, tables.results.rows.length))}% of rows verified by a coder`;

  const tipsOv = createTips({ release, panel: "#ov-panel" }), tipsFx = createTips({ release, panel: "#fx-panel" }), tipsSub = createTips({ release, panel: "#sub-panel" });
  drawTimeline($("#timeline"), model, { tables, labelOf, studies, tips: tipsOv });
  drawMatrix($("#matrix"), model, { tips: tipsOv, tables, labelOf });
  drawBars($("#bars"), model, { tips: tipsOv, tables, labelOf });
  const controls = $("#fx-controls");
  controls.innerHTML = `<button class="seg on" data-mode="one">one per study and task</button><button class="seg" data-mode="main">main estimates</button><button class="seg" data-mode="all">all estimates</button>`;
  const redraw = () => {
    state.all = state.mode === "all";
    drawRadial($("#fx-radial"), model, { tips: tipsFx, tables, colour, labelOf, state });
    drawEffects({ pct: $("#fx-pct"), g: $("#fx-g") }, model, { tips: tipsFx, tables, colour, classLabel, state });
    drawSubgroups($("#sub"), model, { tips: tipsSub, tables, colour, state });
  };
  controls.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.mode = b.dataset.mode; controls.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); redraw(); }));
  redraw();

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
    <p>The release carries numbers as printed. This page derives two things for the figures. <b>Percent change</b> against the reference arm: ${esc(how) || "—"}; a percent change is derived only for outcomes on a ratio scale (counts, times, rates, shares), never for scores, rating scales, coefficients or logs. <b>Standardised difference</b>: ${esc(howG) || "—"}. For outcomes where lower is better (time, errors) the sign is flipped, so positive always means the AI arm did better; the tooltip states the printed value. ${c.nativeOnly} estimates in other units (regression coefficients, differences-in-differences, interactions, scores) are not plotted; they are in the <a href="papers.html">studies</a> as reported. Nothing is pooled across papers.</p>
    <h3>One dot per estimate, or one per study and task</h3>
    <p>A paper with several tasks, treatment arms, outcomes or subgroups contributes one dot per estimand (task × arm × reference arm × outcome × subgroup × horizon), each against its own reference arm; nothing is weighted or pooled. The default view keeps one <b>headline estimate per study and task</b>, chosen by a fixed rule among the main estimates for the full sample on a common scale: (a) the task's primary horizon, the one that the most outcome × arm pairs share; (b) the first treatment arm the paper defines; (c) the first outcome the paper defines, work performance before behaviour, subjective reports and learning; (d) the first estimate. The same rule, restricted to time outcomes, picks the headline dots of the time-saved chart. "Main estimates" shows every main estimate and "all estimates" adds the supporting and robustness ones.</p>
    <h3>Status</h3>
    <p>${esc(cred.label || "")}: ${fmt(cred.audited)} of ${fmt(cred.n_records)} records verified by a human. ${esc(rel.notes || "")}</p>
    <h3>Cite</h3>
    <div class="citebox">${esc(ds.citation || `${ds.title || "Dataset"} (release v${rel.number}). Metalens.`)}${rel.doi ? `\nhttps://doi.org/${esc(rel.doi)}` : ""}</div>`;
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit. Part of <a href="https://metalens.tech">metalens</a>.`;
  console.table({ rows: c.rows, reference: c.reference, main: c.main, supporting: c.supporting, robustness: c.robustness, pct: c.pct, g: c.g, nativeOnly: c.nativeOnly });
  window.__model = model;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
