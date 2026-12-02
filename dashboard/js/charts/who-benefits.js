// who-benefits.js — the section "Who benefits": the estimates reported for a part of the sample, in three tabs (skill and
// experience, occupation or role, the other splits). The numbers are computed in ../calc/who-benefits.js.
import { svgIn, widthOf, legend, block, countLine, pctText, describeEstimate, esc, optionLabel, findings, andList, lc, ridOf, estId, round1, rowOut } from "./shared.js";
import { subgroupRows, skillComparisons, occupationSplit, otherSplits, subCat } from "../calc/who-benefits.js";
import { drawPanel } from "./percent.js";

const d3 = window.d3;
const pretty = (k) => String(k).replace(/_/g, " ").replace(/^\w/, (c) => c.toUpperCase());
let subTab = "skill"; // "skill" | "occupation" | "other"

export function drawWhoBenefits(root, model, opts) {
  const { tips, tables, colour, state, subgroups } = opts;
  root.innerHTML = "";
  const allSubRows = subgroupRows(model, state.mode);
  if (!allSubRows.length) { root.innerHTML = `<h3>Who benefits</h3><p class="muted small">No subgroup estimates under the current filter.</p>`; return; }

  const known = new Set(((tables.results.col && tables.results.col("finding_type")) || {}).options?.map((o) => o.value) || []);
  const skill = skillComparisons(model, allSubRows, subgroups, known), occ = occupationSplit(allSubRows, subgroups), other = otherSplits(allSubRows, subgroups);
  const skillStudies = skill.studies, occRows = occ.rows, occStudies = occ.studies, otherRows = other.rows, otherStudies = other.studies;

  const title = subTab === "skill"
    ? "Skill & experience: who gained more?"
    : subTab === "occupation"
      ? "Occupation / role: who did the task"
      : "Other subgroup splits (in percent)";
  const caption = subTab === "skill"
    ? "Who gained more from the AI: the lower-skilled or less experienced, or the higher-skilled or more experienced? One comparison per study and kind of outcome, on the study's headline measure where it has one. Where the paper reports both groups' effects in one unit, the two are drawn side by side, each row on its own scale; interactions and differences are listed with the direction the paper reports."
    : subTab === "occupation"
      ? "Effects by the participants' occupation or job role within each study (who did the task, not the task category): one line per study and outcome, a dot per role, coloured by the role's O*NET-SOC major group. Values are scaled within each study (+1 = its largest gain); the reported value is in each dot's tooltip."
      : "Remaining subgroup dimensions (education, gender, AI familiarity, expertise domain, firm/team, other) on the percent-change scale. Hover any dot for the paper and specific subgroup.";

  const body = block(root, title, caption);

  // Main category tabs
  const tabs = document.createElement("div"); tabs.className = "controls";
  tabs.innerHTML =
    `<button class="seg${subTab === "skill" ? " on" : ""}" type="button" data-tab="skill">Skill &amp; experience (${skillStudies} studies)</button>`
    + `<button class="seg${subTab === "occupation" ? " on" : ""}" type="button" data-tab="occupation">Occupation / role (${occStudies} studies)</button>`
    + `<button class="seg${subTab === "other" ? " on" : ""}" type="button" data-tab="other">Other splits (${otherStudies} studies)</button>`;
  tabs.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { subTab = b.dataset.tab; drawWhoBenefits(root, model, opts); }));
  body.appendChild(tabs);

  // TAB 1: skill & experience, one comparison per study × kind of outcome (the user, 23 Nov 2026). Kinds outside the
  // coded list fold into "other". The measure is the study's headline measure for that outcome where it has one, and a
  // pair of group levels beats an interaction. Pairs are drawn as dumbbells, each row on its own scale (the larger of
  // the two effects reaches the end of the axis; the numbers as reported on the right); interactions are listed.
  if (subTab === "skill") {
    const { unified, units, bells, listed } = skill, n = skill.count;
    const kindName = (k) => (k === "productivity_time" ? "time saved" : k === "other" ? "other outcome" : String(optionLabel(tables.results, "finding_type", k)).toLowerCase());
    // the units as computed, for scripts that read the page headlessly (the complexity × expertise test, 28 Nov 2026)
    root.__units = units.map((u) => ({ study: u.study, rec: u.rec, title: u.d.title, task: u.d.task, taskName: u.taskName, measure: u.measure, kind: u.kindFolded, source: u.source, lowV: u.lowV, highV: u.highV, oriented: u.oriented,
      bothPct: u.bothPct, sameUnit: u.sameUnit, isPct: u.isPct, lowLabel: u.lowLabel, highLabel: u.highLabel, verdict: u.verdict, rel: u.rel, detail: u.detail, note: u.note, role: u.role }));
    const nStu = new Set(units.map((u) => u.study)).size;
    const rid = ridOf(model);
    findings(root, `In <b>${n("equalizing")} of ${units.length}</b> comparisons from ${nStu} studies (one per study and kind of outcome), the lower-skilled or less experienced gained more from the AI; the higher-skilled or more experienced gained more in ${n("experts")}, and ${n("null")} show no clear difference${n("unclear") ? `; ${n("unclear")} cannot be compared, the two groups being reported in different units` : ""}. `
      + "Most papers report each group's effect without testing the gap between them, so this counts directions, not significant differences.",
    { key: "subgroups.skill", data: {
      comparisons: units.length, studies: nStu, lower_skilled_gained_more: n("equalizing"), higher_skilled_gained_more: n("experts"), no_clear_difference: n("null"), not_comparable: n("unclear"),
      units: units.map((u) => ({ id: estId(u.d, rid(u.d)), rid: rid(u.d), study: u.study, kind: u.kind, measure: u.measure, how: u.source === "paired" ? "both groups' effects" : "interaction or difference", groups: u.note, reported: u.detail, verdict: u.verdict })),
    } });
    const verdictText = (v) => (v === "equalizing" ? "lower-skilled gained more" : v === "experts" ? "higher-skilled gained more" : v === "unclear" ? "not comparable (units differ)" : "no clear difference");

    if (bells.length) {
      const h = document.createElement("h4"); h.style.cssText = "font:600 14px var(--sans);margin:18px 0 6px"; h.textContent = `Both groups' effect, as the paper reports it (${bells.length})`; body.appendChild(h);
      const W = Math.min(980, widthOf(body)), left = Math.min(330, Math.max(160, W * 0.34)), right = Math.min(260, Math.max(130, W * 0.26)), top = 22, bottom = 14, rowH = 30;
      const H = top + bottom + bells.length * rowH;
      const svg = svgIn(body, W, H, "The lower- and higher-skilled group's effect in each study");
      const x = d3.scaleLinear().domain([-1.08, 1.08]).range([left, W - right]);
      svg.append("text").attr("class", "axistitle").attr("x", x(-0.55)).attr("y", 12).attr("text-anchor", "middle").text("← worse with the AI");
      svg.append("text").attr("class", "axistitle").attr("x", x(0.55)).attr("y", 12).attr("text-anchor", "middle").text("better with the AI →");
      svg.append("text").attr("class", "axistitle").attr("x", W - 4).attr("y", 12).attr("text-anchor", "end").text("lower- vs higher-skilled, as reported");
      bells.forEach((u, i) => { u.y = top + i * rowH + rowH / 2; });
      svg.append("g").selectAll("rect.band").data(bells.filter((_, i) => i % 2 === 1)).join("rect")
        .attr("x", 0).attr("width", W).attr("y", (u) => u.y - rowH / 2).attr("height", rowH).attr("fill", "var(--surface-2)");
      svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
      const rowLabels = svg.append("g").selectAll("text.rowlabel").data(bells).join("text")
        .attr("class", "rowlabel ml-mark").attr("x", 6).attr("y", (u) => u.y + 4)
        .style("cursor", "help")
        .each(function (u) {
          const el = d3.select(this);
          el.append("tspan").style("font-weight", "600").text(u.study);
          const m = ` · ${kindName(u.kind)}`;
          const t2 = el.append("tspan").attr("class", "axistitle").text(m);
          if (this.getComputedTextLength() > left - 16) {
            t2.text(` · ${kindName(u.kind).split(/\s+/)[0]}`);
          }
        });
      tips.mark(rowLabels, (u) => describeEstimate(u.lowD, u.bothPct ? "pct" : null, tables, {
        extraNote: `Comparison: ${u.lowLabel} vs ${u.highLabel} (${u.detail}) · ${verdictText(u.verdict)}`,
      }));
      svg.append("g").selectAll("line.bell").data(bells).join("line")
        .attr("x1", (u) => x(u.xl)).attr("x2", (u) => x(u.xh)).attr("y1", (u) => u.y).attr("y2", (u) => u.y)
        .attr("stroke", "var(--stroke)").attr("stroke-width", 1.6);
      const lowDots = svg.append("g").selectAll("circle.low").data(bells).join("circle")
        .attr("cx", (u) => x(u.xl)).attr("cy", (u) => u.y).attr("r", 6).attr("fill", "var(--c1d)").attr("stroke", "var(--stroke)");
      const highDots = svg.append("g").selectAll("rect.high").data(bells).join("rect")
        .attr("x", (u) => x(u.xh) - 5.5).attr("y", (u) => u.y - 5.5).attr("width", 11).attr("height", 11).attr("rx", 1.5)
        .attr("fill", "var(--c5d)").attr("stroke", "var(--stroke)");
      tips.mark(lowDots, (u) => describeEstimate(u.lowD, u.bothPct ? "pct" : null, tables, { extraNote: `Lower-skilled or less experienced: ${u.lowLabel} · ${verdictText(u.verdict)}` }));
      tips.mark(highDots, (u) => describeEstimate(u.highD, u.bothPct ? "pct" : null, tables, { extraNote: `Higher-skilled or more experienced: ${u.highLabel} · ${verdictText(u.verdict)}` }));
      svg.append("g").selectAll("text.readout").data(bells).join("text").attr("class", "axistitle").attr("x", W - 4).attr("y", (u) => u.y + 4).attr("text-anchor", "end")
        .each(function (u) {
          const removal = /sign reversed/i.test(String(u.lowD.row.get("result_notes") || ""));
          const el = d3.select(this); let t = u.detail + (removal ? " (printed as the effect of losing the AI)" : u.lowD.direction === "down" ? " (lower is better)" : "");
          el.text(t);
          while (this.getComputedTextLength() > right - 10 && t.length > 8) { t = t.slice(0, -4); el.text(t + "…"); }
        });
      legend(body, [
        { label: "lower-skilled or less experienced (circle)", colour: "var(--c1d)", round: true },
        { label: "higher-skilled or more experienced (square)", colour: "var(--c5d)" },
      ]);
      countLine(body, "Each row has its own scale: the larger of the two effects reaches the end of the axis, so a row shows which group gained more and by how much relative to the other, not how large the effect is; the reported numbers are on the right. Where a study splits into more than two levels, each side is the mean of its levels. A gap under 5% of the larger effect counts as no clear difference; the papers rarely test the gap.");
    }

    if (listed.length) {
      const fold = document.createElement("details"); fold.className = "table"; fold.style.marginTop = "16px";
      fold.innerHTML = `<summary style="font:600 14px var(--sans);color:var(--ink)">Reported as an interaction, a difference, or in two different units (${listed.length})</summary>`;
      body.appendChild(fold);
      const chip = (v) => `<span style="display:inline-block;padding:1px 8px;border-radius:999px;border:1px solid var(--stroke);font-size:12px;white-space:nowrap;color:var(--ink);background:${v === "equalizing" ? "var(--better)" : v === "experts" ? "var(--worse)" : v === "unclear" ? "var(--paper)" : "var(--null)"}">${verdictText(v)}</span>`;
      const wrap = document.createElement("div"); wrap.className = "tablewrap";
      wrap.innerHTML = `<table><thead><tr><th>Study</th><th>Outcome</th><th>Split</th><th>Result</th><th>As reported</th></tr></thead><tbody>`
        + listed.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure || kindName(u.kind))}</td><td>${esc(u.source === "paired" ? `${u.lowLabel} vs ${u.highLabel}` : u.note)}</td><td>${chip(u.verdict)}</td><td class="n">${esc(u.detail)}</td></tr>`).join("")
        + `</tbody></table></div>`;
      fold.appendChild(wrap);
      countLine(fold, "Interactions are oriented so that a positive value means the lower-skilled gained more (×−1 marks a high-minus-low term turned round); an interaction with p ≥ 0.05 counts as no clear difference. A pair reported in two different units is compared only when the two effects have opposite signs.");
    }

    const det = document.createElement("details"); det.className = "table";
    det.innerHTML = `<summary>All ${unified.length} skill and experience comparisons behind these rows</summary><div class="tablewrap"><table><thead><tr><th>Study</th><th>Outcome</th><th>Type</th><th>Subgroup / interaction</th><th>Reported</th><th>Convention</th><th>Verdict</th></tr></thead><tbody>`
      + unified.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(u.measure)}</td><td>${u.source}</td><td>${esc(u.note)}</td><td class="n">${esc(u.detail)}</td><td>${u.flipped ? "×−1 (High−Low)" : "as reported"}</td><td>${u.dir === "equalizing" ? "Equalizing (novices +)" : u.dir === "experts" ? "Experts +" : "No clear diff"}</td></tr>`).join("") + "</tbody></table></div>";
    body.appendChild(det);
    return;
  }

  // TAB 2: Occupation / role grouped by study
  if (subTab === "occupation") {
    if (!occRows.length) { body.innerHTML += `<p class="muted small">No occupation/role subgroup estimates under the current filter.</p>`; return; }
    // one outcome per paper and task — the one split by the most roles, a headline first on a tie — and one row per role; the rows
    // grouped by the O*NET-SOC major group of the role (labeling/taxonomy/subgroups.json, mapped by hand) (the user, 25 Nov 2026)
    const { picked, groups: groupsSoc, outcomes: papers, multi, sameDirection: same } = occ;
    const nStudies = (xs) => new Set(xs.map((x) => x.study)).size;
    const rid = ridOf(model);
    findings(root, `${occStudies} ${occStudies === 1 ? "study splits" : "studies split"} their results by the participants' occupation or role. One outcome per paper and task is shown, the one split by the most roles, and the roles are grouped by O*NET-SOC major group: ${andList(groupsSoc.map(([g, xs]) => `${lc(g.replace(/ \(SOC [^)]*\)$/, ""))} (${nStudies(xs)} ${nStudies(xs) === 1 ? "study" : "studies"})`))}.`
      + (multi.length ? ` Of the ${multi.length} outcomes with two or more roles, every role moved in the same direction in <b>${same}</b>.` : ""),
    { key: "subgroups.occupation", data: {
      studies: occStudies, outcomes_shown: papers.length, outcomes_with_two_or_more_roles: multi.length, all_roles_same_direction: same,
      groups: groupsSoc.map(([g, xs]) => ({ soc_group: g, studies: nStudies(xs), roles: xs.map((x) => ({ rid: rid(x.d), study: x.study, measure: x.measure, role: x.role, id: estId(x.d, rid(x.d)), effect_as_reported: x.eff.text, v: round1(x.eff.v) })) })),
    } });
    // one line per study and outcome, a dot per role on it, the dot coloured by the role's O*NET-SOC major group (the user, 25 Nov 2026)
    const socKeys = groupsSoc.map(([g]) => g);
    const PAL = ["var(--c1d)", "var(--c6d)", "var(--c3d)", "var(--c7d)", "var(--c5d)", "var(--c9d)", "var(--c2d)", "var(--c8d)", "var(--c4d)", "var(--grey-deep)"];
    const socColour = (g) => (/^Not /.test(g) ? "var(--grey-deep)" : PAL[socKeys.indexOf(g) % PAL.length]);
    legend(body, socKeys.map((g) => ({ label: `${g} (${nStudies(groupsSoc.find(([k]) => k === g)[1])})`, colour: socColour(g), round: true })));
    const lines = papers.map(([k, xs]) => ({ k, study: xs[0].study, measure: xs[0].measure, roles: [...xs].sort((a, b) => a.norm - b.norm) }))
      .sort((a, b) => b.roles.length - a.roles.length || a.study.localeCompare(b.study));
    const W = Math.min(960, widthOf(body)), left = Math.min(280, Math.max(140, W * 0.3)), right = 24, top = 18, bottom = 34, rowH = 46;
    const H = top + bottom + lines.length * rowH;
    const svg = svgIn(body, W, H, "Effects by occupation or role");
    const x = d3.scaleLinear().domain([-1.08, 1.08]).range([left, W - right]);
    const ticks = [-1, -0.5, 0, 0.5, 1];
    svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
    svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom).style("pointer-events", "none");
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`)
      .call(d3.axisBottom(x).tickValues(ticks).tickFormat((t) => (t === 0 ? "0" : t > 0 ? `+${t}` : `${t}`)).tickSize(4));
    svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text("relative gain within the study (0 = no effect, +1 = its largest gain) →");
    const allItems = [];
    lines.forEach((ln, i) => {
      const y = top + i * rowH + rowH / 2 + 4;
      const lab = svg.append("text").attr("class", "rowlabel").attr("x", 6).attr("y", y - 4);
      lab.append("tspan").attr("x", 6).text(ln.study);
      lab.append("tspan").attr("x", 6).attr("dy", "1.2em").attr("class", "axistitle").text(ln.measure.length > 38 ? ln.measure.slice(0, 36) + "…" : ln.measure);
      svg.append("line").attr("x1", x(ln.roles[0].norm)).attr("x2", x(ln.roles[ln.roles.length - 1].norm)).attr("y1", y).attr("y2", y).attr("stroke", "var(--stroke)").attr("stroke-width", 1.4).attr("stroke-opacity", 0.55);
      ln.roles.forEach((r, j) => allItems.push({ ...r, y, j }));
    });
    const dots = svg.append("g").selectAll("circle").data(allItems).join("circle").attr("class", "mark")
      .attr("cx", (r) => x(r.norm)).attr("cy", (r) => r.y).attr("r", 6).attr("fill", (r) => socColour(r.soc)).attr("stroke", "var(--paper)").attr("stroke-width", 1.5);
    tips.mark(dots, (r) => { const d = describeEstimate(r.d, r.eff.isPct ? "pct" : null, tables); d.note = [`Role: ${r.role} · ${r.soc}`, d.note].filter(Boolean).join("\n"); return d; });
    // the role's name beside its dot, above and below in turn so neighbours do not collide
    svg.append("g").selectAll("text").data(allItems).join("text").attr("class", "axistitle").attr("text-anchor", "middle")
      .attr("x", (r) => x(r.norm)).attr("y", (r) => r.y + (r.j % 2 ? 17 : -10)).style("pointer-events", "none")
      .text((r) => (r.role.length > 18 ? r.role.slice(0, 16) + "…" : r.role));
    countLine(body, `${allItems.length} roles from ${papers.length} outcomes of ${occStudies} studies; the study's other outcomes split by role are on its page.`);
    return;
  }

  // TAB 3: Other subgroup splits (percent scale)
  if (!otherRows.length) { body.innerHTML += `<p class="muted small">No other subgroup estimates on the percent scale under the current filter.</p>`; return; }
  {
    const allCats = other.cats;
    const cats = allCats.filter((c) => c.k !== "other").slice(0, 3);
    const rid = ridOf(model);
    findings(root, `${other.favour} of the ${otherRows.length} other subgroup estimates favour the AI arm, with a median of <b>${pctText(other.median)}</b>.`
      + (cats.length ? ` The most common splits are by ${andList(cats.map((c) => `${pretty(c.k).toLowerCase()} (${c.s} ${c.s === 1 ? "study" : "studies"}, median ${pctText(c.med)})`))}.` : "")
      + " A median over subgroups pools different studies and outcomes; read it as a description, not an effect.",
    { key: "subgroups.other", data: {
      estimates: otherRows.length, studies: otherStudies, favour_ai: other.favour, median_pct: round1(other.median),
      by_split: allCats.map((c) => ({ split: c.k, label: pretty(c.k), studies: c.s, estimates: c.n, median_pct: round1(c.med) })),
      rows: otherRows.map((d) => ({ ...rowOut(d, rid(d)), split: subCat(d, subgroups) })),
    } });
  }
  const subBox = document.createElement("div");
  body.appendChild(subBox);
  drawPanel(subBox, otherRows, "pct", { yKey: (d) => subCat(d, subgroups), yLabel: pretty, colour, tips, tables, title: "", caption: "", axisTitle: "% change vs the reference arm →" });
  legend(body, colour.keys.map((k) => ({ label: k === "other" ? "other" : (state.taskLabel ? state.taskLabel(k) : k), colour: colour.of(k), round: true })));
  countLine(body, `${otherRows.length} estimates across ${otherStudies} studies on the percent scale.`);
}
