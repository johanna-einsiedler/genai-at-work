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
        usage: ["Automation & augmentation", "Automation vs. augmentation shares, 5 collaboration patterns (directive, feedback loop, task iteration, learning, validation), AI autonomy (1–5), multitasking, and artifact types."],
        leisure: ["Work, personal & coursework", "Splits conversations into work, personal, and coursework shares, plus a request topic hierarchy."],
        demo: ["—", "No user demographics (age/gender). Publishes estimated task-required years of human/AI education, not user characteristics."],
        time: ["Feb 2025 – May 2026 (6 snapshots)", "R1 (Feb 2025), R2 (Mar 2025), 1-week snapshots in Aug 2025 (R3), Nov 2025 (R4), Feb 2026 (R5), and two calendar-month snapshots Apr & May 2026 (R6)."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["120 countries · ~600 subregions", "Country and ISO-2 subregion coverage (subject to sample floors), with per-capita Anthropic Usage Index at country level."],
        occDet: ["505 detailed", "6-digit detailed SOC usage shares (pct) across non-US countries and subregions where sample floors are met."],
        occMaj: ["22 major", "2-digit SOC major groups with full metrics at country level (where sample floors are met)."],
        tasks: ["1,139 O*NET tasks", "Full O*NET hierarchy (Task, DWA, IWA, GWA) for countries and subregions; full metrics at Country GWA level."],
        usage: ["Automation & augmentation", "Full collaboration, autonomy, and time/education metrics published at Country Major Group and GWA levels."],
        leisure: ["Work, personal & coursework", "Work, personal, and coursework shares published by country and subregion."],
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
        usage: ["Ask, Do & Express", "Monthly Ask / Do / Express intent split by work-related status, plus plan type."],
        leisure: ["Work, non-work & school", "Monthly work vs. non-work and schoolwork shares, plus coarse non-work topics."],
        demo: ["Age & gender", "Monthly age-group and gender shares (overall and crossed with topics) for the US."],
        time: ["Jul 2024 – Sep 2026 (monthly & qtr)", "Continuous monthly series (27 months, Jul 2024 – Sep 2026) for topics, work & demographics; continuous quarterly series (7 quarters, Q1 2025 – Q3 2026) for IWAs and US states."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["159 countries (93 w/ work activities)", "All 159 non-US countries have monthly topics, work/non-work, and broad demographics; 93 of them (94 including the US) also have quarterly O*NET work activities (IWAs) used to map occupations."],
        occDet: ["438 broad (93 countries)", "Derived via O*NET IWA→SOC crosswalk for the 93 non-US countries with IWA data (94 including US). The other 66 countries have topics & demographics only."],
        occMaj: ["22 major (93 countries)", "Aggregated to 22 SOC major groups for the 93 non-US countries with IWA data."],
        tasks: ["165 O*NET IWAs (93 countries)", "Quarterly work-related message shares across 165 O*NET Intermediate Work Activities in 93 non-US countries (94 incl. US)."],
        usage: ["Ask, Do & Express", "Monthly Ask / Do / Express intent shares across countries."],
        leisure: ["Work & non-work", "Monthly work vs. non-work shares and coarse topics across 159 non-US countries."],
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
        tasks: ["Non-routine cognitive share", "No per-task rows; publishes occupation-level share of interactions on non-routine cognitive tasks (major groups)."],
        usage: ["Full automation share", "Estimated share of work interactions requesting end-to-end task execution rather than iterative co-piloting (published at major-group level)."],
        leisure: ["Household & leisure (ATUS)", "Only source with explicit 3-tier American Time Use Survey (ATUS) household & leisure activities across 10 weekly time blocks."],
        demo: ["Top 3 languages (shares)", "Publishes the top 3 languages and their percentage shares for the US and each of the 51 states/DC; no user age or gender."],
        time: ["Apr 2026 (1 snapshot)", "Single 1-month snapshot from April 2026 covering Gemini App, Google AI Mode, and Gemini API."],
      },
      {
        region: "Outside US", cls: "nonus",
        geo: ["217 countries", "Overall country adoption & intensity index (plus top 3 languages and top 3 occupations) for 217 non-US countries/territories; full occupation & household tables are Global only."],
        occDet: ["Global only (375 broad)", "Published as a single Global aggregate (375 broad SOCs); not broken down by individual non-US country."],
        occMaj: ["Global only (22 major)", "Published at Global aggregate level only; not broken down by individual non-US country."],
        tasks: ["Global task saturation", "Share of an occupation's O*NET tasks with observed AI use above low (25-user) and high (100-user) thresholds — Global aggregate only."],
        usage: ["Global full automation", "End-to-end full automation share published at Global major-group level only."],
        leisure: ["Global household & leisure", "3-tier ATUS household & leisure time-use across 10 weekly time blocks — Global aggregate only."],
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
        usage: ["AI applicability score", "0–1 completion × scope applicability score from Bing Copilot (not a usage share summing to 100%)."],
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
function drawGeography(data) {
  const host = document.getElementById("geo-coverage");
  host.innerHTML = "";

  const h3 = document.createElement("h3");
  h3.textContent = "Geographic reach by platform";
  host.appendChild(h3);

  const cap = document.createElement("p");
  cap.className = "caption";
  cap.textContent = "Countries and subnational regions published in each release. Next step: interactive country choropleths, US state comparisons, and per-capita adoption intensity charts.";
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
    const res = await fetch("data/adoption/adoption.json", { cache: "no-store" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const data = await res.json();
    drawTiles(data);
    drawMajorGroups(data);
    drawCorrelations(data);
    drawBroadExplorer(data);
    drawGeography(data);
  } catch (err) {
    const el = document.getElementById("major-groups");
    if (el) el.innerHTML = `<div class="err">Could not load adoption data (${esc(err.message)}).</div>`;
  }
}

init();
