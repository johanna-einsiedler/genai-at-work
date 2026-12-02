/* Exposure–Exposure comparison module (aligned with arXiv:2509.15265).
   Driven by a shared classification switcher: Detailed 6-digit SOC | Broad SOC | ISCO-08.
   Renders:
     1. Exposure × Exposure correlation matrix (Post-GenAI / Pre-GenAI / Robotics) + click-to-scatter
     2. Major-group horizontal bar comparison (22 SOC major groups or 9 ISCO-08 major groups)
     3. Searchable Most Exposed & Most Disagreed occupations table
     4. Exposure on the Occupation Similarity Network (O*NET jobspace for SOC; native ESCO v1.1.1 jobspace for ISCO-08)
*/

const SOC_CLASS_MAP = {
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

const SOC_PERIMETER_LABELS = [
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

const ISCO_CLASS_MAP = {
  "1": { name: "Managers",                       color: "var(--c6d)" },
  "2": { name: "Professionals",                  color: "var(--c1d)" },
  "3": { name: "Technicians & Assoc. Prof.",     color: "var(--c3d)" },
  "4": { name: "Clerical Support",               color: "var(--c6)" },
  "5": { name: "Service & Sales",                color: "var(--c4d)" },
  "6": { name: "Skilled Agricultural",           color: "var(--c2d)" },
  "7": { name: "Craft & Related Trades",         color: "var(--c5)" },
  "8": { name: "Plant & Machine Operators",      color: "var(--c9)" },
  "9": { name: "Elementary Occupations",         color: "var(--c8)" },
};

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, m => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

function cellBg(r) {
  if (r === null || Number.isNaN(r)) return "var(--surface-2)";
  const a = Math.min(1, Math.abs(r) / 0.85);
  if (a < 0.05) return "#ffffff";
  if (r > 0) {
    const R = Math.round(255 + (156 - 255) * a);
    const G = Math.round(255 + (202 - 255) * a);
    const B = Math.round(255 + (240 - 255) * a);
    return `rgb(${R},${G},${B})`;
  }
  const R = Math.round(255 + (237 - 255) * a);
  const G = Math.round(255 + (189 - 255) * a);
  const B = Math.round(255 + (201 - 255) * a);
  return `rgb(${R},${G},${B})`;
}

function avgRanks(arr) {
  const n = arr.length;
  const rvals = arr.map(v => Math.round(v * 1e9) / 1e9);
  const idx = Array.from({ length: n }, (_, i) => i).sort((a, b) => rvals[a] - rvals[b]);
  const out = new Array(n);
  let i = 0;
  while (i < n) {
    let j = i;
    while (j + 1 < n && rvals[idx[j + 1]] === rvals[idx[i]]) j++;
    const r = 0.5 * (i + j) + 1;
    for (let k = i; k <= j; k++) out[idx[k]] = r;
    i = j + 1;
  }
  return out;
}

function pctRankMap(rows, codeKey, getVal) {
  const valid = [];
  for (const r of rows) {
    const v = getVal(r);
    if (v !== null && v !== undefined && Number.isFinite(v)) {
      valid.push([r[codeKey], v]);
    }
  }
  const out = new Map();
  if (!valid.length) return out;
  const ranks = avgRanks(valid.map(x => x[1]));
  const denom = Math.max(1, valid.length - 1);
  for (let i = 0; i < valid.length; i++) {
    out.set(valid[i][0], (100 * (ranks[i] - 1)) / denom);
  }
  return out;
}

function olsStats(xs, ys) {
  const n = xs.length;
  if (n < 3) return { r: null, slope: null, intercept: null, n };
  let sx = 0, sy = 0;
  for (let i = 0; i < n; i++) { sx += xs[i]; sy += ys[i]; }
  const mx = sx / n, my = sy / n;
  let sxx = 0, syy = 0, sxy = 0;
  for (let i = 0; i < n; i++) {
    const dx = xs[i] - mx, dy = ys[i] - my;
    sxx += dx * dx; syy += dy * dy; sxy += dx * dy;
  }
  if (sxx <= 0 || syy <= 0) return { r: null, slope: null, intercept: null, n };
  const r = Math.max(-1, Math.min(1, sxy / Math.sqrt(sxx * syy)));
  const slope = sxy / sxx;
  const intercept = my - slope * mx;
  return { r, slope, intercept, n };
}

function ensureTip() {
  let tip = document.getElementById("exp-usage-tip");
  if (!tip) {
    tip = document.createElement("div");
    tip.id = "exp-usage-tip";
    tip.className = "ml-tip";
    tip.style.display = "none";
    document.body.appendChild(tip);
  }
  return tip;
}

function showTip(tip, ev, html) {
  tip.innerHTML = html;
  tip.style.display = "block";
  const pad = 14;
  const w = tip.offsetWidth || 240;
  const h = tip.offsetHeight || 90;
  const x = Math.min(window.innerWidth - w - pad, ev.clientX + pad);
  const y = Math.max(pad, Math.min(window.innerHeight - h - pad, ev.clientY - h / 2));
  tip.style.left = `${x}px`;
  tip.style.top = `${y}px`;
}

// ── Main Renderer ────────────────────────────────────────────────────────────

export function renderExposureComparison(expData, netData, iscoNetData) {
  const ctrlHost = document.getElementById("exp-cmp-controls");
  const matHost = document.getElementById("exp-cmp-matrix");
  const majHost = document.getElementById("exp-cmp-major");
  const tblHost = document.getElementById("exp-cmp-table");
  const netHost = document.getElementById("exp-cmp-network");
  if (!ctrlHost || !matHost || !expData) return;

  const tip = ensureTip();
  const measures = (expData.meta?.measures || []).filter(m => m.category !== "observed");
  const orderedMeasures = [
    ...measures.filter(m => m.era === "post_genai"),
    ...measures.filter(m => m.era === "pre_genai"),
    ...measures.filter(m => m.era === "robotics"),
  ];
  const postIds = measures.filter(m => m.era === "post_genai").map(m => m.id);
  const byId = new Map(orderedMeasures.map(m => [m.id, m]));

  // Precompute per-classification disagreement SD across Post-GenAI percentile ranks
  const sdCache = new Map();
  function getPostSdMap(tax) {
    if (sdCache.has(tax)) return sdCache.get(tax);
    const rows = getRows(tax);
    const ck = getCodeKey(tax);
    const pMaps = postIds.map(id => pctRankMap(rows, ck, r => r.scores?.[id] ?? null));
    const out = new Map();
    for (const r of rows) {
      const code = r[ck];
      const vals = pMaps.map(m => m.get(code)).filter(v => v !== undefined);
      if (vals.length >= 3) {
        const mean = vals.reduce((a, b) => a + b, 0) / vals.length;
        const sd = Math.sqrt(vals.reduce((a, b) => a + (b - mean) ** 2, 0) / vals.length);
        out.set(code, sd);
      }
    }
    sdCache.set(tax, out);
    return out;
  }

  function getRows(tax) {
    if (tax === "soc2018") return expData.detailed_soc || [];
    if (tax === "broad_soc") return expData.broad_soc || [];
    return expData.isco08 || [];
  }

  function getCodeKey(tax) {
    if (tax === "soc2018") return "soc2018";
    if (tax === "broad_soc") return "broad_soc";
    return "isco08";
  }

  function getMajorKey(tax) {
    return tax === "isco08" ? "isco08_1d" : "major_soc";
  }

  const counts = expData.meta?.counts || {};
  const nSoc6 = counts.soc2018_detailed ?? (expData.detailed_soc || []).length;
  const nBroad = counts.soc2018_broad ?? (expData.broad_soc || []).length;
  const nIsco4 = counts.isco08_4digit ?? (expData.isco08 || []).length;
  const nSocMaj = counts.soc2018_major ?? (expData.major_soc || []).length;
  const nIscoMaj = counts.isco08_1digit ?? (expData.isco08_major || []).length;

  function taxLabel(tax) {
    if (tax === "soc2018") return `Detailed 6-digit SOC (${nSoc6} civilian)`;
    if (tax === "broad_soc") return `Broad SOC XX-XXX0 (${nBroad} civilian)`;
    return `ISCO-08 4-digit (${nIsco4} civilian)`;
  }

  const state = {
    tax: "soc2018",            // "soc2018" | "broad_soc" | "isco08"
    corrType: "spearman",      // "spearman" | "pearson"
    eraFilter: "all",          // "all" | "post_genai" | "pre_genai"
    pairScatter: null,         // [idA, idB] | null
    majorMode: "era_pair",     // "era_pair" | measure id
    tableSort: "post_genai",   // "post_genai" | "pre_genai" | "shift" | "disagree" | "measure"
    tableMeasure: "eloundou_human",
    tableQuery: "",
    tableShowAll: false,
    netMetric: "post_genai_pctile", // "class" | "post_genai_pctile" | "pre_genai_pctile" | "shift" | measure id
  };

  // ── Shared Top Switcher ────────────────────────────────────────────────────
  function drawTopSwitcher() {
    ctrlHost.innerHTML = "";
    const bar = document.createElement("div");
    bar.className = "adopt-toolbar";
    bar.style.margin = "0 0 14px";

    const left = document.createElement("div");
    left.className = "controls";
    left.style.margin = "0";
    const lbl = document.createElement("span");
    lbl.className = "meta";
    lbl.style.marginRight = "4px";
    lbl.textContent = "Classification:";
    left.appendChild(lbl);

    for (const [k, text] of [
      ["soc2018", `Detailed 6-digit SOC (${nSoc6})`],
      ["broad_soc", `Broad SOC (${nBroad})`],
      ["isco08", `ISCO-08 4-digit (${nIsco4})`],
    ]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.tax === k ? " on" : "");
      b.textContent = text;
      b.addEventListener("click", () => {
        state.tax = k;
        drawAll();
      });
      left.appendChild(b);
    }
    bar.appendChild(left);

    const note = document.createElement("span");
    note.className = "meta";
    note.textContent = state.tax === "isco08"
      ? "Civilian ISCO-08 (Armed Forces excluded); native for ILO & DAIOE; split-weighted BLS OEWS projection for SOC measures; ESCO v1.1.1 jobspace."
      : "Civilian SOC 2018 spine (Armed Forces excluded); broad & major rollups weighted by official US BLS OEWS May 2021 pre-GenAI employment.";
    bar.appendChild(note);

    ctrlHost.appendChild(bar);
  }

  // ── Card 1: Exposure × Exposure Correlation Matrix ─────────────────────────
  function drawMatrix() {
    matHost.innerHTML = "";
    const head = document.createElement("div");
    head.className = "adopt-toolbar";
    head.style.marginTop = "0";
    head.innerHTML = `
      <div>
        <h3>Agreement across exposure measures (${esc(taxLabel(state.tax))})</h3>
        <p class="caption" style="margin-bottom:0">
          Pairwise correlation across theoretical exposure indices grouped by <span class="era-pill post">Post-GenAI</span>, <span class="era-pill pre">Pre-GenAI</span>, and <span class="era-pill robo">Robotics</span>. Notice the sharp block structure: Post-GenAI indices agree strongly with one another, while Pre-GenAI and Robotics indices diverge. Click any cell to inspect the pairwise scatter.
        </p>
      </div>
    `;

    const right = document.createElement("div");
    right.className = "controls";
    right.style.margin = "0";
    for (const [k, text] of [["all", `All (${measures.length})`], ["post_genai", "Post-GenAI"], ["pre_genai", "Pre-GenAI"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.eraFilter === k ? " on" : "");
      b.textContent = text;
      b.addEventListener("click", () => { state.eraFilter = k; drawMatrix(); });
      right.appendChild(b);
    }
    const sp = document.createElement("span");
    sp.style.cssText = "width:6px;display:inline-block;";
    right.appendChild(sp);
    for (const [k, text] of [["spearman", "Spearman ρ"], ["pearson", "Pearson r"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.corrType === k ? " on" : "");
      b.textContent = text;
      b.addEventListener("click", () => { state.corrType = k; drawMatrix(); });
      right.appendChild(b);
    }
    head.appendChild(right);
    matHost.appendChild(head);

    const activeList = state.eraFilter === "all"
      ? orderedMeasures
      : orderedMeasures.filter(m => m.era === state.eraFilter);

    const corrMat = expData.correlations?.exposure_matrix?.[state.tax] || {};

    const wrap = document.createElement("div");
    wrap.className = "tablewrap";
    const table = document.createElement("table");
    table.className = "corr-table exp-matrix exp-sq-matrix";

    const thead = document.createElement("thead");
    const trH = document.createElement("tr");
    trH.innerHTML = `<th>Exposure measure</th>` + activeList.map(m =>
      `<th class="exp-rot-th ${m.era}" title="${esc(m.label)}"><div>${esc(m.short_label.replace("Gmyrek ILO ", "ILO ").replace("Brynjolfsson ", "BMR ").replace("Frey & Osborne", "F&O").replace("Septiandri ", "Sept."))}</div></th>`
    ).join("");
    thead.appendChild(trH);
    table.appendChild(thead);

    const tbody = document.createElement("tbody");
    let prevEra = null;
    for (const rowM of activeList) {
      const eraBreak = prevEra !== null && rowM.era !== prevEra;
      prevEra = rowM.era;
      const tr = document.createElement("tr");
      tr.className = `exp-row ${rowM.era}${eraBreak ? " exp-era-sep" : ""}`;

      const tdLbl = document.createElement("td");
      tdLbl.className = "exp-row-label";
      tdLbl.innerHTML = `<span class="exp-name">${esc(rowM.short_label)}</span><span class="exp-yr">${rowM.year}</span>`;
      tr.appendChild(tdLbl);

      let prevColEra = null;
      for (const colM of activeList) {
        const colBreak = prevColEra !== null && colM.era !== prevColEra;
        prevColEra = colM.era;
        const td = document.createElement("td");
        if (rowM.id === colM.id) {
          td.className = "corr-diag exp-sq-cell" + (colBreak ? " exp-col-sep" : "");
          td.textContent = "1.0";
        } else {
          const entry = corrMat[rowM.id]?.[colM.id] || {};
          const val = entry[state.corrType] ?? null;
          const isSel = state.pairScatter && state.pairScatter[0] === rowM.id && state.pairScatter[1] === colM.id;
          td.className = "exp-cell exp-sq-cell" + (colBreak ? " exp-col-sep" : "") + (isSel ? " active" : "");
          td.style.background = cellBg(val);
          td.textContent = val === null ? "—" : val.toFixed(2);
          td.addEventListener("mousemove", ev => showTip(tip, ev,
            `<strong>${esc(rowM.short_label)} × ${esc(colM.short_label)}</strong>
             <div class="meta">${esc(taxLabel(state.tax))} · N = ${entry.n ?? "—"}</div>
             <div style="margin-top:4px">
               Spearman ρ = <b>${entry.spearman != null ? (entry.spearman >= 0 ? "+" : "") + entry.spearman.toFixed(3) : "—"}</b><br>
               Pearson r = <b>${entry.pearson != null ? (entry.pearson >= 0 ? "+" : "") + entry.pearson.toFixed(3) : "—"}</b>
             </div>
             <div class="meta" style="margin-top:3px">Click to inspect scatter</div>`
          ));
          td.addEventListener("mouseleave", () => { tip.style.display = "none"; });
          td.addEventListener("click", () => {
            state.pairScatter = [rowM.id, colM.id];
            drawMatrix();
          });
        }
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }
    table.appendChild(tbody);
    wrap.appendChild(table);
    matHost.appendChild(wrap);

    const foot = document.createElement("div");
    foot.className = "exp-matrix-foot";
    foot.innerHTML = `
      <div class="exp-color-legend"><span>−0.85</span><span class="exp-grad-bar"></span><span>+0.85</span></div>
      <div class="meta">Border accent: <span class="era-pill post">Post-GenAI</span> <span class="era-pill pre">Pre-GenAI</span> <span class="era-pill robo">Robotics</span></div>
    `;
    matHost.appendChild(foot);

    // Inline pairwise scatter when a cell is clicked
    if (state.pairScatter) {
      drawPairScatter(matHost, state.pairScatter[0], state.pairScatter[1]);
    }
  }

  function drawPairScatter(host, idA, idB) {
    const mA = byId.get(idA), mB = byId.get(idB);
    if (!mA || !mB) return;
    const rows = getRows(state.tax);
    const ck = getCodeKey(state.tax);
    const mk = getMajorKey(state.tax);
    const pts = [];
    for (const r of rows) {
      const x = r.scores?.[idA], y = r.scores?.[idB];
      if (x !== null && x !== undefined && y !== null && y !== undefined) {
        pts.push({ code: r[ck], title: r.title, major: r[mk], emp: r.emp, x, y });
      }
    }
    const ols = olsStats(pts.map(p => p.x), pts.map(p => p.y));
    const entry = expData.correlations?.exposure_matrix?.[state.tax]?.[idA]?.[idB] || {};

    const box = document.createElement("div");
    box.className = "exp-pair-box";
    const topBar = document.createElement("div");
    topBar.className = "adopt-toolbar";
    topBar.style.margin = "0 0 8px";
    topBar.innerHTML = `<div><strong>${esc(mA.short_label)}</strong> vs. <strong>${esc(mB.short_label)}</strong> <span class="meta">(${esc(taxLabel(state.tax))} · N = ${pts.length} · ρ = ${entry.spearman?.toFixed(3) ?? "—"} · r = ${entry.pearson?.toFixed(3) ?? "—"})</span></div>`;
    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "seg";
    closeBtn.textContent = "Close scatter ×";
    closeBtn.addEventListener("click", () => { state.pairScatter = null; drawMatrix(); });
    topBar.appendChild(closeBtn);
    box.appendChild(topBar);

    const W = 880, H = 310, M = { top: 14, right: 24, bottom: 42, left: 60 };
    const iw = W - M.left - M.right, ih = H - M.top - M.bottom;
    const svg = d3.select(box).append("div").style("overflow-x", "auto").append("svg").attr("viewBox", `0 0 ${W} ${H}`).style("width", "100%").style("min-width", "660px").style("height", "auto");
    const g = svg.append("g").attr("transform", `translate(${M.left},${M.top})`);
    const x = d3.scaleLinear().domain(d3.extent(pts, d => d.x)).range([0, iw]).nice();
    const y = d3.scaleLinear().domain(d3.extent(pts, d => d.y)).range([ih, 0]).nice();

    g.append("g").selectAll("line").data(y.ticks(5)).join("line").attr("x1", 0).attr("x2", iw).attr("y1", d => y(d)).attr("y2", d => y(d)).attr("stroke", "var(--grid)");
    g.append("g").attr("transform", `translate(0,${ih})`).call(d3.axisBottom(x).ticks(6)).call(s => s.select(".domain").attr("stroke", "var(--line)"));
    g.append("g").call(d3.axisLeft(y).ticks(5)).call(s => s.select(".domain").attr("stroke", "var(--line)"));
    g.append("text").attr("x", iw / 2).attr("y", ih + 34).attr("text-anchor", "middle").style("font-size", "12px").text(`${mA.short_label} (${mA.scale})`);
    g.append("text").attr("transform", "rotate(-90)").attr("x", -ih / 2).attr("y", -44).attr("text-anchor", "middle").style("font-size", "12px").text(`${mB.short_label} (${mB.scale})`);

    if (ols.slope !== null) {
      const [x0, x1] = x.domain();
      g.append("line").attr("x1", x(x0)).attr("y1", y(ols.intercept + ols.slope * x0)).attr("x2", x(x1)).attr("y2", y(ols.intercept + ols.slope * x1)).attr("stroke", "var(--ink)").attr("stroke-dasharray", "5 4").attr("stroke-width", 1.5);
    }

    const colorMap = state.tax === "isco08" ? ISCO_CLASS_MAP : SOC_CLASS_MAP;
    g.append("g").selectAll("circle").data(pts).join("circle")
      .attr("cx", d => x(d.x)).attr("cy", d => y(d.y)).attr("r", 3.6)
      .attr("fill", d => colorMap[d.major]?.color || "var(--c1d)")
      .attr("fill-opacity", 0.78).attr("stroke", "var(--stroke)").attr("stroke-width", 0.6)
      .on("mousemove", (ev, d) => showTip(tip, ev,
        `<strong>${esc(d.title)}</strong> <span class="mono muted">${esc(d.code)}</span><div style="margin-top:4px">${esc(mA.short_label)}: <b>${d.x.toFixed(3)}</b><br>${esc(mB.short_label)}: <b>${d.y.toFixed(3)}</b></div>`
      ))
      .on("mouseleave", () => { tip.style.display = "none"; });

    host.appendChild(box);
  }

  // ── Card 2: Major-Group Horizontal Bars ────────────────────────────────────
  function drawMajorBars() {
    majHost.innerHTML = "";
    const isIsco = state.tax === "isco08";
    const rows = (isIsco ? (expData.isco08_major || []) : (expData.major_soc || []))
      .filter(r => isIsco ? r.isco08_1d !== "0" : r.major_soc !== "55-0000");

    const head = document.createElement("div");
    head.className = "adopt-toolbar";
    head.style.marginTop = "0";
    head.innerHTML = `
      <div>
        <h3>Exposure by major occupational group (${isIsco ? `${nIscoMaj} civilian ISCO-08 major groups` : `${nSocMaj} civilian SOC major groups`})</h3>
        <p class="caption" style="margin-bottom:0">Compare how <span class="era-pill post">Post-GenAI</span> exposure shifts the occupational gradient relative to <span class="era-pill pre">Pre-GenAI</span> automation, or inspect any individual index. ${isIsco ? "ISCO-08 major averages are weighted by US-projected BLS OEWS employment (swappable for regional ILOSTAT weights)." : "SOC major averages are employment-weighted (official US BLS OEWS May 2021, pre-GenAI baseline) across all constituent civilian 6-digit occupations."}</p>
      </div>
    `;

    const ctrl = document.createElement("div");
    ctrl.className = "controls";
    ctrl.style.margin = "0";
    const bPair = document.createElement("button");
    bPair.type = "button";
    bPair.className = "seg" + (state.majorMode === "era_pair" ? " on" : "");
    bPair.textContent = "Post vs. Pre-GenAI";
    bPair.addEventListener("click", () => { state.majorMode = "era_pair"; drawMajorBars(); });
    ctrl.appendChild(bPair);

    const sel = document.createElement("select");
    sel.className = "geo-select";
    const defOpt = document.createElement("option");
    defOpt.value = "era_pair";
    defOpt.textContent = "Or pick single measure…";
    if (state.majorMode === "era_pair") defOpt.selected = true;
    sel.appendChild(defOpt);
    for (const [ek, elbl] of [["post_genai", "Post-GenAI"], ["pre_genai", "Pre-GenAI"], ["robotics", "Robotics"]]) {
      const og = document.createElement("optgroup");
      og.label = elbl;
      for (const m of orderedMeasures.filter(x => x.era === ek)) {
        const opt = document.createElement("option");
        opt.value = m.id;
        opt.textContent = `${m.short_label} (${m.year})`;
        if (state.majorMode === m.id) opt.selected = true;
        og.appendChild(opt);
      }
      sel.appendChild(og);
    }
    sel.addEventListener("change", () => { state.majorMode = sel.value; drawMajorBars(); });
    ctrl.appendChild(sel);
    head.appendChild(ctrl);
    majHost.appendChild(head);

    const isPair = state.majorMode === "era_pair";
    const spec = isPair ? null : byId.get(state.majorMode);
    const getV = r => isPair ? (r.post_genai_pctile ?? 0) : (r.scores?.[state.majorMode] ?? null);
    const sorted = [...rows].filter(r => getV(r) !== null).sort((a, b) => getV(b) - getV(a));

    if (isPair) {
      const leg = document.createElement("div");
      leg.className = "legend";
      leg.style.marginBottom = "8px";
      leg.innerHTML = `<span><i class="sw" style="background:var(--blue-deep)"></i>Post-GenAI composite (mean percentile)</span><span><i class="sw" style="background:var(--cream)"></i>Pre-GenAI composite (mean percentile)</span>`;
      majHost.appendChild(leg);
    }

    const rowH = isPair ? 28 : 24;
    const W = 940, M = { top: 8, right: 64, bottom: 26, left: 260 };
    const H = M.top + M.bottom + sorted.length * rowH;
    const iw = W - M.left - M.right;

    const svg = d3.select(majHost).append("div").style("overflow-x", "auto").append("svg").attr("viewBox", `0 0 ${W} ${H}`).style("width", "100%").style("min-width", "700px").style("height", "auto");
    const g = svg.append("g").attr("transform", `translate(${M.left},${M.top})`);

    const ext = isPair ? [0, 100] : d3.extent(sorted, getV);
    const xMin = isPair ? 0 : Math.min(0, ext[0]);
    const xMax = isPair ? 100 : Math.max(0, ext[1]);
    const x = d3.scaleLinear().domain([xMin, xMax]).range([0, iw]).nice();

    g.append("g").selectAll("line").data(x.ticks(5)).join("line")
      .attr("x1", d => x(d)).attr("x2", d => x(d)).attr("y1", 0).attr("y2", sorted.length * rowH)
      .attr("stroke", "var(--grid)");

    sorted.forEach((r, i) => {
      const y0 = i * rowH;
      const title = (r.title || "").replace(/ Occupations$/i, "");
      const shortT = title.length > 36 ? title.slice(0, 34) + "…" : title;
      const code = isIsco ? r.isco08_1d : r.major_soc.slice(0, 2);

      g.append("text")
        .attr("x", -10).attr("y", y0 + rowH / 2 + 4)
        .attr("text-anchor", "end")
        .style("font-size", "12px").style("fill", "var(--ink)")
        .text(`${code} · ${shortT}`);

      if (isPair) {
        const vp = r.post_genai_pctile ?? 0;
        const vr = r.pre_genai_pctile ?? 0;
        g.append("rect").attr("x", x(0)).attr("y", y0 + 3).attr("width", Math.max(1, x(vp) - x(0))).attr("height", 10)
          .attr("fill", "var(--blue-deep)").attr("stroke", "var(--stroke)").attr("stroke-width", 0.6).attr("rx", 2);
        g.append("rect").attr("x", x(0)).attr("y", y0 + 14).attr("width", Math.max(1, x(vr) - x(0))).attr("height", 10)
          .attr("fill", "var(--cream)").attr("stroke", "var(--stroke)").attr("stroke-width", 0.6).attr("rx", 2);
        const shift = vp - vr;
        g.append("text").attr("x", x(Math.max(vp, vr)) + 6).attr("y", y0 + 16)
          .style("font-size", "11px").style("fill", "var(--muted)").style("font-variant-numeric", "tabular-nums")
          .text(`${vp.toFixed(0)} vs ${vr.toFixed(0)} (${shift >= 0 ? "+" : ""}${shift.toFixed(0)})`);
      } else {
        const v = getV(r);
        const xStart = Math.min(x(0), x(v));
        const bw = Math.max(1, Math.abs(x(v) - x(0)));
        const fill = spec.era === "post_genai" ? "var(--blue-deep)" : spec.era === "pre_genai" ? "var(--cream)" : "var(--pink-deep)";
        g.append("rect").attr("x", xStart).attr("y", y0 + 4).attr("width", bw).attr("height", 15)
          .attr("fill", fill).attr("stroke", "var(--stroke)").attr("stroke-width", 0.6).attr("rx", 2);
        g.append("text").attr("x", x(Math.max(0, v)) + 6).attr("y", y0 + 15.5)
          .style("font-size", "11px").style("fill", "var(--muted)").style("font-variant-numeric", "tabular-nums")
          .text(v.toFixed(2));
      }
    });

    g.append("g").attr("transform", `translate(0,${sorted.length * rowH})`)
      .call(d3.axisBottom(x).ticks(5))
      .call(s => s.select(".domain").attr("stroke", "var(--line)"))
      .call(s => s.selectAll("text").style("font-size", "11px").style("fill", "var(--muted)"));
  }

  // ── Card 3: Most Exposed & Most Disagreed Occupations Table ────────────────
  function drawTable() {
    tblHost.innerHTML = "";
    const rows = getRows(state.tax);
    const ck = getCodeKey(state.tax);
    const sdMap = getPostSdMap(state.tax);

    const h3 = document.createElement("h3");
    h3.textContent = `Most exposed & most disagreed occupations (${taxLabel(state.tax)})`;
    tblHost.appendChild(h3);

    const cap = document.createElement("p");
    cap.className = "caption";
    cap.textContent = "Rank occupations by Post-GenAI composite, Pre-GenAI composite, biggest shift from Pre- to Post-GenAI, cross-measure disagreement (SD of percentile ranks across the 10 Post-GenAI indices), or any individual measure.";
    tblHost.appendChild(cap);

    const bar = document.createElement("div");
    bar.className = "adopt-toolbar";
    const search = document.createElement("input");
    search.type = "search";
    search.className = "adopt-search";
    search.placeholder = "Filter by code or occupation title…";
    search.value = state.tableQuery;
    bar.appendChild(search);

    const right = document.createElement("div");
    right.className = "controls";
    right.style.margin = "0";
    for (const [k, text] of [
      ["post_genai", "Post-GenAI"],
      ["pre_genai", "Pre-GenAI"],
      ["shift", "Post − Pre shift"],
      ["disagree", "Most disagreed (SD)"],
    ]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.tableSort === k ? " on" : "");
      b.textContent = text;
      b.addEventListener("click", () => { state.tableSort = k; drawTable(); });
      right.appendChild(b);
    }

    const sel = document.createElement("select");
    sel.className = "geo-select";
    for (const m of orderedMeasures) {
      const opt = document.createElement("option");
      opt.value = m.id;
      opt.textContent = `Score: ${m.short_label}`;
      if (state.tableMeasure === m.id) opt.selected = true;
      sel.appendChild(opt);
    }
    sel.addEventListener("change", () => {
      state.tableMeasure = sel.value;
      state.tableSort = "measure";
      drawTable();
    });
    right.appendChild(sel);
    bar.appendChild(right);
    tblHost.appendChild(bar);

    const spec = byId.get(state.tableMeasure) || orderedMeasures[0];
    const wrap = document.createElement("div");
    wrap.className = "tablewrap";
    wrap.innerHTML = `<table>
      <thead>
        <tr>
          <th>Code</th>
          <th>Occupation</th>
          <th style="text-align:right">Post-GenAI pctile</th>
          <th style="text-align:right">Pre-GenAI pctile</th>
          <th style="text-align:right">Post − Pre</th>
          <th style="text-align:right">Disagreement SD</th>
          <th style="text-align:right">${esc(spec.short_label)}</th>
        </tr>
      </thead>
      <tbody></tbody>
    </table>`;
    tblHost.appendChild(wrap);

    const tbody = wrap.querySelector("tbody");
    const foot = document.createElement("div");
    foot.className = "adopt-toolbar";
    foot.style.marginTop = "10px";
    const countEl = document.createElement("span");
    countEl.className = "count";
    countEl.style.margin = "0";
    const moreBtn = document.createElement("button");
    moreBtn.type = "button";
    moreBtn.className = "seg";
    moreBtn.addEventListener("click", () => { state.tableShowAll = !state.tableShowAll; renderRows(); });
    foot.appendChild(countEl);
    foot.appendChild(moreBtn);
    tblHost.appendChild(foot);

    function renderRows() {
      const q = state.tableQuery.trim().toLowerCase();
      let list = rows.filter(r => !q || r[ck].toLowerCase().includes(q) || (r.title || "").toLowerCase().includes(q));
      list.sort((a, b) => {
        if (state.tableSort === "pre_genai") return (b.pre_genai_pctile ?? -1) - (a.pre_genai_pctile ?? -1);
        if (state.tableSort === "shift") {
          // a row that lacks either composite has no shift: it goes last, as a missing value does under the other sorts
          const shift = (r) => (r.post_genai_pctile != null && r.pre_genai_pctile != null ? r.post_genai_pctile - r.pre_genai_pctile : -Infinity);
          return shift(b) - shift(a);
        }
        if (state.tableSort === "disagree") return (sdMap.get(b[ck]) ?? -1) - (sdMap.get(a[ck]) ?? -1);
        if (state.tableSort === "measure") return (b.scores?.[spec.id] ?? -1e9) - (a.scores?.[spec.id] ?? -1e9);
        return (b.post_genai_pctile ?? -1) - (a.post_genai_pctile ?? -1);
      });

      const shown = state.tableShowAll ? list : list.slice(0, 20);
      const mini = (v, color) => v == null ? `<td class="n muted">—</td>`
        : `<td class="n"><span class="minibar-cell"><span>${v.toFixed(1)}</span><span class="minibar"><span style="width:${Math.max(0, Math.min(100, v)).toFixed(1)}%;background:${color}"></span></span></span></td>`;

      tbody.innerHTML = shown.map(r => {
        const vp = r.post_genai_pctile, vr = r.pre_genai_pctile;
        const sh = (vp != null && vr != null) ? vp - vr : null;
        const sd = sdMap.get(r[ck]);
        const sv = r.scores?.[spec.id];
        return `<tr>
          <td><code>${esc(r[ck])}</code></td>
          <td>${esc(r.title)}</td>
          ${mini(vp, "var(--blue-deep)")}
          ${mini(vr, "var(--c2d)")}
          <td class="n">${sh == null ? "—" : `${sh >= 0 ? "+" : ""}${sh.toFixed(1)}`}</td>
          <td class="n">${sd == null ? "—" : sd.toFixed(1)}</td>
          <td class="n">${sv == null ? "—" : sv.toFixed(3)}</td>
        </tr>`;
      }).join("");

      countEl.textContent = `Showing ${shown.length} of ${list.length} occupations.`;
      if (list.length > 20) {
        moreBtn.style.display = "inline-block";
        moreBtn.textContent = state.tableShowAll ? "Show top 20" : `Show all ${list.length}`;
      } else {
        moreBtn.style.display = "none";
      }
    }

    search.addEventListener("input", () => { state.tableQuery = search.value; renderRows(); });
    renderRows();
  }

  // ── Card 4: Exposure on the Occupation Similarity Network (Jobspace) ───────
  function drawNetwork() {
    netHost.innerHTML = "";
    const isIsco = state.tax === "isco08";
    const net = isIsco
      ? iscoNetData
      : (state.tax === "soc2018" ? netData?.detailed : netData?.broad);

    if (!net || !net.nodes?.length) {
      netHost.innerHTML = `<p class="muted">Network layout not available for ${esc(taxLabel(state.tax))}.</p>`;
      return;
    }

    // Index exposure rows by code
    const ck = getCodeKey(state.tax);
    const expByCode = new Map(getRows(state.tax).map(r => [r[ck], r]));

    const h3 = document.createElement("h3");
    h3.textContent = isIsco
      ? "Exposure on the native ESCO → ISCO-08 occupation similarity network"
      : `Exposure on the O*NET occupation similarity network (${state.tax === "soc2018" ? "Detailed 6-digit SOC" : "Broad SOC"})`;
    netHost.appendChild(h3);

    const cap = document.createElement("p");
    cap.className = "caption";
    cap.textContent = isIsco
      ? "Native international jobspace built from ESCO v1.1.1 (3,007 occupations, 123,788 skill links) projected to 423 civilian 4-digit ISCO-08 unit groups via TF-IDF cosine similarity and Maximum Spanning Tree (Mealy, del Rio-Chanona & Farmer 2018)."
      : "O*NET occupational similarity backbone (Mealy, del Rio-Chanona & Farmer 2018), colored by exposure measures. Compare how Post-GenAI exposure concentrates in the knowledge-work cluster while Pre-GenAI and Robotics shift to physical and routine clusters.";
    netHost.appendChild(cap);

    // Metric switcher
    const mBar = document.createElement("div");
    mBar.className = "controls";
    mBar.style.margin = "0 0 10px";
    for (const [k, text] of [
      ["post_genai_pctile", "Post-GenAI Composite"],
      ["pre_genai_pctile", "Pre-GenAI Composite"],
      ["shift", "Post − Pre Shift"],
      ["class", "Occupation class"],
    ]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.netMetric === k ? " on" : "");
      b.textContent = text;
      b.addEventListener("click", () => { state.netMetric = k; drawNetwork(); });
      mBar.appendChild(b);
    }

    const sel = document.createElement("select");
    sel.className = "geo-select";
    const opt0 = document.createElement("option");
    opt0.value = "";
    opt0.textContent = "Individual measure…";
    sel.appendChild(opt0);
    for (const [ek, elbl] of [["post_genai", "Post-GenAI"], ["pre_genai", "Pre-GenAI"], ["robotics", "Robotics"]]) {
      const og = document.createElement("optgroup");
      og.label = elbl;
      for (const m of orderedMeasures.filter(x => x.era === ek)) {
        const opt = document.createElement("option");
        opt.value = m.id;
        opt.textContent = `${m.short_label} (${m.year})`;
        if (state.netMetric === m.id) opt.selected = true;
        og.appendChild(opt);
      }
      sel.appendChild(og);
    }
    sel.addEventListener("change", () => {
      if (sel.value) { state.netMetric = sel.value; drawNetwork(); }
    });
    mBar.appendChild(sel);
    netHost.appendChild(mBar);

    const getVal = node => {
      const r = expByCode.get(node.id);
      if (!r) return null;
      if (state.netMetric === "post_genai_pctile") return r.post_genai_pctile ?? null;
      if (state.netMetric === "pre_genai_pctile") return r.pre_genai_pctile ?? null;
      if (state.netMetric === "shift") {
        return (r.post_genai_pctile != null && r.pre_genai_pctile != null) ? (r.post_genai_pctile - r.pre_genai_pctile) : null;
      }
      return r.scores?.[state.netMetric] ?? null;
    };

    // Legend & color function
    const leg = document.createElement("div");
    leg.className = "legend";
    leg.style.marginBottom = "8px";
    let fillFn;

    if (state.netMetric === "class") {
      const cmap = isIsco ? ISCO_CLASS_MAP : SOC_CLASS_MAP;
      const seen = new Set();
      const items = [];
      for (const v of Object.values(cmap)) {
        if (!seen.has(v.name)) { seen.add(v.name); items.push(v); }
      }
      leg.innerHTML = items.map(c => `<span><i class="sw" style="border-radius:50%;background:${c.color}"></i>${esc(c.name)}</span>`).join("");
      fillFn = n => cmap[n.m]?.color || "var(--grey)";
    } else if (state.netMetric === "shift") {
      leg.innerHTML = `<span><i class="sw" style="background:var(--pink-deep)"></i>Higher Pre-GenAI (−50)</span><span><i class="sw" style="background:#ffffff"></i>Similar (0)</span><span><i class="sw" style="background:var(--blue-deep)"></i>Higher Post-GenAI (+50)</span>`;
      fillFn = n => {
        const v = getVal(n);
        if (v === null) return "var(--surface-2)";
        return cellBg(Math.max(-0.85, Math.min(0.85, v / 65)));
      };
    } else {
      const vals = net.nodes.map(getVal).filter(v => v !== null).sort((a, b) => a - b);
      const q = p => vals.length ? vals[Math.min(vals.length - 1, Math.floor(p * vals.length))] : 0;
      const cuts = [q(0.2), q(0.4), q(0.6), q(0.8)];
      const spec = byId.get(state.netMetric);
      const isPre = state.netMetric === "pre_genai_pctile" || spec?.era === "pre_genai";
      const pal = isPre
        ? ["#faf6ee", "var(--cream)", "var(--c7)", "var(--c2d)", "#9a6c1f"]
        : spec?.era === "robotics"
          ? ["#fdf2f5", "var(--pink)", "var(--pink-deep)", "var(--c5d)", "#a8385c"]
          : ["#eef6ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"];
      leg.innerHTML = pal.map((c, idx) => `<span><i class="sw" style="background:${c}"></i>Q${idx + 1}${idx === 0 ? " (low)" : idx === 4 ? " (high)" : ""}</span>`).join("");
      fillFn = n => {
        const v = getVal(n);
        if (v === null) return "var(--surface-2)";
        if (v <= cuts[0]) return pal[0];
        if (v <= cuts[1]) return pal[1];
        if (v <= cuts[2]) return pal[2];
        if (v <= cuts[3]) return pal[3];
        return pal[4];
      };
    }
    netHost.appendChild(leg);

    // Draw SVG network
    const W = 960, H = 560, PAD = 34;
    const x = d3.scaleLinear().domain([0, 1]).range([PAD, W - PAD]);
    const y = d3.scaleLinear().domain([0, 1]).range([PAD, H - PAD]);
    const nodeById = new Map(net.nodes.map(n => [n.id, n]));

    const svg = d3.select(netHost).append("div").style("overflow-x", "auto").append("svg")
      .attr("viewBox", `0 0 ${W} ${H}`)
      .style("width", "100%").style("min-width", "720px").style("height", "auto")
      .style("background", "var(--surface-2)")
      .style("border", "1px solid var(--line-soft)")
      .style("border-radius", "10px");

    // Edges
    svg.append("g")
      .selectAll("line")
      .data(net.edges)
      .join("line")
      .attr("x1", e => x(nodeById.get(e[0])?.x ?? 0.5))
      .attr("y1", e => y(nodeById.get(e[0])?.y ?? 0.5))
      .attr("x2", e => x(nodeById.get(e[1])?.x ?? 0.5))
      .attr("y2", e => y(nodeById.get(e[1])?.y ?? 0.5))
      .attr("stroke", "#d0d4da")
      .attr("stroke-width", 0.75)
      .attr("stroke-opacity", 0.65);

    const empMax = d3.max(net.nodes, n => n.emp || n.n_esco || 1) || 1;
    const rScale = d3.scaleSqrt().domain([0, empMax]).range([3.2, isIsco ? 7.5 : 10]);

    svg.append("g")
      .selectAll("circle")
      .data(net.nodes)
      .join("circle")
      .attr("cx", d => x(d.x))
      .attr("cy", d => y(d.y))
      .attr("r", d => rScale(d.emp || d.n_esco || 1))
      .attr("fill", d => fillFn(d))
      .attr("stroke", "var(--stroke)")
      .attr("stroke-width", 0.7)
      .style("cursor", "pointer")
      .on("mousemove", (ev, d) => {
        const r = expByCode.get(d.id);
        const vp = r?.post_genai_pctile, vr = r?.pre_genai_pctile;
        const curV = state.netMetric !== "class" ? getVal(d) : null;
        showTip(tip, ev,
          `<strong>${esc(d.t)}</strong> <span class="mono muted">${esc(d.id)}</span>
           <div class="meta">${esc(d.c)}${d.emp ? ` · US emp: ${d.emp.toLocaleString()}` : d.n_esco ? ` · ${d.n_esco} ESCO occs` : ""}</div>
           <div style="margin-top:5px">
             Post-GenAI pctile: <b>${vp != null ? vp.toFixed(1) : "—"}</b><br>
             Pre-GenAI pctile: <b>${vr != null ? vr.toFixed(1) : "—"}</b>
             ${curV != null && !["post_genai_pctile", "pre_genai_pctile"].includes(state.netMetric) ? `<br>Selected (${esc(state.netMetric)}): <b>${curV.toFixed(3)}</b>` : ""}
           </div>`
        );
      })
      .on("mouseleave", () => { tip.style.display = "none"; });

    // Always draw broad occupation-group labels so clusters are immediately readable
    const labelG = svg.append("g").style("pointer-events", "none");
    if (!isIsco) {
      for (const lbl of SOC_PERIMETER_LABELS) {
        labelG.append("text")
          .attr("x", x(lbl.x))
          .attr("y", y(lbl.y))
          .attr("text-anchor", lbl.anchor)
          .style("font-size", "11.5px")
          .style("font-weight", "600")
          .style("fill", "var(--ink)")
          .style("paint-order", "stroke")
          .style("stroke", "var(--paper)")
          .style("stroke-width", "3.5px")
          .text(lbl.text);
      }
    } else {
      // Compute centroids of the 9 civilian ISCO-08 major groups
      const byM = new Map();
      for (const n of net.nodes) {
        if (!byM.has(n.m)) byM.set(n.m, []);
        byM.get(n.m).push(n);
      }
      for (const [mKey, grp] of byM.entries()) {
        const meta = ISCO_CLASS_MAP[mKey];
        if (!meta || !grp.length) continue;
        const cx = grp.reduce((s, n) => s + n.x, 0) / grp.length;
        const cy = grp.reduce((s, n) => s + n.y, 0) / grp.length;
        // Gently nudge label outward from center (0.5, 0.5) for legibility
        const vx = cx - 0.5, vy = cy - 0.5;
        const len = Math.hypot(vx, vy) || 1;
        const lx = Math.max(0.08, Math.min(0.92, cx + (vx / len) * 0.04));
        const ly = Math.max(0.05, Math.min(0.95, cy + (vy / len) * 0.04));
        labelG.append("text")
          .attr("x", x(lx))
          .attr("y", y(ly))
          .attr("text-anchor", "middle")
          .style("font-size", "11.5px")
          .style("font-weight", "600")
          .style("fill", "var(--ink)")
          .style("paint-order", "stroke")
          .style("stroke", "var(--paper)")
          .style("stroke-width", "3.5px")
          .text(`${mKey} · ${meta.name}`);
      }
    }

    const foot = document.createElement("p");
    foot.className = "count";
    foot.textContent = `${net.nodes.length} occupations · ${net.edges.length} similarity backbone edges${isIsco ? " (ESCO v1.1.1 skill-overlap MST; node size = ESCO occupations per ISCO-08 unit group)" : " (O*NET jobspace; node area scales with US employment)"}.`;
    netHost.appendChild(foot);
  }

  function drawAll() {
    drawTopSwitcher();
    drawMatrix();
    drawMajorBars();
    drawTable();
    drawNetwork();
  }

  drawAll();
}
