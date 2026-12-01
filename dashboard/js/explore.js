// explore.js — the Exploratory tab (explore.html; the user, 1 Dec 2026). A question becomes a request (explore/spec.js): the
// examples below carry theirs, a typed question gets one from the planner behind the proxy (explore/api.js, when one is
// configured). The page checks the request, computes it with its own rules (calc/explore.js) and draws it with its own
// figures (charts/explore.js). No number on this page comes from a language model.
import { createTips, esc, day } from "../lib/metalens-dash.js";
import { loadAll, statusLine } from "./load.js";
import { colourScale, tidyAbout } from "./charts/shared.js";
import { fieldsOf, valuesOf, validate, inWords } from "./explore/spec.js";
import { runRequest, ROWS, MEASURES } from "./calc/explore.js";
import { drawExplore } from "./charts/explore.js";
import { traceHint, tapNearest } from "./trace.js";
import { apiBase, plan, write } from "./explore/api.js";
import { checkAnswer } from "./explore/check.js";
import { drawAnswer } from "./explore/write.js";

const $ = (s) => document.querySelector(s);

// questions the building blocks answer, each with its request; the first two are figures of the analysis page, so their
// numbers must be that page's (scripts/dashboard/snapshot.py compares them)
export const EXAMPLES = [
  { q: "What does the AI change, by kind of outcome?", request: { measure: "percent", group_by: "outcome_kind" } },
  { q: "In how many studies does the AI save time?", request: { measure: "direction", outcome: "productivity_time", group_by: "task_label" } },
  { q: "Is the time saved different for experts and novices?", request: { measure: "percent", outcome: "productivity_time", group_by: "sample_expertise" } },
  { q: "Does output quality improve more in randomised studies?", request: { measure: "direction", outcome: "productivity_quality", group_by: "research_design" } },
  { q: "How many studies were preregistered?", request: { measure: "studies", group_by: "preregistered" } },
  { q: "Time saved when the AI acts as an agent", request: { measure: "percent", outcome: "productivity_time", where: [{ field: "is_agentic", in: ["agentic"] }], group_by: "task_label" } },
];

async function main() {
  const ctx = await loadAll();
  const { release, meta, tables, model, labelOf } = ctx;
  const { cred, rel, ds, dsUrl } = statusLine(ctx);
  $("#status").innerHTML = `<span class="badge ${esc(cred.tier || "")}">${esc(cred.label || "extracted by a model")}</span>
    <span>release v${rel.number}${rel.created_at ? ` · ${esc(day(rel.created_at))}` : ""} · ${meta.n_papers} papers</span>
    ${dsUrl ? `<a href="${esc(dsUrl)}">the dataset on Metalens</a>` : ""}`;
  const F = fieldsOf(ctx), values = valuesOf(model, F);
  const colour = colourScale(model.rows.filter((d) => d.role !== "reference").map((d) => d.taskLabel || "other"));
  const taskLabel = (k) => labelOf(tables.entries, "task_label", k);
  const tips = createTips({ release, panel: "#ex-panel" });
  const fig = $("#ex-figure"), how = $("#ex-how"), msg = $("#ex-msg"), answer = $("#ex-answer");
  let pages = new Set();
  try { const pr = await fetch(new URL("../papers/pages.json", import.meta.url), { cache: "no-cache" }); if (pr.ok) { const j = await pr.json(); pages = new Set(Array.isArray(j) ? j : Object.keys(j)); } } catch (e) { /* no study pages */ }
  const say = (text, kind = "err") => { msg.hidden = !text; msg.className = kind; msg.textContent = text || ""; };

  // a request, checked, computed and drawn; returns what the figure registered (its paragraph and numbers), or null
  function show(question, request) {
    const v = validate(request, F, values);
    answer.hidden = true; answer.innerHTML = "";
    if (!v.ok) { fig.hidden = how.hidden = true; say(`This request cannot be computed: ${v.errors.join("; ")}.`); return null; }
    say("");
    const result = runRequest(model, v.request, F);
    fig.hidden = false;
    const out = drawExplore(fig, model, result, { tips, tables, colour, F, taskLabel });
    how.hidden = false;
    how.querySelector(".how-body").innerHTML = (question ? `<p class="meta">Question: ${esc(question)}</p>` : "")
      + `<p>${esc(inWords(v.request, F))}</p><ul>${result.notes.map((n) => `<li>${esc(n)}</li>`).join("")}</ul>`
      + `<p class="meta">The request, as the page ran it:</p><pre class="req">${esc(JSON.stringify(v.request, null, 1))}</pre>`
      + `<p class="meta">Computed in your browser from release v${esc(String(rel.number))} of the dataset${rel.content_sha ? ` (sha256 ${esc(rel.content_sha.slice(0, 12))})` : ""}; no language model computed or wrote any number above.</p>`;
    tidyAbout(fig);
    return { request: v.request, result, registered: out, shows: `${inWords(v.request, F)} ${result.notes.join(" ")}` };
  }

  // the model's answer under a figure: written from what the figure registered, checked by the page, shown with its marks
  let turn = 0;
  async function answerFor(question, shown) {
    if (!api || !shown || !shown.registered) return null;
    const mine = ++turn, reg = shown.registered;
    answer.hidden = false; answer.innerHTML = `<p class="kicker">The model's answer</p><p class="status">Writing…</p>`;
    try {
      const ans = await write(api, { question, shows: shown.shows, text: reg.html.replace(/<[^>]+>/g, ""), data: reg.data });
      if (mine !== turn) return null;                                 // another question was asked meanwhile
      const checked = checkAnswer(ans.sentences, { text: reg.html.replace(/<[^>]+>/g, ""), data: reg.data }, shown.shows);
      drawAnswer(answer, checked, { model, tables, tips, pages, meta: ans });
      return checked;
    } catch (e) {
      if (mine === turn) answer.innerHTML = `<p class="kicker">The model's answer</p><p class="status">No answer was written (${esc(e.message)}); the figure and its paragraph stand on their own.</p>`;
      return null;
    }
  }

  const exBox = $("#ex-examples .controls");
  exBox.innerHTML = EXAMPLES.map((e, i) => `<button type="button" class="seg" data-i="${i}">${esc(e.q)}</button>`).join("");
  exBox.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
    exBox.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b));
    const e = EXAMPLES[+b.dataset.i]; $("#q").value = e.q; const shown = show(e.q, e.request);
    fig.scrollIntoView({ behavior: "smooth", block: "nearest" });
    answerFor(e.q, shown);
  }));
  // the question box: connected once a proxy is configured (data/config.json explore_api); until then the examples
  const api = apiBase(ctx.cfg);
  $("#ask-note").textContent = api ? "A language model turns your question into a request; the page computes the figure. Questions are stored to improve this tool: do not enter personal details."
    : "The question box is not connected in this build. Choose one of the questions below; each is computed live from the data.";
  $("#q").disabled = !api; $("#ask-go").disabled = !api;
  // a typed question: the planner returns a request or says what the data lack; a request the page cannot compute goes back
  // once with the reasons
  let busy = false;
  async function ask(question) {
    question = question.replace(/\s+/g, " ").trim();
    if (!api || busy || question.length < 3) return null;
    busy = true; $("#ask-go").disabled = true; exBox.querySelectorAll("button").forEach((x) => x.classList.remove("on"));
    say("Reading the question…", "note");
    let out = null;
    try {
      let ans = await plan(api, question);
      if (ans.answerable) {
        const v = validate(ans.request, F, values);
        if (!v.ok) ans = await plan(api, question, { previous: ans.request, errors: v.errors });
      }
      if (!ans.answerable) {
        fig.hidden = how.hidden = answer.hidden = true;
        msg.hidden = false; msg.className = "note";
        msg.innerHTML = esc(ans.cannot || "The data cannot answer this question.") + ((ans.try_instead || []).length ? " Try instead: " + ans.try_instead.map((t) => `<button type="button" class="seg try">${esc(t)}</button>`).join(" ") : "");
        msg.querySelectorAll("button.try").forEach((b) => b.addEventListener("click", () => { $("#q").value = b.textContent; ask(b.textContent); }));
        out = { answerable: false, cannot: ans.cannot };
      } else {
        out = show(question, ans.request);
        if (out) { fig.scrollIntoView({ behavior: "smooth", block: "nearest" }); out.answer = await answerFor(question, out); }
      }
    } catch (e) { say(`The question could not be read: ${e.message}.`); }
    busy = false; $("#ask-go").disabled = false;
    return out;
  }
  $("#ask").addEventListener("submit", (e) => { e.preventDefault(); ask($("#q").value); });

  // the pinned passage: beside the figure on a wide screen, under it on a narrow one (as on the analysis page)
  const side = $("#ex-panel"), narrow = () => window.matchMedia("(max-width: 900px)").matches;
  new MutationObserver(() => {
    document.body.classList.toggle("side-open", side.childElementCount > 0);
    if (narrow() && side.childElementCount && fig.nextElementSibling !== side) { fig.after(side); side.scrollIntoView({ behavior: "smooth", block: "nearest" }); }
  }).observe(side, { childList: true });

  $("#foot").innerHTML = `Built on release v${rel.number} of “${esc(ds.title || ctx.cfg.release)}” with D3 and the Metalens dev kit.`;
  traceHint($("#ex-figure")); tapNearest($("main"));
  window.__model = model;
  // what a request may name, as plain data: scripts/dashboard/explore_prompt.py reads it to build the planner's prompt
  const dictionary = () => ({ release: ctx.cfg.release, n_studies: model.papers.length, rows: Object.keys(ROWS), measures: MEASURES, examples: EXAMPLES,
    fields: Object.fromEntries(Object.entries(F).map(([k, f]) => [k, { label: f.label, level: f.level, values: values[k] }])) });
  window.__explore = { F, values, show, ask, examples: EXAMPLES, dictionary };     // for the headless checks (snapshot.py), the prompt build and the console
}

main().catch((e) => { console.error(e); $("#status").innerHTML = `<span class="err">Could not load the release: ${esc(e.message)}.</span>`; });
