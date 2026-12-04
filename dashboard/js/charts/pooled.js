// pooled.js — the pooled estimates of scripts/analysis/meta.py (data/<release>/meta.json), one kind of measure at a
// time: a switch between four estimators (the weights change, the intervals are cluster-robust on the study in all
// four), the table with its checks, a forest plot of every pooled estimate, and each study left out in turn.
// A model over all studies, not a filtered view, so it sits outside the page's filters.
import { esc, svgIn, widthOf } from "../../lib/metalens-dash.js";
import { register, round1 } from "./shared.js";

const d3 = window.d3;
const pct = (v) => (v == null || Number.isNaN(v) ? "—" : `${v > 0 ? "+" : ""}${Math.abs(v) >= 100 ? v.toFixed(0) : v.toFixed(1)}%`);
const ci = (o) => `${pct(o.pct)} <span class="muted">[${pct(o.pct_low)}, ${pct(o.pct_high)}]</span>`;
const ORDER = ["che", "re", "fe", "unweighted"];
const SHORT = { che: "Three-level", re: "Random effects", fe: "Fixed effect", unweighted: "Unweighted mean" };
const WHAT = {
  che: () => "The working model. It separates three sources of spread: each estimate's sampling error, differences among one study's estimates, and differences between studies. A study with many estimates counts more than a study with one, but not as much as if each estimate were a study of its own.",
  re: () => "Every estimate an independent draw around the mean, with one heterogeneity variance (REML); a study with many estimates weighs more.",
  fe: () => "Inverse-variance weights and no heterogeneity: the estimate if every study measured the same effect; the most precise studies dominate.",
  unweighted: () => "Every estimate counts the same, whatever its precision.",
};
// the method fold at the bottom of the card: the selected estimator first, then what every estimator shares (scripts/analysis/meta.py)
const METHOD = {
  che: (rho) => `<p><b>Three-level model</b> (correlated and hierarchical effects; Pustejovsky &amp; Tipton 2022). Many papers report several estimates of the same kind of measure, for different tasks or samples, and these estimates are not independent of each other. The model therefore lets every estimate differ from the pooled change for three reasons, one per level:</p>`
    + `<ol><li><b>Sampling error</b>: the estimate's own noise, given by its variance (reported, or recovered from the paper's test statistics).</li>`
    + `<li><b>Within a study</b> (ω²): how much one study's estimates differ from each other beyond that noise, for example from task to task.</li>`
    + `<li><b>Between studies</b> (τ²): how much the studies' average effects differ, for example across tools, workers and settings.</li></ol>`
    + `<p>ω² and τ² are fitted from the data by restricted maximum likelihood (REML). Estimates from the same study usually share participants, so their sampling errors are also taken as correlated, at ρ = ${rho}. The papers do not report this correlation: it is assumed, and the checks show what changes at ρ = 0.3 and 0.9.</p>`
    + `<p><b>What this does to the weights.</b> The pooled change is a weighted mean of the estimates. A study with many estimates counts more than a study with one, but less than if each of its estimates were a study of its own. The larger the differences between studies (τ²), the closer the studies come to counting equally.</p>`,
  re: () => `<p><b>Random effects.</b> Every estimate is treated as an independent draw around the mean, with one heterogeneity variance fitted by REML and weights 1 / (SE² + τ²). A study that reports many estimates therefore weighs more than in the three-level model; the cluster-robust interval corrects the uncertainty for that dependence, not the weights.</p>`,
  fe: () => `<p><b>Fixed effect.</b> Weights 1 / SE² and no heterogeneity: the estimate if every study measured one common effect. The most precise estimates dominate, which with these studies means a few large field samples. The cluster-robust interval on the study still allows for the studies differing.</p>`,
  unweighted: () => `<p><b>Unweighted mean.</b> Every estimate counts the same, whatever its precision: the plain mean of the log response ratios, with a cluster-robust interval on the study.</p>`,
};
const METHOD_COMMON = `<p><b>What enters.</b> Every main full-sample estimate of one kind of measure that compares people working with the AI against people working without it and can be put on the ratio scale, as a log response ratio signed so that positive means the AI arm did better; the result is turned back into a percent change in the better direction. An estimate is on the ratio scale when it is a reported percent change; a ratio of means or rates; a mean difference, regression coefficient or difference-in-differences on the log of the outcome (a log ratio itself); or one in the outcome's units, taken over the reference arm's mean, which reads a covariate-adjusted difference as a difference in means. The reference mean is the record's, or was read from the paper's text by a targeted pass where the record had none (a check below leaves those out). Odds and hazard ratios, coefficients in SD units and scores without a natural zero are not on the ratio scale. Each estimate is derived once, by scripts/dashboard/estimates.py, for this model and for the figures alike.</p>`
  + `<p><b>Variances.</b> From the standard error, the confidence interval, or the two arms' SDs and sizes; failing those, from the printed t or z statistic or p-value, and a p-value printed only as a bound or as stars gives the largest standard error it allows (so such estimates are under-weighted, never over-weighted). The reference mean is treated as known. Estimates with none of these are left out.</p>`
  + `<p><b>Intervals.</b> Under every estimator the 95% interval is cluster-robust on the study with the CR2 small-sample correction and Satterthwaite degrees of freedom (the df column), so it holds whatever the true correlation between a study's estimates. With few studies the df are small and the intervals wide.</p>`
  + `<p><b>The Bayesian check</b> (29 Nov 2026) is Rubin's hierarchical model in the setting of Meager (2019): one estimate per study (the headline rule), the study's true effect drawn around a common mean with between-study spread τ, weak priors on both (the mean N(0, 1) and τ half-normal(0.3) on the log scale), solved on a grid. It gives the average effect with a 95% credible interval and the probability that it is positive, τ with its own interval, the effect to expect in a new study (the posterior predictive, which carries the heterogeneity), and each study's estimate shrunk towards the mean. With a dozen studies the prior on τ matters: the frequentist interval below treats τ as known once estimated, the Bayesian one does not.</p>`
  + `<p><b>The checks under each row</b> (three-level model): only the variances the papers report directly; only the reference means the record itself holds; one estimate per study (the headline rule); PET-PEESE for small-study effects (the estimates regressed on their standard error, PET, or, when PET's intercept has p &lt; 0.10, on their variance, PEESE; the intercept is the effect a study without sampling error would show, and the Egger p tests the slope), run on the reported variances only, because a standard error recovered from a p-value is proportional to the effect by construction; ρ = 0.3 and 0.9; and each study left out in turn, the most influential one (Cook's distance, flagged above 4 / number of studies) shown.</p>`;
const RECOVERED = new Set(["t or z statistic", "exact p-value", "p-value bound"]);
const dispLabel = (v) => (/^time taken$/i.test(v.label || "") ? "Time saved" : v.label);
const better = (v) => (/^time taken$/i.test(v.label || "") ? "time reduction" : v.direction === "down" ? "reduction" : "increase");
const andList = (xs) => (xs.length <= 1 ? xs.join("") : `${xs.slice(0, -1).join(", ")} and ${xs[xs.length - 1]}`);

export async function drawPooled(root, ctx) {
  let meta = null;
  try { const r = await fetch(new URL(`${ctx.cfg.release}/meta.json`, new URL("../../data/", import.meta.url)), { cache: "no-cache" }); if (r.ok) meta = await r.json(); } catch (e) { /* none yet */ }
  root.innerHTML = `<h3>Pooled estimates, one kind of measure at a time</h3>`;
  if (!meta || !meta.estimators) { root.innerHTML += `<p class="caption">No pooled estimates for this release yet (run scripts/analysis/meta.py).</p>`; return; }
  const groups = Object.entries(meta.outcomes).filter(([, v]) => v.overall).sort((a, b) => b[1].overall.studies - a[1].overall.studies);
  const thin = Object.values(meta.outcomes).filter((v) => !v.overall && v.rows_on_scale >= 3).sort((a, b) => b.rows_on_scale - a.rows_on_scale);
  const np = meta.not_pooled || {};
  // the paragraph that put the pooled changes in words is not shown for now (the user, 4 Dec 2026); it is still written, as
  // the statement the figure registers for the section's summary points
  const summary = document.createElement("p"); summary.className = "findings"; summary.hidden = true; root.appendChild(summary);
  root.insertAdjacentHTML("beforeend", `<p class="caption">Only estimates of the same kind of measure are pooled: time saved, output count, pass rate and so on, each within the time and the quality outcomes. Outcomes with no better direction (meeting time, text length) and other kinds of outcome are not pooled. Percent in the better direction: a reduction for time and errors, an increase otherwise. The switch changes the weights only; the method is at the bottom of this card. Not filtered by the bars above.</p>`);
  const controls = document.createElement("div"); controls.className = "controls";
  controls.innerHTML = ORDER.map((k) => `<button class="seg${k === "che" ? " on" : ""}" data-est="${k}">${SHORT[k]}</button>`).join("");
  // all studies of a kind, or one pooled estimate per task type within the kind (the three-level model with a task-type term;
  // task types with fewer than three studies pool as "other task types"; the user, 29 Nov 2026)
  const byRow = document.createElement("div"); byRow.className = "controls";
  byRow.innerHTML = `<button class="seg on" data-by="all">all studies</button><button class="seg" data-by="task">by task type</button>`;
  const nameOf = (k) => (k === "other" ? "other task types" : k === "bundle" ? "bundle of tasks" : k === "general_work" ? "general work" : String(ctx.labelOf(ctx.tables.entries, "task_label", k) || k));
  const what = document.createElement("p"); what.className = "count";
  const figHost = document.createElement("div"), extra = document.createElement("div");
  const tableFold = document.createElement("details"); tableFold.className = "table";      // closed by default: the figure carries it
  tableFold.innerHTML = `<summary>The pooled estimates as a table, with the checks</summary>`;
  const tableHost = document.createElement("div"); tableFold.appendChild(tableHost);
  root.append(controls, byRow, what, figHost, tableFold, extra);
  // not shown for now (the user, 4 Dec 2026): the table with the checks, and per kind of measure the forest plot of its
  // estimates and the table of each study left out in turn. They are still built, so taking the two lines away brings them back
  tableFold.hidden = true; extra.hidden = true;
  const foot = document.createElement("div"); root.appendChild(foot);
  const method = document.createElement("details"); method.className = "more pooled-method"; root.appendChild(method);
  foot.innerHTML = (thin.length ? `<p class="count">Fewer than five studies with a variance, not pooled: ${thin.map((v) => `${esc(v.label)} (${v.rows_with_variance} of ${v.rows_on_scale} estimates with a variance, ${v.studies_with_variance} of ${v.studies_on_scale} studies)`).join("; ")}.</p>` : "")
    + `<p class="count">Main full-sample estimates not pooled: ${np["not a performance outcome"] || 0} of other kinds of outcome, ${np["neutral direction"] || 0} with no better direction, ${np["measure kind not coded"] || 0} without a kind of measure. Built ${esc((meta.built_at || "").slice(0, 10))}; the method in scripts/analysis/meta.py, self-tested on simulated data (95% intervals cover the truth in 95% of runs).</p>`;
  const state = { est: "che", by: "all" };
  const tip = tipEl();

  // the forest plots and influence tables: built once, in closed <details>; the forest redrawn on open and on a switch
  extra.innerHTML = groups.map(([k, v]) => `<details class="table pooled-forest" data-k="${esc(k)}"><summary>${esc(dispLabel(v))}: forest plot of the ${v.overall.estimates} estimates from ${v.overall.studies} studies</summary><div class="forest-body"></div></details>`
    + `<details class="table"><summary>${esc(dispLabel(v))}: each study left out in turn</summary>${influenceTable(v)}</details>`).join("");
  const drawOpen = () => extra.querySelectorAll("details.pooled-forest").forEach((d) => { if (d.open) forest(d.querySelector(".forest-body"), meta.outcomes[d.dataset.k], state.est, tip); });
  extra.querySelectorAll("details.pooled-forest").forEach((d) => d.addEventListener("toggle", () => { if (d.open) forest(d.querySelector(".forest-body"), meta.outcomes[d.dataset.k], state.est, tip); }));

  function render() {
    what.textContent = WHAT[state.est](meta.rho);
    let html = `<div class="tablewrap"><table><thead><tr><th>Kind of measure</th><th>Studies</th><th>Estimates</th><th>Pooled change [95% CI]</th><th>Heterogeneity (log scale)</th><th>df</th></tr></thead><tbody>`;
    for (const [, v] of groups) {
      const e = v.estimators[state.est], o = v.overall;
      const het = state.est === "che" ? `τ ${o.tau.toFixed(2)} · ω ${o.omega.toFixed(2)}` : state.est === "re" && e.heterogeneity_sd != null ? `${e.heterogeneity_sd.toFixed(2)}` : "—";
      html += `<tr><td><b>${esc(dispLabel(v))}</b> <span class="muted">(${better(v)})</span></td><td class="n">${o.studies}</td><td class="n">${o.estimates}</td><td class="n">${ci(e)}</td><td class="n">${het}</td><td class="n">${e.df.toFixed(1)}</td></tr>`;
      const sub = (label, cells) => `<tr><td style="padding-left:28px" class="muted">${label}</td>${cells}</tr>`;
      for (const t of v.by_task || []) html += sub(`${esc(ctx.labelOf(ctx.tables.entries, "task_label", t.task_label))} <span class="muted">(three-level)</span>`, `<td class="n">${t.studies}</td><td class="n">${t.estimates}</td><td class="n">${ci(t)}</td><td></td><td class="n">${t.df.toFixed(1)}</td>`);
      const rv = v.reported_variance_only, one = v.one_per_study, pp = v.pet_peese, rs = v.rho_sensitivity || {};
      const inf = (v.influence && v.influence.studies || [])[0];
      if (rv) html += sub("only the variances the papers report (no t, z or p)", `<td class="n">${rv.studies}</td><td class="n">${rv.estimates}</td><td class="n">${ci(rv)}</td><td></td><td></td>`);
      if (v.record_means_only) html += sub("only the reference means in the record (none read by the targeted pass)", `<td class="n">${v.record_means_only.studies}</td><td class="n">${v.record_means_only.estimates}</td><td class="n">${ci(v.record_means_only)}</td><td></td><td></td>`);
      if (one) html += sub("one estimate per study (headline rule)", `<td class="n">${one.studies}</td><td class="n">${one.studies}</td><td class="n">${ci(one)}</td><td class="n">${one.tau.toFixed(2)}</td><td></td>`);
      html += pp ? sub(`small-study effects, on the reported variances: PET-PEESE (${pp.used.toUpperCase()}), Egger p = ${pp.egger_p == null ? "—" : pp.egger_p.toFixed(2)}`, `<td class="n">${pp.studies}</td><td class="n">${pp.estimates}</td><td class="n">${pct(pp.corrected_pct)} <span class="muted">[${pct(pp.corrected_low)}, ${pct(pp.corrected_high)}]</span></td><td></td><td></td>`)
        : sub("small-study effects: fewer than five studies report a variance directly, PET-PEESE not run", `<td></td><td></td><td class="n">—</td><td></td><td></td>`);
      html += sub(`ρ = 0.3 / 0.9 instead of ${meta.rho}`, `<td></td><td></td><td class="n">${pct(rs["0.3"] && rs["0.3"].pct)} / ${pct(rs["0.9"] && rs["0.9"].pct)}</td><td></td><td></td>`);
      if (inf) html += sub(`without the most influential study, ${esc(inf.study)} (Cook's D ${inf.cooks_d.toFixed(2)})`, `<td class="n">${o.studies - 1}</td><td class="n">${o.estimates - inf.estimates}</td><td class="n">${ci(inf)}</td><td></td><td></td>`);
      if (v.bayes) {
        const b = v.bayes;
        html += sub(`Bayesian check: Rubin's model on one estimate per study, weak priors · the average effect, P(better) ${b.p_better.toFixed(2)}`, `<td class="n">${b.studies}</td><td class="n">${b.studies}</td><td class="n">${pct(b.mu_pct)} <span class="muted">[${pct(b.mu_low)}, ${pct(b.mu_high)}]</span></td><td class="n">τ ${b.tau.median.toFixed(2)} [${b.tau.low.toFixed(2)}, ${b.tau.high.toFixed(2)}]</td><td></td>`);
        html += sub(`Bayesian check · the effect to expect in a new study (posterior predictive)`, `<td></td><td></td><td class="n">${pct(b.pred_pct)} <span class="muted">[${pct(b.pred_low)}, ${pct(b.pred_high)}]</span></td><td></td><td></td>`);
      }
    }
    tableHost.innerHTML = html + `</tbody></table></div>`;
    summary.innerHTML = summarise(groups, state.est);
    register("effects.pooled", summary.textContent, pooledData(meta, groups, thin, np, state.est), root);
    pooledFigure(figHost, groups, state.est, tip, state.by, nameOf);
    const was = method.open;
    method.innerHTML = `<summary>Method: ${esc(SHORT[state.est].toLowerCase())}${state.est === "che" ? " (the working model)" : ""}</summary>${METHOD[state.est](meta.rho)}${METHOD_COMMON}`;
    method.open = was;
    drawOpen();
  }
  controls.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
    state.est = b.dataset.est; controls.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); render();
  }));
  byRow.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
    state.by = b.dataset.by; byRow.querySelectorAll("button").forEach((x) => x.classList.toggle("on", x === b)); render();
  }));
  render();
}

// the numbers behind the card, registered with its paragraph for the section overview (scripts/analysis/section_summary.py)
const r2 = (v) => (v == null || !Number.isFinite(v) ? null : Math.round(v * 100) / 100);
const pick = (o) => (o ? { pct: round1(o.pct), lo: round1(o.pct_low), hi: round1(o.pct_high), ...(o.df != null ? { df: round1(o.df) } : {}), ...(o.p != null ? { p: Math.round(o.p * 1000) / 1000 } : {}),
  ...(o.studies != null ? { studies: o.studies } : {}), ...(o.estimates != null ? { estimates: o.estimates } : {}) } : null);
function pooledData(meta, groups, thin, np, est) {
  return {
    estimator: SHORT[est], rho: meta.rho, better_direction_note: "percent in the better direction: a reduction for time taken, an increase otherwise",
    kinds: groups.map(([k, v]) => {
      const inf = (v.influence && v.influence.studies || [])[0], pp = v.pet_peese || {}, rs = v.rho_sensitivity || {};
      return { key: k, label: dispLabel(v), better: better(v), studies: v.overall.studies, estimates: v.overall.estimates, tau: r2(v.overall.tau), omega: r2(v.overall.omega),
        pooled: pick(v.estimators[est]), estimators: Object.fromEntries(ORDER.map((e) => [SHORT[e], pick(v.estimators[e])])),
        by_task_type: (v.by_task || []).map((t) => ({ task_type: t.task_label, ...pick(t) })),
        one_estimate_per_study: pick(v.one_per_study), reported_variances_only: pick(v.reported_variance_only), record_reference_means_only: pick(v.record_means_only),
        pet_peese: { on: "the estimates whose variance the paper reports", studies: pp.studies ?? null, used: pp.used || null, egger_p: r2(pp.egger_p), corrected_pct: round1(pp.corrected_pct), lo: round1(pp.corrected_low), hi: round1(pp.corrected_high) },
        rho_sensitivity_pct: { "0.3": round1(rs["0.3"] && rs["0.3"].pct), "0.9": round1(rs["0.9"] && rs["0.9"].pct) },
        most_influential_study: inf ? { study: inf.study, cooks_d: r2(inf.cooks_d), its_estimates: inf.estimates, pooled_without_it: pick(inf) } : null,
        studies_pooled: [...new Set((v.rows || []).map((r) => r.study))] };
    }),
    not_pooled_fewer_than_five_studies: thin.map((v) => ({ label: v.label, estimates_on_scale: v.rows_on_scale, with_variance: v.rows_with_variance, studies_on_scale: v.studies_on_scale, studies_with_variance: v.studies_with_variance })),
    main_full_sample_estimates_not_pooled: np,
  };
}

// one paragraph: each pooled change in words under the selected estimator, which intervals exclude zero, and whether
// those survive the checks of the three-level model (the user, 23 Nov 2026)
function summarise(groups, est) {
  const num = (v) => `${v < 0 ? "−" : ""}${Math.abs(v).toFixed(1)}`;
  const said = (v, e) => {                                   // "time saved averaged 8.0%" / "output rose by ...": the change in the better direction, in words
    const s = e.pct >= 0 ? 1 : -1, lo = s > 0 ? e.pct_low : -e.pct_high, hi = s > 0 ? e.pct_high : -e.pct_low;
    if (/^time taken$/i.test(v.label || "")) {
      return `time saved averaged ${num(e.pct)}% (95% CI ${num(e.pct_low)} to ${num(e.pct_high)}; ${v.overall.studies} studies)`;
    }
    const verb = (v.direction === "down") === (s > 0) ? "fell" : "rose";
    return `${dispLabel(v).toLowerCase()} ${verb} by ${Math.abs(e.pct).toFixed(1)}% (95% CI ${num(lo)} to ${num(hi)}; ${v.overall.studies} studies)`;
  };
  const excl = (o) => o && (o.pct_low > 0 || o.pct_high < 0);
  const parts = groups.map(([, v]) => said(v, v.estimators[est]));
  const sig = groups.filter(([, v]) => excl(v.estimators[est]));
  let html = `With the ${SHORT[est].toLowerCase()} model, ${parts.join("; ")}. `;
  if (!sig.length) return html + "No pooled interval excludes zero.";
  html += sig.length === 1 ? `Only the interval for ${dispLabel(sig[0][1]).toLowerCase()} excludes zero` : `The intervals for ${andList(sig.map(([, v]) => dispLabel(v).toLowerCase()))} exclude zero`;
  if (est !== "che") return html + "; the checks below are run on the three-level model.";
  // the checks each interval has to pass: named when it fails one, and the ones run listed when it passes all
  const run = new Set();
  const checks = sig.map(([, v]) => {
    const inf = (v.influence && v.influence.studies || [])[0], pp = v.pet_peese, fails = [];
    const check = (o, failed, passed) => { if (!o) return; run.add(passed); if (!excl(o)) fails.push(failed); };
    check(inf, inf ? `without ${inf.study}` : "", "without the most influential study");
    check(v.one_per_study, "with one estimate per study", "with one estimate per study");
    check(v.reported_variance_only, "with the reported variances only", "with the reported variances only");
    check(v.record_means_only, "with the record's own reference means only", "with the record's own reference means only");
    check(pp && pp.corrected_low != null ? { pct_low: pp.corrected_low, pct_high: pp.corrected_high } : null, "after the PET-PEESE correction for small-study effects", "after the PET-PEESE correction");
    return fails.length ? `${dispLabel(v).toLowerCase()} no longer does ${andList(fails)}` : "";
  }).filter(Boolean);
  return html + (checks.length ? `; ${checks.join("; ")}.` : `, and still ${sig.length === 1 ? "does" : "do"} ${andList([...run])}.`);
}

// the table as a figure: per kind of measure, the pooled change under the selected estimator (large) and, beneath it,
// the checks on the three-level model (small, grey): reported variances only, one estimate per study, PET-PEESE,
// without the most influential study
function pooledFigure(host, groups, est, tip, by = "all", nameOf = (k) => k) {
  host.innerHTML = "";
  const rows = [];
  for (const [, v] of groups) {
    const e = v.estimators[est], inf = (v.influence && v.influence.studies || [])[0];
    rows.push({ head: true, label: dispLabel(v), sub: `${v.overall.studies} studies · ${v.overall.estimates} estimates · ${better(v)}`, o: e, what: SHORT[est] });
    if (by === "task") {                                   // the task-type rows of the three-level model, in place of the checks
      const bt = v.by_task || [];
      if (!bt.length) rows.push({ label: "no task type with three or more studies", o: {} });
      for (const t of bt) rows.push({ label: `${nameOf(t.task_label)} (${t.studies} stud${t.studies === 1 ? "y" : "ies"}, ${t.estimates} est.)`, o: t, what: "three-level, by task type", task: true });
      continue;
    }
    if (v.reported_variance_only) rows.push({ label: "only the variances the papers report", o: v.reported_variance_only });
    if (v.record_means_only) rows.push({ label: "only the reference means in the record", o: v.record_means_only });
    if (v.one_per_study) rows.push({ label: "one estimate per study", o: v.one_per_study });
    if (v.pet_peese) rows.push({ label: `corrected for small-study effects (${v.pet_peese.used.toUpperCase()})`, o: { pct: v.pet_peese.corrected_pct, pct_low: v.pet_peese.corrected_low, pct_high: v.pet_peese.corrected_high } });
    if (inf) rows.push({ label: `without ${inf.study}`, o: inf });
    if (v.bayes) rows.push({ label: `Bayesian, one per study (${v.bayes.studies}): the average`, o: { pct: v.bayes.mu_pct, pct_low: v.bayes.mu_low, pct_high: v.bayes.mu_high }, what: "Rubin's model, 95% credible interval" });
  }
  if (!rows.length) return;
  const W = Math.min(980, widthOf(host)), left = Math.min(300, Math.max(150, W * 0.34)), right = 18, top = 8, bottom = 40, headH = 42, subH = 22, gap = 12;
  const H = top + bottom + d3.sum(rows, (r) => (r.head ? headH + gap : subH));
  const svg = svgIn(host, W, H, by === "task" ? "Pooled change by kind of measure and task type" : "Pooled change by kind of measure, with the checks");
  const vals = rows.flatMap((r) => [r.o.pct_low, r.o.pct_high, r.o.pct]).filter((v) => v != null && Number.isFinite(v));
  const x = d3.scaleSymlog().constant(10).domain([Math.max(-90, Math.min(-25, d3.min(vals))), Math.min(400, Math.max(50, d3.max(vals)))]).range([left, W - right]).clamp(true);
  const ticks = [-90, -50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]);
  const g = svg.append("g");
  g.selectAll("line.grid").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top).attr("y2", H - bottom)
    .attr("stroke", (t) => (t === 0 ? "var(--muted)" : "var(--grid)")).attr("stroke-dasharray", (t) => (t === 0 ? "3 3" : null));
  g.selectAll("text.tick").data(ticks).join("text").attr("x", (t) => x(t)).attr("y", H - bottom + 16).attr("text-anchor", "middle").attr("font-size", 11).attr("fill", "var(--text-secondary)").text((t) => `${t > 0 ? "+" : ""}${t}%`);
  g.append("text").attr("x", W - right).attr("y", H - 6).attr("text-anchor", "end").attr("font-size", 11).attr("fill", "var(--text-secondary)").text("pooled change in the better direction (95% CI) →");
  let y = top;
  for (const r of rows) {
    if (r.head) y += gap;
    const h = r.head ? headH : subH, cy = y + (r.head ? 26 : h / 2);
    if (r.head) {
      g.append("text").attr("x", 0).attr("y", y + 14).attr("font-size", 13.5).attr("font-weight", 600).attr("fill", "var(--ink)").text(r.label);
      g.append("text").attr("x", 0).attr("y", y + 30).attr("font-size", 11).attr("fill", "var(--text-secondary)").text(r.sub);
    } else {
      g.append("text").attr("x", left - 10).attr("y", cy + 4).attr("text-anchor", "end").attr("font-size", 11).attr("fill", "var(--text-secondary)").text(trunc(r.label, (left - 16) / 5.8));
    }
    const o = r.o;
    if (o.pct != null) {
      const row = g.append("g");
      if (o.pct_low != null && o.pct_high != null) row.append("line").attr("x1", x(o.pct_low)).attr("x2", x(o.pct_high)).attr("y1", cy).attr("y2", cy).attr("stroke", r.head ? "var(--stroke)" : "var(--muted)").attr("stroke-width", r.head ? 2 : 1.2);
      row.append("circle").attr("cx", x(o.pct)).attr("cy", cy).attr("r", r.head ? 6.5 : r.task ? 5 : 4).attr("fill", r.head ? "var(--c1d)" : r.task ? "var(--c1)" : "var(--grey)").attr("stroke", "var(--stroke)").attr("stroke-width", 1);
      if (r.task) row.append("text").attr("x", x(o.pct_high != null ? o.pct_high : o.pct) + 8).attr("y", cy + 4).attr("font-size", 11).attr("fill", "var(--ink)").text(pct(o.pct));
      if (r.head) row.append("text").attr("x", x(o.pct)).attr("y", cy - 11).attr("text-anchor", "middle").attr("font-size", 11.5).attr("font-weight", 600).attr("fill", "var(--ink)").text(pct(o.pct));
      row.append("rect").attr("x", 0).attr("y", y).attr("width", W).attr("height", h).attr("fill", "transparent")
        .on("mousemove", (ev) => {
          tip.innerHTML = `<b>${esc(r.label)}</b>${r.what ? ` · ${esc(r.what)}` : ""}<br>${pct(o.pct)} [${pct(o.pct_low)}, ${pct(o.pct_high)}]`;
          tip.hidden = false; const w = tip.offsetWidth, hh = tip.offsetHeight;
          tip.style.left = `${Math.max(8, Math.min(ev.clientX + 14, innerWidth - w - 8))}px`;
          tip.style.top = `${ev.clientY + 14 + hh > innerHeight - 8 ? Math.max(8, ev.clientY - hh - 14) : ev.clientY + 14}px`;
        }).on("mouseleave", () => { tip.hidden = true; });
    }
    y += h;
  }
}

function influenceTable(v) {
  const inf = v.influence || { studies: [] };
  return `<p class="count">The three-level model refitted without each study in turn. Cook's distance measures how far the pooled estimate moves when the study is left out, against its model-based variance; above 4 / ${v.overall.studies} = ${inf.cut.toFixed(2)} the study is marked ●.</p>`
    + `<div class="tablewrap"><table><thead><tr><th>Left out</th><th>Its estimates</th><th>Pooled without it [95% CI]</th><th>Cook's D</th></tr></thead><tbody>`
    + inf.studies.map((s) => `<tr><td>${s.influential ? "● " : ""}${esc(s.study)}</td><td class="n">${s.estimates}</td><td class="n">${ci(s)}</td><td class="n">${s.cooks_d == null ? "—" : s.cooks_d.toFixed(2)}</td></tr>`).join("")
    + `</tbody></table></div>`;
}

function tipEl() {
  let tip = document.querySelector("body > .ml-tip");
  if (!tip) { tip = document.createElement("div"); tip.className = "ml-tip"; tip.hidden = true; document.body.appendChild(tip); }
  return tip;
}

// one row per pooled estimate, grouped by study; the diamond is the selected estimator's pooled change
function forest(body, v, est, tip) {
  body.innerHTML = "";
  const rows = v.rows || [];
  if (!rows.length) return;
  const studies = d3.groups(rows, (d) => d.study);
  const W = Math.min(980, widthOf(body)), left = Math.min(300, Math.max(150, W * 0.34)), right = 16, top = 22, rowH = 16, gap = 8, bottom = 64;
  const H = top + (rows.length + studies.length) * rowH + studies.length * gap + bottom;
  const svg = svgIn(body, W, H, `${v.label}: ${rows.length} estimates and the pooled change`);
  const e = v.estimators[est];
  const lo = d3.min(rows, (d) => d.pct_low), hi = d3.max(rows, (d) => d.pct_high);
  const x = d3.scaleSymlog().constant(10).domain([Math.max(-95, Math.min(-25, lo)), Math.min(400, Math.max(50, hi))]).range([left, W - right]).clamp(true);
  const ticks = [-90, -50, -20, 0, 20, 50, 100, 200, 400].filter((t) => t >= x.domain()[0] && t <= x.domain()[1]);
  const g = svg.append("g");
  g.selectAll("line.grid").data(ticks).join("line").attr("x1", (t) => x(t)).attr("x2", (t) => x(t)).attr("y1", top - 6).attr("y2", H - bottom + 24)
    .attr("stroke", (t) => (t === 0 ? "var(--muted)" : "var(--grid)")).attr("stroke-width", (t) => (t === 0 ? 1 : 1));
  g.selectAll("text.tick").data(ticks).join("text").attr("x", (t) => x(t)).attr("y", H - bottom + 38).attr("text-anchor", "middle").attr("font-size", 11).attr("fill", "var(--text-secondary)").text((t) => pct(t));
  g.append("text").attr("x", (left + W - right) / 2).attr("y", H - bottom + 56).attr("text-anchor", "middle").attr("font-size", 11).attr("fill", "var(--text-secondary)")
    .text(`${v.label}: percent ${better(v)} with the AI (symmetric log scale)`);
  const rad = d3.scaleSqrt().domain(d3.extent(rows, (d) => 1 / d.se)).range([2.2, 5.5]);
  let y = top;
  const show = (ev, d) => {
    tip.innerHTML = `<b>${esc(d.study)}</b><br>${esc(d.task)} · ${esc(d.measure)}<br>arm ${esc(d.arm)} vs ${esc(d.vs_arm)}${d.horizon ? ` · ${esc(d.horizon)}` : ""}${d.headline ? " · headline" : ""}`
      + `<br>${pct(d.pct)} [${pct(d.pct_low)}, ${pct(d.pct_high)}]<br><span style="opacity:.8">from: ${esc(d.how)}; variance from: ${esc(d.var_how)}${RECOVERED.has(d.var_how) ? " (recovered)" : ""}</span>`;
    tip.hidden = false;
    const w = tip.offsetWidth, h = tip.offsetHeight;
    tip.style.left = `${Math.max(8, Math.min(ev.clientX + 14, innerWidth - w - 8))}px`;
    tip.style.top = `${ev.clientY + 14 + h > innerHeight - 8 ? Math.max(8, ev.clientY - h - 14) : ev.clientY + 14}px`;
  };
  const hide = () => { tip.hidden = true; };
  for (const [study, rs] of studies) {
    g.append("text").attr("x", 0).attr("y", y + rowH * 0.75).attr("font-size", 12).attr("font-weight", 600).attr("fill", "var(--ink)").text(trunc(`${study} (${rs.length})`, W / 7.5));
    y += rowH;
    rs.forEach((d) => {
      const cy = y + rowH / 2, row = g.append("g").attr("class", "frow").style("cursor", "default");
      row.append("text").attr("x", left - 8).attr("y", cy + 4).attr("text-anchor", "end").attr("font-size", 10.5).attr("fill", "var(--text-secondary)")
        .text(trunc(d.measure, (left - 16) / 5.6));
      row.append("line").attr("x1", x(d.pct_low)).attr("x2", x(d.pct_high)).attr("y1", cy).attr("y2", cy).attr("stroke", "var(--stroke)").attr("stroke-width", 1.2)
        .attr("stroke-dasharray", d.var_how === "p-value bound" ? "3 2" : null);
      row.append("circle").attr("cx", x(d.pct)).attr("cy", cy).attr("r", rad(1 / d.se)).attr("fill", d.headline ? "var(--c1d)" : "var(--c1)").attr("stroke", "var(--stroke)").attr("stroke-width", 1);
      row.append("rect").attr("x", 0).attr("y", y).attr("width", W).attr("height", rowH).attr("fill", "transparent")
        .on("mousemove", (ev) => show(ev, d)).on("mouseleave", hide);
      y += rowH;
    });
    y += gap;
  }
  const cy = y + 10;
  g.append("text").attr("x", left - 8).attr("y", cy + 4).attr("text-anchor", "end").attr("font-size", 12).attr("font-weight", 600).attr("fill", "var(--ink)").text(`Pooled: ${SHORT[est].toLowerCase()}`);
  g.append("path").attr("d", `M${x(e.pct_low)},${cy} L${x(e.pct)},${cy - 7} L${x(e.pct_high)},${cy} L${x(e.pct)},${cy + 7} Z`).attr("fill", "var(--c1d)").attr("stroke", "var(--stroke)").attr("stroke-width", 1);
  const note = document.createElement("p"); note.className = "count";
  note.textContent = "Dot size: precision (1 / SE); darker dots are headline estimates; a dashed interval comes from a p-value printed only as a bound or as stars (an upper bound on the standard error). Intervals beyond the axis are cut at its ends. Hover a row for the estimate.";
  body.appendChild(note);
}

const trunc = (s, n) => { s = String(s || ""); n = Math.max(6, Math.floor(n)); return s.length > n ? `${s.slice(0, n - 1)}…` : s; };
