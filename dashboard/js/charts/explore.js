// explore.js — the figure of the Exploratory tab (the user, 1 Dec 2026): the result of a request (../calc/explore.js) drawn
// with the page's own parts, so that it looks and behaves like every other figure: the percent strip or forest (percent.js,
// forest.js), the diverging bars of the direction figure (direction.js), bars of counts; a legend, a paragraph computed from
// the rows drawn, the count line, a table twin, and every mark traceable to its passage. The paragraph and the numbers behind
// it are registered under "explore.result" (shared.js findings), which is what a writer is given and checked against.
import { block, legend, countLine, findings, describeCount, pctText, esc, lc, andList, ridOf, rowOut, estId, round1, unitLabels, svgIn, widthOf, summarizeList } from "./shared.js";
import { drawPanel } from "./percent.js";
import { drawForest } from "./forest.js";
import { drawDiverging, DIR } from "./direction.js";
import { directionOf, nStudies } from "../calc/common.js";
import { ALL } from "../calc/explore.js";

const d3 = window.d3;
const stud = (n) => `${n} stud${n === 1 ? "y" : "ies"}`;
const MAX_ROWS = 40;                                              // the rows a writer is given, at most
const DIR_WORD = { improved: "better (p < 0.05)", null: "no clear or mixed effect", worse: "worse (p < 0.05)" };

// the conditions of a request in words: ", where research design is field RCT or online RCT"
export const whereWords = (req, F) => {
  const parts = (req.where || []).map((w) => `${lc(F[w.field].label)} is ${w.in.map((v) => lc(F[w.field].name(v))).join(" or ")}`);
  return parts.length ? `, where ${parts.join(" and ")}` : "";
};

function groupTable(result, name, cols) {
  return `<details class="table"><summary>The ${result.groups.length} group${result.groups.length === 1 ? "" : "s"} as a table</summary><div class="tablewrap"><table><thead><tr><th>Group</th>${cols.map((c) => `<th>${esc(c[0])}</th>`).join("")}</tr></thead><tbody>`
    + result.groups.map((g) => `<tr><td>${esc(name(g.key))}</td>${cols.map((c) => `<td class="n">${esc(c[1](g))}</td>`).join("")}</tr>`).join("") + "</tbody></table></div></details>";
}

// bars of counts, one per group, in the page's style
function drawBars(body, groups, { label, tips, describe, unit }) {
  const W = Math.min(760, widthOf(body)), left = Math.min(260, Math.max(130, W * 0.34)), right = 44, top = 6, rowH = 30, bottom = 30;
  const H = top + bottom + groups.length * rowH;
  const svg = svgIn(body, W, H, `number of ${unit} per group`);
  const x = d3.scaleLinear().domain([0, d3.max(groups, (g) => g.studies) || 1]).nice().range([left, W - right]);
  const ticks = x.ticks(5).filter(Number.isInteger);
  svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat(d3.format("d")).tickSize(4));
  svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 2).attr("text-anchor", "end").text(`${unit} →`);
  svg.append("g").selectAll("text").data(groups).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (g, i) => top + i * rowH + rowH / 2 + 4)
    .each(function (g) { let base = label(g.key); const t = d3.select(this).text(base); while (this.getComputedTextLength() > left - 12 && base.length > 6) { base = base.slice(0, -4); t.text(base + "…"); } });
  const rects = svg.append("g").selectAll("rect").data(groups).join("rect").attr("class", "mark").attr("x", x(0)).attr("y", (g, i) => top + i * rowH + 6)
    .attr("width", (g) => Math.max(1, x(g.studies) - x(0))).attr("height", rowH - 12).attr("rx", 2).attr("fill", "var(--c1)");
  svg.append("g").selectAll("text").data(groups).join("text").attr("class", "axistitle").attr("x", (g) => x(g.studies) + 5).attr("y", (g, i) => top + i * rowH + rowH / 2 + 4).text((g) => g.studies);
  if (tips && describe) tips.mark(rects, describe);
}

// opts: { tips, tables, colour, F (explore/spec.js fieldsOf), taskLabel(code) }. Returns what was registered, or null.
export function drawExplore(root, model, result, opts) {
  const { tips, tables, colour, F, taskLabel } = opts;
  const req = result.request, t = result.totals, rid = ridOf(model);
  const by = req.group_by ? F[req.group_by] : null;
  const name = (k) => (k === ALL ? "All studies" : by ? by.name(k) : String(k));
  const kindName = result.kind ? F.outcome_kind.name(result.kind) : null, ofKind = kindName ? ` of ${lc(kindName)}` : "";
  const where = whereWords(req, F), byWords = by ? `, by ${lc(by.label)}` : "";
  const what = result.mode === "main" ? "headline estimates" : result.mode === "estimates" ? "main-specification estimates" : "estimates";
  const title = req.title || (result.measure === "percent" ? `${kindName ? `${kindName}: change` : "Change"} against the reference arm, in percent${byWords}`
    : result.measure === "direction" ? `Studies finding a positive or negative effect · ${lc(kindName)}${byWords}`
      : `Number of studies${kindName ? ` with an estimate${ofKind}` : ""}${byWords}`);
  root.innerHTML = "";
  if (!result.rows.length) {
    block(root, title).innerHTML = `<p class="muted small">No estimate in the data matches this request${esc(where)}.</p>`;
    findings(root, "Nothing in the data matches this request.", { key: "explore.result", data: { request: req, measure: result.measure, nothing: true } });
    return null;
  }
  const base = { request: req, measure: result.measure, kind: result.kind, kind_label: kindName, estimates_used: what, filter: where.replace(/^, where /, "") || null,
    grouped_by: by ? by.label : null, rules: result.notes };
  let html, data;

  if (result.measure === "percent") {
    const caption = "Each dot is one estimate: the AI arm's change against the reference arm in percent, positive when the AI arm did better. The axis is compressed beyond ±10% so that a few very large changes do not flatten the rest. "
      + (result.mode === "main" ? "One line per study and task type; the thin line through a dot is the confidence interval where the paper reports one. " : "") + "Nothing is pooled.";
    const o = { yKey: result.groupOf, yLabel: name, colour, tips, tables, title, caption, axisTitle: "% change vs the reference arm →" };
    if (req.chart === "table") block(root, title, caption).insertAdjacentHTML("beforeend", groupTable(result, name, [["Estimates", (g) => g.estimates], ["Studies", (g) => g.studies], ["Median change", (g) => pctText(g.median)], ["AI arm better", (g) => `${g.favour} of ${g.estimates}`]]).replace("<details class=\"table\">", "<details class=\"table\" open>"));
    else if (result.mode === "main" && result.rows.length <= 160) drawForest(root, result.rows, { ...o, taskTypeLabel: taskLabel });
    else drawPanel(root, result.rows, "pct", o);
    if (req.chart !== "table") legend(root, colour.keys.map((k) => ({ label: k === "other" ? "other" : (taskLabel(k) || k), colour: colour.of(k), round: true })));
    const meds = result.groups.slice(0, 4).map((g) => `${pctText(g.median)} for ${lc(name(g.key))} (${stud(g.studies)})`);
    html = `The AI arm did better in <b>${t.favour} of the ${t.estimates}</b> ${what}${ofKind}${esc(where)} on the percent scale, from ${stud(t.studies)}.`
      + (by && result.groups.length > 1 ? ` By ${lc(by.label)}, the median change is ${andList(meds)}.` : ` The median change is ${pctText(t.median)}.`)
      + " These are medians of the estimates as the papers report them, not pooled effects.";
    data = { ...base, estimates: t.estimates, studies: t.studies, favour_ai: t.favour, median_pct: round1(t.median),
      groups: result.groups.map((g) => ({ key: g.key, label: name(g.key), estimates: g.estimates, studies: g.studies, median_pct: round1(g.median), favour_ai: g.favour })),
      rows: result.rows.slice(0, MAX_ROWS).map((d) => ({ ...rowOut(d, rid(d)), group: name(result.groupOf(d)) })), rows_listed: Math.min(MAX_ROWS, result.rows.length) };
    countLine(root, `${t.estimates} ${what}${ofKind} on the percent scale, from ${stud(t.studies)}.`);
  } else if (result.measure === "direction") {
    const caption = "One unit per study and task type" + (by && req.group_by !== "task_label" ? ` and ${lc(by.label)}` : "") + ": significantly worse to the left of zero, significantly better to the right, no clear or mixed effect across it (p < 0.05). "
      + "A unit is better when every tested estimate of it is significantly better, worse when every one is significantly worse. Units without a test are not drawn.";
    const body = block(root, title, caption);
    const units = result.rows.map(unitLabels);
    if (req.chart === "table") body.insertAdjacentHTML("beforeend", groupTable(result, name, [["Units", (g) => g.units], ["Studies", (g) => g.studies], ["Better", (g) => g.better], ["No clear effect", (g) => g.unclear], ["Worse", (g) => g.worse]]).replace("<details class=\"table\">", "<details class=\"table\" open>"));
    else {
      legend(body, ["improved", "null", "worse"].map((k) => ({ label: DIR[k].study || DIR[k].label, colour: DIR[k].one })));
      drawDiverging(body, result.groups.map((g) => [g.key, g.rows]), {
        title, tips, unit: "studies", label: name,
        sub: (k, rs, w) => { const ns = nStudies(rs); return w < 190 ? `${ns} st. · ${rs.length} units` : `${stud(ns)} · ${rs.length} unit${rs.length === 1 ? "" : "s"}`; },
        describe: (s) => {
          const papers = [...new Set(s.items.map((d) => d.study))], pct = Math.round((100 * s.items.length) / s.total), pctItems = s.items.filter((d) => d.pct), parts = [];
          const tasks = summarizeList(s.items.map((d) => d.taskName), 6); if (tasks) parts.push(`Tasks included: ${tasks}`);
          if (pctItems.length) parts.push(`Range on % scale (${stud(nStudies(pctItems))}): ${pctText(d3.min(pctItems, (d) => d.pct.v))} to ${pctText(d3.max(pctItems, (d) => d.pct.v))}`);
          parts.push(`Studies: ${summarizeList(papers, 6)}`);
          const d = describeCount(`${name(s.k)} · ${DIR[s.dir].label}`, "units", `${s.items.length} (${pct}%)`, papers, s.items.slice(0, 3).map((it) => ({ unit: "results", row: it.i })), [{ column: "measure", label: "Outcome", value: null }]);
          d.values = [{ label: "units", value: `${s.items.length} (${pct}%)` }, { label: "studies", value: papers.length }]; d.note = parts.join("\n");
          return d;
        },
      });
    }
    const share = result.groups.filter((g) => g.units >= 3 && g.key !== "other").map((g) => ({ g, s: g.better / g.units })).sort((a, b) => b.s - a.s || b.g.units - a.g.units);
    const a = share[0], b = share[share.length - 1];
    html = `Of the <b>${t.units} study × task-type units</b>${ofKind} from ${stud(t.studies)} that report a test${esc(where)}, <b>${t.better}</b> show the AI arm significantly better (p < 0.05), <b>${t.worse}</b> significantly worse and <b>${t.unclear}</b> no clear or mixed effect. ${t.no_test} more report no test and are not drawn.`
      + (by && share.length >= 2 && a.s !== b.s ? ` Among the groups with three or more units, the share significantly better is highest for ${lc(name(a.g.key))} (${a.g.better} of ${a.g.units}) and lowest for ${lc(name(b.g.key))} (${b.g.better} of ${b.g.units}).` : "")
      + (by && req.group_by !== "task_label" ? " The groups are mostly different studies, so this sets one kind of study against another." : "");
    data = { ...base, units: t.units, studies: t.studies, significantly_better: t.better, no_clear_or_mixed: t.unclear, significantly_worse: t.worse, no_test: t.no_test,
      groups: result.groups.map((g) => ({ key: g.key, label: name(g.key), units: g.units, studies: g.studies, significantly_better: g.better, no_clear_or_mixed: g.unclear, significantly_worse: g.worse })),
      rows: units.slice(0, MAX_ROWS).map((d) => ({ id: estId(d._items[0], rid(d)), rid: rid(d), study: d.study, task_type: d.taskLabel || null, group: name(result.groupOf(d)), measure: d._items[0].measure, direction: directionOf(d), pct: d.pct ? round1(d.pct.v) : null })),
      rows_listed: Math.min(MAX_ROWS, units.length) };
    countLine(body, `${t.units} study × task-type units with a test, from ${stud(t.studies)}; ${t.no_test} without a test are not drawn.`);
    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>The ${units.length} units as a table</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Task type</th><th>Group</th><th>Estimates</th><th>Direction</th><th>Median %</th></tr></thead><tbody>`
      + units.map((d) => `<tr><td>${esc(d.study)}</td><td>${esc(taskLabel(d.taskLabel || "other"))}</td><td>${esc(name(result.groupOf(d)))}</td><td>${esc(d.measure)}</td><td>${esc(DIR_WORD[directionOf(d)] || "")}</td><td class="n">${d.pct ? pctText(d.pct.v) : ""}</td></tr>`).join("") + "</tbody></table></div>";
    body.appendChild(det);
  } else {
    const caption = "The number of studies per category. A study counts under every category its main full-sample estimates have, so the bars can add up to more than the number of studies.";
    const body = block(root, title, caption);
    if (req.chart !== "table") drawBars(body, result.groups, { label: name, tips, unit: "studies",
      describe: (g) => { const papers = [...new Set(g.rows.map((d) => d.study))];
        const d = describeCount(name(g.key), "studies", g.studies, papers, g.rows.slice(0, 3).map((it) => ({ unit: "results", row: it.i })), [{ column: "measure", label: "Outcome", value: null }]);
        d.note = `Studies: ${summarizeList(papers, 10)}`; return d; } });
    body.insertAdjacentHTML("beforeend", groupTable(result, name, [["Studies", (g) => g.studies], ["Estimates", (g) => g.estimates]]).replace("<details class=\"table\">", req.chart === "table" ? "<details class=\"table\" open>" : "<details class=\"table\">"));
    const top = result.groups.slice(0, 5).map((g) => `${lc(name(g.key))} (${g.studies})`);
    html = `<b>${stud(t.studies)}</b> have a main full-sample estimate${ofKind}${esc(where)}.` + (by ? ` By ${lc(by.label)}: ${andList(top)}${result.groups.length > 5 ? `, and ${result.groups.length - 5} smaller categories` : ""}.` : "");
    const seen = new Set(), firsts = result.rows.filter((d) => { const k = `${d.study}|${result.groupOf(d)}`; if (seen.has(k)) return false; seen.add(k); return true; });
    data = { ...base, studies: t.studies, estimates: t.estimates, groups: result.groups.map((g) => ({ key: g.key, label: name(g.key), studies: g.studies, estimates: g.estimates })),
      rows: firsts.slice(0, MAX_ROWS).map((d) => ({ ...rowOut(d, rid(d)), group: name(result.groupOf(d)) })), rows_listed: Math.min(MAX_ROWS, firsts.length) };
    countLine(body, `${stud(t.studies)}, ${t.estimates} main full-sample estimates.`);
  }
  findings(root, html, { key: "explore.result", data });
  return { html, data, title };
}
