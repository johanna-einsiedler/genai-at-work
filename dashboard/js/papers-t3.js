// papers-t3.js — the Database page's labour-market studies (T3; the user, 3 Dec 2026), built like the experimental studies above
// them (js/papers-page.js): a search, filters on the left, the studies grouped by outcome (a study that reports several outcomes
// is under each) or A–Z, and a card per study. Within a filter any of the ticked options will do; the "Features" filter is the
// exception, where every ticked feature must hold. Counts beside the options follow the search and the other filters.
// Data: data/labor_market/t3_genai.json (scripts/dashboard/build_labor_market_data.py), labels from js/labor_shared.js.
// window.T3DB.mount(host) draws it into any element: the Database page (#t3-db, drawn by itself) and the last section of the
// labour-market page, whose charts narrow it to the studies behind a clicked row or bar through api.setExternal(ids, label, onClear).
(() => {
  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const norm = (s) => String(s || "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();
  const { LABELS, CONTINENT_MAP } = window.LM_SHARED;
  const lbl = (k, extra) => (extra && extra[k]) || LABELS[k] || String(k).replace(/_/g, " ");
  const COLOURS = ["var(--c1)", "var(--c2)", "var(--c3)", "var(--c4)", "var(--c5)", "var(--c6)", "var(--c7)", "var(--c8)", "var(--c9)"];
  const CAUSAL = new Set(["difference_in_differences", "instrumental_variable", "regression_discontinuity", "random_assignment", "interrupted_time_series", "matching"]);
  const PLACE = { "Multi-country": "Several countries", "Not stated": "Not stated" };
  const NONE = { none: "None", none_stated: "None stated", none_reported: "None reported", not_applicable: "Not applicable (descriptive)", no: "No test reported" };

  const FEATURES = [
    ["entry", "Entry-level / junior findings", (p, fs) => fs.some((f) => f.career_stage === "entry_level_junior" || f.career_stage === "junior_vs_senior_gap")],
    ["senior", "Senior / experienced findings", (p, fs) => fs.some((f) => f.career_stage === "senior_experienced" || f.career_stage === "junior_vs_senior_gap")],
    ["channels", "Automation vs. augmentation tested", (p) => p.exposure_channel === "both_tested_separately"],
    ["causal", "Causal design", (p) => CAUSAL.has(p.id_strategy)],
    ["pretrends", "Pre-trends tested", (p) => String(p.pre_trends_tested || "").startsWith("yes_")],
  ];
  const FILTERS = [
    { key: "feature", label: "Features", all: true },
    { key: "outcome", label: "Outcome" },
    { key: "data", label: "Data type" },
    { key: "region", label: "Region" },
    { key: "country", label: "Country" },
    { key: "id", label: "Identification" },
    { key: "shock", label: "Shock" },
    { key: "exposure", label: "AI exposure measure" },
    { key: "sector", label: "Sector" },
    { key: "scale", label: "Scale" },
    { key: "controls", label: "Controls for" },
    { key: "pretrend", label: "Pre-trends test" },
    { key: "robust", label: "Robustness checks" },
    { key: "holds", label: "Do the results hold?" },
  ];

  function mount(host) {
    let impl = null, pending = null;
    const api = { setExternal: (ids, label, onClear) => { pending = { ids, label, onClear }; if (impl) impl(pending); } };
    build(host, (f) => { impl = f; if (pending) f(pending); }).catch((e) => { host.innerHTML = `<div class="err">Could not load the labour-market studies (${esc(e.message)}).</div>`; });
    return api;
  }

  async function build(host, ready) {
    const d = await (await fetch("data/labor_market/t3_genai.json", { cache: "no-cache" })).json();
    const byPid = new Map();
    d.findings.forEach((f) => { if (!byPid.has(f.pid)) byPid.set(f.pid, []); byPid.get(f.pid).push(f); });

    // every study with its facets: filter key → Map(code → label)
    const studies = d.papers.map((p) => {
      const fs = byPid.get(p.id) || [];
      const m = (pairs) => new Map(pairs.filter(([c]) => c !== "" && c != null));
      const named = p.countries.filter((c) => c !== "Multi-country" && c !== "Not stated");
      const regions = named.length > 1 || p.countries.includes("Multi-country") ? ["Multi-country"] : p.countries.map((c) => (c === "Not stated" ? c : CONTINENT_MAP[c] || "Other"));
      const f = {
        feature: m(FEATURES.filter(([, , test]) => test(p, fs)).map(([k, l]) => [k, l])),
        outcome: m([...new Set(fs.map((x) => x.type))].map((c) => [c, lbl(c)])),
        data: m([[p.primary_data_source || p.data_source[0] || "other", lbl(p.primary_data_source || p.data_source[0] || "other")]]),
        region: m(regions.map((r) => [r, lbl(r, PLACE)])),
        country: m(p.countries.map((c) => [c, lbl(c, PLACE)])),
        id: m([[p.id_strategy, lbl(p.id_strategy, { none: "Descriptive / none" })]]),
        shock: m([[p.shock_event, lbl(p.shock_event)]]),
        exposure: m([[p.treatment_intensity_type, lbl(p.treatment_intensity_type)]]),
        sector: m([[p.sector_focus, lbl(p.sector_focus)]]),
        controls: m((p.controls_confounders || []).map((c) => [c, lbl(c, NONE)])),
        pretrend: m([[p.pre_trends_tested, lbl(p.pre_trends_tested, NONE)]]),
        robust: m((p.robustness_checks || []).map((c) => [c, lbl(c, NONE)])),
        holds: m([[p.robustness_result, lbl(p.robustness_result, NONE)]]),
        scale: m([[p.scale, lbl(p.scale)]]),
      };
      const au = String(p.authors || "").split(";").map((s) => s.trim()).filter(Boolean);
      const by = au.length ? (au.length > 3 ? `${au[0]} et al.` : au.join(", ")) : "";
      const year = String(p.pub_date || "").slice(0, 4) || (p.period_end ? "" : "");
      const text = norm([p.title, p.authors, p.exposure_measure, p.treatment_intensity_detail, ...p.providers, ...p.countries,
        ...fs.map((x) => `${x.outcome} ${x.population}`), ...Object.values(f).flatMap((mm) => [...mm.values()])].join(" "));
      const letter = (norm(p.title).replace(/[^a-z]/g, "").charAt(0) || "#").toUpperCase();
      return { p, fs, f, by, year, text, letter };
    });

    const options = {};
    for (const { key } of FILTERS) {
      const m = new Map();
      for (const s of studies) for (const [c, l] of s.f[key]) { if (!m.has(c)) m.set(c, { code: c, label: l, n: 0 }); m.get(c).n++; }
      options[key] = key === "feature" ? FEATURES.map(([k, l]) => m.get(k) || { code: k, label: l, n: 0 })
        : [...m.values()].sort((a, b) => (a.code === "other") - (b.code === "other") || b.n - a.n || a.label.localeCompare(b.label));
    }
    const colourOf = new Map(options.outcome.map((o, i) => [o.code, COLOURS[i % COLOURS.length]]));

    const providers = (p) => p.providers.filter((x) => x !== "Other / custom");
    const period = (p) => (p.period_start ? `${p.period_start}${p.period_end && p.period_end !== p.period_start ? "–" + p.period_end : ""}` : "");
    const DIR = { expansion_or_gain: "gain", contraction_or_loss: "loss", no_clear_change: "no clear change", mixed: "mixed", reallocation_or_descriptive: "descriptive" };
    const card = (s) => {
      const { p, fs } = s, link = p.doi ? `https://doi.org/${p.doi}` : p.url || "";
      const facts = [
        ["Data", [lbl(p.primary_data_source || p.data_source[0] || "other"), providers(p).join(", ")].filter(Boolean).join(" · ")],
        ["Country", p.countries.map((c) => lbl(c, PLACE)).join(", ")],
        ["Period", period(p)],
        ["Identification", lbl(p.id_strategy, { none: "Descriptive / none" })],
        ["Shock", p.shock_event && p.shock_event !== "none" ? lbl(p.shock_event) : ""],
        ["AI measure", p.treatment_intensity_detail || p.exposure_measure || ""],
        ["Controls for", (p.controls_confounders || []).map((c) => lbl(c, NONE)).join(", ")],
        ["Fixed effects", (p.fixed_effects || []).map((c) => lbl(c, NONE)).join(", ")],
        ["Pre-trends", p.pre_trends_tested ? lbl(p.pre_trends_tested, NONE) : ""],
        ["Robustness", (p.robustness_checks || []).map((c) => lbl(c, NONE)).join(", ") + (p.robustness_result && p.robustness_result !== "not_applicable" ? ` (${lbl(p.robustness_result).toLowerCase()})` : "")],
      ].filter(([, v]) => v);
      const feats = [...s.f.feature.values()];
      return `<h4 class="db-card-t">${link ? `<a href="${esc(link)}" target="_blank" rel="noopener">${esc(p.title)}</a>` : esc(p.title)}</h4>
        ${s.by || s.year ? `<div class="db-card-by">${esc([s.by, s.year].filter(Boolean).join(" · "))}</div>` : ""}
        <div class="db-tags">${[...s.f.outcome].map(([c, l]) => `<span class="db-tag" style="--tag:${colourOf.get(c)}">${esc(l)}</span>`).join("")}</div>
        <dl class="db-facts">${facts.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`).join("")}</dl>
        ${feats.length ? `<div class="db-card-foot">${feats.map((x) => `<span class="db-pr">${esc(x)}</span>`).join("")}</div>` : ""}
        <details class="t3-db-findings"><summary>${fs.length} main finding${fs.length === 1 ? "" : "s"}</summary><ul>${fs.map((f) =>
          `<li${f.quote ? ` title="${esc(`p. ${f.page}: “${f.quote}”`)}"` : ""}><b>${esc(lbl(f.type))}</b>: ${esc(f.outcome)}${f.population ? ` <span class="muted">(${esc(f.population)})</span>` : ""}`
          + ` — ${esc(DIR[f.econ_dir] || f.econ_dir || "")}${f.estimate ? `, ${esc(f.estimate)}` : f.number_held ? ` <span class="muted">(number held for a check)</span>` : ""}</li>`).join("")}</ul></details>`;
    };
    for (const s of studies) s.html = card(s);

    host.innerHTML = `<div class="db">
      <aside class="db-side" aria-label="Filters"><details class="db-fold" open><summary class="db-fold-s">Filters <span class="t3-nsel"></span></summary>
        <div class="db-side-head"><span>Filter</span><button type="button" class="linkbtn t3-reset" hidden>Reset</button></div>
        ${FILTERS.map(({ key, label, all }) => `<details class="db-group" data-key="${key}"${key === "feature" ? " open" : ""}><summary><span>${esc(label)}${all ? ` <span class="muted small">(all must hold)</span>` : ""}</span><span class="db-gn"></span></summary><div class="db-opts">`
          + options[key].map((o) => `<label class="db-opt"><input type="checkbox" value="${esc(o.code)}"><span class="db-opt-l">${key === "outcome" ? `<i class="db-dot" style="background:${colourOf.get(o.code)}"></i>` : ""}${esc(o.label)}</span><span class="db-opt-n"></span></label>`).join("")
          + `</div></details>`).join("")}
      </details></aside>
      <div class="db-main">
        <div class="db-top">
          <input type="search" class="db-search t3-q" placeholder="Search title, author, data, country, outcome…" aria-label="Search the labour-market studies" autocomplete="off">
          <div class="db-view" role="group" aria-label="Group the studies">
            <button type="button" class="seg on" data-view="outcome" aria-pressed="true">By outcome</button><button type="button" class="seg" data-view="az" aria-pressed="false">A–Z</button>
          </div>
        </div>
        <div class="db-bar"><span class="db-count t3-count" aria-live="polite"></span><span class="t3-ext"></span></div>
        <div class="db-tiles t3-tiles"></div>
        <div class="t3-panels"></div>
      </div></div>`;

    const state = { ext: null, q: "", view: "outcome", sel: Object.fromEntries(FILTERS.map((x) => [x.key, new Set()])), open: { outcome: new Set(), az: new Set() } };
    const passes = (s, skip) => {
      if (state.ext && !state.ext.ids.has(s.p.id)) return false;
      if (state.q) for (const w of state.q.split(/\s+/)) if (w && !s.text.includes(w)) return false;
      for (const { key, all } of FILTERS) {
        const sel = state.sel[key];
        if (key === skip || !sel.size) continue;
        if (all ? ![...sel].every((c) => s.f[key].has(c)) : ![...s.f[key].keys()].some((c) => sel.has(c))) return false;
      }
      return true;
    };
    const tiles = host.querySelector(".t3-tiles"), panels = host.querySelector(".t3-panels"), reset = host.querySelector(".t3-reset");
    host.querySelector(".db-side").addEventListener("change", (e) => {
      const box = e.target.closest("input[type=checkbox]"); if (!box) return;
      const key = box.closest(".db-group").dataset.key;
      box.checked ? state.sel[key].add(box.value) : state.sel[key].delete(box.value);
      render();
    });
    reset.addEventListener("click", () => {
      if (state.ext) { const cb = state.ext.onClear; state.ext = null; if (cb) cb(); }
      for (const k in state.sel) state.sel[k].clear();
      state.q = ""; host.querySelector(".t3-q").value = "";
      host.querySelectorAll(".db-side input").forEach((b) => { b.checked = false; });
      render();
    });
    let t = 0;
    host.querySelector(".t3-q").addEventListener("input", (e) => { clearTimeout(t); t = setTimeout(() => { state.q = norm(e.target.value).trim(); render(); }, 120); });
    host.querySelectorAll(".db-view .seg").forEach((b) => b.addEventListener("click", () => { state.view = b.dataset.view; render(); }));
    tiles.addEventListener("click", (e) => {
      const tile = e.target.closest(".db-tile"); if (!tile || tile.disabled) return;
      const open = state.open[state.view], id = tile.dataset.id, opening = !open.has(id);
      opening ? open.add(id) : open.delete(id);
      render();
      if (opening) { const el = panels.querySelector(`[data-panel="${CSS.escape(id)}"]`); if (el) el.scrollIntoView({ behavior: "smooth", block: "start" }); }
    });
    panels.addEventListener("click", (e) => {
      const x = e.target.closest(".db-panel-close"); if (!x) return;
      state.open[state.view].delete(x.dataset.id); render();
      tiles.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });

    const groupsOf = (shown) => {
      if (state.view === "az") {
        const letters = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"];
        if (studies.some((s) => !letters.includes(s.letter))) letters.push("#");
        return letters.map((L) => ({ id: L, label: L, studies: shown.filter((s) => s.letter === L).sort((a, b) => norm(a.p.title).localeCompare(norm(b.p.title))), total: studies.filter((s) => s.letter === L).length }));
      }
      return options.outcome.map((o) => ({ id: o.code, label: o.label, colour: colourOf.get(o.code), total: o.n,
        studies: shown.filter((s) => s.f.outcome.has(o.code)).sort((a, b) => norm(a.p.title).localeCompare(norm(b.p.title))) }));
    };

    function render() {
      const shown = studies.filter((s) => passes(s));
      const filtering = !!state.ext || !!state.q || FILTERS.some(({ key }) => state.sel[key].size);
      reset.hidden = !filtering;
      const nSel = FILTERS.reduce((n, { key }) => n + state.sel[key].size, 0);
      host.querySelector(".t3-nsel").textContent = nSel ? `(${nSel})` : "";
      // a study without a main finding stands under no outcome: say so beside the count, so that the tiles and the count agree
      const bare = shown.filter((s) => !s.fs.length).length;
      host.querySelector(".t3-count").innerHTML = (filtering ? `<strong>${shown.length}</strong> of ${studies.length} studies match` : `<strong>${studies.length}</strong> studies`)
        + (bare ? ` <span class="muted">· ${bare} of them ${bare === 1 ? "has" : "have"} no main finding${state.view === "outcome" ? ` and ${bare === 1 ? "is" : "are"} listed under A–Z only` : ""}</span>` : "");
      host.querySelectorAll(".db-view .seg").forEach((b) => { const on = b.dataset.view === state.view; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });
      for (const { key, all } of FILTERS) {
        const grp = host.querySelector(`.db-group[data-key="${key}"]`);
        grp.querySelector(".db-gn").textContent = state.sel[key].size || "";
        // the count beside an option: what ticking it would leave, given the search and the other filters (for the features,
        // given the other ticked features too, since all of them must hold)
        const base = studies.filter((s) => passes(s, all ? null : key));
        for (const lab of grp.querySelectorAll(".db-opt")) {
          const c = lab.querySelector("input").value, n = base.filter((s) => s.f[key].has(c)).length;
          lab.querySelector(".db-opt-n").textContent = n;
          lab.classList.toggle("zero", n === 0 && !lab.querySelector("input").checked);
        }
      }
      const groups = groupsOf(shown), open = state.open[state.view];
      // a search opens every group it finds something in, and so does a click on a chart of the page when it leaves 15 studies
      // or fewer (more would unfold most of the list); groups opened by hand stay open
      const isOpen = (g) => g.studies.length && (open.has(g.id) || (state.ext && shown.length <= 15) || (state.q && filtering));
      const ext = host.querySelector(".t3-ext");
      ext.innerHTML = state.ext ? ` <span class="chip">From the charts: ${esc(state.ext.label)} <button type="button" aria-label="Clear this filter">×</button></span>` : "";
      if (state.ext) ext.querySelector("button").addEventListener("click", () => { const cb = state.ext.onClear; state.ext = null; render(); if (cb) cb(); });
      tiles.className = `db-tiles t3-tiles ${state.view === "az" ? "az" : "task"}`;
      tiles.innerHTML = groups.map((g) => {
        const n = g.studies.length, on = isOpen(g);
        if (state.view === "az") return `<button type="button" class="db-tile db-letter${on ? " on" : ""}" data-id="${esc(g.id)}" aria-expanded="${!!on}" ${n ? "" : "disabled"} title="${n} ${n === 1 ? "study" : "studies"}"><span class="db-tile-l">${esc(g.label)}</span><span class="db-tile-n">${n || ""}</span></button>`;
        return `<button type="button" class="db-tile${on ? " on" : ""}" data-id="${esc(g.id)}" aria-expanded="${!!on}" ${n ? "" : "disabled"} style="--tile:${g.colour}">
          <span class="db-tile-l">${esc(g.label)}</span>
          <span class="db-tile-n"><strong>${n}</strong>${filtering && n !== g.total ? ` of ${g.total}` : ""} ${n === 1 && !(filtering && n !== g.total) ? "study" : "studies"}</span>
          <span class="db-tile-c" aria-hidden="true">${on ? "−" : "+"}</span></button>`;
      }).join("");
      panels.innerHTML = groups.filter(isOpen).map((g) => `<section class="db-panel" data-panel="${esc(g.id)}"${g.colour ? ` style="--tile:${g.colour}"` : ""}>
        <header class="db-panel-h"><h3>${esc(g.label)} <span class="meta">${g.studies.length} ${g.studies.length === 1 ? "study" : "studies"}</span></h3><button type="button" class="db-panel-close" data-id="${esc(g.id)}" aria-label="Close ${esc(g.label)}">×</button></header>
        <div class="db-cards">${g.studies.map((s) => `<article class="db-card">${s.html}</article>`).join("")}</div>
      </section>`).join("") || (shown.length ? "" : `<p class="muted db-empty">No study matches.</p>`);
    }
    render();
    const n = $("#t3-db-n"); if (n) n.textContent = studies.length;
    ready((x) => { state.ext = x && x.ids ? x : null; render(); });
  }

  window.T3DB = { mount };
  const auto = $("#t3-db"); if (auto) mount(auto);
})();
