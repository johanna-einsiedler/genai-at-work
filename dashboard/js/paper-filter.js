// paper-filter.js — "Choose papers": the reader ticks the papers they want and every section of the page then uses only
// those (the user, 3 Dec 2026). The choice lives in the page address (?papers=<id>,<id>…), so a filtered view can be shared
// and every figure is drawn from the same subset: each page applies it when it loads its data, before anything is drawn.
// A plain script (window.PaperFilter), used by analysis.html (T1) and labor_market.html (T3).
(() => {
  const PARAM = "papers";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // the ids in the address, or null when no choice is made
  function selected() {
    const v = new URLSearchParams(location.search).get(PARAM);
    if (!v) return null;
    const ids = v.split(",").map((s) => s.trim()).filter((s) => /^[\w.-]+$/.test(s));
    return ids.length ? new Set(ids) : null;
  }

  function go(ids) {
    const u = new URL(location.href);
    if (ids && ids.length) u.searchParams.set(PARAM, ids.join(","));
    else u.searchParams.delete(PARAM);
    u.hash = "";
    location.href = u.toString();
  }

  // the line at the top of the page while a choice is on: how many papers, and a way back to all of them
  function banner(el, nShown, nAll, anchor) {
    if (!el) return;
    const sel = selected();
    if (!sel) { el.hidden = true; el.innerHTML = ""; return; }
    el.hidden = false;
    el.innerHTML = `<span class="muted small">Showing only the ${nShown} of ${nAll} papers you chose; every section uses them.</span> `
      + `<a class="chip" href="#${esc(anchor)}">change the choice</a> <button type="button" class="chip clear">show all papers</button>`;
    el.querySelector("button.clear").addEventListener("click", () => go(null));
  }

  // the chooser: papers = [{ id, title, meta }] (all papers of the page, not only the chosen ones)
  function mount(el, papers, opts = {}) {
    if (!el) return;
    const sel = selected();
    const ticked = new Set(sel ? papers.filter((p) => sel.has(p.id)).map((p) => p.id) : []);
    // the chosen papers first (sorted once, so a row does not jump while the reader ticks), then the rest by title
    const sorted = [...papers].sort((a, b) => (ticked.has(b.id) - ticked.has(a.id)) || a.title.localeCompare(b.title));
    el.innerHTML = `
      <div class="pf-bar">
        <input type="search" class="pf-search" placeholder="Search titles and authors…" aria-label="search papers">
        <span class="muted small pf-count"></span>
      </div>
      <div class="controls">
        <button type="button" class="seg" data-act="all">Tick all shown</button>
        <button type="button" class="seg" data-act="none">Untick all</button>
        <button type="button" class="seg on" data-act="apply">Show only the ticked papers</button>
        ${sel ? `<button type="button" class="seg" data-act="reset">Show all papers</button>` : ""}
      </div>
      <ul class="pf-list"></ul>`;
    const list = el.querySelector(".pf-list"), search = el.querySelector(".pf-search"), count = el.querySelector(".pf-count");
    const match = (p, q) => !q || (p.title + " " + (p.meta || "")).toLowerCase().includes(q);
    const shown = () => sorted.filter((p) => match(p, search.value.trim().toLowerCase()));
    const paintCount = () => { count.textContent = `${ticked.size} of ${papers.length} ticked`; };
    const paint = () => {
      list.innerHTML = shown().map((p) => `<li><label><input type="checkbox" value="${esc(p.id)}"${ticked.has(p.id) ? " checked" : ""}>`
        + `<span><span class="pf-title">${esc(p.title)}</span>${p.meta ? ` <span class="muted small">${esc(p.meta)}</span>` : ""}</span></label></li>`).join("")
        || `<li class="muted small">No paper matches.</li>`;
      paintCount();
    };
    list.addEventListener("change", (e) => { const c = e.target; if (c.type !== "checkbox") return; if (c.checked) ticked.add(c.value); else ticked.delete(c.value); paintCount(); });
    search.addEventListener("input", paint);
    el.querySelector(".controls").addEventListener("click", (e) => {
      const act = e.target.dataset && e.target.dataset.act;
      if (act === "all") { shown().forEach((p) => ticked.add(p.id)); paint(); }
      else if (act === "none") { ticked.clear(); paint(); }
      else if (act === "apply") { if (!ticked.size) { count.textContent = "Tick at least one paper first."; return; } go(ticked.size === papers.length ? null : [...ticked]); }
      else if (act === "reset") go(null);
    });
    paint();
    if (opts.note) el.insertAdjacentHTML("beforeend", `<p class="muted small">${opts.note}</p>`);
  }

  window.PaperFilter = { selected, mount, banner, go };
})();
