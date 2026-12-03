// study-results.js — on a study's page (papers/<rid>.html): the overview card at the top (#overview, the Database page's
// card without its title), and the study's tasks, arms and main estimates as reported from the release, with the quote
// tooltips, into the element #results (data-rid).
import { createTips, esc } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { studyHtml, fillTables, studyCard, studyFacets, taskColours } from "./study.js";

async function main() {
  const art = document.querySelector("#results");
  if (!art) return;
  const rid = art.dataset.rid;
  try {
    const ctx = await loadAll();
    const { cred, rel } = statusLine(ctx);
    const p = ctx.model.papers.find((x) => x.rid === rid);
    if (!p) { art.innerHTML = `<p class="mut">This study is not in release v${rel.number}.</p>`; return; }
    const top = document.querySelector("#overview");
    if (top) {
      // the card from the release; the page's own further facts (paper_pages.py, dl.db-more) go under the card's, above its foot
      const more = top.querySelector("dl.db-more"), colours = taskColours(ctx);
      top.innerHTML = studyCard(p, ctx, { facets: studyFacets(p, ctx), colour: (c) => colours.get(c), title: false });
      if (more && more.children.length) top.querySelector(".db-card-foot").before(more);
    }
    const tips = createTips({ release: ctx.release, panel: "#panel" });
    art.innerHTML = `<div class="line">Release v${rel.number} · <span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span></div>` + studyHtml(p, ctx, { tables: true, title: false, facts: false });
    fillTables(art, p, ctx, tips);
  } catch (e) {
    art.innerHTML = `<p class="mut">The release could not be loaded (${esc(String(e.message || e))}).</p>`;
  }
}
main();
