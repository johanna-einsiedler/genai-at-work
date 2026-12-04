// expertise.js — the figure "Expertise and the AI: within a study and across studies" (the pilot picture of 30 Nov 2026 as a
// figure of the page, 1 Dec 2026). Two strips, each row a group: one dot per comparison or unit, a large marker at the median.
// The numbers are computed in ../calc/expertise.js; the lower-skilled group is a circle and the higher-skilled a square, in the
// colours of "Who benefits".
import { svgIn, widthOf, legend, block, pctText, describeEstimate, esc, findings, hash01, ridOf, estId, round1 } from "./shared.js";
import { expertiseFigure } from "../calc/expertise.js";

const d3 = window.d3;
const LOW = { colour: "var(--c1d)", shape: "circle" }, HIGH = { colour: "var(--c5d)", shape: "square" };
const share = (v) => (v == null ? "—" : `${v > 0 ? "+" : v < 0 ? "−" : ""}${Math.abs(v).toFixed(2)}`);
const n = (k, one, many) => `${k} ${k === 1 ? one : many}`;
const BAND = 58;
// the across-studies strip: all designs together, or expert and non-expert samples within each research design for one outcome
// (the user, 3 Dec 2026)
let acrossView = "all";
const pts = (v) => (v == null ? "—" : `${v > 0 ? "+" : v < 0 ? "−" : ""}${Math.abs(v).toFixed(1)} points`);

// a mark of a row's shape, centred on (cx, cy); r is the half-size
function shapeMark(sel, shape, r) {
  return shape === "square"
    ? sel.append("rect").attr("x", (m) => m.cx - r).attr("y", (m) => m.cy - r).attr("width", 2 * r).attr("height", 2 * r).attr("rx", 1.5)
    : sel.append("circle").attr("cx", (m) => m.cx).attr("cy", (m) => m.cy).attr("r", r);
}

// One strip: rows = [{ label, sub, colour, shape, items: [{ v, key, datum }], median, readout, group }], drawn on the scale x(W, left, right).
// On a wide card the row's name stands left of its band and its median right of it; on a phone the name and the median stand
// above the band, which then has the card's whole width, and the axis keeps every other tick.
// Returns the marks by row, each datum carrying its position, so that a caller can link marks across rows.
function strip(body, { title, rows, scale, ticks, tickText, axisTitle, axisShort, sides, aria }) {
  const h = document.createElement("h4"); h.className = "subfig"; h.textContent = title; body.appendChild(h);
  const W = Math.min(980, widthOf(body)), narrow = W < 560;
  const left = narrow ? 2 : Math.min(300, Math.max(150, W * 0.3)), right = narrow ? 2 : Math.min(150, Math.max(96, W * 0.14));
  const band = narrow ? 80 : BAND, top = sides ? 22 : 8, bottom = 36;
  const H = top + bottom + rows.length * band;
  const svg = svgIn(body, W, H, aria);
  const pad = narrow ? 24 : 10;                                         // room for the end ticks' labels on a phone
  const x = scale(left + pad, W - right - pad);
  const all = ticks(x), tk = narrow ? all.filter((t, i) => t === 0 || (all.indexOf(0) - i) % 2 === 0) : all;
  svg.append("g").selectAll("rect.band").data(rows.map((_, i) => i).filter((i) => i % 2 === 1)).join("rect")
    .attr("x", 0).attr("width", W).attr("y", (i) => top + i * band).attr("height", band).attr("fill", "var(--surface-2)");
  // a rule where the rows move to the next group (a research design, or an outcome), above the grid and the marks' bands
  const breaks = rows.map((r, i) => i).filter((i) => i > 0 && rows[i].group != null && rows[i].group !== rows[i - 1].group);
  svg.append("g").attr("class", "group-rules").selectAll("line").data(breaks).join("line")
    .attr("x1", 0).attr("x2", W).attr("y1", (i) => top + i * band).attr("y2", (i) => top + i * band)
    .attr("stroke", "var(--stroke)").attr("stroke-width", 1);
  svg.append("g").attr("class", "grid").selectAll("line").data(tk).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top + (narrow ? 36 : 0)).attr("y2", H - bottom);
  svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(tk).tickFormat(tickText).tickSize(4));
  svg.append("text").attr("class", "axistitle").attr("x", W - right - 4).attr("y", H - 4).attr("text-anchor", "end").text(narrow && axisShort ? axisShort : axisTitle);
  svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top + (narrow ? 36 : 0)).attr("y2", H - bottom);
  if (sides) {
    svg.append("text").attr("class", "axistitle").attr("x", (x(0) + left + pad) / 2).attr("y", 12).attr("text-anchor", "middle").text(narrow ? "← worse" : "← worse with the AI");
    svg.append("text").attr("class", "axistitle").attr("x", (x(0) + W - right - pad) / 2).attr("y", 12).attr("text-anchor", "middle").text(narrow ? "better →" : "better with the AI →");
  }
  const fit = (span, text, room) => { let t = text; span.text(t); while (span.node().getComputedTextLength() > room && t.length > 6) { t = t.slice(0, -3); span.text(t + "…"); } };
  const out = [];
  rows.forEach((r, i) => {
    const y0 = top + i * band, cy = narrow ? y0 + 56 : y0 + band / 2, spread = narrow ? 26 : band - 26;
    const ly = narrow ? y0 + 17 : cy - 3, room = narrow ? W - 96 : left - 8;
    const lab = svg.append("text").attr("class", "rowlabel").attr("x", 6).attr("y", ly);
    fit(lab.append("tspan").attr("x", 6).style("font-weight", "600"), r.label, room);
    fit(lab.append("tspan").attr("x", 6).attr("dy", "1.3em").attr("class", "axistitle"), r.sub, room);
    const marks = r.items.map((it) => ({ ...it, row: r, cx: x(it.v), cy: cy + (hash01(it.key) - 0.5) * spread }));
    const sel = shapeMark(svg.append("g").selectAll("g.m").data(marks).join("g").attr("class", "m"), r.shape, r.shape === "square" ? 4 : 4.5)
      .attr("class", "mark faint").attr("fill", r.colour);
    if (r.median != null) {
      const mx = x(r.median), half = narrow ? 17 : band / 2 - 7;
      svg.append("line").attr("class", "medline").attr("x1", mx).attr("x2", mx).attr("y1", cy - half).attr("y2", cy + half);
      const m = shapeMark(svg.append("g").selectAll("g").data([{ cx: mx, cy }]).join("g"), r.shape, r.shape === "square" ? 7.5 : 8.5).attr("class", "mark median").attr("fill", r.colour);
      m.append("title").text(`median ${r.readout} · ${r.sub}`);
    }
    svg.append("text").attr("class", "label").attr("x", W - 4).attr("y", ly).attr("text-anchor", "end").style("font-weight", "600").text(r.median == null ? "—" : r.readout);
    svg.append("text").attr("class", "axistitle").attr("x", W - 4).attr("y", ly + 15).attr("text-anchor", "end").text("median");
    out.push({ row: r, marks, sel });
  });
  return { svg, rows: out };
}

export function drawExpertise(root, model, { tips, tables, subgroups, classLabel, labelOf }) {
  root.innerHTML = "";
  const known = new Set(((tables.results.col && tables.results.col("finding_type")) || {}).options?.map((o) => o.value) || []);
  const { within: w, across } = expertiseFigure(model, subgroups, known);
  const kindName = (k) => (classLabel ? classLabel(k) : k);
  const body = block(root, "Expertise and the AI: within a study and across studies",
    "Two ways of asking whether the AI helps the less skilled more. Top: studies that report the effect of the AI for a lower- and a higher-skilled part of their own sample. "
    + "Each study's two effects are divided by the larger of the two, so +1 is the group that gained most in that study and studies with different measures share an axis; a comparison is drawn only where both effects are in one unit. "
    + "Bottom: studies whose sample is expert in the task's domain against studies whose sample is not (novice, intermediate or mixed), on the percent scale: one dot per study and task type with a tested headline estimate. "
    + "A large marker is the median of its row. Hover a dot for the study and the passage it was read from; in the top strip the same study's other group lights up. "
    + "The bottom strip sets different studies side by side, so everything else that differs between them (the task, the design, the country) is part of the gap. "
    + "Its switch compares expert and non-expert samples within each research design instead: a design's gap is the expert samples' median minus the non-expert samples', in percentage points, and the design-adjusted gap averages the gaps of the designs that have both kinds of sample, each weighted by 2 / (1/n expert + 1/n non-expert) so that a design with one or two units on a side counts little. This removes the part of the gap that comes from the design, not the rest.");
  const acrossAny = across.some((a) => a.expert.units.length + a.other.units.length);
  if (!w.pairs.length && !acrossAny) { body.innerHTML = `<p class="muted small">No estimates by expertise under the current data.</p>`; return; }

  // the paragraph, from the numbers drawn
  const unitsOf = (g) => `${n(g.units.length, "unit", "units")} of ${n(g.studies, "study", "studies")}`;
  const both = across.filter((a) => a.expert.median != null && a.other.median != null);
  const order = both.map((a) => Math.sign(a.other.median - a.expert.median));
  const lead = !both.length ? "" : order.every((s) => s > 0) ? "Across studies, samples of non-experts show the larger median change"
    : order.every((s) => s < 0) ? "Across studies, expert samples show the larger median change" : "Across studies the order differs by measure";
  const parts = both.map((a) => `${esc(kindName(a.kind)).toLowerCase()} has a median of <b>${pctText(a.expert.median)}</b> with expert samples (${unitsOf(a.expert)}) against <b>${pctText(a.other.median)}</b> with non-expert samples (${unitsOf(a.other)})`);
  const rid = ridOf(model);
  const adj = across.filter((a) => a.adjusted.gap != null);
  const designName = (k) => (k === "not coded" ? "design not coded" : k === "randomized experiment" ? "Randomised, setting not coded" : String((labelOf && labelOf(tables.results, "research_design", k)) || k));
  findings(root,
    (w.comparisons ? `Within a study, the lower-skilled group gained more from the AI in <b>${w.lower} of ${w.comparisons}</b> comparisons from ${n(w.studies, "study", "studies")} and the higher-skilled in ${w.higher}`
      + (w.pairs.length ? `; in the ${n(w.pairs.length, "comparison", "comparisons")} of ${n(w.pairStudies, "study", "studies")} that give both effects in one unit, the median effect is <b>${share(w.medLow)}</b> of the study's larger effect for the lower-skilled against <b>${share(w.medHigh)}</b> for the higher-skilled. ` : ". ") : "")
    + (lead ? `${lead}: ${parts.join("; ")}. The second comparison sets different studies side by side, not two parts of one sample.` : "")
    + (adj.length ? ` Compared within the same research design, the expert samples' median minus the non-expert samples' is ${adj.map((a) => `<b>${pts(a.adjusted.gap)}</b> for ${esc(kindName(a.kind)).toLowerCase()} (${n(a.adjusted.designs, "design", "designs")} with both kinds of sample, against ${pts(a.adjusted.crude)} without regard to design)`).join(" and ")}.` : ""),
    { key: "expertise.aggregate", data: {
      within: { comparisons: w.comparisons, studies: w.studies, lower_skilled_gained_more: w.lower, higher_skilled_gained_more: w.higher, pairs_in_one_unit: w.pairs.length, pair_studies: w.pairStudies,
        median_lower: w.medLow == null ? null : Math.round(w.medLow * 100) / 100, median_higher: w.medHigh == null ? null : Math.round(w.medHigh * 100) / 100,
        pairs: w.pairs.map((u) => ({ id: estId(u.d, rid(u.d)), study: u.study, kind: u.kind, measure: u.measure, lower: Math.round(u.xl * 100) / 100, higher: Math.round(u.xh * 100) / 100, reported: u.detail })) },
      across: across.map((a) => ({ kind: a.kind, expert: { units: a.expert.units.length, studies: a.expert.studies, median_pct: round1(a.expert.median) }, non_expert: { units: a.other.units.length, studies: a.other.studies, median_pct: round1(a.other.median) },
        gap_points: round1(a.adjusted.crude), design_adjusted_gap_points: round1(a.adjusted.gap), designs_with_both: a.adjusted.designs, units_in_designs_with_both: a.adjusted.units, units_in_one_sided_designs: a.adjusted.unpaired,
        by_design: a.byDesign.map((x) => ({ design: x.design, expert_units: x.expert.units.length, expert_median_pct: round1(x.expert.median), non_expert_units: x.other.units.length, non_expert_median_pct: round1(x.other.median), gap_points: round1(x.gap) })) })),
    } });

  // 1 · within a study
  if (w.pairs.length) {
    const sub = `${n(w.pairs.length, "comparison", "comparisons")} of ${n(w.pairStudies, "study", "studies")}`;
    const key = (u) => `${u.rec}|${u.measure}|${u.kind}`;
    const s = strip(body, {
      title: "Within a study: the two skill groups of the same study", aria: "The effect of the AI for the higher- and the lower-skilled group of the same study, as a share of the study's larger effect",
      sides: true, scale: (a, b) => d3.scaleLinear().domain([-1.08, 1.08]).range([a, b]).clamp(true), ticks: () => [-1, -0.5, 0, 0.5, 1], tickText: (t) => (t === 0 ? "0" : share(t).replace(/0+$/, "").replace(/\.$/, "")),
      axisTitle: "effect of the AI, as a share of the study's larger effect", axisShort: "share of the study's larger effect",
      rows: [
        { label: "Higher-skilled or more experienced", sub, ...HIGH, items: w.pairs.map((u) => ({ v: u.xh, key: `h|${key(u)}`, u, side: "high" })), median: w.medHigh, readout: share(w.medHigh) },
        { label: "Lower-skilled or less experienced", sub, ...LOW, items: w.pairs.map((u) => ({ v: u.xl, key: `l|${key(u)}`, u, side: "low" })), median: w.medLow, readout: share(w.medLow) },
      ] });
    const verdict = (v) => (v === "equalizing" ? "the lower-skilled gained more" : v === "experts" ? "the higher-skilled gained more" : "no clear difference");
    const link = s.svg.append("line").attr("class", "pairlink").style("display", "none");
    const at = new Map(); s.rows.forEach((r) => r.marks.forEach((m) => { if (!at.has(m.u)) at.set(m.u, {}); at.get(m.u)[m.side] = m; }));
    for (const r of s.rows) {
      tips.mark(r.sel, (m) => describeEstimate(m.side === "low" ? m.u.lowD : m.u.highD, m.u.bothPct ? "pct" : null, tables, {
        extraNote: `${m.side === "low" ? "Lower-skilled or less experienced" : "Higher-skilled or more experienced"}: ${m.side === "low" ? m.u.lowLabel : m.u.highLabel} · shown at ${share(m.v)} of the study's larger effect (${m.u.detail}) · ${verdict(m.u.verdict)}` }));
      r.sel.on("mouseenter.pair focus.pair", (_, m) => {
        const p = at.get(m.u); if (!p.low || !p.high) return;
        link.style("display", null).attr("x1", p.low.cx).attr("y1", p.low.cy).attr("x2", p.high.cx).attr("y2", p.high.cy);
        s.svg.selectAll(".mark.faint").classed("paired", (o) => o.u === m.u).classed("dim", (o) => o.u !== m.u);
      }).on("mouseleave.pair blur.pair", () => { link.style("display", "none"); s.svg.selectAll(".mark.faint").classed("paired", false).classed("dim", false); });
    }
  }

  // 2 · across studies: all designs together, or within each research design for one outcome (the user, 3 Dec 2026)
  if (acrossAny) {
    const host = document.createElement("div"); body.appendChild(host);
    const views = [["all", "All designs"], ...across.filter((x) => x.expert.units.length + x.other.units.length).map((x) => [x.kind, `By design: ${kindName(x.kind).toLowerCase()}`])];
    if (!views.some(([k]) => k === acrossView)) acrossView = "all";
    const drawAcross = () => {
      host.innerHTML = "";
      const ctl = document.createElement("div"); ctl.className = "ctlrow";
      ctl.innerHTML = `<span class="ctllab">Across studies</span><div class="controls">` + views.map(([k, t]) => `<button type="button" class="seg${k === acrossView ? " on" : ""}" data-v="${esc(k)}">${esc(t)}</button>`).join("") + `</div>`;
      host.appendChild(ctl);
      ctl.querySelectorAll("button[data-v]").forEach((bt) => bt.addEventListener("click", () => { acrossView = bt.dataset.v; drawAcross(); }));
      const item = (a, g) => (d) => ({ v: d.pct.v, key: `${a.kind}|${g}|${d.study}|${d.taskLabel || "other"}`, d });
      let rows, title, aria;
      if (acrossView === "all") {
        rows = across.flatMap((a) => [["expert", "expert samples", HIGH], ["other", "non-expert samples", LOW]].map(([g, name, look]) => ({
          label: `${kindName(a.kind)} · ${name}`, sub: unitsOf(a[g]), ...look, median: a[g].median, readout: pctText(a[g].median), items: a[g].units.map(item(a, g)), group: a.kind })));
        title = "Across studies: studies with expert samples against studies with non-expert samples";
        aria = "The change in percent in studies with expert samples and in studies with non-expert samples, for time saved and output quality";
      } else {
        const a = across.find((x) => x.kind === acrossView);
        rows = a.byDesign.flatMap((x) => [["expert", "expert samples", HIGH], ["other", "non-expert samples", LOW]].filter(([g]) => x[g].units.length).map(([g, name, look]) => ({
          label: `${designName(x.design)} · ${name}`, sub: unitsOf(x[g]) + (x.both ? "" : " · no other kind of sample in this design"), ...look, median: x[g].median, readout: pctText(x[g].median), items: x[g].units.map(item(a, g)), group: x.design })));
        title = `Within each research design: ${kindName(a.kind).toLowerCase()} with expert and with non-expert samples`;
        aria = `The change in percent of ${kindName(a.kind).toLowerCase()} by research design, for expert and non-expert samples`;
      }
      const vals = rows.flatMap((r) => r.items.map((it) => it.v));
      const s = strip(host, {
        title, aria, sides: false, scale: (lo, hi) => d3.scaleSymlog().constant(10).domain([Math.min(-50, d3.min(vals) ?? 0), Math.max(100, d3.max(vals) ?? 0)]).range([lo, hi]).clamp(true),
        ticks: (x) => [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]), tickText: (t) => `${t > 0 ? "+" : ""}${t}%`,
        axisTitle: "% change vs the reference arm →", rows });
      // a unit is a study and task type; with several headline estimates its dot is their median, and the passage shown is the
      // first of them that has a percent change
      for (const r of s.rows) tips.mark(r.sel, (m) => {
        const items = (m.d._items || [m.d]).filter((d) => d.pct), d = items[0] || m.d;
        return describeEstimate(d, d.pct ? "pct" : null, tables, { extraNote: `${r.row.label} · ${String(m.d.taskLabel || "other").replace(/_/g, " ")}`
          + (items.length > 1 ? ` · the dot is the median of this study's ${items.length} headline estimates for the task type (${pctText(m.v)}); the first is shown` : "") });
      });
      if (acrossView !== "all") {
        const a = across.find((x) => x.kind === acrossView), A = a.adjusted;
        const note = document.createElement("p"); note.className = "count";
        note.innerHTML = A.gap == null ? "No research design has both expert and non-expert samples for this outcome."
          : `Expert samples' median minus non-expert samples' within each design: ${a.byDesign.filter((x) => x.both).map((x) => `${esc(designName(x.design))} ${pts(x.gap)}`).join(", ")}. `
            + `Weighted by how many units both sides have, <b>${pts(A.gap)}</b>, against ${pts(A.crude)} without regard to design.`
            + (A.unpaired ? ` ${n(A.unpaired, "unit", "units")} in designs with one kind of sample only ${A.unpaired === 1 ? "does" : "do"} not enter the adjusted gap.` : "");
        host.appendChild(note);
      }
    };
    drawAcross();
  }

  legend(body, [
    { label: "higher-skilled group, or an expert sample (square)", colour: HIGH.colour },
    { label: "lower-skilled group, or a non-expert sample (circle)", colour: LOW.colour, round: true },
    { label: "large marker on the line: the row's median", hollow: true },
  ]);

  // table twin
  const det = document.createElement("details"); det.className = "table";
  det.innerHTML = `<summary>The numbers as a table</summary><div class="tablewrap">`
    + (w.pairs.length ? `<table><thead><tr><th>Study</th><th>Outcome</th><th>Measure</th><th>Lower-skilled</th><th>Higher-skilled</th><th>As reported (lower vs higher)</th></tr></thead><tbody>`
      + w.pairs.map((u) => `<tr><td>${esc(u.study)}</td><td>${esc(kindName(u.kindFolded || u.kind))}</td><td>${esc(u.measure)}</td><td class="n">${share(u.xl)}</td><td class="n">${share(u.xh)}</td><td>${esc(u.detail)}</td></tr>`).join("") + `</tbody></table>` : "")
    + (acrossAny ? `<table><thead><tr><th>Outcome</th><th>Sample</th><th>Study</th><th>Task type</th><th>% vs reference</th></tr></thead><tbody>`
      + across.flatMap((a) => [["expert", "expert"], ["other", "non-expert"]].flatMap(([g, name]) => a[g].units.map((d) =>
        `<tr><td>${esc(kindName(a.kind))}</td><td>${name}</td><td>${esc(d.study)}</td><td>${esc(String(d.taskLabel || "other").replace(/_/g, " "))}</td><td class="n">${pctText(d.pct.v)}</td></tr>`))).join("") + `</tbody></table>`
      + `<table><thead><tr><th>Outcome</th><th>Research design</th><th>Expert samples: units, median</th><th>Non-expert samples: units, median</th><th>Gap (expert − non-expert)</th><th>Weight</th></tr></thead><tbody>`
      + across.flatMap((a) => a.byDesign.map((x) => `<tr><td>${esc(kindName(a.kind))}</td><td>${esc(designName(x.design))}</td><td class="n">${x.expert.units.length}, ${pctText(x.expert.median)}</td><td class="n">${x.other.units.length}, ${pctText(x.other.median)}</td><td class="n">${pts(x.gap)}</td><td class="n">${x.both ? x.weight.toFixed(1) : "—"}</td></tr>`)
        .concat([`<tr><td>${esc(kindName(a.kind))}</td><td><b>Design-adjusted</b></td><td></td><td></td><td class="n"><b>${pts(a.adjusted.gap)}</b></td><td class="n">${pts(a.adjusted.crude)} unadjusted</td></tr>`])).join("") + `</tbody></table>` : "")
    + `</div>`;
  body.appendChild(det);
}
