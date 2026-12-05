// methods.js — the two screening funnels (data/screening.json for the experiments, data/screening_t3.json for the labour-market
// studies, both written by scripts/dashboard/screening_flow.py), the numbers the page's text quotes (the files' `counts`,
// filled into [data-n]) and the release counts of the extraction workflow (data/config.json). Every bar has its counts
// printed beside it, a tooltip and a row in the table view, so nothing rests on colour alone.

const DATA = new URL("../data/", import.meta.url);
const fmt = (n) => n.toLocaleString("en-US");
const pct = (a, b) => (b ? (100 * a / b) : 0);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

function tooltip() {
  const tip = document.createElement("div");
  tip.className = "ml-tip"; tip.hidden = true; tip.setAttribute("role", "tooltip");
  document.body.appendChild(tip);
  const place = (x, y) => {
    const r = tip.getBoundingClientRect(), pad = 12;
    tip.style.left = Math.max(8, Math.min(window.innerWidth - r.width - 8, x + pad)) + "px";
    tip.style.top = (y + pad + r.height > window.innerHeight ? y - r.height - pad : y + pad) + "px";
  };
  return {
    show(html, x, y) { tip.innerHTML = html; tip.hidden = false; place(x, y); },
    hide() { tip.hidden = true; },
  };
}

// a number of the page's text, by its path in the funnel files' counts: <span data-n="t1.extraction.tasks">395</span>. The
// number typed in the page stands until the file is read, and when the file lacks it.
const COUNTS = {};
function fillCounts(root = document) {
  root.querySelectorAll("[data-n]").forEach((el) => {
    const v = el.dataset.n.split(".").reduce((o, k) => (o == null ? o : o[k]), COUNTS);
    if (v != null) el.textContent = typeof v === "number" ? fmt(v) : String(v);
  });
}

// one funnel: root.dataset says the file (src), the key of its counts (key: t1, t3), the ids of its search tables (search)
// and of its table view (table), and the head of the table's column of records that did not go on (out)
async function funnel(root) {
  const desc = {};
  root.querySelectorAll("template[data-step]").forEach((t) => { desc[t.dataset.step] = t.innerHTML; });
  const checks = {};                                       // a checked step's validation numbers: under its bar, in the right column
  root.querySelectorAll("template[data-checks]").forEach((t) => { checks[t.dataset.checks] = t.innerHTML; });
  let data;
  try {
    const r = await fetch(new URL(root.dataset.src, document.baseURI), { cache: "no-cache" });
    data = await r.json();
  } catch (e) {
    root.innerHTML = `<p class="err">The screening counts could not be loaded.</p>`;
    return;
  }
  const stages = data.stages, top = stages[0].in, tip = tooltip();
  if (data.counts && root.dataset.key) COUNTS[root.dataset.key] = data.counts;
  root.innerHTML = "";
  stages.forEach((s, i) => {
    const out = s.in - s.kept, word = s.out_word || "excluded";      // a step whose records are set aside, not excluded, says so
    const row = document.createElement("div");
    row.className = "funnel-step";
    const kw = pct(s.kept, top), ow = pct(out, top);
    row.innerHTML = `
      <div class="funnel-head">
        <span class="k">${i + 1}</span>
        <div><h3>${esc(s.name)}</h3>${desc[s.id] || ""}</div>
      </div>
      <div class="funnel-body">
        <p class="funnel-nums"><b>${fmt(s.kept)}</b> went on of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(0)}%) · ${fmt(out)} ${esc(word)}${s.note ? ` · ${esc(s.note)}` : ""}</p>
        <div class="funnel-track">
          <span class="funnel-seg kept" tabindex="0" style="width:${kw}%" data-k="kept"></span><span class="funnel-seg out" tabindex="0" style="width:${ow}%" data-k="out"></span>
        </div>
        <ul class="funnel-reasons">${s.out.map((o) => `<li><b>${fmt(o.n)}</b> ${esc(o.reason)}</li>`).join("")}</ul>
        ${checks[s.id] || ""}
      </div>`;
    const tipHtml = (k) => k === "kept"
      ? `<div class="ml-title">${esc(s.name)}</div><div class="ml-vals">${fmt(s.kept)} went on <span class="ml-slot">of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(1)}%)</span></div>${s.note ? `<div class="ml-note">${esc(s.note)}</div>` : ""}`
      : `<div class="ml-title">${esc(s.name)}</div><div class="ml-vals">${fmt(out)} ${esc(word)} <span class="ml-slot">of ${fmt(s.in)} (${pct(out, s.in).toFixed(1)}%)</span></div>` +
        `<div class="ml-note">${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("\n")}</div>`;
    row.querySelectorAll(".funnel-seg").forEach((seg) => {
      const k = seg.dataset.k;
      seg.setAttribute("aria-label", k === "kept" ? `${s.name}: ${fmt(s.kept)} went on of ${fmt(s.in)}` : `${s.name}: ${fmt(out)} ${word}`);
      seg.addEventListener("pointermove", (e) => { seg.classList.add("hover"); tip.show(tipHtml(k), e.clientX, e.clientY); });
      seg.addEventListener("pointerleave", () => { seg.classList.remove("hover"); tip.hide(); });
      seg.addEventListener("focus", () => { const r = seg.getBoundingClientRect(); tip.show(tipHtml(k), r.left, r.bottom); });
      seg.addEventListener("blur", () => tip.hide());
    });
    root.appendChild(row);
  });
  const sd = data.search || {};
  root.querySelectorAll("[data-fill]").forEach((el) => { const v = sd[el.dataset.fill]; if (v != null) el.textContent = fmt(v); });
  searchDetail(sd, root.dataset.search || "search", root.dataset.key === "t1");
  fillCounts();
  const table = document.getElementById(root.dataset.table || "funnel-table");
  if (table) {
    table.innerHTML = `<table><thead><tr><th>Step</th><th class="n">In</th><th class="n">Went on</th><th class="n">${esc(root.dataset.out || "Excluded")}</th><th>Reasons</th></tr></thead><tbody>` +
      stages.map((s) => `<tr><td>${esc(s.name)}</td><td class="n">${fmt(s.in)}</td><td class="n">${fmt(s.kept)}</td><td class="n">${fmt(s.in - s.kept)}</td>` +
        `<td>${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("; ")}</td></tr>`).join("") +
      `</tbody></table><p class="meta">Counts as of ${esc(data.built)}.</p>`;
  }
}

// a Search section's "more details": the terms as they ran, one row per block (the rows of one concept joined by OR), and the
// records each source returned; from the funnel's file (scripts/dashboard/screening_flow.py, the paper's tables). `ids` is the
// prefix of the three elements' ids; `amended` adds the sentence on the experiments' terms of 17 October 2026.
function searchDetail(sd, ids = "search", amended = true) {
  const terms = document.getElementById(`${ids}-terms`), src = document.getElementById(`${ids}-sources`), note = document.getElementById(`${ids}-note`);
  if (!terms || !sd.terms) { if (terms) terms.innerHTML = ""; return; }
  terms.innerHTML = `<table><thead><tr><th>Concept</th><th>Terms (joined by OR)</th></tr></thead><tbody>` +
    sd.terms.map((t, i) => `<tr${i && sd.terms[i - 1].group !== t.group ? ' style="border-top:2px solid var(--line)"' : ""}><td>${esc(t.role)}</td><td>${esc(t.terms.join("; "))}</td></tr>`).join("") +
    `</tbody></table>`;
  if (src && sd.sources) {
    let prev = null;
    src.innerHTML = `<table><thead><tr><th>Source</th><th>Access</th><th class="n">Records</th><th class="n">No abstract</th></tr></thead><tbody>` +
      sd.sources.map((x) => { const head = x.group !== prev ? `<tr><td colspan="4"><i>${esc(x.group)}</i></td></tr>` : ""; prev = x.group;
        return head + `<tr><td style="padding-left:18px">${esc(x.name)}</td><td>${esc(x.access)}</td><td class="n">${x.records == null ? "pending" : fmt(x.records)}</td><td class="n">${x.no_abstract == null ? "" : fmt(x.no_abstract)}</td></tr>`; }).join("") +
      `<tr><td colspan="2"><b>All sources, before de-duplication</b></td><td class="n"><b>${fmt(sd.found)}</b></td><td></td></tr>` +
      `<tr><td colspan="2">Unique records</td><td class="n">${fmt(sd.unique)}</td><td></td></tr>` +
      `<tr><td colspan="2">Records for screening, after the checks of step 1</td><td class="n">${fmt(sd.screened)}</td><td></td></tr></tbody></table>`;
  }
  const day = (iso) => new Date(iso + "T00:00:00Z").toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  if (note && sd.window && sd.window.length === 2) {
    note.textContent = `Window ${day(sd.window[0])} to ${day(sd.window[1])}${sd.searched && sd.searched.length === 2 ? `; searched ${day(sd.searched[0])} to ${day(sd.searched[1])}` : ""}. `
      + "No abstract counts the records a source returned without one: their match is the source's own and is checked again once the abstract is filled in."
      + (!amended ? "" : " On 17 October 2026 the technology row gained the AI-assistance terms and the population row four terms, after a check against known studies the search had missed; the automated sources were re-run with the amended terms, the Scopus and Web of Science exports of 6 October were not.");
  }
}

async function releaseCounts() {
  const ul = document.getElementById("release-counts");
  if (!ul) return;
  try {
    const cfg = await (await fetch(new URL("config.json", DATA), { cache: "no-cache" })).json();
    const u = cfg.units || {};
    const items = [[cfg.n_papers, "papers"], [u.entries, "tasks"], [u.arms, "arms"], [u.outcomes, "outcomes"]].filter(([n]) => n != null);
    ul.innerHTML = items.map(([n, l]) => `<li><b>${fmt(n)}</b> ${l}</li>`).join("") + `<li class="muted">in the current release</li>`;
  } catch (e) { ul.remove(); }
}

// the extraction steps' "More details": one panel under the five cards, filled from the step's <template data-more>
function flowMore() {
  const panel = document.getElementById("flow-more");
  if (!panel) return;
  const btns = [...document.querySelectorAll(".more-btn[data-more]")];
  btns.forEach((b) => b.addEventListener("click", () => {
    const open = b.getAttribute("aria-expanded") === "true";
    btns.forEach((x) => x.setAttribute("aria-expanded", "false"));
    if (open) { panel.hidden = true; return; }
    const t = document.querySelector(`template[data-more="${b.dataset.more}"]`);
    panel.innerHTML = t ? t.innerHTML : "";
    fillCounts(panel);
    panel.hidden = false; b.setAttribute("aria-expanded", "true");
    if (panel.getBoundingClientRect().top > window.innerHeight) panel.scrollIntoView({ behavior: "smooth", block: "nearest" });
  }));
}

document.querySelectorAll(".funnel[data-src]").forEach((root) => funnel(root));
releaseCounts();
flowMore();
