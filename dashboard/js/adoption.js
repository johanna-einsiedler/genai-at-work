/* Adoption (Beta) page — cross-platform AI usage & applicability comparison.
   Reads data/adoption/adoption.json and renders Sections 01 (What the data covers),
   02 (Adoption by occupation), 03 (Adoption by geography), and 04 (Time series planned). */

const PLATFORMS = [
  { key: "anth",  label: "Anthropic (AEI)",     short: "Anthropic", unit: "%",     color: "var(--c2)", deep: "var(--c2d)", fmt: v => `${v.toFixed(1)}%`,  fmt2: v => `${v.toFixed(2)}%`,  colTitle: "Anthropic R6 (US %)" },
  { key: "oai",   label: "OpenAI (Signals)",    short: "OpenAI",    unit: "%",     color: "var(--c6)", deep: "var(--c6d)", fmt: v => `${v.toFixed(1)}%`,  fmt2: v => `${v.toFixed(2)}%`,  colTitle: "OpenAI R2 (IWA→SOC %)" },
  { key: "atlas", label: "Google ATLAS (v1)",   short: "ATLAS",     unit: "%",     color: "var(--c1)", deep: "var(--c1d)", fmt: v => `${v.toFixed(1)}%`,  fmt2: v => `${v.toFixed(2)}%`,  colTitle: "Google ATLAS v1 (US %)" },
  { key: "ms",    label: "Microsoft (Tomlinson)", short: "Microsoft", unit: "score", color: "var(--c3)", deep: "var(--c3d)", fmt: v => v.toFixed(3),       fmt2: v => v.toFixed(3),       colTitle: "Microsoft (0–1 score)" },
];

/* Compact coverage table: dimensions as columns, platforms split into US vs. Outside US.
   Each cell is [shortText, hoverDetail]. Hovering or clicking any cell reveals the details. */
const COVERAGE_PLATFORMS = [
  {
    platform: "Anthropic (AEI)",
    color: "var(--c2)",
    rows: [
      {
        region: "US", cls: "us",
        geo: ["National + 51 states", "Claude.ai published at US national and state/DC level, including per-capita Anthropic Usage Index (usage share ÷ working-age population share). 1p API is Global only."],
        occDet: ["632 detailed", "6-digit detailed SOC usage shares (pct) for US national and US states (subject to sample floor)."],
        occMaj: ["22 major", "All 22 civilian 2-digit SOC major groups, with full collaboration, autonomy, and education/time metrics."],
        tasks: ["1,685 O*NET tasks", "Full 4-level O*NET hierarchy: Tasks, Detailed Work Activities (DWA), Intermediate Work Activities (IWA), and Generalized Work Activities (GWA)."],
        usage: ["Automation & augmentation", "Classifies each conversation into automation (AI executes the task directly, e.g., directive or feedback loop) vs. augmentation (iterative collaboration, learning, or validation), plus AI autonomy (1–5 scale), multitasking, and artifact types."],
        leisure: ["Work, personal & coursework", "Classifies every conversation into three mutually exclusive use cases — professional work, personal/everyday life, or academic coursework — plus a hierarchical request-topic taxonomy."],
        demo: ["—", "No user demographics (age/gender). Publishes estimated task-required years of human/AI education, not user characteristics."],
        time: ["Feb 2025 – May 2026 (6 snapshots)", "R1 (Feb 2025), R2 (Mar 2025), 1-week snapshots in Aug 2025 (R3), Nov 2025 (R4), Feb 2026 (R5), and two calendar-month snapshots Apr & May 2026 (R6)."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["120 countries · ~600 subregions", "Country and ISO-2 subregion coverage (subject to sample floors), with per-capita Anthropic Usage Index at country level."],
        occDet: ["505 detailed", "6-digit detailed SOC usage shares (pct) across non-US countries and subregions where sample floors are met."],
        occMaj: ["22 major", "2-digit SOC major groups with full metrics at country level (where sample floors are met)."],
        tasks: ["1,139 O*NET tasks", "Full O*NET hierarchy (Task, DWA, IWA, GWA) for countries and subregions; full metrics at Country GWA level."],
        usage: ["Automation & augmentation", "Automation vs. augmentation buckets, 5 collaboration patterns, AI autonomy (1–5), and time/education metrics published at Country Major Group and GWA levels."],
        leisure: ["Work, personal & coursework", "Share of conversations classified as professional work, personal/everyday life, or academic coursework, published by country and subregion."],
        demo: ["—", "No user demographics."],
        time: ["Aug 2025 – May 2026 (4 snapshots)", "Country and subregion breakdowns begin in R3 (Aug 2025), followed by R4 (Nov 2025), R5 (Feb 2026), and R6 (Apr & May 2026)."],
      },
    ],
  },
  {
    platform: "OpenAI (Signals)",
    color: "var(--c6)",
    rows: [
      {
        region: "US", cls: "us",
        geo: ["National + 51 states", "Monthly US national series plus quarterly US state/DC usage rankings and state-by-topic shares."],
        occDet: ["438 broad (crosswalked)", "No native SOC column; derived by crosswalking 165 quarterly O*NET IWAs to 438 broad SOCs via O*NET 30.2."],
        occMaj: ["22 major (crosswalked)", "Aggregated to 22 civilian 2-digit SOC major groups from the 438 crosswalked broad SOCs."],
        tasks: ["165 O*NET IWAs", "Quarterly work-related message shares across 165 O*NET Intermediate Work Activities (US national; no state-level IWA split)."],
        usage: ["Ask, Do & Express", "Classifies ChatGPT messages by user intent: Ask (seeking information or advice to inform decisions), Do (producing outputs such as drafting, coding, or editing), and Express (personal reflection, play, or creative expression). Reported monthly by work status, plus plan type."],
        leisure: ["Work, non-work & school", "Classifies messages as work-related vs. non-work (and separately identifies schoolwork), alongside coarse everyday topics such as writing, practical guidance, and self-expression."],
        demo: ["Age & gender", "Monthly age-group and gender shares (overall and crossed with topics) for the US."],
        time: ["Jul 2024 – Sep 2026 (monthly & qtr)", "Continuous monthly series (27 months, Jul 2024 – Sep 2026) for topics, work & demographics; continuous quarterly series (7 quarters, Q1 2025 – Q3 2026) for IWAs and US states."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["159 countries (93 w/ work activities)", "All 159 non-US countries have monthly topics, work/non-work, and broad demographics; 93 of them (94 including the US) also have quarterly O*NET work activities (IWAs) used to map occupations."],
        occDet: ["438 broad (93 countries)", "Derived via O*NET IWA→SOC crosswalk for the 93 non-US countries with IWA data (94 including US). The other 66 countries have topics & demographics only."],
        occMaj: ["22 major (93 countries)", "Aggregated to 22 SOC major groups for the 93 non-US countries with IWA data."],
        tasks: ["165 O*NET IWAs (93 countries)", "Quarterly work-related message shares across 165 O*NET Intermediate Work Activities in 93 non-US countries (94 incl. US)."],
        usage: ["Ask, Do & Express", "Monthly intent shares across countries: Ask (information/advice), Do (generating outputs like writing or code), and Express (personal reflection or creative expression)."],
        leisure: ["Work & non-work", "Monthly work-related vs. non-work message shares and coarse non-work topics across 159 non-US countries."],
        demo: ["Age (152) & gender (147)", "Monthly age-group shares for 152 non-US countries (153 incl. US) and gender shares for 147 non-US countries (148 incl. US), overall and by topic."],
        time: ["Jul 2024 – Sep 2026 (monthly & qtr)", "Continuous monthly series (Jul 2024 – Sep 2026) for 159 countries; continuous quarterly IWAs (Q1 2025 – Q3 2026) for 93 non-US countries."],
      },
    ],
  },
  {
    platform: "Google ATLAS (v1)",
    color: "var(--c1)",
    rows: [
      {
        region: "US", cls: "us",
        geo: ["National + 51 states", "Geographic adoption & intensity index (plus top 3 languages and occupations) for all 51 US states/DC; full occupation and household tables at US national level."],
        occDet: ["335 broad", "US broad SOC usage shares published directly in atlas_v1_work_occupations.csv."],
        occMaj: ["22 major", "All 22 civilian major groups (US 2-digit usage shares summed from broad SOCs; automation & cognitive shares published directly at major level)."],
        tasks: ["Non-routine cognitive share", "No per-task rows; publishes the share of each major group's work interactions classified as non-routine cognitive tasks (following Autor & Thompson 2025)."],
        usage: ["Full automation share", "Estimated percentage of work interactions where users asked the AI for end-to-end task execution rather than iterative back-and-forth co-piloting (published at major-group level)."],
        leisure: ["Household & leisure (ATUS)", "Maps personal/non-work interactions to the U.S. Bureau of Labor Statistics' American Time Use Survey (ATUS) 3-tier taxonomy (e.g., household chores, shopping, education, socializing, leisure) across 10 weekly time blocks (weekday working hours, evenings, weekends)."],
        demo: ["Top 3 languages (shares)", "Publishes the top 3 languages and their percentage shares for the US and each of the 51 states/DC; no user age or gender."],
        time: ["Apr 2026 (1 snapshot)", "Single 1-month snapshot from April 2026 covering Gemini App, Google AI Mode, and Gemini API."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["217 countries", "Overall country adoption & intensity index (plus top 3 languages and top 3 occupations) for 217 non-US countries/territories; full occupation & household tables are Global only."],
        occDet: ["Global only (375 broad)", "Published as a single Global aggregate (375 broad SOCs); not broken down by individual non-US country."],
        occMaj: ["Global only (22 major)", "Published at Global aggregate level only; not broken down by individual non-US country."],
        tasks: ["Global task saturation", "Measures how broadly AI is used across an occupation's task bundle: the percentage of an occupation's O*NET tasks with observed AI use above a lower threshold (≥25 distinct users, 'non-negligible') or higher threshold (≥100 users, 'intensive'). Reported at Global level only."],
        usage: ["Global full automation", "Estimated share of work interactions requesting end-to-end task execution rather than iterative co-piloting — published at Global major-group level only."],
        leisure: ["Global household & leisure", "Maps personal/non-work interactions to the 3-tier American Time Use Survey (ATUS) household & leisure taxonomy across 10 weekly time blocks — Global aggregate only."],
        demo: ["Top 3 languages (shares)", "Publishes the top 3 languages and their percentage shares for each of the 217 non-US countries/territories; no user age or gender."],
        time: ["Apr 2026 (1 snapshot)", "Single 1-month snapshot from April 2026."],
      },
    ],
  },
  {
    platform: "Microsoft (Tomlinson)",
    color: "var(--c3)",
    rows: [
      {
        region: "US", cls: "us",
        geo: ["National only", "US national sample of Bing Copilot conversations; no state or regional breakdown."],
        occDet: ["785 detailed", "785 detailed 6-digit SOCs (roll up to 440 broad SOCs). Reports AI applicability score rather than usage share."],
        occMaj: ["22 major (rolled up)", "Unweighted mean of 6-digit SOC applicability scores across the 22 civilian major groups."],
        tasks: ["—", "Mapped via O*NET IWAs internally, but the public CSV publishes 6-digit SOC scores only."],
        usage: ["AI applicability score", "0–1 composite score from US Bing Copilot conversations combining how often Copilot successfully completes an occupation's work activities with how much of the occupation's overall scope those activities cover. Measures applicability, not a usage share summing to 100%."],
        leisure: ["—", "Workplace task applicability only; no leisure or personal use."],
        demo: ["—", "No user demographics."],
        time: ["Jan – Sep 2024 (1 snapshot)", "Single 9-month pooled snapshot of US Bing Copilot conversations (Jan–Sep 2024)."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["—", "No data outside the United States."],
        occDet: ["—", ""],
        occMaj: ["—", ""],
        tasks: ["—", ""],
        usage: ["—", ""],
        leisure: ["—", ""],
        demo: ["—", ""],
        time: ["—", ""],
      },
    ],
  },
];

const state = {
  sortMajor: "mean_pctile", // "mean_pctile" | "anth" | "oai" | "atlas" | "ms"
  scaleMode: "max",         // "max" | "shared"
  selectedMajor: null,      // e.g. "15-0000" or null
  broadGeo: "us",           // "us" | "global"
  broadSort: "mean_pctile", // "mean_pctile" | "anth" | "oai" | "atlas" | "ms"
  broadQuery: "",
  broadShowAll: false,
  selectedCountry: "US",
  selectedRegion: null,     // null (country view) or region name ("Europe", etc.)
  anthShowAllOcc: false,
  netLevel: "broad",        // "broad" | "detailed"
  netMetric: "class",       // default to Occupation class so structure is immediately clear
  netQuery: "",
  demoView: "gender_bar",   // "gender_bar" | "gender_trend" | "age_bar"
  gdpMode: "all",           // "all" | "anth" | "atlas" | "oai" | "anth_cont"
  regOccLevel: "major",     // "major" (Anthropic + OpenAI) | "det6" (Anthropic 6-digit only)
  trendTab: "anth",         // "anth" | "oai_occ" | "oai_topics"
  trendOaiGeo: "global",    // "global" | "us"
};

let tipEl = null;
function ensureTip() {
  if (!tipEl) {
    tipEl = document.createElement("div");
    tipEl.className = "ml-tip";
    tipEl.style.display = "none";
    document.body.appendChild(tipEl);
  }
  return tipEl;
}
function showTip(ev, html) {
  const t = ensureTip();
  t.innerHTML = html;
  t.style.display = "block";
  moveTip(ev);
}
function moveTip(ev) {
  if (!tipEl || tipEl.style.display === "none") return;
  const pad = 14;
  const w = tipEl.offsetWidth || 300;
  const h = tipEl.offsetHeight || 120;
  let x = ev.clientX + pad;
  let y = ev.clientY + pad;
  if (x + w > window.innerWidth - 10) x = Math.max(10, ev.clientX - w - pad);
  if (y + h > window.innerHeight - 10) y = Math.max(10, ev.clientY - h - pad);
  tipEl.style.left = `${x}px`;
  tipEl.style.top = `${y}px`;
}
function hideTip() {
  if (tipEl) tipEl.style.display = "none";
}

function esc(s) {
  return String(s ?? "").replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
}

function shortMajorTitle(title) {
  return title.replace(/ Occupations$/, "");
}

/* ── Section 01: What the data covers ──────────────────────────────────── */
function drawCoverageMatrix() {
  const host = document.getElementById("data-coverage");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Dataset coverage by geography and dimension";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Each platform is split from broader to more particular (Outside US on top, US below). Click any column heading (↓) to jump to that section on this page; hover or click any cell for methodological details.";
  host.appendChild(cap);

  /* Ordered as a Table of Contents matching the page sections top-to-bottom */
  const cols = [
    ["time",    "Time span",                "#time-coverage"],
    ["demo",    "Demographics & languages", "#demographics"],
    ["geo",     "Geography",                "#geography"],
    ["occDet",  "Occupation granularity",   "#occupation"],
    ["occMaj",  "Major groups",             "#major-groups"],
    ["tasks",   "Tasks / IWAs",             "#occ-network"],
    ["usage",   "Usage type",               "#time-trends"],
    ["leisure", "Leisure / non-work",       "#geo-explorer"],
  ];

  const wrap = document.createElement("div");
  wrap.className = "tablewrap";
  const table = document.createElement("table");
  table.className = "cov-table";
  table.innerHTML = `<thead><tr><th>Platform</th><th>Region</th>${cols.map(([, l, href]) =>
    `<th><a class="cov-th-link" href="${href}">${esc(l)}<span class="cov-arrow" aria-hidden="true">↓</span></a></th>`
  ).join("")}</tr></thead>`;
  const tbody = document.createElement("tbody");

  COVERAGE_PLATFORMS.forEach(p => {
    /* Display Outside US first (broader), then US (particular) */
    const orderedRows = [...p.rows].sort((a, b) => (a.cls === "nonus" ? -1 : 1) - (b.cls === "nonus" ? -1 : 1));
    orderedRows.forEach((r, idx) => {
      const tr = document.createElement("tr");
      if (idx === 0) tr.className = "cov-group-start";

      if (idx === 0) {
        const tdPlat = document.createElement("td");
        tdPlat.rowSpan = p.rows.length;
        tdPlat.innerHTML = `<span style="display:inline-flex;align-items:center;gap:7px;"><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:${p.color};flex:none;"></i><strong>${esc(p.platform)}</strong></span>`;
        tr.appendChild(tdPlat);
      }

      const tdReg = document.createElement("td");
      tdReg.innerHTML = `<span class="cov-pill ${r.cls}">${esc(r.region)}</span>`;
      tr.appendChild(tdReg);

      cols.forEach(([key, colLabel]) => {
        const [val, detail] = r[key];
        const td = document.createElement("td");
        if (val === "—") {
          td.className = "cov-dim-none";
          td.textContent = "—";
        } else {
          td.innerHTML = `<span>${esc(val)}</span>`;
        }
        if (detail) {
          td.classList.add("cov-has-tip");
          td.tabIndex = 0;
          const html = `
            <div class="ml-title">${esc(p.platform)} · ${esc(r.region)}</div>
            <div class="ml-meta">${esc(colLabel)}</div>
            <div class="ml-note">${esc(detail)}</div>
          `;
          td.addEventListener("mouseenter", ev => showTip(ev, html));
          td.addEventListener("mousemove", ev => moveTip(ev));
          td.addEventListener("mouseleave", hideTip);
          td.addEventListener("click", ev => showTip(ev, html));
          td.addEventListener("focus", () => {
            const rect = td.getBoundingClientRect();
            showTip({ clientX: rect.left + 12, clientY: rect.bottom }, html);
          });
          td.addEventListener("blur", hideTip);
        }
        tr.appendChild(td);
      });

      tbody.appendChild(tr);
    });
  });

  table.appendChild(tbody);
  wrap.appendChild(table);
  host.appendChild(wrap);
}

function drawTimeSeries() {
  const host = document.getElementById("time-coverage");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Time span & cadence";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Solid fill indicates a continuous monthly or quarterly series; shaded (hatched) fill indicates a discrete snapshot or pooled window. Hover any bar for exact dates.";
  host.appendChild(cap);

  const leg = document.createElement("div");
  leg.className = "legend";
  leg.style.marginBottom = "8px";
  leg.innerHTML = `
    <span><i class="sw" style="background:var(--c6)"></i>Continuous series</span>
    <span><i class="sw hatch"></i>Discrete snapshot</span>
  `;
  host.appendChild(leg);

  // Month index: 0 = Jan 2024, 12 = Jan 2025, 24 = Jan 2026, 33 = Oct 2026
  const rows = [
    {
      label: "Microsoft (Tomlinson)",
      color: "var(--c3)",
      hatchId: "hatch-ms",
      cadence: "Single 9-month pooled snapshot",
      dates: "Jan – Sep 2024",
      segments: [
        { start: 0, end: 9, kind: "snapshot", detail: "Jan–Sep 2024 pooled sample of US Bing Copilot conversations. Not a monthly series." },
      ],
    },
    {
      label: "OpenAI (Signals)",
      color: "var(--c6)",
      hatchId: "hatch-oai",
      cadence: "Continuous monthly (27 mo) + quarterly (7 qtrs)",
      dates: "Jul 2024 – Sep 2026 (IWAs & US states from Q1 2025)",
      splitAt: 12,
      splitNote: "Q1 2025: +IWAs & US states (qtr)",
      segments: [
        { start: 6, end: 33, kind: "continuous", step: 1, detail: "Continuous monthly series (Jul 2024 – Sep 2026, 27 months) for topics, work/non-work, ask/do/express & demographics. From Jan 2025 (Q1 2025), adds continuous quarterly O*NET IWAs (94 countries) and US state rankings." },
      ],
    },
    {
      label: "Anthropic (AEI R1–R6)",
      color: "var(--c2)",
      hatchId: "hatch-anth",
      cadence: "6 discrete snapshots (1-wk in R3–R5; 1-mo in R6)",
      dates: "Early 2025 (R1–R2); Aug & Nov 2025; Feb, Apr & May 2026",
      connector: [12, 29],
      segments: [
        { start: 12.0, end: 13.0, kind: "snapshot", short: "R1", detail: "Release 1 (published Feb 2025): Global O*NET task & automation/augmentation snapshot." },
        { start: 14.0, end: 15.0, kind: "snapshot", short: "R2", detail: "Release 2 (published Mar 2025): Claude 3.7 Sonnet snapshot." },
        { start: 19.1, end: 19.4, kind: "snapshot", short: "R3", detail: "Release 3 (Aug 4–11, 2025): 1-week snapshot adding country & US state geography." },
        { start: 22.4, end: 22.7, kind: "snapshot", short: "R4", detail: "Release 4 (Nov 13–20, 2025): 1-week snapshot (Claude.ai & 1p API)." },
        { start: 25.1, end: 25.4, kind: "snapshot", short: "R5", detail: "Release 5 (Feb 5–12, 2026): 1-week snapshot (Claude.ai & 1p API)." },
        { start: 27.0, end: 28.0, kind: "snapshot", short: "R6", detail: "Release 6 — Apr 2026 calendar-month snapshot (published Jun 2026)." },
        { start: 28.0, end: 29.0, kind: "snapshot", short: "",   detail: "Release 6 — May 2026 calendar-month snapshot (published Jun 2026)." },
      ],
    },
    {
      label: "Google ATLAS (v1)",
      color: "var(--c1)",
      hatchId: "hatch-atlas",
      cadence: "Single 1-month snapshot",
      dates: "Apr 2026",
      segments: [
        { start: 27, end: 28, kind: "snapshot", detail: "Single 1-month snapshot (April 2026) from Gemini App, Google AI Mode, and Gemini API." },
      ],
    },
  ];

  const W = 860, labelW = 195, rightPad = 24, topPad = 14, rowH = 42, bottomPad = 30;
  const H = topPad + rows.length * rowH + bottomPad;
  const x = d3.scaleLinear().domain([0, 34]).range([labelW, W - rightPad]);

  const fig = document.createElement("div");
  fig.className = "fig";
  fig.style.overflowX = "auto";
  host.appendChild(fig);

  const svg = d3.select(fig).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("min-width", "640px")
    .style("display", "block");

  const defs = svg.append("defs");
  [
    ["hatch-ms", "var(--c3)"],
    ["hatch-anth", "var(--c2)"],
    ["hatch-atlas", "var(--c1)"],
    ["hatch-oai", "var(--c6)"],
  ].forEach(([id, col]) => {
    const pat = defs.append("pattern")
      .attr("id", id)
      .attr("width", 7)
      .attr("height", 7)
      .attr("patternUnits", "userSpaceOnUse")
      .attr("patternTransform", "rotate(45)");
    pat.append("rect").attr("width", 7).attr("height", 7).attr("fill", "var(--paper)");
    pat.append("rect").attr("width", 3.8).attr("height", 7).attr("fill", col);
  });

  const ticks = [
    [0, "Jan 2024"],
    [6, "Jul 2024"],
    [12, "Jan 2025"],
    [18, "Jul 2025"],
    [24, "Jan 2026"],
    [30, "Jul 2026"],
  ];
  for (const [m, lbl] of ticks) {
    svg.append("line")
      .attr("x1", x(m)).attr("x2", x(m))
      .attr("y1", topPad).attr("y2", H - bottomPad)
      .attr("stroke", "var(--grid)");
    svg.append("text")
      .attr("x", x(m))
      .attr("y", H - 8)
      .attr("text-anchor", "middle")
      .attr("class", "axistitle")
      .text(lbl);
  }

  rows.forEach((row, i) => {
    const y = topPad + i * rowH;
    svg.append("text")
      .attr("x", labelW - 12)
      .attr("y", y + 19)
      .attr("text-anchor", "end")
      .attr("class", "rowlabel")
      .text(row.label);

    if (row.connector) {
      svg.append("line")
        .attr("x1", x(row.connector[0]))
        .attr("x2", x(row.connector[1]))
        .attr("y1", y + 14)
        .attr("y2", y + 14)
        .attr("stroke", "var(--line)")
        .attr("stroke-dasharray", "3 3");
    }

    row.segments.forEach(seg => {
      const x1 = x(seg.start);
      const rawW = x(seg.end) - x1;
      const w = Math.max(9, rawW);
      const isSnap = seg.kind === "snapshot";

      const rect = svg.append("rect")
        .attr("class", "mark ml-mark")
        .attr("x", x1)
        .attr("y", y + 4)
        .attr("width", w)
        .attr("height", 20)
        .attr("rx", 3)
        .attr("fill", isSnap ? `url(#${row.hatchId})` : row.color);

      if (seg.kind === "continuous" && seg.step) {
        for (let m = seg.start + seg.step; m < seg.end; m += seg.step) {
          svg.append("line")
            .attr("x1", x(m)).attr("x2", x(m))
            .attr("y1", y + 5).attr("y2", y + 23)
            .attr("stroke", "var(--stroke)")
            .attr("stroke-opacity", 0.2)
            .attr("pointer-events", "none");
        }
      }

      if (seg.short) {
        svg.append("text")
          .attr("x", seg.short === "R6" ? x(28.0) : x1 + w / 2)
          .attr("y", y + 35)
          .attr("text-anchor", "middle")
          .attr("class", "axistitle")
          .style("font-size", "10.5px")
          .text(seg.short);
      }

      rect.on("mouseenter", ev => showTip(ev, `
        <div class="ml-title">${esc(row.label)}${seg.short ? ` · ${esc(seg.short)}` : ""}</div>
        <div class="ml-meta">${isSnap ? "Discrete snapshot" : "Continuous series"}</div>
        <div class="ml-note">${esc(seg.detail)}</div>
      `))
      .on("mousemove", ev => moveTip(ev))
      .on("mouseleave", hideTip);
    });

    // Split marker on OpenAI's single row where quarterly IWAs & US states start (Q1 2025)
    if (row.splitAt != null) {
      const sx = x(row.splitAt);
      svg.append("line")
        .attr("x1", sx).attr("x2", sx)
        .attr("y1", y + 2).attr("y2", y + 27)
        .attr("stroke", "var(--ink)")
        .attr("stroke-width", 1.5);
      svg.append("text")
        .attr("x", sx + 4)
        .attr("y", y + 36)
        .attr("class", "axistitle")
        .style("font-size", "10.5px")
        .text(row.splitNote);
    }
  });

  // Collapsible table with exact dates & cadence
  const det = document.createElement("details");
  det.className = "table";
  det.innerHTML = `<summary>Show exact dates &amp; release cadence</summary>
    <div class="tablewrap"><table>
      <thead><tr><th>Platform</th><th>Cadence</th><th>Observation window(s)</th></tr></thead>
      <tbody>${rows.map(r => `<tr>
        <td><strong>${esc(r.label)}</strong></td>
        <td>${esc(r.cadence)}</td>
        <td>${esc(r.dates)}</td>
      </tr>`).join("")}</tbody>
    </table></div>`;
  host.appendChild(det);
}

/* ── Section 01C: How usage has shifted over time (Anthropic R1–R6 & OpenAI) */
function drawTimeTrends(trends) {
  const host = document.getElementById("time-trends");
  if (!host || !trends) return;
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "How usage has shifted over time";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  if (state.trendTab === "anth") {
    cap.textContent = "Top 8 SOC major groups across Anthropic AEI releases R1–R6 (Global, Feb 2025 – May 2026). Dashed segments connect discrete snapshots (R1–R5 mapped from O*NET tasks; R6 native SOC major groups). Computer & Math fell from 40% to 24% as Claude broadened into Sales, Arts & Media, and Education.";
  } else if (state.trendTab === "anth_collab") {
    cap.textContent = "Anthropic AEI R1–R6 (Global, Feb 2025 – May 2026): Automation vs. Augmentation totals (top two lines: Directive + Feedback loop vs. Task iteration + Learning + Validation) alongside the five underlying collaboration patterns.";
  } else if (state.trendTab === "oai_occ") {
    cap.textContent = "Top 8 SOC major groups across OpenAI Signals' 7 continuous quarters (Q1 2025 – Q3 2026, crosswalked from O*NET IWAs via broad SOCs). Overall rank order has been stable, with a steady shift toward Business & Finance, Management, and Office & Admin.";
  } else if (state.trendTab === "oai_ade") {
    cap.textContent = "OpenAI Signals R2 (Global work-related ChatGPT messages, Jul 2024 – Sep 2026): share classified as Doing (generating outputs), Asking (seeking information/advice), or Expressing.";
  } else {
    cap.textContent = "Global ChatGPT message shares across all 7 topic categories plus overall work-related share (dashed dark line), monthly from Jul 2024 to Sep 2026. Work-related share fell from 51.6% to 32.2% as Multimedia, Self-expression, and Seeking information expanded.";
  }
  host.appendChild(cap);

  const ctrl = document.createElement("div");
  ctrl.className = "controls";
  for (const [k, label] of [
    ["anth",        "Anthropic: Major occupations (R1–R6)"],
    ["anth_collab", "Anthropic: Automation & modes (R1–R6)"],
    ["oai_occ",     "OpenAI: Major occupations (Q1 2025 – Q3 2026)"],
    ["oai_topics",  "OpenAI: Global topics & work share"],
    ["oai_ade",     "OpenAI: Work Ask / Do / Express"],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.trendTab === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.trendTab = k; drawTimeTrends(trends); });
    ctrl.appendChild(b);
  }
  if (state.trendTab === "oai_occ") {
    const sp = document.createElement("span");
    sp.style.cssText = "width:10px;display:inline-block;";
    ctrl.appendChild(sp);
    for (const [k, label] of [["global", "Global mean"], ["us", "United States"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.trendOaiGeo === k ? " on" : "");
      b.textContent = label;
      b.addEventListener("click", () => { state.trendOaiGeo = k; drawTimeTrends(trends); });
      ctrl.appendChild(b);
    }
  }
  host.appendChild(ctrl);

  const PAL = ["var(--c1d)", "var(--c5d)", "var(--c2d)", "var(--c6d)", "var(--c3d)", "var(--c8d)", "var(--c9d)", "var(--c4d)"];
  const shortTitle = s => (s || "")
    .replace(/ and Related$/, "")
    .replace(/, Entertainment, Sports, and Media$/, " & Media")
    .replace(/ Instruction and Library$/, " & Library")
    .replace(/ and Administrative Support$/, " & Admin")
    .replace(/ and Financial Operations$/, " & Finance")
    .replace(/ and Mathematical$/, " & Math")
    .replace(/, Physical, and Social Science$/, " & Social Sci.")
    .replace(/ Practitioners and Technical$/, " Pract.");

  const W = 880, H = 340, padL = 48, padR = 175, padT = 18, padB = 34;
  const fig = document.createElement("div");
  fig.className = "fig";
  fig.style.overflowX = "auto";
  host.appendChild(fig);

  const svg = d3.select(fig).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("max-width", "880px")
    .style("min-width", "580px")
    .style("display", "block");

  // Helper to de-overlap right-hand labels
  function drawEndLabels(endLabels, xEnd) {
    endLabels.sort((a, b) => a.y0 - b.y0);
    const minGap = 15;
    for (let pass = 0; pass < 10; pass++) {
      for (let i = 1; i < endLabels.length; i++) {
        const diff = endLabels[i].yPos - endLabels[i - 1].yPos;
        if (diff < minGap) {
          const push = (minGap - diff) / 2;
          endLabels[i - 1].yPos -= push;
          endLabels[i].yPos += push;
        }
      }
      if (endLabels[0] && endLabels[0].yPos < padT) endLabels[0].yPos = padT;
      const last = endLabels[endLabels.length - 1];
      if (last && last.yPos > H - padB) last.yPos = H - padB;
    }
    endLabels.forEach(el => {
      if (Math.abs(el.yPos - el.y0) > 2) {
        svg.append("line")
          .attr("x1", xEnd + 5).attr("y1", el.y0)
          .attr("x2", xEnd + 14).attr("y2", el.yPos)
          .attr("stroke", el.color).attr("stroke-width", 1).attr("stroke-opacity", 0.65);
      }
      svg.append("text")
        .attr("x", xEnd + 17).attr("y", el.yPos + 4)
        .attr("class", "axistitle")
        .attr("font-weight", el.bold ? "600" : "400")
        .text(el.text);
    });
  }

  if (state.trendTab === "anth") {
    const snaps = trends.anthropic.snapshots;
    const mgs = trends.anthropic.top8;
    const x = d3.scaleLinear().domain([12.5, 29.0]).range([padL, W - padR]);
    const y = d3.scaleLinear().domain([0, 44]).range([H - padB, padT]);

    for (const v of [0, 10, 20, 30, 40]) {
      svg.append("line").attr("x1", padL).attr("x2", W - padR).attr("y1", y(v)).attr("y2", y(v)).attr("stroke", "var(--grid)");
      svg.append("text").attr("x", padL - 8).attr("y", y(v) + 4).attr("text-anchor", "end").attr("class", "axistitle").text(`${v}%`);
    }
    snaps.forEach(s => {
      svg.append("line").attr("x1", x(s.m)).attr("x2", x(s.m)).attr("y1", padT).attr("y2", H - padB).attr("stroke", "var(--grid)").attr("stroke-dasharray", "2 3");
      svg.append("text").attr("x", x(s.m)).attr("y", H - 10).attr("text-anchor", "middle").attr("class", "axistitle").style("font-size", "10.5px").text(s.id);
    });

    const lineGen = d3.line().defined(d => d[1] != null).x(d => x(d[0])).y(d => y(d[1]));
    const endLabels = [];

    mgs.forEach((mg, i) => {
      const col = PAL[i % PAL.length];
      const name = shortTitle(trends.major_titles[mg]);
      const pts = snaps.map(s => [s.m, s.vals[mg] ?? null]);
      svg.append("path").datum(pts).attr("fill", "none").attr("stroke", col).attr("stroke-width", 2).attr("stroke-dasharray", "4 3").attr("d", lineGen);

      const firstV = pts[0][1];
      const lastV = pts[pts.length - 1][1];
      snaps.forEach(s => {
        const v = s.vals[mg];
        if (v == null) return;
        svg.append("circle")
          .attr("cx", x(s.m)).attr("cy", y(v)).attr("r", 3.8)
          .attr("fill", col).attr("stroke", "var(--stroke)").attr("stroke-width", 0.8)
          .attr("class", "ml-mark")
          .on("mouseenter", ev => showTip(ev, `
            <div class="ml-title">${esc(trends.major_titles[mg])}</div>
            <div class="ml-meta">${esc(s.label)} · Anthropic AEI Global</div>
            <div class="ml-note">Share: ${v.toFixed(1)}%${firstV != null ? ` (R1 → R6 May: ${firstV.toFixed(1)}% → ${lastV.toFixed(1)}%, ${(lastV - firstV) >= 0 ? "+" : ""}${(lastV - firstV).toFixed(1)} pp)` : ""}</div>
          `))
          .on("mousemove", ev => moveTip(ev))
          .on("mouseleave", hideTip);
      });
      if (lastV != null) {
        endLabels.push({ color: col, y0: y(lastV), yPos: y(lastV), text: `${name} ${lastV.toFixed(1)}%` });
      }
    });
    drawEndLabels(endLabels, x(snaps[snaps.length - 1].m));
  } else if (state.trendTab === "anth_collab") {
    const snaps = trends.anthropic_collab || [];
    const x = d3.scaleLinear().domain([12.5, 29.0]).range([padL, W - padR]);
    const y = d3.scaleLinear().domain([0, 62]).range([H - padB, padT]);

    for (const v of [0, 10, 20, 30, 40, 50, 60]) {
      svg.append("line").attr("x1", padL).attr("x2", W - padR).attr("y1", y(v)).attr("y2", y(v))
        .attr("stroke", v === 50 ? "var(--stroke)" : "var(--grid)")
        .attr("stroke-dasharray", v === 50 ? "4 3" : null);
      svg.append("text").attr("x", padL - 8).attr("y", y(v) + 4).attr("text-anchor", "end").attr("class", "axistitle").text(`${v}%`);
    }
    snaps.forEach(s => {
      svg.append("line").attr("x1", x(s.m)).attr("x2", x(s.m)).attr("y1", padT).attr("y2", H - padB).attr("stroke", "var(--grid)").attr("stroke-dasharray", "2 3");
      svg.append("text").attr("x", x(s.m)).attr("y", H - 10).attr("text-anchor", "middle").attr("class", "axistitle").style("font-size", "10.5px").text(s.id);
    });

    const series = [
      { key: "aug",            name: "Augmentation (total)", color: "var(--c6d)", width: 2.6, bold: true },
      { key: "auto",           name: "Automation (total)",   color: "var(--c5d)", width: 2.6, bold: true },
      { key: "directive",      name: "Directive",            color: "var(--c4d)", width: 1.6, bold: false },
      { key: "task_iteration", name: "Task iteration",       color: "var(--c1d)", width: 1.6, bold: false },
      { key: "learning",       name: "Learning",             color: "var(--c3d)", width: 1.6, bold: false },
      { key: "feedback_loop",  name: "Feedback loop",        color: "var(--c2d)", width: 1.6, bold: false },
      { key: "validation",     name: "Validation",           color: "var(--c8d)", width: 1.6, bold: false },
    ];
    const lineGen = d3.line().x(d => x(d[0])).y(d => y(d[1]));
    const endLabels = [];

    series.forEach(sr => {
      const pts = snaps.map(s => [s.m, s[sr.key]]);
      svg.append("path").datum(pts).attr("fill", "none").attr("stroke", sr.color).attr("stroke-width", sr.width).attr("stroke-dasharray", sr.bold ? "5 3" : "3 3").attr("d", lineGen);
      const firstV = pts[0][1];
      const lastV = pts[pts.length - 1][1];
      snaps.forEach(s => {
        const v = s[sr.key];
        svg.append("circle")
          .attr("cx", x(s.m)).attr("cy", y(v)).attr("r", sr.bold ? 4.0 : 3.2)
          .attr("fill", sr.color).attr("stroke", "var(--stroke)").attr("stroke-width", 0.8)
          .attr("class", "ml-mark")
          .on("mouseenter", ev => showTip(ev, `
            <div class="ml-title">${esc(sr.name)}</div>
            <div class="ml-meta">${esc(s.label)} · Anthropic AEI Global</div>
            <div class="ml-note">Share: ${v.toFixed(1)}% (R1 → R6 May: ${firstV.toFixed(1)}% → ${lastV.toFixed(1)}%, ${(lastV - firstV) >= 0 ? "+" : ""}${(lastV - firstV).toFixed(1)} pp)</div>
          `))
          .on("mousemove", ev => moveTip(ev))
          .on("mouseleave", hideTip);
      });
      endLabels.push({ color: sr.color, y0: y(lastV), yPos: y(lastV), text: `${sr.name} ${lastV.toFixed(1)}%`, bold: sr.bold });
    });
    drawEndLabels(endLabels, x(snaps[snaps.length - 1].m));
  } else if (state.trendTab === "oai_ade") {
    const ade = trends.openai_ade;
    const months = ade.months;
    const x = d3.scaleLinear().domain([0, months.length - 1]).range([padL, W - padR]);
    const y = d3.scaleLinear().domain([0, 60]).range([H - padB, padT]);

    for (const v of [0, 10, 20, 30, 40, 50, 60]) {
      svg.append("line").attr("x1", padL).attr("x2", W - padR).attr("y1", y(v)).attr("y2", y(v)).attr("stroke", "var(--grid)");
      svg.append("text").attr("x", padL - 8).attr("y", y(v) + 4).attr("text-anchor", "end").attr("class", "axistitle").text(`${v}%`);
    }
    for (const [idx, lbl] of [[0, "Jul 2024"], [6, "Jan 2025"], [12, "Jul 2025"], [18, "Jan 2026"], [26, "Sep 2026"]]) {
      svg.append("text").attr("x", x(idx)).attr("y", H - 10).attr("text-anchor", "middle").attr("class", "axistitle").text(lbl);
    }

    const lineGen = d3.line().x((d, i) => x(i)).y(d => y(d));
    const endLabels = [];
    [
      { key: "doing",      name: "Doing (outputs)",    color: "var(--c6d)" },
      { key: "asking",     name: "Asking (info/advice)", color: "var(--c1d)" },
      { key: "expressing", name: "Expressing",         color: "var(--c2d)" },
    ].forEach(sr => {
      const vals = ade[sr.key];
      svg.append("path").datum(vals).attr("fill", "none").attr("stroke", sr.color).attr("stroke-width", 2.4).attr("d", lineGen);
      const lastV = vals[vals.length - 1];
      svg.append("circle").attr("cx", x(vals.length - 1)).attr("cy", y(lastV)).attr("r", 3.6).attr("fill", sr.color).attr("stroke", "var(--paper)").attr("stroke-width", 1);
      endLabels.push({ color: sr.color, y0: y(lastV), yPos: y(lastV), text: `${sr.name} ${lastV.toFixed(1)}%`, bold: true });
    });
    drawEndLabels(endLabels, x(months.length - 1));
  } else if (state.trendTab === "oai_occ") {
    const qLabels = trends.openai_occ.q_labels;
    const mgs = trends.openai_occ.top8;
    const seriesMap = state.trendOaiGeo === "us" ? trends.openai_occ.us : trends.openai_occ.global;
    const x = d3.scaleLinear().domain([0, qLabels.length - 1]).range([padL, W - padR]);
    const y = d3.scaleLinear().domain([0, 18]).range([H - padB, padT]);

    for (const v of [0, 5, 10, 15]) {
      svg.append("line").attr("x1", padL).attr("x2", W - padR).attr("y1", y(v)).attr("y2", y(v)).attr("stroke", "var(--grid)");
      svg.append("text").attr("x", padL - 8).attr("y", y(v) + 4).attr("text-anchor", "end").attr("class", "axistitle").text(`${v}%`);
    }
    qLabels.forEach((ql, idx) => {
      svg.append("text").attr("x", x(idx)).attr("y", H - 10).attr("text-anchor", "middle").attr("class", "axistitle").text(ql);
    });

    const lineGen = d3.line().x((d, i) => x(i)).y(d => y(d));
    const endLabels = [];

    mgs.forEach((mg, i) => {
      const col = PAL[i % PAL.length];
      const name = shortTitle(trends.major_titles[mg]);
      const vals = seriesMap[mg] || [];
      svg.append("path").datum(vals).attr("fill", "none").attr("stroke", col).attr("stroke-width", 2).attr("d", lineGen);

      vals.forEach((v, qi) => {
        svg.append("circle")
          .attr("cx", x(qi)).attr("cy", y(v)).attr("r", 3.4)
          .attr("fill", col).attr("stroke", "var(--paper)").attr("stroke-width", 1)
          .attr("class", "ml-mark")
          .on("mouseenter", ev => showTip(ev, `
            <div class="ml-title">${esc(trends.major_titles[mg])}</div>
            <div class="ml-meta">${esc(qLabels[qi])} · OpenAI Signals (${state.trendOaiGeo === "us" ? "US" : "Global mean"})</div>
            <div class="ml-note">Share: ${v.toFixed(1)}% (Q1 2025 → Q3 2026: ${vals[0].toFixed(1)}% → ${vals[vals.length - 1].toFixed(1)}%, ${(vals[vals.length - 1] - vals[0]) >= 0 ? "+" : ""}${(vals[vals.length - 1] - vals[0]).toFixed(1)} pp)</div>
          `))
          .on("mousemove", ev => moveTip(ev))
          .on("mouseleave", hideTip);
      });
      const lastV = vals[vals.length - 1];
      if (lastV != null) {
        endLabels.push({ color: col, y0: y(lastV), yPos: y(lastV), text: `${name} ${lastV.toFixed(1)}%` });
      }
    });
    drawEndLabels(endLabels, x(qLabels.length - 1));
  } else {
    const months = trends.openai_topics.months;
    const tMap = trends.openai_topics.topics;
    const wr = trends.openai_topics.work_related;
    const x = d3.scaleLinear().domain([0, months.length - 1]).range([padL, W - padR]);
    const y = d3.scaleLinear().domain([0, 56]).range([H - padB, padT]);

    for (const v of [0, 10, 20, 30, 40, 50]) {
      svg.append("line").attr("x1", padL).attr("x2", W - padR).attr("y1", y(v)).attr("y2", y(v)).attr("stroke", "var(--grid)");
      svg.append("text").attr("x", padL - 8).attr("y", y(v) + 4).attr("text-anchor", "end").attr("class", "axistitle").text(`${v}%`);
    }
    for (const [idx, lbl] of [[0, "Jul 2024"], [6, "Jan 2025"], [12, "Jul 2025"], [18, "Jan 2026"], [26, "Sep 2026"]]) {
      svg.append("text").attr("x", x(idx)).attr("y", H - 10).attr("text-anchor", "middle").attr("class", "axistitle").text(lbl);
    }

    const lineGen = d3.line().x((d, i) => x(i)).y(d => y(d));
    const endLabels = [];

    // Work-related dashed line
    svg.append("path").datum(wr).attr("fill", "none").attr("stroke", "var(--ink)").attr("stroke-width", 2.2).attr("stroke-dasharray", "5 3").attr("d", lineGen);
    endLabels.push({ color: "var(--ink)", y0: y(wr[wr.length - 1]), yPos: y(wr[wr.length - 1]), text: `Work-related ${wr[wr.length - 1].toFixed(1)}%`, bold: true });

    const topicNames = Object.keys(tMap).sort((a, b) => tMap[b][tMap[b].length - 1] - tMap[a][tMap[a].length - 1]);
    topicNames.forEach((tn, i) => {
      const col = PAL[i % PAL.length];
      const vals = tMap[tn];
      svg.append("path").datum(vals).attr("fill", "none").attr("stroke", col).attr("stroke-width", 1.9).attr("d", lineGen);
      const lastV = vals[vals.length - 1];
      svg.append("circle").attr("cx", x(vals.length - 1)).attr("cy", y(lastV)).attr("r", 3.3).attr("fill", col).attr("stroke", "var(--paper)").attr("stroke-width", 1);
      endLabels.push({ color: col, y0: y(lastV), yPos: y(lastV), text: `${tn} ${lastV.toFixed(1)}%` });
    });
    drawEndLabels(endLabels, x(months.length - 1));
  }
}

/* ── Section 02: Demographics (OpenAI Signals R2) ──────────────────────── */
function drawDemographics(demo) {
  const host = document.getElementById("demo-gender");
  if (!host || !demo) return;
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Gender trend and age distribution by world region (OpenAI Signals)";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Consumer ChatGPT messages by name-associated gender (feminine vs. masculine first names, >95% prevalence) and self-reported age group (18+). Global is OpenAI's published global share; world regions are unweighted means across countries in each region.";
  host.appendChild(cap);

  /* ── Part A: Gender trend (Jul 2024 – Sep 2026) with non-overlapping end labels ── */
  const sub1 = document.createElement("div");
  sub1.className = "geo-subhead";
  sub1.style.marginTop = "4px";
  sub1.textContent = "Feminine name share over time (Jul 2024 – Sep 2026)";
  host.appendChild(sub1);

  const s = demo.gender_series;
  const months = s.months;
  const regSpecs = [
    { key: "Global",        short: "Global",      color: "var(--ink)", width: 2.6 },
    { key: "Latin America", short: "LatAm",       color: "var(--c5d)", width: 1.8 },
    { key: "Europe",        short: "Europe",      color: "var(--c1d)", width: 1.8 },
    { key: "Oceania",       short: "Oceania",     color: "var(--c6d)", width: 1.8 },
    { key: "US & Canada",   short: "US & Canada", color: "var(--c3d)", width: 1.8 },
    { key: "Africa",        short: "Africa",      color: "var(--c2d)", width: 1.8 },
    { key: "Asia",          short: "Asia",        color: "var(--c8d)", width: 1.8 },
  ];

  const leg1 = document.createElement("div");
  leg1.className = "legend";
  leg1.style.marginBottom = "6px";
  leg1.innerHTML = regSpecs.map(rs =>
    `<span><i class="sw" style="background:${rs.color}"></i>${esc(rs.key)}</span>`
  ).join("");
  host.appendChild(leg1);

  const W = 860, H = 310, padL = 48, padR = 132, padT = 18, padB = 30;
  const x = d3.scaleLinear().domain([0, months.length - 1]).range([padL, W - padR]);
  const y = d3.scaleLinear().domain([36, 61]).range([H - padB, padT]);

  const fig1 = document.createElement("div");
  fig1.className = "fig";
  fig1.style.cssText = "overflow-x:auto;margin-bottom:22px;";
  host.appendChild(fig1);

  const svg1 = d3.select(fig1).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("max-width", "860px")
    .style("min-width", "560px")
    .style("display", "block");

  for (const v of [40, 45, 50, 55, 60]) {
    svg1.append("line")
      .attr("x1", padL).attr("x2", W - padR)
      .attr("y1", y(v)).attr("y2", y(v))
      .attr("stroke", v === 50 ? "var(--stroke)" : "var(--grid)")
      .attr("stroke-dasharray", v === 50 ? "4 3" : null);
    svg1.append("text")
      .attr("x", padL - 8).attr("y", y(v) + 4)
      .attr("text-anchor", "end").attr("class", "axistitle")
      .text(`${v}%`);
  }

  for (const [idx, lbl] of [
    [0, "Jul 2024"],
    [6, "Jan 2025"],
    [12, "Jul 2025"],
    [18, "Jan 2026"],
    [26, "Sep 2026"],
  ]) {
    svg1.append("text")
      .attr("x", x(idx)).attr("y", H - 8)
      .attr("text-anchor", "middle").attr("class", "axistitle")
      .text(lbl);
  }

  const lineGen = d3.line()
    .defined(d => d[1] != null)
    .x(d => x(d[0]))
    .y(d => y(d[1]));

  const endLabels = [];
  regSpecs.forEach(rs => {
    const pts = s[rs.key].map((v, i) => [i, v]);
    svg1.append("path")
      .datum(pts)
      .attr("fill", "none")
      .attr("stroke", rs.color)
      .attr("stroke-width", rs.width)
      .attr("d", lineGen);

    const lastVal = s[rs.key][months.length - 1];
    if (lastVal != null) {
      svg1.append("circle")
        .attr("cx", x(months.length - 1)).attr("cy", y(lastVal)).attr("r", 3.5)
        .attr("fill", rs.color).attr("stroke", "var(--paper)").attr("stroke-width", 1);
      endLabels.push({ rs, val: lastVal, y0: y(lastVal), yPos: y(lastVal) });
    }
  });

  // De-overlap right-side labels (sort top-to-bottom by y0, enforce >= 16px vertical gap)
  endLabels.sort((a, b) => a.y0 - b.y0);
  const minGap = 16;
  for (let pass = 0; pass < 8; pass++) {
    for (let i = 1; i < endLabels.length; i++) {
      const diff = endLabels[i].yPos - endLabels[i - 1].yPos;
      if (diff < minGap) {
        const push = (minGap - diff) / 2;
        endLabels[i - 1].yPos -= push;
        endLabels[i].yPos += push;
      }
    }
    if (endLabels[0].yPos < padT) endLabels[0].yPos = padT;
    const last = endLabels[endLabels.length - 1];
    if (last.yPos > H - padB) last.yPos = H - padB;
  }

  const xEnd = x(months.length - 1);
  endLabels.forEach(el => {
    if (Math.abs(el.yPos - el.y0) > 2) {
      svg1.append("line")
        .attr("x1", xEnd + 5).attr("y1", el.y0)
        .attr("x2", xEnd + 14).attr("y2", el.yPos)
        .attr("stroke", el.rs.color).attr("stroke-width", 1).attr("stroke-opacity", 0.65);
    }
    svg1.append("text")
      .attr("x", xEnd + 17).attr("y", el.yPos + 4)
      .attr("class", "axistitle")
      .attr("font-weight", el.rs.key === "Global" ? "600" : "400")
      .text(`${el.rs.short} ${el.val.toFixed(1)}%`);
  });

  /* ── Part B: Age groups by region (Sep 2026) ── */
  const sub2 = document.createElement("div");
  sub2.className = "geo-subhead";
  sub2.style.cssText = "padding-top:14px;border-top:1px solid var(--line-soft);";
  sub2.textContent = "Age group distribution by region (Sep 2026)";
  host.appendChild(sub2);

  const buckets = demo.meta.age_buckets;
  const cols = ["var(--c1)", "var(--c6)", "var(--c2)", "var(--c3)", "var(--c4)", "var(--c9)"];
  const leg2 = document.createElement("div");
  leg2.className = "legend";
  leg2.style.marginBottom = "8px";
  leg2.innerHTML = buckets.map((b, i) =>
    `<span><i class="sw" style="background:${cols[i]}"></i>${esc(b)}</span>`
  ).join("");
  host.appendChild(leg2);

  const aRows = demo.age_regions;
  const W2 = 860, labelW = 195, rightPad = 24, topPad2 = 12, rowH = 32, bottomPad2 = 26;
  const H2 = topPad2 + aRows.length * rowH + bottomPad2;
  const x2 = d3.scaleLinear().domain([0, 100]).range([labelW, W2 - rightPad]);

  const fig2 = document.createElement("div");
  fig2.className = "fig";
  fig2.style.overflowX = "auto";
  host.appendChild(fig2);

  const svg2 = d3.select(fig2).append("svg")
    .attr("viewBox", `0 0 ${W2} ${H2}`)
    .attr("width", "100%")
    .style("max-width", "860px")
    .style("min-width", "540px")
    .style("display", "block");

  for (const t of [0, 25, 50, 75, 100]) {
    svg2.append("line")
      .attr("x1", x2(t)).attr("x2", x2(t))
      .attr("y1", topPad2).attr("y2", H2 - bottomPad2)
      .attr("stroke", "var(--grid)");
    svg2.append("text")
      .attr("x", x2(t)).attr("y", H2 - 8)
      .attr("text-anchor", "middle").attr("class", "axistitle")
      .text(`${t}%`);
  }

  aRows.forEach((r, i) => {
    const yRow = topPad2 + i * rowH;
    const g = svg2.append("g").attr("class", "ml-mark");
    if (i === 1) {
      svg2.append("line")
        .attr("x1", 8).attr("x2", W2 - rightPad)
        .attr("y1", yRow - 2).attr("y2", yRow - 2)
        .attr("stroke", "var(--line)");
    }
    g.append("text")
      .attr("x", labelW - 12).attr("y", yRow + 18)
      .attr("text-anchor", "end").attr("class", "rowlabel")
      .attr("font-weight", r.is_global ? "600" : "400")
      .text(r.is_global ? "Global (total)" : `${r.region} (${r.n_countries})`);

    const tot = r.shares.reduce((a, v) => a + v, 0) || 100;
    let acc = 0;
    r.shares.forEach((v, bi) => {
      const pct = (v / tot) * 100;
      g.append("rect")
        .attr("class", "mark")
        .attr("x", x2(acc)).attr("y", yRow + 4)
        .attr("width", Math.max(0, x2(acc + pct) - x2(acc))).attr("height", 19)
        .attr("fill", cols[bi]);
      acc += pct;
    });

    const tipHtml = `
      <div class="ml-title">${esc(r.is_global ? "Global (all users)" : `${r.region} (${r.n_countries} countries)`)}</div>
      <div class="ml-note">${buckets.map((b, bi) => `${b}: ${r.shares[bi].toFixed(1)}%`).join(" · ")}</div>
    `;
    g.on("mouseenter", ev => showTip(ev, tipHtml))
     .on("mousemove", ev => moveTip(ev))
     .on("mouseleave", hideTip);
  });

  const count = document.createElement("p");
  count.className = "count";
  count.textContent = "Source: OpenAI Signals R2 (Jul 2024 – Sep 2026). Every world region shifted +9 to +12 percentage points toward higher feminine name share between July 2024 and September 2026; Global crossed 50% parity to 51.8% feminine.";
  host.appendChild(count);

  const det = document.createElement("details");
  det.className = "table";
  det.innerHTML = `<summary>Show regional gender table (Jul 2024 vs. Sep 2026)</summary>
    <div class="tablewrap"><table>
      <thead><tr><th>Region</th><th style="text-align:right">Countries</th><th style="text-align:right">Jul 2024 (% F)</th><th style="text-align:right">Sep 2026 (% F)</th><th style="text-align:right">Shift (pp)</th></tr></thead>
      <tbody>${demo.gender_regions.map(r => `<tr>
        <td><strong>${esc(r.is_global ? "Global (total)" : r.region)}</strong></td>
        <td class="n">${r.is_global ? "All" : r.n_countries}</td>
        <td class="n">${r.fem_start != null ? `${r.fem_start.toFixed(1)}%` : "—"}</td>
        <td class="n">${r.fem != null ? `${r.fem.toFixed(1)}%` : "—"}</td>
        <td class="n">${r.fem != null && r.fem_start != null ? `+${(r.fem - r.fem_start).toFixed(1)}` : "—"}</td>
      </tr>`).join("")}</tbody>
    </table></div>`;
  host.appendChild(det);
}

/* ── Section 02: Occupation similarity network (Mealy et al. jobspace) ─── */
const OCC_CLASS_MAP = {
  "15-0000": { name: "Computer & Math",        color: "var(--c1d)" },
  "19-0000": { name: "Life & Social Science",  color: "var(--blue)" },
  "11-0000": { name: "Management",             color: "var(--c6d)" },
  "13-0000": { name: "Business & Finance",     color: "var(--c4d)" },
  "17-0000": { name: "Arch. & Engineering",    color: "var(--c3d)" },
  "29-0000": { name: "Healthcare",             color: "var(--c2d)" },
  "31-0000": { name: "Healthcare",             color: "var(--c2d)" },
  "21-0000": { name: "Social Service",         color: "var(--c9d)" },
  "25-0000": { name: "Education",              color: "var(--c2)" },
  "23-0000": { name: "Legal",                  color: "var(--c3)" },
  "27-0000": { name: "Arts & Media",           color: "var(--c5d)" },
  "43-0000": { name: "Office, Admin & Sales",  color: "var(--c6)" },
  "41-0000": { name: "Office, Admin & Sales",  color: "var(--c6)" },
  "33-0000": { name: "Service & Protective",   color: "var(--c8)" },
  "35-0000": { name: "Service & Protective",   color: "var(--c8)" },
  "37-0000": { name: "Service & Protective",   color: "var(--c8)" },
  "39-0000": { name: "Service & Protective",   color: "var(--c8)" },
  "51-0000": { name: "Production & Farming",   color: "var(--c9)" },
  "45-0000": { name: "Production & Farming",   color: "var(--c9)" },
  "47-0000": { name: "Construction",           color: "var(--c5)" },
  "49-0000": { name: "Installation & Repair",  color: "var(--grey-deep)" },
  "53-0000": { name: "Transportation",         color: "var(--c8d)" },
};

const OCC_CLASS_LEGEND = [
  { name: "Computer & Math",       color: "var(--c1d)" },
  { name: "Life & Social Science", color: "var(--blue)" },
  { name: "Management",            color: "var(--c6d)" },
  { name: "Business & Finance",    color: "var(--c4d)" },
  { name: "Arch. & Engineering",   color: "var(--c3d)" },
  { name: "Healthcare",            color: "var(--c2d)" },
  { name: "Social Service",        color: "var(--c9d)" },
  { name: "Education",             color: "var(--c2)" },
  { name: "Legal",                 color: "var(--c3)" },
  { name: "Arts & Media",          color: "var(--c5d)" },
  { name: "Office, Admin & Sales", color: "var(--c6)" },
  { name: "Service & Protective",  color: "var(--c8)" },
  { name: "Production & Farming",  color: "var(--c9)" },
  { name: "Construction",          color: "var(--c5)" },
  { name: "Installation & Repair", color: "var(--grey-deep)" },
  { name: "Transportation",        color: "var(--c8d)" },
];

const NET_METRICS = [
  // Structure
  { key: "class",      group: "Class",   label: "Occupation class",              levels: ["broad", "detailed"], categorical: true, desc: "broad SOC occupation classes (showing the macro structure of the O*NET jobspace)." },
  // General usage
  { key: "anth",       group: "Usage",   label: "Anthropic usage (%)",           levels: ["broad", "detailed"], unit: "%",   fmt: v => `${v.toFixed(2)}%`, palette: ["#faf3e3", "var(--c2)", "var(--c7)", "var(--c2d)", "#b07b28"], desc: "Anthropic R6 (May 2026, Global) share of work conversations by occupation." },
  { key: "atlas",      group: "Usage",   label: "Google ATLAS usage (%)",        levels: ["broad"],             unit: "%",   fmt: v => `${v.toFixed(2)}%`, palette: ["#e6f2ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"], desc: "Google ATLAS v1 (Apr 2026, Global) share of work volume across broad occupations." },
  { key: "oai",        group: "Usage",   label: "OpenAI usage (%)",              levels: ["broad"],             unit: "%",   fmt: v => `${v.toFixed(2)}%`, palette: ["#e4f4ef", "var(--c6)", "var(--green-deep)", "var(--c6d)", "#2d8a75"], desc: "OpenAI Signals R2 (Global mean, crosswalked from O*NET IWAs to broad SOCs)." },
  { key: "ms",         group: "Usage",   label: "Microsoft applicability",       levels: ["broad", "detailed"], unit: "",    fmt: v => v.toFixed(3),       palette: ["#efeff8", "var(--c9)", "var(--c3)", "var(--c3d)", "#4f5aa8"], desc: "Microsoft Tomlinson (2024, US) Bing Copilot AI applicability score (0–1)." },
  // Specialized splits
  { key: "anth_auto",  group: "Special", label: "Anthropic: Automation (%)",     levels: ["broad", "detailed"], unit: "%",   fmt: v => `${v.toFixed(1)}%`, palette: ["#fdf1f4", "var(--c4)", "var(--c5)", "var(--c5d)", "#a8385c"], desc: "Anthropic R6 (Global) share of conversations classified as automation (AI executes task directly)." },
  { key: "anth_aug",   group: "Special", label: "Anthropic: Augmentation (%)",   levels: ["broad", "detailed"], unit: "%",   fmt: v => `${v.toFixed(1)}%`, palette: ["#e4f4ef", "var(--c6)", "var(--green-deep)", "var(--c6d)", "#2d8a75"], desc: "Anthropic R6 (Global) share of conversations classified as augmentation (iterative human-AI collaboration)." },
  { key: "anth_auton", group: "Special", label: "Anthropic: Autonomy (1–5)",     levels: ["broad", "detailed"], unit: "",    fmt: v => `${v.toFixed(2)}/5`,palette: ["#faf3e3", "var(--c2)", "var(--c7)", "var(--c2d)", "#b07b28"], desc: "Anthropic R6 (Global) mean AI autonomy rating (1–5 scale)." },
  { key: "atlas_sat",  group: "Special", label: "ATLAS: Task saturation (%)",    levels: ["broad"],             unit: "%",   fmt: v => `${v.toFixed(1)}%`, palette: ["#e6f2ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"], desc: "Google ATLAS v1 (Global) share of an occupation's O*NET tasks with non-negligible AI use (≥25 distinct users)." },
  { key: "atlas_int",  group: "Special", label: "ATLAS: Intensive saturation (%)",levels: ["broad"],            unit: "%",   fmt: v => `${v.toFixed(1)}%`, palette: ["#e6f2ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"], desc: "Google ATLAS v1 (Global) share of an occupation's O*NET tasks with intensive AI use (≥100 distinct users)." },
];

/* Perimeter label positions (normalized 0–1 coordinates in Gephi jobspace) so labels sit cleanly outside dense clusters */
const PERIMETER_LABELS = [
  { text: "Healthcare",            x: 0.11, y: 0.06, anchor: "end" },
  { text: "Social Service",        x: 0.31, y: 0.04, anchor: "middle" },
  { text: "Life & Social Science", x: 0.56, y: 0.04, anchor: "middle" },
  { text: "Computer & Math",       x: 0.85, y: 0.10, anchor: "start" },
  { text: "Management",            x: 0.86, y: 0.25, anchor: "start" },
  { text: "Arch. & Engineering",   x: 0.88, y: 0.41, anchor: "start" },
  { text: "Education",             x: 0.09, y: 0.23, anchor: "end" },
  { text: "Business & Finance",    x: 0.37, y: 0.24, anchor: "end" },
  { text: "Arts & Media",          x: 0.16, y: 0.48, anchor: "end" },
  { text: "Office & Admin",        x: 0.22, y: 0.62, anchor: "end" },
  { text: "Transportation",        x: 0.72, y: 0.59, anchor: "start" },
  { text: "Production",            x: 0.35, y: 0.84, anchor: "end" },
  { text: "Construction",          x: 0.78, y: 0.73, anchor: "start" },
  { text: "Installation & Repair", x: 0.78, y: 0.86, anchor: "start" },
];

function drawOccNetwork(netData) {
  const host = document.getElementById("occ-network");
  if (!host || !netData) return;
  host.innerHTML = "";

  const isBroad = state.netLevel === "broad";
  const net = isBroad ? netData.broad : netData.detailed;
  const availMetrics = NET_METRICS.filter(m => m.levels.includes(state.netLevel));
  if (!availMetrics.some(m => m.key === state.netMetric)) {
    state.netMetric = "class";
  }
  const spec = availMetrics.find(m => m.key === state.netMetric) || availMetrics[0];

  const h3 = document.createElement("h3");
  h3.textContent = "Occupation similarity network (O*NET jobspace)";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.innerHTML = `Fixed O*NET jobspace network following <a href="https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3143064" target="_blank" rel="noopener">Mealy, del Rio-Chanona &amp; Farmer (2018)</a> (built at the 6-digit SOC level, with broad occupations aggregated to the same coordinates). Nodes are sized by US employment and colored by ${esc(spec.desc)}`;
  host.appendChild(cap);

  // Row 1 controls: Granularity toggle + search
  const topBar = document.createElement("div");
  topBar.className = "adopt-toolbar";
  topBar.style.marginTop = "4px";

  const lvlCtrl = document.createElement("div");
  lvlCtrl.className = "controls";
  lvlCtrl.style.margin = "0";
  for (const [k, label] of [
    ["broad", `Broad occupations (${netData.broad.nodes.length} · incl. Google ATLAS)`],
    ["detailed", `Detailed 6-digit (${netData.detailed.nodes.length} · Anthropic, Microsoft)`],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.netLevel === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.netLevel = k; drawOccNetwork(netData); });
    lvlCtrl.appendChild(b);
  }
  topBar.appendChild(lvlCtrl);

  const search = document.createElement("input");
  search.type = "search";
  search.className = "adopt-search";
  search.placeholder = "Highlight occupation in network…";
  search.value = state.netQuery;
  topBar.appendChild(search);
  host.appendChild(topBar);

  // Row 2 controls: Occupation class + General usage + Specialized splits
  const mCtrl = document.createElement("div");
  mCtrl.className = "controls";
  mCtrl.style.marginBottom = "10px";
  let lastGroup = null;
  for (const m of availMetrics) {
    if (lastGroup && lastGroup !== m.group) {
      const sp = document.createElement("span");
      sp.style.cssText = "width:10px;display:inline-block;";
      mCtrl.appendChild(sp);
    }
    lastGroup = m.group;
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.netMetric === m.key ? " on" : "");
    b.textContent = m.label;
    b.addEventListener("click", () => { state.netMetric = m.key; drawOccNetwork(netData); });
    mCtrl.appendChild(b);
  }
  host.appendChild(mCtrl);

  // Color scale & legend
  const leg = document.createElement("div");
  leg.className = "legend";
  leg.style.marginBottom = "8px";
  let fillForNode;
  let covered = net.nodes.length;

  if (spec.categorical) {
    leg.innerHTML = OCC_CLASS_LEGEND.map(c =>
      `<span><i class="sw" style="border-radius:50%;background:${c.color}"></i>${esc(c.name)}</span>`
    ).join("");
    fillForNode = d => (OCC_CLASS_MAP[d.m]?.color || "var(--grey)");
  } else {
    const vals = net.nodes.map(d => d[spec.key]).filter(v => v != null && !Number.isNaN(v)).sort((a, b) => a - b);
    covered = vals.length;
    const q = p => vals.length ? vals[Math.min(vals.length - 1, Math.floor(p * vals.length))] : 0;
    const cuts = [q(0.2), q(0.4), q(0.6), q(0.8)];
    const binIdx = v => {
      if (v == null) return -1;
      if (v <= cuts[0]) return 0;
      if (v <= cuts[1]) return 1;
      if (v <= cuts[2]) return 2;
      if (v <= cuts[3]) return 3;
      return 4;
    };
    const binLabels = [
      `≤ ${spec.fmt(cuts[0])}`,
      `${spec.fmt(cuts[0])}–${spec.fmt(cuts[1])}`,
      `${spec.fmt(cuts[1])}–${spec.fmt(cuts[2])}`,
      `${spec.fmt(cuts[2])}–${spec.fmt(cuts[3])}`,
      `> ${spec.fmt(cuts[3])}`,
    ];
    leg.innerHTML = spec.palette.map((col, i) =>
      `<span><i class="sw" style="border-radius:50%;background:${col}"></i>${esc(binLabels[i])}</span>`
    ).join("") + `<span><i class="sw" style="border-radius:50%;background:var(--paper)"></i>No data</span>`;
    fillForNode = d => {
      const bi = binIdx(d[spec.key]);
      return bi >= 0 ? spec.palette[bi] : "var(--paper)";
    };
  }
  host.appendChild(leg);

  // Build SVG with generous side margins so perimeter labels never clip
  const W = 960, H = 660, padX = 128, padY = 42;
  const xScale = d3.scaleLinear().domain([0.06, 0.94]).range([padX, W - padX]);
  const yScale = d3.scaleLinear().domain([0.06, 0.94]).range([padY, H - padY]);
  const maxEmp = d3.max(net.nodes, d => d.emp) || 1;
  const rScale = d3.scaleSqrt().domain([0, maxEmp]).range(isBroad ? [3.8, 12.5] : [3.2, 10.5]);

  const byId = new Map(net.nodes.map(d => [d.id, d]));
  const neighbors = new Map(net.nodes.map(d => [d.id, new Set([d.id])]));
  net.edges.forEach(([u, v]) => {
    if (neighbors.has(u) && neighbors.has(v)) {
      neighbors.get(u).add(v);
      neighbors.get(v).add(u);
    }
  });

  const fig = document.createElement("div");
  fig.className = "fig";
  host.appendChild(fig);

  const svg = d3.select(fig).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("max-width", "960px")
    .style("margin", "0 auto")
    .style("display", "block")
    .style("background", "var(--surface-2)")
    .style("border", "1px solid var(--line-soft)")
    .style("border-radius", "8px");

  const edgeSel = svg.append("g")
    .selectAll("line")
    .data(net.edges.filter(([u, v]) => byId.has(u) && byId.has(v)))
    .join("line")
    .attr("x1", ([u]) => xScale(byId.get(u).x))
    .attr("y1", ([u]) => yScale(byId.get(u).y))
    .attr("x2", ([, v]) => xScale(byId.get(v).x))
    .attr("y2", ([, v]) => yScale(byId.get(v).y))
    .attr("stroke", "#c5c9cf")
    .attr("stroke-width", 0.7)
    .attr("stroke-opacity", 0.65);

  const nodeSel = svg.append("g")
    .selectAll("circle")
    .data(net.nodes)
    .join("circle")
    .attr("cx", d => xScale(d.x))
    .attr("cy", d => yScale(d.y))
    .attr("r", d => rScale(d.emp))
    .attr("fill", fillForNode)
    .attr("stroke", "var(--stroke)")
    .attr("stroke-width", 0.85)
    .attr("class", "ml-mark")
    .on("mouseenter", function (ev, d) {
      const nb = neighbors.get(d.id);
      nodeSel.attr("fill-opacity", o => (nb.has(o.id) ? 1 : 0.2))
             .attr("stroke-opacity", o => (nb.has(o.id) ? 1 : 0.22));
      edgeSel.attr("stroke", ([u, v]) => (u === d.id || v === d.id ? "var(--ink)" : "#c5c9cf"))
             .attr("stroke-width", ([u, v]) => (u === d.id || v === d.id ? 1.5 : 0.6))
             .attr("stroke-opacity", ([u, v]) => (u === d.id || v === d.id ? 0.9 : 0.15));
      d3.select(this).attr("stroke", "var(--ink)").attr("stroke-width", 2);

      const empStr = d.emp ? `${(d.emp / 1000).toFixed(0)}k US workers` : "";
      const rows = [
        d.anth != null ? `Anthropic: ${d.anth.toFixed(2)}%${d.anth_auto != null ? ` (${d.anth_auto.toFixed(0)}% auto / ${d.anth_aug.toFixed(0)}% aug)` : ""}` : null,
        d.atlas != null ? `ATLAS: ${d.atlas.toFixed(2)}%${d.atlas_sat != null ? ` · task sat. ${d.atlas_sat.toFixed(0)}%` : ""}` : null,
        d.oai != null ? `OpenAI: ${d.oai.toFixed(2)}%` : null,
        d.ms != null ? `Microsoft score: ${d.ms.toFixed(3)}` : null,
      ].filter(Boolean);

      showTip(ev, `
        <div class="ml-title">${esc(d.id)} · ${esc(d.t)}</div>
        <div class="ml-meta">${esc(d.c)}${empStr ? ` · ${empStr}` : ""}</div>
        <div class="ml-note">${rows.length ? rows.map(r => `<div>${esc(r)}</div>`).join("") : "No adoption data for this occupation"}</div>
      `);
    })
    .on("mousemove", ev => moveTip(ev))
    .on("mouseleave", () => {
      applySearchFilter();
      hideTip();
    });

  // Perimeter cluster labels placed cleanly outside dense clusters
  const labelG = svg.append("g").attr("pointer-events", "none");
  PERIMETER_LABELS.forEach(lbl => {
    labelG.append("text")
      .attr("x", xScale(lbl.x))
      .attr("y", yScale(lbl.y))
      .attr("text-anchor", lbl.anchor)
      .attr("fill", "var(--ink)")
      .attr("stroke", "var(--surface-2)")
      .attr("stroke-width", 4)
      .attr("paint-order", "stroke")
      .style("font-size", "12px")
      .style("font-weight", "600")
      .text(lbl.text);
  });

  function applySearchFilter() {
    const qStr = state.netQuery.trim().toLowerCase();
    if (!qStr) {
      nodeSel.attr("fill-opacity", 1).attr("stroke", "var(--stroke)").attr("stroke-width", 0.85).attr("stroke-opacity", 1);
      edgeSel.attr("stroke", "#c5c9cf").attr("stroke-width", 0.7).attr("stroke-opacity", 0.65);
      return;
    }
    const match = d => d.t.toLowerCase().includes(qStr) || d.id.toLowerCase().includes(qStr) || (d.c || "").toLowerCase().includes(qStr);
    nodeSel.attr("fill-opacity", d => (match(d) ? 1 : 0.14))
           .attr("stroke", d => (match(d) ? "var(--ink)" : "var(--stroke)"))
           .attr("stroke-width", d => (match(d) ? 2 : 0.6))
           .attr("stroke-opacity", d => (match(d) ? 1 : 0.2));
    edgeSel.attr("stroke", "#c5c9cf").attr("stroke-width", 0.6).attr("stroke-opacity", 0.18);
  }

  search.addEventListener("input", () => {
    state.netQuery = search.value;
    applySearchFilter();
  });
  if (state.netQuery) applySearchFilter();

  const count = document.createElement("p");
  count.className = "count";
  count.textContent = `${net.nodes.length} occupations · ${net.edges.length} backbone edges${spec.categorical ? "" : ` · ${covered} occupations with ${spec.label} data`}. Node area scales with US employment (BLS). Note: OpenAI does not publish an occupation-level automation/augmentation or Ask/Do/Express split (its IWA table reports usage shares only).`;
  host.appendChild(count);
}

/* ── Section 02: Adoption by occupation ────────────────────────────────── */
function drawTiles(data) {
  const c = data.correlations;
  const el = document.getElementById("adopt-tiles");
  el.innerHTML = `
    <div class="tile blue"><div class="v">${data.meta.major_group_count}</div><div class="l">Civilian SOC major groups (2-digit)</div></div>
    <div class="tile"><div class="v">${data.meta.shared_broad_soc_count}</div><div class="l">Shared broad occupations (all 4 sources)</div></div>
    <div class="tile green"><div class="v">${c.anth.oai.toFixed(2)}</div><div class="l">Spearman ρ: Anthropic vs OpenAI</div></div>
    <div class="tile"><div class="v">${c.oai.ms.toFixed(2)}</div><div class="l">Spearman ρ: OpenAI vs Microsoft</div></div>
  `;
}

function drawMajorGroups(data) {
  const host = document.getElementById("major-groups");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "2-digit SOC major groups — US usage & applicability comparison";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Anthropic R6 (Apr–May 2026 US %), OpenAI R2 (Q2 2026 US IWAs crosswalked to SOC %), Google ATLAS v1 (Apr 2026 US broad SOCs summed), and Microsoft Tomlinson (mean 6-digit AI applicability score, 0–1). Click any row to filter the broad occupation explorer below.";
  host.appendChild(cap);

  const ctrl = document.createElement("div");
  ctrl.className = "controls";
  for (const [k, label] of [
    ["mean_pctile", "Sort: Mean rank"],
    ["anth", "Anthropic"],
    ["oai", "OpenAI"],
    ["atlas", "ATLAS"],
    ["ms", "Microsoft"],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.sortMajor === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.sortMajor = k; drawMajorGroups(data); });
    ctrl.appendChild(b);
  }
  const sep = document.createElement("span");
  sep.style.cssText = "width:10px;display:inline-block;";
  ctrl.appendChild(sep);

  for (const [k, label] of [["max", "Scale: Each platform's max"], ["shared", "Shared % scale (0–30%)"]]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.scaleMode === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.scaleMode = k; drawMajorGroups(data); });
    ctrl.appendChild(b);
  }
  host.appendChild(ctrl);

  const leg = document.createElement("div");
  leg.className = "legend";
  leg.innerHTML = PLATFORMS.map(p =>
    `<span><i class="sw" style="background:${p.color}"></i>${esc(p.colTitle)}</span>`
  ).join("");
  host.appendChild(leg);

  const rows = [...data.major_groups].sort((a, b) => b[state.sortMajor] - a[state.sortMajor]);

  const labelW = 305, colW = 170, colGap = 22, leftPad = 8, topPad = 36, rowH = 26;
  const W = leftPad + labelW + PLATFORMS.length * colW + (PLATFORMS.length - 1) * colGap + 14;
  const H = topPad + rows.length * rowH + 14;

  const maxVals = {};
  for (const p of PLATFORMS) {
    if (state.scaleMode === "shared" && p.unit === "%") maxVals[p.key] = 30;
    else if (state.scaleMode === "shared" && p.key === "ms") maxVals[p.key] = 0.35;
    else maxVals[p.key] = d3.max(rows, r => r[p.key]) || 1;
  }

  const figWrap = document.createElement("div");
  figWrap.className = "fig";
  figWrap.style.overflowX = "auto";
  host.appendChild(figWrap);

  const svg = d3.select(figWrap).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("min-width", "760px")
    .style("display", "block");

  PLATFORMS.forEach((p, ci) => {
    const cx = leftPad + labelW + ci * (colW + colGap);
    svg.append("text")
      .attr("x", cx).attr("y", 18)
      .attr("class", "label").attr("font-weight", "600")
      .text(p.short);
    svg.append("text")
      .attr("x", cx + colW).attr("y", 18)
      .attr("text-anchor", "end").attr("class", "axistitle")
      .text(state.scaleMode === "shared" && p.unit === "%" ? "0–30%" : `max ${p.fmt(maxVals[p.key])}`);
    svg.append("line")
      .attr("x1", cx).attr("x2", cx + colW).attr("y1", 25).attr("y2", 25)
      .attr("stroke", "var(--line)");
  });

  rows.forEach((r, i) => {
    const y = topPad + i * rowH;
    const isSel = state.selectedMajor === r.major_group;
    const g = svg.append("g")
      .attr("class", "adopt-row" + (isSel ? " selected" : ""))
      .attr("tabindex", 0)
      .attr("role", "button")
      .attr("aria-label", `${r.major_group} ${r.title}`);

    g.append("rect")
      .attr("class", "adopt-row-bg")
      .attr("x", 0).attr("y", y - 2).attr("width", W).attr("height", rowH).attr("rx", 4)
      .attr("fill", i % 2 === 0 ? "var(--surface-2)" : "transparent");

    const shortTitle = shortMajorTitle(r.title);
    const displayTitle = shortTitle.length > 34 ? shortTitle.slice(0, 33) + "…" : shortTitle;
    g.append("text")
      .attr("x", leftPad + labelW - 12).attr("y", y + 15)
      .attr("text-anchor", "end").attr("class", "rowlabel")
      .attr("font-weight", isSel ? "600" : "400")
      .text(`${r.major_group.slice(0, 2)} · ${displayTitle}`);

    PLATFORMS.forEach((p, ci) => {
      const cx = leftPad + labelW + ci * (colW + colGap);
      const val = r[p.key];
      const barMaxW = colW - 48;
      const bw = Math.max(1.5, Math.min(1, val / maxVals[p.key]) * barMaxW);

      g.append("rect")
        .attr("class", "mark")
        .attr("x", cx).attr("y", y + 4).attr("width", bw).attr("height", 15).attr("rx", 2.5)
        .attr("fill", p.color);

      g.append("text")
        .attr("x", cx + bw + 5).attr("y", y + 15)
        .attr("class", "axistitle")
        .text(p.fmt(val));
    });

    const tipHtml = () => `
      <div class="ml-title">${esc(r.major_group)} · ${esc(r.title)}</div>
      <div class="ml-meta">Mean rank percentile: ${(r.mean_pctile * 100).toFixed(0)}th</div>
      <div class="ml-vals">
        <span><span class="ml-slot">Anthropic:</span> ${r.anth.toFixed(2)}% (#${r.anth_rank})</span>
        <span><span class="ml-slot">OpenAI:</span> ${r.oai.toFixed(2)}% (#${r.oai_rank})</span>
        <span><span class="ml-slot">ATLAS:</span> ${r.atlas.toFixed(2)}% (#${r.atlas_rank})</span>
        <span><span class="ml-slot">Microsoft:</span> ${r.ms.toFixed(3)} (#${r.ms_rank})</span>
      </div>
      <div class="ml-hint">Click to filter the broad occupation explorer below</div>
    `;

    g.on("mouseenter", ev => showTip(ev, tipHtml()))
     .on("mousemove", ev => moveTip(ev))
     .on("mouseleave", hideTip)
     .on("click", () => {
       state.selectedMajor = state.selectedMajor === r.major_group ? null : r.major_group;
       drawMajorGroups(data);
       drawBroadExplorer(data);
     })
     .on("keydown", ev => {
       if (ev.key === "Enter" || ev.key === " ") {
         ev.preventDefault();
         state.selectedMajor = state.selectedMajor === r.major_group ? null : r.major_group;
         drawMajorGroups(data);
         drawBroadExplorer(data);
       }
     });
  });

  const count = document.createElement("p");
  count.className = "count";
  const tot = data.meta.major_group_totals;
  count.textContent = `22 civilian SOC major groups (Military 55-0000 excluded). Column sums: Anthropic ${tot.anth.toFixed(1)}%, OpenAI ${tot.oai.toFixed(1)}%, Google ATLAS ${tot.atlas.toFixed(1)}%. Microsoft is an unweighted mean of 6-digit SOC applicability scores.`;
  host.appendChild(count);

  const det = document.createElement("details");
  det.className = "table";
  det.innerHTML = `<summary>Show data table (22 SOC major groups)</summary>
    <div class="tablewrap"><table>
      <thead><tr><th>SOC</th><th>Major group</th><th style="text-align:right">Anthropic US %</th><th style="text-align:right">OpenAI US %</th><th style="text-align:right">ATLAS US %</th><th style="text-align:right">Microsoft score</th></tr></thead>
      <tbody>${rows.map(r => `<tr>
        <td><code>${esc(r.major_group)}</code></td>
        <td>${esc(r.title)}</td>
        <td class="n">${r.anth.toFixed(2)}%</td>
        <td class="n">${r.oai.toFixed(2)}%</td>
        <td class="n">${r.atlas.toFixed(2)}%</td>
        <td class="n">${r.ms.toFixed(4)}</td>
      </tr>`).join("")}</tbody>
    </table></div>`;
  host.appendChild(det);
}

function drawCorrelations(data) {
  const host = document.getElementById("corr-card");
  const c = data.correlations;
  const cls = v => (v >= 0.999 ? "corr-diag" : v >= 0.45 ? "corr-hi" : v >= 0.30 ? "corr-mid" : "corr-lo");
  host.innerHTML = `
    <h3>Cross-platform agreement (Spearman ρ, 302 shared US broad occupations)</h3>
    <p class="caption">Rank correlation across the 302 broad SOC occupations (<code>XX-XXX0</code>) present in all four US datasets. Moderate positive correlations (ρ = 0.34–0.50 among usage platforms; 0.19–0.46 with Microsoft's applicability score) reflect both shared concentration in knowledge work and distinct user bases and classification pipelines.</p>
    <div class="tablewrap">
      <table class="corr-table">
        <thead>
          <tr><th>Platform</th>${PLATFORMS.map(p => `<th>${esc(p.label)}</th>`).join("")}</tr>
        </thead>
        <tbody>
          ${PLATFORMS.map(r => `<tr>
            <td><strong>${esc(r.label)}</strong></td>
            ${PLATFORMS.map(col => {
              const v = c[r.key][col.key];
              return `<td class="${cls(v)}">${v >= 0.999 ? "1.00" : v.toFixed(2)}</td>`;
            }).join("")}
          </tr>`).join("")}
        </tbody>
      </table>
    </div>
  `;
}

function drawBroadExplorer(data) {
  const host = document.getElementById("broad-occ");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Broad occupation explorer (302 shared SOC XX-XXX0)";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Drill down into the 302 broad occupations covered by all four datasets. Switch between US and Global shares (Microsoft Tomlinson is US-only).";
  host.appendChild(cap);

  if (state.selectedMajor) {
    const mg = data.major_groups.find(m => m.major_group === state.selectedMajor);
    const chipBar = document.createElement("div");
    chipBar.className = "chips";
    const chip = document.createElement("button");
    chip.type = "button";
    chip.className = "chip";
    chip.textContent = `Major group: ${state.selectedMajor} ${mg ? shortMajorTitle(mg.title) : ""} ×`;
    chip.addEventListener("click", () => {
      state.selectedMajor = null;
      drawMajorGroups(data);
      drawBroadExplorer(data);
    });
    chipBar.appendChild(chip);
    host.appendChild(chipBar);
  }

  const bar = document.createElement("div");
  bar.className = "adopt-toolbar";

  const search = document.createElement("input");
  search.type = "search";
  search.className = "adopt-search";
  search.placeholder = "Filter by SOC code or occupation title…";
  search.value = state.broadQuery;
  search.addEventListener("input", () => {
    state.broadQuery = search.value;
    renderBroadTable(data, tbody, countEl, moreBtn);
  });
  bar.appendChild(search);

  const rightCtrls = document.createElement("div");
  rightCtrls.className = "controls";
  rightCtrls.style.margin = "0";

  for (const [k, label] of [["us", "US"], ["global", "Global"]]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.broadGeo === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.broadGeo = k; drawBroadExplorer(data); });
    rightCtrls.appendChild(b);
  }

  const sp = document.createElement("span");
  sp.style.cssText = "width:6px;display:inline-block;";
  rightCtrls.appendChild(sp);

  for (const [k, label] of [
    ["mean_pctile", "Mean rank"],
    ["anth", "Anthropic"],
    ["oai", "OpenAI"],
    ["atlas", "ATLAS"],
    ["ms", "Microsoft"],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.broadSort === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.broadSort = k; drawBroadExplorer(data); });
    rightCtrls.appendChild(b);
  }

  bar.appendChild(rightCtrls);
  host.appendChild(bar);

  const geoLabel = state.broadGeo === "us" ? "US %" : "Global %";
  const wrap = document.createElement("div");
  wrap.className = "tablewrap";
  wrap.innerHTML = `<table>
    <thead>
      <tr>
        <th>Broad SOC</th>
        <th>Occupation</th>
        <th style="text-align:right">Anthropic (${geoLabel})</th>
        <th style="text-align:right">OpenAI (${geoLabel})</th>
        <th style="text-align:right">ATLAS (${geoLabel})</th>
        <th style="text-align:right">Microsoft (US score)</th>
      </tr>
    </thead>
    <tbody></tbody>
  </table>`;
  host.appendChild(wrap);

  const tbody = wrap.querySelector("tbody");
  const footBar = document.createElement("div");
  footBar.className = "adopt-toolbar";
  footBar.style.marginTop = "10px";
  const countEl = document.createElement("span");
  countEl.className = "count";
  countEl.style.margin = "0";
  const moreBtn = document.createElement("button");
  moreBtn.type = "button";
  moreBtn.className = "seg";
  moreBtn.addEventListener("click", () => {
    state.broadShowAll = !state.broadShowAll;
    renderBroadTable(data, tbody, countEl, moreBtn);
  });
  footBar.appendChild(countEl);
  footBar.appendChild(moreBtn);
  host.appendChild(footBar);

  renderBroadTable(data, tbody, countEl, moreBtn);
}

function renderBroadTable(data, tbody, countEl, moreBtn) {
  const q = state.broadQuery.trim().toLowerCase();
  const isUS = state.broadGeo === "us";
  const getA = r => (isUS ? r.anth_us : r.anth_global);
  const getO = r => (isUS ? r.oai_us : r.oai_global);
  const getG = r => (isUS ? r.atlas_us : r.atlas_global);

  let rows = data.occupations.filter(r => {
    if (state.selectedMajor && r.major_group !== state.selectedMajor) return false;
    if (!q) return true;
    return r.broad_soc.toLowerCase().includes(q) || r.title.toLowerCase().includes(q);
  });

  rows.sort((a, b) => {
    if (state.broadSort === "anth") return getA(b) - getA(a);
    if (state.broadSort === "oai") return getO(b) - getO(a);
    if (state.broadSort === "atlas") return getG(b) - getG(a);
    if (state.broadSort === "ms") return b.ms - a.ms;
    return b.mean_pctile - a.mean_pctile;
  });

  const maxA = d3.max(data.occupations, getA) || 1;
  const maxO = d3.max(data.occupations, getO) || 1;
  const maxG = d3.max(data.occupations, getG) || 1;
  const maxM = d3.max(data.occupations, r => r.ms) || 1;

  const limit = state.broadShowAll ? rows.length : 25;
  const shown = rows.slice(0, limit);

  const cell = (val, max, color, fmt) => {
    const pct = Math.max(0, Math.min(100, (val / max) * 100));
    return `<td class="n"><span class="minibar-cell"><span>${fmt(val)}</span><span class="minibar"><span style="width:${pct.toFixed(1)}%;background:${color}"></span></span></span></td>`;
  };

  tbody.innerHTML = shown.map(r => `<tr>
    <td><code>${esc(r.broad_soc)}</code></td>
    <td>${esc(r.title)}</td>
    ${cell(getA(r), maxA, "var(--c2)", v => `${v.toFixed(2)}%`)}
    ${cell(getO(r), maxO, "var(--c6)", v => `${v.toFixed(2)}%`)}
    ${cell(getG(r), maxG, "var(--c1)", v => `${v.toFixed(2)}%`)}
    ${cell(r.ms,    maxM, "var(--c3)", v => v.toFixed(3))}
  </tr>`).join("");

  countEl.textContent = `Showing ${shown.length} of ${rows.length} matching broad occupations.`;
  if (rows.length > 25) {
    moreBtn.style.display = "inline-block";
    moreBtn.textContent = state.broadShowAll ? "Show top 25" : `Show all ${rows.length}`;
  } else {
    moreBtn.style.display = "none";
  }
}

/* ── Section 03A: Adoption vs. GDP per working-age person (all 3 platforms) */
function drawGeoGdp(geoData) {
  const host = document.getElementById("geo-gdp");
  if (!host || !geoData) return;
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Per-capita AI adoption vs. GDP per working-age person";
  host.appendChild(h3);

  const isCont = state.gdpMode === "anth_cont";
  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = isCont
    ? "Anthropic R6 continuous per-capita usage index (1.0× = proportional to working-age population) against 2024 GDP per working-age person (log scale), colored by world region."
    : "All three global platforms plotted together on a common 0–100 per-capita adoption percentile scale against 2024 GDP per working-age person (log scale). Google ATLAS quintiles (Q1–Q5) are placed at quintile midpoints with slight vertical jitter; solid lines trace binned medians per platform.";
  host.appendChild(cap);

  const ctrl = document.createElement("div");
  ctrl.className = "controls";
  for (const [k, label] of [
    ["all",       "All 3 platforms (percentile)"],
    ["anth",      "Anthropic"],
    ["atlas",     "Google ATLAS"],
    ["oai",       "OpenAI"],
    ["anth_cont", "Anthropic continuous (×)"],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.gdpMode === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.gdpMode = k; drawGeoGdp(geoData); });
    ctrl.appendChild(b);
  }
  host.appendChild(ctrl);

  const pts = geoData.gdp_points.filter(d => d.gdp_pc >= 1200);
  const W = 880, H = 370, padL = 56, padR = 26, padT = 18, padB = 42;
  const x = d3.scaleLog().domain([1500, 260000]).range([padL, W - padR]).clamp(true);

  const fig = document.createElement("div");
  fig.className = "fig";
  fig.style.overflowX = "auto";

  const platSpecs = [
    { key: "anth",  pKey: "anth_p",  label: "Anthropic (AEI R6)",  color: "var(--c2d)" },
    { key: "atlas", pKey: "atlas_p", label: "Google ATLAS (v1)",   color: "var(--c1d)" },
    { key: "oai",   pKey: "oai_p",   label: "OpenAI (Signals R2)", color: "var(--c6d)" },
  ];
  const regColors = {
    "US & Canada": "var(--c3d)",
    "Europe": "var(--c1d)",
    "Latin America": "var(--c5d)",
    "Asia": "var(--c8d)",
    "Africa": "var(--c2d)",
    "Oceania": "var(--c6d)",
  };

  const leg = document.createElement("div");
  leg.className = "legend";
  leg.style.marginBottom = "8px";
  if (isCont) {
    leg.innerHTML = Object.entries(regColors).map(([r, col]) =>
      `<span><i class="sw round" style="background:${col}"></i>${esc(r)}</span>`
    ).join("");
  } else {
    const shownSpecs = state.gdpMode === "all" ? platSpecs : platSpecs.filter(s => s.key === state.gdpMode);
    leg.innerHTML = shownSpecs.map(s =>
      `<span><i class="sw round" style="background:${s.color}"></i>${esc(s.label)}</span>`
    ).join("");
  }
  host.appendChild(leg);
  host.appendChild(fig);

  const svg = d3.select(fig).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("max-width", "880px")
    .style("min-width", "560px")
    .style("display", "block");

  // X-axis log ticks
  for (const v of [2000, 5000, 10000, 20000, 50000, 100000, 200000]) {
    svg.append("line")
      .attr("x1", x(v)).attr("x2", x(v))
      .attr("y1", padT).attr("y2", H - padB)
      .attr("stroke", "var(--grid)");
    svg.append("text")
      .attr("x", x(v)).attr("y", H - padB + 16)
      .attr("text-anchor", "middle").attr("class", "axistitle")
      .text(v >= 1000 ? `$${v / 1000}k` : `$${v}`);
  }
  svg.append("text")
    .attr("x", (padL + W - padR) / 2).attr("y", H - 6)
    .attr("text-anchor", "middle").attr("class", "axistitle")
    .text("GDP per working-age person (2024 USD, log scale)");

  // Deterministic tiny hash jitter for ATLAS quintile dots
  const jitter = (id) => {
    let h = 0;
    for (let i = 0; i < id.length; i++) h = (h * 31 + id.charCodeAt(i)) % 97;
    return ((h / 96) - 0.5) * 7.5;
  };

  const countryTip = d => `
    <div class="ml-title">${esc(d.name)} · ${esc(d.reg)}</div>
    <div class="ml-meta">GDP / working-age person: $${d.gdp_pc.toLocaleString()}</div>
    <div class="ml-note">
      ${d.anth_aui != null ? `<div>Anthropic: ${d.anth_aui.toFixed(2)}× (${d.anth_p.toFixed(0)}th pctile)</div>` : ""}
      ${d.atlas_q != null ? `<div>Google ATLAS: Q${d.atlas_q}/5</div>` : ""}
      ${d.oai_rank != null ? `<div>OpenAI: rank #${d.oai_rank} (${d.oai_p.toFixed(0)}th pctile)</div>` : ""}
    </div>
  `;

  if (isCont) {
    const cPts = pts.filter(d => d.anth_aui != null);
    const maxY = Math.min(8, Math.ceil(d3.max(cPts, d => d.anth_aui) || 6));
    const y = d3.scaleLinear().domain([0, maxY]).range([H - padB, padT]);

    for (let t = 0; t <= maxY; t += 1) {
      svg.append("line")
        .attr("x1", padL).attr("x2", W - padR)
        .attr("y1", y(t)).attr("y2", y(t))
        .attr("stroke", t === 1 ? "var(--stroke)" : "var(--grid)")
        .attr("stroke-dasharray", t === 1 ? "4 3" : null);
      svg.append("text")
        .attr("x", padL - 8).attr("y", y(t) + 4)
        .attr("text-anchor", "end").attr("class", "axistitle")
        .text(`${t}×`);
    }

    const rScale = d3.scaleSqrt().domain([0, d3.max(cPts, d => d.pop) || 1]).range([3.5, 11]);
    svg.selectAll("circle")
      .data(cPts)
      .join("circle")
      .attr("cx", d => x(d.gdp_pc))
      .attr("cy", d => y(Math.min(maxY, d.anth_aui)))
      .attr("r", d => rScale(d.pop))
      .attr("fill", d => regColors[d.reg] || "var(--c1d)")
      .attr("fill-opacity", 0.85)
      .attr("stroke", "var(--stroke)")
      .attr("stroke-width", 0.8)
      .attr("class", "ml-mark")
      .on("mouseenter", (ev, d) => showTip(ev, countryTip(d)))
      .on("mousemove", ev => moveTip(ev))
      .on("mouseleave", hideTip);

    const callouts = new Set(["US", "SG", "IL", "CH", "DE", "BR", "IN", "NG", "JP", "GB"]);
    cPts.filter(d => callouts.has(d.id)).forEach(d => {
      svg.append("text")
        .attr("x", x(d.gdp_pc) + rScale(d.pop) + 4)
        .attr("y", y(Math.min(maxY, d.anth_aui)) + 3)
        .attr("class", "axistitle")
        .attr("pointer-events", "none")
        .text(d.id === "US" ? "USA" : d.id === "GB" ? "UK" : d.name);
    });
  } else {
    const y = d3.scaleLinear().domain([0, 100]).range([H - padB, padT]);
    for (const [val, lbl] of [[0, "0"], [20, "Q1"], [40, "Q2"], [60, "Q3"], [80, "Q4"], [100, "Q5 (100)"]]) {
      svg.append("line")
        .attr("x1", padL).attr("x2", W - padR)
        .attr("y1", y(val)).attr("y2", y(val))
        .attr("stroke", "var(--grid)");
      svg.append("text")
        .attr("x", padL - 8).attr("y", y(val) + 4)
        .attr("text-anchor", "end").attr("class", "axistitle")
        .text(lbl);
    }

    const active = state.gdpMode === "all" ? platSpecs : platSpecs.filter(s => s.key === state.gdpMode);

    // Draw dots for each active platform
    active.forEach(sp => {
      const spPts = pts.filter(d => d[sp.pKey] != null);
      svg.append("g")
        .selectAll("circle")
        .data(spPts)
        .join("circle")
        .attr("cx", d => x(d.gdp_pc))
        .attr("cy", d => y(Math.max(2, Math.min(98, d[sp.pKey] + (sp.key === "atlas" ? jitter(d.id) : 0)))))
        .attr("r", state.gdpMode === "all" ? 3.5 : 4.5)
        .attr("fill", sp.color)
        .attr("fill-opacity", state.gdpMode === "all" ? 0.55 : 0.8)
        .attr("stroke", "var(--stroke)")
        .attr("stroke-width", 0.5)
        .attr("class", "ml-mark")
        .on("mouseenter", (ev, d) => showTip(ev, countryTip(d)))
        .on("mousemove", ev => moveTip(ev))
        .on("mouseleave", hideTip);

      // Binned median trend line across 6 log-GDP bins
      const edges = [1500, 4000, 10000, 22000, 48000, 100000, 260000];
      const trend = [];
      for (let i = 0; i < edges.length - 1; i++) {
        const bin = spPts.filter(d => d.gdp_pc >= edges[i] && d.gdp_pc < edges[i + 1]);
        if (bin.length >= 3) {
          trend.push([
            Math.sqrt(edges[i] * edges[i + 1]),
            d3.median(bin, d => d[sp.pKey]),
          ]);
        }
      }
      if (trend.length >= 2) {
        svg.append("path")
          .datum(trend)
          .attr("fill", "none")
          .attr("stroke", sp.color)
          .attr("stroke-width", 2.4)
          .attr("pointer-events", "none")
          .attr("d", d3.line().x(d => x(d[0])).y(d => y(d[1])));
      }
    });
  }

  const count = document.createElement("p");
  count.className = "count";
  count.textContent = `${pts.length} countries with 2024 GDP and working-age population data. All three platforms show a strong positive gradient with income per working-age person.`;
  host.appendChild(count);
}

/* ── Section 03B: Top 5 occupations by world region (Major + 6-digit) ──── */
function drawRegionOccBars(geoData) {
  const host = document.getElementById("geo-region-occ");
  if (!host || !geoData) return;
  host.innerHTML = "";

  const isMajor = state.regOccLevel === "major";

  const h3 = document.createElement("h3");
  h3.textContent = "Top 5 occupations by world region";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = isMajor
    ? "Unweighted mean share across countries in each region at the 2-digit SOC major-group level, comparing Anthropic (May 2026) and OpenAI (Q3 2026, crosswalked from O*NET IWAs). Google ATLAS and Microsoft do not publish per-country occupation distributions outside the US."
    : "Unweighted mean share across countries in each region at the detailed 6-digit SOC level (Anthropic AEI R6, May 2026 — the only dataset publishing detailed per-country SOC shares; all 8-digit O*NET-SOC sub-occupations are summed into each 6-digit SOC).";
  host.appendChild(cap);

  const ctrl = document.createElement("div");
  ctrl.className = "controls";
  for (const [k, label] of [
    ["major", "Major groups (Anthropic & OpenAI)"],
    ["det6",  "Detailed 6-digit (Anthropic only)"],
  ]) {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "seg" + (state.regOccLevel === k ? " on" : "");
    b.textContent = label;
    b.addEventListener("click", () => { state.regOccLevel = k; drawRegionOccBars(geoData); });
    ctrl.appendChild(b);
  }
  host.appendChild(ctrl);

  const leg = document.createElement("div");
  leg.className = "legend";
  leg.style.marginBottom = "10px";
  leg.innerHTML = isMajor
    ? `<span><i class="sw" style="background:var(--c2)"></i>Anthropic R6 (native SOC)</span><span><i class="sw" style="background:var(--c6)"></i>OpenAI R2 (IWA → SOC crosswalk)</span>`
    : `<span><i class="sw" style="background:var(--c2)"></i>Anthropic R6 (6-digit SOC)</span>`;
  host.appendChild(leg);

  const grid = document.createElement("div");
  grid.className = "multiples";
  grid.style.gridTemplateColumns = "repeat(auto-fit, minmax(300px, 1fr))";
  host.appendChild(grid);

  const shorten = s => s
    .replace(/ and Related$/, "")
    .replace(/, Entertainment, Sports, and Media$/, " & Media")
    .replace(/ Instruction and Library$/, " & Library")
    .replace(/ and Administrative Support$/, " & Admin")
    .replace(/ and Financial Operations$/, " & Finance")
    .replace(/ and Mathematical$/, " & Math")
    .replace(/, Physical, and Social Science$/, " & Social Sci.");

  geoData.regions.forEach(reg => {
    const rp = geoData.region_profiles[reg];
    if (!rp || !rp.anth) return;
    const box = document.createElement("div");
    box.style.cssText = "border:1px solid var(--line-soft);border-radius:10px;padding:12px 14px;background:var(--surface-2);";

    if (isMajor) {
      const aMap = new Map(rp.anth.occ.map(([n, v]) => [n, v]));
      const oMap = new Map((rp.oai_major?.occ || []).map(([n, v]) => [n, v]));
      const allNames = [...new Set([...aMap.keys(), ...oMap.keys()])];
      allNames.sort((x, y) => ((aMap.get(y) || 0) + (oMap.get(y) || 0)) - ((aMap.get(x) || 0) + (oMap.get(x) || 0)));
      const top5 = allNames.slice(0, 5);
      const maxV = 28;
      const oN = rp.oai_major?.n || 0;

      box.innerHTML = `
        <div class="multiple-title" style="margin-bottom:8px;">
          <span class="multiple-name"><strong>${esc(reg)}</strong></span>
          <span class="multiple-n">Anth ${rp.anth.n} · OAI ${oN}</span>
        </div>
        <ul class="hbar-list" style="gap:7px;">
          ${top5.map(name => {
            const av = aMap.get(name) || 0;
            const ov = oMap.get(name) || 0;
            const aw = Math.min(100, (av / maxV) * 100).toFixed(1);
            const ow = Math.min(100, (ov / maxV) * 100).toFixed(1);
            return `<li style="grid-template-columns:minmax(0,1fr) 82px 58px;">
              <span class="hbar-name" title="${esc(name)}">${esc(shorten(name))}</span>
              <span style="display:grid;gap:2px;">
                <span class="hbar-track" style="height:6px;"><span style="width:${aw}%;background:var(--c2)"></span></span>
                <span class="hbar-track" style="height:6px;"><span style="width:${ow}%;background:var(--c6)"></span></span>
              </span>
              <span class="hbar-val" style="line-height:1.15;font-size:11px;">${av.toFixed(0)}% / ${ov.toFixed(0)}%</span>
            </li>`;
          }).join("")}
        </ul>
      `;
    } else {
      const top5 = (rp.anth_det6?.occ || []).slice(0, 5);
      box.innerHTML = `
        <div class="multiple-title" style="margin-bottom:8px;">
          <span class="multiple-name"><strong>${esc(reg)}</strong></span>
          <span class="multiple-n">${rp.anth_det6?.n || rp.anth.n} countries</span>
        </div>
        ${renderHbarList(top5, "var(--c2)", 10)}
      `;
    }
    grid.appendChild(box);
  });

  if (isMajor) {
    const note = document.createElement("p");
    note.className = "count";
    note.textContent = "How OpenAI IWAs are mapped: OpenAI publishes quarterly country shares for 165 O*NET Intermediate Work Activities (IWAs), not native SOCs. Following the same O*NET 30.2 crosswalk used in Section 04 (Tasks → DWAs → IWAs), each IWA's Q3 2026 share is split equally across its linked broad SOCs (XX-XXX0), summed into 2-digit major groups, and normalized to 100% per country.";
    host.appendChild(note);
  }
}

/* ── Section 03C: Adoption by geography (3 maps + Region/Country panel) ── */
const QUINTILE_BINS = (palette) => [
  { label: "Q1 (lowest)",  color: palette[0], test: v => v === 1 },
  { label: "Q2",           color: palette[1], test: v => v === 2 },
  { label: "Q3",           color: palette[2], test: v => v === 3 },
  { label: "Q4",           color: palette[3], test: v => v === 4 },
  { label: "Q5 (highest)", color: palette[4], test: v => v === 5 },
];

function computeQuintiles(countries) {
  const anthEntries = Object.entries(countries)
    .filter(([, c]) => c.anth_aui != null)
    .sort((a, b) => a[1].anth_aui - b[1].anth_aui);
  anthEntries.forEach(([, c], idx) => {
    c.anth_q = Math.min(5, Math.floor((idx / anthEntries.length) * 5) + 1);
  });

  const oaiEntries = Object.entries(countries)
    .filter(([, c]) => c.oai_rank != null)
    .sort((a, b) => b[1].oai_rank - a[1].oai_rank);
  oaiEntries.forEach(([, c], idx) => {
    c.oai_q = Math.min(5, Math.floor((idx / oaiEntries.length) * 5) + 1);
  });
}

/* Alphabetical order: Anthropic -> Google ATLAS -> OpenAI (all per-capita quintiles Q1-Q5) */
const MAP_SPECS = [
  {
    key: "anth",
    title: "Anthropic (AEI R6)",
    subtitle: "Per-capita usage index (Q1–Q5) · May 2026",
    color: "var(--c2)",
    bins: QUINTILE_BINS(["#faf3e3", "var(--c2)", "var(--c7)", "var(--c2d)", "#b07b28"]),
    get: c => c?.anth_q,
  },
  {
    key: "atlas",
    title: "Google ATLAS (v1)",
    subtitle: "Per-capita adoption quintile (Q1–Q5) · Apr 2026",
    color: "var(--c1)",
    bins: QUINTILE_BINS(["#e6f2ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"]),
    get: c => c?.atlas_q,
  },
  {
    key: "oai",
    title: "OpenAI (Signals R2)",
    subtitle: "Per-capita usage rank (Q1–Q5) · Q3 2026",
    color: "var(--c6)",
    bins: QUINTILE_BINS(["#e4f4ef", "var(--c6)", "var(--green-deep)", "var(--c6d)", "#2d8a75"]),
    get: c => c?.oai_q,
  },
];

function drawGeoExplorer(data, world, profiles, geoData) {
  const host = document.getElementById("geo-explorer");
  host.innerHTML = "";
  const countries = data.countries || {};
  computeQuintiles(countries);
  const isoToReg = geoData?.iso_to_region || {};

  // Region / Country selector bar above the 3 maps
  if (geoData?.regions) {
    const rBar = document.createElement("div");
    rBar.className = "controls";
    rBar.style.marginBottom = "12px";
    const mkBtn = (regVal, label) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.selectedRegion === regVal ? " on" : "");
      b.textContent = label;
      b.addEventListener("click", () => {
        state.selectedRegion = regVal;
        drawGeoExplorer(data, world, profiles, geoData);
      });
      return b;
    };
    rBar.appendChild(mkBtn(null, "Country view"));
    geoData.regions.forEach(reg => rBar.appendChild(mkBtn(reg, reg)));
    host.appendChild(rBar);
  }

  const grid = document.createElement("div");
  grid.className = "geo-grid";

  const mapsCol = document.createElement("div");
  mapsCol.className = "geo-maps-col";

  const profileCol = document.createElement("aside");
  profileCol.className = "geo-profile";
  profileCol.setAttribute("aria-label", "Selected country or region details");

  grid.appendChild(mapsCol);
  grid.appendChild(profileCol);
  host.appendChild(grid);

  const W = 560, H = 250;
  const proj = d3.geoNaturalEarth1().fitExtent([[4, 4], [W - 4, H - 4]], world);
  const path = d3.geoPath(proj);

  const mapPaths = [];

  function syncSelection(hoverId = null, raiseSelected = false) {
    const reg = state.selectedRegion;
    mapPaths.forEach(sel => {
      sel.attr("fill-opacity", d => (!reg || isoToReg[d.id] === reg ? 1 : 0.22))
         .attr("stroke", d => {
           if (d.id === hoverId) return "var(--ink)";
           if (!reg && d.id === state.selectedCountry) return "var(--ink)";
           if (reg && isoToReg[d.id] === reg) return "var(--stroke)";
           return "var(--stroke)";
         })
         .attr("stroke-width", d => {
           if (!reg && d.id === state.selectedCountry) return 1.9;
           if (d.id === hoverId) return 1.3;
           return 0.45;
         });
      if (raiseSelected && !reg) {
        sel.filter(d => d.id === state.selectedCountry).raise();
      }
    });
  }

  function renderActiveProfile() {
    if (state.selectedRegion && geoData?.region_profiles?.[state.selectedRegion]) {
      renderRegionProfile(profileCol, state.selectedRegion, geoData.region_profiles[state.selectedRegion], profiles, () => {
        state.selectedRegion = null;
        drawGeoExplorer(data, world, profiles, geoData);
      });
    } else {
      renderCountryProfile(profileCol, countries, profiles, syncSelection);
    }
  }

  MAP_SPECS.forEach(spec => {
    const card = document.createElement("div");
    card.className = "geo-map-card";

    const head = document.createElement("div");
    head.className = "geo-map-head";
    head.innerHTML = `<h3><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:${spec.color};vertical-align:0;margin-right:7px;"></i>${esc(spec.title)}</h3><span class="meta">${esc(spec.subtitle)}</span>`;
    card.appendChild(head);

    const leg = document.createElement("div");
    leg.className = "legend";
    leg.style.cssText = "font-size:12px;margin:0 0 6px;gap:4px 10px;";
    leg.innerHTML = spec.bins.map((b, idx) =>
      `<span><i class="sw" style="width:10px;height:10px;background:${b.color}"></i>${idx === 0 ? "Q1 low" : idx === 4 ? "Q5 high" : `Q${idx + 1}`}</span>`
    ).join("") + `<span><i class="sw" style="width:10px;height:10px;background:var(--surface-2)"></i>No data</span>`;
    card.appendChild(leg);

    const fig = document.createElement("div");
    fig.className = "fig";
    card.appendChild(fig);

    const svg = d3.select(fig).append("svg")
      .attr("viewBox", `0 0 ${W} ${H}`)
      .attr("width", "100%")
      .style("display", "block");

    const fillFor = c => {
      const v = spec.get(c);
      if (v == null) return "var(--surface-2)";
      const hit = spec.bins.find(b => b.test(v));
      return hit ? hit.color : "var(--surface-2)";
    };

    const paths = svg.selectAll("path")
      .data(world.features)
      .join("path")
      .attr("d", path)
      .attr("fill", d => fillFor(countries[d.id]))
      .attr("class", "ml-mark")
      .on("mouseenter", (ev, d) => {
        syncSelection(d.id);
        const c = countries[d.id];
        const name = c?.name || d.properties.name || d.id;
        const lines = [];
        if (c?.anth_aui != null) lines.push(`Anthropic: Q${c.anth_q}/5 (${c.anth_aui.toFixed(2)}×)`);
        if (c?.atlas_q != null)  lines.push(`Google ATLAS: Q${c.atlas_q}/5`);
        if (c?.oai_q != null)    lines.push(`OpenAI: Q${c.oai_q}/5 (#${c.oai_rank})`);
        showTip(ev, `
          <div class="ml-title">${esc(name)}</div>
          <div class="ml-note">${lines.length ? esc(lines.join(" · ")) : "No country-level data"}</div>
          <div class="ml-hint">Click to view country profile on the right</div>
        `);
      })
      .on("mousemove", ev => moveTip(ev))
      .on("mouseleave", () => {
        syncSelection(null);
        hideTip();
      })
      .on("click", (_, d) => {
        if (!profiles[d.id]) return;   // no profile (e.g. the two "-99" shapes): keep the current selection
        state.selectedCountry = d.id;
        state.anthShowAllOcc = false;
        if (state.selectedRegion) {
          state.selectedRegion = null;
          drawGeoExplorer(data, world, profiles, geoData);
          return;
        }
        syncSelection(null, true);
        renderActiveProfile();
      });

    mapPaths.push(paths);
    mapsCol.appendChild(card);
  });

  syncSelection(null, true);
  renderActiveProfile();
}

function renderRegionProfile(host, regionName, rp, profiles, onPickCountry) {
  const opts = rp.codes
    .filter(k => profiles[k])
    .sort((a, b) => profiles[a].name.localeCompare(profiles[b].name))
    .map(k => `<option value="${esc(k)}">${esc(profiles[k].name)}</option>`)
    .join("");

  let anthHtml = `<p class="meta">No countries in this region published in Anthropic AEI R6.</p>`;
  if (rp.anth) {
    const a = rp.anth;
    anthHtml = `
      <div class="geo-kpis">
        <span class="geo-kpi">Mean per-capita: <strong>${a.aui != null ? `${a.aui.toFixed(2)}×` : "—"}</strong></span>
        <span class="geo-kpi">Countries: <strong>${a.n}</strong></span>
        ${a.auton != null ? `<span class="geo-kpi">AI autonomy: <strong>${a.auton.toFixed(2)}</strong> / 5</span>` : ""}
      </div>
      ${renderSplitBar("Use case (regional mean)", [
        { label: "Work", val: a.work, color: "var(--c1)" },
        { label: "Personal", val: a.pers, color: "var(--c2)" },
        { label: "Coursework", val: a.course, color: "var(--c3)" },
      ])}
      ${renderSplitBar("Collaboration (regional mean)", [
        { label: "Automation", val: a.auto, color: "var(--c5)" },
        { label: "Augmentation", val: a.aug, color: "var(--c6)" },
      ])}
      <div class="geo-subhead">Top 5 SOC major groups (regional mean)</div>
      ${renderHbarList(a.occ.slice(0, 5), "var(--c2)")}
    `;
  }

  let atlasHtml = `<p class="meta">No countries in this region published in Google ATLAS v1.</p>`;
  if (rp.atlas) {
    const g = rp.atlas;
    atlasHtml = `
      <div class="geo-kpis">
        <span class="geo-kpi">Median per-capita: <strong>Q${g.q_med}/5</strong></span>
        ${g.work != null ? `<span class="geo-kpi">Mean work share: <strong>${g.work.toFixed(1)}%</strong></span>` : ""}
        <span class="geo-kpi">Countries: <strong>${g.n}</strong></span>
      </div>
      ${g.top_langs && g.top_langs.length ? `<div class="geo-subhead">Most common #1 language (by country count)</div><div class="geo-kpis">${g.top_langs.map(([l, cnt]) => `<span class="geo-kpi">${esc(l)} (${cnt})</span>`).join("")}</div>` : ""}
    `;
  }

  let oaiHtml = `<p class="meta">No countries in this region published in OpenAI Signals R2.</p>`;
  if (rp.oai) {
    const o = rp.oai;
    oaiHtml = `
      <div class="geo-kpis">
        ${o.rank_med != null ? `<span class="geo-kpi">Median per-capita rank: <strong>#${o.rank_med}</strong></span>` : ""}
        ${o.work != null ? `<span class="geo-kpi">Mean work-related: <strong>${o.work.toFixed(1)}%</strong></span>` : ""}
        <span class="geo-kpi">Countries: <strong>${o.n}</strong></span>
      </div>
      ${o.gender ? renderSplitBar("Name-associated gender (regional mean)", [
        { label: "Feminine", val: o.gender[0], color: "var(--c4)" },
        { label: "Masculine", val: o.gender[1], color: "var(--c1)" },
      ]) : ""}
      ${o.ade ? renderSplitBar("Work intent (Ask / Do / Express)", [
        { label: "Ask", val: o.ade[0], color: "var(--c1)" },
        { label: "Do", val: o.ade[1], color: "var(--c6)" },
        { label: "Express", val: o.ade[2], color: "var(--c2)" },
      ]) : ""}
      <div class="geo-subhead">Top O*NET work activities (${o.iwa_n} countries w/ IWAs)</div>
      ${o.iwas && o.iwas.length ? renderHbarList(o.iwas.slice(0, 5), "var(--c6)") : `<p class="meta">No quarterly IWAs published for this region.</p>`}
    `;
  }

  host.innerHTML = `
    <div class="geo-profile-head">
      <h3>${esc(regionName)}</h3>
      <select class="geo-select" id="geo-region-country-pick" aria-label="Inspect a country in this region">
        <option value="">Inspect a country in ${esc(regionName)}…</option>
        ${opts}
      </select>
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c2);"></i>Anthropic (AEI R6)</strong>
        <span class="meta">May 2026 · unweighted country mean</span>
      </div>
      ${anthHtml}
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c1);"></i>Google ATLAS (v1)</strong>
        <span class="meta">Apr 2026</span>
      </div>
      ${atlasHtml}
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c6);"></i>OpenAI (Signals R2)</strong>
        <span class="meta">Q3 / Sep 2026 · unweighted country mean</span>
      </div>
      ${oaiHtml}
    </div>
  `;

  const pick = host.querySelector("#geo-region-country-pick");
  if (pick) {
    pick.addEventListener("change", () => {
      if (!pick.value) return;
      state.selectedCountry = pick.value;
      state.anthShowAllOcc = false;
      onPickCountry();
    });
  }
}

function renderSplitBar(title, segments) {
  const valid = segments.filter(s => s.val != null && s.val > 0);
  if (!valid.length) return "";
  const total = valid.reduce((a, s) => a + s.val, 0) || 100;
  return `
    <div class="splitbar-wrap">
      <div class="splitbar-lbl">
        <span><strong>${esc(title)}</strong></span>
        <span>${valid.map(s => `${esc(s.label)} ${s.val.toFixed(0)}%`).join(" · ")}</span>
      </div>
      <div class="splitbar">
        ${valid.map(s => `<span style="width:${(s.val / total * 100).toFixed(1)}%;background:${s.color}" title="${esc(s.label)}: ${s.val.toFixed(1)}%"></span>`).join("")}
      </div>
    </div>
  `;
}

function renderHbarList(items, color, maxVal) {
  if (!items || !items.length) return `<p class="meta">Not published for this country.</p>`;
  const mx = maxVal || Math.max(...items.map(x => x[1] || 0), 1);
  return `<ul class="hbar-list">${items.map(([name, val]) => {
    const pct = val != null ? Math.max(2, Math.min(100, (val / mx) * 100)) : 0;
    return `<li>
      <span class="hbar-name" title="${esc(name)}">${esc(name)}</span>
      <span class="hbar-track"><span style="width:${pct.toFixed(1)}%;background:${color}"></span></span>
      <span class="hbar-val">${val != null ? `${val.toFixed(1)}%` : "—"}</span>
    </li>`;
  }).join("")}</ul>`;
}

function renderCountryProfile(host, countries, profiles, syncSelection) {
  const code = state.selectedCountry;
  const p = profiles[code];
  const c = countries[code] || {};
  const countryName = p?.name || c.name || code;

  // Alphabetical country options
  const opts = Object.entries(profiles)
    .sort((a, b) => a[1].name.localeCompare(b[1].name))
    .map(([k, v]) => `<option value="${esc(k)}"${k === code ? " selected" : ""}>${esc(v.name)}</option>`)
    .join("");

  // 1. Anthropic block
  let anthHtml = `<p class="meta">Not published in Anthropic AEI R6 (below country sample floor).</p>`;
  if (p?.anth) {
    const a = p.anth;
    const occList = state.anthShowAllOcc ? a.occ : a.occ.slice(0, 5);
    const hasMore = a.occ && a.occ.length > 5;
    anthHtml = `
      <div class="geo-kpis">
        ${a.aui != null ? `<span class="geo-kpi">Per-capita: <strong>${a.aui.toFixed(2)}×</strong> (Q${c.anth_q || "—"}/5)</span>` : ""}
        ${a.pct != null ? `<span class="geo-kpi">Global share: <strong>${a.pct.toFixed(2)}%</strong></span>` : ""}
        ${a.auton != null ? `<span class="geo-kpi">AI autonomy: <strong>${a.auton.toFixed(2)}</strong> / 5</span>` : ""}
      </div>
      ${renderSplitBar("Use case", [
        { label: "Work", val: a.work, color: "var(--c1)" },
        { label: "Personal", val: a.pers, color: "var(--c2)" },
        { label: "Coursework", val: a.course, color: "var(--c3)" },
      ])}
      ${renderSplitBar("Collaboration", [
        { label: "Automation", val: a.auto, color: "var(--c5)" },
        { label: "Augmentation", val: a.aug, color: "var(--c6)" },
      ])}
      <div class="geo-subhead">Top SOC major groups (${occList.length} of ${a.occ.length})</div>
      ${renderHbarList(occList, "var(--c2)")}
      ${hasMore ? `<div style="margin-top:6px"><button type="button" class="seg" id="anth-occ-toggle" style="font-size:12px;padding:2px 9px;">${state.anthShowAllOcc ? "Show top 5" : `Show top ${a.occ.length}`}</button></div>` : ""}
    `;
  }

  // 2. Google ATLAS block
  let atlasHtml = `<p class="meta">Not published in Google ATLAS v1.</p>`;
  if (p?.atlas) {
    const g = p.atlas;
    atlasHtml = `
      <div class="geo-kpis">
        ${g.q != null ? `<span class="geo-kpi">Per-capita: <strong>Q${g.q}/5</strong></span>` : ""}
        ${g.work != null ? `<span class="geo-kpi">Work share: <strong>${g.work.toFixed(1)}%</strong></span>` : ""}
      </div>
      <div class="geo-subhead">Top 3 languages</div>
      ${g.langs && g.langs.length ? renderHbarList(g.langs, "var(--c1)", 100) : `<p class="meta">Suppressed (published for top two volume quintiles).</p>`}
      <div class="geo-subhead">Top 3 minor occupation groups</div>
      ${g.occs && g.occs.length ? renderHbarList(g.occs, "var(--c1)") : `<p class="meta">Suppressed (lowest volume quintile).</p>`}
    `;
  }

  // 3. OpenAI block
  let oaiHtml = `<p class="meta">Not published in OpenAI Signals R2.</p>`;
  if (p?.oai) {
    const o = p.oai;
    oaiHtml = `
      <div class="geo-kpis">
        ${o.rank != null ? `<span class="geo-kpi">Per-capita rank: <strong>#${o.rank}</strong> (Q${c.oai_q || "—"}/5)</span>` : ""}
        ${o.work != null ? `<span class="geo-kpi">Work-related: <strong>${o.work.toFixed(1)}%</strong></span>` : ""}
      </div>
      ${o.gender ? renderSplitBar("Name-associated gender", [
        { label: "Feminine", val: o.gender[0], color: "var(--c4)" },
        { label: "Masculine", val: o.gender[1], color: "var(--c1)" },
      ]) : ""}
      ${o.age && o.age.length ? `
        <div class="geo-subhead">Age group share</div>
        ${renderHbarList(o.age, "var(--c6)")}
      ` : ""}
      ${o.ade ? renderSplitBar("Work intent (Ask / Do / Express)", [
        { label: "Ask", val: o.ade[0], color: "var(--c1)" },
        { label: "Do", val: o.ade[1], color: "var(--c6)" },
        { label: "Express", val: o.ade[2], color: "var(--c2)" },
      ]) : ""}
      <div class="geo-subhead">Top O*NET work activities (IWAs)</div>
      ${o.iwas && o.iwas.length ? renderHbarList(o.iwas.slice(0, 5), "var(--c6)") : `<p class="meta">Quarterly IWAs not published for this country (94 countries covered).</p>`}
    `;
  }

  host.innerHTML = `
    <div class="geo-profile-head">
      <h3>${esc(countryName)}</h3>
      <select class="geo-select" id="geo-country-select" aria-label="Choose a country">${opts}</select>
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c2);"></i>Anthropic (AEI R6)</strong>
        <span class="meta">May 2026</span>
      </div>
      ${anthHtml}
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c1);"></i>Google ATLAS (v1)</strong>
        <span class="meta">Apr 2026</span>
      </div>
      ${atlasHtml}
    </div>

    <div class="geo-src-block">
      <div class="geo-src-title">
        <strong><i class="sw" style="display:inline-block;width:10px;height:10px;border-radius:3px;border:1px solid var(--stroke);background:var(--c6);"></i>OpenAI (Signals R2)</strong>
        <span class="meta">Q3 / Sep 2026</span>
      </div>
      ${oaiHtml}
    </div>
  `;

  const sel = host.querySelector("#geo-country-select");
  if (sel) {
    sel.addEventListener("change", () => {
      state.selectedCountry = sel.value;
      state.anthShowAllOcc = false;
      syncSelection(null, true);
      renderCountryProfile(host, countries, profiles, syncSelection);
    });
  }
  const tog = host.querySelector("#anth-occ-toggle");
  if (tog) {
    tog.addEventListener("click", () => {
      state.anthShowAllOcc = !state.anthShowAllOcc;
      renderCountryProfile(host, countries, profiles, syncSelection);
    });
  }
}

function drawGeography(data) {
  const host = document.getElementById("geo-coverage");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Geographic reach by platform";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Total countries and subnational regions published in each dataset.";
  host.appendChild(cap);

  const geo = data.geography;
  const colorByIdx = ["var(--c2)", "var(--c6)", "var(--c1)", "var(--c3)"];
  const W = 720, rowH = 30, labelW = 190, rightPad = 90, topPad = 8;
  const H = topPad + geo.length * rowH + 8;
  const maxC = d3.max(geo, g => g.countries) || 220;

  const fig = document.createElement("div");
  fig.className = "fig";
  fig.style.marginBottom = "16px";
  host.appendChild(fig);

  const svg = d3.select(fig).append("svg")
    .attr("viewBox", `0 0 ${W} ${H}`)
    .attr("width", "100%")
    .style("max-width", "720px")
    .style("display", "block");

  geo.forEach((g, i) => {
    const y = topPad + i * rowH;
    const bw = Math.max(4, (g.countries / maxC) * (W - labelW - rightPad));
    svg.append("text")
      .attr("x", labelW - 12).attr("y", y + 17)
      .attr("text-anchor", "end").attr("class", "rowlabel")
      .text(g.source);

    svg.append("rect")
      .attr("class", "mark")
      .attr("x", labelW).attr("y", y + 4).attr("width", bw).attr("height", 18).attr("rx", 3)
      .attr("fill", colorByIdx[i] || "var(--c1)");

    svg.append("text")
      .attr("x", labelW + bw + 8).attr("y", y + 17)
      .attr("class", "axistitle")
      .text(`${g.countries} ${g.countries === 1 ? "country" : "countries"}`);
  });

  const wrap = document.createElement("div");
  wrap.className = "tablewrap";
  wrap.innerHTML = `<table>
    <thead>
      <tr>
        <th>Platform</th>
        <th style="text-align:right">Countries</th>
        <th style="text-align:right">Subregions / states</th>
        <th>Subregion granularity</th>
        <th>Occupation-level geography</th>
        <th>Time span</th>
      </tr>
    </thead>
    <tbody>
      ${geo.map(g => `<tr>
        <td><strong>${esc(g.source)}</strong></td>
        <td class="n">${g.countries}</td>
        <td class="n">${g.subregions_or_states}</td>
        <td>${esc(g.subregion_type)}</td>
        <td>${esc(g.occupation_geo)}</td>
        <td>${esc(g.time_span)}</td>
      </tr>`).join("")}
    </tbody>
  </table>`;
  host.appendChild(wrap);
}

async function init() {
  try {
    drawCoverageMatrix();
    drawTimeSeries();
    const [res, worldRes, profRes, netRes, demoRes, geoRes, trendRes] = await Promise.all([
      fetch("data/adoption/adoption.json", { cache: "no-store" }),
      fetch("data/adoption/world-110m.json", { cache: "no-store" }),
      fetch("data/adoption/country_profiles.json", { cache: "no-store" }),
      fetch("data/adoption/networks.json", { cache: "no-store" }),
      fetch("data/adoption/demographics.json", { cache: "no-store" }),
      fetch("data/adoption/geo_analytics.json", { cache: "no-store" }),
      fetch("data/adoption/trends.json", { cache: "no-store" }),
    ]);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    if (trendRes.ok) {
      const trends = await trendRes.json();
      drawTimeTrends(trends);
    }
    if (demoRes.ok) {
      const demo = await demoRes.json();
      drawDemographics(demo);
    }
    const geoData = geoRes.ok ? await geoRes.json() : null;
    if (geoData) {
      drawGeoGdp(geoData);
      drawRegionOccBars(geoData);
    }
    drawTiles(data);
    if (netRes.ok) {
      const netData = await netRes.json();
      drawOccNetwork(netData);
    }
    drawMajorGroups(data);
    drawCorrelations(data);
    drawBroadExplorer(data);
    if (worldRes.ok && profRes.ok) {
      const [world, profiles] = await Promise.all([worldRes.json(), profRes.json()]);
      world.features.forEach(f => { if (f.id === "CN-TW") f.id = "TW"; });   // the map keys Taiwan as CN-TW, the data as TW
      drawGeoExplorer(data, world, profiles, geoData);
    }
    drawGeography(data);
  } catch (err) {
    const el = document.getElementById("major-groups");
    if (el) el.innerHTML = `<div class="err">Could not load adoption data (${esc(err.message)}).</div>`;
  }
}

init();
