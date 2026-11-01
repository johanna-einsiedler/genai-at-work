// taxonomy.js — the taxonomies as a tree: root → category → the terms as extracted. Pick the taxonomy
// with the buttons; click a category to fold or unfold its terms. Data: data/<release>/taxonomy.json.
const d3 = window.d3;
const $ = (s) => document.querySelector(s);
const LEAD = {
  outcomes: "Outcome names as the papers give them (the leaves), under the outcome category the extraction assigned (the branches). The number is how many studies name that outcome.",
  tasks: "Tasks as the papers describe them, under the task label of the taxonomy. A label written “other: …” is a term the list does not carry.",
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
    const svg = d3.select(root).append("svg").attr("class", "fig").attr("viewBox", `0 0 ${W} ${H}`).attr("width", "100%").attr("role", "img").attr("aria-label", `${state.tax} taxonomy`);
    const g = svg.append("g").attr("transform", "translate(90,15)");
    g.selectAll("path.link").data(h.links()).join("path").attr("class", "link")
      .attr("d", d3.linkHorizontal().x((d) => d.y).y((d) => d.x));
    const node = g.selectAll("g.node").data(h.descendants()).join("g")
      .attr("class", (d) => `node${d.depth === 1 ? " cat" : ""}`).attr("transform", (d) => `translate(${d.y},${d.x})`);
    node.append("circle").attr("r", (d) => (d.depth === 0 ? 6 : d.depth === 1 ? 5 : 3.5))
      .attr("fill", (d) => (d.depth === 0 ? "var(--ink)" : d.depth === 1 ? (state.open.has(d.data.name) ? "var(--c1d)" : "var(--c1)") : "var(--c4)"));
    node.append("text").attr("dy", "0.32em").attr("x", (d) => (d.children || d.depth === 1 ? -10 : 9)).attr("text-anchor", (d) => (d.children || d.depth === 1 ? "end" : "start"))
      .text((d) => d.depth === 0 ? "" : d.depth === 1 ? `${d.data.name} (${d.data._n})` : `${d.data.name}${d.data.studies != null && state.tax !== "tasks" ? ` · ${d.data.studies}` : ""}`)
      .each(function (d) { if (d.depth === 2) { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > 330 && s.length > 8) { s = s.slice(0, -4); t.text(s + "…"); } } });
    node.filter((d) => d.depth === 2).append("title").text((d) => `${d.data.name}\n${d.data.detail || ""}`);
    node.filter((d) => d.depth === 1).on("click", (ev, d) => { if (state.open.has(d.data.name)) state.open.delete(d.data.name); else state.open.add(d.data.name); draw(); });
    const p = document.createElement("p"); p.className = "count"; p.textContent = `${data.children.length} categories, ${d3.sum(data.children, (c) => c.children.length)} terms. Click a category to unfold its terms.`;
    root.appendChild(p);
  }
}
main().catch((e) => { console.error(e); $("#tree").innerHTML = `<p class="err">Could not load the taxonomy: ${e.message}</p>`; });
