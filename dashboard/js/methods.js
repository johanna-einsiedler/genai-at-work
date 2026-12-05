// methods.js — the one screening overview of the two literature reviews (data/screening.json for the experiments,
// data/screening_t3.json for the labour-market studies, both written by scripts/dashboard/screening_flow.py): under each step
// a bar a review, the two on one scale within a step. Also the numbers the page's text quotes (the files' `counts` and `search`, filled into
// [data-n]) and the release counts of the extraction workflow (data/config.json). Every bar has its review's name and its
// counts printed above it, a tooltip and a row in the table view, so nothing rests on colour alone.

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

// the two reviews: the file of each, the key of its counts and of its colour (.t1 blue, .t3 ochre), the prefix of the ids of
// its search tables, and whether its search note carries the sentence on the terms amended on 17 October 2026
const REVIEWS = [
  { key: "t1", name: "Experiments", src: "data/screening.json", search: "search", amended: true },
  { key: "t3", name: "Labor market studies", src: "data/screening_t3.json", search: "lm-search", amended: false },
];
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);

// the overview: the steps and what the reviews share come from the page (<template data-step data-name>, in order; the left
// column), a review's own text for a step from <template data-review data-for>, the counts from the two files (the right
// column). A step a review's file does not have is shown without a bar, with the page's sentence on why.
async function funnel(root) {
  const steps = [...root.querySelectorAll("template[data-step]")].map((t) => ({ id: t.dataset.step, name: t.dataset.name || t.dataset.step, html: t.innerHTML }));
  const own = {};
  root.querySelectorAll("template[data-review]").forEach((t) => { own[`${t.dataset.review}:${t.dataset.for}`] = t.innerHTML; });
  // a review's text for a step it does not have may stand in the line itself, in place of "no such step" (data-inline)
  const inline = new Set([...root.querySelectorAll("template[data-review][data-inline]")].map((t) => `${t.dataset.review}:${t.dataset.for}`));
  const files = await Promise.all(REVIEWS.map(async (r) => {
    try { return await (await fetch(new URL(r.src, document.baseURI), { cache: "no-cache" })).json(); } catch (e) { return null; }
  }));
  if (files.some((f) => !f || !f.stages)) {
    root.innerHTML = `<p class="err">The screening counts could not be loaded.</p>`;
    return;
  }
  const tip = tooltip();
  REVIEWS.forEach((r, j) => { COUNTS[r.key] = { ...(files[j].counts || {}), search: files[j].search || {} }; });
  const stage = (j, id) => files[j].stages.find((s) => s.id === id);
  root.innerHTML = "";
  steps.forEach((st, i) => {
    const row = document.createElement("div");
    row.className = "funnel-step";
    // the scale of the step (the user, 5 Dec 2026): the full width is the larger number of records that enter this step in
    // either review, so that the split into went on and did not go on can be read at every step, and the two reviews
    // against each other within it. On one scale for the whole funnel the bars were slivers from the third step on.
    const top = Math.max(1, ...REVIEWS.map((r, j) => (stage(j, st.id) || {}).in || 0));
    // the right column: the two bars under each other, then one row a review (the user, 5 Dec 2026: everything about the
    // numbers stays at the right, under the bars, and a review's reasons, text and checks stand beside each other in one
    // row, the experiments' row above the labour-market studies' row). A row has two cells: what left at this step, and
    // how the step was run and checked. A review without the step has a line in place of its bar and no row.
    const bars = REVIEWS.map((r, j) => {
      const s = stage(j, st.id);
      if (!s) {
        const k = `${r.key}:${st.id}`, line = inline.has(k);
        return `<div class="funnel-bar absent"><p class="funnel-nums"><span class="sw ${r.key}" aria-hidden="true"></span><span class="who">${esc(r.name)}</span>${line ? own[k].trim() : "no such step"}</p>${line ? "" : own[k] || ""}</div>`;
      }
      const out = s.in - s.kept, word = s.out_word || "excluded";      // a step whose records are set aside, not excluded, says so
      return `<div class="funnel-bar">
          <p class="funnel-nums"><span class="sw ${r.key}" aria-hidden="true"></span><span class="who">${esc(r.name)}</span><b>${fmt(s.kept)}</b> went on of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(0)}%) · ${fmt(out)} ${esc(word)}</p>
          <div class="funnel-track">
            <span class="funnel-seg kept ${r.key}" tabindex="0" style="width:${pct(s.kept, top)}%" data-r="${j}" data-k="kept"></span>${out ? `<span class="funnel-seg out" tabindex="0" style="width:${pct(out, top)}%" data-r="${j}" data-k="out"></span>` : ""}
          </div>
        </div>`;
    }).join("");
    const cols = REVIEWS.map((r, j) => {
      const s = stage(j, st.id), text = own[`${r.key}:${st.id}`] || "";
      if (!s) return "";
      return `<div class="funnel-col">
          <div class="funnel-what"><h4><span class="sw ${r.key}" aria-hidden="true"></span>${esc(r.name)}</h4>
            ${s.out.length ? `<ul class="funnel-reasons">${s.out.map((o) => `<li><b>${fmt(o.n)}</b> ${esc(o.reason)}</li>`).join("")}</ul>` : ""}</div>
          <div class="funnel-how">${s.note ? `<p>${esc(cap(s.note))}.</p>` : ""}${text}</div>
        </div>`;
    }).join("");
    row.innerHTML = `
      <div class="funnel-head">
        <span class="k">${i + 1}</span>
        <div><h3>${esc(st.name)}</h3>${st.html}</div>
      </div>
      <div class="funnel-body">${bars}${cols}</div>`;
    row.querySelectorAll(".funnel-seg").forEach((seg) => {
      const k = seg.dataset.k, r = REVIEWS[+seg.dataset.r], s = stage(+seg.dataset.r, st.id);
      const out = s.in - s.kept, word = s.out_word || "excluded", title = `<div class="ml-title">${esc(st.name)} · ${esc(r.name)}</div>`;
      const html = k === "kept"
        ? `${title}<div class="ml-vals">${fmt(s.kept)} went on <span class="ml-slot">of ${fmt(s.in)} (${pct(s.kept, s.in).toFixed(1)}%)</span></div>${s.note ? `<div class="ml-note">${esc(s.note)}</div>` : ""}`
        : `${title}<div class="ml-vals">${fmt(out)} ${esc(word)} <span class="ml-slot">of ${fmt(s.in)} (${pct(out, s.in).toFixed(1)}%)</span></div>` +
          `<div class="ml-note">${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("\n")}</div>`;
      seg.setAttribute("aria-label", k === "kept" ? `${st.name}, ${r.name}: ${fmt(s.kept)} went on of ${fmt(s.in)}` : `${st.name}, ${r.name}: ${fmt(out)} ${word}`);
      seg.addEventListener("pointermove", (e) => { seg.classList.add("hover"); tip.show(html, e.clientX, e.clientY); });
      seg.addEventListener("pointerleave", () => { seg.classList.remove("hover"); tip.hide(); });
      seg.addEventListener("focus", () => { const b = seg.getBoundingClientRect(); tip.show(html, b.left, b.bottom); });
      seg.addEventListener("blur", () => tip.hide());
    });
    root.appendChild(row);
  });
  REVIEWS.forEach((r, j) => searchDetail(files[j].search || {}, r.search, r.amended));
  fillCounts();
  const table = document.getElementById(root.dataset.table || "funnel-table");
  if (table) {
    const rows = steps.map((st) => {
      const have = REVIEWS.map((r, j) => [r, stage(j, st.id)]);
      return have.map(([r, s], n) => `<tr>${n ? "" : `<td rowspan="${have.length}">${esc(st.name)}</td>`}<td>${esc(r.name)}</td>` + (s
        ? `<td class="n">${fmt(s.in)}</td><td class="n">${fmt(s.kept)}</td><td class="n">${fmt(s.in - s.kept)}</td><td>${s.out.map((o) => `${fmt(o.n)} ${esc(o.reason)}`).join("; ")}</td>`
        : `<td class="n"></td><td class="n"></td><td class="n"></td><td class="muted">no such step in this review</td>`) + `</tr>`).join("");
    }).join("");
    table.innerHTML = `<table><thead><tr><th>Step</th><th>Review</th><th class="n">In</th><th class="n">Went on</th><th class="n">Did not go on</th><th>Reasons</th></tr></thead><tbody>${rows}</tbody></table>` +
      `<p class="meta">Counts as of ${esc(files[0].built)}.</p>`;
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

document.querySelectorAll(".funnel").forEach((root) => funnel(root));
releaseCounts();
flowMore();
