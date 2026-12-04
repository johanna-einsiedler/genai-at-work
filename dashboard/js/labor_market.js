(() => {
  const { LABELS, CONTINENT_MAP } = window.LM_SHARED;   // js/labor_shared.js

  const DEFS = {
    // Outcomes
    employment_hiring: "Measures employment status, headcount, hiring rates, retention, layoffs, quits, job-search callbacks, or job offers.",
    labor_demand: "Measures employer demand for labor: job postings, online vacancies, freelance project listings, or hours demanded.",
    wages_earnings: "Measures pay, hourly wages, annual salaries, freelance contract bids, or labor income.",
    task_shift: "Measures changes in the mix, volume, or composition of tasks performed within jobs or firms.",
    adoption_usage: "Measures AI adoption rates, workplace deployment, or frequency of AI tool use as an outcome.",
    productivity_time: "Measures output per worker, throughput, coding volume, or time to complete work.",
    skill_split: "Measures differential effects across lower- vs. higher-skill workers or wage/skill dispersion.",
    // Shocks
    chatgpt_nov2022: "Uses the public launch of ChatGPT (Nov 2022) as an exogenous pre/post onset, typically interacted with occupational or firm exposure.",
    none: "No discrete launch shock; compares more- vs. less-exposed units or adopters vs. non-adopters in a cross-section or panel without a single cutoff date.",
    multiple_or_continuous: "Tracks multiple GenAI releases (e.g. GPT-3.5, GPT-4, Copilot) or continuous rollout/spending over time rather than one onset date.",
    firm_ai_adoption_event: "Uses firm-specific timing of adopting a GenAI tool, chatbot, or vendor product (often staggered across firms).",
    platform_tool_rollout: "Uses a specific platform's introduction of an AI feature (e.g. Freelancer.com's AI Bid Writer).",
    italy_chatgpt_ban: "Uses Italy's temporary regulatory ban on ChatGPT (Mar–Apr 2023) as a quasi-experimental disruption.",
    github_copilot: "Uses the release or rollout of GitHub Copilot as the onset event for software developers.",
    // Treatment intensity
    occ_index_literature: "Published occupational or task-level AI exposure score (e.g. Eloundou et al., Felten AIOE, ILO, Anthropic EI) mapped to jobs or firms.",
    worker_adoption_or_usage: "Self-reported individual AI use (surveys) or observed interaction logs with GenAI tools.",
    binary_shock_or_group: "Discrete treated vs. control group comparison (e.g. exposed vs. unexposed categories, or Italy vs. EU) without a continuous exposure index.",
    firm_adoption_or_spend: "Firm-level GenAI deployment indicator, survey report, web-tech stack detection, or monthly AI vendor spend.",
    custom_text_classification: "The authors measure AI exposure or use directly from text (job postings, CVs, filings) with language models or keyword rules, rather than taking an off-the-shelf index.",
    ai_skill_mentions: "Share or count of job postings or CVs explicitly mentioning AI or generative-AI skills.",
    experimental_assignment: "Researchers randomly assign or withhold access to a generative AI tool in a real market or workplace.",
    other: "Custom composite, news-based displacement index, or structural model proxy.",
    // Data sources
    official_survey_or_census: "Surveys and censuses run by a government or statistical office, of households or of employers (e.g. CPS, ACS, labour force surveys, OEWS, JOLTS).",
    public_admin_data: "Government or public administrative records, labor force registries, and official employment/vacancy statistics.",
    worker_household_survey: "Representative or targeted surveys of individual workers, households, or job seekers.",
    job_postings: "Online job advertisements and vacancy feeds measuring employer hiring demand and skill requirements.",
    online_cvs: "Online professional profiles and career histories tracking hires, promotions, and worker transitions.",
    firm_survey: "Employer and enterprise surveys on AI adoption, staffing plans, and firm performance.",
    online_freelancing_data: "Digital freelance marketplace data tracking project postings, bids, contracts, and freelancer earnings.",
    ai_usage_data: "Observed AI interaction logs and occupational task-usage datasets.",
    online_platform_data: "Activity on developer and web platforms other than job boards and freelancing sites (e.g. GitHub commits, Stack Overflow, Crunchbase, BuiltWith).",
    private_admin_data: "Internal corporate HR, payroll, or vendor-spend records.",
    // Identification
    difference_in_differences: "Compares pre- vs. post-shock changes between more- and less-exposed (or adopting vs. non-adopting) units.",
    none_id: "Descriptive statistics, trends, or correlations without a causal identification strategy.",
    regression_adjustment: "Controls for observable covariates in regression models without a quasi-experimental shock or instrument.",
    pre_post: "Compares outcomes before vs. after an AI release without an untreated control group.",
    interrupted_time_series: "Tests for level or trend breaks in repeated time-series observations after an AI launch.",
    matching: "Constructs comparable treated and untreated groups based on observed pre-treatment characteristics.",
    instrumental_variable: "Uses an external instrument shifting AI exposure/adoption to isolate causal effects.",
    random_assignment: "Randomized field or market experiment assigning AI access directly.",
    regression_discontinuity: "Identifies causal effects around a sharp assignment threshold.",
    // Scale
    macro: "Market-wide studies at the occupation, industry, region, or economy level (mostly exposure × post-2022 DiDs).",
    micro: "Individual-level studies of workers, freelancers, or job applicants (callbacks, contracts, earnings, task shifts).",
    meso: "Firm- and organization-level studies tracking corporate headcount, vacancies, restructuring, and productivity.",
    // Sector focus
    economy_wide: "Covers all or a broad cross-section of occupations and industries across the labor market.",
    software_dev_it: "Focused on software engineers, programmers, IT roles, or high-tech startups.",
    freelance_online_markets: "Focused on multi-category online freelance marketplaces (e.g. Upwork, Freelancer.com).",
    creative_writing_design: "Focused on writing, copywriting, translation, graphic design, or media roles.",
    white_collar_broad: "Focused on broad white-collar, professional, or cognitive occupations.",
    accounting_finance_legal: "Focused on accounting, auditing, finance, or legal services.",
    customer_support_bpo: "Focused on customer service, call centers, or business-process outsourcing.",
    other_specific: "Focused on a specific domain such as healthcare, academia, airlines, or manufacturing.",
    // Seniority def
    age_band: "Defines entry-level / early-career workers using chronological age brackets in survey or admin records.",
    job_title_or_seniority_tier: "Identifies junior vs. senior roles from job titles ('Junior', 'Entry-level', 'Manager') or O*NET Job Zones.",
    years_experience_cv_or_admin: "Uses years of prior work history or years since graduation computed from CVs or admin panels.",
    years_experience_posting: "Uses the minimum years-of-experience requirement stated in job advertisements (e.g. 0–2 years).",
    recent_graduates: "Tracks cohorts of recent university or degree graduates entering the labor market.",
    not_reported: "The paper refers to junior or entry-level workers without stating the threshold.",
    // controls, fixed effects and robustness checks (T3 record v3)
    remote_work_wfh: "Controls for remote work or teleworkability (e.g. the Dingel–Neiman index, remote-job share).",
    interest_rates_tech_cycle: "Controls for the 2022–23 rate rises, the post-COVID tech boom and bust, or the business cycle.",
    covid_rebound: "Controls for the pandemic shock and the 2020–22 hiring surge and its reversal.",
    offshoring_trade: "Controls for offshorability, outsourcing, trade exposure or immigration.",
    pre_genai_automation_rbtc: "Controls for routine-task intensity, earlier software, robots or prior automation.",
    education_demographics: "Controls for workers' age, education, gender or experience.",
    firm_financials_size: "Controls for firm size, revenue, profitability, R&D or capital intensity.",
    none_stated: "A regression without confounder controls stated in the paper.",
    none_reported: "No robustness check beyond the main specification is reported.",
    exclude_covid_period: "Drops 2020–21, or uses a pre-COVID baseline.",
    exclude_tech_or_it: "Drops the tech sector, IT occupations or tech firms.",
    exclude_remote_capable: "Drops or separates remote-capable jobs.",
    placebo_shock_date: "Fake treatment dates before the real shock.",
    placebo_unexposed_group: "Tests the outcome where no effect is expected, e.g. low-exposure occupations.",
    alt_exposure_measure: "Repeats the analysis with another exposure index or threshold.",
    alt_controls_or_fe: "Adds or changes controls or fixed effects.",
    alt_estimator: "Another estimator, e.g. Callaway–Sant'Anna for staggered timing, synthetic control or matching.",
    alt_sample_or_data: "Another data source, period, geography or sample restriction.",
    holds: "The paper reports that its results hold under the checks.",
    weakens: "The results hold in direction but weaken under the checks.",
    fails_or_reverses: "The results do not survive the checks, or reverse.",
    yes_controlled: "Remote work is controlled for.",
    yes_main_mechanism: "Remote work is the explanation the paper tests.",
    platform_tenure_or_history: "Seniority from a freelancer's history on the platform: time on it, past jobs, earnings or reviews.",
    not_specified: "The extracted quote refers to 'junior' or 'entry-level' workers without printing the exact threshold (flagged for full-text v3).",
  };


  const INDEX_PATTERNS = [
    ["Eloundou et al. (GPT-4 β)", /eloundou|gpt-?4|gpts are gpts|beta exposure/i],
    ["Felten et al. (AIOE)", /felten|aioe/i],
    ["Anthropic EI / Handa", /anthropic|handa|claude/i],
    ["ILO / Gmyrek / NASK", /\bilo\b|gmyrek|nask/i],
    ["Brynjolfsson / SML", /brynjolfsson|sml/i],
    ["Webb", /\bwebb\b/i],
  ];

  const lbl = (k, fallbackMap) => (fallbackMap && fallbackMap[k]) || LABELS[k] || k.replace(/_/g, " ");
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const DOT_COLORS = [
    "var(--c1d)", "var(--c2d)", "var(--c3d)",
    "var(--c6d)", "var(--c4d)", "var(--c5d)",
    "var(--c7d)", "var(--c9d)", "var(--c8d)"
  ];

  const state = {
    scale: "all",
    aiskill: "exclude",
    sig: "all",
    causal: "longitudinal",
    elDim: "data_source",
    elGroup: "entry_level_junior",
    elOnly: new Set(),
    activeFilter: null,
  };

  let DATA = null;
  let PAPER_MAP = new Map();
  let FINDINGS_BY_PID = new Map();
  let ENTRY_PIDS = new Set();
  let DB = null;              // the study list of the last section (window.T3DB.mount)
  // One data source per study (the source of its main outcomes), so data-type charts count each study once.
  const primarySource = (p) => p.primary_data_source || p.data_source[0] || "other";
  let PINNED_SEG = null;

  function unpinTooltip() {
    const tt = document.getElementById("lm-tooltip");
    if (PINNED_SEG) {
      PINNED_SEG.classList.remove("pinned");
      PINNED_SEG = null;
    }
    if (tt) {
      tt.classList.remove("pinned");
      tt.style.display = "none";
      tt.setAttribute("aria-hidden", "true");
    }
  }

  function init() {
    fetch("data/labor_market/t3_genai.json")
      .then((r) => { if (!r.ok) throw new Error("Failed to load t3_genai.json"); return r.json(); })
      .then((d) => {
        DATA = d;
        PAPER_MAP = new Map(d.papers.map((p) => [p.id, p]));
        FINDINGS_BY_PID = new Map();
        ENTRY_PIDS = new Set();
        d.findings.forEach((f) => {
          if (!FINDINGS_BY_PID.has(f.pid)) FINDINGS_BY_PID.set(f.pid, []);
          FINDINGS_BY_PID.get(f.pid).push(f);
          if (f.career_stage === "entry_level_junior" || f.career_stage === "junior_vs_senior_gap") {
            ENTRY_PIDS.add(f.pid);
          }
        });
        hydrateMeta();
        wireControls();
        wireElOnly();
        renderAll();
      })
      .catch((err) => {
        document.getElementById("lm-hero-meta").textContent = "Error loading data: " + err.message;
      });
  }

  function hydrateMeta() {
    const m = DATA.meta;
    document.querySelectorAll('[data-kpi="papers"]').forEach((el) => (el.textContent = m.n_papers));
    document.querySelectorAll('[data-kpi="findings"]').forEach((el) => (el.textContent = m.n_findings));
    document.querySelectorAll('[data-kpi="countries"]').forEach((el) => (el.textContent = m.n_countries));
    document.querySelectorAll('[data-kpi="quotes"]').forEach((el) => (el.textContent = m.quote_on_page_pct + "%"));
    document.getElementById("lm-hero-meta").textContent =
      `${m.n_papers} primary empirical GenAI studies · ${m.n_findings} main findings · single-country studies of ${m.n_countries} countries`;
    // what was left out on the way to these studies, and what is held back for a human check, counted from the data file
    const WHY = {                                         // phrases that read after a count; [one, many] where they differ
      adoption_or_use_only: "on the adoption or use of AI only",
      no_labour_market_outcome: "with no labour-market outcome",
      applicant_side_ai: "on AI used by job applicants",
      employer_hiring_tool: "on an employer's hiring tool",
      not_ai_in_work: "not about AI in work",
      small_descriptive_sample: "with a small descriptive sample",
      small_sample: "with 200 or fewer individuals",
      thesis: ["thesis", "theses"],
      no_results: "with no result in the record",
      fits_no: "that it judges not to fit this track",
      fits_partly: "that it judges to fit only partly",
    };
    const note = document.getElementById("lm-scope-note");
    if (note) {
      const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`;
      const why = (k, n) => { const w = WHY[k] || lbl(k).toLowerCase(); return Array.isArray(w) ? w[n === 1 ? 0 : 1] : w; };
      const list = (o) => Object.entries(o || {}).map(([k, n]) => `${n} ${why(k, n)}`).join(", ");
      const sum = (o) => Object.values(o || {}).reduce((a, b) => a + b, 0);
      // who left each study out (meta.excluded_by_source): a person, the extraction model's own labels, or a rule
      const src = m.excluded_by_source || {};
      const nRev = (m.excluded_non_primary || []).length, nOut = (m.excluded_on_review || []).length;
      const nHand = sum(src.hand_review), nFit = sum(src.model_fit_label), nRole = sum(src.model_role_label), nRule = sum(src.rule);
      const out = [];
      if (nRev) out.push(`${plural(nRev, "is not a primary empirical study (a review or an essay)", "are not primary empirical studies (reviews or essays)")}.`);
      if (nHand) out.push(`${plural(nHand, "was", "were")} left out by a person in a review of scope (${list(src.hand_review)}).`);
      if (nFit + nRole) {
        out.push(`<strong>${nFit + nRole} ${nFit + nRole === 1 ? "is" : "are"} left out by the extraction model's own labels, which no person has reviewed</strong>: `
          + [nFit ? `${nFit} by its label of fit (${list(src.model_fit_label)})` : "", nRole ? `${nRole} by its label of the role of AI (${list(src.model_role_label)})` : ""].filter(Boolean).join(" and ") + ".");
      }
      if (nRule) out.push(`${plural(nRule, "is", "are")} left out by a rule (${list(src.rule)}).`);
      const byHand = [
        m.n_hand_corrected ? `the direction or career stage of ${plural(m.n_hand_corrected, "finding", "findings")} on the page` : "",
        m.n_not_ai_effects ? `the removal of ${plural(m.n_not_ai_effects, "main result that is", "main results that are")} the effect of another variable (remote work, routine tasks) and not of AI` : "",
        "the groups of the task chart in Section 03",
      ].filter(Boolean);
      // every piece is a number from the data file or a fixed phrase of this script, so the markup below is safe
      note.innerHTML = `<strong>Scope &amp; caveat:</strong> This prototype starts from the ${esc(m.n_genai_records)} records of the Track 3 screening pool `
        + `that have a full text and that the extraction model labels as generative AI. ${esc(nRev + nOut)} are left out. ${out.join(" ")} `
        + `That leaves the <strong>${esc(m.n_papers)}</strong> primary empirical studies shown here`
        + `${m.n_papers_without_findings ? `, ${esc(m.n_papers_without_findings)} of them without a main finding on the page` : ""}`
        + `${m.n_missing_pdf ? `; ${esc(m.n_missing_pdf)} kept abstracts still await PDFs` : ""}. `
        + `Every finding shown has its quote in the paper's text, ${esc(m.quote_on_page_pct)}% of them on the page the record cites. `
        + `${esc(plural(m.n_findings_left_out, "finding whose quote was not found is", "findings whose quote was not found are"))} left out, and `
        + `${esc(plural(m.n_numbers_held, "finding is", "findings are"))} shown without the number because the quote does not contain it or its sign differs from the text; both lists wait for a human check. `
        + `Set by hand, and not by the model: ${byHand.join("; ")}. `
        + `Hover over any dot in Section 01 for definitions, datasets, indices, and country details.`;
    }
  }

  function wireControls() {
    document.querySelectorAll("#lm-controls .lm-fgroup").forEach((grp) => {
      const key = grp.dataset.filter;
      grp.querySelectorAll("button.seg").forEach((btn) => {
        btn.addEventListener("click", () => {
          grp.querySelectorAll("button.seg").forEach((b) => b.classList.remove("on"));
          btn.classList.add("on");
          state[key] = btn.dataset.val;
          renderDirections();
        });
      });
    });

    document.querySelectorAll("#lm-el-controls .lm-fgroup").forEach((grp) => {
      const key = grp.dataset.elfilter;
      grp.querySelectorAll("button.seg").forEach((btn) => {
        btn.addEventListener("click", () => {
          grp.querySelectorAll("button.seg").forEach((b) => b.classList.remove("on"));
          btn.classList.add("on");
          if (key === "dim") state.elDim = btn.dataset.val;
          else if (key === "group") state.elGroup = btn.dataset.val;
          renderEntryLevelDeepDive();
        });
      });
    });

    // the last section: the studies as on the Database page (js/papers-t3.js); the charts above narrow it through renderExplorer
    DB = window.T3DB ? window.T3DB.mount(document.getElementById("lm-db")) : null;

    document.addEventListener("click", (ev) => {
      const tt = document.getElementById("lm-tooltip");
      if (PINNED_SEG && !ev.target.closest(".lm-bar-seg") && !tt.contains(ev.target)) {
        unpinTooltip();
      }
    });
    document.addEventListener("keydown", (ev) => {
      if (ev.key === "Escape" && PINNED_SEG) unpinTooltip();
    });
  }

  function countBy(items, fn) {
    const m = new Map();
    items.forEach((it) => {
      const vals = fn(it);
      (Array.isArray(vals) ? vals : [vals]).forEach((v) => {
        if (!v) return;
        m.set(v, (m.get(v) || 0) + 1);
      });
    });
    return [...m.entries()].sort((a, b) => b[1] - a[1]);
  }

  function miniBarsHtml(entries, maxItems = 5) {
    const top = entries.slice(0, maxItems);
    if (!top.length) return `<span class="meta">None recorded</span>`;
    const mx = Math.max(1, ...top.map((e) => e[1]));
    return top.map(([name, cnt]) => {
      const w = Math.max(8, Math.round((100 * cnt) / mx));
      return `
        <div class="lm-tt-bar-row">
          <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(name)}</span>
          <span class="lm-tt-bar-bg"><span class="lm-tt-bar-fill" style="width:${w}%"></span></span>
          <span style="text-align:right;color:var(--muted);font-variant-numeric:tabular-nums">${cnt}</span>
        </div>`;
    }).join("");
  }

  function pillsHtml(entries, maxItems = 5, labelMap) {
    const top = entries.slice(0, maxItems);
    if (!top.length) return `<span class="meta">—</span>`;
    return `<div class="lm-tt-pills">${top.map(([k, v]) => `<span class="lm-tt-pill">${esc(lbl(k, labelMap))} (${v})</span>`).join("")}</div>`;
  }

  function buildTooltipHtml(field, key, count, displayLabel) {
    const papers = DATA.papers;
    const findings = DATA.findings;
    let subPapers = [];
    if (field === "finding_type") subPapers = papers.filter((p) => (FINDINGS_BY_PID.get(p.id) || []).some((f) => f.type === key));
    else if (field === "data_source") subPapers = papers.filter((p) => primarySource(p) === key);
    else if (field === "country") subPapers = papers.filter((p) => p.countries.includes(key));
    else if (field === "seniority_def") subPapers = papers.filter((p) => (FINDINGS_BY_PID.get(p.id) || []).some((f) => f.career_stage !== "all_workers" && f.seniority_def === key));
    else subPapers = papers.filter((p) => (Array.isArray(p[field]) ? p[field].includes(key) : p[field] === key));

    const defKey = field === "id_strategy" && key === "none" ? "none_id" : key;
    let defText = DEFS[defKey] || "";
    if (field === "country") {
      defText = key === "Multi-country"
        ? "Studies that cover more than one country, or a region or the whole world (cross-country panels, global platforms), also beside one named country."
        : `Studies of ${key} alone (${Math.round((100 * subPapers.length) / papers.length)}% of the studies); a study that also covers another country or a region is under Multi-country.`;
    }

    const unitWord = count === 1 ? "study" : "studies";
    let body = "";

    if (field === "finding_type") {
      const topCtry = countBy(subPapers, (p) => p.countries.filter((c) => c !== "Not stated"));
      const topData = countBy(subPapers, (p) => p.data_source);
      const entryN = subPapers.filter((p) => ENTRY_PIDS.has(p.id)).length;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top countries covered</div>${pillsHtml(topCtry, 5)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Data types used</div>${pillsHtml(topData, 4)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Entry-level / junior coverage</div><span class="meta">${entryN} of ${subPapers.length} studies (${Math.round((100 * entryN) / Math.max(1, subPapers.length))}%) report junior/entry-level findings</span></div>`;
    } else if (field === "shock_event") {
      const topInt = countBy(subPapers, (p) => p.treatment_intensity_type);
      const ex = subPapers.slice(0, 3).map((p) => `<div class="lm-tt-ex">${esc(p.title.length > 74 ? p.title.slice(0, 72) + "…" : p.title)}</div>`).join("");
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Paired treatment intensity</div>${pillsHtml(topInt, 4)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Example studies</div>${ex}</div>`;
    } else if (field === "treatment_intensity_type") {
      if (key === "occ_index_literature") {
        const idxCounts = new Map();
        subPapers.forEach((p) => {
          const txt = `${p.treatment_intensity_detail} ${p.exposure_measure}`;
          let matched = false;
          INDEX_PATTERNS.forEach(([name, re]) => {
            if (re.test(txt)) { idxCounts.set(name, (idxCounts.get(name) || 0) + 1); matched = true; }
          });
          if (!matched) idxCounts.set("Other index", (idxCounts.get("Other index") || 0) + 1);
        });
        const sorted = [...idxCounts.entries()].sort((a, b) => b[1] - a[1]);
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Specific exposure indices used (multi-label)</div>${miniBarsHtml(sorted, 6)}</div>`;
      } else {
        const topShocks = countBy(subPapers, (p) => p.shock_event);
        const ex = subPapers
          .map((p) => p.treatment_intensity_detail || p.exposure_measure)
          .filter(Boolean)
          .slice(0, 3)
          .map((s) => `<div class="lm-tt-ex">${esc(s.length > 78 ? s.slice(0, 76) + "…" : s)}</div>`).join("");
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Paired shock / onset</div>${pillsHtml(topShocks, 4)}</div>`;
        if (ex) body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Example measures</div>${ex}</div>`;
      }
    } else if (field === "data_source") {
      const topProv = countBy(subPapers, (p) => p.providers.filter((x) => x !== "Other / custom"));
      const topCtry = countBy(subPapers, (p) => p.countries.filter((c) => c !== "Not stated"));
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top specific data providers</div>${topProv.length ? miniBarsHtml(topProv, 6) : `<span class="meta">Mostly custom / national datasets</span>`}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top countries</div>${pillsHtml(topCtry, 4)}</div>`;
    } else if (field === "id_strategy") {
      const topTiming = countBy(subPapers, (p) => p.treatment_timing);
      const topShocks = countBy(subPapers, (p) => p.shock_event);
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Treatment timing</div>${pillsHtml(topTiming, 4)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Main shocks</div>${pillsHtml(topShocks, 4)}</div>`;
    } else if (field === "scale") {
      const topUnits = countBy(subPapers, (p) => p.unit);
      const topInt = countBy(subPapers, (p) => p.treatment_intensity_type);
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Unit of analysis</div>${pillsHtml(topUnits, 4)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Treatment intensity</div>${pillsHtml(topInt, 4)}</div>`;
    } else if (field === "sector_focus") {
      const entryN = subPapers.filter((p) => ENTRY_PIDS.has(p.id)).length;
      const topData = countBy(subPapers, (p) => p.data_source);
      const topOut = countBy(subPapers, (p) => [...new Set((FINDINGS_BY_PID.get(p.id) || []).map((f) => f.type))]);
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Entry-level focus</div><span class="meta">${entryN} of ${subPapers.length} studies (${Math.round((100 * entryN) / Math.max(1, subPapers.length))}%) report junior/entry-level findings</span></div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top outcomes</div>${pillsHtml(topOut, 4)}</div>`;
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top data types</div>${pillsHtml(topData, 4)}</div>`;
    } else if (field === "country") {
      const entryN = subPapers.filter((p) => ENTRY_PIDS.has(p.id)).length;
      const topInt = countBy(subPapers, (p) => p.treatment_intensity_type);
      if (key === "Multi-country") {
        // Classify the multi-country studies themselves (not single-country US studies!)
        const mcCats = new Map();
        subPapers.forEach((p) => {
          const hay = (p.title + " " + p.data_source.join(" ") + " " + p.providers.join(" ")).toLowerCase();
          let cat = "Global / multi-region panel";
          if (/upwork|freelancer|fiverr|online_freelancing|github|stack overflow|online_platform/.test(hay)) {
            cat = "Global digital / freelance platforms";
          } else if (/europe|eu-27|eu27|oecd/.test(hay)) {
            cat = "Europe / OECD cross-country";
          } else if (/developing|global south|advanced and developing/.test(hay)) {
            cat = "Advanced & developing economies";
          }
          mcCats.set(cat, (mcCats.get(cat) || 0) + 1);
        });
        const sortedMc = [...mcCats.entries()].sort((a, b) => b[1] - a[1]);
        const topProv = countBy(subPapers, (p) => p.providers.filter((x) => x !== "Other / custom"));
        const ex = subPapers.slice(0, 3).map((p) => `<div class="lm-tt-ex">${esc(p.title.length > 74 ? p.title.slice(0, 72) + "…" : p.title)}</div>`).join("");
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Multi-country scope (${subPapers.length} studies)</div>${miniBarsHtml(sortedMc, 5)}</div>`;
        if (topProv.length) body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Top global platforms / providers</div>${pillsHtml(topProv, 5)}</div>`;
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Example studies</div>${ex}</div>`;
      } else {
        const topData = countBy(subPapers, (p) => p.data_source);
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Entry-level / junior focus</div><span class="meta">${entryN} of ${subPapers.length} studies (${Math.round((100 * entryN) / Math.max(1, subPapers.length))}%) report junior/entry-level findings</span></div>`;
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Treatment intensity</div>${pillsHtml(topInt, 4)}</div>`;
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Data types</div>${pillsHtml(topData, 4)}</div>`;
      }
    } else if (field === "seniority_def") {
      const matchingF = findings.filter((f) => f.career_stage !== "all_workers" && f.seniority_def === key);
      const cutoffs = [...new Set(matchingF.map((f) => f.seniority_cutoff).filter((s) => s && s !== "needs_full_text"))].slice(0, 6);
      const topData = countBy(subPapers, (p) => p.data_source);
      if (cutoffs.length) {
        body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Example cutoffs printed in papers</div><div class="lm-tt-pills">${cutoffs.map((c) => `<span class="lm-tt-pill">${esc(c)}</span>`).join("")}</div></div>`;
      }
      body += `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Data types used</div>${pillsHtml(topData, 4)}</div>`;
    }

    return `
      <div class="lm-tt-head">
        <span class="lm-tt-title">${esc(displayLabel)}</span>
        <span class="lm-tt-n">${count} ${unitWord}</span>
      </div>
      ${defText ? `<div class="lm-tt-def">${esc(defText)}</div>` : ""}
      ${body}
      <div class="lm-tt-hint">Click the row to list its studies in Section 05</div>`;
  }

  function positionTooltip(tt, ev) {
    const pad = 14;
    const rect = tt.getBoundingClientRect();
    let x = ev.clientX + 16;
    let y = ev.clientY + 14;
    if (x + rect.width > window.innerWidth - pad) x = ev.clientX - rect.width - 16;
    if (y + rect.height > window.innerHeight - pad) y = window.innerHeight - rect.height - pad;
    if (x < pad) x = pad;
    if (y < pad) y = pad;
    tt.style.left = x + "px";
    tt.style.top = y + "px";
  }

  function renderGrid3() {
    const papers = DATA.papers;

    const panels = [
      {
        title: "Outcomes studied",
        caption: "Papers reporting ≥1 main finding",
        field: "finding_type",
        entries: (() => {
          const m = new Map();
          papers.forEach((p) => {
            const types = new Set((FINDINGS_BY_PID.get(p.id) || []).map((f) => f.type));
            types.forEach((t) => m.set(t, (m.get(t) || 0) + 1));
          });
          return [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, 7);
        })(),
      },
      {
        title: "Countries studied",
        caption: "One country a study, or Multi-country · hover for detail",
        field: "country",
        entries: countBy(papers, (p) => p.countries.filter((c) => c !== "Not stated")).slice(0, 8),
      },
      {
        title: "Shock / onset event",
        caption: "Temporal trigger (hover for examples)",
        field: "shock_event",
        entries: countBy(papers, (p) => p.shock_event).slice(0, 7),
      },
      {
        title: "Data types",
        caption: "Main outcome source, one per study · hover for providers",
        field: "data_source",
        entries: countBy(papers, (p) => primarySource(p)).slice(0, 7),
      },
      {
        title: "Identification strategy",
        caption: "Primary econometric / causal method",
        field: "id_strategy",
        entries: countBy(papers, (p) => p.id_strategy).slice(0, 7),
        labelMap: { none: "Descriptive / none" },
      },
      {
        title: "Sector & domain focus",
        caption: "Hover for entry-level & data breakdown",
        field: "sector_focus",
        entries: countBy(papers, (p) => p.sector_focus).slice(0, 7),
      },
    ];

    drawDotGrid(document.getElementById("lm-grid3"), panels, 0);

    // how the studies deal with confounders (T3 record v3, read from the full text, 4 Dec 2026). A study can name several
    // controls, fixed effects or checks, so the rows of a panel can add up to more than the number of studies.
    const NONE = { none: "None", none_stated: "None stated", none_reported: "None reported", not_applicable: "Not applicable (descriptive)", no: "No test reported" };
    const checks = [
      { title: "Confounders controlled for", caption: "In the preferred specification", field: "controls_confounders",
        entries: countBy(papers, (p) => p.controls_confounders), labelMap: NONE },
      { title: "Remote work", caption: "A key confounder for entry-level findings", field: "controls_remote_work",
        entries: countBy(papers, (p) => p.controls_remote_work), labelMap: { ...NONE, no: "Not controlled for" } },
      { title: "Fixed effects", caption: "In the preferred specification", field: "fixed_effects",
        entries: countBy(papers, (p) => p.fixed_effects), labelMap: NONE },
      { title: "Pre-trends test", caption: "Event study or parallel-trends check before the shock", field: "pre_trends_tested",
        entries: countBy(papers, (p) => p.pre_trends_tested), labelMap: NONE },
      { title: "Robustness checks", caption: "Reported beyond the main specification", field: "robustness_checks",
        entries: countBy(papers, (p) => p.robustness_checks), labelMap: NONE },
      { title: "Do the results hold?", caption: "The paper's own reading of its robustness checks", field: "robustness_result",
        entries: countBy(papers, (p) => p.robustness_result), labelMap: NONE },
    ];
    drawDotGrid(document.getElementById("lm-grid-checks"), checks, 3);
    renderChecksSummary(papers);
  }

  // the compact view of the same fields: one bar per question, each study once (4 Dec 2026)
  function renderChecksSummary(papers) {
    const host = document.getElementById("lm-checks-summary");
    if (!host) return;
    const has = (p, f, codes) => (p[f] || []).some((c) => codes.includes(c));
    const NAMED = ["remote_work_wfh", "interest_rates_tech_cycle", "covid_rebound", "offshoring_trade", "pre_genai_automation_rbtc", "education_demographics", "firm_financials_size", "other"];
    const Q = [
      ["Controls for confounders", [
        ["good", "Names controls", (p) => has(p, "controls_confounders", NAMED)],
        ["bad", "None stated", (p) => has(p, "controls_confounders", ["none_stated"])],
        ["na", "Not applicable", () => true]]],
      ["Remote work", [
        ["good", "Controlled or tested", (p) => ["yes_controlled", "yes_main_mechanism"].includes(p.controls_remote_work) || has(p, "controls_confounders", ["remote_work_wfh"]) || has(p, "robustness_checks", ["exclude_remote_capable"])],
        ["bad", "Not controlled", (p) => p.controls_remote_work === "no"],
        ["na", "Not applicable", () => true]]],
      ["Fixed effects", [
        ["good", "Uses fixed effects", (p) => (p.fixed_effects || []).some((c) => !["none", "not_applicable"].includes(c))],
        ["bad", "None", (p) => has(p, "fixed_effects", ["none"])],
        ["na", "Not applicable", () => true]]],
      ["Pre-trends test", [
        ["good", "Supported", (p) => p.pre_trends_tested === "yes_supported"],
        ["mid", "Violated or mixed", (p) => p.pre_trends_tested === "yes_violated_or_mixed" || p.pre_trends_tested === "yes_result_unclear"],
        ["bad", "No test", (p) => p.pre_trends_tested === "no"],
        ["na", "Not applicable", () => true]]],
      ["Robustness checks", [
        ["good", "Reports checks", (p) => (p.robustness_checks || []).some((c) => !["none_reported", "not_applicable"].includes(c))],
        ["bad", "None reported", (p) => has(p, "robustness_checks", ["none_reported"])],
        ["na", "Not applicable", () => true]]],
      ["Do the results hold?", [
        ["good", "Hold", (p) => p.robustness_result === "holds"],
        ["mid", "Mixed or weaken", (p) => ["mixed", "weakens"].includes(p.robustness_result)],
        ["bad", "Fail or reverse", (p) => p.robustness_result === "fails_or_reverses"],
        ["na", "Not applicable", () => true]]],
    ];
    const n = papers.length;
    host.innerHTML = Q.map(([q, cats], qi) => {
      const left = new Set(papers.map((p) => p.id)), groups = [];
      cats.forEach(([cls, name, test]) => {      // the first category a study meets is its own
        const ids = papers.filter((p) => left.has(p.id) && test(p)).map((p) => p.id);
        ids.forEach((id) => left.delete(id));
        groups.push({ cls, name, ids });
      });
      const segs = groups.filter((g) => g.ids.length).map((g, gi) => {
        const pct = (100 * g.ids.length) / n;
        return `<span class="lm-chk-seg ${g.cls}" data-q="${qi}" data-g="${gi}" data-full="${esc(g.name)} ${g.ids.length}" data-n="${g.ids.length}" style="width:${pct}%" title="${esc(q)}: ${esc(g.name)}, ${g.ids.length} of ${n} studies"><span class="lm-chk-t">${esc(g.name)} ${g.ids.length}</span></span>`;
      }).join("");
      host._groups = host._groups || [];
      host._groups[qi] = groups.filter((g) => g.ids.length);
      return `<div class="lm-chk-row"><div class="lm-chk-q">${esc(q)}</div><div class="lm-chk-bar">${segs}</div></div>`;
    }).join("") + `<p class="lm-chk-key"><i class="sw" style="background:var(--better)"></i> done or supported · <i class="sw" style="background:var(--null)"></i> violated, mixed or weaker · <i class="sw" style="background:var(--worse)"></i> not done or fails · <i class="sw" style="background:var(--grey)"></i> not applicable (a descriptive study). Hover a part for its label.</p>`;
    fitChkLabels();
    host.querySelectorAll(".lm-chk-seg").forEach((el) => el.addEventListener("click", () => {
      const g = host._groups[+el.dataset.q][+el.dataset.g];
      state.activeFilter = { field: "pid_set", value: new Set(g.ids), label: `${Q[+el.dataset.q][0]}: ${g.name}` };
      renderGrid3(); renderExplorer();
      document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
    }));
  }

  // a segment shows its label and count when they fit its width, else the count, else nothing (the hover title has both);
  // measured, so it holds at phone width too
  function fitChkLabels() {
    document.querySelectorAll("#lm-checks-summary .lm-chk-seg").forEach((el) => {
      const t = el.querySelector(".lm-chk-t");
      if (!t || !el.clientWidth) return;
      for (const text of [el.dataset.full, el.dataset.n, ""]) {
        t.textContent = text;
        if (t.offsetWidth <= el.clientWidth - 6) break;
      }
    });
  }
  let chkTimer = 0;
  window.addEventListener("resize", () => { clearTimeout(chkTimer); chkTimer = setTimeout(fitChkLabels, 120); });

  function drawDotGrid(grid, panels, colOffset) {
    if (!grid) return;
    const tt = document.getElementById("lm-tooltip");

    grid.innerHTML = panels.map((pan, idx) => {
      const maxV = Math.max(1, ...pan.entries.map((e) => e[1]));
      const col = DOT_COLORS[(idx + colOffset) % DOT_COLORS.length];
      const rowsHtml = pan.entries.map(([k, v]) => {
        const pct = Math.max(6, (100 * v) / maxV);
        const isOn = state.activeFilter && state.activeFilter.field === pan.field && state.activeFilter.value === k;
        const text = lbl(k, pan.labelMap);
        return `
          <div class="lm-dot-row${isOn ? " active" : ""}" data-field="${esc(pan.field)}" data-value="${esc(k)}" data-count="${v}" data-text="${esc(text)}" data-label="${esc(pan.title + ": " + text)}">
            <span class="lm-dot-name">${esc(text)}</span>
            <span class="lm-dot-track">
              <span class="lm-dot-stem" style="width:${pct.toFixed(1)}%">
                <span class="lm-dot-circle" style="background:${col}"></span>
              </span>
            </span>
            <span class="lm-dot-val">${v}</span>
          </div>`;
      }).join("");
      return `
        <div class="lm-mini">
          <h3>${esc(pan.title)}</h3>
          <p class="caption">${esc(pan.caption)}</p>
          <div>${rowsHtml}</div>
        </div>`;
    }).join("");

    grid.querySelectorAll(".lm-dot-row").forEach((row) => {
      row.addEventListener("mouseenter", (ev) => {
        tt.innerHTML = buildTooltipHtml(row.dataset.field, row.dataset.value, Number(row.dataset.count), row.dataset.text);
        tt.style.display = "block";
        tt.setAttribute("aria-hidden", "false");
        positionTooltip(tt, ev);
      });
      row.addEventListener("mousemove", (ev) => {
        if (tt.style.display === "block") positionTooltip(tt, ev);
      });
      row.addEventListener("mouseleave", () => {
        tt.style.display = "none";
        tt.setAttribute("aria-hidden", "true");
      });
      row.addEventListener("click", () => {
        tt.style.display = "none";
        const f = row.dataset.field, v = row.dataset.value, l = row.dataset.label;
        if (state.activeFilter && state.activeFilter.field === f && state.activeFilter.value === v) {
          state.activeFilter = null;
        } else {
          state.activeFilter = { field: f, value: v, label: l };
        }
        renderGrid3();
        renderExplorer();
        if (state.activeFilter) {
          document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
    });
  }

  // the matrix folds rare, one-off categories into "other" (4 Dec 2026): GPT-4's release among the shocks, experimental access
  // among the exposure measures
  const mxShock = (p) => (p.shock_event === "gpt4_mar2023" ? "other" : p.shock_event);
  const mxInt = (p) => (p.treatment_intensity_type === "experimental_assignment" ? "other" : p.treatment_intensity_type);

  function renderMatrix() {
    // rows and columns by size, largest first; "other" goes last (4 Dec 2026)
    const bySize = (fn, last) => countBy(DATA.papers, fn).map(([k]) => k).sort((a, b) => (a === last) - (b === last));
    const shocks = bySize(mxShock, "other");
    const ints = bySize(mxInt, "other");
    const counts = new Map();
    let maxC = 1;
    DATA.papers.forEach((p) => {
      const k = mxShock(p) + "|" + mxInt(p);
      const n = (counts.get(k) || 0) + 1;
      counts.set(k, n);
      if (n > maxC) maxC = n;
    });

    const head = `<tr><th>Shock event \\ Intensity</th>${ints.map((c) => `<th>${esc(lbl(c))}</th>`).join("")}</tr>`;
    const body = shocks.map((s) => {
      const cells = ints.map((i) => {
        const n = counts.get(s + "|" + i) || 0;
        if (!n) return `<td style="color:var(--line)">·</td>`;
        const sz = Math.round(18 + 20 * Math.sqrt(n / maxC));
        const hi = n >= 10 ? " hi" : "";
        return `<td><span class="lm-bubble${hi}" data-shock="${esc(s)}" data-int="${esc(i)}" style="width:${sz}px;height:${sz}px" title="${esc(lbl(s))} × ${esc(lbl(i))}: ${n} studies">${n}</span></td>`;
      }).join("");
      return `<tr><td>${esc(lbl(s))}</td>${cells}</tr>`;
    }).join("");

    const wrap = document.getElementById("lm-matrix-wrap");
    const tt = document.getElementById("lm-tooltip");
    wrap.innerHTML = `<table class="lm-matrix"><thead>${head}</thead><tbody>${body}</tbody></table>`;
    wrap.querySelectorAll(".lm-bubble").forEach((b) => {
      b.addEventListener("mouseenter", (ev) => {
        const s = b.dataset.shock, i = b.dataset.int;
        const sub = DATA.papers.filter((p) => mxShock(p) === s && mxInt(p) === i);
        const topOut = countBy(sub, (p) => [...new Set((FINDINGS_BY_PID.get(p.id) || []).map((f) => f.type))]);
        const topCtry = countBy(sub, (p) => p.countries.filter((c) => c !== "Not stated"));
        const ex = sub.slice(0, 3).map((p) => `<div class="lm-tt-ex">${esc(p.title.length > 74 ? p.title.slice(0, 72) + "…" : p.title)}</div>`).join("");
        let extra = "";
        if (i === "occ_index_literature") {
          const idxCounts = new Map();
          sub.forEach((p) => {
            const txt = `${p.treatment_intensity_detail} ${p.exposure_measure}`;
            let matched = false;
            INDEX_PATTERNS.forEach(([name, re]) => {
              if (re.test(txt)) { idxCounts.set(name, (idxCounts.get(name) || 0) + 1); matched = true; }
            });
            if (!matched) idxCounts.set("Other index", (idxCounts.get("Other index") || 0) + 1);
          });
          const sorted = [...idxCounts.entries()].sort((a, b) => b[1] - a[1]);
          extra = `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Exposure indices in this cell</div>${miniBarsHtml(sorted, 5)}</div>`;
        }
        const cellDef = s === "none"
          ? `No single launch shock; measures treatment via: ${DEFS[i] || lbl(i)}`
          : `Uses ${lbl(s)} as onset combined with: ${DEFS[i] || lbl(i)}`;
        tt.innerHTML = `
          <div class="lm-tt-head">
            <span class="lm-tt-title">${esc(lbl(s))} × ${esc(lbl(i))}</span>
            <span class="lm-tt-n">${sub.length} ${sub.length === 1 ? "study" : "studies"}</span>
          </div>
          <div class="lm-tt-def">${esc(cellDef)}</div>
          ${extra}
          <div class="lm-tt-sec"><div class="lm-tt-sec-label">Top outcomes</div>${pillsHtml(topOut, 4)}</div>
          <div class="lm-tt-sec"><div class="lm-tt-sec-label">Top countries</div>${pillsHtml(topCtry, 4)}</div>
          <div class="lm-tt-sec"><div class="lm-tt-sec-label">Example studies</div>${ex}</div>
          <div class="lm-tt-hint">Click bubble to filter studies in Section 05</div>`;
        tt.style.display = "block";
        tt.setAttribute("aria-hidden", "false");
        positionTooltip(tt, ev);
      });
      b.addEventListener("mousemove", (ev) => {
        if (tt.style.display === "block") positionTooltip(tt, ev);
      });
      b.addEventListener("mouseleave", () => {
        tt.style.display = "none";
        tt.setAttribute("aria-hidden", "true");
      });
      b.addEventListener("click", () => {
        tt.style.display = "none";
        const s = b.dataset.shock, i = b.dataset.int;
        state.activeFilter = { field: "shock_int", value: s + "|" + i, label: `${lbl(s)} × ${lbl(i)}` };
        renderGrid3();
        renderExplorer();
        document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  function filteredFindings() {
    return DATA.findings.filter((f) => {
      const p = PAPER_MAP.get(f.pid);
      if (!p) return false;
      if (state.scale !== "all" && p.scale !== state.scale) return false;
      if (state.aiskill === "exclude" && f.job_scope === "ai_specific_jobs_or_skills") return false;
      if (state.sig === "tested" && !["significant_p05", "marginal_p10", "null_not_sig"].includes(f.stat_sig)) return false;
      if (state.causal === "longitudinal" && p.treatment_timing === "cross_sectional") return false;
      return true;
    });
  }

  // Every chart counts studies (3 Dec 2026): within a row a study is placed once, by the direction of its main findings there,
  // and as mixed when they point different ways (loss with no clear change, or loss with gain). Map of study id -> bucket.
  function studyBuckets(rows) {
    const byP = new Map();
    rows.forEach((f) => {
      if (!byP.has(f.pid)) byP.set(f.pid, new Set());
      byP.get(f.pid).add(f.econ_dir);
    });
    const out = new Map();
    byP.forEach((dirs, pid) => {
      const hasLoss = dirs.has("contraction_or_loss");
      const hasGain = dirs.has("expansion_or_gain");
      const hasNull = dirs.has("no_clear_change");
      const nDistinct = (hasLoss ? 1 : 0) + (hasGain ? 1 : 0) + (hasNull ? 1 : 0);
      out.set(pid, nDistinct > 1 ? "other" : hasLoss ? "loss" : hasGain ? "gain" : hasNull ? "null" : "other");
    });
    return out;
  }

  function bucketCounts(rows) {
    const c = { loss: 0, null: 0, gain: 0, other: 0 };
    const b = studyBuckets(rows);
    b.forEach((k) => c[k]++);
    return { ...c, total: b.size };
  }

  function formatEst(f) {
    if (!f.estimate) return "";
    const uMap = { percent: "%", percentage_points: " pp", log_points: " log pts", standard_deviations: " SD", level: "", share: " share", other: "", none: "" };
    const u = uMap[f.unit] ?? "";
    const raw = String(f.estimate).trim();
    if (!u || raw.endsWith("%") || raw.toLowerCase().includes("pp") || raw.toLowerCase().includes("log")) return raw;
    return raw + u;
  }

  function filterRowsBySeg(rows, segCls) {
    const b = studyBuckets(rows);
    return rows.filter((f) => b.get(f.pid) === segCls);
  }

  // The range of the printed estimates is not shown for now (3 Dec 2026): it read "36-67" as 36 and set numbers of different
  // sign conventions and kinds (an effect, a share of firms) side by side. It comes back when the records carry a parsed value,
  // its kind and its sign convention per finding.

  function buildSegPopoverHtml(sp, segCls, segName, nVal, pct, unitWord, isPinned) {
    const matchedF = filterRowsBySeg(sp.rows, segCls);
    const matchedPids = [...new Set(matchedF.map((f) => f.pid))];
    const matchedPapers = matchedPids.map((id) => PAPER_MAP.get(id)).filter(Boolean);

    const topCtry = countBy(matchedPapers, (p) => p.countries.filter((c) => c !== "Not stated"));
    const topData = countBy(matchedPapers, (p) => p.data_source);
    const topCtryStr = topCtry.slice(0, 2).map(([k]) => k).join(" and ") || "multiple regions";
    const topDataStr = topData.slice(0, 2).map(([k]) => lbl(k).toLowerCase()).join(" and ") || "various datasets";

    const nS = matchedPapers.length, sWord = nS === 1 ? "study" : "studies", whose = "whose main findings here all point";
    let summary = "";
    if (segCls === "loss") {
      summary = `${nS} ${sWord} ${whose} to contraction or loss, drawn primarily from ${topDataStr} covering ${topCtryStr}.`;
    } else if (segCls === "gain") {
      summary = `${nS} ${sWord} ${whose} to expansion or gain, drawn primarily from ${topDataStr} covering ${topCtryStr}.`;
    } else if (segCls === "null") {
      summary = `${nS} ${sWord} whose main findings here show no statistically clear change, mainly using ${topDataStr} (${topCtryStr}).`;
    } else {
      summary = `${nS} ${sWord} whose main findings here point different ways, or give descriptive shares or levels (${topDataStr}).`;
    }

    // Deduplicate illustrative examples by paper (at most 1 per unique study, preferring printed estimates)
    const ordered = [...matchedF].sort((a, b) => (b.estimate ? 1 : 0) - (a.estimate ? 1 : 0));
    const seenPid = new Set();
    const deduped = [];
    for (const f of ordered) {
      if (!seenPid.has(f.pid)) {
        seenPid.add(f.pid);
        deduped.push(f);
      }
      if (deduped.length >= 3) break;
    }
    const exHtml = deduped.map((f) => {
      const p = PAPER_MAP.get(f.pid);
      const est = (segCls === "loss" || segCls === "gain") ? formatEst(f) : "";
      const estBadge = est ? `<strong>${esc(est)}</strong> · ` : "";
      const t = p ? (p.title.length > 50 ? p.title.slice(0, 48) + "…" : p.title) : "";
      return `<div class="lm-tt-ex">${estBadge}${esc(f.outcome)} <span class="meta">— ${esc(t)}</span></div>`;
    }).join("");

    const closeBtn = isPinned ? `<button class="lm-tt-close" id="lm-tt-close-btn" aria-label="Close">×</button>` : "";
    const footer = isPinned
      ? `<div class="lm-tt-action"><span class="meta">Pinned · Esc to close</span><button class="lm-tt-btn" id="lm-tt-filter-btn">View ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"} in Section 05 →</button></div>`
      : `<div class="lm-tt-hint">Click this block to pin summary &amp; filter studies</div>`;

    return {
      matchedPids,
      html: `
        <div class="lm-tt-head">
          <span class="lm-tt-title">${esc(sp.label)} — ${esc(segName)}</span>
          <span style="display:inline-flex;align-items:center;gap:6px">
            <span class="lm-tt-n">${nVal} ${nVal === 1 ? "study" : unitWord} (${pct}%)</span>
            ${closeBtn}
          </span>
        </div>
        <div class="lm-tt-def">${esc(summary)}</div>
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Countries covered</div>${pillsHtml(topCtry, 4)}</div>
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Data types used</div>${pillsHtml(topData, 4)}</div>
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Illustrative findings</div>${exHtml || '<span class="meta">—</span>'}</div>
        ${footer}`,
    };
  }

  function renderDirBars(containerId, specs) {
    const el = document.getElementById(containerId);
    const tt = document.getElementById("lm-tooltip");
    const unitWord = "studies";
    unpinTooltip();

    el.innerHTML = specs.map((sp, rIdx) => {
      const c = bucketCounts(sp.rows);
      if (c.total === 0) {
        return `<div class="lm-dir-row"><div class="lm-dir-label">${esc(sp.label)}</div><div class="meta">No matching ${unitWord}</div><div class="lm-dir-n">0</div></div>`;
      }
      const segs = [
        { cls: "loss", n: c.loss, name: "Contraction / loss" },
        { cls: "null", n: c.null, name: "No clear change" },
        { cls: "gain", n: c.gain, name: "Expansion / gain" },
        { cls: "other", n: c.other, name: "Mixed / descriptive" },
      ].filter((s) => s.n > 0);
      const bars = segs.map((s) => {
        const pct = (100 * s.n) / c.total;
        const txt = pct >= 10 ? s.n : "";
        return `<div class="lm-bar-seg ${s.cls}" data-ridx="${rIdx}" data-seg="${s.cls}" data-segname="${esc(s.name)}" data-n="${s.n}" data-pct="${pct.toFixed(0)}" style="width:${pct.toFixed(2)}%">${txt}</div>`;
      }).join("");
      return `
        <div class="lm-dir-row">
          <div class="lm-dir-label">${esc(sp.label)}${sp.sub ? `<span class="lm-dir-sub">${esc(sp.sub)}</span>` : ""}</div>
          <div class="lm-bar-track">${bars}</div>
          <div class="lm-dir-n">n = ${c.total}</div>
        </div>`;
    }).join("");

    el.querySelectorAll(".lm-bar-seg").forEach((segEl) => {
      const getArgs = () => [
        specs[Number(segEl.dataset.ridx)],
        segEl.dataset.seg,
        segEl.dataset.segname,
        Number(segEl.dataset.n),
        segEl.dataset.pct,
        unitWord,
      ];

      segEl.addEventListener("mouseenter", (ev) => {
        if (PINNED_SEG) return;
        const built = buildSegPopoverHtml(...getArgs(), false);
        tt.innerHTML = built.html;
        tt.classList.remove("pinned");
        tt.style.display = "block";
        tt.setAttribute("aria-hidden", "false");
        positionTooltip(tt, ev);
      });
      segEl.addEventListener("mousemove", (ev) => {
        if (!PINNED_SEG && tt.style.display === "block") positionTooltip(tt, ev);
      });
      segEl.addEventListener("mouseleave", () => {
        if (!PINNED_SEG) {
          tt.style.display = "none";
          tt.setAttribute("aria-hidden", "true");
        }
      });
      segEl.addEventListener("click", (ev) => {
        ev.stopPropagation();
        if (PINNED_SEG === segEl) {
          unpinTooltip();
          return;
        }
        unpinTooltip();
        PINNED_SEG = segEl;
        segEl.classList.add("pinned");
        const args = getArgs();
        const built = buildSegPopoverHtml(...args, true);
        tt.innerHTML = built.html;
        tt.classList.add("pinned");
        tt.style.display = "block";
        tt.setAttribute("aria-hidden", "false");
        positionTooltip(tt, ev);
        const closeBtn = document.getElementById("lm-tt-close-btn");
        if (closeBtn) closeBtn.addEventListener("click", (e2) => { e2.stopPropagation(); unpinTooltip(); });
        const filterBtn = document.getElementById("lm-tt-filter-btn");
        if (filterBtn) {
          filterBtn.addEventListener("click", (e2) => {
            e2.stopPropagation();
            state.activeFilter = { field: "pid_set", value: new Set(built.matchedPids), label: `${args[0].label} — ${args[2]}` };
            unpinTooltip();
            renderGrid3();
            renderExplorer();
            document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
          });
        }
      });
    });
  }

  function renderDirections() {
    const rows = filteredFindings();
    renderDirBars("lm-chart-outcomes", [
      { label: "Labor demand", sub: "Job postings, vacancies, hours", rows: rows.filter((f) => f.type === "labor_demand") },
      { label: "Employment & hiring", sub: "Headcount, hires, layoffs, callbacks", rows: rows.filter((f) => f.type === "employment_hiring") },
      { label: "Wages & earnings", sub: "Pay, salaries, freelance rates", rows: rows.filter((f) => f.type === "wages_earnings") },
    ]);

    const coreAll = rows.filter((f) => f.type === "employment_hiring" || f.type === "labor_demand" || f.type === "wages_earnings");
    renderDirBars("lm-chart-channel", [
      { label: "Automation / substitution", sub: "Replacement, labor-saving, displacement", rows: coreAll.filter((f) => f.channel === "automation_substitution") },
      { label: "Augmentation / complementarity", sub: "Assistance, human-AI collaboration", rows: coreAll.filter((f) => f.channel === "augmentation_complementarity") },
    ]);
    // what the two bars leave out, counted for the current filters: the findings of studies that do not separate the channels,
    // and the findings the record links to no estimand (so they have no channel at all)
    const chNote = document.getElementById("lm-channel-note");
    if (chNote) {
      const nS = (rs) => new Set(rs.map((f) => f.pid)).size, words = (rs) => `${rs.length} core ${rs.length === 1 ? "finding" : "findings"} (in ${nS(rs)} ${nS(rs) === 1 ? "study" : "studies"})`;
      const und = coreAll.filter((f) => f.channel === "general_undifferentiated"), unl = coreAll.filter((f) => !f.channel);
      chNote.textContent = `In neither bar, under the current filters: ${words(und)} for which the paper does not separate the two channels`
        + (unl.length ? `, and ${words(unl)} that the record links to no estimand, so that no channel is known` : "") + ".";
    }
    renderWagesFocus();
    renderTaskShift();
  }

  // Wages & earnings focus (replaces "The same study, both channels", 4 Dec 2026): slices wages_earnings
  // by channel, career stage, scale, or primary data source using the standard study-level direction bars.
  state.wDim = "channel";
  let wWired = false;
  function renderWagesFocus() {
    const host = document.getElementById("lm-chart-wages");
    if (!host) return;
    if (!wWired) {
      wWired = true;
      document.querySelectorAll("#lm-wages-controls button[data-wdim]").forEach((btn) => {
        btn.addEventListener("click", () => {
          state.wDim = btn.dataset.wdim;
          document.querySelectorAll("#lm-wages-controls button[data-wdim]").forEach((b) => b.classList.toggle("on", b === btn));
          renderWagesFocus();
        });
      });
    }
    const wRows = filteredFindings().filter((f) => f.type === "wages_earnings");
    const nStudies = new Set(wRows.map((f) => f.pid)).size;
    const cap = document.getElementById("lm-wages-caption");
    if (cap) {
      const c = bucketCounts(wRows), by = { channel: "automation or augmentation channel", career_stage: "career stage", scale: "scale", data_source: "data type" }[state.wDim];
      cap.textContent = nStudies
        ? `${nStudies} ${nStudies === 1 ? "study" : "studies"} with ${wRows.length} main wage ${wRows.length === 1 ? "finding" : "findings"} under the current filters: `
          + `${c.loss} point to lower wages or earnings, ${c.null} to no clear change, ${c.gain} to higher wages or earnings, and ${c.other} are mixed or descriptive. `
          + `The rows split these studies by ${by}; a study with findings in more than one row is counted in each. Hover or click any color block to inspect studies.`
        : "No study has a main wage finding under the current filters.";
    }

    let specs = [];
    if (state.wDim === "channel") {
      specs = [
        { label: "Automation / substitution", sub: "Replacement, labor-saving", rows: wRows.filter((f) => f.channel === "automation_substitution") },
        { label: "Augmentation / complementarity", sub: "Assistance, human-AI collab.", rows: wRows.filter((f) => f.channel === "augmentation_complementarity") },
        { label: "Overall exposure / adoption", sub: "Does not split auto vs. aug.", rows: wRows.filter((f) => f.channel === "general_undifferentiated") },
        { label: "Not linked to an estimand", sub: "No channel in the record", rows: wRows.filter((f) => !f.channel) },
      ].filter((s, i) => i < 3 || s.rows.length > 0);
    } else if (state.wDim === "career_stage") {
      specs = [
        { label: "Entry-level / junior", sub: "Young, 0–3 yrs, grads", rows: wRows.filter((f) => f.career_stage === "entry_level_junior") },
        { label: "Senior / experienced", sub: "Older, experienced, managers", rows: wRows.filter((f) => f.career_stage === "senior_experienced") },
        { label: "Junior vs. senior gap", sub: "Direct seniority wage gap", rows: wRows.filter((f) => f.career_stage === "junior_vs_senior_gap") },
        { label: "All workers", sub: "No career-stage split", rows: wRows.filter((f) => f.career_stage === "all_workers") },
        { label: "Mid-career or another group", sub: "Neither junior nor senior", rows: wRows.filter((f) => !["entry_level_junior", "senior_experienced", "junior_vs_senior_gap", "all_workers"].includes(f.career_stage)) },
      ].filter((s) => s.rows.length > 0);
    } else if (state.wDim === "scale") {
      specs = [
        { label: "Macro (markets / occs)", sub: "Occupation or regional pay", rows: wRows.filter((f) => (PAPER_MAP.get(f.pid) || {}).scale === "macro") },
        { label: "Micro (workers)", sub: "Individual earnings & bids", rows: wRows.filter((f) => (PAPER_MAP.get(f.pid) || {}).scale === "micro") },
        { label: "Meso (firms)", sub: "Firm wage bills & salaries", rows: wRows.filter((f) => (PAPER_MAP.get(f.pid) || {}).scale === "meso") },
      ].filter((s) => s.rows.length > 0);
    } else if (state.wDim === "data_source") {
      const bySrc = new Map();
      wRows.forEach((f) => {
        const p = PAPER_MAP.get(f.pid);
        if (!p) return;
        const k = primarySource(p);
        if (!bySrc.has(k)) bySrc.set(k, []);
        bySrc.get(k).push(f);
      });
      specs = [...bySrc.entries()]
        .sort((a, b) => new Set(b[1].map((r) => r.pid)).size - new Set(a[1].map((r) => r.pid)).size)
        .map(([k, rs]) => ({ label: lbl(k), sub: "", rows: rs }));
    }
    renderDirBars("lm-chart-wages", specs);
  }

  // Reorganisation of work (reconfigured 4 Dec 2026): unit-dot chart grouped by WHAT is actually observed. The group of each
  // study (task_shift_group) was assigned by hand and comes with the data file, from labeling/t3/v3_task_shift_kinds.csv: the 17
  // studies v3 tags as task shift, and one coded under labor demand that was added by hand. A study without a group is not shown.
  const TS_ROWS = [
    ["new_tasks", "New tasks created (specific)", "Studies identifying specific newly created tasks", "var(--green)"],
    ["rebalancing", "Rebalancing (routine ↓, strategic / complementary ↑)", "Drop in routine work paired with complementary or AI-related growth", "var(--c3)"],
    ["shrinking", "Exposed / routine tasks shrinking", "Declining share of exposed tasks or skill mentions", "var(--worse)"],
    ["growing", "Shift toward AI / technical / higher-value work", "Movement into AI-chatbot, ML, programming, or higher-budget work", "var(--better)"],
    ["other", "Other (decompositions, occupation shares, pricing, static maps)", "Tagged task shift in the record, but not a change in the tasks of a job", "var(--grey)"],
  ];
  function renderTaskShift() {
    const host = document.getElementById("lm-chart-taskshift");
    if (!host) return;
    const tt = document.getElementById("lm-tooltip");
    const known = new Set(TS_ROWS.map((r) => r[0]));
    const rowOf = (p) => (known.has(p.task_shift_group) ? p.task_shift_group : "other");
    const papers = DATA.papers.filter((p) => p.task_shift_group);

    const coreCount = papers.filter((p) => rowOf(p) !== "other").length;
    document.getElementById("lm-ts-caption").textContent =
      `Each dot is one GenAI study (${coreCount} observing task/skill reorganisation + ${papers.length - coreCount} in Other), grouped by what actually changes rather than data type. Hover any dot for exact findings; click to open in Section 05.`;
    document.querySelectorAll("[data-ts-n]").forEach((el) => { el.textContent = papers.length; });
    // the legend is drawn from the same rows as the chart, so the two cannot differ
    const legend = document.getElementById("lm-ts-legend");
    if (legend) legend.innerHTML = TS_ROWS.map(([, title, , bg]) => `<span><i class="sw round" style="background:${bg}"></i>${esc(title)}</span>`).join("");

    host.innerHTML = TS_ROWS.map(([k, title, sub, bg]) => {
      const ps = papers.filter((p) => rowOf(p) === k);
      const dots = ps.map((p) =>
        `<button type="button" class="lm-ts-dot" data-pid="${esc(p.id)}" data-cat="${esc(title)}" style="background:${bg}" aria-label="${esc(p.title)}"></button>`
      ).join("");
      return `
        <div class="lm-dir-row lm-ts-row">
          <div class="lm-dir-label">${esc(title)}<span class="lm-dir-sub">${esc(sub)}</span></div>
          <div class="lm-ts-dots">${dots || '<span class="meta">None yet</span>'}</div>
          <div class="lm-dir-n">${ps.length} ${ps.length === 1 ? "study" : "studies"}</div>
        </div>`;
    }).join("");

    host.querySelectorAll(".lm-ts-dot").forEach((dot) => {
      const pid = dot.dataset.pid;
      const p = PAPER_MAP.get(pid);
      const cat = dot.dataset.cat;
      dot.addEventListener("mouseenter", (ev) => {
        dot.style.transform = "scale(1.25)";
        const fsAll = FINDINGS_BY_PID.get(pid) || [];
        const fs = (fsAll.filter((f) => f.type === "task_shift").length ? fsAll.filter((f) => f.type === "task_shift") : fsAll).slice(0, 3);
        const sumTxt = p.task_shift_summary || "";
        const fHtml = fs.map((f) => {
          const est = f.estimate ? `<strong>${esc(f.estimate)}</strong> · ` : "";
          const dir = f.raw_dir && f.raw_dir !== "not_stated" ? `(${esc(f.raw_dir)}) ` : "";
          return `<div class="lm-tt-ex">${est}${dir}${esc(f.outcome || "")}</div>`;
        }).join("");
        tt.innerHTML = `
          <div class="lm-tt-head">
            <span class="lm-tt-title">${esc(p.title.length > 68 ? p.title.slice(0, 66) + "…" : p.title)}</span>
          </div>
          <div class="lm-tt-def"><strong>${esc(cat)}</strong> · ${esc(p.countries.join(", "))} · ${esc(p.data_source.map((s) => lbl(s)).join(", "))}<br>${esc(sumTxt)}</div>
          ${fHtml ? `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Reported metrics</div>${fHtml}</div>` : ""}
          <div class="lm-tt-hint">Click dot to view study in Section 05</div>`;
        tt.style.display = "block";
        tt.setAttribute("aria-hidden", "false");
        positionTooltip(tt, ev);
      });
      dot.addEventListener("mousemove", (ev) => {
        if (tt.style.display === "block") positionTooltip(tt, ev);
      });
      dot.addEventListener("mouseleave", () => {
        dot.style.transform = "";
        tt.style.display = "none";
        tt.setAttribute("aria-hidden", "true");
      });
      dot.addEventListener("click", () => {
        tt.style.display = "none";
        state.activeFilter = { field: "pid_set", value: new Set([pid]), label: p.title };
        renderGrid3(); renderExplorer();
        document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  function paperMatchesFilter(p, pFindings) {
    const af = state.activeFilter;
    if (af) {
      if (af.field === "pid_set") {
        if (!af.value.has(p.id)) return false;
      } else if (af.field === "finding_type" && !pFindings.some((f) => f.type === af.value)) return false;
      else if (af.field === "seniority_def" && !pFindings.some((f) => f.career_stage !== "all_workers" && f.seniority_def === af.value)) return false;
      else if (af.field === "data_source" && primarySource(p) !== af.value) return false;
      else if (af.field === "country" && !p.countries.includes(af.value)) return false;
      else if (af.field === "shock_int") {
        const [s, i] = af.value.split("|");
        if (mxShock(p) !== s || mxInt(p) !== i) return false;
      } else if (["shock_event", "treatment_intensity_type", "id_strategy", "sector_focus", "scale", "pre_trends_tested", "robustness_result", "controls_remote_work"].includes(af.field)) {
        if (p[af.field] !== af.value) return false;
      } else if (["controls_confounders", "fixed_effects", "robustness_checks"].includes(af.field)) {
        if (!(p[af.field] || []).includes(af.value)) return false;
      }
    }
    return true;
  }

  // the clicked row, bubble or bar of the sections above narrows the study list of the last section to the studies behind it
  function renderExplorer() {
    if (!DB) return;
    if (!state.activeFilter) { DB.setExternal(null); return; }
    const ids = new Set(DATA.papers.filter((p) => paperMatchesFilter(p, FINDINGS_BY_PID.get(p.id) || [])).map((p) => p.id));
    DB.setExternal(ids, state.activeFilter.label, () => { state.activeFilter = null; renderGrid3(); });
  }

  // "Only studies that…" in Section 04 (4 Dec 2026): the studies that pass every ticked check; the checks are the v3 record's
  // reading of each paper's full text
  const EL_ONLY = [
    ["remote", "control for remote work", (p) => ["yes_controlled", "yes_main_mechanism"].includes(p.controls_remote_work) || (p.controls_confounders || []).includes("remote_work_wfh") || (p.robustness_checks || []).includes("exclude_remote_capable")],
    // the tech-cycle confound (rate rises, the tech bust hit exposed sectors hardest): an explicit control, or excluding tech / IT,
    // or industry × time fixed effects that absorb sector-specific shocks (4 Dec 2026, in place of the interest-rate control alone)
    ["techcycle", "address the tech-cycle confound", (p) => (p.controls_confounders || []).includes("interest_rates_tech_cycle") || (p.robustness_checks || []).includes("exclude_tech_or_it") || (p.fixed_effects || []).includes("industry_time_fe")],
    ["covid", "control for or exclude COVID", (p) => (p.controls_confounders || []).includes("covid_rebound") || (p.robustness_checks || []).includes("exclude_covid_period")],
    ["pretrends", "have supported pre-trends", (p) => p.pre_trends_tested === "yes_supported"],
    ["placebo", "run a placebo test", (p) => (p.robustness_checks || []).some((c) => c === "placebo_shock_date" || c === "placebo_unexposed_group")],
    ["tech", "exclude tech / IT", (p) => (p.robustness_checks || []).includes("exclude_tech_or_it")],
    ["altexp", "try another exposure measure", (p) => (p.robustness_checks || []).includes("alt_exposure_measure")],
    ["altest", "try another estimator", (p) => (p.robustness_checks || []).includes("alt_estimator")],
    ["holds", "report results that hold", (p) => p.robustness_result === "holds"],
    ["recent", "have data into 2025–26", (p) => p.period_end >= 2025],
  ];
  const elOnlyPasses = (p) => [...state.elOnly].every((k) => { const c = EL_ONLY.find((x) => x[0] === k); return !c || c[2](p); });
  const periodBucket = (p) => (!p.period_end ? "Not stated" : p.period_end <= 2023 ? "Up to 2023" : p.period_end === 2024 ? "2024" : "2025–26");

  function syncElOnly() {
    document.querySelectorAll("#lm-el-only button[data-only], #lm-tl-only button[data-only]").forEach((b) => {
      const on = state.elOnly.has(b.dataset.only); b.classList.toggle("on", on); b.setAttribute("aria-pressed", on);
    });
  }

  function wireElOnly() {
    document.querySelectorAll("#lm-tl-year button[data-year]").forEach((btn) => btn.addEventListener("click", () => {
      state.tlYear = btn.dataset.year;
      document.querySelectorAll("#lm-tl-year button[data-year]").forEach((x) => x.classList.toggle("on", x === btn));
      renderEntryLevelDeepDive();
    }));
    document.querySelectorAll("#lm-tl-outcome button[data-out]").forEach((btn) => btn.addEventListener("click", () => {
      state.tlOutcome = btn.dataset.out;
      document.querySelectorAll("#lm-tl-outcome button[data-out]").forEach((x) => x.classList.toggle("on", x === btn));
      renderEntryLevelDeepDive();
    }));

    const host = document.getElementById("lm-el-only");
    if (!host) return;
    host.insertAdjacentHTML("beforeend", EL_ONLY.map(([k, l]) => `<button class="seg" data-only="${esc(k)}" aria-pressed="false">${esc(l)}</button>`).join(""));
    // the same checks also sit on the timeline card (remote work, interest rates, tech excluded): one state, both rows in step
    document.querySelectorAll("#lm-el-only button[data-only], #lm-tl-only button[data-only]").forEach((b) => b.addEventListener("click", () => {
      const k = b.dataset.only;
      state.elOnly.has(k) ? state.elOnly.delete(k) : state.elOnly.add(k);
      syncElOnly();
      renderEntryLevelDeepDive();
    }));
  }

  // When the evidence arrives (4 Dec 2026): one dot per study and worker group, placed by year (the last year of its data, or
  // the year it was published) and by the direction of its core findings for that group; follows "Only studies that…"
  state.tlYear = "data";
  state.tlOutcome = "emp_dem";
  function renderTimeline(coreRows) {
    const host = document.getElementById("lm-timeline");
    if (!host) return;
    const tlRows = state.tlOutcome === "wages"
      ? coreRows.filter((f) => f.type === "wages_earnings")
      : coreRows.filter((f) => f.type === "employment_hiring" || f.type === "labor_demand");
    const outDesc = state.tlOutcome === "wages"
      ? "wage & earnings findings"
      : "employment, hiring & labor-demand findings";
    const yearOf = (p) => {
      const y = state.tlYear === "pub" ? parseInt(String(p.pub_date || "").slice(0, 4), 10) || 0 : p.period_end || 0;
      return !y ? "n.d." : y <= 2022 ? "≤2022" : String(y);
    };
    const GROUPS = [["entry_level_junior", "junior", "Entry-level / junior"], ["senior_experienced", "senior", "Senior / experienced"]];
    const LANES = [["gain", "Expansion / gain"], ["null", "No clear change"], ["loss", "Contraction / loss"], ["other", "Mixed"]];
    const dots = [];
    GROUPS.forEach(([cs, cls, name]) => {
      const rows = tlRows.filter((f) => f.career_stage === cs);
      studyBuckets(rows).forEach((bucket, pid) => {
        const p = PAPER_MAP.get(pid);
        if (p) dots.push({ pid, p, cls, name, bucket, year: yearOf(p) });
      });
    });
    // a column for every year that has a dot (2024 to 2026 always), so that a later year is drawn and not only counted
    const lastY = Math.max(2026, ...dots.map((d) => +d.year || 0));
    const allYears = ["≤2022"]; for (let y = 2023; y <= lastY; y++) allYears.push(String(y)); allYears.push("n.d.");
    const years = allYears.filter((y) => dots.some((d) => d.year === y) || ["2024", "2025", "2026"].includes(y));
    const recent = dots.filter((d) => +d.year >= 2025).length;
    document.getElementById("lm-tl-caption").textContent = `Each dot is one study's ${outDesc} for one worker group, placed by `
      + (state.tlYear === "pub" ? "the year the study was published" : "the last year of its data")
      + ` and by their direction. ${recent} of ${dots.length} dots fall in 2025–${String(lastY).slice(2)}.`
      + (state.elOnly.size ? ` Only studies that ${[...state.elOnly].map((k) => (EL_ONLY.find((x) => x[0] === k) || [])[1]).filter(Boolean).join(" and ")}.` : "") + " Click a dot to list the study below.";
    const cols = `150px repeat(${years.length}, minmax(0, 1fr))`;
    let html = `<div class="lm-tl" style="grid-template-columns:${cols}"><div class="lm-tl-h"></div>` + years.map((y) => `<div class="lm-tl-h">${esc(y)}</div>`).join("");
    LANES.forEach(([b, label]) => {
      html += `<div class="lm-tl-l lm-tl-${b === "other" ? "mixed" : b}">${esc(label)}</div>`;
      years.forEach((y) => {
        const here = dots.filter((d) => d.bucket === b && d.year === y).sort((a, c) => a.cls.localeCompare(c.cls));
        html += `<div class="lm-tl-c lm-tl-${b === "other" ? "mixed" : b}">` + here.map((d) =>
          `<span class="lm-tl-dot ${d.cls}" data-pid="${esc(d.pid)}" data-cls="${d.cls}" aria-label="${esc(`${d.name}: ${d.p.title}`)}"></span>`).join("") + `</div>`;
      });
    });
    html += `</div><p class="lm-tl-key"><span class="lm-tl-dot junior"></span>Entry-level / junior <span class="lm-tl-dot senior"></span>Senior / experienced · a study with findings for both groups has a dot of each colour.</p>`;
    host.innerHTML = html;
    const tt = document.getElementById("lm-tooltip");
    const DIRN = { contraction_or_loss: "loss", expansion_or_gain: "gain", no_clear_change: "no clear change", reallocation_or_descriptive: "descriptive", mixed: "mixed" };
    host.querySelectorAll(".lm-tl-dot[data-pid]").forEach((el) => {
      el.addEventListener("mouseenter", (ev) => {
        const d = dots.find((x) => x.pid === el.dataset.pid && x.cls === el.dataset.cls);
        if (!d) return;
        const p = d.p, cs = d.cls === "junior" ? "entry_level_junior" : "senior_experienced";
        const fs = tlRows.filter((f) => f.pid === d.pid && f.career_stage === cs);
        const au = String(p.authors || "").split(";")[0].trim();
        const who = [au ? `${au.split(",")[0]}${String(p.authors).includes(";") ? " et al." : ""}` : "", String(p.pub_date || "").slice(0, 4)].filter(Boolean).join(", ");
        tt.innerHTML = `<div class="lm-tt-head"><span class="lm-tt-title">${esc(p.title)}</span></div>`
          + `<div class="lm-tt-def">${esc([who, `data ${p.period_start || "?"}–${p.period_end || "?"}`, p.countries.join(", "), lbl(primarySource(p))].filter(Boolean).join(" · "))}</div>`
          + `<div class="lm-tt-sec"><div class="lm-tt-sec-label">${esc(d.name)} findings</div>`
          + fs.slice(0, 5).map((f) => `<div class="lm-tt-ex">${esc(f.outcome || lbl(f.type))}${f.estimate ? `: ${esc(f.estimate)}` : ""} <span class="meta">(${esc(DIRN[f.econ_dir] || f.econ_dir || "")})</span></div>`).join("")
          + (fs.length > 5 ? `<div class="meta">and ${fs.length - 5} more</div>` : "") + `</div>`
          + `<div class="lm-tt-hint">Click the dot to list the study in Section 05</div>`;
        tt.style.display = "block"; tt.setAttribute("aria-hidden", "false"); positionTooltip(tt, ev);
      });
      el.addEventListener("mousemove", (ev) => { if (tt.style.display === "block") positionTooltip(tt, ev); });
      el.addEventListener("mouseleave", () => { tt.style.display = "none"; tt.setAttribute("aria-hidden", "true"); });
    });
    host.querySelectorAll(".lm-tl-dot[data-pid]").forEach((el) => el.addEventListener("click", () => {
      const p = PAPER_MAP.get(el.dataset.pid);
      state.activeFilter = { field: "pid_set", value: new Set([el.dataset.pid]), label: p.title };
      renderGrid3(); renderExplorer();
      document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
    }));
  }

  function renderEntryLevelDeepDive() {
    const coreTypes = new Set(["employment_hiring", "labor_demand", "wages_earnings"]);
    const coreRows = DATA.findings.filter((f) => coreTypes.has(f.type) && f.job_scope !== "ai_specific_jobs_or_skills" && elOnlyPasses(PAPER_MAP.get(f.pid) || {}));
    const rows = coreRows.filter((f) => f.career_stage === state.elGroup);
    renderTimeline(coreRows);

    // the headline: every entry-level study against every senior one, and the studies that measure the gap itself
    const only = [...state.elOnly].map((k) => (EL_ONLY.find((x) => x[0] === k) || [])[1]).filter(Boolean);
    const headSpecs = [["entry_level_junior", "Entry-level / junior"], ["senior_experienced", "Senior / experienced"], ["junior_vs_senior_gap", "Junior–senior gap measured directly"]]
      .map(([c, l]) => { const r = coreRows.filter((f) => f.career_stage === c), n = new Set(r.map((f) => f.pid)).size; return { label: l, sub: `${n} ${n === 1 ? "study" : "studies"}`, rows: r }; })
      .filter((x) => x.rows.length);
    document.getElementById("lm-el-head-caption").textContent = `Each study counted once per bar by the direction of its core labor-market findings for that group (for the gap: loss means juniors lose relative to seniors).`
      + (only.length ? ` Only studies that ${only.join(" and ")}.` : " All studies; tick a check to keep only the studies that pass it, here, in the slice and in the timeline.");
    if (headSpecs.length) renderDirBars("lm-el-headline", headSpecs);
    else document.getElementById("lm-el-headline").innerHTML = `<p class="meta">No study passes every ticked check.</p>`;

    const dimLabels = {
      data_source: "data type",
      country: "country",
      id_strategy: "identification strategy",
      treatment_intensity_type: "treatment intensity",
      seniority_def: "entry-level definition",
      channel: "automation vs. augmentation channel",
      controls_confounders: "confounder controls",
      pre_trends_tested: "pre-trends test",
      robustness_checks: "robustness checks",
      sector_focus: "sector",
      period_end: "the last year of their data",
    };
    const groupLabels = {
      entry_level_junior: "Entry-level / junior",
      senior_experienced: "Senior / experienced",
    };
    const nPapers = new Set(rows.map((r) => r.pid)).size;
    document.getElementById("lm-el-title").textContent = `${groupLabels[state.elGroup]}: studies by ${dimLabels[state.elDim]}`;
    const ctryNote = state.elDim === "country"
      ? " Single-country studies are shown under their country; studies covering 2+ countries are grouped under Multi-country so no study is double-counted."
      : "";
    document.getElementById("lm-el-caption").textContent =
      `${nPapers} ${nPapers === 1 ? "study" : "studies"} with a core labor-market main finding for this group (employment, hiring, labor demand, wages; excl. AI-skill-only postings), each counted once per row by the direction of its findings there.${ctryNote} Click any color block to pin summary & filter studies.`;

    const byKey = new Map();
    rows.forEach((f) => {
      const p = PAPER_MAP.get(f.pid);
      if (!p) return;
      let keys = [];
      if (state.elDim === "data_source") keys = [primarySource(p)];
      else if (state.elDim === "country") {
        const named = p.countries.filter((c) => c !== "Not stated" && c !== "Multi-country");
        if (p.countries.includes("Multi-country") || named.length > 1) keys = ["Multi-country (2+ countries)"];
        else if (named.length === 1) keys = [named[0]];
        else keys = ["Not stated"];
      }
      else if (state.elDim === "id_strategy") keys = [p.id_strategy];
      else if (state.elDim === "treatment_intensity_type") keys = [p.treatment_intensity_type];
      else if (state.elDim === "seniority_def") keys = [f.seniority_def];
      else if (state.elDim === "channel") keys = [f.channel];
      else if (state.elDim === "controls_confounders") keys = p.controls_confounders || ["needs_full_text"];
      else if (state.elDim === "robustness_checks") keys = p.robustness_checks || ["none_reported"];
      else if (state.elDim === "pre_trends_tested") keys = [p.pre_trends_tested || "needs_full_text"];
      else if (state.elDim === "sector_focus") keys = [p.sector_focus];
      else if (state.elDim === "period_end") keys = [periodBucket(p)];
      keys.forEach((k) => {
        if (!byKey.has(k)) byKey.set(k, []);
        byKey.get(k).push(f);
      });
    });

    // Sort by unique study count first, then finding count; never slice off countries!
    const sorted = [...byKey.entries()].sort((a, b) => {
      const pa = new Set(a[1].map((r) => r.pid)).size;
      const pb = new Set(b[1].map((r) => r.pid)).size;
      return (pb - pa) || (b[1].length - a[1].length);
    });
    const chLabels = {
      automation_substitution: "Automation / substitution",
      augmentation_complementarity: "Augmentation / complementarity",
      general_undifferentiated: "General / undifferentiated",
    };
    const idMap = { none: "Descriptive / none" };
    // names for the codes that read badly as a row of a slice; a finding the record links to no estimand has no channel and
    // no seniority definition (an empty code) and gets a row of its own
    const noneMap = { none_stated: "None stated", none_reported: "None reported", not_applicable: "Not applicable (descriptive)", no: "No test reported" };
    const sliceMap = { id_strategy: idMap, seniority_def: { not_applicable: "No definition in the record" }, controls_confounders: noneMap, pre_trends_tested: noneMap, robustness_checks: noneMap }[state.elDim] || null;

    if (!sorted.length) {
      document.getElementById("lm-el-chart").innerHTML = `<p class="meta">No matching studies for this combination.</p>`;
      return;
    }

    const specs = sorted.map(([k, kRows]) => {
      const name = !k ? "Not linked to an estimand" : state.elDim === "channel" ? (chLabels[k] || lbl(k)) : lbl(k, sliceMap);
      const subN = new Set(kRows.map((r) => r.pid)).size;
      return {
        label: name,
        sub: `${subN} ${subN === 1 ? "study" : "studies"}`,
        rows: kRows,
      };
    });
    renderStudyTiles("lm-el-chart", specs);
  }

  // Unit-study tiles (1 tile = 1 study, ordered loss -> null -> mixed -> gain) to break stacked-bar repetition
  // and show true sample size per row (e.g. US 14 tiles vs Norway 1 tile).
  function renderStudyTiles(containerId, specs) {
    const el = document.getElementById(containerId);
    const tt = document.getElementById("lm-tooltip");
    const ORDER = { loss: 0, null: 1, other: 2, gain: 3 };
    const DIRN = { loss: "Contraction / lower pay", null: "No clear change", gain: "Expansion / higher pay", other: "Mixed / descriptive" };
    const FIND_DIRN = { contraction_or_loss: "loss", expansion_or_gain: "gain", no_clear_change: "no clear change", mixed: "mixed", reallocation_or_descriptive: "descriptive" };

    el.innerHTML = specs.map((sp, rIdx) => {
      const bm = studyBuckets(sp.rows);
      const items = [...bm.entries()]
        .map(([pid, bucket]) => ({ pid, bucket, p: PAPER_MAP.get(pid) }))
        .filter((x) => x.p)
        .sort((a, b) => (ORDER[a.bucket] - ORDER[b.bucket]) || a.p.title.localeCompare(b.p.title));
      const tiles = items.map((it) =>
        `<button type="button" class="lm-study-tile ${it.bucket}" data-ridx="${rIdx}" data-pid="${esc(it.pid)}" data-bucket="${it.bucket}" aria-label="${esc(it.p.title)}"></button>`
      ).join("");
      return `
        <div class="lm-dir-row" style="margin:9px 0">
          <div class="lm-dir-label">${esc(sp.label)}<span class="lm-dir-sub">${esc(sp.sub)}</span></div>
          <div class="lm-tiles-wrap">${tiles}</div>
          <div class="lm-dir-n">n = ${items.length}</div>
        </div>`;
    }).join("");

    el.querySelectorAll(".lm-study-tile").forEach((tile) => {
      const sp = specs[Number(tile.dataset.ridx)];
      const pid = tile.dataset.pid;
      const bucket = tile.dataset.bucket;
      const p = PAPER_MAP.get(pid);
      const fs = sp.rows.filter((f) => f.pid === pid);
      tile.addEventListener("mouseenter", (ev) => {
        if (PINNED_SEG) return;
        const au = String(p.authors || "").split(";")[0].trim();
        const who = [au ? `${au.split(",")[0]}${String(p.authors).includes(";") ? " et al." : ""}` : "", String(p.pub_date || "").slice(0, 4)].filter(Boolean).join(", ");
        tt.innerHTML = `<div class="lm-tt-head"><span class="lm-tt-title">${esc(p.title.length > 68 ? p.title.slice(0, 66) + "…" : p.title)}</span></div>`
          + `<div class="lm-tt-def"><strong>${esc(DIRN[bucket] || bucket)}</strong> · ${esc([who, p.countries.join(", "), lbl(primarySource(p))].filter(Boolean).join(" · "))}</div>`
          + `<div class="lm-tt-sec"><div class="lm-tt-sec-label">Main findings in this row</div>`
          + fs.slice(0, 4).map((f) => `<div class="lm-tt-ex">${esc(f.outcome || lbl(f.type))}${f.estimate ? `: <strong>${esc(f.estimate)}</strong>` : ""} <span class="meta">(${esc(FIND_DIRN[f.econ_dir] || f.econ_dir || "")})</span></div>`).join("")
          + (fs.length > 4 ? `<div class="meta">+ ${fs.length - 4} more</div>` : "") + `</div>`
          + `<div class="lm-tt-hint">Click tile to open study in Section 05</div>`;
        tt.style.display = "block"; tt.setAttribute("aria-hidden", "false"); positionTooltip(tt, ev);
      });
      tile.addEventListener("mousemove", (ev) => { if (!PINNED_SEG && tt.style.display === "block") positionTooltip(tt, ev); });
      tile.addEventListener("mouseleave", () => { if (!PINNED_SEG) { tt.style.display = "none"; tt.setAttribute("aria-hidden", "true"); } });
      tile.addEventListener("click", () => {
        tt.style.display = "none";
        state.activeFilter = { field: "pid_set", value: new Set([pid]), label: p.title };
        renderGrid3(); renderExplorer();
        document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  // "All studies, by year | By research design" split card (matching Experimental Evidence visual style)
  state.growthYear = "pub";
  state.growthDim = "design";
  let growthWired = false;

  function renderGrowthSplit() {
    const host = document.getElementById("lm-growth-wrap");
    if (!host) return;
    if (!growthWired) {
      growthWired = true;
      document.querySelectorAll("#lm-growth-year button[data-gy]").forEach((btn) => btn.addEventListener("click", () => {
        state.growthYear = btn.dataset.gy;
        document.querySelectorAll("#lm-growth-year button[data-gy]").forEach((b) => b.classList.toggle("on", b === btn));
        renderGrowthSplit();
      }));
      document.querySelectorAll("#lm-growth-dim button[data-gd]").forEach((btn) => btn.addEventListener("click", () => {
        state.growthDim = btn.dataset.gd;
        document.querySelectorAll("#lm-growth-dim button[data-gd]").forEach((b) => b.classList.toggle("on", b === btn));
        renderGrowthSplit();
      }));
    }

    const YEARS = ["2023", "2024", "2025", "2026"];
    const yearOf = (p) => {
      const raw = state.growthYear === "pub" ? String(p.pub_date || "").slice(0, 4) : String(p.period_end || "");
      return YEARS.includes(raw) ? raw : null;
    };

    const dated = DATA.papers.filter((p) => yearOf(p) !== null);
    const undatedN = DATA.papers.length - dated.length;
    const allCounts = YEARS.map((y) => ({ y, papers: dated.filter((p) => yearOf(p) === y) }));
    const maxAll = Math.max(1, ...allCounts.map((c) => c.papers.length));

    // Left panel: tall pastel blue vertical bars (SVG)
    const lw = 340, lh = 290, lTop = 28, lBot = 26, lPlotH = lh - lTop - lBot;
    const lStep = lw / YEARS.length, lBarW = Math.round(lStep * 0.56);
    const leftBars = allCounts.map((c, idx) => {
      const n = c.papers.length;
      const h = n ? Math.max(4, Math.round((lPlotH * n) / maxAll)) : 0;
      const x = Math.round(idx * lStep + (lStep - lBarW) / 2);
      const y = lTop + lPlotH - h;
      const cx = x + lBarW / 2;
      return (n ? `<rect class="lm-vbar-rect" data-gkey="all" data-gyear="${c.y}" x="${x}" y="${y}" width="${lBarW}" height="${h}" fill="var(--c1)" rx="1"/>` : "")
        + (n ? `<text x="${cx}" y="${y - 7}" text-anchor="middle" font-size="14" font-weight="600" fill="var(--ink)" font-family="var(--sans)">${n}</text>` : "")
        + `<text x="${cx}" y="${lh - 6}" text-anchor="middle" font-size="12.5" fill="var(--muted)" font-family="var(--sans)">${c.y}</text>`;
    }).join("");
    const leftSvg = `<svg class="lm-vbar-svg" viewBox="0 0 ${lw} ${lh}" aria-label="All studies by year">
      <line x1="6" y1="${lTop + lPlotH}" x2="${lw - 6}" y2="${lTop + lPlotH}" stroke="var(--line)" stroke-width="1"/>
      ${leftBars}
    </svg>`;

    // Right panel: small multiples on shared y-scale
    const DESIGN_LABELS = {
      natural_experiment: "Natural experiment",
      observational: "Observational",
      descriptive: "Descriptive",
      field_rct: "Field RCT",
      quasi_experiment: "Quasi-experiment",
      other: "Other",
    };
    const keyOf = (p) => (state.growthDim === "design" ? (p.design || "other") : primarySource(p));
    const labelOf = (k) => (state.growthDim === "design" ? (DESIGN_LABELS[k] || lbl(k)) : lbl(k));

    const groupsMap = new Map();
    dated.forEach((p) => {
      const k = keyOf(p);
      if (!groupsMap.has(k)) groupsMap.set(k, []);
      groupsMap.get(k).push(p);
    });
    const groups = [...groupsMap.entries()]
      .sort((a, b) => b[1].length - a[1].length)
      .slice(0, 6);

    const SM_COLORS = ["var(--c1)", "var(--c2)", "var(--c3)", "var(--c4)", "var(--c5)", "var(--c6)"];
    let maxSm = 1;
    groups.forEach(([, ps]) => {
      YEARS.forEach((y) => {
        const n = ps.filter((p) => yearOf(p) === y).length;
        if (n > maxSm) maxSm = n;
      });
    });

    const sw = 156, sh = 122, sTop = 20, sBot = 20, sPlotH = sh - sTop - sBot;
    const sStep = sw / YEARS.length, sBarW = Math.round(sStep * 0.56);

    const smCards = groups.map(([k, ps], gIdx) => {
      const fill = SM_COLORS[gIdx % SM_COLORS.length];
      const bars = YEARS.map((y, idx) => {
        const n = ps.filter((p) => yearOf(p) === y).length;
        const h = n ? Math.max(3, Math.round((sPlotH * n) / maxSm)) : 0;
        const x = Math.round(idx * sStep + (sStep - sBarW) / 2);
        const yy = sTop + sPlotH - h;
        const cx = x + sBarW / 2;
        return (n ? `<rect class="lm-vbar-rect" data-gkey="${esc(k)}" data-gyear="${y}" x="${x}" y="${yy}" width="${sBarW}" height="${h}" fill="${fill}" rx="1"/>` : "")
          + (n ? `<text x="${cx}" y="${yy - 4}" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--ink)" font-family="var(--sans)">${n}</text>` : "")
          + `<text x="${cx}" y="${sh - 4}" text-anchor="middle" font-size="10.5" fill="var(--muted)" font-family="var(--sans)">’${y.slice(2)}</text>`;
      }).join("");
      return `<div>
        <div class="lm-sm-head"><span class="lm-sm-title">${esc(labelOf(k))}</span><span class="lm-sm-n">${ps.length}</span></div>
        <svg class="lm-vbar-svg" viewBox="0 0 ${sw} ${sh}" aria-label="${esc(labelOf(k))} by year">
          <line x1="2" y1="${sTop + sPlotH}" x2="${sw - 2}" y2="${sTop + sPlotH}" stroke="var(--line)" stroke-width="1"/>
          ${bars}
        </svg>
      </div>`;
    }).join("");

    const yearSub = state.growthYear === "pub"
      ? `${dated.length} dated studies, by publication year${undatedN ? ` (${undatedN} undated)` : ""}`
      : `${dated.length} studies, by last year of data${undatedN ? ` (${undatedN} earlier / undated)` : ""}`;
    const rightTitle = state.growthDim === "design" ? "By research design" : "By primary data type";

    host.innerHTML = `<div class="lm-growth-grid">
      <div>
        <h3 class="lm-growth-h">All studies</h3>
        <p class="lm-growth-sub">${esc(yearSub)}</p>
        ${leftSvg}
      </div>
      <div class="lm-growth-div"></div>
      <div>
        <h3 class="lm-growth-h">${esc(rightTitle)}</h3>
        <p class="lm-growth-sub">Shared vertical scale across panels · click any bar to filter Section 05</p>
        <div class="lm-sm-grid">${smCards}</div>
      </div>
    </div>`;

    host.querySelectorAll(".lm-vbar-rect").forEach((rect) => {
      rect.addEventListener("click", () => {
        const gk = rect.dataset.gkey, gy = rect.dataset.gyear;
        const matched = dated.filter((p) => yearOf(p) === gy && (gk === "all" || keyOf(p) === gk));
        const lblTxt = gk === "all" ? `All studies (${gy})` : `${labelOf(gk)} (${gy})`;
        state.activeFilter = { field: "pid_set", value: new Set(matched.map((p) => p.id)), label: lblTxt };
        renderGrid3(); renderExplorer();
        document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
      });
    });
  }

  function renderAll() {
    renderGrid3();
    renderMatrix();
    renderDirections();
    renderEntryLevelDeepDive();
    renderGrowthSplit();
    renderExplorer();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
