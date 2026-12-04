// occupations.js — where the evidence is and where the jobs are (a trial, the user, 3 Dec 2026).
// Each study's share of the evidence by the SOC major group its tasks belong to (the entries' `soc_major_group`), next to that
// group's share of US employment (BLS OEWS May 2025, data/reference/oews_may2025_major.json, which says where it was read).
// A study with tasks in several groups is split evenly over them, so both columns add up to 100%.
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

const toggle = (root, buttons, onPick) => {
  const c = document.createElement("div"); c.className = "controls";
  c.innerHTML = buttons.map(([k, label], i) => `<button class="seg${i ? "" : " on"}" data-k="${k}" aria-pressed="${!i}">${label}</button>`).join("");
  c.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { c.querySelectorAll("button").forEach((o) => { const on = o === b; o.classList.toggle("on", on); o.setAttribute("aria-pressed", String(on)); }); onPick(b.dataset.k); }));
  root.appendChild(c);
};
const US = "US";                                              // the ISO code: the arms write the country as United States, US, USA or U.S. (calc/countries.js)

export function drawOccupations(root, model, { employment, tips }) {
  const jobs = new Map(employment.major_soc.map((r) => [r.major_soc.slice(0, 2), { title: SOC_SHORT[r.major_soc.slice(0, 2)] || r.title, full: r.title, emp: r.emp }]));
  const allEmp = d3.sum(jobs.values(), (j) => j.emp);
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
  const nAll = countries.size;
  const inUS = (s) => countries.get(s)?.has(US);

  root.innerHTML = `<h3>Where the evidence is and where the jobs are</h3>`;
  // all studies, or only the studies that ran in the US, the country the job counts are for (the user, 3 Dec 2026)
  toggle(root, [["all", "All studies"], ["us", "Studies in the US"]], (k) => draw(k));
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const note = document.createElement("p"); note.className = "findings"; root.appendChild(note);
  draw("all");

  function draw(which) {
    body.replaceChildren();
    const keep = [...byStudy].filter(([s]) => which === "all" || inUS(s));
    const rows = [...jobs].map(([k, j]) => ({ k, title: j.title, full: j.full, emp: j.emp / allEmp, share: 0, studies: [], tasks: [] }));
    const at = new Map(rows.map((r) => [r.k, r]));
    for (const [s, m] of keep) for (const [k, ts] of m) { const r = at.get(k); r.share += 1 / m.size; r.studies.push(s); r.tasks.push(...ts.map((t) => ({ t, s }))); }
    rows.forEach((r) => (r.share /= keep.length || 1));
    rows.sort((a, b) => b.emp - a.emp);

    const W = Math.min(980, widthOf(body)), left = Math.min(210, Math.max(160, W * .24)), right = 96, top = 30, rowH = 30, bottom = 30, H = top + rows.length * rowH + bottom;
    const svg = svgIn(body, W, H, "Share of studies and share of US employment by occupation group");
    const x = d3.scaleLinear().domain([0, d3.max(rows, (r) => Math.max(r.share, r.emp))]).nice().range([left, W - right]);
    const y = d3.scaleBand().domain(rows.map((r) => r.k)).range([top, H - bottom]).paddingInner(.22);
    const half = y.bandwidth() / 2;
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(5)).join("line").attr("x1", x).attr("x2", x).attr("y1", top).attr("y2", H - bottom);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(5).tickFormat(d3.format(".0%")));
    // the key, above the bars
    const key = svg.append("g").attr("transform", `translate(${left},${top - 18})`);
    [[which === "us" ? "Share of the US studies" : "Share of the studies", "var(--c1d)"], ["Share of US jobs", "var(--grey-deep)"]].forEach(([t, c], i) => {
      const g = key.append("g").attr("transform", `translate(${i * 190},0)`);
      g.append("rect").attr("width", 12).attr("height", 10).attr("y", -9).attr("fill", c);
      g.append("text").attr("class", "label").attr("x", 17).text(t);
    });
    svg.append("g").selectAll("text").data(rows).join("text").attr("class", "rowlabel").attr("x", 4).attr("y", (r) => y(r.k) + half + 4).text((r) => r.title);
    const pct = (v) => (v > 0 && v < .005 ? "<1%" : d3.format(".0%")(v));
    const ev = svg.append("g").selectAll("rect").data(rows).join("rect").attr("class", "mark")
      .attr("x", x(0)).attr("y", (r) => y(r.k)).attr("width", (r) => Math.max(0, x(r.share) - x(0))).attr("height", half - 1)
      .attr("fill", "var(--c1d)").style("stroke", "none");
    svg.append("g").selectAll("rect").data(rows).join("rect")
      .attr("x", x(0)).attr("y", (r) => y(r.k) + half).attr("width", (r) => x(r.emp) - x(0)).attr("height", half - 1).attr("fill", "var(--grey-deep)");
    svg.append("g").selectAll("text").data(rows).join("text").attr("class", "label").attr("x", (r) => x(r.share) + 5).attr("y", (r) => y(r.k) + half - 2)
      .style("font-size", "11px").text((r) => (r.studies.length ? `${pct(r.share)} · ${r.studies.length} ${r.studies.length === 1 ? "study" : "studies"}` : "none"));
    svg.append("g").selectAll("text").data(rows).join("text").attr("class", "label").attr("x", (r) => x(r.emp) + 5).attr("y", (r) => y(r.k) + y.bandwidth() - 2)
      .style("font-size", "11px").style("fill", "var(--muted)").text((r) => pct(r.emp));
    tips.mark(ev.filter((r) => r.studies.length), (r) => {
      const ss = [...r.studies].sort((a, b) => a.localeCompare(b));
      const out = describeCount(r.full, "studies", ss.length, ss, r.tasks.slice(0, 12).map(({ t, s }) => ({ unit: "entries", row: t.i, study: s })), [{ column: "soc_major_group", label: "Occupation", value: null }]);
      out.values.push({ label: "share of the studies", value: pct(r.share) }, { label: "share of US jobs", value: pct(r.emp) });
      return out;
    });

    const top3 = [...rows].sort((a, b) => b.emp - a.emp).slice(0, 3);
    const none = rows.filter((r) => !r.studies.length).length;
    const mil = which === "all" ? [...outside.values()].reduce((s, v) => s + v.size, 0) : 0;
    const usAll = [...countries.keys()].filter(inUS).length, alsoElse = keep.filter(([s]) => countries.get(s).size > 1).length;
    note.innerHTML = (which === "us"
      ? `${usAll} of the ${nAll} studies ran in the US, and ${keep.length} of them set at least one task in an occupation group; ${alsoElse} of these ${keep.length} also ran in other countries. With so few studies, one study moves a bar by several points. `
      : `${keep.length} of the ${nAll} studies set at least one task in an occupation group. The US job mix stands in for the job mix of a rich economy, where most of the studies ran. `)
      + `A study with tasks in several groups is split evenly between them, so both bars add up to 100%. `
      + `The three largest groups, ${top3.map((r) => r.title).join(", ")}, hold ${pct(d3.sum(top3, (r) => r.emp))} of US jobs and ${pct(d3.sum(top3, (r) => r.share))} of the studies. `
      + (none ? `${none} of the 22 groups have no study at all. ` : "")
      + (mil ? `${mil} ${mil === 1 ? "study" : "studies"} on military work ${mil === 1 ? "is" : "are"} left out, since the job counts cover civilian work only. ` : "")
      + `Occupations are SOC 2018 major groups. Jobs: US Bureau of Labor Statistics, Occupational Employment and Wage Statistics, May 2025.`;
  }
}
