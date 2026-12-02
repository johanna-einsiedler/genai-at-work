/* Homepage Adoption & Exposure highlights module (index.html #home-adoption-exposure).
   Renders:
     1. Compact provider timeline strip (Anthropic, OpenAI, Google ATLAS)
     2. Cross-platform global adoption choropleth map (mean percentile across available providers)
     3. Exposure vs. Usage & Cross-Measure Agreement headline card + top consensus occupations
*/

function esc(s) {
  return String(s ?? "").replace(/[&<>"']/g, m => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[m]));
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

function pctMapFrom(entries) {
  if (!entries.length) return new Map();
  const ranks = avgRanks(entries.map(e => e[1]));
  const denom = Math.max(1, entries.length - 1);
  const out = new Map();
  for (let i = 0; i < entries.length; i++) {
    out.set(entries[i][0], (100 * (ranks[i] - 1)) / denom);
  }
  return out;
}

function median(vals) {
  if (!vals.length) return null;
  const s = [...vals].sort((a, b) => a - b);
  const mid = Math.floor(s.length / 2);
  return s.length % 2 ? s[mid] : 0.5 * (s[mid - 1] + s[mid]);
}

function ensureTip() {
  let tip = document.getElementById("home-adopt-tip");
  if (!tip) {
    tip = document.createElement("div");
    tip.id = "home-adopt-tip";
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
  const w = tip.offsetWidth || 230;
  const h = tip.offsetHeight || 80;
  tip.style.left = `${Math.min(window.innerWidth - w - pad, ev.clientX + pad)}px`;
  tip.style.top = `${Math.max(pad, Math.min(window.innerHeight - h - pad, ev.clientY - h / 2))}px`;
}

// ── 1. Compact Timeline Strip ────────────────────────────────────────────────

function drawMiniTimeline() {
  const host = document.getElementById("home-adopt-timeline");
  if (!host) return;
  host.innerHTML = `
    <h3>Public telemetry timelines</h3>
    <p class="caption">Three frontier providers publish structured occupational telemetry (raw conversation totals <i>N</i> are not disclosed in the public CSVs).</p>
  `;

  // Month index: 0 = Jan 2024 .. 34 = Nov 2026
  const rows = [
    { label: "OpenAI Signals",   color: "var(--c6)", dates: "Jul 2024 – Sep 2026 (monthly & quarterly)", segs: [{ s: 6, e: 33, kind: "cont" }] },
    { label: "Anthropic AEI",    color: "var(--c2)", dates: "Feb 2025 – May 2026 (6 releases)",          segs: [{ s: 13, e: 14 }, { s: 14, e: 15 }, { s: 19, e: 20 }, { s: 22, e: 23 }, { s: 25, e: 26 }, { s: 27, e: 29 }] },
    { label: "Google ATLAS v1",  color: "var(--c1)", dates: "Apr 2026 (1-month snapshot)",               segs: [{ s: 27, e: 28 }] },
  ];

  const W = 920, H = 122, M = { top: 8, right: 235, bottom: 24, left: 130 };
  const iw = W - M.left - M.right;
  const x = d3.scaleLinear().domain([0, 34]).range([0, iw]);

  const svg = d3.select(host).append("div").style("overflow-x", "auto").append("svg").attr("viewBox", `0 0 ${W} ${H}`).style("width", "100%").style("min-width", "680px").style("height", "auto");
  const g = svg.append("g").attr("transform", `translate(${M.left},${M.top})`);

  for (const [m, lbl] of [[0, "2024"], [12, "2025"], [24, "2026"]]) {
    g.append("line").attr("x1", x(m)).attr("x2", x(m)).attr("y1", 0).attr("y2", rows.length * 28).attr("stroke", "var(--grid)");
    g.append("text").attr("x", x(m)).attr("y", rows.length * 28 + 16).attr("text-anchor", "middle").style("font-size", "11px").style("fill", "var(--muted)").text(lbl);
  }

  rows.forEach((r, i) => {
    const y0 = i * 28;
    g.append("text").attr("x", -10).attr("y", y0 + 16).attr("text-anchor", "end").style("font-size", "12.5px").style("font-weight", "500").style("fill", "var(--ink)").text(r.label);
    g.append("rect").attr("x", 0).attr("y", y0 + 5).attr("width", iw).attr("height", 14).attr("rx", 3).attr("fill", "var(--surface-2)").attr("stroke", "var(--line-soft)");
    for (const seg of r.segs) {
      g.append("rect")
        .attr("x", x(seg.s))
        .attr("y", y0 + 5)
        .attr("width", Math.max(6, x(seg.e) - x(seg.s)))
        .attr("height", 14)
        .attr("rx", 3)
        .attr("fill", r.color)
        .attr("stroke", "var(--stroke)")
        .attr("stroke-width", 0.7);
    }
    g.append("text").attr("x", iw + 10).attr("y", y0 + 16).style("font-size", "11.5px").style("fill", "var(--muted)").text(r.dates);
  });
}

// ── 2. Cross-Platform Average Global Adoption Map ────────────────────────────

function drawAvgMap(adData, world, tip) {
  const host = document.getElementById("home-adopt-map");
  if (!host) return;
  const countries = adData?.countries || {};

  // Compute per-provider country percentiles (higher = more per-capita adoption)
  const anthP = pctMapFrom(Object.entries(countries).filter(([, c]) => c.anth_aui != null).map(([k, c]) => [k, c.anth_aui]));
  const oaiP  = pctMapFrom(Object.entries(countries).filter(([, c]) => c.oai_rank != null).map(([k, c]) => [k, -c.oai_rank]));
  const atlP  = new Map(Object.entries(countries).filter(([, c]) => c.atlas_q != null).map(([k, c]) => [k, (c.atlas_q - 1) * 25]));

  const avgByIso = new Map();
  for (const [iso, c] of Object.entries(countries)) {
    const parts = [];
    if (anthP.has(iso)) parts.push(anthP.get(iso));
    if (oaiP.has(iso)) parts.push(oaiP.get(iso));
    if (atlP.has(iso)) parts.push(atlP.get(iso));
    if (parts.length) {
      avgByIso.set(iso, {
        mean: parts.reduce((a, b) => a + b, 0) / parts.length,
        n: parts.length,
        raw: c,
      });
    }
  }

  host.innerHTML = `
    <h3>Global AI adoption (cross-platform average)</h3>
    <p class="caption">Mean per-capita adoption percentile (0–100) across Anthropic (AUI), OpenAI (per-capita rank), and Google ATLAS (adoption quintile) for ${avgByIso.size} countries.</p>
  `;

  const pal = ["#eef6ff", "var(--blue)", "var(--blue-deep)", "var(--c1d)", "var(--blue-text)"];
  const fillFor = iso => {
    const rec = avgByIso.get(iso);
    if (!rec) return "var(--surface-2)";
    if (rec.mean < 20) return pal[0];
    if (rec.mean < 40) return pal[1];
    if (rec.mean < 60) return pal[2];
    if (rec.mean < 80) return pal[3];
    return pal[4];
  };

  const leg = document.createElement("div");
  leg.className = "legend";
  leg.style.marginBottom = "6px";
  leg.innerHTML = `<span><i class="sw" style="background:${pal[0]}"></i>Lower</span><span><i class="sw" style="background:${pal[2]}"></i>Mid</span><span><i class="sw" style="background:${pal[4]}"></i>Higher adoption</span><span><i class="sw" style="background:var(--surface-2)"></i>No data</span>`;
  host.appendChild(leg);

  const W = 520, H = 275;
  const features = (world.features || []).filter(f => f.id !== "AQ");
  const proj = d3.geoNaturalEarth1().fitExtent([[6, 6], [W - 6, H - 6]], { type: "FeatureCollection", features });
  const path = d3.geoPath(proj);

  const svg = d3.select(host).append("svg").attr("viewBox", `0 0 ${W} ${H}`).style("width", "100%").style("height", "auto");
  svg.append("g")
    .selectAll("path")
    .data(features)
    .join("path")
    .attr("d", path)
    .attr("fill", d => fillFor(d.id))
    .attr("stroke", "#ffffff")
    .attr("stroke-width", 0.5)
    .style("cursor", "pointer")
    .on("mousemove", (ev, d) => {
      const rec = avgByIso.get(d.id);
      if (!rec) {
        showTip(tip, ev, `<strong>${esc(d.properties?.name || d.id)}</strong><div class="meta">No public adoption data</div>`);
        return;
      }
      const r = rec.raw;
      const lines = [
        r.anth_aui != null ? `Anthropic AUI: <b>${r.anth_aui.toFixed(2)}×</b>` : null,
        r.oai_rank != null ? `OpenAI per-capita rank: <b>#${r.oai_rank}</b>` : null,
        r.atlas_q != null ? `Google ATLAS quintile: <b>Q${r.atlas_q}/5</b>` : null,
      ].filter(Boolean);
      showTip(tip, ev,
        `<strong>${esc(r.name || d.id)}</strong>
         <div class="meta">Mean adoption percentile: <b>${rec.mean.toFixed(0)}</b> (${rec.n} ${rec.n === 1 ? "provider" : "providers"})</div>
         <div style="margin-top:4px">${lines.join("<br>")}</div>`
      );
    })
    .on("mouseleave", () => { tip.style.display = "none"; });

  const link = document.createElement("p");
  link.className = "count";
  link.innerHTML = `<a href="adoption.html#geography">Explore country profiles &amp; GDP comparison →</a>`;
  host.appendChild(link);
}

// ── 3. Exposure vs. Usage & Cross-Measure Agreement Headline Card ────────────

function drawExposureHeadline(expData) {
  const host = document.getElementById("home-exp-summary");
  if (!host || !expData) return;

  const measures = (expData.meta?.measures || []).filter(m => m.category !== "observed");
  const postIds = measures.filter(m => m.era === "post_genai").map(m => m.id);
  const preIds  = measures.filter(m => m.era === "pre_genai").map(m => m.id);
  const mat = expData.correlations?.exposure_matrix?.soc2018 || {};

  const medPair = (aList, bList, same) => {
    const vals = [];
    for (let i = 0; i < aList.length; i++) {
      for (let j = 0; j < bList.length; j++) {
        if (same && j <= i) continue;
        const v = mat[aList[i]]?.[bList[j]]?.spearman;
        if (v != null) vals.push(v);
      }
    }
    return median(vals);
  };

  const medPost = medPair(postIds, postIds, true);
  const medPre  = medPair(preIds, preIds, true);
  const medCross = medPair(postIds, preIds, false);

  const broadAd = expData.correlations?.exposure_vs_adoption?.broad_soc || {};
  const rPostUse = broadAd.post_genai_pctile?.adoption_mean_pctile?.spearman ?? null;
  const rPreUse  = broadAd.pre_genai_pctile?.adoption_mean_pctile?.spearman ?? null;
  const rRoboUse = median([
    broadAd.anthropic_robot?.adoption_mean_pctile?.spearman,
    broadAd.webb_robot?.adoption_mean_pctile?.spearman,
  ].filter(v => v != null));

  // Top 5 consensus Post-GenAI occupations (high post_genai_pctile, civilian 6-digit SOC)
  const top5 = [...(expData.detailed_soc || [])]
    .filter(r => r.post_genai_pctile != null && (r.emp || 0) >= 20000)
    .sort((a, b) => b.post_genai_pctile - a.post_genai_pctile)
    .slice(0, 5);

  const barRow = (label, val, fill) => {
    const pct = val == null ? 0 : Math.min(100, Math.abs(val) * 100);
    return `<li>
      <span class="hbar-name">${esc(label)}</span>
      <span class="hbar-track"><span style="width:${pct.toFixed(1)}%;background:${fill}"></span></span>
      <span class="hbar-val"><b>${val == null ? "—" : (val >= 0 ? "+" : "") + val.toFixed(2)}</b></span>
    </li>`;
  };

  const allTheo = (expData.meta?.measures || []).filter(m => m.category !== "observed");
  const nTotal = allTheo.length;
  const nPost = postIds.length;
  const nPre = preIds.length;
  const nRobo = allTheo.filter(m => m.era === "robotics").length;
  const nSoc6 = expData.meta?.counts?.soc2018_detailed ?? (expData.detailed_soc || []).length;
  const nBroadAd = broadAd.post_genai_pctile?.adoption_mean_pctile?.n ?? "";

  host.innerHTML = `
    <h3>Exposure vs. usage &amp; what measures agree on</h3>
    <p class="caption">Headline Spearman rank correlations (ρ) across ${nTotal} theoretical exposure indices (${nPost} Post-GenAI, ${nPre} Pre-GenAI, ${nRobo} Robotics) and 3 usage providers.</p>

    <div class="geo-subhead">Exposure vs. observed AI usage (${nBroadAd ? `${nBroadAd} broad SOCs` : "broad SOCs"})</div>
    <ul class="hbar-list">
      ${barRow("Post-GenAI composite × usage", rPostUse, "var(--blue-deep)")}
      ${barRow("Pre-GenAI composite × usage",  rPreUse,  "var(--cream)")}
      ${barRow("Robotics indices × usage",     rRoboUse, "var(--pink-deep)")}
    </ul>

    <div class="geo-subhead" style="margin-top:12px">Agreement among exposure indices (median pairwise ρ, ${nSoc6} SOCs)</div>
    <ul class="hbar-list">
      ${barRow(`Within Post-GenAI (${nPost} indices)`, medPost,  "var(--blue-deep)")}
      ${barRow(`Within Pre-GenAI (${nPre} indices)`,   medPre,   "var(--cream)")}
      ${barRow("Post-GenAI vs. Pre-GenAI",             medCross, "var(--c9)")}
    </ul>

    <div class="geo-subhead" style="margin-top:12px">Highest Post-GenAI consensus occupations</div>
    <div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:4px">
      ${top5.map(r => `<span class="geo-kpi">${esc(r.title)} <span class="muted">(${r.post_genai_pctile.toFixed(0)}th pct)</span></span>`).join("")}
    </div>

    <p class="count" style="margin-top:12px">
      <a href="adoption.html#exposure-usage">Compare exposure vs. usage →</a> &nbsp;·&nbsp;
      <a href="adoption.html#exposure-compare">Explore SOC &amp; ISCO-08 networks →</a>
    </p>
  `;
}

function hydrateHomeCounts(adData, expData) {
  const nCountries = Object.values(adData?.countries || {})
    .filter(c => c.anth_aui != null || c.oai_rank != null || c.atlas_q != null).length;
  const nExp = (expData?.meta?.measures || []).filter(m => m.category !== "observed").length;
  const counts = expData?.meta?.counts || {};
  const nSoc = counts.soc2018_detailed ?? (expData?.detailed_soc || []).length;
  const nIsco = counts.isco08_4digit ?? (expData?.isco08 || []).length;
  const map = {
    home_countries: nCountries || "",
    home_exposure: nExp || "",
    home_occ_pair: nSoc && nIsco ? `${nSoc} / ${nIsco}` : "",
  };
  document.querySelectorAll("[data-count]").forEach(el => {
    const val = map[el.dataset.count];
    if (val !== undefined && val !== "") el.textContent = String(val);
  });
}

async function initHomeAdoption() {
  try {
    drawMiniTimeline();
    const tip = ensureTip();
    const [adRes, expRes, wRes] = await Promise.all([
      fetch("data/adoption/adoption.json", { cache: "no-store" }),
      fetch("data/adoption/exposure_panel.json", { cache: "no-store" }),
      fetch("data/adoption/world-110m.json", { cache: "no-store" }),
    ]);
    const adData = adRes.ok ? await adRes.json() : null;
    const expData = expRes.ok ? await expRes.json() : null;
    hydrateHomeCounts(adData, expData);
    if (adData && wRes.ok) {
      const world = await wRes.json();
      world.features.forEach(f => { if (f.id === "CN-TW") f.id = "TW"; });
      drawAvgMap(adData, world, tip);
    }
    if (expData) {
      drawExposureHeadline(expData);
    }
  } catch (e) {
    // Non-fatal on homepage
  }
}

initHomeAdoption();
