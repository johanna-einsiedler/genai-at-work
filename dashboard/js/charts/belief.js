// belief.js — a visitor's prior against the pooled evidence (the user, 29 Nov 2026): the visitor states a best guess and a
// range for the effect of working with the AI on one kind of measure; the evidence is the Bayesian pooled model of
// scripts/analysis/meta.py (Rubin's model, one estimate per study): its posterior predictive for the true effect in a new
// study of that kind, or its posterior for the average effect. Prior and evidence are normal on the log-ratio scale and
// combine by precision; the card draws the three curves on the percent scale and says how far the evidence moves the guess.
import { esc, svgIn, widthOf } from "../../lib/metalens-dash.js";

const d3 = window.d3;
const Z = 1.959964;
const pctText = (v) => (v == null || !Number.isFinite(v) ? "—" : `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`);
// the percent in the better direction <-> the signed log ratio the models work on (meta.py pct_of and its inverse)
const pctOf = (b, d) => (d === "down" ? (1 - Math.exp(-b)) * 100 : (Math.exp(b) - 1) * 100);
const betaOf = (p, d) => (d === "down" ? -Math.log(1 - p / 100) : Math.log(1 + p / 100));
const kindName = (v) => (/^time taken$/i.test(v.label || "") ? "time saved" : String(v.label || "").toLowerCase());

export async function drawBelief(root, ctx) {
  let meta = null;
  try { const r = await fetch(new URL(`${ctx.cfg.release}/meta.json`, new URL("../../data/", import.meta.url)), { cache: "no-cache" }); if (r.ok) meta = await r.json(); } catch (e) { /* none yet */ }
  root.innerHTML = `<h3>Update a belief with the evidence</h3>`;
  const kinds = meta && meta.outcomes ? Object.entries(meta.outcomes).filter(([, v]) => v.bayes).sort((a, b) => b[1].bayes.studies - a[1].bayes.studies) : [];
  if (!kinds.length) { root.innerHTML += `<p class="caption">No Bayesian pooled estimate for this release yet (scripts/analysis/meta.py).</p>`; return; }
  root.insertAdjacentHTML("beforeend", `<p class="caption">Say what you expect the AI to do to one kind of measure, and how sure you are. The card combines that with what the studies found: the Bayesian pooled model (Rubin's hierarchical model on one estimate per study, weak priors) gives the effect to expect in a new study of this kind, or the average across the studies. Prior and evidence are treated as normal on the log-ratio scale and combined by precision, the textbook update; a toy, since it reads your range as a normal 95% interval and takes the studies as independent of what you already know.</p>`);
  const state = { kind: kinds[0][0], guess: 10, width: 20, target: "new" };
  const ctl = document.createElement("div"); ctl.className = "belief-controls";
  const fig = document.createElement("div"); const out = document.createElement("p"); out.className = "findings";
  root.append(ctl, out, fig);

  function controls() {
    const v = meta.outcomes[state.kind];
    ctl.innerHTML = `<div class="ctlrow"><span class="ctllab">Measure</span><div class="controls">${kinds.map(([k, x]) => `<button class="seg${k === state.kind ? " on" : ""}" data-kind="${esc(k)}">${esc(kindName(x))} (${x.bayes.studies} studies)</button>`).join("")}</div></div>`
      + `<div class="ctlrow"><span class="ctllab">Your guess</span><div class="controls belief-sliders"><label>${esc(kindName(v))} with the AI, in percent <input type="range" id="belief-guess" min="-30" max="80" step="1" value="${state.guess}"> <b id="belief-guess-v">${pctText(state.guess)}</b></label>`
      + `<label>how sure: a 95% range of ± <input type="range" id="belief-width" min="3" max="60" step="1" value="${state.width}"> <b id="belief-width-v">${state.width} points</b></label></div></div>`
      + `<div class="ctlrow"><span class="ctllab">The evidence as</span><div class="controls"><button class="seg${state.target === "new" ? " on" : ""}" data-target="new">the effect to expect in a new study</button><button class="seg${state.target === "avg" ? " on" : ""}" data-target="avg">the average across the studies</button></div></div>`;
    ctl.querySelectorAll("button[data-kind]").forEach((b) => b.addEventListener("click", () => { state.kind = b.dataset.kind; controls(); render(); }));
    ctl.querySelectorAll("button[data-target]").forEach((b) => b.addEventListener("click", () => { state.target = b.dataset.target; controls(); render(); }));
    ctl.querySelector("#belief-guess").addEventListener("input", (e) => { state.guess = +e.target.value; ctl.querySelector("#belief-guess-v").textContent = pctText(state.guess); render(); });
    ctl.querySelector("#belief-width").addEventListener("input", (e) => { state.width = +e.target.value; ctl.querySelector("#belief-width-v").textContent = `${state.width} points`; render(); });
  }

  function render() {
    const v = meta.outcomes[state.kind], b = v.bayes, d = b.log.direction || v.direction;
    const name = kindName(v);
    // the prior on the log scale: the guess and the range, both mapped through the kind's scale (clamped where a percent cannot be)
    const clamp = (p) => (d === "down" ? Math.min(p, 95) : Math.max(p, -95));
    const m0 = betaOf(clamp(state.guess), d);
    const s0 = Math.max(0.01, (betaOf(clamp(state.guess + state.width), d) - betaOf(clamp(state.guess - state.width), d)) / (2 * Z));
    // the evidence: the posterior predictive for a new study, or the posterior of the average
    const m1 = state.target === "new" ? b.log.pred_mean : b.log.mu_mean, s1 = Math.max(0.005, state.target === "new" ? b.log.pred_sd : b.log.mu_sd);
    // the update: two normals combined by precision
    const w0 = 1 / s0 ** 2, w1 = 1 / s1 ** 2, m2 = (w0 * m0 + w1 * m1) / (w0 + w1), s2 = Math.sqrt(1 / (w0 + w1));
    const iv = (m, s) => [pctOf(m - Z * s, d), pctOf(m, d), pctOf(m + Z * s, d)];
    const P0 = iv(m0, s0), P1 = iv(m1, s1), P2 = iv(m2, s2);
    const share = w1 / (w0 + w1);
    out.innerHTML = `You expected <b>${pctText(P0[1])}</b> (${pctText(P0[0])} to ${pctText(P0[2])}). The studies say <b>${pctText(P1[1])}</b> (${pctText(P1[0])} to ${pctText(P1[2])}) for ${esc(name)}${state.target === "new" ? " in a new study of this kind" : " on average"}, from ${b.studies} studies. `
      + `Together: <b>${pctText(P2[1])}</b> (${pctText(P2[0])} to ${pctText(P2[2])}). The evidence carries ${Math.round(share * 100)}% of the weight in that answer and moves your guess by ${pctText(P2[1] - P0[1]).replace("%", "")} points`
      + (Math.abs(P2[2] - P2[0]) < Math.abs(P0[2] - P0[0]) ? `, narrowing your range from ${Math.round(P0[2] - P0[0])} to ${Math.round(P2[2] - P2[0])} points.` : ".")
      + (state.target === "new" ? ` The wide range for a new study is the heterogeneity between studies (τ ≈ ${b.tau.median.toFixed(2)} on the log scale), not the pooled estimate's own uncertainty.` : "");
    // the three curves on the percent scale
    // the three curves named above the plot, with their line as the key (drawn at the peaks they ran into each other and the curves)
    fig.innerHTML = `<div class="legend belief-legend"><span><i class="ln prior"></i>your prior</span><span><i class="ln evidence"></i>the studies</span><span><i class="ln updated"></i>updated</span></div>`;
    const W = Math.min(980, widthOf(fig)), H = 230, left = 40, right = 20, top = 16, bottom = 36;
    // a saving cannot reach 100%, a fall cannot pass −100%: the axis stops short of the bound (at the bound the density's change of scale is infinite)
    const lo = Math.max(d === "down" ? -250 : -80, Math.min(P0[0], P1[0], P2[0]) - 5), hi = Math.min(d === "down" ? 99.5 : 250, Math.max(P0[2], P1[2], P2[2]) + 5);
    const x = d3.scaleLinear().domain([lo, hi]).range([left, W - right]);
    const svg = svgIn(fig, W, H, "Prior, evidence and the updated belief");
    const curves = [["prior", m0, s0, "var(--grey)", "var(--muted)"], ["evidence", m1, s1, "var(--blue)", "var(--blue-text)"], ["updated", m2, s2, "none", "var(--ink)"]];
    const grid = d3.range(0, 1.0001, 1 / 400).map((t) => lo + t * (hi - lo));
    const dens = (m, s) => grid.map((p) => { if (d === "down" ? p >= 100 : p <= -100) return 0; const bb = betaOf(p, d); const db = d === "down" ? 1 / (100 - p) : 1 / (100 + p); return Math.exp(-0.5 * ((bb - m) / s) ** 2) / (s * Math.sqrt(2 * Math.PI)) * db; });
    const series = curves.map(([k, m, s, fill, stroke]) => ({ k, fill, stroke, ys: dens(m, s) }));
    const ymax = d3.max(series, (s) => d3.max(s.ys)) || 1;
    const y = d3.scaleLinear().domain([0, ymax]).range([H - bottom, top]);
    svg.append("g").attr("class", "axis").attr("transform", `translate(0,${H - bottom})`).call(d3.axisBottom(x).ticks(8).tickFormat((t) => `${t > 0 ? "+" : ""}${t}%`).tickSize(4));
    if (lo <= 0 && hi >= 0) svg.append("line").attr("class", "zero").attr("x1", x(0)).attr("x2", x(0)).attr("y1", top).attr("y2", H - bottom).attr("stroke", "var(--muted)").attr("stroke-dasharray", "3 3");
    const area = d3.area().x((_, i) => x(grid[i])).y0(H - bottom).y1((v_) => y(v_)).curve(d3.curveBasis);
    const line = d3.line().x((_, i) => x(grid[i])).y((v_) => y(v_)).curve(d3.curveBasis);
    for (const s of series) {
      if (s.fill !== "none") svg.append("path").attr("d", area(s.ys)).attr("fill", s.fill).attr("fill-opacity", .45);
      svg.append("path").attr("d", line(s.ys)).attr("fill", "none").attr("stroke", s.stroke).attr("stroke-width", s.k === "updated" ? 2.2 : 1.4).attr("stroke-dasharray", s.k === "prior" ? "4 3" : null);
    }
    svg.append("text").attr("x", W - right).attr("y", H - 4).attr("text-anchor", "end").attr("font-size", 11).attr("fill", "var(--text-secondary)").text(`${name}, percent in the better direction →`);
  }
  controls(); render();
}
