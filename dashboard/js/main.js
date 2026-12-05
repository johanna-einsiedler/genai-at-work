// main.js — the analysis page (analysis.html): load the release, derive, draw. Every number is a row
// of the release; hover a mark to see the passage it was read from, click to pin it under the figure.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale, tidyAbout, studyTips } from "./charts/shared.js";
import { drawPercent } from "./charts/percent.js";
import { drawWhoBenefits } from "./charts/who-benefits.js";
import { drawOverTimeBars } from "./charts/over-time-bars.js";
import { drawDirection } from "./charts/direction.js";
import { directionFigure } from "./calc/direction.js";
import { code } from "./derive.js";
import { FIELDS } from "./charts/corpus.js";
import { drawPooled } from "./charts/pooled.js";
import { drawExpertise } from "./charts/expertise.js";           // expertise within a study and across studies (a static pilot on 30 Nov 2026; a figure since 1 Dec 2026)
// parked, not drawn: charts/other-comparisons.js
import { drawComplexity } from "./charts/complexity.js";
import { drawSynthesis } from "./synthesis.js";
import { drawStudyMap, drawSampleByRegion } from "./charts/world-map.js";             // where the studies ran (a trial, 3 Dec 2026)
import { drawDevelopers, drawModelLagRows, drawModelsCovered } from "./charts/model-lag.js";   // which models the studies used, and how long from model to paper (a trial, 3 Dec 2026)
import { drawOccupations } from "./charts/occupations.js";        // occupations of the studies against US employment (a trial, 3 Dec 2026); its scatter left the page on 5 Dec 2026 (the user)
import { drawTimelineBars } from "./charts/timeline-bars.js";     // the Home page's chart, in studies, at the top of The corpus
import { traceHint, tapNearest } from "./trace.js";               // the line that says a mark is traceable; taps that go to the nearest dot

const $ = (s) => document.querySelector(s);

async function main() {
  const PF = window.PaperFilter, chosenIds = PF ? PF.selected() : null;   // the reader's choice of papers (js/paper-filter.js)
  const ctx = await loadAll({ papers: chosenIds });
  const { release, meta, tables, model, labelOf, subgroups } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  const state = { mode: "main", outcome: "productivity_time", filters: {}, taskLabel: (k) => labelOf(tables.entries, "task_label", k) };
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const classLabel = (k) => (k === "productivity_time" ? "Time saved" : labelOf(tables.results, "finding_type", k));

  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : ""}
    <span class="mono">${esc((rel.content_sha || "").slice(0, 10))}</span>`;

  // a mark that counts studies pins its evidence by study, each study a link to its page (studyTips, charts/shared.js; the user, 5 Dec 2026)
  const mk = (panel) => studyTips(createTips({ release, panel }), ctx.model);
  const tipsOv = mk("#ov-panel"), tipsFx = mk("#fx-panel"), tipsSub = mk("#sub-panel"), tipsTime = mk("#time-panel"), tipsCx = mk("#cx-panel"), tipsEx = mk("#expertise-panel");
  // the top of The corpus: the Home page's chart, every study counted once, drawn once on the full set
  try { const el = $("#corpus-overview"); if (el) drawTimelineBars(el, model, { tables, labelOf, studies: ctx.studies, tips: tipsOv, unit: "studies", panel: "ov-panel" }); }
  catch (e) { console.error("#corpus-overview:", e); }
  // which models the evidence covers, then the time from each study's model to its paper (the user, 3 Dec 2026)
  for (const [sel, draw] of [["#corpus-developers", drawDevelopers], ["#corpus-models-b", drawModelsCovered], ["#corpus-models-a", drawModelLagRows]]) {
    try { const el = $(sel); if (el) draw(el, model, { tips: tipsOv }); } catch (e) { console.error(`${sel}:`, e); }
  }
  try { const el = $("#corpus-samples"); if (el) drawSampleByRegion(el, model, { tips: tipsOv }); } catch (e) { console.error("#corpus-samples:", e); }   // sample size by region (3 Dec 2026)
  // the studies by occupation group against US employment: BLS OEWS May 2025 by SOC major group (data/reference/oews_may2025_major.json)
  // with exposure and adoption by group (data/reference/occupation_measures_major.json): adoption on the bars, both in the scatter; without them if that file fails
  Promise.all([
    fetch(new URL("../data/reference/oews_may2025_major.json", import.meta.url)).then((r) => r.json()),
    fetch(new URL("../data/reference/occupation_measures_major.json", import.meta.url)).then((r) => r.json()).catch((e) => { console.error("#corpus-jobs measures:", e); return null; }),
  ]).then(([employment, measures]) => {
    for (const [sel, draw] of [["#corpus-jobs", drawOccupations]]) {
      try { const el = $(sel); if (el) draw(el, model, { employment, measures, tips: tipsOv }); } catch (e) { console.error(`${sel}:`, e); }
    }
  }).catch((e) => console.error("#corpus-jobs:", e));
  // the map of where the studies ran: the Home page's world outlines (data/adoption/world-110m.json), drawn when they arrive
  fetch(new URL("../data/adoption/world-110m.json", import.meta.url)).then((r) => r.json()).then((world) => {
    for (const f of world.features || []) if (f.id === "CN-TW") f.id = "TW";
    const el = $("#corpus-map"); if (el) drawStudyMap(el, model, { world, tips: tipsOv });
  }).catch((e) => console.error("#corpus-map:", e));
  // the figures read the headline estimates (state.mode stays "main"): the choice "headline or all main-specification estimates" is gone
  // (the user, 3 Dec 2026); the direction figure keeps one setting, each study once or each headline estimate (charts/direction.js)
  // split the effects by two groups of arms (the user, 25 Nov 2026): the direction and over-time figures draw the first group in a dark
  // shade and the second in a light one, the percent strip gets one panel per group; arms in neither group leave the split view
  const SPLITS = {
    sample_expertise: { label: "expertise", a: ["experts", (v) => v === "expert", "expert"], b: ["non-experts", (v) => ["novice", "intermediate", "mixed"].includes(v), "person"] },
    is_agentic: { label: "agentic AI", a: ["agentic AI", (v) => v === "agentic", "loop"], b: ["non-agentic AI", (v) => v === "not agentic", "step"] },
    research_design: { label: "research design", a: ["randomised", (v) => /_rct$/.test(v), "die"], b: ["not randomised", (v) => !!v && !/_rct$/.test(v), "eye"] },
    peer_reviewed: { label: "peer review", a: ["peer reviewed", (v) => v === "yes", "reviewed"], b: ["not peer reviewed", (v) => v === "no", "draft"] },
    sample_population_type: { label: "who did the task", a: ["professionals", (v) => /^professionals/.test(v), "briefcase"], b: ["students, crowd and public", (v) => ["students", "crowdworkers_online_panel", "general_population"].includes(v), "group"] },
    ai_role: { label: "AI role", a: ["open-ended assistance", (v) => v === "open_ended_assistance", "chat"], b: ["other AI roles", (v) => !!v && !["open_ended_assistance", "none", "ai_only"].includes(v), "tool"] },
  };
  // one small line drawing per group (a trial, the user, 3 Dec 2026): the two groups of a comparison stand side by side, each under
  // its drawing, and the pair is the choice. 24 by 24, drawn in the ink; once chosen, the first group's tile takes the dark shade
  // the figure draws it in and the second the light one
  const ICON = {
    expert: `<circle cx="9.5" cy="8" r="3.2"/><path d="M3.5 20c0-3.6 2.6-6 6-6 1 0 1.9.2 2.7.6"/><path d="M17.3 12.2l1.2 2.4 2.6.4-1.9 1.8.5 2.6-2.4-1.3-2.3 1.3.4-2.6-1.9-1.8 2.6-.4z"/>`,
    person: `<circle cx="12" cy="8" r="3.4"/><path d="M5 20c0-3.9 3.1-6.5 7-6.5s7 2.6 7 6.5"/>`,
    loop: `<path d="M19 12a7 7 0 1 1-2.2-5.1"/><path d="M19.2 3.8v3.9h-3.9"/><circle cx="12" cy="12" r="1.7" fill="currentColor" stroke="none"/>`,
    step: `<path d="M4 12h14"/><path d="M13.5 7l5 5-5 5"/>`,
    die: `<rect x="4.5" y="4.5" width="15" height="15" rx="3"/><g fill="currentColor" stroke="none"><circle cx="9" cy="9" r="1.2"/><circle cx="15" cy="9" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="9" cy="15" r="1.2"/><circle cx="15" cy="15" r="1.2"/></g>`,
    eye: `<path d="M2.5 12s3.5-6 9.5-6 9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="2.6"/>`,
    reviewed: `<path d="M7 3.5h7l4 4V20a.5.5 0 0 1-.5.5h-11A.5.5 0 0 1 6 20V4.5a1 1 0 0 1 1-1z"/><path d="M14 3.5v4h4"/><path d="M9 14.2l2.2 2.2 3.9-4.2"/>`,
    draft: `<path d="M7 3.5h7l4 4V20a.5.5 0 0 1-.5.5h-11A.5.5 0 0 1 6 20V4.5a1 1 0 0 1 1-1z" stroke-dasharray="2.4 2.2"/><path d="M9.5 12.5h5M9.5 15.5h3.5"/>`,
    briefcase: `<rect x="3.5" y="7.5" width="17" height="11.5" rx="2"/><path d="M9 7.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v1.5"/><path d="M3.5 12.5h17"/>`,
    group: `<circle cx="12" cy="8.2" r="2.6"/><path d="M7.2 19c0-2.9 2.1-4.8 4.8-4.8s4.8 1.9 4.8 4.8"/><circle cx="5.3" cy="10" r="1.9"/><path d="M2 17.8c0-2 1.2-3.5 3.1-3.8"/><circle cx="18.7" cy="10" r="1.9"/><path d="M22 17.8c0-2-1.2-3.5-3.1-3.8"/>`,
    chat: `<path d="M5 5.5h14a1 1 0 0 1 1 1v8.5a1 1 0 0 1-1 1h-7l-4 3.5V16H5a1 1 0 0 1-1-1V6.5a1 1 0 0 1 1-1z"/><path d="M8 9.5h8M8 12.5h5"/>`,
    tool: `<path d="M14.6 6.4a4 4 0 0 0-5.2 5.2L4 17l3 3 5.4-5.4a4 4 0 0 0 5.2-5.2l-2.5 2.5-2.4-.6-.6-2.4z"/>`,
    none: `<path d="M7 7l10 10M17 7L7 17"/>`,                             // no comparison: a box with a cross
  };
  const icon = (k) => `<span class="cmp-ico" aria-hidden="true"><svg viewBox="0 0 24 24">${ICON[k] || ""}</svg></span>`;
  // the comparison as one labelled row of choices right under the figure's paragraph (the user, 26 Nov 2026, in place of the grey box with
  // a menu): each choice carries a two-shade dot, and the row says which group is the dark shade once a comparison is on
  const splitBox = document.createElement("div"); splitBox.className = "cmp";
  const paintSplit = () => {
    const sp = state.split && SPLITS[state.split];
    splitBox.innerHTML = `<span class="ctllab">Compare two groups</span><div class="cmp-opts" role="radiogroup" aria-label="compare two groups">`
      + `<button type="button" class="cmp-opt none${sp ? "" : " on"}" data-split="" role="radio" aria-checked="${!sp}" aria-label="no comparison" title="no comparison">${icon("none")}</button>`
      + Object.entries(SPLITS).map(([f, x]) => `<button type="button" class="cmp-opt pair${state.split === f ? " on" : ""}" data-split="${esc(f)}" role="radio" aria-checked="${state.split === f}" aria-label="${esc(x.a[0])} against ${esc(x.b[0])}">`
        + `<span class="cmp-icons">${icon(x.a[2])}<span class="vs" aria-hidden="true">vs</span>${icon(x.b[2])}</span><span class="cmp-names"><span class="cmp-name">${esc(x.a[0])}</span><span class="cmp-name">${esc(x.b[0])}</span></span></button>`).join("")
      + `</div>`
      + (sp ? `<p class="cmp-key"><i class="sw dark"></i>${esc(sp.a[0])} in the dark shade, <i class="sw light"></i>${esc(sp.b[0])} in the light one; arms in neither group leave the figure.</p>`
        : `<p class="cmp-key muted">Split the figure by who did the work, what the AI did or how the study was run: each count is then drawn for both groups.</p>`);
    splitBox.querySelectorAll("button[data-split]").forEach((b) => b.addEventListener("click", () => { state.split = b.dataset.split; paintSplit(); redraw(); }));
  };
  paintSplit();
  const splitNow = () => {
    const f = state.split, sp = f && SPLITS[f];
    if (!sp) return null;
    return { field: f, label: sp.label, a: { label: sp.a[0], icon: ICON[sp.a[2]] }, b: { label: sp.b[0], icon: ICON[sp.b[2]] },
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

  function redraw() {
    const contrasts = model.rows.filter((d) => d.role !== "reference"), main = contrasts.filter((d) => d.role === "main");
    const lo = model.leftOut || {}, na = Object.keys((ctx.exclusions || {}).auto || {}).length, nd = Object.keys(model.dropped || {}).length - na, nt = Object.keys((ctx.exclusions || {}).same_trial || {}).length;
    $("#counts").textContent = `${model.papers.length} papers · ${new Set(contrasts.map((d) => `${d.rec.id}|${d.task}`)).size} tasks · ${contrasts.length} estimates, ${main.length} of them the papers' main specifications`
      + (lo.entries ? `. Left out: ${lo.entries} entries that are no work task (surveys and tests, the AI's own output, programme or market results) with their ${lo.estimates} estimates` : "")
      + (nd ? `${lo.entries ? ";" : ". Left out:"} ${nd} papers that are other reports of an included study or were excluded on review` : "")
      + (na ? `; ${na} papers in which every arm used AI, left out by the automatic filter pending review` : "")
      + (nt ? `; ${nt} reports of a trial already in the set count under that trial` : "") + (lo.entries || nd || na || nt ? "." : "");
    // the three bar charts and the tasks × AI-role chart left The corpus on 3 Dec 2026 (the user); its chart is drawn once, above
    const sp = splitNow();
    // the effects and who-benefits figures: AI against no AI only (the user, 25 Nov 2026); the other comparisons get their own figure
    // and only outcomes with a better direction: "messages read" going down is not the AI doing worse (30 Nov 2026)
    const core = { ...model, rows: model.rows.filter((d) => d.role === "reference" || (d.aiVsNoAi && !d.neutral)) };
    // each figure on its own: a figure whose place is missing (a cached older page) or that fails is skipped, the others still draw
    const fig = (sel, draw) => { const el = $(sel); if (!el) return; try { draw(el); } catch (e) { console.error(`${sel}:`, e); el.innerHTML = `<p class="muted small">This figure could not be drawn; reload the page.</p>`; } };
    fig("#fx-radial", (el) => {
      drawDirection(el, core, { tips: tipsFx, tables, labelOf, state, split: sp, redraw, full: model, onOutcome: (k) => { state.outcome = k; redraw(); } });
      // the section's own settings sit in the first figure's card, under its title and paragraph (the user, 25 Nov 2026): which
      // estimates above the outcome row, the comparison of two groups below the study rows; they still apply to every figure here
      const rows = [...el.querySelectorAll(".body > .ctlrow")];
      // under the paragraph: the comparison first, then the estimate, outcome and count rows (the user, 26 Nov 2026)
      if (rows.length) { rows[0].before(splitBox); }
      else { const h = el.querySelector(":scope > p.findings") || el.querySelector("h3"); if (h) h.after(splitBox); }
    });
    // the other comparisons' figure is off for now (the user, 25 Nov 2026); charts/other-comparisons.js keeps it
    // every setting acts on the figure it sits in only (the user, 25 Nov 2026): the percent strip, the over-time figure and who
    // benefits read the headline estimates and carry their own controls
    const own = { mode: "main", taskLabel: state.taskLabel };
    fig("#fx-pct", (el) => drawPercent(el, core, { tips: tipsFx, tables, colour, classLabel, state: own }));
    // the cumulative line figure of the effects over time left the page on 3 Dec 2026 (the user); charts/over-time.js keeps it
    fig("#fx-time-bars", (el) => drawOverTimeBars(el, core, { tips: tipsTime, tables, classLabel, labelOf, state: own }));
    fig("#sub", (el) => drawWhoBenefits(el, core, { tips: tipsSub, tables, colour, state: own, subgroups }));
    fig("#fx-expertise", (el) => drawExpertise(el, core, { tips: tipsEx, tables, subgroups, classLabel, labelOf }));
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
  // One paragraph on the whole page, above the first section (the user, 3 Dec 2026): what the page holds and what it shows in the
  // large, every number computed here from the release, so it follows each new one; no model writes it. Drawn once on the full set,
  // and again when the pooled estimates are in.
  const overview = () => {
    const el = $("#overview"); if (!el) return;
    const k = (x) => `<span class="keynum">${esc(String(x))}</span>`;
    const contrasts = model.rows.filter((d) => d.role !== "reference");
    const nS = new Set(contrasts.map((d) => d.study)).size, nT = new Set(contrasts.map((d) => `${d.rec.id}|${d.task}`)).size;
    const ys = model.papers.map((p) => +String(p.date || p.year || "").slice(0, 4)).filter(Boolean);
    const core = { ...model, rows: model.rows.filter((d) => d.role === "reference" || (d.aiVsNoAi && !d.neutral)) };
    const dir = (kind) => { const f = directionFigure(core, { outcome: kind, mode: "main", countBy: "studies", split: null }); return f.kind === kind && f.wholeTested.length ? { n: f.wholeTested.length, better: f.countWhole("improved"), worse: f.countWhole("worse") } : null; };
    const t = dir("productivity_time"), q = dir("productivity_quality");
    const reg = window.__sections || {}, pooled = (reg["effects.pooled"] || {}).data;
    // the most common task types, counted in studies as the chart at the top of The corpus counts them (ties by code, as there)
    const byTask = new Map();
    for (const p of model.papers) for (const t of p.tasks) { const c = code(t.get("task_label")); if (c && c !== "other") { if (!byTask.has(c)) byTask.set(c, new Set()); byTask.get(c).add(p.study); } }
    const top = [...byTask].sort((a, b) => b[1].size - a[1].size || a[0].localeCompare(b[0])).slice(0, 3).map(([c]) => labelOf(tables.entries, "task_label", c).toLowerCase());
    const pt = pooled && (pooled.kinds || []).find((x) => /^productivity_time/.test(x.key) && x.pooled);
    const list = (xs) => (xs.length > 1 ? `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}` : xs.join(""));
    el.innerHTML = `This page brings together experiments that compare people who work with generative AI to people who do the same work without it. It covers ${k(nS)} studies`
      + (ys.length ? ` published between ${Math.min(...ys)} and ${Math.max(...ys)}` : "") + `. Together they look at ${k(nT)} tasks.`
      + (top.length ? ` The most common types of task are ${list(top)}.` : "")
      + (t ? ` Time saved is tested in ${t.n} studies. People with AI are significantly faster in ${k(t.better)} of them and significantly slower in ${k(t.worse)}.` : "")
      + (q ? ` Quality of the work is tested in ${q.n} studies. It is significantly better with AI in ${k(q.better)} and worse in ${k(q.worse)}.` : "")
      + (pt ? ` Combining the ${pt.studies} studies whose results can be put on one scale, AI saves ${k(`${pt.pooled.pct}%`)} of time on average (95% interval ${pt.pooled.lo} to ${pt.pooled.hi}).` : "")
      + ` The sections below show how the evidence grew over time, the effects by outcome and type of task, who benefits most, and the role of expertise and task complexity. All numbers come from the current release. The <a href="methods.html">Methods page</a> explains how we found and processed the studies.`;
  };
  overview();
  // the pooled estimates and the section overviews are computed on the whole release by scripts, not in the page: under a
  // choice of papers they are not shown, rather than shown for papers the reader left out
  if (model.chosen) { const m = $("#fx-meta"); if (m) m.innerHTML = `<p class="muted small">The pooled estimates are computed on all papers of the release and cannot be redrawn for a choice of papers; they are not shown while one is on.</p>`; }
  else drawPooled($("#fx-meta"), ctx).then(overview, () => {});
  if (PF) {
    const fs = findStudies(ctx, classLabel);
    const nStudies = (ps) => new Set(ps.map((p) => p.study || p.title)).size;      // studies, not papers: two reports of one study count once
    PF.banner($("#pf-banner"), nStudies(model.papers), nStudies(fs.papers), "choose-papers");
    PF.mount($("#pf-chooser"), fs.papers, fs.facets, { note: "The pooled estimates and the short overviews at the top of each section are computed on the whole release and are left out while a choice is on." });
  }
  // task complexity: its own figures, every task of the complexity run, no page setting applies (the user, 27 Nov 2026)
  drawComplexity({ defs: $("#cx-defs"), quad: $("#cx-quad"), design: $("#cx-design") },
    { cx: ctx.complexity, model, subgroups: ctx.subgroups, labelOf, effModel: { ...model, rows: model.rows.filter((d) => d.role === "reference" || (d.aiVsNoAi && !d.neutral)) }, tables, taskTypes: ctx.taskTypes, tips: tipsCx, colour, labelName: (k) => (k === "__several__" ? "several task types" : labelOf(tables.entries, "task_label", k)) });
  tidyAbout();
  if (!model.chosen) drawSynthesis(ctx, { tips: { covered: tipsOv, effects: tipsFx, overtime: tipsTime, subgroups: tipsSub, complexity: tipsCx, expertise: tipsEx } }).catch((e) => console.warn("no section overviews:", e));
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” (sha256 ${esc((rel.content_sha || "").slice(0, 12))}) with D3 and the Metalens dev kit.`;
  window.__model = model;
  traceHint($("#covered") || $("main")); tapNearest($("main"));   // the hint just above The corpus, under the intro (the user, 3 Dec 2026)
}

// "Find studies" (js/paper-filter.js): tags, tick boxes and drop-downs over every paper of the release (ctx.full, not the chosen
// subset), each paper with the values of its estimates: the tasks, the AI's role, who did the work, their expertise, the outcomes
function findStudies(ctx, classLabel) {
  const { full, tables, labelOf } = ctx;
  const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);
  const byTitle = new Map();
  for (const d of full.rows) { if (d.role === "reference") continue; if (!byTitle.has(d.title)) byTitle.set(d.title, []); byTitle.get(d.title).push(d); }
  const vals = (rows, f) => [...new Set(rows.map((d) => FIELDS[f].of(d)).filter((v) => v !== "" && v != null))];
  const TYPE = { single_task: "Single task", bundle: "Bundle of tasks", general_work: "General work" };
  const papers = full.papers.filter((p) => p.rid).map((p) => {
    const rows = byTitle.get(p.title) || [], f = p.fields || {}, au = p.authors || [];
    const who = au.length ? `${String(au[0]).split(",")[0].trim()}${au.length > 1 ? " et al." : ""}` : "";
    const year = String(p.date || p.year || "").slice(0, 4);
    return {
      id: p.rid, title: p.title, study: p.study, meta: [who, year].filter(Boolean).join(", "),
      values: {
        agentic: [rows.some((d) => FIELDS.is_agentic.of(d) === "agentic")],
        experts: [rows.some((d) => FIELDS.sample_expertise.of(d) === "expert")],
        professionals: [rows.some((d) => /^professionals/.test(FIELDS.sample_population_type.of(d) || ""))],
        field: [fv(f.research_design) === "field_rct" || fv(f.research_design) === "natural_experiment"],
        prereg: [fv(f.preregistered) === "yes"],
        peer: [fv(f.peer_reviewed) === "yes"],
        task: vals(rows, "task_label"),
        task_type: [...new Set(rows.map((d) => d.entryType).filter((v) => TYPE[v]))],
        ai_role: vals(rows, "ai_role"),
        who: vals(rows, "sample_population_type"),
        expertise: vals(rows, "sample_expertise"),
        outcome: [...new Set(rows.map((d) => d.findingType).filter(Boolean))],
        design: [fv(f.research_design)].filter(Boolean),
        year: year ? [year] : [],
      },
    };
  });
  const list = (key, label, name) => {
    const codes = [...new Set(papers.flatMap((p) => p.values[key]))];
    return { key, label, kind: "list", options: codes.map((v) => ({ value: String(v), label: String(name(v) || v) })).sort((a, b) => a.label.localeCompare(b.label)) };
  };
  const nm = (f) => (v) => FIELDS[f].name(v, tables, labelOf);
  const facets = [
    { key: "agentic", label: "Agentic AI", kind: "tag", help: "At least one AI arm is an agent that acts on its own over several steps" },
    { key: "experts", label: "Experts in the sample", kind: "tag", help: "At least one arm is made of experts" },
    { key: "professionals", label: "Professionals at work", kind: "tag", help: "At least one arm is made of professionals" },
    { key: "field", label: "Field setting", kind: "tag", help: "A field experiment or a natural experiment" },
    { key: "prereg", label: "Preregistered", kind: "tag" },
    { key: "peer", label: "Peer reviewed", kind: "tag" },
    list("task", "Task", nm("task_label")),
    list("task_type", "Task type", (v) => TYPE[v]),
    list("ai_role", "AI role", nm("ai_role")),
    list("who", "Who did the task", nm("sample_population_type")),
    list("expertise", "Expertise", nm("sample_expertise")),
    list("outcome", "Outcome", classLabel),
    list("design", "Research design", nm("research_design")),
    list("year", "Year", (v) => v),
  ];
  return { papers, facets };
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}. The page needs an http server (python3 -m http.server) and data/config.json.</span>`; });
