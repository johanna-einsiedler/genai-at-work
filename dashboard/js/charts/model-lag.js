// model-lag.js — which AI models the studies used, and how long from a model's release to the paper (a trial, the user, 3 Dec 2026).
// First, every model at its release date with the number of studies that used it; then one line per study from the release of the
// newest model it names, through the end of its data collection, to its paper. The arms' `ai_model` column is free text, so it is
// matched to a model and its release date here; a name with no version ("ChatGPT", "Copilot") or several to choose from has no date.
import { svgIn, widthOf, describeCount } from "./shared.js";
import { code } from "../derive.js";

const d3 = window.d3;

// release dates: the developers' announcements; checked on 3 Dec 2026 where marked
const MODELS = [
  [/gpt-?5\.4.*mini/, "GPT-5.4 mini", "2026-03-17"],                 // checked
  [/gpt-?5\.4/, "GPT-5.4", "2026-03-05"],                            // checked
  [/gpt-?5\.2/, "GPT-5.2", "2025-12-11"],                            // checked
  [/gpt-?5\.1/, "GPT-5.1", "2025-11-12"],                            // checked
  [/gpt-?5\b|gpt-5-/, "GPT-5", "2025-08-07"],                        // gpt-5, -mini, -nano
  [/(gpt|chatgpt)[^0-9]*4\.5/, "GPT-4.5", "2025-02-27"],
  [/gpt-?4\.1/, "GPT-4.1", "2025-04-14"],
  [/4o[- ]?mini/, "GPT-4o mini", "2024-07-18"],
  [/4o/, "GPT-4o", "2024-05-13"],
  [/(gpt|chatgpt)[ -]*4(\.0)?(?![.\d])/, "GPT-4", "2023-03-14"],     // not "ChatGPT-4.2", which names no model
  [/(gpt|chatgpt)[^0-9,;]{0,12}3\.5/, "GPT-3.5", "2022-11-30"],       // ChatGPT's launch; "3.5" alone also stands in "Qwen 3.5" and "ErnieBot-3.5" (4 Dec 2026)
  [/gpt-?3\b|transformer 3/, "GPT-3", "2020-06-11"],
  [/gpt-?2\b/, "GPT-2", "2019-02-14"],
  [/deepseek-r1/, "DeepSeek-R1", "2025-01-20"],
  [/deepseek v3\.2/, "DeepSeek-V3.2", "2025-12-01"],                 // checked
  [/llama-?2/, "Llama 2", "2023-07-18"],
  [/llama-?3/, "Llama 3", "2024-04-18"],
  [/mixtral/, "Mixtral 8x7B", "2023-12-11"],
  [/claude sonnet 4\.6/, "Claude Sonnet 4.6", "2026-02-17"],         // checked
  [/gemini-3-flash/, "Gemini 3 Flash", "2025-12-17"],                // checked
  [/qwen3-4b-instruct-2507/, "Qwen3-4B-Instruct-2507", "2025-07-15"],  // the month in its name; the day is approximate
  [/qwen ?3\.5/, "Qwen3.5", "2026-02-24"],                           // checked (the 27B model)
];

// the end of a time axis: the 1 January after the latest date drawn, and not before the one after today
const axisEnd = (dates) => { const last = d3.max([...dates.filter((d) => d instanceof Date && !isNaN(d)), new Date()]); return new Date(last.getFullYear() + 1, 0, 1); };

// a name that leaves the model open is not matched: alternatives ("GPT-4, Claude, Gemini, or DeepSeek") or a model that changed
// during the study ("building on GPT-4 and eventually GPT-4o") (the user, 3 Dec 2026: drop every ambiguous case)
const AMBIGUOUS = /\bor\b|eventually|building on/;
// Of the rules that match, the newest model: a name that lists several models ("GPT-4o, o4-mini, DeepSeek-R1, Qwen3.5") stands for
// the newest of them, as the figures say, and a general rule that also matches a later version ("gpt-5" in "gpt-5.4 mini") gives way
// to it, since the later version is the newer release (4 Dec 2026; before, the first rule in the list won)
export const modelOf = (s) => {
  const x = String(s || "").toLowerCase(); if (AMBIGUOUS.test(x)) return null;
  let best = null;
  for (const [re, name, d] of MODELS) if (re.test(x)) { const date = new Date(d); if (!best || date > best.date) best = { name, date }; }
  return best;
};
// "2025-12-18" → that day; "2025-12" → mid-month, an open circle; a year alone is not precise enough and gives no date (the user,
// 3 Dec 2026). A date on 1 January counts as the year alone: it is often set when the source gives no more (a paper dated
// 2026-01-01 that uses a model of March 2026). end: the last day the date can mean
const when = (v) => {
  const s = String(v || "").replace(/^(\d{4})-01-01$/, "$1"); let m;
  if ((m = s.match(/^(\d{4})-(\d{2})-(\d{2})/))) { const d = new Date(+m[1], +m[2] - 1, +m[3]); return { date: d, end: d, approx: false }; }
  if ((m = s.match(/^(\d{4})-(\d{2})/))) return { date: new Date(+m[1], +m[2] - 1, 15), end: new Date(+m[1], +m[2], 0), approx: true };
  return null;
};
const months = (a, b) => (a - b) / (1000 * 60 * 60 * 24 * 30.44);
const fv = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);
const fmtD = d3.timeFormat("%b %Y");

// per study: its newest model, when its paper appeared and when its data collection ended. A study is kept only when every AI arm
// names a model that can be dated: one arm with "ChatGPT" or "Copilot" leaves its newest model open
export function studyModels(model) {
  const by = d3.group(model.papers, (p) => p.study), points = [], open = new Set(), noModel = new Set(), uses = new Map();
  for (const [study, ps] of by) {
    const arms = ps.flatMap((p) => p.arms).filter((a) => a.get("is_baseline") !== true && a.get("ai_model"));
    if (!arms.length) { noModel.add(study); continue; }
    const hits = arms.map((a) => ({ a, m: modelOf(a.get("ai_model")) }));
    // which models the evidence covers (alternative B): every arm that names a datable model, whatever the study's other arms say
    for (const h of hits) if (h.m) { if (!uses.has(h.m.name)) uses.set(h.m.name, { model: h.m, studies: new Map() }); const u = uses.get(h.m.name).studies; if (!u.has(study)) u.set(study, []); u.get(study).push(h.a); }
    if (hits.some((h) => !h.m)) { open.add(study); continue; }
    const newest = hits.reduce((b, x) => (x.m.date > b.m.date ? x : b));
    const pub = ps.map((p) => when(p.date || p.year)).filter(Boolean).sort((a, b) => a.date - b.date)[0] || null;
    // when the study ran: the end of its data collection (the newest model of a study that ran for years came at its end), else its start
    const endOf = (p) => { const f = p.fields || {}, y = fv(f.period_end_year), mo = fv(f.period_end_month); return y ? (mo ? `${y}-${String(mo).padStart(2, "0")}` : String(y)) : p.ran; };
    const ran = ps.map((p) => when(endOf(p))).filter(Boolean).sort((a, b) => b.date - a.date)[0] || null;
    // peer reviewed when any report of the study appeared in a journal or at a conference (the venue: scripts/dashboard/peer_reviewed.py)
    const prs = ps.map((p) => String(fv((p.fields || {}).peer_reviewed) || "").toLowerCase()), peer = prs.includes("yes") ? "yes" : prs.includes("no") ? "no" : "";
    points.push({ study, model: newest.m, names: [...new Set(hits.map((x) => x.m.name))], arms: hits.map((x) => x.a), pub, ran, peer });
  }
  return { points, open, noModel, uses, total: by.size };
}
// the studies with a date of the kind asked for; one whose date cannot be after its newest model is left out and named (the date or
// the model needs checking), one known to the month that can be after it is drawn no earlier than the model's release
function placed(points, key) {
  const dated = points.map((p) => ({ ...p, at: p[key] })).filter((p) => p.at), early = dated.filter((p) => p.at.end < p.model.date);
  const pts = dated.filter((p) => p.at.end >= p.model.date).map((p) => (p.at.date < p.model.date ? { ...p, at: { ...p.at, date: p.model.date } } : p));
  return { pts, early, undated: points.length - dated.length };
}
const evidence = (p) => p.arms.slice(0, 3).map((a) => ({ unit: "arms", row: a.i, study: p.study }));
const leftOut = (open, noModel, undated, early, what) =>
  `Not drawn: ${open.size} studies whose model cannot be pinned down (an arm names a model without a version, such as “ChatGPT” or “Copilot”, or several models to choose from)`
  + (noModel.size ? `, ${noModel.size} that name no model` : "")
  + (undated ? `, and ${undated} whose ${what} is known only to the year or not at all` : "") + `.`
  + (early.length ? ` Also left out: ${early.map((p) => p.study).join(", ")}, dated before the newest model ${early.length === 1 ? "it names" : "they name"} was released (the date or the model needs checking).` : "");
const toggle = (root, buttons, onPick) => {
  const c = document.createElement("div"); c.className = "controls";
  c.innerHTML = buttons.map(([k, label], i) => `<button class="seg${i ? "" : " on"}" data-k="${k}" aria-pressed="${!i}">${label}</button>`).join("");
  c.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { c.querySelectorAll("button").forEach((o) => { const on = o === b; o.classList.toggle("on", on); o.setAttribute("aria-pressed", String(on)); }); onPick(b.dataset.k); }));
  root.appendChild(c);
};

// ── one line per study, from the release of its model through the end of its data collection to its paper (the user, 3 Dec 2026)
export function drawModelLagRows(root, model, { tips }) {
  const { points, open, noModel, total } = studyModels(model);
  const all = placed(points, "pub");
  all.pts.sort((a, b) => a.model.date - b.model.date || a.at.date - b.at.date);
  const state = { peer: "all" };
  root.innerHTML = `<h3>From the model's release to the paper</h3>`;
  toggle(root, [["all", "All studies"], ["yes", "Peer reviewed"], ["no", "Not peer reviewed"]], (k) => { state.peer = k; draw(); });
  const leg = document.createElement("div"); leg.className = "legend";
  leg.innerHTML = `<span><i class="sw round hollow" style="border:1.5px solid var(--blue-text)"></i>model released</span><span><i class="sw" style="background:var(--grey-deep);transform:rotate(45deg) scale(.8)"></i>data collection ended</span><span><i class="sw round" style="background:var(--blue-text)"></i>paper appeared</span>`;
  root.appendChild(leg);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const note = document.createElement("p"); note.className = "findings"; root.appendChild(note);
  const first = d3.min(all.pts, (p) => p.model.date) || new Date(2022, 0, 1);   // the axis starts at the half-year before the first model drawn
  draw();

  function draw() {
    body.replaceChildren();
    const pts = all.pts.filter((p) => state.peer === "all" || p.peer === state.peer);
    const rowH = 15, m = { l: 190, r: 16, t: 8, b: 30 }, W = Math.min(980, widthOf(body)), H = m.t + Math.max(1, pts.length) * rowH + m.b;
    const x = d3.scaleTime().domain([new Date(first.getFullYear(), first.getMonth() < 6 ? 0 : 6, 1), axisEnd(all.pts.flatMap((p) => [p.at && (p.at.end || p.at.date), p.model && p.model.date]))]).range([m.l, W - m.r]);
    const y = (i) => m.t + i * rowH + rowH / 2;
    const svg = svgIn(body, W, H, "For each study, when its model was released, when its data collection ended and when its paper appeared");
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(d3.timeYear.every(1))).join("line").attr("x1", x).attr("x2", x).attr("y1", m.t).attr("y2", H - m.b);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.b})`).call(d3.axisBottom(x).ticks(d3.timeYear.every(1)).tickFormat(d3.timeFormat("%Y")));
    const row = svg.append("g").selectAll("g").data(pts).join("g").attr("transform", (p, i) => `translate(0,${y(i)})`);
    row.append("text").attr("class", "rowlabel").attr("x", m.l - 8).attr("y", 4).attr("text-anchor", "end").style("font-size", "11px").text((p) => p.study)
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > m.l - 14 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    row.append("line").attr("x1", (p) => x(p.model.date)).attr("x2", (p) => x(p.at.date)).style("stroke", "var(--blue-text)").style("stroke-width", 1.2);
    row.filter((p) => p.ran && p.ran.date >= p.model.date && p.ran.date <= p.at.date).append("rect").attr("x", (p) => x(p.ran.date) - 3.5).attr("y", -3.5).attr("width", 7).attr("height", 7)
      .attr("transform", (p) => `rotate(45 ${x(p.ran.date)} 0)`).style("fill", "var(--grey-deep)");
    row.append("circle").attr("cx", (p) => x(p.model.date)).attr("r", 3.6).style("fill", "var(--paper)").style("stroke", "var(--blue-text)").style("stroke-width", 1.4);
    const ends = row.append("circle").attr("class", "mark").attr("cx", (p) => x(p.at.date)).attr("r", 4).style("fill", (p) => (p.at.approx ? "var(--paper)" : "var(--blue-text)")).style("stroke", "var(--blue-text)");
    tips.mark(ends, (p) => {
      const d = describeCount(p.study, "months from the model's release to the paper", Math.round(months(p.at.date, p.model.date)), [p.study], evidence(p), [{ column: "ai_model", label: "AI model", value: null }]);
      d.note = `Model: ${p.names.join(", ")} (newest released ${fmtD(p.model.date)})` + (p.ran ? `\nData collection ended: ${fmtD(p.ran.date)}` : "") + `\nPaper appeared: ${fmtD(p.at.date)}`
        + `\n${p.peer === "yes" ? "Peer reviewed" : p.peer === "no" ? "Not peer reviewed" : "Peer review not recorded"}`;
      return d;
    });
    const withRan = pts.filter((p) => p.ran && p.ran.date >= p.model.date && p.ran.date <= p.at.date);
    const med = (a) => Math.round(d3.median(a));
    const which = state.peer === "yes" ? " peer-reviewed" : state.peer === "no" ? " not peer-reviewed" : "";
    note.innerHTML = `Drawn: ${pts.length}${which} of the ${total} studies, ordered by the release of the newest model they name.`
      + (pts.length ? ` From the model's release to the paper took a median of <b>${med(pts.map((p) => months(p.at.date, p.model.date)))} months</b>.` : "")
      + (withRan.length ? ` For the ${withRan.length} with the end of their data collection known to the month, <b>${med(withRan.map((p) => months(p.ran.date, p.model.date)))} months</b> passed from the model's release to the end of data collection, and <b>${med(withRan.map((p) => months(p.at.date, p.ran.date)))} months</b> from there to the paper.` : "")
      + ` ` + leftOut(open, noModel, all.undated, all.early, "publication date");
  }
}

// ── which models the evidence covers, each at its release date (the user, 3 Dec 2026) ────────────────────────────────────────
export function drawModelsCovered(root, model, { tips }) {
  const { uses, total } = studyModels(model);
  const ms = [...uses.values()].map((u) => ({ ...u, n: u.studies.size })).sort((a, b) => a.model.date - b.model.date);
  root.innerHTML = `<h3>Which models the evidence covers</h3>`;
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const W = Math.min(980, widthOf(body)), H = 300, m = { l: 40, r: 16, t: 18, b: 30 };
  const x = d3.scaleTime().domain([new Date(2019, 0, 1), axisEnd(ms.map((d) => d.model.date))]).range([m.l, W - m.r]);
  const y = d3.scaleLinear().domain([0, d3.max(ms, (d) => d.n) || 1]).nice().range([H - m.b, m.t]);
  const svg = svgIn(body, W, H, "Number of studies per AI model, at the model's release date");
  svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(5)).join("line").attr("x1", m.l).attr("x2", W - m.r).attr("y1", y).attr("y2", y);
  svg.append("g").attr("class", "axis").attr("transform", `translate(${m.l},0)`).call(d3.axisLeft(y).ticks(5).tickFormat(d3.format("d")));
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.b})`).call(d3.axisBottom(x).ticks(d3.timeYear.every(1)).tickFormat(d3.timeFormat("%Y")));
  const title = svg.append("text").attr("class", "axislabel").attr("x", m.l).attr("y", m.t - 6).text("studies using the model");
  // a lollipop per model: the stem at its release date, as tall as the number of studies that used it
  const g = svg.append("g").selectAll("g").data(ms).join("g");
  g.append("line").attr("x1", (d) => x(d.model.date)).attr("x2", (d) => x(d.model.date)).attr("y1", y(0)).attr("y2", (d) => y(d.n)).style("stroke", "var(--blue-text)").style("stroke-width", 1.5);
  const heads = g.append("circle").attr("class", "mark").attr("cx", (d) => x(d.model.date)).attr("cy", (d) => y(d.n)).attr("r", 5.5).style("fill", "var(--c1d)").style("stroke", "var(--blue-text)");
  // The labels (models with two or more studies). Models released within weeks of each other sit almost on top of one another, so a
  // label goes where it covers nothing: to the right of its head, else lifted above the head in steps of a line on a thin leader,
  // else the same to the left. They are placed from the latest model back, so a lifted label passes over the labels of the later
  // models (a staircase) and no leader runs through a label. When one fits nowhere (a narrow screen), the model with the fewest
  // studies near it gives up its label and the rest is laid out again: its point still names it on hover
  // (the user, 4 Dec 2026: no overlapping labels).
  const LINE = 13, LIFTS = 7, hit = (a, b) => a.x0 < b.x1 && b.x0 < a.x1 && a.y0 < b.y1 && b.y0 < a.y1;
  const fixed = ms.flatMap((d) => { const hx = x(d.model.date), hy = y(d.n);                           // every head, with some air above it, and every stem
    return [{ d, x0: hx - 5, x1: hx + 5, y0: hy - 11, y1: hy + 5 }, { d, x0: hx - 1, x1: hx + 1, y0: hy, y1: y(0) }]; });
  fixed.push({ x0: m.l, x1: m.l + (title.node().getComputedTextLength() || 130) + 4, y0: 0, y1: m.t - 2 });   // the axis title
  const labels = svg.append("g"), textOf = (d) => `${d.model.name} (${d.n})`;
  const widthOfText = new Map(ms.filter((d) => d.n >= 2).map((d) => { const t = labels.append("text").attr("class", "label").style("font-size", "11px").text(textOf(d));
    const w = t.node().getComputedTextLength() || textOf(d).length * 6.2; t.remove(); return [d, w]; }));
  const layout = (set) => {
    const taken = [], placed = [], failed = [];
    for (const d of [...set].sort((a, b) => b.model.date - a.model.date)) {
      const hx = x(d.model.date), hy = y(d.n), w = widthOfText.get(d);
      const at = (side, k) => {                                                                        // k = 0: beside the head; k >= 1: k lines above it
        const base = k ? hy - 8 - (k - 1) * LINE : hy + 4, x0 = side > 0 ? hx + (k ? 6 : 9) : hx - (k ? 6 : 9) - w;
        return { k, base, box: { x0, x1: x0 + w, y0: base - 9, y1: base + 3 }, lead: k > 1 ? { x0: hx - 1, x1: hx + 1, y0: base + 3, y1: hy - 5 } : null };
      };
      const others = [...fixed.filter((o) => o.d !== d), ...taken];
      // a label may cover no head, stem, label or leader; its own leader may cross no label or leader (it runs up its own stem's
      // line, where only a model released the same week has its head)
      const free = (c) => c.box.x0 >= m.l + 2 && c.box.x1 <= W - 2 && c.box.y0 >= 2 && !others.some((o) => hit(c.box, o)) && !(c.lead && taken.some((o) => hit(c.lead, o)));
      const lifts = d3.range(1, LIFTS + 1);
      const c = [at(1, 0), ...lifts.map((k) => at(1, k)), at(-1, 0), ...lifts.map((k) => at(-1, k))].find(free);
      if (!c) { failed.push(d); continue; }
      placed.push({ d, hx, hy, c }); taken.push(c.box); if (c.lead) taken.push(c.lead);
    }
    return { placed, failed };
  };
  let set = ms.filter((d) => d.n >= 2), res = layout(set);
  while (res.failed.length && set.length > 1) {
    const near = set.filter((d) => res.failed.some((f) => Math.abs(x(d.model.date) - x(f.model.date)) <= 110));
    const lift = (d) => { const pl = res.placed.find((q) => q.d === d); return pl ? pl.c.k : LIFTS + 1; };
    const out = near.sort((a, b) => a.n - b.n || lift(b) - lift(a) || b.model.date - a.model.date)[0];
    set = set.filter((d) => d !== out); res = layout(set);
  }
  const dropped = ms.filter((d) => d.n >= 2).length - res.placed.length;
  for (const { d, hx, hy, c } of res.placed) {
    labels.append("text").attr("class", "label").style("font-size", "11px").attr("x", c.box.x0).attr("y", c.base).text(textOf(d));
    if (c.lead) labels.append("line").attr("x1", hx).attr("x2", hx).attr("y1", hy - 6).attr("y2", c.base + 3).style("stroke", "var(--grey-deep)").style("stroke-width", 1);
  }
  tips.mark(heads, (d) => {
    const studies = [...d.studies.keys()].sort((a, b) => a.localeCompare(b));
    const rows = studies.flatMap((s) => d.studies.get(s).slice(0, 2).map((a) => ({ unit: "arms", row: a.i, study: s })));
    const out = describeCount(d.model.name, "studies", d.n, studies, rows, [{ column: "ai_model", label: "AI model", value: null }]);
    out.note = `Released ${fmtD(d.model.date)}\nStudies: ${studies.slice(0, 8).join("; ")}${studies.length > 8 ? ` and ${studies.length - 8} more` : ""}`;
    return out;
  });
  const users = new Set(ms.flatMap((d) => [...d.studies.keys()])), before = new Set(ms.filter((d) => d.model.date < new Date(2024, 0, 1)).flatMap((d) => [...d.studies.keys()]));
  const note = document.createElement("p"); note.className = "findings";
  note.innerHTML = `${users.size} of the ${total} studies name at least one model that can be dated; a study that used several models counts at each. `
    + `${before.size} of them used a model released before 2024. Arms that name a model without a version (“ChatGPT”, “Copilot”) or several models to choose from are not counted.`
    + (dropped ? ` At this width ${dropped} model name${dropped > 1 ? "s do" : " does"} not fit next to ${dropped > 1 ? "their points" : "its point"}; point at a dot for its model.` : "");
  root.appendChild(note);
}

// ── the number of studies by the developer of the AI tool (the user, 3 Dec 2026) ───────────────────────────────────────────────────
// a name without a version still names its developer ("ChatGPT" is OpenAI's), so this counts more studies than the charts of models.
// A name can name several ("GitHub Copilot, ChatGPT, and Gemini"); a study counts once for each developer whose tool it used.
// Copilot counts under Microsoft, which makes the product, although it runs on OpenAI's models; GitHub belongs to Microsoft.
const DEVELOPERS = [
  ["OpenAI", /chatgpt|\bgpt|openai|pre-trained transformer/],
  ["Microsoft", /copilot|co-pilot/],
  ["Google", /gemini|\bbert\b/],
  ["Anthropic", /claude/],
  ["DeepSeek", /deepseek/],
  ["Meta", /llama/],
  ["Mistral AI", /mixtral|mistral/],
  ["Alibaba", /qwen/],
  ["Ant Group", /codefuse/],
  ["Anysphere (Cursor)", /cursor/],
  ["Perplexity", /perplexity/],
  ["Abridge", /abridge/],
  ["Nabla", /nabla/],
  ["Epic Systems", /epic's/],
  ["Weibo", /weibo/],
];
const UNNAMED = "In-house or not named";
export const developersOf = (s) => { const x = String(s || "").toLowerCase(), out = DEVELOPERS.filter(([, re]) => re.test(x)).map(([d]) => d); return out.length ? out : [UNNAMED]; };

export function drawDevelopers(root, model, { tips }) {
  const by = new Map(), studies = new Set();
  for (const p of model.papers) for (const a of p.arms) {
    if (a.get("is_baseline") === true) continue;
    if (!String(a.get("ai_model") || "").trim() && ["", "none"].includes(String(code(a.get("ai_role")) || "").toLowerCase())) continue;   // a comparison arm without AI (no model, no AI role) is no AI arm (4 Dec 2026)
    studies.add(p.study);
    for (const d of developersOf(a.get("ai_model"))) {
      if (!by.has(d)) by.set(d, new Map()); const m = by.get(d);
      if (!m.has(p.study)) m.set(p.study, []); m.get(p.study).push(a);
    }
  }
  const named = [...by].filter(([d]) => d !== UNNAMED).sort((a, b) => b[1].size - a[1].size || a[0].localeCompare(b[0]));
  const rows = [...named, ...(by.has(UNNAMED) ? [[UNNAMED, by.get(UNNAMED)]] : [])];
  root.innerHTML = `<h3>Whose AI the studies used</h3>`;
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const W = Math.min(980, widthOf(body)), left = Math.min(200, Math.max(140, W * .26)), right = 42, top = 8, rowH = 27, bottom = 30, H = top + rows.length * rowH + bottom;
  const svg = svgIn(body, W, H, "Number of studies by the developer of the AI tool");
  const x = d3.scaleLinear().domain([0, d3.max(rows, ([, m]) => m.size) || 1]).nice().range([left, W - right]);
  const y = d3.scaleBand().domain(rows.map(([d]) => d)).range([top, H - bottom]).padding(.25);
  svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(5)).join("line").attr("x1", x).attr("x2", x).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format("d")));
  svg.append("g").selectAll("text").data(rows).join("text").attr("class", "rowlabel").attr("x", 4).attr("y", ([d]) => y(d) + y.bandwidth() / 2 + 4).text(([d]) => d);
  const bars = svg.append("g").selectAll("rect").data(rows).join("rect").attr("class", "mark")
    .attr("x", x(0)).attr("y", ([d]) => y(d)).attr("width", ([, m]) => x(m.size) - x(0)).attr("height", y.bandwidth())
    .attr("fill", ([d]) => (d === UNNAMED ? "var(--grey)" : "var(--c1)")).style("stroke", "none");
  svg.append("g").selectAll("text").data(rows).join("text").attr("class", "label").attr("x", ([, m]) => x(m.size) + 6).attr("y", ([d]) => y(d) + y.bandwidth() / 2 + 4).text(([, m]) => m.size);
  tips.mark(bars, ([d, m]) => {
    const ss = [...m.keys()].sort((a, b) => a.localeCompare(b));
    const ev = ss.flatMap((s) => m.get(s).slice(0, 2).map((a) => ({ unit: "arms", row: a.i, study: s })));
    const out = describeCount(d, "studies", m.size, ss, ev, [{ column: "ai_model", label: "AI model", value: null }]);
    const tools = [...new Set([...m.values()].flat().map((a) => a.get("ai_model") || "not stated"))];
    out.note = `Tools named: ${tools.slice(0, 8).join("; ")}${tools.length > 8 ? ` and ${tools.length - 8} more` : ""}\nStudies: ${ss.slice(0, 8).join("; ")}${ss.length > 8 ? ` and ${ss.length - 8} more` : ""}`;
    return out;
  });
  const several = [...studies].filter((s) => named.filter(([, m]) => m.has(s)).length > 1).length;
  const note = document.createElement("p"); note.className = "findings";
  note.innerHTML = `${studies.size} studies with an AI arm. A study counts once for each developer whose tool it used, so the bars add up to more than that`
    + (several ? `; ${several} studies used tools of more than one developer` : "") + `. Copilot counts under Microsoft, which makes it, although it runs on OpenAI's models. `
    + `${UNNAMED}: a firm's own system, a tool the paper does not name, or no tool named at all.`;
  root.appendChild(note);
}
