// synthesis.js — the model-written overview of each section of the analysis page. scripts/analysis/section_summary.py
// writes data/<release>/synthesis.json from the figures' own paragraphs and numbers (window.__sections, registered by
// findings() in charts/shared.js) and the study summaries, checks every number and citation in code, and keeps the previous
// release's text. Under each section's lead: the sentences with their citations as chips (a study opens its page, an
// estimate shows its row's tooltip, a figure scrolls to it), then a fold with the changes since the previous release,
// sentence by sentence, and that release's text. Without the file nothing is drawn (24 Nov 2026).
import { esc, day } from "../lib/metalens-dash.js";
import { describeEstimate } from "./charts/shared.js";

const d3 = window.d3;
const SECTION_EL = { covered: "#covered", effects: "#effects", overtime: "#over-time", subgroups: "#subgroups", complexity: "#complexity", expertise: "#expertise" };
const RID = /^[0-9a-f]{12}$/, EST = /^([0-9a-f]{12}):(.+)$/;
const FIG_LABEL = {
  "covered.tasks_roles": "tasks × AI role", "covered.sample_population_type": "who did the tasks", "covered.sample_expertise": "expertise",
  "effects.percent": "percent strip", "effects.over_time": "over time", "effects.pooled": "pooled estimates",
  "subgroups.skill": "skill & experience", "subgroups.occupation": "occupation / role", "subgroups.other": "other splits",
};
const figLabel = (k) => FIG_LABEL[k] || (k.startsWith("effects.direction.") ? `direction: ${k.slice(18).replace(/_/g, " ").replace("productivity ", "")}` : k);
const CHANGE_WORD = { unchanged: "unchanged", strengthened: "strengthened", weakened: "weakened", reversed: "reversed", new: "new" };

export async function drawSynthesis(ctx, { tips }) {
  const DATA = new URL("../data/", import.meta.url);
  let syn = null, pages = [];
  const r = await fetch(new URL(`${ctx.cfg.release}/synthesis.json`, DATA), { cache: "no-cache" });
  if (!r.ok) return;
  syn = await r.json();
  if (!syn || !syn.sections) return;
  try { const pr = await fetch(new URL("../papers/pages.json", import.meta.url), { cache: "no-cache" }); if (pr.ok) pages = await pr.json(); } catch (e) { /* no study pages */ }
  const hasPage = new Set(Array.isArray(pages) ? pages : Object.keys(pages));
  const { model, tables } = ctx;
  const ridOfTitle = new Map(model.papers.map((p) => [p.title, p.rid])), studyOf = new Map(model.papers.map((p) => [p.rid, p.study]));
  const byEst = new Map();
  for (const d of model.rows) if (d.role !== "reference") byEst.set(`${ridOfTitle.get(d.title)}:${d.row.get("estimate")}`, d);

  for (const [sec, rec] of Object.entries(syn.sections)) {
    const host = document.querySelector(SECTION_EL[sec]); if (!host || !rec || !rec.sentences) continue;
    const lead = host.querySelector(".wrap > .lead") || host.querySelector("h2");
    const card = document.createElement("div"); card.className = "synth"; card.id = `synth-${sec}`;
    const figs = rec.figures || {};
    const ests = [];
    const chip = (id) => {
      if (RID.test(id)) {
        const name = studyOf.get(id) || id;
        return hasPage.has(id) ? `<a class="cite" href="papers/${esc(id)}.html" title="${esc(name)}: the study's page">${esc(name)}</a>` : `<span class="cite" title="${esc(name)}">${esc(name)}</span>`;
      }
      const m = EST.exec(id);
      if (m) {
        const d = byEst.get(id);
        if (d) { ests.push(d); return `<span class="cite est" data-k="${ests.length - 1}" tabindex="0">${esc(d.study)} · ${esc(d.measure)}</span>`; }
        return `<span class="cite" title="${esc(id)}">${esc(studyOf.get(m[1]) || m[1])} · ${esc(m[2])}</span>`;
      }
      const f = figs[id];
      return `<button type="button" class="cite fig" data-anchor="${esc((f && f.anchor) || "")}" title="${esc((f && f.text) || id)}">${esc(figLabel(id))}</button>`;
    };
    // the numbers of each sentence, with the previous release's value beside each one, shown on demand (the user, 25 Nov 2026):
    // grey when unchanged, blue when higher now, pink when lower; the values come from the overview's change list, number by number
    const prev = rec.previous;
    const chg = new Map((rec.changes || []).map((c) => [c.sentence, c]));
    const toNum = (x) => { const m = /[-−]?\d+(?:[.,]\d+)?/.exec(String(x)); return m ? parseFloat(m[0].replace("−", "-").replace(",", "")) : null; };
    const was = (cur, old) => {
      const a = toNum(cur), b = toNum(old);
      const cls = cur === old || (a != null && a === b) ? "same" : a != null && b != null ? (a > b ? "up" : "down") : "chg";
      return `<span class="was ${cls}" title="in the previous release">${esc(old)}</span>`;
    };
    const annotate = (text, c) => {
      if (!c || !c.current_numbers || !c.previous_numbers || !c.previous_numbers.length) return esc(text) + (c && c.label === "new" ? ` <span class="was new">new</span>` : "");
      let out = "", at = 0;
      c.current_numbers.forEach((cur, i) => {
        const j = text.indexOf(cur, at);
        if (j < 0 || i >= c.previous_numbers.length) return;
        out += esc(text.slice(at, j + cur.length)) + was(cur, c.previous_numbers[i]); at = j + cur.length;
      });
      return out + esc(text.slice(at));
    };
    // the citation chips are not drawn under the text (the user, 25 Nov 2026): the sentences stand alone
    // three points a section, as a list (the user, 3 Dec 2026); an overview written as a paragraph before that still reads as one
    const points = rec.sentences.length <= 3;
    const body = points ? rec.sentences.map((s, i) => `<li class="s">${annotate(s.text, chg.get(i + 1))}</li>`).join("")
      : rec.sentences.map((s, i) => `<span class="s">${annotate(s.text, chg.get(i + 1))}</span>`).join(" ");
    const written = rec.written_at ? day(rec.written_at) : "";
    const status = rec.status === "fallback"
      ? "The model's draft failed the number or citation checks twice, so the figures' own paragraphs stand in."
      : `Written by ${esc(rec.model || "a model")}${written ? ` on ${esc(written)}` : ""} from the figures' paragraphs and numbers and ${rec.n_studies || 0} study summaries.`;
    let changes = "";
    if (prev && prev.sentences && prev.sentences.length) {
      const days = prev.date && (rec.date || syn.date) ? Math.round((new Date(rec.date || syn.date) - new Date(prev.date)) / 864e5) : null;
      const dropped = (rec.dropped || []).map((x) => `<li>${esc(prev.sentences[x.previous_sentence - 1] || "")}</li>`).join("");
      changes = `<p class="diffbar"><button type="button" class="seg diffbtn" aria-pressed="false">Show the difference to the last release</button> `
        + `<span class="muted small">${esc(prev.date ? day(prev.date) : prev.release)}${days != null ? `, ${days} day${days === 1 ? "" : "s"} before this one` : ""}</span></p>`
        + `<p class="muted small difflegend">Beside each number its value in the previous release: <span class="was same">grey</span> unchanged, <span class="was up">blue</span> higher now, <span class="was down">pink</span> lower now.</p>`
        + (dropped ? `<div class="muted small difflegend"><b>No longer stated:</b><ul>${dropped}</ul></div>` : "");
    } else {
      changes = `<p class="status">First version of this overview; the next release can show what changed.</p>`;
    }
    card.innerHTML = `<p class="kicker">${points ? "Three points on this section" : "Overview of this section"} · release ${esc(rec.release_label || ctx.cfg.release)}</p>`
      + (points ? `<ul class="text points">${body}</ul>` : `<p class="text">${body}</p>`) + `<p class="status">${status}</p>${changes}`;
    lead.after(card);
    const btn = card.querySelector(".diffbtn");
    if (btn) btn.addEventListener("click", () => { const on = card.classList.toggle("diff-on"); btn.setAttribute("aria-pressed", String(on)); btn.textContent = on ? "Hide the difference to the last release" : "Show the difference to the last release"; });
    // the estimate chips carry the tooltip of their row; the figure chips scroll to the figure
    const nodes = [...card.querySelectorAll(".cite.est")];
    if (nodes.length && tips && tips[sec]) tips[sec].mark(d3.selectAll(nodes).data(nodes.map((n) => ests[+n.dataset.k])), (d) => describeEstimate(d, d.pct ? "pct" : (d.g ? "g" : null), tables));
    card.querySelectorAll(".cite.fig").forEach((b) => b.addEventListener("click", () => { const el = b.dataset.anchor && document.getElementById(b.dataset.anchor); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }));
  }
}
