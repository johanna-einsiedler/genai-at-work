// pilot.js — the static pilot figures (the user, 30 Nov 2026): images drawn once from the release by
// scripts/analysis/expertise_pilot.py, each with its title and the paragraph the script wrote from the same numbers
// (img/pilot.json). Nothing is computed here; a release the pictures were not drawn for shows a note instead.
import { esc } from "../../lib/metalens-dash.js";

export async function drawPilot(root, ctx) {
  let p = null;
  try { const r = await fetch(new URL("../../img/pilot.json", import.meta.url), { cache: "no-cache" }); if (r.ok) p = await r.json(); } catch (e) { /* none drawn yet */ }
  if (!p || !(p.figures || []).length) { const sec = root.closest("section"); if (sec) sec.hidden = true; return; }
  const stale = p.release && ctx && ctx.cfg && p.release !== ctx.cfg.release;
  root.innerHTML = (stale ? `<p class="caption">These pictures were drawn for release ${esc(p.release)}; run scripts/analysis/expertise_pilot.py to draw them again.</p>` : "")
    + p.figures.map((f) => `<div class="card pilot" id="pilot-${esc(f.id)}"><h3>${esc(f.title)}</h3><p class="findings">${esc(f.caption)}</p>`
      + `<img src="${esc(f.file)}" alt="${esc(f.alt || f.title)}" loading="lazy"></div>`).join("");
}
