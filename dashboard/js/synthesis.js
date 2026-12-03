// synthesis.js — the model-written overview of each section of the analysis page. scripts/analysis/section_summary.py
// writes data/<release>/synthesis.json from the figures' own paragraphs and numbers (window.__sections, registered by
// findings() in charts/shared.js) and the study summaries, checks every number and citation in code, and keeps the previous
// release's text. Under each section's lead: the sentences with their citations as chips (a study opens its page, an
// estimate shows its row's tooltip, a figure scrolls to it), then a fold with the changes since the previous release,
// sentence by sentence, and that release's text. Without the file nothing is drawn (24 Nov 2026).
import { esc, day } from "../lib/metalens-dash.js";
import { describeEstimate } from "./charts/shared.js";

const d3 = window.d3;
const SECTION_EL = { covered: "#covered", effects: "#effects", overtime: "#over-time", subgroups: "#subgroups", expertise: "#expertise", complexity: "#complexity" };
const RID = /^(?:[0-9a-f]{12}|nd[0-9a-f]{10})$/, EST = /^([0-9a-f]{12}|nd[0-9a-f]{10}):(.+)$/;      // a paper of the widened search has an id that starts with nd
const FIG_LABEL = {
  "covered.tasks_roles": "tasks × AI role", "covered.sample_population_type": "who did the tasks", "covered.sample_expertise": "expertise",
  "effects.percent": "percent strip", "effects.over_time": "size by year", "effects.over_time_counts": "count by year", "effects.pooled": "pooled estimates",
  "subgroups.skill": "skill & experience", "subgroups.occupation": "occupation / role", "subgroups.other": "other splits",
};
const figLabel = (k) => FIG_LABEL[k] || (k.startsWith("effects.direction.") ? `direction: ${k.slice(18).replace(/_/g, " ").replace("productivity ", "")}` : k);
const CHANGE_WORD = { unchanged: "unchanged", strengthened: "strengthened", weakened: "weakened", reversed: "reversed", new: "new" };

// The main numbers of a point, as places in its text [[start, end]]: what the statement says (a percent, a signed value, "12 of
// 23", a count), not what it rests on. Left plain: a count of studies or units given as support ("(29 studies)", "from 17
// studies", "in 26 units of 25 studies"), a year, a p-value, a digit inside a name. The texts are written anew with every
// release, so this reads the sentence; a number it misjudges is only shaded or not.
const SUPPORT_NEXT = /^\s+(?:studies|study|units?|comparisons?|papers?)\b/i, SUPPORT_PREV = /\b(?:of|from|in|across|with|among|over)\s+(?:the\s+|all\s+)?$/i;
export function mainNumbers(text) {
  const out = [], re = /(\d+(?:,\d{3})*\s+of\s+(?:the\s+)?\d+(?:,\d{3})*)|([+\-−]?\d+(?:,\d{3})*(?:\.\d+)?\s?%|[+−]\d+(?:,\d{3})*(?:\.\d+)?)|(\d+(?:,\d{3})*(?:\.\d+)?)/g;
  let m;
  while ((m = re.exec(text))) {
    let s = m.index; const e = s + m[0].length, before = text.slice(0, s), next = text.slice(e);
    if (/^-/.test(m[0]) && /[A-Za-z0-9]$/.test(before)) { s += 1; if (!/%$/.test(m[0])) continue; }      // a hyphen, not a minus
    if (/[A-Za-z0-9.\-‑]$/.test(text.slice(0, s)) && !/^[+−]/.test(m[0])) continue;                    // inside a name or a longer token
    if (m[3]) {
      if (/^(?:19|20)\d\d$/.test(m[3]) || /p\s*[<>=≤≥]\s*$/i.test(before) || /^\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)/.test(next)) continue;
      const open = before.lastIndexOf("("), shut = before.lastIndexOf(")");
      if (open > shut) { const end = text.indexOf(")", e), inside = text.slice(open + 1, end < 0 ? text.length : end).trim(); if (inside !== m[3]) continue; }   // "(29 studies)"; "(37)" stays
      else if (SUPPORT_NEXT.test(next) && SUPPORT_PREV.test(before)) continue;
    }
    out.push([s, e]);
  }
  return out;
}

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
    const host = document.querySelector(SECTION_EL[sec]); if (!host || !rec || !rec.sentences || host.dataset.synthesis === "none") continue;   // a section can do without it (The corpus, 3 Dec 2026)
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
    // a sentence as HTML: its main numbers on a shade (the user, 3 Dec 2026), and after each number the previous release's value
    const annotate = (text, c) => {
      const after = new Map();                                            // place in the text -> what follows it
      if (c && c.current_numbers && c.previous_numbers && c.previous_numbers.length) {
        let at = 0;
        c.current_numbers.forEach((cur, i) => {
          const j = text.indexOf(cur, at);
          if (j < 0 || i >= c.previous_numbers.length) return;
          at = j + cur.length; after.set(at, (after.get(at) || "") + was(cur, c.previous_numbers[i]));
        });
      }
      let out = "", at = 0;
      const upTo = (to) => {
        for (const p of [...after.keys()].filter((p) => p > at && p <= to).sort((x, y) => x - y)) { out += esc(text.slice(at, p)) + after.get(p); at = p; }
        out += esc(text.slice(at, to)); at = to;
      };
      for (const [s, e] of mainNumbers(text)) { upTo(s); out += `<span class="keynum">`; upTo(e); out += `</span>`; }
      upTo(text.length);
      return out + (c && c.label === "new" && !after.size ? ` <span class="was new">new</span>` : "");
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
