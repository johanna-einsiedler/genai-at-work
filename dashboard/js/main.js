// main.js — the analysis page (analysis.html): load the release, derive, draw. Every number is a row
// of the release; hover a mark to see the passage it was read from, click to pin it under the figure.
// A click on a bar of "who did the tasks" or "expertise" filters every figure to those studies.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale } from "./charts/shared.js";
import { drawEffects, drawSubgroups, modeRows } from "./charts/effects.js";
import { drawOverTime } from "./charts/over-time.js";
import { drawRadial } from "./charts/radial.js";
import { drawMatrix, drawBars, FIELDS } from "./charts/coverage.js";
import { drawPooled } from "./charts/pooled.js";
import { drawSynthesis } from "./synthesis.js";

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
  // split the direction and percent figures by a field of the arm or the study (the user, 25 Nov 2026): one facet per value, ranked by studies
  const SPLITS = ["sample_expertise", "ai_role", "is_agentic", "research_design", "sample_population_type", "task_label"];
  const split = document.createElement("select"); split.id = "fx-split"; split.className = "seg"; split.setAttribute("aria-label", "split the figures by");
  split.innerHTML = `<option value="">no split</option>` + SPLITS.map((f) => `<option value="${esc(f)}">split by ${esc(FIELDS[f].label.toLowerCase())}</option>`).join("");
  split.addEventListener("change", () => { state.split = split.value; redraw(); });
  controls.appendChild(split);
  const facet = (root, v, draw) => {
    const f = state.split;
    if (!f) { draw(root, v); return; }
    root.innerHTML = "";
    const count = new Map();
    for (const d of v.rows) if (d.role !== "reference") { const k = FIELDS[f].of(d) || ""; if (!k) continue; if (!count.has(k)) count.set(k, new Set()); count.get(k).add(d.study); }
    const vals = [...count.entries()].map(([k, s]) => [k, s.size]).sort((a, b) => b[1] - a[1]).slice(0, 6);
    vals.forEach(([val, ns], i) => {
      const h = document.createElement("h3"); h.className = "facet"; h.textContent = `${FIELDS[f].label}: ${FIELDS[f].name(val, tables, labelOf)} (${ns} ${ns === 1 ? "study" : "studies"})`; root.appendChild(h);
      const el = document.createElement("div"); el.className = "facet-body"; el.id = `${root.id}-f${i}`; root.appendChild(el);
      draw(el, { ...v, rows: v.rows.filter((d) => d.role === "reference" || FIELDS[f].of(d) === val) });
    });
  };
  const toggle = (field, value) => { if (state.filters[field] === value) delete state.filters[field]; else state.filters[field] = value; redraw(); };

  function redraw() {
    const v = view();
    const contrasts = v.rows.filter((d) => d.role !== "reference"), main = contrasts.filter((d) => d.role === "main");
    const on = Object.keys(state.filters).length;
    $("#counts").textContent = `${v.papers.length} papers · ${new Set(contrasts.map((d) => `${d.rec.id}|${d.task}`)).size} tasks · ${contrasts.length} estimates, ${main.length} of them the papers' main specifications${on ? ` · filtered` : ""}`;
    const chips = $("#filters");
    chips.innerHTML = on ? Object.entries(state.filters).map(([f, val]) => `<button class="chip" data-field="${esc(f)}">${esc(FIELDS[f].label)}: ${esc(FIELDS[f].name(val, tables, labelOf))} ×</button>`).join("") + `<button class="chip clear">show all studies</button>` : "";
    chips.querySelectorAll("button[data-field]").forEach((b) => b.addEventListener("click", () => toggle(b.dataset.field, state.filters[b.dataset.field])));
    const clr = chips.querySelector(".clear"); if (clr) clr.addEventListener("click", () => { state.filters = {}; redraw(); });
    drawMatrix($("#matrix"), v, { tips: tipsOv, tables, labelOf });
    drawBars($("#bars"), model, { tables, labelOf, state, view, onToggle: toggle });
    facet($("#fx-radial"), v, (el, m) => drawRadial(el, m, { tips: tipsFx, tables, colour, labelOf, state, onOutcome: (k) => { state.outcome = k; redraw(); } }));
    facet($("#fx-pct"), v, (el, m) => drawEffects({ pct: el, g: null }, m, { tips: tipsFx, tables, colour, classLabel, state }));
    drawOverTime($("#fx-time"), modeRows(v, state), v, { tips: tipsFx, tables, classLabel });
    drawSubgroups($("#sub"), v, { tips: tipsSub, tables, colour, state, subgroups });
  }
  redraw();
  drawPooled($("#fx-meta"), ctx);
  drawSynthesis(ctx, { tips: { covered: tipsOv, effects: tipsFx, subgroups: tipsSub } }).catch((e) => console.warn("no section overviews:", e));
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit.`;
  window.__model = model;
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
