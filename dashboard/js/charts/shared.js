// shared.js — colours in fixed order, legends, formats and the describe() objects the tooltips show.
import { esc, fmt, svgIn, widthOf, hash01 } from "../../lib/metalens-dash.js";
import { labelFor } from "../derive.js";
import { median, tailRank, pctText } from "../calc/common.js";
export { esc, fmt, svgIn, widthOf, hash01, median, tailRank, pctText };

// six pastel slots in fixed order; a seventh category folds into "other" (grey). Identity never
// rests on colour alone: every mark has a legend entry, a tooltip and a table twin.
export const SLOTS = ["var(--c1)", "var(--c2)", "var(--c3)", "var(--c4)", "var(--c5)", "var(--c6)", "var(--c7)", "var(--c8)", "var(--c9)"];
export const OTHER = "var(--grey-deep)";

export function colourScale(values) {
  const count = new Map();
  for (const v of values) count.set(v, (count.get(v) || 0) + 1);
  const order = [...count.entries()].sort((a, b) => b[1] - a[1] || String(a[0]).localeCompare(String(b[0]))).map((x) => x[0]);
  const named = order.slice(0, SLOTS.length), map = new Map(named.map((k, i) => [k, SLOTS[i]]));
  return { of: (v) => map.get(v) || OTHER, keys: order.length > SLOTS.length ? [...named, "other"] : named, folded: order.slice(SLOTS.length) };
}


export const gText = (v) => (v == null ? "—" : `${v > 0 ? "+" : ""}${v.toFixed(2)}`);
export const ciText = (lo, hi, f) => (lo == null || hi == null ? "" : ` [${f(lo)}, ${f(hi)}]`);

export function legend(root, items) {
  const el = document.createElement("div"); el.className = "legend";
  el.innerHTML = items.map((it) => `<span><span class="sw${it.hollow ? " hollow" : ""}${it.round ? " round" : ""}" style="background:${it.colour || "transparent"}"></span>${esc(it.label)}</span>`).join("");
  root.appendChild(el);
  return el;
}

export function block(root, title, caption) {
  const h = document.createElement("h3"); h.textContent = title; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  if (caption) about(root, caption);
  return body;
}
// a figure's explanation, folded below the figure (the user, 25 Nov 2026); tidyAbout() keeps each fold the card's last element
export function about(root, text) {
  const d = document.createElement("details"); d.className = "about";
  d.innerHTML = `<summary>How to read this figure</summary><p>${esc(text)}</p>`;
  root.appendChild(d);
  howto(d);
  return d;
}
// the section's explanation at the top of the fold of the figure its template names (see tidyAbout)
function howto(d) {
  const card = d.parentElement;
  for (const t of document.querySelectorAll("template.howto")) {
    if (document.querySelector(t.dataset.card) !== card || d.querySelector(":scope > .howto-lead")) continue;
    const p = document.createElement("p"); p.className = "howto-lead"; p.innerHTML = t.innerHTML;
    d.querySelector("summary").after(p);
  }
}
export function tidyAbout(scope = document) {
  scope.querySelectorAll("details.about").forEach((d) => { const c = d.parentElement; if (c && c.lastElementChild !== d) c.appendChild(d); });
  // the list of studies a figure does not show stands right above the card's "How to read this figure"
  scope.querySelectorAll("details.notshown").forEach((d) => { const c = d.parentElement, a = c && c.querySelector(":scope > details.about"); if (a && a.previousElementSibling !== d) a.before(d); });
  // a section's explanation (<template class="howto" data-card="…">) opens the fold of the figure it names, where the section's
  // lead used to stand under the heading; the section overview took that place (the user, 26 Nov 2026). Put back after a redraw.
  scope.querySelectorAll("details.about").forEach(howto);
}

// The studies a figure does not show, each under the reason, folded below the figure like its explanation (the user, 3 Dec 2026).
// groups: [{ reason, studies: [name | { name, rid }] }]; a study with an id links to its page. An empty group is left out.
export function notShown(root, groups, total) {
  const old = root.querySelector(":scope > details.notshown"); if (old) old.remove();
  const gs = groups.map((g) => ({ ...g, studies: [...new Map((g.studies || []).map((x) => (typeof x === "string" ? { name: x } : x)).filter((x) => x.name).map((x) => [x.name, x])).values()].sort((a, b) => a.name.localeCompare(b.name)) })).filter((g) => g.studies.length);
  if (!gs.length) return null;
  const n = new Set(gs.flatMap((g) => g.studies.map((x) => x.name))).size;
  const d = document.createElement("details"); d.className = "notshown";
  d.innerHTML = `<summary>Studies not in this figure, and why (${n}${total ? ` of ${total}` : ""})</summary>`
    + gs.map((g) => `<p><b>${esc(g.reason)}</b> (${g.studies.length}): ${g.studies.map((x) => (x.rid ? `<a href="papers/${esc(x.rid)}.html">${esc(x.name)}</a>` : esc(x.name))).join("; ")}.</p>`).join("");
  root.appendChild(d);
  return d;
}

// what a figure shows, in one paragraph under its title, computed from the rows it draws, so it follows the filters
// and every new release (the user, 23 Nov 2026). root is the card that holds the figure's <h3>.
// reg = {key, data}: the paragraph and the numbers it was computed from are also registered under window.__sections, where
// scripts/analysis/section_summary.py reads them (it opens the page headless) to write each section's overview from the
// figures' own text and numbers (24 Nov 2026). data is plain JSON: counts, medians and compact rows with their ids.
export function findings(root, html, reg) {
  const old = root.querySelector(":scope > p.findings"); if (old) old.remove();
  const p = document.createElement("p"); p.className = "findings"; p.innerHTML = html;
  const h = root.querySelector(":scope > h3");
  // the paragraph sits under the section's heading, with the lead, one per figure, replaced when the figure redraws
  // (the user, 25 Nov 2026); a facet of a split keeps its paragraph in its own block
  // the paragraph sits under the figure's own title, above its explanation (the user, 25 Nov 2026); a section whose overview card
  // already says it shows none (it is registered for the overview all the same)
  const sec = root.closest ? root.closest("section") : null;
  if (!(sec && sec.dataset.findings === "none")) { if (h) h.after(p); else root.prepend(p); }
  if (reg && reg.key) { const t = document.createElement("p"); t.innerHTML = html; register(reg.key, t.textContent.replace(/\s+/g, " ").trim(), reg.data, root); }
  return p;
}
export function register(key, text, data, root) {
  const S = (window.__sections = window.__sections || {});
  const card = root && (root.id ? root : root.closest ? root.closest("[id]") : null);
  S[key] = { key, text, anchor: card ? card.id : null, data: data || null };
}
// the study id of a row (the sidecar's record id, from load.js), the id an overview cites for an estimate, one decimal
export const ridOf = (model) => { const m = new Map((model.papers || []).map((p) => [p.title, p.rid || null])); return (d) => m.get(d.title) || null; };
export const estId = (d, rid) => `${rid || "?"}:${d.row.get("estimate") ?? d.i}`;
export const round1 = (v) => (v == null || !Number.isFinite(v) ? null : Math.round(v * 10) / 10);
export const rowOut = (d, rid) => ({ id: estId(d, rid), rid, study: d.study, task: d.taskName || d.task, task_type: d.taskLabel || null, kind: d.findingType || null,
  measure: d.measure, unit: d.unit || null, subgroup: d.subgroup || null, horizon: d.horizon || null, role: d.role,
  pct: d.pct ? round1(d.pct.v) : null, lo: d.pct ? round1(d.pct.lo) : null, hi: d.pct ? round1(d.pct.hi) : null, p: d.p || null, how: d.pct ? d.pct.how : null });
// "a, b and c"; a label lower-cased for running text unless it starts with an acronym ("AI review")
// acronyms keep their capitals in labels made from codes: "online_rct" reads "Online RCT" (the user, 27 Nov 2026)
export const acronyms = (s) => String(s ?? "").replace(/\brcts?\b/gi, (m) => m.toUpperCase().replace(/S$/, "s")).replace(/\b(ai|llm|llms)\b/gi, (m) => m.toUpperCase().replace(/S$/, "s"));
export const lc = (s) => { s = String(s ?? ""); return /^[A-Z][a-z]/.test(s) ? s[0].toLowerCase() + s.slice(1) : s; };
export const andList = (xs) => (xs.length <= 1 ? xs.join("") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`);

// what a unit of several estimates (calc/common.js studyUnits) shows in a tooltip or a table row: its tasks, its measures and
// how many of its estimates point each way
export function unitLabels(u) {
  const items = u._items, n = u._n;
  return Object.assign(u, { taskName: items.length === 1 ? items[0].taskName : `${new Set(items.map((d) => d.taskName)).size} tasks`,
    measure: `${items.length} estimate${items.length === 1 ? "" : "s"}: ${summarizeList(items.map((d) => d.measure), 3)}`, howMeasured: summarizeList(items.map((d) => d.howMeasured), 3),
    horizon: "", p: "", effReported: `${n.improved} better · ${n.null} no difference · ${n.worse} worse · ${n.notest} no test` });
}

export function countLine(root, text) {
  const p = document.createElement("p"); p.className = "count"; p.textContent = text; root.appendChild(p); return p;
}

export function armLabel(a) {
  if (!a) return "?";
  const id = a.get("arm_id"), lab = a.get("arm_label");
  return lab ? `${id} · ${lab}` : String(id);
}

// the two groups an estimate compares, each with what it got and its size (the user, 27 Nov 2026): the first-named arm against the
// reference arm; a before-and-after comparison without a reference arm is the same people before they had the AI
const clip = (s, n) => { s = String(s || "").replace(/\s+/g, " ").trim(); return s.length > n ? s.slice(0, n - 1).replace(/\s+\S*$/, "") + "…" : s; };
function armText(a) {
  const id = a.get("arm_id"), lab = a.get("arm_label"), what = a.get("arm_description"), n = a.get("n_arm");
  const head = lab ? (/\([^)]*\)\s*$/.test(String(lab)) ? String(lab) : `${lab} (${id})`) : String(id || "");   // a label with its own code in brackets keeps it alone
  const body = what && (!lab || String(what).trim().toLowerCase() !== String(lab).trim().toLowerCase()) ? `: ${clip(what, 170)}` : "";
  return `${head}${body}${Number.isFinite(+n) && +n > 0 ? ` · n = ${n}` : ""}`;
}
export function compareArms(d) {
  if (!d.arm && !d.vs) return undefined;
  const out = [];
  if (d.arm) out.push({ side: "This group", text: armText(d.arm) });
  if (d.vs) out.push({ side: "Compared with", text: armText(d.vs) });
  else if (d.contrast === "pre_vs_post") out.push({ side: "Compared with", text: "the same people before they had the AI" });
  else out.push({ side: "Compared with", text: "a reference the paper does not name as an arm" });
  return out;
}

export function summarizeList(items, max = 6) {
  const uniq = [...new Set(items.filter(Boolean))];
  if (!uniq.length) return "";
  return uniq.length <= max ? uniq.join("; ") : `${uniq.slice(0, max).join("; ")} (+${uniq.length - max} more)`;
}

// what the tooltip says about an estimate (one row of the model) in a given panel
export function describeEstimate(d, panel, tables, opts = {}) {
  const r = d.row, x = panel ? d[panel] : null;
  const values = [];
  if (panel === "pct") values.push({ label: "vs reference", text: pctText(x.v) + ciText(x.lo, x.hi, pctText) });
  if (panel === "g") values.push({ label: "Hedges' g", text: gText(x.v) + ciText(x.lo, x.hi, gText) });
  if (d.effReported) values.push({ label: "as reported", text: `${d.effReported}${d.effUnits ? " " + d.effUnits : ""}` });
  else if (r.get("mean") != null) values.push({ label: "mean", text: `${fmt(r.get("mean"))}${d.unit ? " " + d.unit : ""}` });
  if (d.p) values.push({ label: "p", text: d.p });
  const cols = new Map();
  const add = (names, labels) => names.forEach((n) => { if (!cols.has(n)) cols.set(n, { column: n, label: labels[n] || n, value: r.get(n) }); });
  const L = { effect_value: "reported effect", ci_low: "CI low", ci_high: "CI high", mean: "mean", sd: "SD", n: "n", p_value: "p", effect_reported: "as printed" };
  if (x) { add(x.cols, L); add(x.refCols || [], L); }
  add(["effect_value", "mean", "n", "p_value"], L);
  const rows = [{ unit: "results", row: d.i }];
  if (d.ref) rows.push({ unit: "results", row: d.ref.i });
  const where = r.get("source") ? ` · ${r.get("source")}` : "";
  const noteParts = [];
  if (d.taskDesc) noteParts.push(`Task: ${d.taskDesc}`);
  if (d.taskSample) noteParts.push(`Sample: ${d.taskSample}`);
  if (d.howMeasured) noteParts.push(`How measured: ${d.howMeasured}`);
  if (opts.extraNote) noteParts.push(opts.extraNote);
  return {
    title: `${d.study}${d.report && d.report !== d.study ? ` (reported in ${d.report})` : ""} · ${d.taskName || d.task}`,
    subtitle: `${d.measure}${d.unit ? ` (${d.unit})` : ""}${d.subgroup ? ` · ${d.subgroup}` : ""}${d.horizon ? ` · ${d.horizon}` : ""}`,
    compare: compareArms(d),
    note: noteParts.length ? noteParts.join("\n") : undefined,
    detail: `${d.role} estimate${where}`,
    formula: x ? `${x.how}${x.flipped ? "; sign flipped so that positive = AI arm better (lower is better for this outcome)" : ""}` : undefined,
    values, rows, columns: [...cols.values()],
  };
}

// a describe() for a count of papers behind a mark: the first arms' quotes, the papers as a note
export function describeCount(title, label, n, papers, rows, columns) {
  return { title, values: [{ label, value: n }], rows, columns, note: papers.length ? `Studies: ${summarizeList(papers, 8)}` : undefined };
}

export const optionLabel = (table, column, value) => labelFor(table, column, value);
