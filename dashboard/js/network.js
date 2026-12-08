/* Research Landscape — interactive multi-layer network, keyword emergence (RCA),
   and Frontier Radar for the AI and Work Research Observatory. */
(function () {
  "use strict";

  const DATA_URL = "data/network/landscape.json?v=20261208a";

  // Read Observatory CSS tokens so everything stays on-palette
  const css = getComputedStyle(document.documentElement);
  const tok = (name, fallback) => (css.getPropertyValue(name) || "").trim() || fallback;

  const TRACK_COLOR = {
    T1: tok("--c1d", "#68bbff"),
    T2: tok("--c6d", "#64c9b3"),
    T3: tok("--c5d", "#e77c9c"),
    HUB: tok("--c2d", "#dbb76f")
  };

  const TRACK_NAME = {
    T1: "Track 1 · Experimental",
    T2: "Track 2 · Exposure & Adoption",
    T3: "Track 3 · Labor Market",
    HUB: "Topic / Method Hub"
  };

  const LAYER_STYLE = {
    research_question: { color: "#e77c9c", width: 1.25, opacity: 0.42, dash: null,  label: "Shared question" },
    methodology:       { color: "#68bbff", width: 1.25, opacity: 0.42, dash: "4,3", label: "Shared methodology" },
    citation:          { color: "#4a4a4a", width: 1.15, opacity: 0.34, dash: null,  label: "Citation" },
    uses_measure:      { color: "#64c9b3", width: 2.1,  opacity: 0.82, dash: null,  label: "Uses T2 measure" },
    bipartite:         { color: "#9aa0a6", width: 0.85, opacity: 0.24, dash: null,  label: "Belongs to hub" }
  };

  const HUB_CAT_COLOR = {
    method: tok("--c2", "#f4e5c8"),
    topic:  tok("--c3", "#c4cae3"),
    shock:  tok("--c7", "#f0e1ce"),
    sector: tok("--c6", "#c4e6dd")
  };

  const CAT_COLOR = {
    "Frontier":     tok("--c5d", "#e77c9c"),
    "Labor market": tok("--c1d", "#68bbff"),
    "Work & org":   tok("--c6d", "#64c9b3"),
    "Tool / model": tok("--c2d", "#dbb76f"),
    "Sector":       tok("--c3d", "#909de1")
  };

  const PALETTE = [
    tok("--c5d", "#e77c9c"),
    tok("--c1d", "#68bbff"),
    tok("--c6d", "#64c9b3"),
    tok("--c2d", "#dbb76f"),
    tok("--c3d", "#909de1"),
    tok("--c8d", "#c7a15a"),
    tok("--c9d", "#bdaff6"),
    tok("--c4d", "#f0a3c4")
  ];

  // App state
  const state = {
    data: null,
    nodeById: new Map(),
    view: "study", // "study" | "bipartite"
    layers: new Set(["research_question", "methodology"]),
    hideIsolated: true,
    trackFilter: "ALL",
    search: "",
    selectedId: null,
    pool: "included", // "included" | "screened"
    metric: "rca",    // "rca" | "shares"
    pinnedConcepts: { included: null, screened: null },
    sim: null,
    zoom: null,
    svg: null
  };

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function cleanLabel(s) {
    if (!s) return "";
    return String(s).replace(/_/g, " ").replace(/\b\w/g, c => c.toUpperCase());
  }

  function shortName(n) {
    if (n.track === "T2") return n.authors || n.title;
    if (n.authors) {
      const raw = String(n.authors).trim();
      const hasEtAl = /\bet\s+al\.?/i.test(raw);
      const cleaned = raw.replace(/\s*,?\s*\bet\s+al\.?/gi, "").trim();
      // Split multiple authors (handles "A, B", "A; B", "A & B", "A and B")
      const firstAuthor = cleaned.split(/[;&]|\band\b/i)[0].trim();
      let surname = "";
      if (firstAuthor.includes(",")) {
        // "Surname, Firstname" or "First Surname, Second Surname"
        const beforeComma = firstAuthor.split(",")[0].trim();
        const toks = beforeComma.split(/\s+/).filter(Boolean);
        surname = toks.length === 1 ? toks[0] : toks[toks.length - 1];
      } else {
        const toks = firstAuthor.split(/\s+/).filter(Boolean);
        surname = toks[toks.length - 1] || firstAuthor;
      }
      const multi = hasEtAl || /[;&]|\band\b|,/i.test(cleaned);
      const label = multi ? `${surname} et al.` : surname;
      return n.year ? `${label} (${n.year})` : label;
    }
    return (n.title || n.id).slice(0, 26);
  }

  // Tooltip helpers
  const tooltipEl = $("#rl-tooltip");
  function showTip(evt, html) {
    tooltipEl.innerHTML = html;
    tooltipEl.style.display = "block";
    moveTip(evt);
  }
  function moveTip(evt) {
    const pad = 14;
    const rect = tooltipEl.getBoundingClientRect();
    let x = evt.clientX + pad;
    let y = evt.clientY + pad;
    if (x + rect.width > window.innerWidth - 10) x = evt.clientX - rect.width - pad;
    if (y + rect.height > window.innerHeight - 10) y = evt.clientY - rect.height - pad;
    tooltipEl.style.left = Math.max(8, x) + "px";
    tooltipEl.style.top = Math.max(8, y) + "px";
  }
  function hideTip() {
    tooltipEl.style.display = "none";
  }

  // Hydrate KPIs & hero metadata
  function hydrateMeta(data) {
    const m = data.meta;
    const pctOa = m.n_nodes ? Math.round((m.n_oa_matched / m.n_nodes) * 100) : 0;
    const heroMeta = $("#rl-hero-meta");
    if (heroMeta) {
      heroMeta.textContent =
        `${m.n_t1} T1 studies · ${m.n_t2} T2 measures · ${m.n_t3} T3 GenAI studies · ${m.n_oa_matched}/${m.n_nodes} (${pctOa}%) matched in OpenAlex`;
    }
    const setKpi = (key, val) => {
      const el = $(`[data-kpi="${key}"]`);
      if (el) el.textContent = Number(val).toLocaleString();
    };
    setKpi("nodes", m.n_nodes);
    setKpi("citations", m.n_citations);
    setKpi("measures", m.n_uses_measure);
    setKpi("concepts", data.keywords.included.concepts.length);

    // Update pool toggle labels with real counts
    const btnInc = $(`#rl-pool-toggle [data-pool="included"]`);
    const btnScr = $(`#rl-pool-toggle [data-pool="screened"]`);
    if (btnInc) btnInc.textContent = `Included Observatory (${data.keywords.included.total_docs.toLocaleString()})`;
    if (btnScr) btnScr.textContent = `Broader screened pipeline (${data.keywords.screened.total_docs.toLocaleString()})`;
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // SECTION 01: MULTI-LAYER NETWORK & BIPARTITE HUB VIEW
  // ═══════════════════════════════════════════════════════════════════════════

  function buildGraphData() {
    const data = state.data;
    if (state.view === "bipartite") {
      const hubs = data.bipartite.hubs.map(h => ({
        id: h.id,
        title: h.label,
        authors: h.category === "method" ? "Methodology hub" : "Topic / shock hub",
        track: "HUB",
        hubCategory: h.category,
        count: h.count,
        internal_citations: h.count
      }));
      const hubIds = new Set(hubs.map(h => h.id));
      const allowedNodes = new Map();
      hubs.forEach(h => allowedNodes.set(h.id, h));

      const edges = [];
      for (const e of data.bipartite.edges) {
        const sn = state.nodeById.get(e.source);
        if (!sn) continue;
        if (state.trackFilter !== "ALL" && sn.track !== state.trackFilter) continue;
        if (!hubIds.has(e.target)) continue;
        if (!allowedNodes.has(sn.id)) allowedNodes.set(sn.id, { ...sn });
        edges.push({ source: sn.id, target: e.target, layer: "bipartite", weight: 1 });
      }
      // Remove hubs with zero visible edges
      const connectedHubs = new Set(edges.map(e => e.target));
      const nodes = Array.from(allowedNodes.values()).filter(n => n.track !== "HUB" || connectedHubs.has(n.id));
      return { nodes, edges, hiddenCount: 0 };
    }

    // Study-study multi-layer mode
    const rawNodes = data.nodes.filter(n => state.trackFilter === "ALL" || n.track === state.trackFilter);
    const idSet = new Set(rawNodes.map(n => n.id));
    const edges = [];
    const connectedIds = new Set();
    for (const layer of state.layers) {
      const list = data.edges[layer] || [];
      for (const e of list) {
        if (idSet.has(e.source) && idSet.has(e.target)) {
          edges.push({
            source: e.source,
            target: e.target,
            layer,
            weight: e.weight || 1,
            shared: e.shared || []
          });
          connectedIds.add(e.source);
          connectedIds.add(e.target);
        }
      }
    }
    const kept = state.hideIsolated
      ? rawNodes.filter(n => connectedIds.has(n.id))
      : rawNodes;
    const hiddenCount = rawNodes.length - kept.length;
    const nodes = kept.map(n => ({ ...n }));
    return { nodes, edges, hiddenCount };
  }

  function nodeRadius(d) {
    if (d.track === "HUB") return Math.min(22, 10 + Math.sqrt(d.count || 1) * 1.4);
    const c = d.internal_citations || 0;
    const base = d.track === "T2" ? 6.5 : 4.6;
    return Math.min(16, base + Math.sqrt(c) * 1.85);
  }

  function renderNetwork() {
    const svg = d3.select("#rl-network-svg");
    svg.selectAll("*").remove();
    if (state.sim) state.sim.stop();

    const wrapEl = svg.node().parentElement;
    const width = Math.max(480, wrapEl.clientWidth || 720);
    const height = 540;
    svg.attr("viewBox", [0, 0, width, height]);

    const { nodes, edges, hiddenCount } = buildGraphData();

    // Update stats readout
    const statsEl = $("#rl-net-stats");
    if (statsEl) {
      const hiddenTxt = hiddenCount > 0 ? ` · ${hiddenCount} unconnected hidden` : "";
      statsEl.textContent = `${nodes.length} nodes${hiddenTxt} · ${edges.length} edges`;
    }

    // Toggle layer & hide-isolated buttons disabled state in bipartite mode
    const layerGroup = $("#rl-layer-toggles");
    if (layerGroup) {
      layerGroup.style.opacity = state.view === "bipartite" ? "0.45" : "1";
      layerGroup.style.pointerEvents = state.view === "bipartite" ? "none" : "auto";
    }
    const isoBtn = $("#rl-hide-isolated");
    if (isoBtn) {
      isoBtn.style.opacity = state.view === "bipartite" ? "0.45" : "1";
      isoBtn.style.pointerEvents = state.view === "bipartite" ? "none" : "auto";
    }

    // Zoom container
    const rootG = svg.append("g").attr("class", "rl-root");
    const zoom = d3.zoom()
      .scaleExtent([0.3, 5])
      .on("zoom", (evt) => rootG.attr("transform", evt.transform));
    svg.call(zoom);
    state.zoom = zoom;
    state.svg = svg;

    // Background click clears selection
    svg.on("click", (evt) => {
      if (evt.target === svg.node()) {
        state.selectedId = null;
        applyHighlight();
        renderInspector(null);
      }
    });

    // Build adjacency map for fast hover/selection highlighting
    const adj = new Map();
    const edgeByNode = new Map();
    nodes.forEach(n => { adj.set(n.id, new Set([n.id])); edgeByNode.set(n.id, []); });
    edges.forEach(e => {
      if (adj.has(e.source)) adj.get(e.source).add(e.target);
      if (adj.has(e.target)) adj.get(e.target).add(e.source);
      if (edgeByNode.has(e.source)) edgeByNode.get(e.source).push(e);
      if (edgeByNode.has(e.target)) edgeByNode.get(e.target).push(e);
    });

    // Track cluster x-anchors in study mode; clean two-column hub layout in bipartite mode
    const trackX = { T1: width * 0.28, T2: width * 0.50, T3: width * 0.72, HUB: width * 0.50 };

    if (state.view === "bipartite") {
      // Anchor method hubs cleanly along left arc and topic/shock/sector hubs along right arc
      const leftHubs = nodes.filter(n => n.track === "HUB" && n.hubCategory === "method");
      const rightHubs = nodes.filter(n => n.track === "HUB" && n.hubCategory !== "method");
      const padY = 58;
      const placeCol = (arr, xPos) => {
        const step = arr.length > 1 ? (height - padY * 2) / (arr.length - 1) : 0;
        arr.forEach((h, i) => {
          h.fx = xPos;
          h.fy = arr.length === 1 ? height / 2 : padY + i * step;
          h.x = h.fx;
          h.y = h.fy;
        });
      };
      placeCol(leftHubs, width * 0.20);
      placeCol(rightHubs, width * 0.80);
    }

    const sim = d3.forceSimulation(nodes)
      .force("link", d3.forceLink(edges).id(d => d.id)
        .distance(d => d.layer === "uses_measure" ? 55 : d.layer === "bipartite" ? 85 : 50)
        .strength(d => d.layer === "uses_measure" ? 0.55 : d.layer === "bipartite" ? 0.55 : 0.25))
      .force("charge", d3.forceManyBody().strength(d => d.track === "HUB" ? -280 : d.track === "T2" ? -110 : state.view === "bipartite" ? -22 : -48))
      .force("center", state.view === "bipartite" ? null : d3.forceCenter(width / 2, height / 2))
      .force("x", d3.forceX(d => state.view === "bipartite" ? width * 0.50 : (trackX[d.track] || width / 2)).strength(state.view === "bipartite" ? 0.05 : 0.08))
      .force("y", d3.forceY(height / 2).strength(state.view === "bipartite" ? 0.03 : 0.06))
      .force("collide", d3.forceCollide().radius(d => d.track === "HUB" ? nodeRadius(d) + 12 : nodeRadius(d) + 3.2))
      .stop();

    // Pre-settle synchronously so the network opens cleanly settled
    for (let i = 0; i < 160; i++) sim.tick();
    state.sim = sim;

    // Fit bounds nicely into viewport (with generous horizontal padding for bipartite hub pills)
    if (nodes.length > 0) {
      if (state.view === "bipartite") {
        svg.call(zoom.transform, d3.zoomIdentity);
      } else {
        const xs = nodes.map(d => d.x);
        const ys = nodes.map(d => d.y);
        const minX = d3.min(xs) - 42, maxX = d3.max(xs) + 42;
        const minY = d3.min(ys) - 42, maxY = d3.max(ys) + 42;
        const spanX = Math.max(100, maxX - minX);
        const spanY = Math.max(100, maxY - minY);
        const k = Math.min(1.15, Math.max(0.42, 0.92 / Math.max(spanX / width, spanY / height)));
        const tx = width / 2 - k * ((minX + maxX) / 2);
        const ty = height / 2 - k * ((minY + maxY) / 2);
        svg.call(zoom.transform, d3.zoomIdentity.translate(tx, ty).scale(k));
      }
    }

    // Draw edges
    const linkSel = rootG.append("g")
      .attr("class", "rl-links")
      .selectAll("line")
      .data(edges)
      .join("line")
      .attr("x1", d => d.source.x)
      .attr("y1", d => d.source.y)
      .attr("x2", d => d.target.x)
      .attr("y2", d => d.target.y)
      .attr("stroke", d => (LAYER_STYLE[d.layer] || LAYER_STYLE.citation).color)
      .attr("stroke-width", d => (LAYER_STYLE[d.layer] || LAYER_STYLE.citation).width)
      .attr("stroke-opacity", d => (LAYER_STYLE[d.layer] || LAYER_STYLE.citation).opacity)
      .attr("stroke-dasharray", d => (LAYER_STYLE[d.layer] || LAYER_STYLE.citation).dash);

    // Draw nodes (diamonds for T2, rounded squares for HUB, circles for T1/T3)
    const nodeG = rootG.append("g")
      .attr("class", "rl-nodes")
      .selectAll("g")
      .data(nodes, d => d.id)
      .join("g")
      .attr("transform", d => `translate(${d.x},${d.y})`)
      .style("cursor", "pointer");

    nodeG.each(function (d) {
      const g = d3.select(this);
      const r = nodeRadius(d);
      const fill = TRACK_COLOR[d.track] || "#bdbdbd";
      if (d.track === "T2") {
        g.append("polygon")
          .attr("points", `0,${-r * 1.2} ${r * 1.2},0 0,${r * 1.2} ${-r * 1.2},0`)
          .attr("fill", fill)
          .attr("stroke", "#2f2f2f")
          .attr("stroke-width", 1.2);
      } else if (d.track === "HUB") {
        const pillText = `${d.title} (${d.count})`;
        const pillW = Math.max(106, pillText.length * 6.8 + 20);
        const pillH = 26;
        g.append("rect")
          .attr("x", -pillW / 2)
          .attr("y", -pillH / 2)
          .attr("width", pillW)
          .attr("height", pillH)
          .attr("rx", 13)
          .attr("fill", HUB_CAT_COLOR[d.hubCategory] || fill)
          .attr("stroke", "#2f2f2f")
          .attr("stroke-width", 1.25);
        g.append("text")
          .attr("text-anchor", "middle")
          .attr("dominant-baseline", "central")
          .attr("font-family", "var(--sans)")
          .attr("font-size", 11.5)
          .attr("font-weight", 600)
          .attr("fill", "#1f1f1f")
          .style("pointer-events", "none")
          .text(pillText);
      } else {
        g.append("circle")
          .attr("r", r)
          .attr("fill", fill)
          .attr("stroke", "#4a4a4a")
          .attr("stroke-width", 0.9);
      }
    });

    // Column headers in bipartite mode so the structure is immediately legible
    if (state.view === "bipartite") {
      rootG.append("text")
        .attr("x", width * 0.20).attr("y", 22)
        .attr("text-anchor", "middle").attr("font-size", 11).attr("font-weight", 600)
        .attr("letter-spacing", "0.06em").attr("fill", "#5f6368")
        .text("METHODOLOGY HUBS");
      rootG.append("text")
        .attr("x", width * 0.80).attr("y", 22)
        .attr("text-anchor", "middle").attr("font-size", 11).attr("font-weight", 600)
        .attr("letter-spacing", "0.06em").attr("fill", "#5f6368")
        .text("RESEARCH TOPIC & SHOCK HUBS");
    }

    // Labels for key highly cited papers in study mode (hubs already wear pill labels)
    const topCitedSet = new Set(
      state.view === "bipartite" ? [] :
      nodes.slice()
        .sort((a, b) => (b.internal_citations || 0) - (a.internal_citations || 0))
        .slice(0, 12)
        .filter(d => (d.internal_citations || 0) >= 5)
        .map(d => d.id)
    );

    const labelSel = rootG.append("g")
      .attr("class", "rl-labels")
      .selectAll("text")
      .data(nodes.filter(d => topCitedSet.has(d.id)))
      .join("text")
      .attr("x", d => d.x)
      .attr("y", d => d.y - nodeRadius(d) - 4)
      .attr("text-anchor", "middle")
      .attr("font-family", "var(--sans)")
      .attr("font-size", 10.5)
      .attr("font-weight", 500)
      .attr("fill", "#1f1f1f")
      .attr("paint-order", "stroke")
      .attr("stroke", "#ffffff")
      .attr("stroke-width", 3.2)
      .attr("stroke-linejoin", "round")
      .style("pointer-events", "none")
      .text(d => shortName(d));

    // Drag support
    const drag = d3.drag()
      .on("start", (evt, d) => {
        d.fx = d.x;
        d.fy = d.y;
      })
      .on("drag", (evt, d) => {
        d.x = d.fx = evt.x;
        d.y = d.fy = evt.y;
        nodeG.filter(n => n.id === d.id).attr("transform", `translate(${d.x},${d.y})`);
        labelSel.filter(n => n.id === d.id).attr("x", d.x).attr("y", d.y - nodeRadius(d) - 4);
        linkSel.filter(l => l.source.id === d.id).attr("x1", d.x).attr("y1", d.y);
        linkSel.filter(l => l.target.id === d.id).attr("x2", d.x).attr("y2", d.y);
      })
      .on("end", (evt, d) => {
        d.fx = null;
        d.fy = null;
      });
    nodeG.call(drag);

    // Highlight helper (search + hover + pinned selection)
    function applyHighlight(hoverId = null) {
      const q = state.search.trim().toLowerCase();
      const focusId = hoverId || state.selectedId;
      const focusNeighbors = focusId && adj.has(focusId) ? adj.get(focusId) : null;

      nodeG.attr("opacity", d => {
        if (q) {
          const hay = `${d.title || ""} ${d.authors || ""} ${(d.keywords || []).join(" ")}`.toLowerCase();
          if (!hay.includes(q)) return 0.14;
          return 1;
        }
        if (focusNeighbors) return focusNeighbors.has(d.id) ? 1 : 0.14;
        return 1;
      });

      nodeG.selectAll("circle, polygon, rect")
        .attr("stroke-width", d => d.id === state.selectedId ? 2.6 : (d.track === "T2" || d.track === "HUB" ? 1.25 : 0.9))
        .attr("stroke", d => d.id === state.selectedId ? "#0b57d0" : "#4a4a4a");

      linkSel.attr("stroke-opacity", l => {
        const base = (LAYER_STYLE[l.layer] || LAYER_STYLE.citation).opacity;
        if (q) return 0.08;
        if (focusId) {
          const hit = l.source.id === focusId || l.target.id === focusId;
          return hit ? Math.min(0.95, base + 0.45) : 0.04;
        }
        return base;
      });

      labelSel.attr("opacity", d => {
        if (focusNeighbors) return focusNeighbors.has(d.id) ? 1 : 0.15;
        return 0.95;
      });
    }

    nodeG
      .on("mouseenter", (evt, d) => {
        applyHighlight(d.id);
        const sub = d.track === "HUB"
          ? `${d.count} linked studies`
          : `${TRACK_NAME[d.track]} · ${d.year || "n.d."} · ${d.internal_citations || 0} in-Obs citations`;
        showTip(evt, `<strong>${esc(d.title)}</strong><div class="tt-sub">${esc(sub)}</div>`);
      })
      .on("mousemove", moveTip)
      .on("mouseleave", () => {
        hideTip();
        applyHighlight(null);
      })
      .on("click", (evt, d) => {
        evt.stopPropagation();
        state.selectedId = d.id;
        applyHighlight(null);
        renderInspector(d, edgeByNode.get(d.id) || []);
      });

    // Save highlight updater for search & table clicks
    state._applyHighlight = applyHighlight;
    state._edgeByNode = edgeByNode;
    state._nodesRendered = nodes;

    if (state.selectedId) {
      const selNode = nodes.find(n => n.id === state.selectedId);
      if (selNode) {
        applyHighlight(null);
        renderInspector(selNode, edgeByNode.get(selNode.id) || []);
      } else {
        renderInspector(null);
      }
    } else {
      applyHighlight(null);
      renderInspector(null);
    }
  }

  function renderInspector(node, edges = []) {
    const box = $("#rl-inspector");
    if (!box) return;

    if (!node) {
      // Default overview + quick-jump hubs
      const topHubs = state.data.nodes
        .slice()
        .sort((a, b) => (b.internal_citations || 0) - (a.internal_citations || 0))
        .slice(0, 6);
      box.innerHTML = `
        <div>
          <span class="rl-track-pill T2">Interactive explorer</span>
          <h3 class="rl-ins-title" style="margin-top:8px">Click any node to inspect</h3>
          <p class="rl-ins-meta" style="margin-top:6px">Hover a study or Track 2 measure to isolate its connections. Drag nodes to rearrange, or toggle edge layers above to compare citations against IDF-weighted methodology and research-question clusters.</p>
        </div>
        <div class="rl-ins-sec">
          <h4>Jump to a key hub</h4>
          <ul class="rl-nb-list">
            ${topHubs.map(h => `
              <li data-jump="${esc(h.id)}">
                <span class="rl-track-pill ${h.track}" style="margin-right:4px">${h.track}</span>
                ${esc(shortName(h))} <span class="muted">(${h.internal_citations} cites)</span>
              </li>`).join("")}
          </ul>
        </div>
      `;
      $$("[data-jump]", box).forEach(el => {
        el.addEventListener("click", () => focusNodeById(el.dataset.jump));
      });
      return;
    }

    if (node.track === "HUB") {
      const connected = edges.map(e => state.nodeById.get(e.source.id || e.source)).filter(Boolean);
      box.innerHTML = `
        <div>
          <span class="rl-track-pill HUB">${esc(node.authors)}</span>
          <h3 class="rl-ins-title" style="margin-top:8px">${esc(node.title)}</h3>
          <div class="rl-ins-meta" style="margin-top:4px">${connected.length} connected studies in current filter</div>
        </div>
        <div class="rl-ins-sec">
          <h4>Connected studies (showing up to 15)</h4>
          <ul class="rl-nb-list">
            ${connected.slice(0, 15).map(n => `
              <li data-jump="${esc(n.id)}">
                <span class="rl-track-pill ${n.track}" style="margin-right:4px">${n.track}</span>
                ${esc(shortName(n))} — ${esc((n.title || "").slice(0, 62))}${n.title && n.title.length > 62 ? "…" : ""}
              </li>`).join("")}
          </ul>
        </div>
      `;
      $$("[data-jump]", box).forEach(el => {
        el.addEventListener("click", () => {
          state.view = "study";
          syncViewButtons();
          state.selectedId = el.dataset.jump;
          renderNetwork();
        });
      });
      return;
    }

    // Group connected neighbors by layer
    const grouped = {};
    for (const e of edges) {
      const sId = e.source.id || e.source;
      const tId = e.target.id || e.target;
      const otherId = sId === node.id ? tId : sId;
      const other = state.nodeById.get(otherId);
      if (!other) continue;
      if (!grouped[e.layer]) grouped[e.layer] = [];
      grouped[e.layer].push({ other, shared: e.shared || [], direction: sId === node.id ? "out" : "in" });
    }

    const metaBits = [];
    if (node.design) metaBits.push(`Design: ${cleanLabel(node.design)}`);
    if (node.id_strategy && node.id_strategy !== "none") metaBits.push(`ID: ${cleanLabel(node.id_strategy)}`);
    if (node.focus_topic && node.focus_topic !== "other") metaBits.push(`Topic: ${cleanLabel(node.focus_topic)}`);
    if (node.shock_event && node.shock_event !== "none") metaBits.push(`Shock: ${cleanLabel(node.shock_event)}`);

    const kws = (node.keywords || []).slice(0, 8);
    const linkHtml = node.url
      ? `<a href="${esc(node.url)}" style="font-weight:500">Open in Observatory →</a>`
      : "";
    const doiHtml = node.doi
      ? `<a href="https://doi.org/${esc(node.doi)}" target="_blank" rel="noopener" style="margin-left:10px">DOI ↗</a>`
      : "";

    let nbHtml = "";
    for (const layer of ["uses_measure", "citation", "methodology", "research_question", "bipartite"]) {
      const items = grouped[layer];
      if (!items || !items.length) continue;
      const lbl = (LAYER_STYLE[layer] || { label: layer }).label;
      nbHtml += `
        <div class="rl-ins-sec">
          <h4>${esc(lbl)} (${items.length})</h4>
          <ul class="rl-nb-list">
            ${items.slice(0, 8).map(it => `
              <li data-jump="${esc(it.other.id)}">
                <span class="rl-track-pill ${it.other.track}" style="margin-right:4px">${it.other.track}</span>
                ${esc(shortName(it.other))} — ${esc((it.other.title || "").slice(0, 56))}${it.other.title && it.other.title.length > 56 ? "…" : ""}
              </li>`).join("")}
          </ul>
        </div>`;
    }

    box.innerHTML = `
      <div>
        <span class="rl-track-pill ${node.track}">${esc(TRACK_NAME[node.track])}</span>
        <h3 class="rl-ins-title" style="margin-top:8px">${esc(node.title)}</h3>
        <div class="rl-ins-meta" style="margin-top:4px">${esc(node.authors || "Unknown authors")}${node.year ? ` · ${node.year}` : ""}</div>
        <div class="rl-ins-meta" style="margin-top:4px">
          <strong>${node.internal_citations || 0}</strong> in-Observatory citations
          ${node.cited_by_count != null ? ` · <strong>${Number(node.cited_by_count).toLocaleString()}</strong> total (OpenAlex)` : ""}
        </div>
        ${metaBits.length ? `<div class="rl-tags" style="margin-top:8px">${metaBits.map(b => `<span class="rl-tag">${esc(b)}</span>`).join("")}</div>` : ""}
        <div style="margin-top:10px;font-size:12.5px">${linkHtml}${doiHtml}</div>
      </div>
      ${kws.length ? `
        <div class="rl-ins-sec">
          <h4>OpenAlex keywords</h4>
          <div class="rl-tags">${kws.map(k => `<span class="rl-tag">${esc(k)}</span>`).join("")}</div>
        </div>` : ""}
      ${nbHtml || `<div class="rl-ins-sec"><p class="rl-ins-meta">No edges in the currently active layers. Try toggling <em>Shared methodology</em> or <em>Shared question</em> above.</p></div>`}
    `;

    $$("[data-jump]", box).forEach(el => {
      el.addEventListener("click", () => focusNodeById(el.dataset.jump));
    });
  }

  function focusNodeById(id) {
    if (state.view !== "study") {
      state.view = "study";
      syncViewButtons();
    }
    if (state.trackFilter !== "ALL") {
      const target = state.nodeById.get(id);
      if (target && target.track !== state.trackFilter) {
        state.trackFilter = "ALL";
        $$("#rl-track-filter .seg").forEach(b => b.classList.toggle("on", b.dataset.track === "ALL"));
      }
    }
    state.selectedId = id;
    renderNetwork();
  }

  function syncViewButtons() {
    $$("#rl-view-toggle .seg").forEach(b => b.classList.toggle("on", b.dataset.view === state.view));
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // SECTION 02: KEYWORD EMERGENCE (TRAJECTORIES + FRONTIER RADAR)
  // ═══════════════════════════════════════════════════════════════════════════

  function getDefaultPinned(poolKey) {
    const concepts = state.data.keywords[poolKey].concepts;
    const set = new Set();
    // Pick top 3 fastest-growing with total >= 5, plus ChatGPT and LLMs / GenAI as maturing anchors
    concepts
      .filter(c => c.total >= 5)
      .slice()
      .sort((a, b) => b.growth_ratio - a.growth_ratio)
      .slice(0, 3)
      .forEach(c => set.add(c.name));
    ["ChatGPT", "LLMs / GenAI", "Productivity / performance"].forEach(anchor => {
      if (concepts.some(c => c.name === anchor) && set.size < 5) set.add(anchor);
    });
    return set;
  }

  function renderKeywords() {
    const poolData = state.data.keywords[state.pool];
    if (!state.pinnedConcepts[state.pool]) {
      state.pinnedConcepts[state.pool] = getDefaultPinned(state.pool);
    }
    const pinned = state.pinnedConcepts[state.pool];
    const concepts = poolData.concepts;
    const years = poolData.years;

    // Color assignment per concept
    const colorOf = new Map();
    concepts.forEach((c, i) => colorOf.set(c.name, PALETTE[i % PALETTE.length]));

    // Update subtitle & caption
    const subEl = $("#rl-traj-sub");
    if (subEl) subEl.textContent = `(${years[0]}–${years[years.length - 1]} · n=${poolData.total_docs.toLocaleString()})`;
    const capEl = $("#rl-traj-cap");
    if (capEl) {
      capEl.textContent = state.metric === "rca"
        ? "Click any concept chip below to compare trajectories. Dashed line marks RCA = 1.0 (corpus average; > 1.0 = over-represented in that year)."
        : "Click any concept chip below to compare trajectories. Y-axis shows percentage of papers mentioning each concept in that year.";
    }

    // Render concept chips
    const chipsEl = $("#rl-concept-chips");
    chipsEl.innerHTML = concepts.map(c => {
      const on = pinned.has(c.name);
      const col = colorOf.get(c.name);
      return `<button class="rl-cchip ${on ? "on" : ""}" data-concept="${esc(c.name)}">
        <span style="display:inline-block;width:8px;height:8px;border-radius:50%;background:${col};border:1px solid #4a4a4a"></span>
        ${esc(c.name)} <span class="muted">(${c.total})</span>
      </button>`;
    }).join("");
    $$(".rl-cchip", chipsEl).forEach(btn => {
      btn.addEventListener("click", () => {
        const name = btn.dataset.concept;
        if (pinned.has(name) && pinned.size > 1) pinned.delete(name);
        else pinned.add(name);
        renderKeywords();
      });
    });

    // ── 2A. Trajectory line chart ──
    const svg = d3.select("#rl-traj-svg");
    svg.selectAll("*").remove();
    const W = 540, H = 310;
    const margin = { top: 18, right: 148, bottom: 32, left: 44 };
    const iw = W - margin.left - margin.right;
    const ih = H - margin.top - margin.bottom;
    const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);

    const active = concepts.filter(c => pinned.has(c.name));
    const vals = active.flatMap(c => years.map(y => c[state.metric][y] || 0));
    const yMax = Math.max(state.metric === "rca" ? 1.8 : 10, (d3.max(vals) || 1) * 1.12);

    const x = d3.scalePoint().domain(years).range([0, iw]).padding(0.15);
    const y = d3.scaleLinear().domain([0, yMax]).nice().range([ih, 0]);

    // Gridlines
    g.append("g")
      .selectAll("line")
      .data(y.ticks(5))
      .join("line")
      .attr("x1", 0).attr("x2", iw)
      .attr("y1", d => y(d)).attr("y2", d => y(d))
      .attr("stroke", "#ececec");

    // RCA = 1.0 reference line
    if (state.metric === "rca") {
      g.append("line")
        .attr("x1", 0).attr("x2", iw)
        .attr("y1", y(1)).attr("y2", y(1))
        .attr("stroke", "#4a4a4a")
        .attr("stroke-dasharray", "4,3")
        .attr("stroke-width", 1.1);
      g.append("text")
        .attr("x", 4).attr("y", y(1) - 5)
        .attr("font-size", 10.5)
        .attr("fill", "#5f6368")
        .text("RCA = 1.0 (avg)");
    }

    // Axes
    g.append("g")
      .attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x).tickSize(0).tickPadding(10))
      .call(s => s.select(".domain").attr("stroke", "#dadce0"))
      .selectAll("text").attr("font-size", 11.5).attr("fill", "#5f6368");

    g.append("g")
      .call(d3.axisLeft(y).ticks(5).tickSize(0).tickPadding(8)
        .tickFormat(d => state.metric === "rca" ? d.toFixed(1) + "×" : d + "%"))
      .call(s => s.select(".domain").remove())
      .selectAll("text").attr("font-size", 11).attr("fill", "#5f6368");

    const lineGen = d3.line()
      .x(d => x(d.year))
      .y(d => y(d.val))
      .curve(d3.curveMonotoneX);

    // Draw lines + end-label positions
    const endLabels = [];
    active.forEach(c => {
      const col = colorOf.get(c.name);
      const pts = years.map(yr => ({
        year: yr,
        val: c[state.metric][yr] || 0,
        count: c.counts[yr] || 0,
        share: c.shares[yr] || 0,
        rca: c.rca[yr] || 0
      }));
      g.append("path")
        .datum(pts)
        .attr("fill", "none")
        .attr("stroke", col)
        .attr("stroke-width", 2.4)
        .attr("d", lineGen);

      g.selectAll(null)
        .data(pts)
        .join("circle")
        .attr("cx", d => x(d.year))
        .attr("cy", d => y(d.val))
        .attr("r", 4)
        .attr("fill", col)
        .attr("stroke", "#2f2f2f")
        .attr("stroke-width", 1)
        .style("cursor", "pointer")
        .on("mouseenter", (evt, d) => {
          showTip(evt, `<strong>${esc(c.name)} (${d.year})</strong>
            <div>${d.count} papers · ${d.share.toFixed(1)}% of year</div>
            <div class="tt-sub">RCA: ${d.rca.toFixed(2)}× · 2025–26 growth: ${c.growth_ratio.toFixed(2)}×</div>`);
        })
        .on("mousemove", moveTip)
        .on("mouseleave", hideTip);

      const last = pts[pts.length - 1];
      endLabels.push({ name: c.name, y: y(last.val), col, growth: c.growth_ratio });
    });

    // Simple vertical collision resolution for end-of-line labels
    endLabels.sort((a, b) => a.y - b.y);
    const minGap = 15;
    for (let i = 1; i < endLabels.length; i++) {
      if (endLabels[i].y - endLabels[i - 1].y < minGap) {
        endLabels[i].y = endLabels[i - 1].y + minGap;
      }
    }
    endLabels.forEach(lb => {
      g.append("text")
        .attr("x", iw + 8)
        .attr("y", Math.min(ih - 2, Math.max(10, lb.y + 4)))
        .attr("font-size", 11)
        .attr("font-weight", 500)
        .attr("fill", "#1f1f1f")
        .text(lb.name.length > 22 ? lb.name.slice(0, 21) + "…" : lb.name);
    });

    // ── 2B. Frontier Radar (Centrality vs Growth Quadrant) ──
    renderFrontierRadar(poolData);
  }

  function renderFrontierRadar(poolData) {
    const svg = d3.select("#rl-radar-svg");
    svg.selectAll("*").remove();
    const W = 500, H = 350;
    const margin = { top: 24, right: 24, bottom: 42, left: 50 };
    const iw = W - margin.left - margin.right;
    const ih = H - margin.top - margin.bottom;
    const g = svg.append("g").attr("transform", `translate(${margin.left},${margin.top})`);

    const concepts = poolData.concepts;
    const maxCent = Math.max(0.5, d3.max(concepts, d => d.centrality) || 1);
    const medCent = d3.median(concepts, d => d.centrality) || 0.15;

    const minG = Math.min(0.3, d3.min(concepts, d => Math.max(0.15, d.growth_ratio)) || 0.3);
    const maxG = Math.max(3.5, (d3.max(concepts, d => d.growth_ratio) || 4) * 1.18);

    const x = d3.scaleLinear().domain([-0.03, maxCent * 1.08]).range([0, iw]);
    const y = d3.scaleLog().domain([Math.max(0.15, minG * 0.85), maxG]).range([ih, 0]);
    const r = d3.scaleSqrt().domain([1, d3.max(concepts, d => d.total) || 100]).range([5, 19]);

    // Subtle quadrant shading
    const mx = x(medCent);
    const my = y(1.0);
    g.append("rect")
      .attr("x", 0).attr("y", 0).attr("width", Math.max(0, mx)).attr("height", Math.max(0, my))
      .attr("fill", tok("--pink", "#f6e1e9")).attr("opacity", 0.25);
    g.append("rect")
      .attr("x", mx).attr("y", 0).attr("width", Math.max(0, iw - mx)).attr("height", Math.max(0, my))
      .attr("fill", tok("--blue", "#c1e2ff")).attr("opacity", 0.22);

    // Quadrant dividers
    g.append("line")
      .attr("x1", 0).attr("x2", iw).attr("y1", my).attr("y2", my)
      .attr("stroke", "#4a4a4a").attr("stroke-dasharray", "4,3").attr("stroke-width", 1);
    g.append("line")
      .attr("x1", mx).attr("x2", mx).attr("y1", 0).attr("y2", ih)
      .attr("stroke", "#9aa0a6").attr("stroke-dasharray", "3,3").attr("stroke-width", 1);

    // Quadrant labels
    const qLabels = [
      { x: 6,      y: 13,     anchor: "start", text: "EMERGING FRONTIER" },
      { x: iw - 6, y: 13,     anchor: "end",   text: "RISING CORE" },
      { x: 6,      y: ih - 6, anchor: "start", text: "NICHE / SPECIALIZED" },
      { x: iw - 6, y: ih - 6, anchor: "end",   text: "MATURE / SATURATING" }
    ];
    qLabels.forEach(q => {
      g.append("text")
        .attr("x", q.x).attr("y", q.y)
        .attr("text-anchor", q.anchor)
        .attr("font-size", 9.5)
        .attr("font-weight", 600)
        .attr("letter-spacing", "0.05em")
        .attr("fill", "#5f6368")
        .text(q.text);
    });

    // Axes
    g.append("g")
      .attr("transform", `translate(0,${ih})`)
      .call(d3.axisBottom(x).ticks(5).tickSize(0).tickPadding(8))
      .call(s => s.select(".domain").attr("stroke", "#dadce0"))
      .selectAll("text").attr("font-size", 11).attr("fill", "#5f6368");

    g.append("g")
      .call(d3.axisLeft(y).tickValues([0.25, 0.5, 1, 2, 4, 6].filter(v => v >= y.domain()[0] && v <= y.domain()[1]))
        .tickSize(0).tickPadding(8).tickFormat(d => d + "×"))
      .call(s => s.select(".domain").attr("stroke", "#dadce0"))
      .selectAll("text").attr("font-size", 11).attr("fill", "#5f6368");

    g.append("text")
      .attr("x", iw / 2).attr("y", ih + 34)
      .attr("text-anchor", "middle").attr("font-size", 11.5).attr("fill", "#5f6368")
      .text("Co-occurrence centrality →");
    g.append("text")
      .attr("transform", "rotate(-90)")
      .attr("x", -ih / 2).attr("y", -36)
      .attr("text-anchor", "middle").attr("font-size", 11.5).attr("fill", "#5f6368")
      .text("2025–26 vs. 2023–24 growth (log) →");

    // Bubbles (dark thick ring highlights concepts currently pinned on the left timeline)
    const pinnedSet = state.pinnedConcepts[state.pool] || new Set();
    g.selectAll("circle")
      .data(concepts)
      .join("circle")
      .attr("cx", d => x(d.centrality))
      .attr("cy", d => y(Math.max(0.16, d.growth_ratio)))
      .attr("r", d => r(d.total))
      .attr("fill", d => CAT_COLOR[d.category] || "#bdbdbd")
      .attr("fill-opacity", d => pinnedSet.has(d.name) ? 0.94 : 0.72)
      .attr("stroke", d => pinnedSet.has(d.name) ? "#1f1f1f" : "#5f6368")
      .attr("stroke-width", d => pinnedSet.has(d.name) ? 2.4 : 1.0)
      .style("cursor", "pointer")
      .on("mouseenter", (evt, d) => {
        showTip(evt, `<strong>${esc(d.name)}</strong>
          <div>Category: ${esc(d.category)} · <b>${d.total}</b> papers</div>
          <div class="tt-sub">Growth ratio: ${d.growth_ratio.toFixed(2)}× · Centrality: ${d.centrality.toFixed(2)}</div>
          <div class="tt-sub">2026 RCA: ${(d.rca["2026"] || 0).toFixed(2)}× (${(d.shares["2026"] || 0).toFixed(1)}%)</div>`);
      })
      .on("mousemove", moveTip)
      .on("mouseleave", hideTip)
      .on("click", (_, d) => {
        const pinned = state.pinnedConcepts[state.pool];
        if (pinned) {
          pinned.add(d.name);
          renderKeywords();
        }
      });

    // Label top notable concepts cleanly (highest growth, highest centrality, ChatGPT)
    const notable = new Set();
    concepts.slice().sort((a, b) => b.growth_ratio - a.growth_ratio).slice(0, 4).forEach(c => notable.add(c.name));
    concepts.slice().sort((a, b) => b.centrality - a.centrality).slice(0, 4).forEach(c => notable.add(c.name));
    ["ChatGPT", "AI agents / agentic AI", "Entry-level / junior", "Reasoning / multi-agent"].forEach(n => notable.add(n));

    const labelNodes = concepts.filter(c => notable.has(c.name)).map(c => ({
      name: c.name,
      x: x(c.centrality),
      y: y(Math.max(0.16, c.growth_ratio)) - r(c.total) - 4,
      right: x(c.centrality) > iw * 0.72
    }));

    // Basic vertical nudge to avoid label overlap
    labelNodes.sort((a, b) => a.y - b.y);
    for (let i = 1; i < labelNodes.length; i++) {
      if (Math.abs(labelNodes[i].x - labelNodes[i - 1].x) < 95 && labelNodes[i].y - labelNodes[i - 1].y < 13) {
        labelNodes[i].y = labelNodes[i - 1].y + 13;
      }
    }

    labelNodes.forEach(lb => {
      g.append("text")
        .attr("x", lb.x)
        .attr("y", Math.max(12, Math.min(ih - 4, lb.y)))
        .attr("text-anchor", lb.right ? "end" : (lb.x < 60 ? "start" : "middle"))
        .attr("font-size", 10.5)
        .attr("font-weight", 500)
        .attr("fill", "#1f1f1f")
        .attr("paint-order", "stroke")
        .attr("stroke", "#ffffff")
        .attr("stroke-width", 3)
        .style("pointer-events", "none")
        .text(lb.name.split(" / ")[0]);
    });

    // Category legend
    const legEl = $("#rl-radar-legend");
    if (legEl) {
      legEl.innerHTML = Object.entries(CAT_COLOR).map(([cat, col]) =>
        `<span style="display:inline-flex;align-items:center;gap:5px;margin-right:12px">
          <span style="width:9px;height:9px;border-radius:50%;background:${col};border:1px solid #4a4a4a;display:inline-block"></span>${esc(cat)}
        </span>`
      ).join("");
    }
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // SECTION 03: CITATION HUBS & T2 BRIDGE TABLES
  // ═══════════════════════════════════════════════════════════════════════════

  function renderHubTables() {
    const data = state.data;

    // 1. Most-cited works inside the Observatory
    const topCited = data.nodes
      .slice()
      .sort((a, b) => (b.internal_citations || 0) - (a.internal_citations || 0))
      .slice(0, 12);

    const citedTbody = $("#rl-top-cited tbody");
    citedTbody.innerHTML = topCited.map(n => `
      <tr data-jump="${esc(n.id)}">
        <td><span class="rl-track-pill ${n.track}">${n.track}</span></td>
        <td>
          <div style="font-weight:500;color:var(--ink)">${esc(shortName(n))}</div>
          <div class="meta" style="font-size:12px">${esc((n.title || "").slice(0, 68))}${n.title && n.title.length > 68 ? "…" : ""}</div>
        </td>
        <td class="rl-num"><strong>${n.internal_citations || 0}</strong></td>
        <td class="rl-num muted">${n.cited_by_count != null ? Number(n.cited_by_count).toLocaleString() : "—"}</td>
      </tr>
    `).join("");

    // 2. Track 2 measures bridging to Track 3
    const t3UseCounts = new Map();
    for (const e of (data.edges.uses_measure || [])) {
      t3UseCounts.set(e.target, (t3UseCounts.get(e.target) || 0) + 1);
    }
    const t2Nodes = data.nodes
      .filter(n => n.track === "T2")
      .map(n => ({ ...n, t3_uses: t3UseCounts.get(n.id) || 0 }))
      .sort((a, b) => (b.t3_uses - a.t3_uses) || ((b.internal_citations || 0) - (a.internal_citations || 0)))
      .slice(0, 12);

    const bridgeTbody = $("#rl-top-bridges tbody");
    bridgeTbody.innerHTML = t2Nodes.map(n => `
      <tr data-jump="${esc(n.id)}">
        <td>
          <div style="font-weight:500;color:var(--ink)">${esc(n.title)}</div>
          <div class="meta" style="font-size:12px">${esc(cleanLabel(n.design || ""))}</div>
        </td>
        <td class="rl-num"><strong>${n.t3_uses}</strong></td>
        <td class="rl-num muted">${n.internal_citations || 0}</td>
        <td><a href="${esc(n.url || "adoption.html")}" onclick="event.stopPropagation()">View →</a></td>
      </tr>
    `).join("");

    // Clicking any row locates the node in Section 01
    $$("#hubs-sec tr[data-jump]").forEach(tr => {
      tr.addEventListener("click", () => {
        focusNodeById(tr.dataset.jump);
        $("#network-sec").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // WIRE CONTROLS & INIT
  // ═══════════════════════════════════════════════════════════════════════════

  function wireControls() {
    // View toggle
    $$("#rl-view-toggle .seg").forEach(btn => {
      btn.addEventListener("click", () => {
        state.view = btn.dataset.view;
        syncViewButtons();
        state.selectedId = null;
        renderNetwork();
      });
    });

    // Edge layer toggles
    $$("#rl-layer-toggles .rl-layer-btn").forEach(btn => {
      btn.addEventListener("click", () => {
        const layer = btn.dataset.layer;
        if (state.layers.has(layer)) {
          if (state.layers.size > 1) state.layers.delete(layer);
        } else {
          state.layers.add(layer);
        }
        btn.classList.toggle("on", state.layers.has(layer));
        renderNetwork();
      });
    });

    // Track filter
    $$("#rl-track-filter .seg").forEach(btn => {
      btn.addEventListener("click", () => {
        state.trackFilter = btn.dataset.track;
        $$("#rl-track-filter .seg").forEach(b => b.classList.toggle("on", b === btn));
        renderNetwork();
      });
    });

    // Hide unconnected toggle
    const isoBtn = $("#rl-hide-isolated");
    if (isoBtn) {
      isoBtn.addEventListener("click", () => {
        state.hideIsolated = !state.hideIsolated;
        isoBtn.classList.toggle("on", state.hideIsolated);
        renderNetwork();
      });
    }

    // Search
    const searchEl = $("#rl-search");
    if (searchEl) {
      searchEl.addEventListener("input", () => {
        state.search = searchEl.value;
        if (state._applyHighlight) state._applyHighlight(null);
      });
    }

    // Zoom buttons
    $("#rl-zoom-in")?.addEventListener("click", () => {
      if (state.svg && state.zoom) state.svg.transition().duration(200).call(state.zoom.scaleBy, 1.35);
    });
    $("#rl-zoom-out")?.addEventListener("click", () => {
      if (state.svg && state.zoom) state.svg.transition().duration(200).call(state.zoom.scaleBy, 0.74);
    });
    $("#rl-zoom-reset")?.addEventListener("click", () => renderNetwork());

    // Keyword pool & metric toggles
    $$("#rl-pool-toggle .seg").forEach(btn => {
      btn.addEventListener("click", () => {
        state.pool = btn.dataset.pool;
        $$("#rl-pool-toggle .seg").forEach(b => b.classList.toggle("on", b === btn));
        renderKeywords();
      });
    });
    $$("#rl-metric-toggle .seg").forEach(btn => {
      btn.addEventListener("click", () => {
        state.metric = btn.dataset.metric;
        $$("#rl-metric-toggle .seg").forEach(b => b.classList.toggle("on", b === btn));
        renderKeywords();
      });
    });
  }

  async function init() {
    try {
      const res = await fetch(DATA_URL);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      state.data = data;
      data.nodes.forEach(n => state.nodeById.set(n.id, n));

      hydrateMeta(data);
      wireControls();
      renderNetwork();
      renderKeywords();
      renderHubTables();
    } catch (err) {
      console.error("Failed to load Research Landscape data:", err);
      const ins = $("#rl-inspector");
      if (ins) ins.innerHTML = `<p style="color:#b00020">Could not load landscape data (${esc(err.message)}).</p>`;
    }
  }

  init();
})();
