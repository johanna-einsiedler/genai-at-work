// paper-filter.js — "Find studies": the reader picks tags, ticks boxes and chooses from drop-downs, sees the studies that match,
// and can then show only those on the page (the user, 3 Dec 2026). Within one filter the choices are alternatives (any of them);
// across filters every one must hold. A filter with more than ten options is a drop-down, a shorter one a row of tick boxes.
// The resulting papers live in the page address (?papers=<id>,…, plus ?pf=<the filters> to restore the form), so a filtered view
// can be shared; each page applies the choice when it loads its data, before anything is drawn.
// A plain script (window.PaperFilter), used by analysis.html (T1) and labor_market.html (T3).
(() => {
  const PARAM = "papers", FORM = "pf", MAX_BOXES = 10;
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // the ids in the address, or null when no choice is made
  function selected() {
    const v = new URLSearchParams(location.search).get(PARAM);
    if (!v) return null;
    const ids = v.split(",").map((s) => s.trim()).filter((s) => /^[\w.-]+$/.test(s));
    return ids.length ? new Set(ids) : null;
  }
  // the filters in the address: "key:v1|v2;key2:v3" → { key: Set }
  function formState() {
    const v = new URLSearchParams(location.search).get(FORM), out = {};
    if (!v) return out;
    for (const part of v.split(";")) {
      const i = part.indexOf(":");
      if (i > 0) out[part.slice(0, i)] = new Set(part.slice(i + 1).split("|").filter(Boolean));
    }
    return out;
  }
  function go(ids, form) {
    const u = new URL(location.href);
    u.searchParams.delete(PARAM); u.searchParams.delete(FORM);
    if (ids && ids.length) {
      u.searchParams.set(PARAM, ids.join(","));
      const f = Object.entries(form || {}).filter(([, s]) => s.size).map(([k, s]) => `${k}:${[...s].join("|")}`).join(";");
      if (f) u.searchParams.set(FORM, f);
    }
    u.hash = "";
    location.href = u.toString();
  }

  // the line at the top of the page while a choice is on
  function banner(el, nShown, nAll, anchor) {
    if (!el) return;
    if (!selected()) { el.hidden = true; el.innerHTML = ""; return; }
    el.hidden = false;
    el.innerHTML = `<span class="muted small">Showing only the ${nShown} of ${nAll} studies you chose; every section uses them.</span> `
      + `<a class="chip" href="#${esc(anchor)}">change the choice</a> <button type="button" class="chip clear">show all studies</button>`;
    el.querySelector("button.clear").addEventListener("click", () => go(null));
  }

  // papers: [{ id, title, study?, meta, values: { facetKey: [codes] } }]; the count says studies: papers with one `study` count once
  // facets: [{ key, label, kind: "tag" | "list", options: [{ value, label }] (lists; omitted = taken from the papers), help? }]
  //   a "tag" facet is one switch (a paper has it when values[key] includes true); a "list" facet is tick boxes or a drop-down
  function mount(el, papers, facets, opts = {}) {
    if (!el) return;
    const chosen = selected(), form = formState();
    const state = {};                                   // facet key → Set of chosen codes ("1" for a tag)
    for (const f of facets) state[f.key] = new Set(form[f.key] || []);
    const unticked = new Set();                         // papers the reader unticked by hand in the list of matches

    const vals = (p, f) => (p.values && p.values[f.key]) || [];
    const passes = (p, except) => facets.every((f) => {
      if (f.key === except) return true;
      const s = state[f.key];
      if (!s.size) return true;
      if (f.kind === "tag") return vals(p, f).includes(true);
      return vals(p, f).some((v) => s.has(String(v)));
    });
    const optionsOf = (f) => {
      if (f.options) return f.options;
      const seen = new Map();
      papers.forEach((p) => vals(p, f).forEach((v) => { if (v !== "" && v != null && !seen.has(String(v))) seen.set(String(v), String(v)); }));
      return [...seen.keys()].sort().map((v) => ({ value: v, label: v }));
    };
    // counts beside each option: the studies that would match if it were ticked, under the other filters
    const countFor = (f, v) => papers.filter((p) => passes(p, f.key) && (f.kind === "tag" ? vals(p, f).includes(true) : vals(p, f).some((x) => String(x) === v))).length;

    // a page opened with a choice: the matching papers the address leaves out count as unticked by hand
    if (chosen) papers.forEach((p) => { if (!chosen.has(p.id) && passes(p)) unticked.add(p.id); });

    const tags = facets.filter((f) => f.kind === "tag"), lists = facets.filter((f) => f.kind !== "tag");
    el.innerHTML = `
      ${tags.length ? `<div class="pf-group"><div class="pf-label">Tags</div><div class="controls pf-tags">${tags.map((f) =>
        `<button type="button" class="seg" data-tag="${esc(f.key)}"${f.help ? ` title="${esc(f.help)}"` : ""}>${esc(f.label)} <span class="pf-n"></span></button>`).join("")}</div></div>` : ""}
      <div class="pf-grid">${lists.map((f) => {
        const opts = optionsOf(f);
        if (opts.length > MAX_BOXES) {
          return `<div class="pf-group" data-facet="${esc(f.key)}"><div class="pf-label">${esc(f.label)}</div>
            <details class="pf-dd"><summary><span class="pf-sum">Any</span></summary><div class="pf-dd-body">
              ${opts.map((o) => `<label class="pf-opt"><input type="checkbox" value="${esc(o.value)}"> <span>${esc(o.label)}</span> <span class="pf-n"></span></label>`).join("")}
            </div></details></div>`;
        }
        return `<div class="pf-group" data-facet="${esc(f.key)}"><div class="pf-label">${esc(f.label)}</div><div class="pf-boxes">
          ${opts.map((o) => `<label class="pf-opt"><input type="checkbox" value="${esc(o.value)}"> <span>${esc(o.label)}</span> <span class="pf-n"></span></label>`).join("")}
        </div></div>`;
      }).join("")}</div>
      <div class="pf-result">
        <span class="pf-count"></span>
        <div class="controls">
          <button type="button" class="seg on" data-act="apply">Show only these studies on the page</button>
          <button type="button" class="seg" data-act="clear">Clear the filters</button>
          ${chosen ? `<button type="button" class="seg" data-act="reset">Show all studies</button>` : ""}
        </div>
      </div>
      <details class="pf-matches"><summary>The matching studies <span class="muted small">(untick any you want to leave out)</span></summary>
        <input type="search" class="pf-search" placeholder="Search titles and authors…" aria-label="search the matching studies">
        <ul class="pf-list"></ul>
      </details>`;

    const list = el.querySelector(".pf-list"), search = el.querySelector(".pf-search"), count = el.querySelector(".pf-count");
    const matching = () => papers.filter((p) => passes(p)).sort((a, b) => a.title.localeCompare(b.title));
    const kept = () => matching().filter((p) => !unticked.has(p.id));

    function paint() {
      // tags
      el.querySelectorAll("button[data-tag]").forEach((b) => {
        const f = facets.find((x) => x.key === b.dataset.tag);
        b.classList.toggle("on", state[f.key].size > 0);
        b.querySelector(".pf-n").textContent = countFor(f, "1");
      });
      // tick boxes and drop-downs
      el.querySelectorAll(".pf-group[data-facet]").forEach((g) => {
        const f = facets.find((x) => x.key === g.dataset.facet), s = state[f.key];
        g.querySelectorAll("input[type=checkbox]").forEach((c) => {
          c.checked = s.has(c.value);
          const n = countFor(f, c.value);
          c.closest(".pf-opt").querySelector(".pf-n").textContent = n;
          c.closest(".pf-opt").classList.toggle("pf-zero", n === 0 && !c.checked);
        });
        const sum = g.querySelector(".pf-sum");
        if (sum) {
          const names = optionsOf(f).filter((o) => s.has(o.value)).map((o) => o.label);
          sum.textContent = !names.length ? "Any" : names.length <= 2 ? names.join(", ") : `${names.length} chosen`;
        }
      });
      const m = matching(), k = m.filter((p) => !unticked.has(p.id));
      const nStudies = (ps) => new Set(ps.map((p) => p.study || p.id)).size;
      count.innerHTML = `<b>${nStudies(k)}</b> of ${nStudies(papers)} studies match` + (m.length !== k.length ? ` <span class="muted small">(${m.length - k.length} unticked by hand)</span>` : "");
      const q = search.value.trim().toLowerCase();
      const shown = m.filter((p) => !q || (p.title + " " + (p.meta || "")).toLowerCase().includes(q));
      list.innerHTML = shown.map((p) => `<li><label><input type="checkbox" value="${esc(p.id)}"${unticked.has(p.id) ? "" : " checked"}>`
        + `<span><span class="pf-title">${esc(p.title)}</span>${p.meta ? ` <span class="muted small">${esc(p.meta)}</span>` : ""}</span></label></li>`).join("")
        || `<li class="muted small">No study matches.</li>`;
    }

    el.querySelectorAll("button[data-tag]").forEach((b) => b.addEventListener("click", () => {
      const s = state[b.dataset.tag]; if (s.size) s.clear(); else s.add("1"); paint();
    }));
    el.querySelectorAll(".pf-group[data-facet] input[type=checkbox]").forEach((c) => c.addEventListener("change", () => {
      const s = state[c.closest(".pf-group").dataset.facet]; if (c.checked) s.add(c.value); else s.delete(c.value); paint();
    }));
    list.addEventListener("change", (e) => { const c = e.target; if (c.type !== "checkbox") return; if (c.checked) unticked.delete(c.value); else unticked.add(c.value); paint(); });
    search.addEventListener("input", paint);
    // a drop-down closes when the reader clicks elsewhere
    document.addEventListener("click", (e) => el.querySelectorAll("details.pf-dd[open]").forEach((d) => { if (!d.contains(e.target)) d.open = false; }));
    el.querySelector(".pf-result").addEventListener("click", (e) => {
      const act = e.target.dataset && e.target.dataset.act;
      if (act === "apply") {
        const k = kept();
        if (!k.length) { count.innerHTML = `<b>No study matches</b>; loosen a filter first.`; return; }
        go(k.length === papers.length ? null : k.map((p) => p.id), state);
      } else if (act === "clear") { Object.values(state).forEach((s) => s.clear()); unticked.clear(); paint(); }
      else if (act === "reset") go(null);
    });
    paint();
    if (opts.note) el.insertAdjacentHTML("beforeend", `<p class="muted small">${opts.note}</p>`);
  }

  window.PaperFilter = { selected, mount, banner, go };
})();
