// explore.js — the Exploratory tab (explore.html; the user, 1 and 2 Dec 2026). A visitor asks a question; the service
// (explore_service/, on Google Cloud Run; a developer's machine runs it locally) has a language model write a query, runs
// it on tables exported from this dashboard's own computed rows, has the model write a short answer from the result and
// checks that answer. The page draws what comes back and computes nothing: the answer with its marks, the figure or table
// (charts/query.js), the papers and the passages behind it, and the query itself. None of the dashboard's other figures is
// used here.
// A conversation (the user, 2 Dec 2026): every question and its answer stay on the page as a turn of a thread, the box
// moves below them, and a follow-up ("and for experts only?") is sent with the last four turns (question, selection, query,
// answer text), from which the service's planner works out what it refers to. The service keeps no conversation: the page
// holds it, and a reload or "Start a new conversation" ends it.
// Three data sets (the user, 4 Dec 2026): the experiments, the labour-market studies' findings and the occupational
// exposure measures. The service picks one per question and says which (`dataset`), what a row of the selection and its
// source are called (`words`), and lists the evidence in one shape: a source (a study, a measure) with its items (estimates,
// findings). A service that names no data set answers from the experiments, as before.
import { esc } from "../lib/metalens-dash.js";
import { drawQuery, savePng } from "./charts/query.js";
import { showWaiting } from "./explore/wait.js";

const $ = (s) => document.querySelector(s);
const LOCAL = /^(127\.0\.0\.1|localhost)$/;
const EXAMPLES = ["What does the AI change, by kind of outcome?", "Does AI help beginners more than experts when it comes to speed?", "How often does the AI make the quality of work worse?",
  "Which task types show the largest time savings?", "Has the share of randomised studies changed over the years?"];
// shown as well when the service holds the two other data sets
const EXAMPLES_MORE = { labour_market: "What do studies find about employment since ChatGPT?", exposure: "Which jobs are most exposed to generative AI?" };
const SET_NAME = { experiments: "Experiments", labour_market: "Labour-market studies", exposure: "Exposure measures" };
const plain = (v) => String(v ?? "").replace(/_/g, " ");
const pctText = (v) => (v == null ? "" : `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`);

async function main() {
  const cfg = await fetch(new URL("../data/config.json", import.meta.url), { cache: "no-cache" }).then((r) => r.json()).catch(() => ({}));
  // where the service is: data/config.json explore_api, for the live site. A page served locally takes the local service
  // (explore_service/app.py on port 8787) unless ?api= names another local one, whatever the config says: the deployed
  // service refuses a local page's origin
  const q = new URLSearchParams(location.search).get("api"), local = LOCAL.test(location.hostname);
  const api = q && local && /^http:\/\/(127\.0\.0\.1|localhost):\d+$/.test(q) ? q : local ? "http://127.0.0.1:8787" : cfg.explore_api || null;   // the deployed service answers the live site only
  const msg = $("#ex-msg"), thread = $("#ex-thread"), go = $("#ask-go"), box = $("#q"), fresh = $("#ask-new");
  const say = (html, kind = "note") => { msg.hidden = !html; msg.className = kind; msg.innerHTML = html || ""; };
  // the conversation: what each finished turn was (sent with a follow-up), and a random number that ties its questions together in the log
  const newId = () => { try { return [...crypto.getRandomValues(new Uint8Array(6))].map((b) => b.toString(16).padStart(2, "0")).join(""); } catch (e) { return ""; } };
  let turns = [], threadId = newId();
  let meta = null, pages = new Set();
  if (api) meta = await fetch(`${api}/meta`).then((r) => (r.ok ? r.json() : null)).catch(() => null);
  try { const pr = await fetch(new URL("../papers/pages.json", import.meta.url), { cache: "no-cache" }); if (pr.ok) { const j = await pr.json(); pages = new Set(Array.isArray(j) ? j : Object.keys(j)); } } catch (e) { /* no study pages */ }
  const sets = (meta && meta.datasets) || {};
  $("#status").innerHTML = meta ? `<span>release v${esc(String(meta.release_number ?? ""))} · ${meta.studies} studies · ${meta.estimates.toLocaleString("en")} estimates of people with the AI against people without it</span>`
    + (sets.labour_market ? `<span>${sets.labour_market.studies} labour-market studies · ${sets.labour_market.findings.toLocaleString("en")} findings (preliminary)</span>` : "")
    + (sets.exposure ? `<span>${sets.exposure.measures} exposure measures by occupation</span>` : "") : "";
  $("#ask-note").textContent = meta ? "A language model writes a query and a short answer; the numbers come from the query, run on this review's data. Questions are stored to improve this tool: do not enter personal details."
    : "The question box is not connected: the service that answers questions cannot be reached from this page.";
  box.disabled = go.disabled = !meta;
  const ex = $("#ex-examples .controls");
  // said only when the service that answers holds the two other data sets (it is deployed apart from this page)
  if ((sets.labour_market || sets.exposure) && $("#lede-sets")) $("#lede-sets").textContent = " Questions can be about the experiments, the labour-market studies, or the measures of occupational exposure to AI; each answer says which of the three it comes from.";
  ex.innerHTML = [...EXAMPLES, ...Object.keys(EXAMPLES_MORE).filter((k) => sets[k]).map((k) => EXAMPLES_MORE[k])].map((t) => `<button type="button" class="seg">${esc(t)}</button>`).join("");
  ex.querySelectorAll("button").forEach((b) => { b.disabled = !meta; b.addEventListener("click", () => { box.value = b.textContent; ask(b.textContent); }); });
  // before the first question the examples stand above the box; in a conversation the box asks for a follow-up
  const mode = () => { const on = turns.length > 0; $("#ex-examples").hidden = on || thread.childElementCount > 0; fresh.hidden = !on;
    $("#ask-lab").textContent = on ? "Ask a follow-up" : "Or ask your own"; box.placeholder = on ? "And for experts only?" : "Does the AI save more time for novices than for experts?"; };
  const chips = (host) => host.querySelectorAll("button.seg").forEach((b) => b.addEventListener("click", () => { box.value = b.textContent; ask(b.textContent); }));
  fresh.addEventListener("click", () => { if (busy) return; turns = []; threadId = newId(); thread.innerHTML = ""; box.value = ""; say(""); mode(); $("#explore").scrollIntoView({ behavior: "smooth", block: "start" }); box.focus({ preventScroll: true }); });

  // the bot check, where the service asks for one (Cloudflare Turnstile; the site key is public)
  let token = () => Promise.resolve(null);
  if (meta && meta.bot_check && cfg.explore_turnstile_sitekey) {
    await new Promise((res) => { const s = document.createElement("script"); s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit"; s.onload = res; s.onerror = res; document.head.appendChild(s); });
    const holder = document.createElement("div"); holder.id = "ex-turnstile"; $("#ask").appendChild(holder);
    token = () => new Promise((res) => { if (!window.turnstile) { res(null); return; } holder.innerHTML = ""; window.turnstile.render(holder, { sitekey: cfg.explore_turnstile_sitekey, callback: res, "error-callback": () => res(null) }); });
  }

  let busy = false;
  async function ask(question) {
    question = question.replace(/\s+/g, " ").trim();
    if (!meta || busy || question.length < 3) return null;
    busy = true; go.disabled = box.disabled = fresh.disabled = true; ex.querySelectorAll("button").forEach((b) => { b.disabled = true; }); say("");
    thread.querySelectorAll(".ex-next").forEach((n) => n.remove());      // the suggestions under the turn before belonged to that turn
    const turn = document.createElement("article"); turn.className = "turn";
    turn.innerHTML = `<h2 class="turn-q"><span class="turn-n">${turns.length ? "Follow-up" : "Question"}</span>${esc(question)}</h2>`;
    thread.appendChild(turn); mode(); turn.scrollIntoView({ behavior: "smooth", block: "start" });
    // the bot check comes first: most visitors pass it unseen within a second; when Cloudflare shows its box under the question,
    // the page says so and waits for the tick before it shows the waiting sign (2 Dec 2026)
    const slow = setTimeout(() => say("Checking that a person is asking. If a box appears under the question, please tick it."), 1200);
    const passed = await token(); clearTimeout(slow); say("");
    const done = showWaiting($("#ex-wait"));                         // the small wheel and "Working on your query", with a game to pass the ten seconds
    let data = null;
    try {
      const r = await fetch(`${api}/ask`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ question, turnstile: passed, thread: threadId, history: turns.slice(-4) }) });
      data = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(data.error || `the service answered ${r.status}`);
      done();
      if (!data.answerable) {                                           // the data cannot answer it: said in the thread, with two questions they can
        const cannot = data.cannot || "The data cannot answer this question.";
        turn.insertAdjacentHTML("beforeend", `<p class="note turn-cannot">${esc(cannot)}</p>` + ((data.try_instead || []).length
          ? `<div class="ex-try ex-next"><span class="ctllab">Try instead</span><div class="controls">${data.try_instead.map((t) => `<button type="button" class="seg">${esc(t)}</button>`).join("")}</div></div>` : ""));
        chips(turn); turns.push({ question, cannot });
      } else {
        render(data, turn);
        turns.push({ question, standalone: data.understood || question, dataset: data.dataset || "experiments", where: data.where, sql: data.sql, answer: data.answer ? data.answer.sentences.map((x) => x.text).join(" ") : "" });
      }
      box.value = "";
    } catch (e) { done(); turn.remove(); say(`No answer: ${esc(e.message)}.`, "err"); data = null; }   // the question stays in the box, to ask again
    busy = false; go.disabled = box.disabled = fresh.disabled = false; ex.querySelectorAll("button").forEach((b) => { b.disabled = false; }); mode();
    return data;
  }
  $("#ask").addEventListener("submit", (e) => { e.preventDefault(); ask(box.value); });

  function render(d, turn) {
    const part = (tag, cls) => { const e = document.createElement(tag); e.className = cls; turn.appendChild(e); return e; };
    if (d.understood) part("p", "meta turn-understood").textContent = `Understood as: ${d.understood}`;     // a follow-up, as the planner restated it
    // the data set the answer comes from, and what its rows and their sources are called
    const set = d.dataset || "experiments", w = d.words || { items: "estimates", item: "estimate", sources: "studies", source: "study" };
    const many = (n, one, more) => `${n.toLocaleString("en")} ${n === 1 ? one : more}`;
    if (d.dataset && sets.labour_market) part("p", "meta turn-set").innerHTML = `Answered from: <b>${esc(SET_NAME[set] || set)}</b>${d.status ? ` · ${esc(d.status)}` : ""}`;
    const answer = part("div", "synth ex-answer"), fig = part("div", "card ex-figure"), evid = part("details", "about ex-fold ex-evidence"), how = part("details", "about ex-fold ex-how");
    how.innerHTML = `<summary>How this was computed</summary><div class="how-body"></div>`;
    // 1 · the answer: the model's sentences, each with what it cites; a sentence a check did not confirm is marked with the reason
    const studyOf = new Map(d.evidence.map((s) => [s.rid, s.study]));
    const chip = (id) => { const rid = id.split(":")[0]; if (id === "result" || !studyOf.has(rid)) return ""; return `<button type="button" class="cite${id.includes(":") ? " est" : ""}" data-rid="${esc(rid)}">${esc(studyOf.get(rid))}</button>`; };
    if (d.answer) {
      const t = d.answer.tally;
      answer.innerHTML = `<p class="kicker">Answer</p><p class="text">` + d.answer.sentences.map((s) => `<span class="s${s.flags.length ? " unconfirmed" : ""}">${esc(s.text)}${[...new Set(s.cites)].map(chip).join("")}`
        + (s.flags.length ? ` <span class="flag" role="note">Not confirmed: ${esc(s.flags.join("; "))}.</span>` : "") + `</span>`).join(" ") + `</p>`
        + `<p class="status">Written by a language model (${esc(d.meta.model)}) from the query's result below. Checked: ${t.numbers_ok} of ${t.numbers} numbers are the result's`
        + (t.grounded == null ? `; the grounding check did not run (${esc(t.grounding)})` : `; Google's grounding check supports ${t.grounded} of ${t.sentences} sentences`)
        + (t.flagged ? `. <b>${t.flagged} sentence${t.flagged === 1 ? "" : "s"} not confirmed</b>, marked above.` : ". Nothing is marked.") + `</p>`;
    } else answer.innerHTML = `<p class="kicker">Answer</p><p class="status">No answer was written; the result below stands on its own.</p>`;
    answer.querySelectorAll("button.cite").forEach((b) => b.addEventListener("click", () => showEvidence(new Set([b.dataset.rid]), studyOf.get(b.dataset.rid))));

    // 2 · the figure or table, drawn from the result; a mark lists the estimates behind its row
    const xi = d.columns.findIndex((c) => c.name === d.chart.x), si = d.columns.findIndex((c) => c.name === d.chart.series);
    drawQuery(fig, d, (k) => { const ids = (d.row_evidence || [])[k] || []; if (!ids.length) return;
      showEvidence(new Set(ids.map((x) => x.split(":")[0])), [xi >= 0 ? plain(d.display[k][xi]) : "", si >= 0 ? plain(d.display[k][si]) : ""].filter(Boolean).join(" · "), new Set(ids)); });
    if (d.chart.type !== "table" && fig.querySelector("svg.fig")) {     // the figure as a picture file (the user, 2 Dec 2026)
      const row = document.createElement("div"); row.className = "controls ex-save";
      row.innerHTML = `<button type="button" class="seg">Save the figure as PNG</button>`;
      const b = row.querySelector("button");
      b.addEventListener("click", async () => { b.disabled = true; const t = b.textContent; b.textContent = "Preparing the picture…";
        try { await savePng(fig, d, `release v${meta.release_number ?? ""}`); } catch (e) { console.error(e); say("The picture could not be made in this browser.", "err"); }
        b.disabled = false; b.textContent = t; });
      fig.appendChild(row);
    }
    const p = document.createElement("p"); p.className = "count";
    // a list cut at its last row, or groups the query leaves out: the rows then hold fewer estimates than the selection
    const cut = d.selected.shown != null && d.selected.shown < d.selected.estimates ? ` (the rows shown hold ${d.selected.shown.toLocaleString("en")} of them)` : "";
    p.textContent = `${many(d.selected.estimates, w.item, w.items)} from ${many(d.selected.studies, w.source, w.sources)} ${d.selected.estimates === 1 ? "is" : "are"} in the selection${cut}`
      + (d.chart.type === "table" ? "." : `; hover a mark for its values, click it to list the ${w.sources} behind it.`);
    fig.appendChild(p);

    // 3 · the papers and the evidence
    const quoteOf = (q) => `<blockquote>“${esc(q.text)}${q.text && q.text.length >= 200 ? "…" : ""}”<cite>${esc([q.source, q.page != null ? `p. ${q.page}` : ""].filter(Boolean).join(", "))}</cite></blockquote>`;
    // an item of another data set (a finding, a measure) comes with its line and value written out by the service
    const estLine = (e) => (e.line != null ? `<li><span class="ev-what">${esc(e.line)}</span> <span class="ev-val">${esc(e.value || "")}</span>${(e.passages || []).map(quoteOf).join("")}</li>`
      : `<li><span class="ev-what">${esc(e.measure || "")}${e.task ? ` · ${esc(e.task)}` : ""}${e.subgroup ? ` · ${esc(e.subgroup)}` : ""}${e.horizon ? ` · ${esc(e.horizon)}` : ""}</span> `
      + `<span class="ev-val">${[e.pct != null ? `<b>${pctText(e.pct)}</b> vs the no-AI arm` : "", e.as_reported ? `as reported ${esc(e.as_reported)}` : "", e.direction ? esc(plain(e.direction)) : "", e.p ? `p ${esc(e.p)}` : ""].filter(Boolean).join(" · ")}</span>`
      + (e.passages || []).map((q) => `<blockquote>“${esc(q.text)}${q.text && q.text.length >= 200 ? "…" : ""}”<cite>${esc([q.source, q.page != null ? `p. ${q.page}` : ""].filter(Boolean).join(", "))}</cite></blockquote>`).join("") + `</li>`);
    function showEvidence(rids, label, ids) {
      const list = d.evidence.filter((s) => !rids || rids.has(s.rid)), nEst = d3sum(list, (s) => s.n);
      evid.innerHTML = `<summary>${set === "exposure" ? "The measures" : "Papers and evidence"}: ${many(list.length, w.source, w.sources)}, ${many(nEst, w.item, w.items)}${label ? ` behind “${esc(label)}”` : " behind this result"}</summary>`
        + (rids ? `<p class="meta"><button type="button" class="seg ev-all">Show all ${d.evidence.length} ${esc(w.sources)}</button></p>` : "")
        + `<ul class="ev-studies">` + list.map((s) => {
          const shown = ids ? s.estimates.filter((e) => ids.has(e.est_id)) : s.estimates, es = shown.length ? shown : s.estimates;
          const link = set === "experiments" ? (pages.has(s.rid) ? `<a href="papers/${esc(s.rid)}.html">the study's page</a>` : "")
            : set === "labour_market" ? `<a href="labor_market.html">the Labor Market Impacts page</a>` : `<a href="adoption.html">the Adoption &amp; Exposure page</a>`;
          const doi = s.doi ? ` · <a href="https://doi.org/${esc(String(s.doi).replace(/^https?:\/\/doi\.org\//, ""))}" rel="noopener">DOI</a>` : (s.url && /^https?:\/\//.test(s.url) ? ` · <a href="${esc(s.url)}" rel="noopener">the paper</a>` : "");
          const more = s.n - es.length;
          return `<li><details${rids && list.length <= 3 ? " open" : ""}><summary><b>${esc(s.study)}</b>${s.venue ? ` · ${esc(s.venue)}` : ""} · ${many(s.n, w.item, w.items)}</summary>`
            + `<p class="ev-title">${esc(s.title || "")} ${link}${doi}</p>`
            + `<ul class="ev-est">${es.map(estLine).join("")}</ul>` + (more > 0 && set !== "exposure" ? `<p class="meta">${many(more, `more ${w.item}`, `more ${w.items}`)} of this study ${more === 1 ? "is" : "are"} in the selection; ${set === "experiments" ? "the study's page has them all" : "the Labor Market Impacts page lists them"}.</p>` : "") + `</details></li>`;
        }).join("") + `</ul>` + (set === "exposure" ? "" : `<p class="meta">Passages are cut to 200 characters (publishers' text-mining terms).</p>`);
      const all = evid.querySelector(".ev-all"); if (all) all.addEventListener("click", () => { showEvidence(null); evid.open = true; });
      if (rids) { evid.open = true; evid.scrollIntoView({ behavior: "smooth", block: "nearest" }); }
    }
    const d3sum = (xs, f) => xs.reduce((a, x) => a + f(x), 0);
    evid.open = false; showEvidence(null);

    // 4 · how it was computed: the query itself
    // the query read out in plain words (the model's own reading of what it wrote), then the query itself, which is what ran
    const steps = (d.steps || []).length ? `<p class="meta">The query in plain words:</p><ol class="how-steps">${d.steps.map((t) => `<li>${esc(t)}</li>`).join("")}</ol>` : "";
    how.querySelector(".how-body").innerHTML = `<p>${esc(d.explanation)}</p>${steps}<p class="meta">The selection (which ${esc(w.items)}):</p><pre class="req">${esc(d.where || "")}</pre>`
      + `<p class="meta">The query, as the service ran it (DuckDB):</p><pre class="req">${esc(d.sql || "")}</pre>`
      + `<p class="meta">Run on release ${esc(d.meta.release)} in ${esc(String(d.meta.seconds))} seconds. A language model (${esc(d.meta.model)}) wrote the query${steps ? " and its reading in plain words; the query is what ran" : ""}; the service allows one read-only query over the review's tables and nothing else. `
      + `<code>sel</code> is the selection${set === "experiments" ? "; <code>sel_units</code> counts it once per study and task type" : ""}.</p>`;
    // 5 · what to ask next: the planner's two suggestions, under the newest turn only
    if ((d.follow_ups || []).length) {
      part("div", "ex-try ex-next").innerHTML = `<span class="ctllab">Ask next</span><div class="controls">${d.follow_ups.map((t) => `<button type="button" class="seg">${esc(t)}</button>`).join("")}</div>`;
      chips(turn.querySelector(".ex-next"));
    }
    turn.scrollIntoView({ behavior: "smooth", block: "start" });
  }
  mode();
  window.__explore = { ask, api, meta, turns: () => turns };
}

main().catch((e) => { console.error(e); const m = document.querySelector("#ex-msg"); if (m) { m.hidden = false; m.className = "err"; m.textContent = `The page could not start: ${e.message}`; } });
