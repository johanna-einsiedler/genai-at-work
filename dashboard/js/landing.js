// landing.js — the home page: the release's status line and the time-saved chart, one headline estimate per study and task.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale } from "./charts/shared.js";
import { drawRadial } from "./charts/radial.js";

const $ = (s) => document.querySelector(s);

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, model, labelOf } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : `<span>cut from the model's records, before the coders' verification</span>`}`;
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const tips = createTips({ release, panel: "#home-panel" });
  drawRadial($("#home-radial"), model, { tips, tables, colour, labelOf, state: { mode: "one" } });
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit. Part of <a href="https://metalens.tech">metalens</a>.`;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}.</span>`; });
