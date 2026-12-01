// query.js — the figure of the Exploratory tab (2 Dec 2026): the result of a query, drawn from a short chart description.
// The service (explore_service/) returns columns, rows and { type: bar | dots | line | table, x, y, series, y_format };
// this module draws that in the dashboard's style (the same axes, grid, marks, legend and table as the other figures, from
// css/style.css) and nothing else: it computes no number. Every mark knows the estimates behind its row (row_evidence), so
// a click can show them in the evidence list.
import { esc, svgIn, widthOf } from "../../lib/metalens-dash.js";

const d3 = window.d3;
// the three directions wear the colours they have in the direction figure; other series take the pastel slots in order
const DIRECTION = { better: "var(--c1d)", worse: "var(--c5d)", "no clear or mixed": "var(--grey)", "no clear effect": "var(--grey)", "no test": "var(--line)" };
const SLOTS = ["var(--c1d)", "var(--c3d)", "var(--c4d)", "var(--c2d)", "var(--c6d)", "var(--c7d)", "var(--c8d)", "var(--c9d)", "var(--c5d)"];
const plain = (v) => String(v ?? "—").replace(/_/g, " ");

function tooltip() {
  let tip = document.querySelector("body > .ml-tip.q-tip");
  if (!tip) { tip = document.createElement("div"); tip.className = "ml-tip q-tip"; tip.hidden = true; document.body.appendChild(tip); }
  return {
    show(ev, html) { tip.innerHTML = html; tip.hidden = false; const r = tip.getBoundingClientRect(), x = Math.min(window.innerWidth - r.width - 12, ev.clientX + 14), y = ev.clientY + 16 + r.height > window.innerHeight ? ev.clientY - r.height - 12 : ev.clientY + 16; tip.style.left = `${Math.max(8, x)}px`; tip.style.top = `${Math.max(8, y)}px`; },
    hide() { tip.hidden = true; },
  };
}

// data: the service's answer; onPick(rowIndex): a mark was clicked. Returns nothing; draws into root.
export function drawQuery(root, data, onPick) {
  const { chart, columns, rows, display } = data, names = columns.map((c) => c.name);
  const xi = names.indexOf(chart.x), yi = names.indexOf(chart.y), si = chart.series ? names.indexOf(chart.series) : -1;
  root.innerHTML = "";
  const h = document.createElement("h3"); h.textContent = data.title || "Result"; root.appendChild(h);
  const body = document.createElement("div"); body.className = "body"; root.appendChild(body);
  const tip = tooltip();
  const rowHtml = (k) => `<div class="ml-title">${esc(xi >= 0 ? plain(display[k][xi]) : "")}${si >= 0 ? ` · ${esc(plain(display[k][si]))}` : ""}</div>`
    + columns.map((c, j) => (j === xi || j === si ? "" : `<div><span class="ml-k">${esc(c.label)}</span> <b>${esc(display[k][j])}</b></div>`)).join("")
    + (data.row_evidence && data.row_evidence[k] && data.row_evidence[k].length ? `<div class="ml-hint">${data.row_evidence[k].length} estimate${data.row_evidence[k].length === 1 ? "" : "s"} behind this · click to list them</div>` : "");
  const wire = (sel) => sel.attr("tabindex", 0).attr("role", "img").classed("ml-mark", true)
    .on("mousemove", (ev, d) => tip.show(ev, rowHtml(d.k))).on("mouseleave", () => tip.hide()).on("blur", () => tip.hide())
    .on("click", (ev, d) => { tip.hide(); if (onPick) onPick(d.k); }).on("keydown", (ev, d) => { if (ev.key === "Enter" && onPick) onPick(d.k); });
  const fmtY = (v) => (chart.y_format === "percent" ? `${v > 0 ? "+" : ""}${d3.format("~r")(v)}%` : chart.y_format === "share" ? `${d3.format("~r")(v)}%` : d3.format(",~r")(v));
  const items = rows.map((r, k) => ({ k, x: xi >= 0 ? r[xi] : null, y: yi >= 0 ? r[yi] : null, s: si >= 0 ? r[si] : null })).filter((d) => chart.type === "table" || (d.y != null && Number.isFinite(d.y)));

  if (chart.type !== "table" && items.length) {
    const W = Math.min(900, widthOf(body)), cats = [...new Set(items.map((d) => d.x))], series = si >= 0 ? [...new Set(items.map((d) => d.s))] : [];
    const colourOf = (s) => DIRECTION[plain(s)] || SLOTS[series.indexOf(s) % SLOTS.length];
    if (series.length) { const lg = document.createElement("div"); lg.className = "legend"; lg.innerHTML = series.map((s) => `<span><span class="sw" style="background:${colourOf(s)}"></span>${esc(plain(s))}</span>`).join(""); body.appendChild(lg); }
    if (chart.type === "line") {
      const left = 56, right = 24, top = 14, bottom = 44, H = 320, svg = svgIn(body, W, H, data.title);
      const numeric = cats.every((c) => typeof c === "number");
      const x = numeric ? d3.scaleLinear().domain(d3.extent(cats)).range([left, W - right]) : d3.scalePoint().domain(cats).range([left, W - right]).padding(0.4);
      const ys = items.map((d) => d.y), y = d3.scaleLinear().domain([Math.min(0, d3.min(ys)), Math.max(chart.y_format === "share" ? 100 : 0, d3.max(ys))]).nice().range([H - bottom, top]);
      svg.append("g").attr("class", "grid").selectAll("line").data(y.ticks(5)).join("line").attr("x1", left).attr("x2", W - right).attr("y1", (t) => y(t)).attr("y2", (t) => y(t));
      svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(numeric ? d3.axisBottom(x).tickValues(cats).tickFormat(d3.format("d")).tickSize(4) : d3.axisBottom(x).tickSize(4));
      svg.append("g").attr("class", "axis").attr("transform", `translate(${left},0)`).call(d3.axisLeft(y).ticks(5).tickFormat(fmtY).tickSize(4));
      svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 6).attr("text-anchor", "end").text(`${chart.x_label} →`);
      svg.append("text").attr("class", "axistitle").attr("x", 6).attr("y", 10).text(chart.y_label);
      for (const s of series.length ? series : [null]) {
        const pts = items.filter((d) => d.s === s).sort((a, b) => d3.ascending(a.x, b.x));
        svg.append("path").attr("fill", "none").attr("stroke", s === null ? "var(--stroke)" : colourOf(s)).attr("stroke-width", 1.6).attr("d", d3.line().x((d) => x(d.x)).y((d) => y(d.y))(pts));
      }
      wire(svg.append("g").selectAll("circle").data(items).join("circle").attr("class", "mark").attr("cx", (d) => x(d.x)).attr("cy", (d) => y(d.y)).attr("r", 6).attr("fill", (d) => (d.s === null ? "var(--c1d)" : colourOf(d.s))));
    } else {
      // bars and dots: one band per category, the measure along the horizontal axis
      const dots = chart.type === "dots", stacked = !dots && series.length > 0;
      const left = Math.min(260, Math.max(120, W * 0.3)), right = 56, top = 8, bottom = 40;
      const perCat = d3.rollup(items, (v) => v.length, (d) => d.x);
      const bandOf = (c) => (dots ? Math.max(44, Math.min(130, 26 + 2.2 * perCat.get(c))) : 34);
      const y0 = new Map(); { let yy = top; for (const c of cats) { y0.set(c, yy); yy += bandOf(c); } }
      const H = top + bottom + d3.sum(cats, bandOf), svg = svgIn(body, W, H, data.title);
      const total = stacked ? d3.rollup(items, (v) => d3.sum(v, (d) => d.y), (d) => d.x) : null;
      const vals = stacked ? [...total.values()] : items.map((d) => d.y), lo = Math.min(0, d3.min(vals)), hi = Math.max(0, d3.max(vals));
      const wide = dots && chart.y_format === "percent" && (hi > 150 || lo < -60);       // a few very large changes: the axis is compressed beyond ±10%, as in the percent strip
      const x = (wide ? d3.scaleSymlog().constant(10) : d3.scaleLinear()).domain([lo, hi === lo ? lo + 1 : hi]).range([left, W - right]);
      if (!wide) x.nice();
      const ticks = wide ? [-50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]) : x.ticks(6);
      svg.append("g").attr("class", "grid").selectAll("line").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom);
      svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).tickValues(ticks).tickFormat(fmtY).tickSize(4));
      svg.append("text").attr("class", "axistitle").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").text(`${chart.y_label} →`);
      if (lo < 0 || dots) svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom);
      svg.append("g").selectAll("line").data(cats.slice(1)).join("line").attr("class", "grid").attr("x1", 0).attr("x2", W).attr("y1", (c) => y0.get(c)).attr("y2", (c) => y0.get(c));
      svg.append("g").selectAll("text").data(cats).join("text").attr("class", "rowlabel").attr("x", 6).attr("y", (c) => y0.get(c) + bandOf(c) / 2 + 4)
        .each(function (c) { let base = plain(c); const t = d3.select(this).text(base); while (this.getComputedTextLength() > left - 12 && base.length > 6) { base = base.slice(0, -4); t.text(`${base}…`); } });
      if (dots) {
        const jit = (d) => { let hsh = 0; for (const ch of `${d.k}|${d.y}`) hsh = (hsh * 31 + ch.charCodeAt(0)) >>> 0; return ((hsh % 1000) / 1000 - 0.5) * (bandOf(d.x) - 16); };
        wire(svg.append("g").selectAll("circle").data(items).join("circle").attr("class", "mark").attr("cx", (d) => x(d.y)).attr("cy", (d) => y0.get(d.x) + bandOf(d.x) / 2 + jit(d)).attr("r", 5)
          .attr("fill", (d) => (d.s === null ? "var(--c1d)" : colourOf(d.s))));
      } else if (stacked) {
        const at = new Map();
        const segs = items.map((d) => { const a = at.get(d.x) || 0; at.set(d.x, a + d.y); return { ...d, a, b: a + d.y }; });
        wire(svg.append("g").selectAll("rect").data(segs).join("rect").attr("class", "mark").attr("x", (d) => x(d.a)).attr("width", (d) => Math.max(1, x(d.b) - x(d.a))).attr("y", (d) => y0.get(d.x) + 7).attr("height", 20).attr("rx", 2).attr("fill", (d) => colourOf(d.s)));
        svg.append("g").selectAll("text").data(cats).join("text").attr("class", "axistitle").attr("x", (c) => x(total.get(c)) + 5).attr("y", (c) => y0.get(c) + 21).text((c) => fmtY(total.get(c)));
      } else {
        wire(svg.append("g").selectAll("rect").data(items).join("rect").attr("class", "mark").attr("x", (d) => Math.min(x(0), x(d.y))).attr("width", (d) => Math.max(1, Math.abs(x(d.y) - x(0)))).attr("y", (d) => y0.get(d.x) + 7).attr("height", 20).attr("rx", 2)
          .attr("fill", (d) => (d.y < 0 ? "var(--c5)" : "var(--c1)")));
        svg.append("g").selectAll("text").data(items).join("text").attr("class", "axistitle").attr("x", (d) => (d.y < 0 ? x(d.y) - 5 : x(d.y) + 5)).attr("y", (d) => y0.get(d.x) + 21).attr("text-anchor", (d) => (d.y < 0 ? "end" : "start")).text((d) => display[d.k][yi]);
      }
    }
  }
  // the result as a table: the figure's twin, or the figure itself
  const det = document.createElement("details"); det.className = "table"; det.open = chart.type === "table" || !items.length;
  det.innerHTML = `<summary>The result as a table (${rows.length} row${rows.length === 1 ? "" : "s"}${data.truncated ? ", the first 200" : ""})</summary><div class="tablewrap"><table><thead><tr>${columns.map((c) => `<th>${esc(c.label)}</th>`).join("")}</tr></thead><tbody>`
    + display.map((r) => `<tr>${r.map((v, j) => `<td${typeof rows[0][j] === "number" ? ' class="n"' : ""}>${esc(plain(v))}</td>`).join("")}</tr>`).join("") + "</tbody></table></div>";
  body.appendChild(det);
}
