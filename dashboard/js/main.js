// main.js — the analysis page (analysis.html): load the release, derive, draw. Every number is a row
// of the release; hover a mark to see the passage it was read from, click to pin it under the figure.
// A click on a bar of "The corpus" filters that section's other charts to those studies.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale, tidyAbout } from "./charts/shared.js";
import { drawPercent } from "./charts/percent.js";
import { drawWhoBenefits } from "./charts/who-benefits.js";
import { drawOverTime } from "./charts/over-time.js";
import { drawDirection } from "./charts/direction.js";
import { drawMatrix, drawBars, FIELDS } from "./charts/corpus.js";
import { drawPooled } from "./charts/pooled.js";
import { drawExpertise } from "./charts/expertise.js";           // expertise within a study and across studies (a static pilot on 30 Nov 2026; a figure since 1 Dec 2026)
import { drawBelief } from "./charts/belief.js";                // a visitor's prior against the pooled evidence (the user, 29 Nov 2026; shown again 30 Nov 2026)
// parked, not drawn: charts/other-comparisons.js
import { drawComplexity } from "./charts/complexity.js";
import { drawSynthesis } from "./synthesis.js";
import { sectionRail } from "./rail.js";                         // the index of the numbered sections at the window's edge (1 Dec 2026)
import { traceHint, tapNearest } from "./trace.js";               // the line that says a mark is traceable; taps that go to the nearest dot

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
  // a filter value is a code, or the list of codes a bar folded into Other
  const passes = (d, except) => Object.entries(state.filters).every(([f, v]) => f === except || (Array.isArray(v) ? v.includes(FIELDS[f].of(d)) : FIELDS[f].of(d) === v));
  const view = (except) => {
    const rows = model.rows.filter((d) => d.role === "reference" || passes(d, except));
    const keep = new Set(rows.filter((d) => d.role !== "reference").map((d) => d.title));
    return { ...model, rows, papers: model.papers.filter((p) => keep.has(p.title)) };
  };
  const tipsOv = createTips({ release, panel: "#ov-panel" }), tipsFx = createTips({ release, panel: "#fx-panel" }), tipsSub = createTips({ release, panel: "#sub-panel" }),
    tipsTime = createTips({ release, panel: "#time-panel" }), tipsCx = createTips({ release, panel: "#cx-panel" }), tipsEx = createTips({ release, panel: "#expertise-panel" });
  const controls = $("#fx-controls");
  // which estimates (the subgroup-and-robustness option is gone, the user, 25 Nov 2026), and, set apart, the comparison of two groups
  controls.innerHTML = `<div class="ctlrow"><span class="ctllab">Estimates</span><div class="controls"><button class="seg on" data-mode="main">headline estimate (one per outcome kind, task and arm pair)</button><button class="seg" data-mode="estimates">all main-specification estimates</button></div></div>`;
  const modeRow = controls.querySelector(".ctlrow");
  modeRow.querySelectorAll("button[data-mode]").forEach((b) => b.addEventListener("click", () => { state.mode = b.dataset.mode; modeRow.querySelectorAll("button[data-mode]").forEach((x) => x.classList.toggle("on", x === b)); redraw(); }));
  // split the effects by two groups of arms (the user, 25 Nov 2026): the direction and over-time figures draw the first group in a dark
  // shade and the second in a light one, the percent strip gets one panel per group; arms in neither group leave the split view
  const SPLITS = {
    sample_expertise: { label: "expertise", a: ["experts", (v) => v === "expert"], b: ["non-experts", (v) => ["novice", "intermediate", "mixed"].includes(v)] },
    is_agentic: { label: "agentic AI", a: ["agentic AI", (v) => v === "agentic"], b: ["non-agentic AI", (v) => v === "not agentic"] },
    research_design: { label: "research design", a: ["randomised", (v) => /_rct$/.test(v)], b: ["not randomised", (v) => !!v && !/_rct$/.test(v)] },
    peer_reviewed: { label: "peer review", a: ["peer reviewed", (v) => v === "yes"], b: ["not peer reviewed", (v) => v === "no"] },
    sample_population_type: { label: "who did the task", a: ["professionals", (v) => /^professionals/.test(v)], b: ["students, crowd and public", (v) => ["students", "crowdworkers_online_panel", "general_population"].includes(v)] },
    ai_role: { label: "AI role", a: ["open-ended assistance", (v) => v === "open_ended_assistance"], b: ["other AI roles", (v) => !!v && !["open_ended_assistance", "none", "ai_only"].includes(v)] },
  };
  // the comparison as one labelled row of choices right under the figure's paragraph (the user, 26 Nov 2026, in place of the grey box with
  // a menu): each choice carries a two-shade dot, and the row says which group is the dark shade once a comparison is on
  const splitBox = document.createElement("div"); splitBox.className = "cmp";
  const paintSplit = () => {
    const sp = state.split && SPLITS[state.split];
    splitBox.innerHTML = `<span class="ctllab">Compare two groups</span><div class="cmp-opts" role="radiogroup" aria-label="compare two groups">`
      + `<button type="button" class="cmp-opt${sp ? "" : " on"}" data-split="" role="radio" aria-checked="${!sp}">no comparison</button>`
      + Object.entries(SPLITS).map(([f, x]) => `<button type="button" class="cmp-opt${state.split === f ? " on" : ""}" data-split="${esc(f)}" role="radio" aria-checked="${state.split === f}"><i class="tt" aria-hidden="true"></i>${esc(x.a[0])} <span class="vs">vs</span> ${esc(x.b[0])}</button>`).join("")
      + `</div>`
      + (sp ? `<p class="cmp-key"><i class="sw dark"></i>${esc(sp.a[0])} in the dark shade, <i class="sw light"></i>${esc(sp.b[0])} in the light one; arms in neither group leave the figure.</p>`
        : `<p class="cmp-key muted">Split the figure by who did the work, what the AI did or how the study was run: each count is then drawn for both groups.</p>`);
    splitBox.querySelectorAll("button[data-split]").forEach((b) => b.addEventListener("click", () => { state.split = b.dataset.split; paintSplit(); redraw(); }));
  };
  paintSplit();
  const splitNow = () => {
    const f = state.split, sp = f && SPLITS[f];
    if (!sp) return null;
    return { field: f, label: sp.label, a: { label: sp.a[0] }, b: { label: sp.b[0] },
      of: (d) => { const v = FIELDS[f].of(d); return sp.a[1](v) ? "a" : sp.b[1](v) ? "b" : null; } };
  };
  const facet = (root, v, draw) => {
    const sp = splitNow();
    if (!sp) { draw(root, v); return; }
    root.innerHTML = "";
    ["a", "b"].forEach((g, i) => {
      const rs = v.rows.filter((d) => d.role === "reference" || sp.of(d) === g), ns = new Set(rs.filter((d) => d.role !== "reference").map((d) => d.study)).size;
      const h = document.createElement("h3"); h.className = "facet"; h.textContent = `${sp[g].label} (${ns} ${ns === 1 ? "study" : "studies"})`; root.appendChild(h);
      const el = document.createElement("div"); el.className = "facet-body"; el.id = `${root.id}-f${i}`; root.appendChild(el);
      draw(el, { ...v, rows: rs });
    });
  };
  const same = (x, y) => JSON.stringify(x) === JSON.stringify(y);
  const toggle = (field, value) => { if (same(state.filters[field], value)) delete state.filters[field]; else state.filters[field] = value; redraw(); };

  function redraw() {
    // the bar filters of "The corpus" apply to that section only; the effects and who-benefits sections always
    // show every study (the user, 25 Nov 2026)
    const v = view();
    const contrasts = model.rows.filter((d) => d.role !== "reference"), main = contrasts.filter((d) => d.role === "main");
    const on = Object.keys(state.filters).length;
    const lo = model.leftOut || {}, na = Object.keys((ctx.exclusions || {}).auto || {}).length, nd = Object.keys(model.dropped || {}).length - na, nt = Object.keys((ctx.exclusions || {}).same_trial || {}).length;
    $("#counts").textContent = `${model.papers.length} papers · ${new Set(contrasts.map((d) => `${d.rec.id}|${d.task}`)).size} tasks · ${contrasts.length} estimates, ${main.length} of them the papers' main specifications`
      + (lo.entries ? `. Left out: ${lo.entries} entries that are no work task (surveys and tests, the AI's own output, programme or market results) with their ${lo.estimates} estimates` : "")
      + (nd ? `${lo.entries ? ";" : ". Left out:"} ${nd} papers that are other reports of an included study or were excluded on review` : "")
      + (na ? `; ${na} papers in which every arm used AI, left out by the automatic filter pending review` : "")
      + (nt ? `; ${nt} reports of a trial already in the set count under that trial` : "") + (lo.entries || nd || na || nt ? "." : "");
    const chips = $("#filters");
    const valName = (f, val) => (Array.isArray(val) ? "Other" : FIELDS[f].name(val, tables, labelOf));
    chips.innerHTML = on ? `<span class="muted small">Filtering the sample charts:</span> ` + Object.entries(state.filters).map(([f, val]) => `<button class="chip" data-field="${esc(f)}">${esc(FIELDS[f].label)}: ${esc(valName(f, val))} ×</button>`).join("") + `<button class="chip clear">show all studies</button>` : "";
    chips.querySelectorAll("button[data-field]").forEach((b) => b.addEventListener("click", () => toggle(b.dataset.field, state.filters[b.dataset.field])));
    const clr = chips.querySelector(".clear"); if (clr) clr.addEventListener("click", () => { state.filters = {}; redraw(); });
    // the task × AI-role matrix, back (the user, 25 Nov 2026): every study, not filtered by the sample charts below it
    try { drawMatrix($("#matrix") || document.createElement("div"), model, { tips: tipsOv, tables, labelOf }); } catch (e) { console.error("#matrix:", e); }
    drawBars($("#bars"), model, { tables, labelOf, state, view, onToggle: toggle });
    const sp = splitNow();
    // the effects and who-benefits figures: AI against no AI only (the user, 25 Nov 2026); the other comparisons get their own figure
    // and only outcomes with a better direction: "messages read" going down is not the AI doing worse (30 Nov 2026)
    const core = { ...model, rows: model.rows.filter((d) => d.role === "reference" || (d.aiVsNoAi && !d.neutral)) };
    // each figure on its own: a figure whose place is missing (a cached older page) or that fails is skipped, the others still draw
    const fig = (sel, draw) => { const el = $(sel); if (!el) return; try { draw(el); } catch (e) { console.error(`${sel}:`, e); el.innerHTML = `<p class="muted small">This figure could not be drawn; reload the page.</p>`; } };
    fig("#fx-radial", (el) => {
      drawDirection(el, core, { tips: tipsFx, tables, labelOf, state, split: sp, redraw, onOutcome: (k) => { state.outcome = k; redraw(); } });
      // the section's own settings sit in the first figure's card, under its title and paragraph (the user, 25 Nov 2026): which
      // estimates above the outcome row, the comparison of two groups below the study rows; they still apply to every figure here
      const rows = [...el.querySelectorAll(".body > .ctlrow")];
      // under the paragraph: the comparison first, then the estimate, outcome and count rows (the user, 26 Nov 2026)
      if (rows.length) { rows[0].before(splitBox, modeRow); }
      else { const h = el.querySelector(":scope > p.findings") || el.querySelector("h3"); if (h) h.after(splitBox, modeRow); }
    });
    // the other comparisons' figure is off for now (the user, 25 Nov 2026); charts/other-comparisons.js keeps it
    // every setting acts on the figure it sits in only (the user, 25 Nov 2026): the percent strip, the over-time figure and who
    // benefits read the headline estimates and carry their own controls
    const own = { mode: "main", taskLabel: state.taskLabel };
    fig("#fx-pct", (el) => drawPercent(el, core, { tips: tipsFx, tables, colour, classLabel, state: own }));
    fig("#fx-time", (el) => drawOverTime(el, core, { tips: tipsTime, tables, classLabel, labelOf, split: null, state: own }));
    fig("#sub", (el) => drawWhoBenefits(el, core, { tips: tipsSub, tables, colour, state: own, subgroups }));
    fig("#fx-expertise", (el) => drawExpertise(el, core, { tips: tipsEx, tables, subgroups, classLabel }));
    tidyAbout();
  }
  // the pinned evidence panel (the user, 25 Nov 2026): on a wide screen at the left, level with the reader, the page moving over while
  // it is open; on a phone right under the figure that was clicked
  let lastFig = null;
  document.addEventListener("click", (e) => { const f = e.target.closest && e.target.closest(".card, .facet-body"); if (f && !f.closest(".side")) lastFig = f; }, true);
  const narrow = () => window.matchMedia("(max-width: 900px)").matches;
  for (const side of document.querySelectorAll(".side")) {
    new MutationObserver(() => {
      document.body.classList.toggle("side-open", [...document.querySelectorAll(".side")].some((x) => x.childElementCount > 0));
      if (narrow() && side.childElementCount && lastFig && lastFig.closest("section") === side.closest("section") && lastFig.nextElementSibling !== side) {
        lastFig.after(side); side.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    }).observe(side, { childList: true });
  }
  redraw();
  drawPooled($("#fx-meta"), ctx);
  { const el = $("#fx-belief"); if (el) drawBelief(el, ctx).catch((e) => { console.error("#fx-belief:", e); el.remove(); }); }
  // task complexity: its own figures, every task of the complexity run, no page setting applies (the user, 27 Nov 2026)
  drawComplexity({ defs: $("#cx-defs"), dist: $("#cx-dist"), quad: $("#cx-quad"), rank: $("#cx-rank") },
    { cx: ctx.complexity, model, effModel: { ...model, rows: model.rows.filter((d) => d.role === "reference" || (d.aiVsNoAi && !d.neutral)) }, tables, taskTypes: ctx.taskTypes, tips: tipsCx, colour, labelName: (k) => (k === "__several__" ? "several task types" : labelOf(tables.entries, "task_label", k)) });
  tidyAbout();
  drawSynthesis(ctx, { tips: { covered: tipsOv, effects: tipsFx, subgroups: tipsSub } }).catch((e) => console.warn("no section overviews:", e));
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit.`;
  window.__model = model;
  traceHint($("main")); tapNearest($("main")); sectionRail($("main"));
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
