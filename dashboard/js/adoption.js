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
  anthShowAllOcc: false,
  netLevel: "broad",        // "broad" | "detailed"
  netMetric: "class",       // default to Occupation class so structure is immediately clear
  netQuery: "",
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
  cap.textContent = "Each platform is split into US and Outside-US rows because occupational and task granularity often narrow outside the United States. Hover or click any cell for methodological details.";
  host.appendChild(cap);

  const cols = [
    ["geo",     "Geography"],
    ["occDet",  "Occupation granularity"],
    ["occMaj",  "Major groups"],
    ["tasks",   "Tasks / IWAs"],
    ["usage",   "Usage type"],
    ["leisure", "Leisure / non-work"],
    ["demo",    "Demographics & languages"],
    ["time",    "Time span"],
  ];

  const wrap = document.createElement("div");
  wrap.className = "tablewrap";
  const table = document.createElement("table");
  table.className = "cov-table";
  table.innerHTML = `<thead><tr><th>Platform</th><th>Region</th>${cols.map(([, l]) => `<th>${esc(l)}</th>`).join("")}</tr></thead>`;
  const tbody = document.createElement("tbody");

  COVERAGE_PLATFORMS.forEach(p => {
    p.rows.forEach((r, idx) => {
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

/* ── Section 03: Adoption by geography ─────────────────────────────────── */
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

function drawGeoExplorer(data, world, profiles) {
  const host = document.getElementById("geo-explorer");
  host.innerHTML = "";
  const countries = data.countries || {};
  computeQuintiles(countries);

  const grid = document.createElement("div");
  grid.className = "geo-grid";

  const mapsCol = document.createElement("div");
  mapsCol.className = "geo-maps-col";

  const profileCol = document.createElement("aside");
  profileCol.className = "geo-profile";
  profileCol.setAttribute("aria-label", "Selected country details");

  grid.appendChild(mapsCol);
  grid.appendChild(profileCol);
  host.appendChild(grid);

  const W = 560, H = 250;
  const proj = d3.geoNaturalEarth1().fitExtent([[4, 4], [W - 4, H - 4]], world);
  const path = d3.geoPath(proj);

  const mapPaths = [];

  function syncSelection(hoverId = null, raiseSelected = false) {
    mapPaths.forEach(sel => {
      sel.attr("stroke", d => (d.id === state.selectedCountry || d.id === hoverId ? "var(--ink)" : "var(--stroke)"))
         .attr("stroke-width", d => (d.id === state.selectedCountry ? 1.9 : d.id === hoverId ? 1.3 : 0.45));
      if (raiseSelected) {
        sel.filter(d => d.id === state.selectedCountry).raise();
      }
    });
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
        syncSelection(null, true);
        renderCountryProfile(profileCol, countries, profiles, syncSelection);
      });

    mapPaths.push(paths);
    mapsCol.appendChild(card);
  });

  syncSelection(null, true);
  renderCountryProfile(profileCol, countries, profiles, syncSelection);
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
    const [res, worldRes, profRes, netRes] = await Promise.all([
      fetch("data/adoption/adoption.json", { cache: "no-store" }),
      fetch("data/adoption/world-110m.json", { cache: "no-store" }),
      fetch("data/adoption/country_profiles.json", { cache: "no-store" }),
      fetch("data/adoption/networks.json", { cache: "no-store" }),
    ]);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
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
      drawGeoExplorer(data, world, profiles);
    }
    drawGeography(data);
  } catch (err) {
    const el = document.getElementById("major-groups");
    if (el) el.innerHTML = `<div class="err">Could not load adoption data (${esc(err.message)}).</div>`;
  }
}

init();
