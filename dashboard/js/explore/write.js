// write.js — the answer card of the Exploratory tab: the sentences a writer returned, as checked by explore/check.js, with
// their evidence as chips (a study opens its page, an estimate shows its row's tooltip and pins its passage, as in
// js/synthesis.js), and every sentence the check did not confirm marked with the reason. The numbers in it are the figure's:
// the check has compared each one.
import { esc } from "../../lib/metalens-dash.js";
import { describeEstimate } from "../charts/shared.js";
import { FIGURE } from "./check.js";

const d3 = window.d3;
const RID = /^[0-9a-f]{12}$/;

// card: the element; checked: { sentences, tally } of check.js; ctx: { model, tables, tips, pages (ids with a study page), meta: { model, prompt } }
export function drawAnswer(card, checked, ctx) {
  const { model, tables, tips, pages, meta } = ctx;
  const ridOfTitle = new Map(model.papers.map((p) => [p.title, p.rid])), studyOf = new Map(model.papers.map((p) => [p.rid, p.study]));
  const byEst = new Map();
  for (const d of model.rows) if (d.role !== "reference") byEst.set(`${ridOfTitle.get(d.title)}:${d.row.get("estimate")}`, d);
  const ests = [];
  const chip = (id) => {
    if (id === FIGURE) return "";
    if (RID.test(id)) { const name = studyOf.get(id) || id; return pages.has(id) ? `<a class="cite" href="papers/${esc(id)}.html" title="${esc(name)}: the study's page">${esc(name)}</a>` : `<span class="cite">${esc(name)}</span>`; }
    const d = byEst.get(id);
    if (d) { ests.push(d); return `<span class="cite est" data-k="${ests.length - 1}" tabindex="0">${esc(d.study)} · ${esc(d.measure)}</span>`; }
    return "";
  };
  const body = checked.sentences.map((s) => `<span class="s${s.flags.length ? " unconfirmed" : ""}">${esc(s.text)}${s.cites.map(chip).join("")}`
    + (s.flags.length ? ` <span class="flag" role="note">Not confirmed: ${esc(s.flags.join("; "))}.</span>` : "") + `</span>`).join(" ");
  const t = checked.tally;
  const status = `Written by a language model (${esc(meta.model || "a model")}) from the figure's paragraph and numbers; the figure and the paragraph above it are computed by the page. `
    + `Checked by the page: ${t.numbers_ok} of ${t.numbers} numbers are the figure's` + (t.claims ? `, ${t.claims_ok} of ${t.claims} comparison${t.claims === 1 ? "" : "s"} hold on the table` : "")
    + (t.flagged ? `; <b>${t.flagged} of ${t.sentences} sentence${t.sentences === 1 ? "" : "s"} not confirmed</b>, marked above.` : `; all ${t.sentences} sentences confirmed.`);
  card.innerHTML = `<p class="kicker">The model's answer</p><p class="text">${body}</p><p class="status">${status}</p>`;
  card.hidden = false;
  const nodes = [...card.querySelectorAll(".cite.est")];
  if (nodes.length && tips) tips.mark(d3.selectAll(nodes).data(nodes.map((n) => ests[+n.dataset.k])), (d) => describeEstimate(d, d.pct ? "pct" : (d.g ? "g" : null), tables));
}
