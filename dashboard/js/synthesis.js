// synthesis.js — the model-written overview of each section of the analysis page. scripts/analysis/section_summary.py
// writes data/<release>/synthesis.json from the figures' own paragraphs and numbers (window.__sections, registered by
// findings() in charts/shared.js) and the study summaries, checks every number and citation in code, and keeps the previous
// release's text. Under each section's lead: the sentences with their citations as chips (a study opens its page, an
// estimate shows its row's tooltip, a figure scrolls to it), then a fold with the changes since the previous release,
// sentence by sentence, and that release's text. Without the file nothing is drawn (24 Nov 2026).
import { esc, day } from "../lib/metalens-dash.js";
import { describeEstimate } from "./charts/shared.js";

const d3 = window.d3;
const SECTION_EL = { covered: "#covered", effects: "#effects", subgroups: "#subgroups" };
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
    const body = rec.sentences.map((s) => `<span class="s">${esc(s.text)}</span>${(s.cites || []).map(chip).join("")}`).join(" ");
    const prev = rec.previous;
    const written = rec.written_at ? day(rec.written_at) : "";
    const status = rec.status === "fallback"
      ? "The model's draft failed the number or citation checks twice, so the figures' own paragraphs stand in."
      : `Written by ${esc(rec.model || "a model")}${written ? ` on ${esc(written)}` : ""} from the figures' paragraphs and numbers and ${rec.n_studies || 0} study summaries; every number and every citation checked in code against them.`;
    let changes = "";
    if (prev && prev.sentences && prev.sentences.length) {
      const cs = rec.changes || [], counts = {};
      for (const c of cs) counts[c.label] = (counts[c.label] || 0) + 1;
      const tally = Object.entries(CHANGE_WORD).filter(([k]) => counts[k]).map(([k, w]) => `${counts[k]} ${w}`).join(", ");
      const rows = cs.map((c) => `<tr><td><span class="chg chg-${esc(c.label)}">${esc(CHANGE_WORD[c.label] || c.label)}</span></td>`
        + `<td>${esc((rec.sentences[c.sentence - 1] || {}).text || "")}${c.current_numbers && c.current_numbers.length ? ` <span class="muted">(${esc(c.current_numbers.join(", "))})</span>` : ""}</td>`
        + `<td>${c.previous_sentence ? esc(prev.sentences[c.previous_sentence - 1] || "") : "<span class=\"muted\">—</span>"}${c.previous_numbers && c.previous_numbers.length ? ` <span class="muted">(${esc(c.previous_numbers.join(", "))})</span>` : ""}</td>`
        + `<td class="muted">${esc(c.note || "")}</td></tr>`).join("");
      const dropped = (rec.dropped || []).map((x) => `<li>${esc(prev.sentences[x.previous_sentence - 1] || "")} <span class="muted">— ${esc(x.why || "")}</span></li>`).join("");
      const diff = rec.input_diff || {};
      const added = (diff.studies_added || []).map((x) => x.study || x).join(", "), removed = (diff.studies_removed || []).map((x) => x.study || x).join(", ");
      changes = `<details class="more"><summary>Changes since the previous release (${esc(prev.date ? day(prev.date) : prev.release)})${tally ? `: ${esc(tally)}` : ""}</summary>`
        + `<div class="tablewrap"><table><thead><tr><th>Change</th><th>This release</th><th>Previous release</th><th>Note</th></tr></thead><tbody>${rows}</tbody></table></div>`
        + (dropped ? `<p><b>Sentences of the previous version with no successor</b></p><ul>${dropped}</ul>` : "")
        + `<p><b>What changed in the inputs.</b> ${added ? `Studies added to this section: ${esc(added)}. ` : "No study added. "}${removed ? `Removed: ${esc(removed)}. ` : "None removed. "}${(diff.figures_changed || []).length ? `Figure paragraphs that changed: ${esc((diff.figures_changed || []).map(figLabel).join(", "))}.` : "No figure paragraph changed."}</p>`
        + `<p><b>The previous text</b> (${esc(prev.release)}${prev.date ? `, ${esc(day(prev.date))}` : ""}): ${esc(prev.sentences.join(" "))}</p></details>`;
    } else {
      changes = `<p class="status">First version of this overview; the next release will show what changed, sentence by sentence.</p>`;
    }
    card.innerHTML = `<p class="kicker">Overview of this section · release ${esc(rec.release_label || ctx.cfg.release)}</p><p class="text">${body}</p><p class="status">${status}</p>${changes}`;
    lead.after(card);
    // the estimate chips carry the tooltip of their row; the figure chips scroll to the figure
    const nodes = [...card.querySelectorAll(".cite.est")];
    if (nodes.length && tips && tips[sec]) tips[sec].mark(d3.selectAll(nodes).data(nodes.map((n) => ests[+n.dataset.k])), (d) => describeEstimate(d, d.pct ? "pct" : (d.g ? "g" : null), tables));
    card.querySelectorAll(".cite.fig").forEach((b) => b.addEventListener("click", () => { const el = b.dataset.anchor && document.getElementById(b.dataset.anchor); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }));
  }
}
