/* Exposure vs. Observed Usage comparison module.
   Renders:
     1. Correlation matrix (Usage metrics across top × Exposure measures ordered Post-GenAI → Pre-GenAI)
     2. Interactive scatter explorer with OLS fit, Spearman ρ, Pearson r, exact p-value, and outlier labels.
*/

// ── Exact pure-JS statistics (Pearson, tie-aware Spearman, OLS, exact Student-t p-value) ──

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

function pctRanks(arr) {
  const n = arr.length;
  if (n <= 1) return arr.map(() => 50);
  return avgRanks(arr).map(r => (100 * (r - 1)) / (n - 1));
}

function pearsonAndOls(xs, ys) {
  const n = xs.length;
  if (n < 3) return { r: null, p: null, slope: null, intercept: null, r2: null, n };
  let sx = 0, sy = 0;
  for (let i = 0; i < n; i++) { sx += xs[i]; sy += ys[i]; }
  const mx = sx / n, my = sy / n;
  let sxx = 0, syy = 0, sxy = 0;
  for (let i = 0; i < n; i++) {
    const dx = xs[i] - mx, dy = ys[i] - my;
    sxx += dx * dx; syy += dy * dy; sxy += dx * dy;
  }
  if (sxx <= 0 || syy <= 0) return { r: null, p: null, slope: null, intercept: null, r2: null, n };
  const r = Math.max(-1, Math.min(1, sxy / Math.sqrt(sxx * syy)));
  const slope = sxy / sxx;
  const intercept = my - slope * mx;
  const p = corrPValue(r, n);
  return { r, p, slope, intercept, r2: r * r, n };
}

function spearmanStats(xs, ys) {
  const n = xs.length;
  if (n < 3) return { r: null, p: null, n };
  const rx = avgRanks(xs);
  const ry = avgRanks(ys);
  const res = pearsonAndOls(rx, ry);
  return { r: res.r, p: res.p, n };
}

// Lanczos log-gamma + Lentz continued fraction for regularized incomplete beta (exact Student-t p-value)
function logGamma(z) {
  const g = 7;
  const c = [
    0.99999999999980993, 676.5203681218851, -1259.1392167224028,
    771.32342877765313, -176.61502916214059, 12.507343278686905,
    -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7,
  ];
  if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - logGamma(1 - z);
  z -= 1;
  let x = c[0];
  for (let i = 1; i < g + 2; i++) x += c[i] / (z + i);
  const t = z + g + 0.5;
  return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x);
}

function betacf(a, b, x) {
  const MAXIT = 200, EPS = 3e-12, FPMIN = 1e-30;
  let qab = a + b, qap = a + 1, qam = a - 1;
  let c = 1, d = 1 - (qab * x) / qap;
  if (Math.abs(d) < FPMIN) d = FPMIN;
  d = 1 / d;
  let h = d;
  for (let m = 1; m <= MAXIT; m++) {
    const m2 = 2 * m;
    let aa = (m * (b - m) * x) / ((qam + m2) * (a + m2));
    d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN;
    c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
    d = 1 / d; h *= d * c;
    aa = (-(a + m) * (qab + m) * x) / ((a + m2) * (qap + m2));
    d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN;
    c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
    d = 1 / d;
    const del = d * c;
    h *= del;
    if (Math.abs(del - 1) < EPS) break;
  }
  return h;
}

function betaInc(a, b, x) {
  if (x <= 0) return 0;
  if (x >= 1) return 1;
  const bt = Math.exp(logGamma(a + b) - logGamma(a) - logGamma(b) + a * Math.log(x) + b * Math.log(1 - x));
  if (x < (a + 1) / (a + b + 2)) return (bt * betacf(a, b, x)) / a;
  return 1 - (bt * betacf(b, a, 1 - x)) / b;
}

function corrPValue(r, n) {
  if (r === null || n < 3) return null;
  const absR = Math.abs(r);
  if (absR >= 1 - 1e-12) return 0;
  const df = n - 2;
  const t2 = (absR * absR * df) / (1 - absR * absR);
  const x = df / (df + t2);
  return Math.min(1, Math.max(0, betaInc(df / 2, 0.5, x)));
}

function fmtP(p) {
  if (p === null || Number.isNaN(p)) return "—";
  if (p < 0.0001) return "p < 0.0001";
  if (p < 0.001) return "p < 0.001";
  if (p < 0.01) return `p = ${p.toFixed(4)}`;
  return `p = ${p.toFixed(3)}`;
}

function stars(p) {
  if (p === null || Number.isNaN(p)) return "";
  if (p < 0.001) return "***";
  if (p < 0.01) return "**";
  if (p < 0.05) return "*";
  return "";
}

// Shared broad SOC category palette (matches #occ-network in adoption.js)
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

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, m => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
}

// Diverging pastel cell background using Observatory palette:
// Positive -> --blue (#c1e2ff) / --blue-deep (#9ccaf0); Negative -> --pink (#f6e1e9) / --pink-deep (#edbdc9)
function cellBg(r) {
  if (r === null || Number.isNaN(r)) return "var(--surface-2)";
  const a = Math.min(1, Math.abs(r) / 0.72);
  if (a < 0.06) return "#ffffff";
  if (r > 0) {
    // Interpolate #ffffff -> #9ccaf0
    const R = Math.round(255 + (156 - 255) * a);
    const G = Math.round(255 + (202 - 255) * a);
    const B = Math.round(255 + (240 - 255) * a);
    return `rgb(${R},${G},${B})`;
  } else {
    // Interpolate #ffffff -> #edbdc9
    const R = Math.round(255 + (237 - 255) * a);
    const G = Math.round(255 + (189 - 255) * a);
    const B = Math.round(255 + (201 - 255) * a);
    return `rgb(${R},${G},${B})`;
  }
}

// ── Usage metric definitions (each at its native/most detailed granularity) ──

function buildUsageCatalog(adoptionData, netData) {
  const broadOcc = adoptionData?.occupations || [];
  const netBroad = netData?.broad?.nodes || [];
  const netDet = netData?.detailed?.nodes || [];

  const mapFrom = (rows, codeKey, valKey) => {
    const out = new Map();
    for (const r of rows) {
      const c = r[codeKey];
      const v = r[valKey];
      if (c && v !== null && v !== undefined && Number.isFinite(+v)) {
        out.set(c, +v);
      }
    }
    return out;
  };

  const oaiDetUs = new Map();
  for (const [code, obj] of Object.entries(adoptionData?.oai_detailed || {})) {
    if (obj && Number.isFinite(+obj.us)) oaiDetUs.set(code, +obj.us);
  }

  const compMap = mapFrom(broadOcc, "broad_soc", "mean_pctile");
  const anthShareMap = mapFrom(netDet, "id", "anth");
  const anthAutoMap = mapFrom(netDet, "id", "anth_auto");
  const anthAugMap = mapFrom(netDet, "id", "anth_aug");
  const anthAutonMap = mapFrom(netDet, "id", "anth_auton");
  const atlasUsMap = mapFrom(broadOcc, "broad_soc", "atlas_us");
  const atlasSatMap = mapFrom(netBroad, "id", "atlas_sat");
  const anthGrp = `Anthropic (Global · ${anthShareMap.size} 6-digit SOCs)`;

  return [
    {
      id: "composite_us",
      group: "Composite",
      label: "Composite Usage (All 3)",
      shortLabel: "Composite",
      subLabel: `All 3 · ${compMap.size} Broad`,
      granularity: "broad",
      granularityLabel: "Broad SOC (XX-XXX0, US)",
      unit: "mean pctile (0–100)",
      fmt: v => v.toFixed(1),
      values: compMap,
    },
    {
      id: "anth_share",
      group: anthGrp,
      label: "Anthropic · Usage Share (Global)",
      shortLabel: "Share %",
      subLabel: `Global · ${anthShareMap.size} SOCs`,
      granularity: "detailed",
      granularityLabel: "Detailed 6-digit SOC (Global network subset)",
      unit: "% of Claude work",
      fmt: v => `${v.toFixed(2)}%`,
      values: anthShareMap,
    },
    {
      id: "anth_auto",
      group: anthGrp,
      label: "Anthropic · Automation % (Global)",
      shortLabel: "Autom. %",
      subLabel: `Global · ${anthAutoMap.size} SOCs`,
      granularity: "detailed",
      granularityLabel: "Detailed 6-digit SOC (Global network subset)",
      unit: "% automation",
      fmt: v => `${v.toFixed(1)}%`,
      values: anthAutoMap,
    },
    {
      id: "anth_aug",
      group: anthGrp,
      label: "Anthropic · Augmentation % (Global)",
      shortLabel: "Augment. %",
      subLabel: `Global · ${anthAugMap.size} SOCs`,
      granularity: "detailed",
      granularityLabel: "Detailed 6-digit SOC (Global network subset)",
      unit: "% augmentation",
      fmt: v => `${v.toFixed(1)}%`,
      values: anthAugMap,
    },
    {
      id: "anth_auton",
      group: anthGrp,
      label: "Anthropic · Autonomy (1–5, Global)",
      shortLabel: "Autonomy",
      subLabel: `Global · ${anthAutonMap.size} SOCs`,
      granularity: "detailed",
      granularityLabel: "Detailed 6-digit SOC (Global network subset)",
      unit: "1–5 autonomy",
      fmt: v => v.toFixed(2),
      values: anthAutonMap,
    },
    {
      id: "oai_us_det",
      group: "OpenAI (6-digit SOC)",
      label: "OpenAI Signals (US Share)",
      shortLabel: "OpenAI US",
      subLabel: `${oaiDetUs.size} 6-digit SOC`,
      granularity: "detailed",
      granularityLabel: "Detailed 6-digit SOC (emp-weighted IWA crosswalk, US)",
      unit: "% of work msgs",
      fmt: v => `${v.toFixed(2)}%`,
      values: oaiDetUs,
    },
    {
      id: "atlas_us",
      group: "Google ATLAS (Broad SOC)",
      label: "Google ATLAS (US Share)",
      shortLabel: "ATLAS US",
      subLabel: `${atlasUsMap.size} Broad`,
      granularity: "broad",
      granularityLabel: "Broad SOC (XX-XXX0, US)",
      unit: "% of Gemini work",
      fmt: v => `${v.toFixed(2)}%`,
      values: atlasUsMap,
    },
    {
      id: "atlas_sat",
      group: "Google ATLAS (Broad SOC)",
      label: "Google ATLAS · Task Saturation",
      shortLabel: "Task Sat.",
      subLabel: `${atlasSatMap.size} Broad`,
      granularity: "broad",
      granularityLabel: "Broad SOC (XX-XXX0, Global)",
      unit: "% tasks w/ AI use",
      fmt: v => `${v.toFixed(1)}%`,
      values: atlasSatMap,
    },
  ];
}

// ── Exposure catalog (ordered Post-GenAI first, then Pre-GenAI) ──────────────

function buildExposureCatalog(expData) {
  // Exclude hybrid usage-blended indices (anthropic_observed) from pure exposure rows
  const measures = (expData?.meta?.measures || []).filter(m => m.category !== "observed");
  const post = measures.filter(m => m.era === "post_genai");
  const pre = measures.filter(m => m.era === "pre_genai");
  const robo = measures.filter(m => m.era === "robotics");

  const makeEntry = (m, isComposite = false) => ({
    id: m.id,
    label: m.label,
    shortLabel: m.short_label,
    era: m.era,
    year: m.year,
    scale: m.scale,
    paper: m.paper,
    description: m.description,
    isComposite,
  });

  return [
    makeEntry({
      id: "post_genai_pctile",
      label: "Post-GenAI Composite (Mean Percentile)",
      short_label: "Post-GenAI Composite",
      era: "post_genai",
      year: 2026,
      scale: "0–100 pctile",
      paper: `Mean of ${post.length} Post-GenAI indices`,
      description: `Equal-weighted mean of midrank percentiles across all ${post.length} theoretical Post-GenAI exposure measures (excluding robotics).`,
    }, true),
    ...post.map(m => makeEntry(m)),
    makeEntry({
      id: "pre_genai_pctile",
      label: "Pre-GenAI Composite (Mean Percentile)",
      short_label: "Pre-GenAI Composite",
      era: "pre_genai",
      year: 2022,
      scale: "0–100 pctile",
      paper: `Mean of ${pre.length} Pre-GenAI indices`,
      description: `Equal-weighted mean of midrank percentiles across all ${pre.length} Pre-GenAI automation, ML & patent measures (excluding robotics).`,
    }, true),
    ...pre.map(m => makeEntry(m)),
    ...robo.map(m => makeEntry(m)),
  ];
}

function getExposureValue(row, expId) {
  if (expId === "post_genai_pctile" || expId === "pre_genai_pctile" || expId === "all_exposure_pctile") {
    return row[expId] ?? null;
  }
  return row.scores ? (row.scores[expId] ?? null) : null;
}

// ── Shared Tooltip ───────────────────────────────────────────────────────────

function ensureTooltip() {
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

// ── Main Entry Point ─────────────────────────────────────────────────────────

export function renderExposureVsUsage(expData, adoptionData, netData) {
  const matrixHost = document.getElementById("exp-usage-matrix");
  const scatterHost = document.getElementById("exp-usage-scatter");
  if (!matrixHost || !scatterHost || !expData) return;

  const tip = ensureTooltip();
  const usageList = buildUsageCatalog(adoptionData, netData);
  const expList = buildExposureCatalog(expData);

  // Index exposure tables by code for fast joins
  const broadRows = expData.broad_soc || [];
  const detRows = expData.detailed_soc || [];
  const majorTitles = new Map((expData.major_soc || []).map(r => [r.major_soc, r.title]));

  // Pair builder for any (expId, usageObj)
  function getPairedPoints(expId, usageObj) {
    const rows = usageObj.granularity === "detailed" ? detRows : broadRows;
    const codeKey = usageObj.granularity === "detailed" ? "soc2018" : "broad_soc";
    const pts = [];
    for (const r of rows) {
      const code = r[codeKey];
      const uVal = usageObj.values.get(code);
      const eVal = getExposureValue(r, expId);
      if (uVal !== undefined && uVal !== null && eVal !== null && Number.isFinite(eVal)) {
        pts.push({
          code,
          title: r.title || code,
          major: r.major_soc,
          majorTitle: (majorTitles.get(r.major_soc) || r.major_soc || "").replace(/ Occupations$/i, ""),
          emp: r.emp || null,
          x: eVal,
          y: uVal,
        });
      }
    }
    return pts;
  }

  // Precompute full matrix stats (both Spearman & Pearson)
  const matrixStats = new Map();
  for (const exp of expList) {
    for (const u of usageList) {
      const pts = getPairedPoints(exp.id, u);
      const xs = pts.map(p => p.x);
      const ys = pts.map(p => p.y);
      const sp = spearmanStats(xs, ys);
      const pe = pearsonAndOls(xs, ys);
      matrixStats.set(`${exp.id}|${u.id}`, { sp, pe, n: pts.length });
    }
  }

  const state = {
    corrType: "spearman", // "spearman" | "pearson"
    selectedExp: "eloundou_human",
    selectedUsage: "composite_us",
    scaleMode: "raw", // "raw" | "pctile"
  };

  // ── 1. Matrix Renderer ─────────────────────────────────────────────────────
  function drawMatrix() {
    matrixHost.innerHTML = "";

    const head = document.createElement("div");
    head.className = "adopt-toolbar";
    head.style.marginTop = "0";
    head.innerHTML = `
      <div>
        <h3>Exposure vs. observed AI usage (correlation matrix)</h3>
        <p class="caption" style="margin-bottom:0">
          Each cell shows the correlation between an occupational <strong>exposure index</strong> (rows, grouped into <span class="era-pill post">Post-GenAI</span> on top and <span class="era-pill pre">Pre-GenAI</span> below) and real-world <strong>platform usage</strong> (columns, evaluated at each platform's most detailed SOC granularity). Click any cell to inspect the occupation-level scatter plot below.
        </p>
      </div>
    `;

    const ctrl = document.createElement("div");
    ctrl.className = "controls";
    ctrl.style.margin = "0";
    for (const [k, lbl] of [["spearman", "Spearman ρ"], ["pearson", "Pearson r"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.corrType === k ? " on" : "");
      b.textContent = lbl;
      b.addEventListener("click", () => { state.corrType = k; drawMatrix(); });
      ctrl.appendChild(b);
    }
    head.appendChild(ctrl);
    matrixHost.appendChild(head);

    // Group column headers
    const groups = [];
    for (const u of usageList) {
      if (!groups.length || groups[groups.length - 1].name !== u.group) {
        groups.push({ name: u.group, span: 1 });
      } else {
        groups[groups.length - 1].span++;
      }
    }

    const wrap = document.createElement("div");
    wrap.className = "tablewrap";
    const table = document.createElement("table");
    table.className = "corr-table exp-matrix";

    // Build thead
    const thead = document.createElement("thead");
    const trGrp = document.createElement("tr");
    trGrp.className = "exp-grp-row";
    trGrp.innerHTML = `<th></th>` + groups.map(g => `<th colspan="${g.span}">${esc(g.name)}</th>`).join("");
    thead.appendChild(trGrp);

    const trCol = document.createElement("tr");
    trCol.innerHTML = `<th>Exposure measure</th>` + usageList.map(u =>
      `<th><div>${esc(u.shortLabel)}</div><div class="exp-sub">${esc(u.subLabel)}</div></th>`
    ).join("");
    thead.appendChild(trCol);
    table.appendChild(thead);

    const tbody = document.createElement("tbody");
    let lastEra = null;

    for (const exp of expList) {
      if (exp.era !== lastEra) {
        lastEra = exp.era;
        const divTr = document.createElement("tr");
        divTr.className = `exp-era-banner ${exp.era}`;
        const pillCls = exp.era === "post_genai" ? "post" : exp.era === "pre_genai" ? "pre" : "robo";
        const bannerTitle = exp.era === "post_genai"
          ? "Post-GenAI Exposure Measures (2023–2026)"
          : exp.era === "pre_genai"
            ? "Pre-GenAI Automation, ML & Patent Measures (2017–2023)"
            : "Robotics Exposure Measures (Physical Tasks — Separate from Digital AI)";
        divTr.innerHTML = `<td colspan="${usageList.length + 1}">
          <span class="era-pill ${pillCls}">${bannerTitle}</span>
        </td>`;
        tbody.appendChild(divTr);
      }

      const tr = document.createElement("tr");
      tr.className = `exp-row ${exp.era}${exp.isComposite ? " is-composite" : ""}`;

      const thTd = document.createElement("td");
      thTd.className = "exp-row-label";
      thTd.innerHTML = `<span class="exp-name">${esc(exp.shortLabel)}</span><span class="exp-yr">${exp.isComposite ? "composite" : exp.year}</span>`;
      thTd.addEventListener("mousemove", ev => showTip(tip, ev,
        `<strong>${esc(exp.label)}</strong><div class="meta">${esc(exp.paper)} · ${esc(exp.scale)}</div><div style="margin-top:4px">${esc(exp.description)}</div>`
      ));
      thTd.addEventListener("mouseleave", () => { tip.style.display = "none"; });
      tr.appendChild(thTd);

      for (const u of usageList) {
        const st = matrixStats.get(`${exp.id}|${u.id}`);
        const obj = state.corrType === "spearman" ? st.sp : st.pe;
        const val = obj.r;
        const p = obj.p;
        const td = document.createElement("td");
        td.className = "exp-cell" + (state.selectedExp === exp.id && state.selectedUsage === u.id ? " active" : "");
        td.style.background = cellBg(val);
        td.innerHTML = val === null
          ? "—"
          : `<span class="exp-val">${val >= 0 ? "+" : ""}${val.toFixed(2)}</span><span class="exp-stars">${stars(p)}</span>`;

        td.addEventListener("mousemove", ev => showTip(tip, ev,
          `<strong>${esc(exp.shortLabel)} × ${esc(u.label)}</strong>
           <div class="meta">${esc(u.granularityLabel)} · N = ${st.n} occupations</div>
           <div style="margin-top:5px">
             Spearman ρ = <b>${st.sp.r !== null ? (st.sp.r >= 0 ? "+" : "") + st.sp.r.toFixed(3) : "—"}</b> (${fmtP(st.sp.p)})<br>
             Pearson r = <b>${st.pe.r !== null ? (st.pe.r >= 0 ? "+" : "") + st.pe.r.toFixed(3) : "—"}</b> (${fmtP(st.pe.p)})
           </div>
           <div class="meta" style="margin-top:4px">Click to plot scatter below</div>`
        ));
        td.addEventListener("mouseleave", () => { tip.style.display = "none"; });
        td.addEventListener("click", () => {
          state.selectedExp = exp.id;
          state.selectedUsage = u.id;
          drawMatrix();
          drawScatter();
          scatterHost.scrollIntoView({ behavior: "smooth", block: "nearest" });
        });
        tr.appendChild(td);
      }
      tbody.appendChild(tr);
    }

    table.appendChild(tbody);
    wrap.appendChild(table);
    matrixHost.appendChild(wrap);

    // Legend & footnote
    const leg = document.createElement("div");
    leg.className = "exp-matrix-foot";
    leg.innerHTML = `
      <div class="exp-color-legend">
        <span>−0.7</span>
        <span class="exp-grad-bar"></span>
        <span>+0.7</span>
      </div>
      <div class="meta">Significance: <code>***</code> p &lt; 0.001 · <code>**</code> p &lt; 0.01 · <code>*</code> p &lt; 0.05. Broad SOC exposure scores are employment-weighted (official US BLS OEWS May 2021, pre-GenAI baseline) from all constituent civilian 6-digit SOCs.</div>
    `;
    matrixHost.appendChild(leg);
  }

  // ── 2. Interactive Scatter Explorer ────────────────────────────────────────
  function drawScatter() {
    scatterHost.innerHTML = "";

    const expObj = expList.find(e => e.id === state.selectedExp) || expList[0];
    const usageObj = usageList.find(u => u.id === state.selectedUsage) || usageList[0];
    const rawPts = getPairedPoints(expObj.id, usageObj);

    // Prepare display x/y (raw vs percentile)
    const rawXs = rawPts.map(p => p.x);
    const rawYs = rawPts.map(p => p.y);
    const px = state.scaleMode === "pctile" ? pctRanks(rawXs) : rawXs;
    const py = state.scaleMode === "pctile" ? pctRanks(rawYs) : rawYs;
    const pts = rawPts.map((p, i) => ({ ...p, dx: px[i], dy: py[i] }));

    const sp = spearmanStats(rawXs, rawYs);
    const peRaw = pearsonAndOls(rawXs, rawYs);
    const ols = pearsonAndOls(px, py);

    const h3 = document.createElement("h3");
    h3.textContent = "Compare any exposure measure vs. observed usage";
    scatterHost.appendChild(h3);

    const cap = document.createElement("p");
    cap.className = "caption";
    cap.textContent = "Select any exposure measure and any usage metric (or click a cell in the matrix above) to inspect the occupation-level relationship, linear fit, and outliers. Circle size scales with US employment (BLS OEWS).";
    scatterHost.appendChild(cap);

    // Controls bar
    const bar = document.createElement("div");
    bar.className = "exp-scatter-bar";

    // Dropdown 1: Exposure
    const wrapExp = document.createElement("label");
    wrapExp.className = "exp-sel-wrap";
    wrapExp.innerHTML = `<span class="meta">Exposure (X)</span>`;
    const selExp = document.createElement("select");
    selExp.className = "geo-select exp-select";
    for (const [eraKey, eraLbl] of [
      ["post_genai", "Post-GenAI (2023–2026)"],
      ["pre_genai", "Pre-GenAI (2017–2023)"],
      ["robotics", "Robotics (Physical Tasks)"],
    ]) {
      const og = document.createElement("optgroup");
      og.label = eraLbl;
      for (const e of expList.filter(x => x.era === eraKey)) {
        const opt = document.createElement("option");
        opt.value = e.id;
        opt.textContent = e.shortLabel + (e.isComposite ? "" : ` (${e.year})`);
        if (e.id === state.selectedExp) opt.selected = true;
        og.appendChild(opt);
      }
      selExp.appendChild(og);
    }
    selExp.addEventListener("change", () => {
      state.selectedExp = selExp.value;
      drawMatrix();
      drawScatter();
    });
    wrapExp.appendChild(selExp);
    bar.appendChild(wrapExp);

    // Dropdown 2: Usage
    const wrapUse = document.createElement("label");
    wrapUse.className = "exp-sel-wrap";
    wrapUse.innerHTML = `<span class="meta">Usage (Y)</span>`;
    const selUse = document.createElement("select");
    selUse.className = "geo-select exp-select";
    for (const u of usageList) {
      const opt = document.createElement("option");
      opt.value = u.id;
      opt.textContent = `${u.label} [${u.subLabel}]`;
      if (u.id === state.selectedUsage) opt.selected = true;
      selUse.appendChild(opt);
    }
    selUse.addEventListener("change", () => {
      state.selectedUsage = selUse.value;
      drawMatrix();
      drawScatter();
    });
    wrapUse.appendChild(selUse);
    bar.appendChild(wrapUse);

    // Scale toggle
    const scaleCtrl = document.createElement("div");
    scaleCtrl.className = "controls";
    scaleCtrl.style.margin = "0 0 0 auto";
    for (const [k, lbl] of [["raw", "Raw scale"], ["pctile", "Percentile rank"]]) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "seg" + (state.scaleMode === k ? " on" : "");
      b.textContent = lbl;
      b.addEventListener("click", () => { state.scaleMode = k; drawScatter(); });
      scaleCtrl.appendChild(b);
    }
    bar.appendChild(scaleCtrl);
    scatterHost.appendChild(bar);

    // Stats KPI bar
    const kpis = document.createElement("div");
    kpis.className = "geo-kpis";
    kpis.style.marginBottom = "12px";
    kpis.innerHTML = `
      <span class="geo-kpi"><strong>Spearman ρ:</strong> ${sp.r !== null ? (sp.r >= 0 ? "+" : "") + sp.r.toFixed(3) : "—"} <span class="muted">(${fmtP(sp.p)})</span></span>
      <span class="geo-kpi"><strong>Pearson r:</strong> ${peRaw.r !== null ? (peRaw.r >= 0 ? "+" : "") + peRaw.r.toFixed(3) : "—"} <span class="muted">(${fmtP(peRaw.p)})</span></span>
      <span class="geo-kpi"><strong>R² (shown fit):</strong> ${ols.r2 !== null ? ols.r2.toFixed(3) : "—"}</span>
      <span class="geo-kpi"><strong>N:</strong> ${pts.length} occupations</span>
      <span class="geo-kpi">${esc(usageObj.granularityLabel)}</span>
      <span class="era-pill ${expObj.era === "post_genai" ? "post" : expObj.era === "pre_genai" ? "pre" : "robo"}">${expObj.era === "post_genai" ? "Post-GenAI" : expObj.era === "pre_genai" ? "Pre-GenAI" : "Robotics"}</span>
    `;
    scatterHost.appendChild(kpis);

    // Category color legend (clickable to highlight a broad SOC category)
    let activeCat = null;
    const leg = document.createElement("div");
    leg.className = "legend";
    leg.style.marginBottom = "8px";
    const legItems = OCC_CLASS_LEGEND.map(c => {
      const span = document.createElement("span");
      span.style.cursor = "pointer";
      span.innerHTML = `<i class="sw" style="border-radius:50%;background:${c.color}"></i>${esc(c.name)}`;
      span.addEventListener("click", () => {
        activeCat = activeCat === c.name ? null : c.name;
        updateHighlight();
      });
      leg.appendChild(span);
      return { name: c.name, el: span };
    });
    scatterHost.appendChild(leg);

    // D3 SVG Scatter
    const W = 960, H = 430;
    const M = { top: 20, right: 28, bottom: 50, left: 66 };
    const iw = W - M.left - M.right;
    const ih = H - M.top - M.bottom;

    const svg = d3.select(scatterHost)
      .append("div").style("overflow-x", "auto")     // on a narrow screen the chart keeps a readable size and scrolls sideways, as the page's other charts do
      .append("svg")
      .attr("viewBox", `0 0 ${W} ${H}`)
      .style("width", "100%")
      .style("min-width", "720px")
      .style("height", "auto")
      .style("display", "block");

    const g = svg.append("g").attr("transform", `translate(${M.left},${M.top})`);

    const xExt = d3.extent(pts, d => d.dx);
    const yExt = d3.extent(pts, d => d.dy);
    const xPad = (xExt[1] - xExt[0]) * 0.05 || 1;
    const yPad = (yExt[1] - yExt[0]) * 0.06 || 1;

    const x = d3.scaleLinear()
      .domain(state.scaleMode === "pctile" ? [-2, 102] : [xExt[0] - xPad, xExt[1] + xPad])
      .range([0, iw])
      .nice();
    const y = d3.scaleLinear()
      .domain(state.scaleMode === "pctile" ? [-2, 102] : [Math.min(0, yExt[0] - yPad), yExt[1] + yPad])
      .range([ih, 0])
      .nice();

    const empMax = d3.max(pts, d => d.emp || 0) || 1;
    const rScale = d3.scaleSqrt().domain([0, empMax]).range([3.2, 11.5]);

    // Gridlines
    g.append("g")
      .selectAll("line")
      .data(y.ticks(6))
      .join("line")
      .attr("x1", 0).attr("x2", iw)
      .attr("y1", d => y(d)).attr("y2", d => y(d))
      .attr("stroke", "var(--grid)");

    g.append("g")
      .selectAll("line")
      .data(x.ticks(7))
      .join("line")
      .attr("y1", 0).attr("y2", ih)
      .attr("x1", d => x(d)).attr("x2", d => x(d))
      .attr("stroke", "var(--grid)");

    // Axes
    g.append("g")
      .attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x).ticks(7))
      .call(s => s.select(".domain").attr("stroke", "var(--line)"))
      .call(s => s.selectAll("text").style("font-size", "11.5px").style("fill", "var(--muted)"));

    g.append("g")
      .call(d3.axisLeft(y).ticks(6))
      .call(s => s.select(".domain").attr("stroke", "var(--line)"))
      .call(s => s.selectAll("text").style("font-size", "11.5px").style("fill", "var(--muted)"));

    // Axis titles
    g.append("text")
      .attr("x", iw / 2).attr("y", ih + 40)
      .attr("text-anchor", "middle")
      .style("font-size", "12.5px").style("fill", "var(--ink)")
      .text(state.scaleMode === "pctile"
        ? `${expObj.shortLabel} (percentile rank, 0–100)`
        : `${expObj.label} (${expObj.scale})`);

    g.append("text")
      .attr("transform", "rotate(-90)")
      .attr("x", -ih / 2).attr("y", -50)
      .attr("text-anchor", "middle")
      .style("font-size", "12.5px").style("fill", "var(--ink)")
      .text(state.scaleMode === "pctile"
        ? `${usageObj.label} (percentile rank, 0–100)`
        : `${usageObj.label} (${usageObj.unit})`);

    // OLS fit line (clipped to plot box)
    if (ols.slope !== null) {
      const [x0, x1] = x.domain();
      const [y0, y1] = y.domain();
      let lx0 = x0, ly0 = ols.intercept + ols.slope * lx0;
      let lx1 = x1, ly1 = ols.intercept + ols.slope * lx1;
      // Clip y to visible domain
      if (ly0 < y0 && ols.slope !== 0) { ly0 = y0; lx0 = (y0 - ols.intercept) / ols.slope; }
      if (ly0 > y1 && ols.slope !== 0) { ly0 = y1; lx0 = (y1 - ols.intercept) / ols.slope; }
      if (ly1 < y0 && ols.slope !== 0) { ly1 = y0; lx1 = (y0 - ols.intercept) / ols.slope; }
      if (ly1 > y1 && ols.slope !== 0) { ly1 = y1; lx1 = (y1 - ols.intercept) / ols.slope; }

      g.append("line")
        .attr("x1", x(lx0)).attr("y1", y(ly0))
        .attr("x2", x(lx1)).attr("y2", y(ly1))
        .attr("stroke", "var(--ink)")
        .attr("stroke-width", 1.75)
        .attr("stroke-dasharray", "6 4")
        .attr("opacity", 0.85);
    }

    // Dots colored by broad SOC category (draw larger circles first so smaller ones remain hoverable)
    const sortedPts = [...pts].sort((a, b) => (b.emp || 0) - (a.emp || 0));
    const dots = g.append("g")
      .selectAll("circle")
      .data(sortedPts)
      .join("circle")
      .attr("cx", d => x(d.dx))
      .attr("cy", d => y(d.dy))
      .attr("r", d => (d.emp ? rScale(d.emp) : 4.2))
      .attr("fill", d => (OCC_CLASS_MAP[d.major]?.color || "var(--grey)"))
      .attr("fill-opacity", 0.84)
      .attr("stroke", "var(--stroke)")
      .attr("stroke-width", 0.8)
      .style("cursor", "pointer")
      .on("mousemove", (ev, d) => {
        showTip(tip, ev,
          `<strong>${esc(d.title)}</strong> <span class="mono muted">${esc(d.code)}</span>
           <div class="meta">${esc(d.majorTitle)}${d.emp ? ` · US emp: ${d.emp.toLocaleString()}` : ""}</div>
           <div style="margin-top:5px">
             ${esc(expObj.shortLabel)}: <b>${d.x.toFixed(3)}</b><br>
             ${esc(usageObj.label)}: <b>${usageObj.fmt(d.y)}</b>
           </div>`
        );
      })
      .on("mouseleave", () => { tip.style.display = "none"; });

    function updateHighlight() {
      dots
        .attr("fill-opacity", d => {
          if (!activeCat) return 0.84;
          return (OCC_CLASS_MAP[d.major]?.name === activeCat) ? 0.95 : 0.12;
        })
        .attr("stroke-opacity", d => {
          if (!activeCat) return 1;
          return (OCC_CLASS_MAP[d.major]?.name === activeCat) ? 1 : 0.18;
        });
      for (const item of legItems) {
        item.el.style.opacity = !activeCat || item.name === activeCat ? "1" : "0.35";
        item.el.style.fontWeight = item.name === activeCat ? "600" : "400";
      }
    }

    // Smart outlier labels (~7 non-overlapping notable occupations)
    if (pts.length >= 10 && ols.slope !== null) {
      const scored = pts.map(p => ({
        ...p,
        resid: p.dy - (ols.intercept + ols.slope * p.dx),
      }));
      const candidates = [
        ...[...scored].sort((a, b) => b.dy - a.dy).slice(0, 3),            // top usage
        ...[...scored].sort((a, b) => b.dx - a.dx).slice(0, 2),            // top exposure
        ...[...scored].sort((a, b) => a.resid - b.resid).slice(0, 2),      // high exposure, low usage
      ];
      const placed = [];
      const seen = new Set();
      const labelG = g.append("g").style("pointer-events", "none");
      for (const c of candidates) {
        if (seen.has(c.code)) continue;
        seen.add(c.code);
        const cx = x(c.dx), cy = y(c.dy);
        if (placed.some(p => Math.abs(p.x - cx) < 110 && Math.abs(p.y - cy) < 18)) continue;
        placed.push({ x: cx, y: cy });
        const shortT = c.title.length > 28 ? c.title.slice(0, 26) + "…" : c.title;
        const alignRight = cx > iw - 150;
        labelG.append("text")
          .attr("x", cx + (alignRight ? -8 : 8))
          .attr("y", cy + 4)
          .attr("text-anchor", alignRight ? "end" : "start")
          .style("font-size", "11px")
          .style("fill", "var(--ink)")
          .style("paint-order", "stroke")
          .style("stroke", "var(--paper)")
          .style("stroke-width", "3px")
          .text(shortT);
      }
    }
  }

  drawMatrix();
  drawScatter();
}
