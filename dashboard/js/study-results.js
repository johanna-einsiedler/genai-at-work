// study-results.js — on a study's page (papers/<rid>.html): the study's tasks, arms and main estimates
// as reported from the release, with the quote tooltips, into the element #results (data-rid).
import { createTips, esc } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { studyHtml, fillTables } from "./study.js";

async function main() {
  const art = document.querySelector("#results");
  if (!art) return;
  const rid = art.dataset.rid;
  try {
    const ctx = await loadAll();
    const { cred, rel } = statusLine(ctx);
    const p = ctx.model.papers.find((x) => x.rid === rid);
    if (!p) { art.innerHTML = `<p class="mut">This study is not in release v${rel.number}.</p>`; return; }
    const tips = createTips({ release: ctx.release, panel: "#panel" });
    art.innerHTML = `<div class="line">Release v${rel.number} · <span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span></div>` + studyHtml(p, ctx, { tables: true, title: false, facts: false });
    fillTables(art, p, ctx, tips);
  } catch (e) {
    art.innerHTML = `<p class="mut">The release could not be loaded (${esc(String(e.message || e))}).</p>`;
  }
}
main();
