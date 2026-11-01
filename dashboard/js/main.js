// main.js — the evidence page (evidence.html): load the release, derive, draw. Every number is a row of the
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
  controls.innerHTML = `<button class="seg on" data-mode="one">one per study and task</button><button class="seg" data-mode="unit">one per study, task and outcome</button><button class="seg" data-mode="main">main estimates</button><button class="seg" data-mode="all">all estimates</button>`;
  const redraw = () => {
    state.all = state.mode === "all";
    drawRadial($("#fx-radial"), model, { tips: tipsFx, tables, colour, labelOf, state });
    drawEffects({ pct: $("#fx-pct"), g: null }, model, { tips: tipsFx, tables, colour, classLabel, state });
    drawSubgroups($("#sub"), model, { tips: tipsSub, tables, colour, state });
  };
  controls.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.mode = b.dataset.mode; controls.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); redraw(); }));
  redraw();

  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit. Part of <a href="https://metalens.tech">metalens</a>.`;
  console.table({ rows: c.rows, reference: c.reference, main: c.main, supporting: c.supporting, robustness: c.robustness, pct: c.pct, g: c.g, nativeOnly: c.nativeOnly });
  window.__model = model;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
