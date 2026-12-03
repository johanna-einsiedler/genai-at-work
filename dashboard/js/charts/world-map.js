// world-map.js — where the studies ran: each country shaded by the number of studies with people from it (the user, 3 Dec 2026).
// The map, its projection and its blues follow the adoption map on the Home page (home_adoption.js). A study counts once in every
// country its arms name (charts/timeline-bars.js counts studies the same way: a trial reported twice is one study). The arms'
// `countries` column is free text, so the names are mapped to the map's ISO codes here; a region ("Europe") or "online,
// unspecified" names no country and is counted in the line under the map. Hover a country for its count and studies; a click
// pins the passages its countries were read from.
import { svgIn, widthOf, describeCount, summarizeList, hash01 } from "./shared.js";

const d3 = window.d3;

// the names the extraction wrote, mapped to the ISO 3166 codes of data/adoption/world-110m.json (Taiwan is CN-TW there, set to TW)
const ISO = {
  "united states": "US", "us": "US", "usa": "US", "china": "CN", "united kingdom": "GB", "uk": "GB", "germany": "DE", "italy": "IT",
  "france": "FR", "south korea": "KR", "austria": "AT", "spain": "ES", "indonesia": "ID", "kenya": "KE", "netherlands": "NL",
  "south africa": "ZA", "taiwan": "TW", "kazakhstan": "KZ", "philippines": "PH", "romania": "RO", "portugal": "PT", "argentina": "AR",
  "peru": "PE", "mexico": "MX", "norway": "NO", "india": "IN", "qatar": "QA", "australia": "AU",
};
const REGION = new Set(["europe", "european union", "central europe", "asia", "americas"]);
const UNSAID = new Set(["online, unspecified", "unspecified", ""]);
const names = (v) => (Array.isArray(v) ? v : [v]).flatMap((x) => String(x ?? "").split(";")).map((x) => x.trim().toLowerCase());

// study → the ISO codes of its arms, and the arms behind each (for the pinned passages)
export function studiesByCountry(model) {
  const byIso = new Map(), unknown = new Set(), regionOnly = new Set(), unsaidOnly = new Set(), all = new Set();
  for (const p of model.papers) all.add(p.study);
  const isoOfStudy = new Map(), regionOf = new Map();
  for (const p of model.papers) for (const a of p.arms) {
    for (const n of names(a.get("countries"))) {
      const iso = ISO[n];
      if (iso) {
        if (!isoOfStudy.has(p.study)) isoOfStudy.set(p.study, new Set()); isoOfStudy.get(p.study).add(iso);
        if (!byIso.has(iso)) byIso.set(iso, { studies: new Set(), arms: new Map() });
        const c = byIso.get(iso); c.studies.add(p.study);
        if (!c.arms.has(p.study)) c.arms.set(p.study, []); if (c.arms.get(p.study).length < 2) c.arms.get(p.study).push(a);
      } else if (REGION.has(n)) regionOf.set(p.study, true);
      else if (!UNSAID.has(n)) unknown.add(n);
    }
  }
  for (const s of all) if (!isoOfStudy.has(s)) (regionOf.get(s) ? regionOnly : unsaidOnly).add(s);
  if (unknown.size) console.warn("world-map: country names with no ISO code:", [...unknown]);
  return { byIso, regionOnly, unsaidOnly, total: all.size, mapped: isoOfStudy.size };
}

export function drawStudyMap(root, model, { world, tips }) {
  const { byIso, regionOnly, unsaidOnly, total, mapped } = studiesByCountry(model);
  root.innerHTML = `<h3>Where the studies took place</h3>`;
  // five blues as on the Home page's adoption map, one per band of study counts; no study in a light grey that stands off the
  // white card (the user, 3 Dec 2026), and the first blue a shade stronger so that it does not read lighter than the grey
  const BANDS = [[1, 1, "#ddefff"], [2, 4, "var(--blue)"], [5, 9, "var(--blue-deep)"], [10, 19, "var(--c1d)"], [20, Infinity, "var(--blue-text)"]];
  const fillOf = (n) => (n ? BANDS.find(([lo, hi]) => n >= lo && n <= hi)[2] : "var(--line)");
  const leg = document.createElement("div"); leg.className = "legend";
  leg.innerHTML = BANDS.map(([lo, hi, c]) => `<span><i class="sw" style="background:${c}"></i>${hi === Infinity ? `${lo} or more` : lo === hi ? lo : `${lo}–${hi}`}</span>`).join("")
    + `<span><i class="sw" style="background:var(--line)"></i>none</span>`;
  root.appendChild(leg);

  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const W = Math.min(980, widthOf(body)), H = Math.round(W * 0.5);
  const features = (world.features || []).filter((f) => f.id !== "AQ");
  const proj = d3.geoNaturalEarth1().fitExtent([[6, 6], [W - 6, H - 6]], { type: "FeatureCollection", features });
  const path = d3.geoPath(proj);
  const svg = svgIn(body, W, H, "Number of studies by country");
  const nOf = (f) => (byIso.get(f.id) ? byIso.get(f.id).studies.size : 0);
  svg.append("g").selectAll("path").data(features.filter((f) => !nOf(f))).join("path")
    .attr("d", path).attr("fill", "var(--line)").attr("stroke", "#ffffff").attr("stroke-width", 0.5);
  const marks = svg.append("g").selectAll("path").data(features.filter(nOf)).join("path")
    .attr("class", "mark").attr("d", path).attr("fill", (f) => fillOf(nOf(f))).style("stroke", "#ffffff").style("stroke-width", 0.5);
  tips.mark(marks, (f) => {
    const c = byIso.get(f.id), studies = [...c.studies].sort((a, b) => a.localeCompare(b));
    const rows = studies.flatMap((s) => c.arms.get(s).map((a) => ({ unit: "arms", row: a.i, study: s })));
    const d = describeCount(f.properties?.name || f.id, "studies", c.studies.size, studies, rows, [{ column: "countries", label: "Countries", value: null }]);
    d.note = `Studies: ${summarizeList(studies, 8)}`;
    return d;
  });

  const note = document.createElement("p"); note.className = "findings";
  note.innerHTML = `${mapped} of the ${total} studies name at least one country where their participants were.`
    + (unsaidOnly.size ? ` ${unsaidOnly.size} ran online or do not say where.` : "")
    + (regionOnly.size ? ` ${regionOnly.size} name only a region, such as Europe.` : "")
    + ` A study with people from several countries counts in each of them.`;
  root.appendChild(note);
}

// ── sample size by world region and by income group (the user, 3 Dec 2026) ─────────────────────────────────────────────────────
// World Bank regions and income groups, FY2027 (1 July 2026, on 2025 GNI per capita): the Data Help Desk's table of country and
// lending groups, datahelpdesk.worldbank.org/knowledgebase/articles/906519, read on 3 Dec 2026
const WB = {
  US: ["North America", "high"], GB: ["Europe & Central Asia", "high"], DE: ["Europe & Central Asia", "high"], IT: ["Europe & Central Asia", "high"],
  FR: ["Europe & Central Asia", "high"], AT: ["Europe & Central Asia", "high"], ES: ["Europe & Central Asia", "high"], NL: ["Europe & Central Asia", "high"],
  RO: ["Europe & Central Asia", "high"], PT: ["Europe & Central Asia", "high"], NO: ["Europe & Central Asia", "high"], KZ: ["Europe & Central Asia", "upper"],
  KR: ["East Asia & Pacific", "high"], TW: ["East Asia & Pacific", "high"], AU: ["East Asia & Pacific", "high"], CN: ["East Asia & Pacific", "upper"],
  ID: ["East Asia & Pacific", "upper"], PH: ["East Asia & Pacific", "upper"], AR: ["Latin America & Caribbean", "upper"], PE: ["Latin America & Caribbean", "upper"],
  MX: ["Latin America & Caribbean", "upper"], ZA: ["Sub-Saharan Africa", "upper"], KE: ["Sub-Saharan Africa", "lower"], IN: ["South Asia", "lower"],
  QA: ["Middle East & North Africa", "high"],
};
const EUROPE = new Set(["europe", "european union", "central europe"]);   // a region that names a World Bank region; "Asia", "Americas" do not
const INCOME = { high: ["High income", "var(--c1d)"], upper: ["Upper-middle income", "var(--c2d)"], lower: ["Lower-middle income", "var(--c5d)"],
  mixed: ["Several income groups", "var(--grey-deep)"], none: ["Online or not stated", "var(--paper)"] };
const REGIONS = ["North America", "Europe & Central Asia", "East Asia & Pacific", "Latin America & Caribbean", "Sub-Saharan Africa", "South Asia",
  "Middle East & North Africa", "Several regions", "Online or not stated"];
const countryName = new Intl.DisplayNames(["en"], { type: "region" });
const fval = (x) => (x && typeof x === "object" && "value" in x ? x.value : x);

export function studySamples(model) {
  const out = [];
  for (const [study, ps] of d3.group(model.papers, (p) => p.study)) {
    const iso = new Set(); let europe = false;
    for (const p of ps) for (const a of p.arms) for (const n of names(a.get("countries"))) { if (ISO[n]) iso.add(ISO[n]); else if (EUROPE.has(n)) europe = true; }
    // the number analysed: the largest a report of the study gives (-1 and none: not stated)
    const sized = ps.map((p) => ({ p, n: +fval((p.fields || {}).sample_size) })).filter((x) => x.n > 0).sort((a, b) => b.n - a.n)[0];
    if (!sized) continue;
    const regions = new Set([...iso].map((c) => WB[c][0])), incomes = new Set([...iso].map((c) => WB[c][1]));
    const region = regions.size > 1 ? "Several regions" : regions.size ? [...regions][0] : europe ? "Europe & Central Asia" : "Online or not stated";
    const income = incomes.size > 1 ? "mixed" : incomes.size ? [...incomes][0] : "none";
    const f = sized.p.fields.sample_size, unit = String(fval((sized.p.fields || {}).unit_of_analysis) || "");
    out.push({ study, n: sized.n, region, income, iso: [...iso], unit, quote: f && f.quote, page: f && f.page, arms: ps.flatMap((p) => p.arms) });
  }
  return out;
}

export function drawSampleByRegion(root, model, { tips }) {
  const all = studySamples(model), state = { by: "region" };
  root.innerHTML = `<h3>How large the studies are, by where they took place</h3>`;
  const c = document.createElement("div"); c.className = "controls";
  c.innerHTML = `<button class="seg on" data-by="region" aria-pressed="true">By world region</button><button class="seg" data-by="income" aria-pressed="false">By income group</button>`;
  c.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { state.by = b.dataset.by; c.querySelectorAll("button").forEach((o) => { const on = o === b; o.classList.toggle("on", on); o.setAttribute("aria-pressed", String(on)); }); draw(); }));
  root.appendChild(c);
  const leg = document.createElement("div"); leg.className = "legend";
  leg.innerHTML = Object.entries(INCOME).filter(([k]) => all.some((s) => s.income === k)).map(([, v]) => v).map(([l, col]) => `<span><i class="sw round" style="background:${col};border:1px solid var(--blue-text)"></i>${l}</span>`).join("") + `<span><i class="sw" style="background:var(--ink);width:2px"></i>median</span>`;
  root.appendChild(leg);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const note = document.createElement("p"); note.className = "findings"; root.appendChild(note);
  draw();

  function draw() {
    body.replaceChildren();
    const keyOf = (s) => (state.by === "region" ? s.region : INCOME[s.income][0]);
    const order = state.by === "region" ? REGIONS : Object.values(INCOME).map((x) => x[0]);
    const groups = order.map((k) => ({ k, ss: all.filter((s) => keyOf(s) === k) })).filter((g) => g.ss.length);
    const rowH = 46, m = { l: 190, r: 120, t: 10, b: 34 }, W = Math.min(980, widthOf(body)), H = m.t + groups.length * rowH + m.b;
    const x = d3.scaleLog().domain([70, d3.max(all, (s) => s.n) * 1.5]).range([m.l, W - m.r]);
    const svg = svgIn(body, W, H, `Sample size of each study ${state.by === "region" ? "by world region" : "by income group"}`);
    svg.append("g").attr("class", "grid").selectAll("line").data(x.ticks(6).filter((t) => /^[1]/.test(String(t)))).join("line").attr("x1", x).attr("x2", x).attr("y1", m.t).attr("y2", H - m.b);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - m.b})`).call(d3.axisBottom(x).ticks(6, "~s"));
    svg.append("text").attr("class", "axislabel").attr("text-anchor", "end").attr("x", W - m.r).attr("y", H - 4).text("number analysed (log scale)");
    const row = svg.append("g").selectAll("g").data(groups).join("g").attr("transform", (g, i) => `translate(0,${m.t + i * rowH + rowH / 2})`);
    row.append("text").attr("class", "rowlabel").attr("x", m.l - 10).attr("y", 4).attr("text-anchor", "end").text((g) => g.k);
    row.append("line").attr("x1", m.l).attr("x2", W - m.r).style("stroke", "var(--line-soft)");
    const med = (g) => d3.median(g.ss, (s) => s.n);
    row.append("line").attr("x1", (g) => x(med(g))).attr("x2", (g) => x(med(g))).attr("y1", -rowH / 2 + 6).attr("y2", rowH / 2 - 6).style("stroke", "var(--ink)").style("stroke-width", 2);
    row.append("text").attr("class", "label").attr("x", W - m.r + 10).attr("y", 4).style("font-size", "12px")
      .text((g) => `${g.ss.length} ${g.ss.length === 1 ? "study" : "studies"}, median ${d3.format(",")(Math.round(med(g)))}`);
    const dots = row.selectAll("circle").data((g) => g.ss).join("circle").attr("class", "mark")
      .attr("cx", (s) => x(s.n)).attr("cy", (s) => (hash01(s.study) - 0.5) * (rowH - 18)).attr("r", 4.5)
      .style("fill", (s) => INCOME[s.income][1]).style("stroke", "var(--blue-text)").style("stroke-width", 1).style("opacity", 0.9);
    tips.mark(dots, (s) => {
      const rows = s.arms.slice(0, 3).map((a) => ({ unit: "arms", row: a.i, study: s.study }));
      const d = describeCount(s.study, "analysed", s.n, [s.study], rows, [{ column: "countries", label: "Countries", value: null }, { column: "n_arm", label: "People in the arm", value: null }]);
      d.note = `Where: ${s.iso.length ? s.iso.map((c) => countryName.of(c)).join(", ") : "online or not stated"} · ${s.region} · ${INCOME[s.income][0]}`
        + (s.unit && s.unit !== "individual" ? `\nUnit analysed: ${s.unit.replace(/^other:\s*/, "")}` : "")
        + (s.quote ? `\nSample size read from: “${s.quote}”${s.page ? ` (p. ${s.page})` : ""}` : "");
      return d;
    });
    const nonPeople = all.filter((s) => s.unit && s.unit !== "individual").length;
    note.innerHTML = `${all.length} studies with a stated sample size, each a dot. The number is the sample the study analysed: people in most studies, teams or other units in ${nonPeople}. `
      + (state.by === "region" ? `A study with people from more than one World Bank region is under Several regions. ` : `A study with people from countries in different income groups is under Several income groups. `)
      + `Regions and income groups are the World Bank's for its 2027 fiscal year (July 2026).`;
  }
}
