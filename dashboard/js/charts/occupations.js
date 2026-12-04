// occupations.js — where the evidence is and where the jobs are (a trial, the user, 3 Dec 2026).
// Each study's share of the evidence by the SOC major group its tasks belong to (the entries' `soc_major_group`), next to that
// group's share of US employment (BLS OEWS May 2025, data/reference/oews_may2025_major.json, which says where it was read).
// A study with tasks in several groups is split evenly over them, so both columns add up to 100%.
// Readers can add adoption (share of a provider's US usage: Anthropic Economic Index, OpenAI Signals, Google ATLAS) and order the groups
// by any of the bars (4 Dec 2026). A second chart, drawOccupationScatter, sets the share of studies against jobs, adoption or exposure
// (Eloundou et al. 2024, human-rated: share of tasks exposed to LLMs), one dot per group. Adoption and exposure come from
// data/reference/occupation_measures_major.json, which scripts/dashboard/occupation_measures.py cuts from the Adoption page's panels.
import { svgIn, widthOf, describeCount } from "./shared.js";
import { code } from "../derive.js";
import { isoCodes } from "../calc/countries.js";

const d3 = window.d3;
// short names for the SOC 2018 major groups, so they fit a bar label; the full title stays in the hover box
export const SOC_SHORT = { 11: "Management", 13: "Business & finance", 15: "Computer & math", 17: "Architecture & engineering", 19: "Science",
  21: "Community & social service", 23: "Legal", 25: "Education", 27: "Arts, design & media", 29: "Healthcare practitioners", 31: "Healthcare support",
  33: "Protective service", 35: "Food preparation & serving", 37: "Cleaning & maintenance", 39: "Personal care & service", 41: "Sales",
  43: "Office & admin support", 45: "Farming, fishing & forestry", 47: "Construction & extraction", 49: "Installation & repair", 51: "Production",
  53: "Transportation & moving", 55: "Military" };

const US = "US";                                              // the ISO code: the arms write the country as United States, US, USA or U.S. (calc/countries.js)

// Pearson's r and the least-squares line of y on x
const fit = (xs, ys) => {
  const n = xs.length; if (n < 3) return null;
  const mx = d3.mean(xs), my = d3.mean(ys);
  let sxx = 0, syy = 0, sxy = 0;
  xs.forEach((x, i) => { sxx += (x - mx) ** 2; syy += (ys[i] - my) ** 2; sxy += (x - mx) * (ys[i] - my); });
  if (!sxx || !syy) return null;
  const slope = sxy / sxx;
  return { n, r: sxy / Math.sqrt(sxx * syy), slope, intercept: my - slope * mx };
};

const pct = (v) => (v > 0 && v < .005 ? "<1%" : d3.format(".0%")(v));
const lc = (t) => t[0].toLowerCase() + t.slice(1);               // first letter only, so "LLMs" and "US" keep their case
const brand = (m) => m.short.replace(/ \(.*\)$/, "");          // "Claude (Anthropic)" -> "Claude"

// The 22 civilian groups with every measure both charts use. Shares of studies are kept twice: over all studies and over the studies
// that ran in the US. Adoption is a share of the provider's use that falls in the 22 groups, so it adds up to 100% like studies and jobs.
function prepare(model, employment, measures) {
  const jobs = new Map(employment.major_soc.map((r) => [r.major_soc.slice(0, 2), { title: SOC_SHORT[r.major_soc.slice(0, 2)] || r.title, full: r.title, emp: r.emp }]));
  const allEmp = d3.sum(jobs.values(), (j) => j.emp);
  const extra = new Map((measures?.major_soc || []).map((r) => [r.major_soc.slice(0, 2), r]));
  const EXP = measures?.exposure || [], ADO = measures?.adoption || [];
  const adoTotal = Object.fromEntries(ADO.map((a) => [a.id, d3.sum([...jobs.keys()], (k) => extra.get(k)?.[a.id] || 0)]));
  // study -> the SOC groups of its tasks, with the tasks behind each; and the countries its arms name
  const byStudy = new Map(), countries = new Map(), outside = new Map();
  for (const p of model.papers) {
    if (!countries.has(p.study)) countries.set(p.study, new Set());
    for (const a of p.arms) isoCodes(a.get("countries")).forEach((c) => countries.get(p.study).add(c));   // countries as ISO codes: one spelling per country, and no "online" or region counted as a country
    for (const t of p.tasks) {
      const k = code(t.get("soc_major_group"));
      if (!k || k === "not_applicable") continue;
      if (!jobs.has(k)) { if (!outside.has(k)) outside.set(k, new Set()); outside.get(k).add(p.study); continue; }
      if (!byStudy.has(p.study)) byStudy.set(p.study, new Map());
      const m = byStudy.get(p.study); if (!m.has(k)) m.set(k, []); m.get(k).push(t);
    }
  }
  const inUS = (s) => countries.get(s)?.has(US);
  const keep = { all: [...byStudy], us: [...byStudy].filter(([s]) => inUS(s)) };
  const rows = [...jobs].map(([k, j]) => {
    const r = { k, title: j.title, full: j.full, emp: j.emp / allEmp, by: {} };
    for (const m of EXP) r[m.id] = extra.get(k)?.[m.id] ?? null;
    for (const m of ADO) r[m.id] = extra.get(k)?.[m.id] != null ? extra.get(k)[m.id] / adoTotal[m.id] : null;
    return r;
  });
  const at = new Map(rows.map((r) => [r.k, r]));
  for (const [which, list] of Object.entries(keep)) {
    rows.forEach((r) => (r.by[which] = { share: 0, studies: [], tasks: [] }));
    for (const [s, m] of list) for (const [k, ts] of m) { const b = at.get(k).by[which]; b.share += 1 / m.size; b.studies.push(s); b.tasks.push(...ts.map((t) => ({ t, s }))); }
    rows.forEach((r) => (r.by[which].share /= list.length || 1));
  }
  rows.forEach((r) => { r.share = r.by.all.share; r.share_us = r.by.us.share; });
  return { rows, EXP, ADO, keep, countries, outside, inUS, nAll: countries.size };
}

// the hover box of a group: the studies behind it, their tasks, and the measures shown
function describeGroup(r, which, values) {
  const ss = [...r.by[which].studies].sort((a, b) => a.localeCompare(b));
  const out = describeCount(r.full, "studies", ss.length, ss, r.by[which].tasks.slice(0, 12).map(({ t, s }) => ({ unit: "entries", row: t.i, study: s })), [{ column: "soc_major_group", label: "Occupation", value: null }]);
  out.values.push(...values);
  return out;
}

const seg = (on, k, v, text) => `<button class="seg${on ? " on" : ""}" type="button" aria-pressed="${on}" data-k="${k}" data-v="${v}">${text}</button>`;
const ctlRow = (label, html) => `<div class="ctlrow"><span class="ctllab">${label}</span><div class="controls">${html}</div></div>`;

export function drawOccupations(root, model, { employment, measures, tips }) {
  const { rows: all, ADO, keep: kept, countries, outside, inUS, nAll } = prepare(model, employment, measures);

  // what the reader picked: which studies, which adoption measure (null = off), and the order of the groups
  const st = { which: "all", ado: null, order: "emp", lastAdo: ADO[0]?.id };
  root.innerHTML = `<h3>Where the evidence is and where the jobs are</h3>`;
  const ctl = document.createElement("div"); root.appendChild(ctl);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const note = document.createElement("p"); note.className = "findings"; root.appendChild(note);
  redraw();

  function controls() {
    ctl.innerHTML = ctlRow("Studies", seg(st.which === "all", "which", "all", "All studies") + seg(st.which === "us", "which", "us", "Studies in the US"))
      + (ADO.length ? ctlRow("Adoption", seg(!st.ado, "ado", "", "Off") + ADO.map((m) => seg(st.ado === m.id, "ado", m.id, m.short)).join("")) : "")
      + ctlRow("Order by", seg(st.order === "emp", "order", "emp", "US jobs") + seg(st.order === "share", "order", "share", "Studies")
        + (ADO.length ? seg(st.order === "ado", "order", "ado", "Adoption") : ""));
    ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
      const { k, v } = b.dataset;
      if (k === "ado") {
        st.ado = v || null;
        if (v) st.lastAdo = v; else if (st.order === "ado") st.order = "emp";      // the measure the groups were ordered by is gone
      } else if (k === "order") {
        st.order = v;
        if (v === "ado" && !st.ado) st.ado = st.lastAdo;                          // ordering by adoption shows it
      } else st[k] = v;
      redraw();
    }));
  }

  function redraw() { controls(); draw(); }

  function draw() {
    const { which } = st;
    body.replaceChildren();
    const adoM = ADO.find((m) => m.id === st.ado);
    const keep = kept[which];
    const rows = all.map((g) => ({ ...g, share: g.by[which].share, studies: g.by[which].studies, ado: adoM ? g[adoM.id] : null }));
    // largest first by the chosen measure, ties (and a group without a value) settled by its jobs
    const by = st.order;
    rows.sort((a, b) => ((b[by] ?? -1) - (a[by] ?? -1)) || (b.emp - a.emp));

    const series = [
      { key: "share", label: which === "us" ? "Share of the US studies" : "Share of the studies", fill: "var(--c1d)" },
      { key: "emp", label: "Share of US jobs", fill: "var(--grey-deep)" },
      ...(adoM ? [{ key: "ado", label: `Share of ${brand(adoM)} use`, fill: "var(--c6d)" }] : []),
    ];
    const nb = series.length, barH = 13, gapIn = 1;
    const W = Math.min(980, widthOf(body)), narrow = W < 640, left = narrow ? 4 : Math.min(210, Math.max(160, W * .24)), right = 96, bottom = 30;
    // the key, wrapped onto a second line when it does not fit (text widths estimated, since the svg is not drawn yet)
    let kx = 0, ky = 0;
    series.forEach((k) => { const w = 17 + k.label.length * 6.4 + 20; if (kx && left + kx + w > W) { kx = 0; ky += 17; } k.at = [kx, ky]; kx += w; });
    const top = 30 + ky;
    // on a narrow screen each group's name sits on its own line above its bars, so the bars keep the width
    const labelH = narrow ? 16 : 0, rowH = nb * (barH + gapIn) + 9 + labelH, H = top + rows.length * rowH + bottom;
    const svg = svgIn(body, W, H, `Share of studies and share of US employment${adoM ? `, and share of ${adoM.label} use` : ""} by occupation group`);
    const x = d3.scaleLinear().domain([0, d3.max(rows, (r) => Math.max(r.share, r.emp, r.ado ?? 0))]).nice().range([left, W - right]);
    const y = d3.scaleBand().domain(rows.map((r) => r.k)).range([top, H - bottom]).paddingInner(.22);
    const yb = (r, i) => y(r.k) + labelH + (y.bandwidth() - labelH - nb * (barH + gapIn)) / 2 + i * (barH + gapIn);
    const mid = (r) => yb(r, 0) + nb * (barH + gapIn) / 2;
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(5)).join("line").attr("x1", x).attr("x2", x).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format(".0%")));
    // the key, above the bars
    const key = svg.append("g").attr("transform", `translate(${left},12)`);
    series.forEach((s) => {
      const g = key.append("g").attr("transform", `translate(${s.at[0]},${s.at[1]})`);
      g.append("rect").attr("width", 12).attr("height", 10).attr("y", -9).attr("fill", s.fill);
      g.append("text").attr("class", "label").attr("x", 17).text(s.label);
    });
    svg.append("g").selectAll("text").data(rows).join("text").attr("class", "rowlabel").attr("x", 4).attr("y", (r) => (narrow ? y(r.k) + 11 : mid(r) + 4)).text((r) => r.title);
    let ev;
    series.forEach((s, i) => {
      const bars = svg.append("g").selectAll("rect").data(rows.filter((r) => r[s.key] != null)).join("rect")
        .attr("x", x(0)).attr("y", (r) => yb(r, i)).attr("width", (r) => Math.max(0, x(r[s.key]) - x(0))).attr("height", barH).attr("fill", s.fill);
      if (s.key === "share") { ev = bars.attr("class", "mark").style("stroke", "none"); }
      else bars.append("title").text((r) => `${r.full}: ${s.label.toLowerCase()} ${pct(r[s.key])}`);
      svg.append("g").selectAll("text").data(rows).join("text").attr("class", "label")
        .attr("x", (r) => x(r[s.key] ?? 0) + 5).attr("y", (r) => yb(r, i) + barH - 3).style("font-size", "11px")
        .style("fill", s.key === "share" ? null : "var(--muted)")
        .text((r) => (s.key === "share" ? (r.studies.length ? `${pct(r.share)} · ${r.studies.length} ${r.studies.length === 1 ? "study" : "studies"}` : "none")
          : r[s.key] == null ? "n/a" : pct(r[s.key])));
    });
    tips.mark(ev.filter((r) => r.studies.length), (r) => describeGroup(r, which, [
      { label: "share of the studies", value: pct(r.share) }, { label: "share of US jobs", value: pct(r.emp) },
      ...(adoM && r.ado != null ? [{ label: `share of ${brand(adoM)} use`, value: pct(r.ado) }] : [])]));

    const top3 = [...rows].sort((a, b) => b.emp - a.emp).slice(0, 3);
    const none = rows.filter((r) => !r.studies.length).length;
    const mil = which === "all" ? [...outside.values()].reduce((s, v) => s + v.size, 0) : 0;
    const usAll = [...countries.keys()].filter(inUS).length, alsoElse = keep.filter(([s]) => countries.get(s).size > 1).length;
    note.innerHTML = (which === "us"
      ? `${usAll} of the ${nAll} studies ran in the US, and ${keep.length} of them set at least one task in an occupation group; ${alsoElse} of these ${keep.length} also ran in other countries. With so few studies, one study moves a bar by several points. `
      : `${keep.length} of the ${nAll} studies set at least one task in an occupation group. The US job mix stands in for the job mix of a rich economy, where most of the studies ran. `)
      + `A study with tasks in several groups is split evenly between them, so the bars for studies and for jobs each add up to 100%. `
      + `The three largest groups, ${top3.map((r) => r.title).join(", ")}, hold ${pct(d3.sum(top3, (r) => r.emp))} of US jobs and ${pct(d3.sum(top3, (r) => r.share))} of the studies. `
      + (none ? `${none} of the 22 groups have no study at all. ` : "")
      + (mil ? `${mil} ${mil === 1 ? "study" : "studies"} on military work ${mil === 1 ? "is" : "are"} left out, since the job counts cover civilian work only. ` : "")
      + `Occupations are SOC 2018 major groups. Jobs: US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025.`
      + (adoM ? ` Adoption: ${adoM.source} (${adoM.window}), as a share of the use that falls in the 22 groups.` : "");
  }
}

// One dot per occupation group (4 Dec 2026): the share of studies up the side, and across it US jobs, exposure or one provider's use, as the reader picks.
export function drawOccupationScatter(root, model, { employment, measures, tips }) {
  const { rows, EXP, ADO, keep } = prepare(model, employment, measures);
  // the share of studies goes up the side (over all studies, or only those that ran in the US); the reader picks what goes across
  const STUDIES = {
    all: { group: "Studies", id: "share", axis: "Share of the studies", which: "all" },
    us: { group: "Studies", id: "share_us", axis: "Share of the US studies", which: "us" },
  };
  const VARS = [
    { group: "Jobs", id: "emp", label: "US jobs", axis: "Share of US jobs" },
    ...EXP.map((m) => ({ group: "Exposure", id: m.id, label: "Exposure", axis: "Tasks exposed to LLMs", m })),
    ...ADO.map((m) => ({ group: "Adoption", id: m.id, label: `${brand(m)} use`, axis: `Share of ${brand(m)} use`, m })),
  ];
  const byId = new Map(VARS.map((v) => [v.id, v]));
  const st = { x: EXP[0]?.id || "emp", which: "all" };

  root.innerHTML = `<h3>How the evidence lines up with jobs, exposure and use</h3>`;
  const ctl = document.createElement("div"); root.appendChild(ctl);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const note = document.createElement("p"); note.className = "findings"; root.appendChild(note);
  const controls = () => {
    ctl.innerHTML = ctlRow("Studies", seg(st.which === "all", "which", "all", "All studies") + seg(st.which === "us", "which", "us", "Studies in the US"))
      + ctlRow("Against", VARS.map((v) => seg(st.x === v.id, "x", v.id, v.label)).join(""));
    ctl.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { st[b.dataset.k] = b.dataset.v; controls(); draw(); }));
  };
  controls();
  draw();

  function draw() {
    body.replaceChildren();
    const vx = byId.get(st.x), vy = STUDIES[st.which];
    const pts = rows.filter((r) => r[vx.id] != null && r[vy.id] != null);
    const W = Math.min(820, widthOf(body)), narrow = W < 640, H = Math.round(Math.min(560, Math.max(320, W * .66)));
    const m = { top: 14, right: narrow ? 14 : 30, bottom: 46, left: 58 };
    const svg = svgIn(body, W, H, `${vy.axis} against ${lc(vx.axis)}, by occupation group`);
    const x = d3.scaleLinear().domain([0, d3.max(pts, (r) => r[vx.id]) || 1]).nice().range([m.left, W - m.right]);
    const y = d3.scaleLinear().domain([0, d3.max(pts, (r) => r[vy.id]) || 1]).nice().range([H - m.bottom, m.top]);
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(5)).join("line").attr("x1", x).attr("x2", x).attr("y1", m.top).attr("y2", H - m.bottom);
    svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(5)).join("line").attr("y1", y).attr("y2", y).attr("x1", m.left).attr("x2", W - m.right);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.bottom})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format(".0%")));
    svg.append("g").attr("class", "axis").attr("transform", `translate(${m.left},0)`).call(d3.axisLeft(y).ticks(5).tickFormat(d3.format(".0%")));
    svg.append("text").attr("class", "label").attr("x", (m.left + W - m.right) / 2).attr("y", H - 8).attr("text-anchor", "middle").text(vx.axis);
    svg.append("text").attr("class", "label").attr("transform", `translate(14,${(m.top + H - m.bottom) / 2}) rotate(-90)`).attr("text-anchor", "middle").text(vy.axis);
    // the least-squares line over the range of the dots, cut where it would leave the plot, and Pearson's r in the top left corner
    const f = fit(pts.map((r) => r[vx.id]), pts.map((r) => r[vy.id]));
    if (f) {
      const at = (v) => f.intercept + f.slope * v, [y0, y1] = y.domain();
      // an end that falls below 0 or above the top moves along the line to where it crosses that edge (the line passes the mean, inside the plot)
      const clip = (v) => { const p = at(v); return p >= y0 && p <= y1 ? v : ((p < y0 ? y0 : y1) - f.intercept) / f.slope; };
      const [a, b] = d3.extent(pts, (r) => r[vx.id]).map(clip);
      svg.append("line").attr("x1", x(a)).attr("y1", y(at(a))).attr("x2", x(b)).attr("y2", y(at(b)))
        .attr("stroke", "var(--grey-dark)").attr("stroke-width", 1.6);
      svg.append("text").attr("class", "label").attr("x", m.left + 10).attr("y", m.top + 12).style("font-size", "13px")
        .text(`Pearson r = ${d3.format(".2f")(f.r)}`);
    }
    const which = vy.which || vx.which || "all";
    const dots = svg.append("g").selectAll("circle").data(pts).join("circle").attr("class", "mark")
      .attr("cx", (r) => x(r[vx.id])).attr("cy", (r) => y(r[vy.id])).attr("r", 6)
      .attr("fill", "var(--c1d)").attr("fill-opacity", .85).style("stroke", "var(--paper)").style("stroke-width", 1.2);
    tips.mark(dots, (r) => describeGroup(r, which, [{ label: lc(vx.axis), value: pct(r[vx.id]) }, { label: lc(vy.axis), value: pct(r[vy.id]) }]));
    // the names, beside the dot where they fit: right, then left, then above; a name that fits nowhere is left to the hover box
    const placed = [], fs = 11, cw = 6;
    const hits = (b) => placed.some((p) => b.x0 < p.x1 && b.x1 > p.x0 && b.y0 < p.y1 && b.y1 > p.y0);
    pts.forEach((r) => placed.push({ x0: x(r[vx.id]) - 6, x1: x(r[vx.id]) + 6, y0: y(r[vy.id]) - 6, y1: y(r[vy.id]) + 6 }));
    const lab = svg.append("g");
    [...pts].sort((a, b) => b[vy.id] + b[vx.id] - a[vy.id] - a[vx.id]).forEach((r) => {
      const cx = x(r[vx.id]), cy = y(r[vy.id]), w = r.title.length * cw;
      for (const [tx, ty, anchor] of [[cx + 9, cy + 4, "start"], [cx - 9, cy + 4, "end"], [cx, cy - 10, "middle"]]) {
        const x0 = anchor === "start" ? tx : anchor === "end" ? tx - w : tx - w / 2, b = { x0, x1: x0 + w, y0: ty - fs + 1, y1: ty + 2 };
        if (b.x0 < m.left || b.x1 > W - 2 || b.y0 < 0 || b.y1 > H - m.bottom || hits(b)) continue;
        placed.push(b);
        lab.append("text").attr("class", "label").attr("x", tx).attr("y", ty).attr("text-anchor", anchor).style("font-size", `${fs}px`).text(r.title);
        break;
      }
    });

    const src = (v) => (v.group === "Jobs" ? "US jobs: US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025."
      : v.group === "Exposure" ? `Exposure: ${v.m.paper}, the share of a group's tasks exposed to LLMs and LLM-powered tools (E1 + 0.5·E2), ${v.id === "eloundou_gpt4" ? "rated by GPT-4" : "as rated by people"}; occupations weighted by US employment (BLS OEWS May 2021).`
      : v.group === "Adoption" ? `Adoption: ${v.m.source} (${v.m.window}), as a share of the use that falls in the 22 groups.`
      : v.id === "share_us" ? `Studies: the ${keep.us.length} studies that ran in the US and set a task in an occupation group, each split evenly over the groups of its tasks.`
      : `Studies: the ${keep.all.length} studies that set a task in an occupation group, each split evenly over the groups of its tasks.`);
    note.innerHTML = `Each dot is one of the ${pts.length} civilian occupation groups (SOC 2018 major groups); hover over a dot for the studies behind it. `
      + (f ? `Across the ${f.n} groups, the correlation (Pearson) between the ${lc(vy.axis)} and ${vx.group === "Exposure" ? "the share of tasks exposed to LLMs" : `the ${lc(vx.axis)}`} is ${d3.format(".2f")(f.r)}; `
        + `on the grey line, the least-squares fit, a group with 10 percentage points more ${vx.group === "Exposure" ? "of its tasks exposed" : vx.group === "Jobs" ? "of US jobs" : `of ${brand(vx.m)} use`} `
        + `has ${d3.format(".1f")(Math.abs(f.slope) * 10)} points ${f.slope < 0 ? "less" : "more"} of the ${st.which === "us" ? "US " : ""}studies. `
        + `With only 22 groups, one group far from the rest, such as Computer & math, can move both a good deal. ` : "")
      + [...new Set([src(vx), src(vy)])].join(" ");
  }
}
