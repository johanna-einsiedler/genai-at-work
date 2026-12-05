// papers-page.js — the Database page's experimental studies (the user, 3 Dec 2026): a search, filters by task type, design,
// data source, level (the unit of analysis) and peer review, and two ways to group the studies: by task type (the default) or A–Z by the
// first author. Each group is a tile in an overview; a tile opens a panel of study cards (js/study.js studyCard) below
// the tiles. A study with several task types is in each of their panels. Counts on the tiles and beside the filter
// options follow the search and the other filters. The usage and exposure sources further down are js/sources.js.
import { tailRank } from "./charts/shared.js";
import { esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { studyCard, studyFacets, taskColours } from "./study.js";

const $ = (s) => document.querySelector(s);
const norm = (s) => String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
const letterOf = (p) => { const c = norm(p.study || p.title).replace(/[^a-z]/g, "").charAt(0).toUpperCase(); return c || "#"; };

const FILTERS = [
  { key: "task", label: "Task type" },
  { key: "design", label: "Research design" },
  { key: "data", label: "Data source" },
  { key: "level", label: "Level" },
  { key: "peer", label: "Peer review" },
];

async function main() {
  const ctx = await loadAll();
  const { meta } = ctx;
  const { cred, rel, ds } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "")}</span><span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>`;
  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}”.`;

  // the per-paper pages (papers/<rid>.html, built by scripts/dashboard/paper_pages.py), when present
  let pages = {};
  try { const r = await fetch("papers/pages.json"); if (r.ok) pages = await r.json(); } catch (e) { /* none built */ }

  // every study with its facets (code → label per filter) and the text the search reads
  const papers = ctx.model.papers.map((p) => {
    const f = studyFacets(p, ctx);
    const text = norm([p.title, p.study, p.journal, p.year, ...(p.authors || []), ...p.tasks.map((t) => t.get("task_name")),
      ...Object.values(f).flatMap((m) => [...m.values()])].join(" "));
    return { p, f, text, letter: letterOf(p) };
  });

  // the options of each filter, in a fixed order: task types as the figures order them, the rest by size
  const options = {};
  for (const { key } of FILTERS) {
    const m = new Map();
    for (const s of papers) for (const [c, lab] of s.f[key]) { if (!m.has(c)) m.set(c, { code: c, label: lab, n: 0 }); m.get(c).n++; }
    options[key] = [...m.values()].sort(key === "peer" ? (a, b) => (a.code === "no") - (b.code === "no") : key === "task" ? (a, b) => tailRank(a.code) - tailRank(b.code) || b.n - a.n || a.label.localeCompare(b.label)
      : (a, b) => (a.code === "other") - (b.code === "other") || b.n - a.n || a.label.localeCompare(b.label));
  }
  const taskColour = taskColours(ctx);
  for (const s of papers) s.html = studyCard(s.p, ctx, { pageLink: pages[s.p.rid] || null, facets: s.f, colour: (c) => taskColour.get(c) });

  const state = { q: "", view: "task", sel: Object.fromEntries(FILTERS.map((x) => [x.key, new Set()])), open: { task: new Set(), az: new Set() } };

  // a study passes when it matches every word of the search and, per filter with a choice, one of the chosen options
  const passes = (s, skip) => {
    if (state.q) for (const w of state.q.split(/\s+/)) if (w && !s.text.includes(w)) return false;
    for (const { key } of FILTERS) {
      if (key === skip || !state.sel[key].size) continue;
      if (![...s.f[key].keys()].some((c) => state.sel[key].has(c))) return false;
    }
    return true;
  };

  // the side panel: one group of checkboxes per filter
  // on a narrow screen the filters fold behind a "Filters" button, so that the tiles come first
  $("#db-filters").innerHTML = `<details class="db-fold"><summary class="db-fold-s">Filters <span id="db-nsel"></span></summary><div class="db-side-head"><span>Filter</span><button type="button" class="linkbtn" id="db-reset" hidden>Reset</button></div>` +
    FILTERS.map(({ key, label }) => `<details class="db-group" data-key="${key}"><summary><span>${esc(label)}</span><span class="db-gn"></span></summary><div class="db-opts">` +
      options[key].map((o) => `<label class="db-opt"><input type="checkbox" value="${esc(o.code)}"><span class="db-opt-l">${key === "task" ? `<i class="db-dot" style="background:${taskColour.get(o.code)}"></i>` : ""}${esc(o.label)}</span><span class="db-opt-n"></span></label>`).join("") +
      `</div></details>`).join("") + `</details>`;
  const narrow = matchMedia("(max-width: 860px)"), fold = $("#db-filters .db-fold");
  const setFold = () => { fold.open = !narrow.matches; };
  setFold(); narrow.addEventListener("change", setFold);
  $("#db-filters").addEventListener("change", (e) => {
    const box = e.target.closest("input[type=checkbox]"); if (!box) return;
    const key = box.closest(".db-group").dataset.key;
    box.checked ? state.sel[key].add(box.value) : state.sel[key].delete(box.value);
    render();
  });
  $("#db-reset").addEventListener("click", () => {
    for (const k in state.sel) state.sel[k].clear();
    state.q = ""; $("#db-q").value = "";
    for (const b of document.querySelectorAll("#db-filters input")) b.checked = false;
    render();
  });
  let t = 0;
  $("#db-q").addEventListener("input", (e) => { clearTimeout(t); t = setTimeout(() => { state.q = norm(e.target.value).trim(); render(); }, 120); });
  for (const b of document.querySelectorAll("#experimental .db-view .seg")) b.addEventListener("click", () => { state.view = b.dataset.view; render(); });

  // the groups of the current view: [{ id, label, colour, studies }]
  const groupsOf = (shown) => {
    if (state.view === "az") {
      const letters = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"];
      if (papers.some((s) => !letters.includes(s.letter))) letters.push("#");
      return letters.map((L) => ({ id: L, label: L, studies: shown.filter((s) => s.letter === L).sort((a, b) => norm(a.p.study).localeCompare(norm(b.p.study)) || (a.p.year || 0) - (b.p.year || 0)), total: papers.filter((s) => s.letter === L).length }));
    }
    return options.task.map((o) => ({ id: o.code, label: o.label, colour: taskColour.get(o.code), studies: shown.filter((s) => s.f.task.has(o.code)).sort((a, b) => (b.p.year || 0) - (a.p.year || 0) || norm(a.p.study).localeCompare(norm(b.p.study))), total: o.n }));
  };

  const tilesHost = $("#db-tiles"), panelsHost = $("#db-panels");
  tilesHost.addEventListener("click", (e) => {
    const tile = e.target.closest(".db-tile"); if (!tile || tile.disabled) return;
    const open = state.open[state.view], id = tile.dataset.id;
    const opening = !open.has(id);
    opening ? open.add(id) : open.delete(id);
    render();
    if (opening) { const el = panelsHost.querySelector(`[data-panel="${CSS.escape(id)}"]`); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }
  });
  panelsHost.addEventListener("click", (e) => {
    const x = e.target.closest(".db-panel-close"); if (!x) return;
    state.open[state.view].delete(x.dataset.id); render();
    tilesHost.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });

  function render() {
    const shown = papers.filter((s) => passes(s));
    const filtering = !!state.q || FILTERS.some(({ key }) => state.sel[key].size);
    $("#db-reset").hidden = !filtering;
    const nSel = FILTERS.reduce((n, { key }) => n + state.sel[key].size, 0);
    $("#db-nsel").textContent = nSel ? `(${nSel})` : "";
    const nStudies = (xs) => new Set(xs.map((s) => s.p.study || s.p.title)).size;      // two reports of one study count once, as in the figures
    $("#db-count").innerHTML = filtering ? `<strong>${nStudies(shown)}</strong> of ${nStudies(papers)} studies match` : `<strong>${nStudies(papers)}</strong> studies`;
    for (const b of document.querySelectorAll("#experimental .db-view .seg")) { const on = b.dataset.view === state.view; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); }

    // the counts beside each filter option: what that option would leave, given the search and the other filters
    for (const { key } of FILTERS) {
      const base = papers.filter((s) => passes(s, key));
      const grp = document.querySelector(`#db-filters .db-group[data-key="${key}"]`);
      grp.querySelector(".db-gn").textContent = state.sel[key].size ? state.sel[key].size : "";
      for (const lab of grp.querySelectorAll(".db-opt")) {
        const c = lab.querySelector("input").value, n = base.filter((s) => s.f[key].has(c)).length;
        lab.querySelector(".db-opt-n").textContent = n;
        lab.classList.toggle("zero", n === 0 && !lab.querySelector("input").checked);
      }
    }

    const groups = groupsOf(shown);
    const open = state.open[state.view];
    // a search opens every group it finds something in; the groups opened by hand stay open
    const isOpen = (g) => g.studies.length && (open.has(g.id) || (state.q && filtering));
    tilesHost.className = `db-tiles ${state.view}`;
    tilesHost.innerHTML = groups.map((g) => {
      const n = g.studies.length, on = isOpen(g);
      if (state.view === "az") return `<button type="button" class="db-tile db-letter${on ? " on" : ""}" data-id="${esc(g.id)}" aria-expanded="${!!on}" ${n ? "" : "disabled"} title="${n} ${n === 1 ? "study" : "studies"}"><span class="db-tile-l">${esc(g.label)}</span><span class="db-tile-n">${n}</span></button>`;
      return `<button type="button" class="db-tile${on ? " on" : ""}" data-id="${esc(g.id)}" aria-expanded="${!!on}" ${n ? "" : "disabled"} style="--tile:${g.colour}">
        <span class="db-tile-l">${esc(g.label)}</span>
        <span class="db-tile-n"><strong>${n}</strong>${filtering && n !== g.total ? ` of ${g.total}` : ""} ${n === 1 && !(filtering && n !== g.total) ? "study" : "studies"}</span>
        <span class="db-tile-c" aria-hidden="true">${on ? "−" : "+"}</span></button>`;
    }).join("");
    panelsHost.innerHTML = groups.filter(isOpen).map((g) => `<section class="db-panel" data-panel="${esc(g.id)}"${g.colour ? ` style="--tile:${g.colour}"` : ""}>
      <header class="db-panel-h"><h3>${esc(g.label)} <span class="meta">${g.studies.length} ${g.studies.length === 1 ? "study" : "studies"}</span></h3><button type="button" class="db-panel-close" data-id="${esc(g.id)}" aria-label="Close ${esc(g.label)}">Close ×</button></header>
      <div class="db-cards">${g.studies.map((s) => `<article class="db-card" data-rid="${esc(s.p.rid || "")}">${s.html}</article>`).join("")}</div>
    </section>`).join("") || (shown.length ? "" : `<p class="muted db-empty">No study matches. <button type="button" class="linkbtn" onclick="document.getElementById('db-reset').click()">Reset the search and filters</button></p>`);
  }

  render();

  // papers.html#p-<rid> (the study pages link here): open a group that holds the study and scroll to its card
  const goTo = () => {
    const m = /^#p-(.+)$/.exec(location.hash); if (!m) return;
    const s = papers.find((x) => x.p.rid === m[1]); if (!s) return;
    state.view = "task"; state.open.task.add([...s.f.task.keys()][0]); render();
    const card = panelsHost.querySelector(`[data-rid="${CSS.escape(m[1])}"]`);
    if (card) { card.classList.add("hl"); card.scrollIntoView({ block: "center" }); }
  };
  goTo();
  window.addEventListener("hashchange", goTo);
}

main().catch((e) => { const h = $("#db-tiles"); if (h) h.innerHTML = `<div class="err">Could not load the studies (${esc(e.message)}).</div>`; });
