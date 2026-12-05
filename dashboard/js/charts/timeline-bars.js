// Home page: paper counts by category, and over time (all papers per year, then one small panel per category).
// unit "studies" (the Experimental Evidence page, the user, 3 Dec 2026) counts a trial reported in several papers once: the
// study takes the tasks and arms of all its reports, the design of its primary report and the year of its first report.
import { svgIn, widthOf, esc, SLOTS, OTHER } from "./shared.js";
import { code } from "../derive.js";
import { SOC_SHORT } from "./occupations.js";

const d3 = window.d3;
const MIN = 5;   // over time: a category needs this many papers for its own panel; smaller ones are named in a note
// a tooltip on hover, but no box pinned under the chart on click (only the all-papers bars keep that)
// short definitions for the hover box of the Task bars, shortened from team_notes/task_labels.md (task types, then labels)
const TASK_HINTS = {
  bundle: "Several different pieces of work that the study tested together, with a result only for the set as a whole. E.g., consultants' product-development case with ideas, analysis and a written memo scored together; a set of short professional tasks with one combined score.",
  general_work: "A whole job or period of regular work with several activities that are not set in advance and that the study does not separate. E.g., office workers using Microsoft 365 Copilot over six months; freelancers' work on Upwork; teachers' time across their professional tasks.",
  not_a_task: "Entries in which no person does a piece of work with AI: a survey or test, the AI working on its own, how many people use the AI, or a result for a whole market. Shown for completeness; they say nothing about how AI changes a task. E.g., an AI literacy survey; GPT models forecasting prediction markets on their own; VPN use after Italy's ChatGPT ban.",
  thinking_creatively: "Coming up with new ideas, designs or stories, where originality is the aim. E.g., brainstorming product ideas; writing a short story; finding a slogan.",
  writing_editing: "Producing or revising a text, where the text itself is the product. E.g., a cover letter; a press release; summarizing a report.",
  analytical_problem_solving: "Reasoning towards a solution, diagnosis or decision for a stated problem. E.g., a business case; diagnosing a patient from a case history; deciding how much stock to order.",
  programming: "Writing, fixing or reviewing code, where working code is the product. E.g., implementing a feature; fixing a bug; developers' work on GitHub.",
  evaluating_classifying: "Judging given items by sorting, rating, choosing or estimating. E.g., grading essays; screening CVs; categorizing accounting transactions.",
  finding_information: "Looking up or understanding what sources say to answer a question. E.g., searching for a regulation; answering questions about a text.",
  planning: "Arranging steps, time or resources in advance, where the product is a plan. E.g., a lesson plan; an event plan.",
  customer_interaction: "Live, two-way exchanges with customers or other outside parties. E.g., customer support chats; call-centre calls.",
  translation: "Turning text or speech from one language into another. E.g., translating a business text.",
  data_analysis: "Deriving results from data by calculating, modelling or systematically coding it. E.g., a regression; a spreadsheet model; a demand forecast.",
  physical_manual_tasks: "Bodily work, or handling objects and equipment. E.g., food delivery.",
};

// the hover box of the "No clear occupation" bar (soc_major_group = not_applicable; labeling/rules.md)
const NO_OCCUPATION = "Tasks that belong to no particular occupation. The occupation is set based on the kind of work, not based on who performed it, so these are tasks the researchers made up or set for anyone: listing uses for an object, writing a persuasive message, rating texts, students' coursework. A study can have such tasks next to tasks from a real occupation.";
const hoverOnly = (sel) => sel.on("click", null).on("keydown", null).style("cursor", "default");
const yearOf = (p) => String(p.year || p.date || "").slice(0, 4);

export function drawTimelineBars(root, model, { tables, labelOf, studies, tips, unit = "papers", panel = "home-panel" }) {
  const N = unit === "studies" ? { one: "study", many: "studies", One: "Study", Many: "Studies" } : { one: "paper", many: "papers", One: "Paper", Many: "Papers" };
  const papers = unit !== "studies" ? model.papers : [...d3.group(model.papers, (p) => p.study).values()].map((ps) => {
    const primary = ps.find((p) => !p.report) || ps[0], first = ps.map(yearOf).filter(Boolean).sort()[0];
    return { study: primary.study, year: first || primary.year, fields: primary.fields || {}, tasks: ps.flatMap((p) => p.tasks), arms: ps.flatMap((p) => p.arms) };
  });
  // the occupation the work belongs to (SOC major group of the task), on the Experimental Evidence page only, next to Task (the user, 3 Dec 2026)
  const soc = { label: "Occupation (SOC)", of: (p) => [...new Set(p.tasks.map((t) => code(t.get("soc_major_group")) || "not recorded"))],
    name: (k) => (k === "not_applicable" ? "No clear occupation" : k === "not recorded" ? "Not recorded" : SOC_SHORT[k] || labelOf(tables.entries, "soc_major_group", k)), multiple: true,
    note: "Occupations are SOC 2018 major groups, the top level of the US Standard Occupational Classification (two-digit codes, such as 15 for Computer & math). A task is placed based on the kind of work, not based on who performed it. The occupation is a label of its own: the extraction model assigns it to each task from the paper, and it is not derived from the task label." };
  const dims = {
    task: { label: "Task", of: (p) => [...new Set(p.tasks.map((t) => code(t.get("task_label")) || "other"))], name: (k) => labelOf(tables.entries, "task_label", k), multiple: true },
    ...(unit === "studies" ? { soc } : {}),
    design: { label: "Research design", of: (p) => [code((p.fields.research_design || {}).value) || "not recorded"], name: (k) => labelOf(null, "research_design", k, studies), multiple: false },
    role: { label: "AI role", of: (p) => [...new Set(p.arms.filter((a) => a.get("is_baseline") !== true).map((a) => code(a.get("ai_role")) || "none"))], name: (k) => labelOf(tables.arms, "ai_role", k), multiple: true },
    sample: { label: "Participants", of: (p) => [...new Set(p.arms.map((a) => code(a.get("sample_population_type"))).filter(Boolean))], name: (k) => labelOf(tables.arms, "sample_population_type", k), multiple: true },
    expertise: { label: "Expertise", of: (p) => [...new Set(p.arms.map((a) => code(a.get("sample_expertise"))).filter(Boolean))], name: (k) => labelOf(tables.arms, "sample_expertise", k), multiple: true },   // the expertise of the sample (the user, 3 Dec 2026)
  };
  const state = { view: "total", dim: "task", open: false };   // open: the Other bar unfolded into its categories (the user, 5 Dec 2026)
  root.innerHTML = `<div class="controls home-view" aria-label="Chart view"><button class="seg on" data-view="total" aria-pressed="true">All ${N.many}</button><button class="seg" data-view="year" aria-pressed="false">${N.Many} over time</button></div><div class="controls home-dim" aria-label="Group ${N.many} by"></div><div class="home-chart"></div><p class="home-interpretation"></p>`;
  const viewButtons = root.querySelectorAll(".home-view button");
  const dimButtons = root.querySelector(".home-dim");
  dimButtons.innerHTML = `<span class="home-dim-label">Group by</span>` + Object.entries(dims).map(([k, d]) => `<button class="seg${k === state.dim ? " on" : ""}" data-dim="${k}" aria-pressed="${k === state.dim}">${esc(d.label)}</button>`).join("");
  const activate = (buttons, key, value) => buttons.forEach((b) => { const on = b.dataset[key] === value; b.classList.toggle("on", on); b.setAttribute("aria-pressed", String(on)); });
  viewButtons.forEach((b) => b.addEventListener("click", () => { state.view = b.dataset.view; activate(viewButtons, "view", state.view); draw(); }));
  dimButtons.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.dim = b.dataset.dim; state.open = false; activate(dimButtons.querySelectorAll("button"), "dim", state.dim); draw(); }));
  draw();

  function draw() {
    const body = root.querySelector(".home-chart"); body.replaceChildren();
    document.getElementById(panel)?.replaceChildren();   // a pinned box belongs to the chart it came from
    const dim = dims[state.dim], byCategory = new Map();
    for (const p of papers) for (const k of dim.of(p)) {
      if (!byCategory.has(k)) byCategory.set(k, []);
      byCategory.get(k).push(p);
    }
    // Keep categories and colours stable when switching views; fold long tails into Other.
    const ranked = [...byCategory].filter(([k]) => k !== "other").sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0])).map(([k]) => k);
    const fold = (limit, only) => {
      const keep = only || ranked.slice(0, limit);
      const cats = [...keep, ...([...byCategory.keys()].some((k) => !keep.includes(k)) ? ["other"] : [])];
      const grouped = new Map(cats.map((k) => [k, new Set()]));
      for (const [k, ps] of byCategory) for (const p of ps) grouped.get(keep.includes(k) ? k : "other").add(p);
      return { cats, groups: new Map([...grouped].map(([k, ps]) => [k, [...ps]])) };
    };
    const named = ranked.slice(0, SLOTS.length);
    const { cats: categories, groups } = fold(SLOTS.length);
    if (!categories.length) { body.textContent = `No ${N.many} are available for this view.`; return; }
    const nameOf = (k) => k === "other" ? "Other" : dim.name(k);
    const colourOf = (k) => k === "other" ? OTHER : SLOTS[named.indexOf(k)];
    // the categories folded into the Other bar, largest first, for its hover box
    const folded = [...byCategory].filter(([k]) => k === "other" || !categories.includes(k))
      .sort((a, b) => b[1].length - a[1].length || a[0].localeCompare(b[0])).map(([k, ps]) => ({ label: nameOf(k), value: ps.length }));
    const hintOf = (k) => (state.dim === "task" ? TASK_HINTS[k] : state.dim === "soc" && k === "not_applicable" ? NO_OCCUPATION : undefined);
    // a click on the Other bar unfolds it: every category it holds gets a bar of its own, in the grey of Other, after the
    // named ones; a category the data itself calls "other" comes last
    const canOpen = folded.length >= 2;
    if (state.view === "total" && state.open && canOpen) {
      const rest = [...byCategory.keys()].filter((k) => !named.includes(k))
        .sort((a, b) => (a === "other") - (b === "other") || byCategory.get(b).length - byCategory.get(a).length || a.localeCompare(b));
      drawTotals(body, [...named, ...rest], byCategory, nameOf, (k) => (named.includes(k) ? colourOf(k) : OTHER), [], hintOf, false);
      const back = document.createElement("button");
      back.type = "button"; back.className = "more-btn home-fold"; back.setAttribute("aria-expanded", "true");
      back.textContent = `Fold the ${rest.length} smaller categories into Other`;
      back.addEventListener("click", () => { state.open = false; draw(); });
      body.appendChild(back);
    } else if (state.view === "total") drawTotals(body, categories, groups, nameOf, colourOf, folded, hintOf, canOpen);
    else {
      // categories with at least MIN papers get a panel; the rest are named in a line under the grid
      const big = named.filter((k) => byCategory.get(k).length >= MIN);
      const f = fold(0, big);
      drawYearTotals(body, f.cats, f.groups, (k) => k === "other" ? "Smaller categories" : nameOf(k), dim);
      if (big.length) drawMultiples(body, big, f.groups, nameOf, colourOf);
      const small = [...byCategory.keys()].filter((k) => !big.includes(k));
      if (small.length) {
        const shown = small.filter((k) => k !== "other").sort((a, b) => byCategory.get(b).length - byCategory.get(a).length || a.localeCompare(b));
        const list = shown.slice(0, 4).map((k) => `${nameOf(k)} (${byCategory.get(k).length})`);
        const rest = small.length - list.length;
        const note = document.createElement("p"); note.className = "multiples-note";
        note.textContent = `Not shown as panels: ${f.groups.get("other").length} ${N.many} in ${small.length} smaller ${small.length === 1 ? "category" : "categories"} with fewer than ${MIN} ${N.many} each${list.length ? `, such as ${list.join(", ")}${rest > 0 ? ` and ${rest} more` : ""}` : ""}.`;
        body.appendChild(note);
      }
    }
    const interpretation = root.querySelector(".home-interpretation");
    if (state.view === "total") {
      interpretation.textContent = (dim.multiple ? `A ${N.one} can appear in several categories, so the bars do not add up to the ${N.one} total.` : `Each ${N.one} appears in one design category.`) + (dim.note ? ` ${dim.note}` : "");
    } else {
      const byYear = d3.rollups(papers.filter((p) => yearOf(p)), (v) => v.length, yearOf).sort((a, b) => a[0].localeCompare(b[0]));
      const first = byYear[0], last = byYear[byYear.length - 1];
      interpretation.textContent = `The sample contains ${first[1]} ${N.many} published in ${first[0]} and ${last[1]} in ${last[0]}. Each panel counts the ${N.many} in one category per year, all on the same scale.${dim.multiple ? ` ${N.Many} can appear in more than one category.` : ""}` + (dim.note ? ` ${dim.note}` : "");
    }
  }

  function drawTotals(body, categories, groups, nameOf, colourOf, folded, hintOf, canOpen) {
    const W = Math.min(980, widthOf(body)), left = Math.min(220, Math.max(125, W * .29)), right = 42, top = 12, rowH = 31, bottom = 32;
    const H = top + categories.length * rowH + bottom;
    const svg = svgIn(body, W, H, `${N.Many} by category, all years`);
    const max = d3.max(categories, (k) => groups.get(k).length) || 1;
    const x = d3.scaleLinear().domain([0, max]).nice().range([left, W - right]);
    const y = d3.scaleBand().domain(categories).range([top, H - bottom]).padding(.25);
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(5)).join("line").attr("x1", x).attr("x2", x).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format("d")));
    const opens = (k) => canOpen && k === "other";
    const open = () => { tips.hide?.(); state.open = true; draw(); };
    svg.append("g").selectAll("text").data(categories).join("text").attr("class", "rowlabel").attr("x", 4).attr("y", (k) => y(k) + y.bandwidth() / 2 + 4).text((k) => (opens(k) ? `${nameOf(k)} \u25B8` : nameOf(k)))
      .filter(opens).style("cursor", "pointer").attr("tabindex", 0).attr("role", "button").attr("aria-label", `Other: show the ${folded.length} categories behind it`)
      .on("click", open).on("keydown", (ev) => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); open(); } });
    svg.selectAll("text.rowlabel")
      .each(function () { const t = d3.select(this); let s = t.text(); while (this.getComputedTextLength() > left - 12 && s.length > 6) { s = s.slice(0, -4); t.text(s + "…"); } });
    const bars = svg.append("g").selectAll("rect").data(categories).join("rect").attr("class", "mark")
      .attr("x", x(0)).attr("y", y).attr("width", (k) => x(groups.get(k).length) - x(0)).attr("height", y.bandwidth()).attr("fill", colourOf).style("stroke", "none");
    svg.append("g").selectAll("text").data(categories).join("text").attr("class", "label").attr("x", (k) => x(groups.get(k).length) + 6).attr("y", (k) => y(k) + y.bandwidth() / 2 + 4).text((k) => groups.get(k).length);
    hoverOnly(tips.mark(bars, (k) => {
      const n = groups.get(k).length, values = [{ label: N.many, value: n }];
      if (k !== "other" || folded.length < 2) return { title: nameOf(k), values, note: hintOf(k) };
      const sum = d3.sum(folded, (f) => f.value);
      return { title: `Other: ${folded.length} smaller categories`, values: [...values, ...folded],
        note: (sum > n ? `A ${N.one} can be in several of these categories, so they add up to ${sum}, more than ${n}. ` : "") + "Click the bar to show each category." };
    }));
    bars.filter(opens).style("cursor", "pointer").on("click", open);
  }

  // Over time, first: all papers per year, no grouping.
  function drawYearTotals(body, cats, groups, nameOf, dim) {
    const years = [...new Set(papers.map(yearOf).filter(Boolean))].sort();
    const data = years.map((year) => ({ year, n: papers.filter((p) => yearOf(p) === year).length }));
    const head = document.createElement("div"); head.className = "multiples-head"; head.textContent = `All ${N.many} (${papers.length})`; body.appendChild(head);
    const W = Math.min(980, widthOf(body)), left = 8, right = 8, top = 20, bottom = 26, H = 190;
    const svg = svgIn(body, W, H, `All ${N.many} by publication year`);
    const x = d3.scaleBand().domain(years).range([left, W - right]).padding(.3);
    const y = d3.scaleLinear().domain([0, d3.max(data, (d) => d.n) || 1]).range([H - bottom, top]);
    svg.append("line").attr("class", "baseline").attr("x1", left).attr("x2", W - right).attr("y1", H - bottom).attr("y2", H - bottom);
    const bars = svg.append("g").selectAll("rect").data(data).join("rect").attr("class", "mark")
      .attr("x", (d) => x(d.year)).attr("width", x.bandwidth()).attr("y", (d) => y(d.n)).attr("height", (d) => y(0) - y(d.n)).attr("fill", "var(--c1)").style("stroke", "none");
    svg.append("g").selectAll("text").data(data).join("text").attr("class", "label").attr("text-anchor", "middle")
      .attr("x", (d) => x(d.year) + x.bandwidth() / 2).attr("y", (d) => y(d.n) - 5).text((d) => d.n);
    svg.append("g").selectAll("text").data(years).join("text").attr("class", "axislabel").attr("text-anchor", "middle")
      .attr("x", (yr) => x(yr) + x.bandwidth() / 2).attr("y", H - 7).text((yr) => yr);
    // the hover lists each category's number of papers that year, for the current Group by
    const shares = (year, n) => cats.map((k) => ({ k, c: groups.get(k).filter((p) => yearOf(p) === year).length })).filter((e) => e.c > 0)
      .sort((a, b) => (a.k === "other") - (b.k === "other") || b.c - a.c)
      .map((e) => `${nameOf(e.k)}: ${e.c}`);
    // the year and total are on the chart already, so the hover shows only the breakdown
    tips.mark(bars, (d) => ({ title: "", values: [],
      note: `By ${dim.label.toLowerCase()}:\n${shares(d.year, d.n).join("\n")}${dim.multiple ? `\nA ${N.one} can be in several categories, so the numbers can add up to more than the total.` : ""}` }));
    bars.attr("aria-label", (d) => `${d.year}: ${d.n} ${N.many}`);
    const sub = document.createElement("div"); sub.className = "multiples-head"; sub.textContent = "By category"; body.appendChild(sub);
  }

  // Over time, then: one small panel per category, papers per year, all panels on one y scale.
  function drawMultiples(body, categories, groups, nameOf, colourOf) {
    const years = [...new Set(papers.map(yearOf).filter(Boolean))].sort();
    const countOf = (k, year) => groups.get(k).filter((p) => yearOf(p) === year).length;
    const max = d3.max(categories, (k) => d3.max(years, (y) => countOf(k, y))) || 1;
    const grid = document.createElement("div"); grid.className = "multiples"; body.appendChild(grid);
    const W = 240, H = 150, left = 8, right = 8, top = 18, bottom = 24;
    for (const k of categories) {
      const panel = document.createElement("div"); panel.className = "multiple";
      panel.innerHTML = `<div class="multiple-title"><span class="sw" style="background:${colourOf(k)}"></span><span class="multiple-name" title="${esc(nameOf(k))}">${esc(nameOf(k))}</span><span class="multiple-n">${groups.get(k).length}</span></div>`;
      grid.appendChild(panel);
      const svg = svgIn(panel, W, H, `${nameOf(k)}: ${N.many} by publication year`);
      const x = d3.scaleBand().domain(years).range([left, W - right]).padding(.22);
      const y = d3.scaleLinear().domain([0, max]).range([H - bottom, top]);
      svg.append("line").attr("class", "baseline").attr("x1", left).attr("x2", W - right).attr("y1", H - bottom).attr("y2", H - bottom);
      const data = years.map((year) => ({ year, k, n: countOf(k, year) }));
      const bars = svg.append("g").selectAll("rect").data(data).join("rect").attr("class", "mark")
        .attr("x", (d) => x(d.year)).attr("width", x.bandwidth()).attr("y", (d) => y(d.n)).attr("height", (d) => y(0) - y(d.n)).attr("fill", colourOf(k)).style("stroke", "none");
      svg.append("g").selectAll("text").data(data).join("text").attr("class", "label").attr("text-anchor", "middle")
        .attr("x", (d) => x(d.year) + x.bandwidth() / 2).attr("y", (d) => y(d.n) - 4).text((d) => d.n || "");
      svg.append("g").selectAll("text").data(years).join("text").attr("class", "axislabel").attr("text-anchor", "middle")
        .attr("x", (yr) => x(yr) + x.bandwidth() / 2).attr("y", H - 6).text((yr) => yr);
      hoverOnly(tips.mark(bars, (d) => ({ title: `${d.year} · ${nameOf(k)}`, values: [{ label: N.many, value: d.n }] })));
    }
  }
}
