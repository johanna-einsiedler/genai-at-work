// taxonomy.js — the taxonomies as a tree, in the last section of the Methods page (a page of their own until 2 Dec 2026):
// root → category → the terms as extracted. Pick the taxonomy
// with the buttons; click a category to fold or unfold its terms. Data: data/<release>/taxonomy.json.
const d3 = window.d3;
const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const LEAD = {
  outcomes: "Outcome names as the papers give them (the leaves), under the outcome category the extraction assigned (the branches). The number is how many studies name that outcome.",
  tasks: "Tasks as the papers describe them, under their task label; bundles, general work and the entries that are no task as their own groups. Hover a task for what people did, why it got its label and every passage it carries; click to pin.",
  subgroups: "Subgroup strings of the result rows, under the subgroup category the mapping pass assigned. The number is how many result rows carry the string.",
};

async function main() {
  const DATA = new URL("../data/", import.meta.url);
  const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
  const tree = await (await fetch(new URL(`${cfg.release}/taxonomy.json`, DATA), { cache: "no-cache" })).json();
  const state = { tax: "outcomes", open: new Set() };
  const ctl = $("#tax-controls");
  ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.tax = b.dataset.tax; state.open = new Set(); ctl.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); draw(); }));
  draw();
  // the three mappings as tables (a large static fragment, scripts/dashboard/taxonomy_page.py): fetched when the fold is first opened
  const fold = $("#tax-tables");
  if (fold) fold.addEventListener("toggle", async () => {
    if (!fold.open || fold.dataset.loaded) return;
    fold.dataset.loaded = "1";
    const body = fold.querySelector(".tax-tables-body");
    try { const r = await fetch(new URL("../taxonomy_tables.html", import.meta.url), { cache: "no-cache" }); if (!r.ok) throw new Error(r.status); body.innerHTML = await r.text(); }
    catch (e) { body.innerHTML = `<p class="meta">The tables could not be loaded.</p>`; delete fold.dataset.loaded; }
  });

  function draw() {
    $("#tax-lead").textContent = LEAD[state.tax];
    const root = $("#tree"); root.innerHTML = "";
    const data = tree[state.tax];
    // categories closed by default, except the first; a click toggles
    const vis = { name: data.name, children: data.children.map((c) => ({ ...c, children: state.open.has(c.name) ? c.children : null, _n: c.children.length })) };
    const h = d3.hierarchy(vis);
    const leaves = h.leaves().length, W = Math.min(1080, root.clientWidth - 48), rowH = 19;
    const H = Math.max(260, leaves * rowH + 40);
    const layout = d3.tree().size([H - 30, W - 420]);
    layout(h);
    root.style.position = "relative";
    const svg = d3.select(root).append("svg").attr("class", "fig").attr("viewBox", `0 0 ${W} ${H}`).attr("width", "100%").attr("role", "img").attr("aria-label", `${state.tax} taxonomy`);
    const x0 = h.children && h.children.length ? h.children[0].y : 0;                         // the root is not drawn: categories start at the left
    const g = svg.append("g").attr("transform", `translate(${16 - x0 + 160},15)`);
    g.selectAll("path.link").data(h.links().filter((l) => l.source.depth >= 1)).join("path").attr("class", "link")
      .attr("d", d3.linkHorizontal().x((d) => d.y).y((d) => d.x));
    const node = g.selectAll("g.node").data(h.descendants().filter((d) => d.depth >= 1)).join("g")
      .attr("class", (d) => `node${d.depth === 1 ? " cat" : ""}`).attr("transform", (d) => `translate(${d.y},${d.x})`);
    node.append("circle").attr("r", (d) => (d.depth === 0 ? 6 : d.depth === 1 ? 5 : 3.5))
      .attr("fill", (d) => (d.depth === 0 ? "var(--ink)" : d.depth === 1 ? (state.open.has(d.data.name) ? "var(--c1d)" : "var(--c1)") : "var(--c4)"));
    node.append("text").attr("dy", "0.32em").attr("x", (d) => (d.children || d.depth === 1 ? -10 : 9)).attr("text-anchor", (d) => (d.children || d.depth === 1 ? "end" : "start"))
      .text((d) => d.depth === 0 ? "" : d.depth === 1 ? `${d.data.name} (${d.data._n})` : `${d.data.name}${d.data.studies != null && state.tax !== "tasks" ? ` · ${d.data.studies}` : ""}`)
      .each(function (d) { if (d.depth === 2) { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > 330 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } } });
    // a leaf: hover shows the papers it was extracted from with the passage; a click pins the card with links to the paper pages
    const tip = d3.select(root).selectAll("div.leaf-tip").data([0]).join("div").attr("class", "leaf-tip").style("display", "none");
    let pinned = null;
    const show = (ev, d, pin) => {
      const refs = d.data.refs || [];
      tip.style("display", "block").html(`<div class="lt-name">${esc(d.data.name)}</div><div class="lt-detail">${esc(d.data.detail || "")}${d.data.parts ? ` · ${esc(d.data.parts)}` : ""}</div>`
        + (d.data.what ? `<div class="lt-detail"><b>What people did:</b> ${esc(d.data.what)}</div>` : "") + (d.data.why ? `<div class="lt-detail"><b>Why this label:</b> ${esc(d.data.why)}</div>` : "") + (refs.length ? "<ul>" + d3.groups(refs, (r) => `${r.rid || ""}|${r.study}`).map(([, rs]) => { const r0 = rs[0]; return `<li>${r0.rid ? `<a href="papers/${r0.rid}.html">${esc(r0.study)}</a>` : esc(r0.study)}` + rs.filter((r) => r.quote).map((r) => `<div class="lt-q">${r.for ? `<span class="lt-for">${esc(r.for)}</span> ` : ""}“${esc(r.quote)}”${r.page ? ` <span class="lt-p">p. ${r.page}</span>` : ""}</div>`).join("") + "</li>"; }).join("") + "</ul>" : "<div class='lt-detail'>no passage recorded</div>") + (pin ? "" : `<div class="lt-hint">click to pin, then open a paper</div>`));
      const bx = root.getBoundingClientRect(); const x = Math.min(ev.clientX - bx.left + 14, bx.width - 440), y = ev.clientY - bx.top + 12;
      tip.style("left", `${Math.max(8, x)}px`).style("top", `${y}px`);
    };
    node.filter((d) => d.depth === 2).style("cursor", "pointer")
      .on("mouseenter", (ev, d) => { if (!pinned) show(ev, d, false); })
      .on("mouseleave", () => { if (!pinned) tip.style("display", "none"); })
      .on("click", (ev, d) => { ev.stopPropagation(); if (pinned === d) { pinned = null; tip.style("display", "none"); } else { pinned = d; show(ev, d, true); } });
    svg.on("click", () => { pinned = null; tip.style("display", "none"); });
    node.filter((d) => d.depth === 1).on("click", (ev, d) => { if (state.open.has(d.data.name)) state.open.delete(d.data.name); else state.open.add(d.data.name); draw(); });
    const p = document.createElement("p"); p.className = "count"; p.textContent = `${data.children.length} categories, ${d3.sum(data.children, (c) => c.children.length)} terms. Click a category to unfold its terms.`;
    root.appendChild(p);
  }
}
main().catch((e) => { console.error(e); $("#tree").innerHTML = `<p class="err">Could not load the taxonomy: ${e.message}</p>`; });
