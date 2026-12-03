(() => {
  const LABELS = {
    // Outcomes
    employment_hiring: "Employment & hiring",
    labor_demand: "Labor demand",
    wages_earnings: "Wages & earnings",
    task_shift: "Task shift",
    adoption_usage: "Adoption & usage",
    productivity_time: "Productivity / output",
    skill_split: "Skill split",
    secondary_outcome: "Attitudes & secondary",
    productivity_quality: "Work quality",
    other: "Other",
    // Shocks
    chatgpt_nov2022: "ChatGPT (Nov 2022)",
    none: "None / cross-sectional",
    multiple_or_continuous: "Multiple / continuous",
    firm_ai_adoption_event: "Firm adoption event",
    platform_tool_rollout: "Platform tool rollout",
    italy_chatgpt_ban: "Italy ChatGPT ban",
    github_copilot: "GitHub Copilot",
    gpt4_mar2023: "GPT-4 (Mar 2023)",
    image_gen_2022: "Image-gen (2022)",
    // Treatment intensity (short, clean labels)
    occ_index_literature: "Exposure index",
    worker_adoption_or_usage: "Worker adoption / use",
    binary_shock_or_group: "Binary shock / group",
    firm_adoption_or_spend: "Firm adoption / spend",
    custom_text_classification: "Custom text coding",
    ai_skill_mentions: "AI skill mentions",
    experimental_assignment: "Experimental access",
    // Data sources
    public_admin_data: "Public admin data",
    worker_household_survey: "Worker / household survey",
    job_postings: "Job postings",
    online_cvs: "Online CVs / profiles",
    firm_survey: "Firm survey",
    online_freelancing_data: "Freelancing platforms",
    ai_usage_data: "AI usage logs",
    online_platform_data: "Developer & web platforms",
    private_admin_data: "Firm records (HR, payroll, spend)",
    experimental_data: "Experimental data",
    // ID strategy
    difference_in_differences: "Diff-in-differences",
    regression_adjustment: "Regression adjustment",
    pre_post: "Pre-post",
    interrupted_time_series: "Interrupted time series",
    matching: "Matching",
    instrumental_variable: "Instrumental variable",
    random_assignment: "Random assignment",
    regression_discontinuity: "Regression discontinuity",
    // Scale
    macro: "Macro (markets / occs)",
    micro: "Micro (workers)",
    meso: "Meso (firms)",
    // Sector focus
    economy_wide: "Economy-wide",
    software_dev_it: "Software dev & IT",
    freelance_online_markets: "Freelance platforms",
    creative_writing_design: "Creative & writing",
    white_collar_broad: "White-collar broad",
    accounting_finance_legal: "Accounting & finance",
    customer_support_bpo: "Customer support",
    other_specific: "Other specific sector",
    // Seniority def
    age_band: "Age band (e.g. 22–25)",
    job_title_or_seniority_tier: "Job title / seniority",
    years_experience_cv_or_admin: "Years exp. (CV/admin)",
    years_experience_posting: "Years exp. (postings)",
    recent_graduates: "Recent graduates",
    firm_tenure: "Firm tenure",
    not_specified: "Not specified in quote",
    // Controls & confounders
    yes_in_record: "Yes (explicit in record)",
    yes_supported: "Yes — pre-trends supported",
    yes_violated_or_mixed: "Yes — violated / mixed",
    yes_mentioned: "Yes — tested (result not in quote)",
    not_applicable: "Not applicable (descriptive / cross-sec.)",
    none_applicable_descriptive: "Descriptive (no regression)",
    needs_full_text: "Needs full-text check (v3)",
    remote_work_wfh: "Remote work / WFH",
    interest_rates_tech_cycle: "Interest rates / tech cycle",
    covid_rebound: "COVID-19 rebound",
    offshoring_trade: "Offshoring / trade",
    pre_genai_automation_rbtc: "Pre-GenAI automation / RBTC",
    education_demographics: "Education / demographics",
    firm_financials_size: "Firm size / financials",
  };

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
    custom_text_classification: "Authors classify tasks, skills, or job ads directly using LLMs or NLP text matching rather than an off-the-shelf index.",
    ai_skill_mentions: "Share or count of job postings or CVs explicitly mentioning AI or generative-AI skills.",
    experimental_assignment: "Researchers randomly assign or withhold access to a generative AI tool in a real market or workplace.",
    other: "Custom composite, news-based displacement index, or structural model proxy.",
    // Data sources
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
    not_specified: "The extracted quote refers to 'junior' or 'entry-level' workers without printing the exact threshold (flagged for full-text v3).",
  };

  const CONTINENT_MAP = {
    "United States": "North America", "Canada": "North America", "Mexico": "North America", "North America": "North America",
    "United Kingdom": "Europe", "Denmark": "Europe", "Italy": "Europe", "Germany": "Europe", "European Union": "Europe",
    "Finland": "Europe", "Sweden": "Europe", "Belgium": "Europe", "Europe": "Europe", "Poland": "Europe", "Norway": "Europe",
    "Ukraine": "Europe", "Georgia": "Europe", "Russia": "Europe", "France": "Europe", "Netherlands": "Europe", "Spain": "Europe",
    "China": "Asia-Pacific", "India": "Asia-Pacific", "Australia": "Asia-Pacific", "Taiwan": "Asia-Pacific", "Japan": "Asia-Pacific",
    "Singapore": "Asia-Pacific", "Philippines": "Asia-Pacific", "Hong Kong": "Asia-Pacific", "South Korea": "Asia-Pacific", "Vietnam": "Asia-Pacific",
    "Colombia": "Latin America", "Chile": "Latin America", "Venezuela": "Latin America", "Brazil": "Latin America",
    "Israel": "Middle East & Africa",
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
    unit: "findings",
    scale: "all",
    aiskill: "exclude",
    sig: "all",
    elDim: "data_source",
    elGroup: "entry_level_junior",
    elUnit: "findings",
    search: "",
    activeFilter: null,
    limit: 15,
  };

  let DATA = null;
  let PAPER_MAP = new Map();
  let FINDINGS_BY_PID = new Map();
  let ENTRY_PIDS = new Set();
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
        // the reader's choice of papers (js/paper-filter.js) is applied before anything is drawn, so every section uses it
        const PF = window.PaperFilter, chosen = PF ? PF.selected() : null;
        const allPapers = d.papers.map((p) => {
          const au = String(p.authors || "").split(";")[0].trim();
          const who = au ? `${au.split(",")[0].trim()}${String(p.authors).includes(";") ? " et al." : ""}` : "";
          return { id: p.id, title: p.title, meta: [who, String(p.pub_date || "").slice(0, 4)].filter(Boolean).join(", ") };
        });
        if (chosen) {
          d.papers = d.papers.filter((p) => chosen.has(p.id));
          d.findings = d.findings.filter((f) => chosen.has(f.pid));
          const ctry = new Set(d.papers.flatMap((p) => p.countries).filter((c) => c !== "Multi-country" && c !== "Not stated"));
          const ok = d.findings.filter((f) => !["not_found", "empty", ""].includes(f.quote_check)).length;
          d.meta = { ...d.meta, n_papers: d.papers.length, n_findings: d.findings.length, n_countries: ctry.size,
            quote_verified_pct: Math.round((1000 * ok) / Math.max(1, d.findings.length)) / 10 };
        }
        if (PF) {
          PF.banner(document.getElementById("pf-banner"), d.papers.length, allPapers.length, "choose-papers");
          PF.mount(document.getElementById("pf-chooser"), allPapers);
        }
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
    document.querySelectorAll('[data-kpi="quotes"]').forEach((el) => (el.textContent = m.quote_verified_pct + "%"));
    document.getElementById("lm-hero-meta").textContent =
      `${m.n_papers} primary empirical GenAI studies · ${m.n_findings} main findings · ${m.n_countries} named countries`;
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
          else if (key === "unit") state.elUnit = btn.dataset.val;
          renderEntryLevelDeepDive();
        });
      });
    });

    const searchEl = document.getElementById("lm-search");
    searchEl.addEventListener("input", () => {
      state.search = searchEl.value.trim().toLowerCase();
      state.limit = 15;
      renderExplorer();
    });

    document.getElementById("lm-show-more").addEventListener("click", () => {
      state.limit += 20;
      renderExplorer();
    });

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
    else subPapers = papers.filter((p) => p[field] === key);

    const defKey = field === "id_strategy" && key === "none" ? "none_id" : key;
    let defText = DEFS[defKey] || "";
    if (field === "country") {
      defText = key === "Multi-country"
        ? "Cross-country panels or global digital platforms spanning more than 10 countries."
        : `Primary empirical GenAI studies covering ${key} (${Math.round((100 * subPapers.length) / papers.length)}% of corpus).`;
    }

    const unitWord = field === "seniority_def" ? "findings" : "studies";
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
        // Classify the 23 multi-country studies themselves (not single-country US studies!)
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
      <div class="lm-tt-hint">Click row to filter studies in Section 03</div>`;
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
    const findings = DATA.findings;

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
        title: "Shock / onset event",
        caption: "Temporal trigger (hover for examples)",
        field: "shock_event",
        entries: countBy(papers, (p) => p.shock_event).slice(0, 7),
      },
      {
        title: "Treatment intensity",
        caption: "Hover 'Exposure index' for index split",
        field: "treatment_intensity_type",
        entries: countBy(papers, (p) => p.treatment_intensity_type).slice(0, 7),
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
        title: "Study scale",
        caption: "Market vs. firm vs. individual level",
        field: "scale",
        entries: countBy(papers, (p) => p.scale),
      },
      {
        title: "Sector & domain focus",
        caption: "Hover for entry-level & data breakdown",
        field: "sector_focus",
        entries: countBy(papers, (p) => p.sector_focus).slice(0, 7),
      },
      {
        title: "Countries studied",
        caption: "Hover for entry-level & region histogram",
        field: "country",
        entries: countBy(papers, (p) => p.countries.filter((c) => c !== "Not stated")).slice(0, 8),
      },
      {
        title: "How entry-level is defined",
        caption: "Hover for exact cutoffs printed in papers",
        field: "seniority_def",
        entries: countBy(findings.filter((f) => f.career_stage !== "all_workers"), (f) => f.seniority_def).slice(0, 7),
      },
    ];

    const grid = document.getElementById("lm-grid3");
    const tt = document.getElementById("lm-tooltip");

    grid.innerHTML = panels.map((pan, idx) => {
      const maxV = Math.max(1, ...pan.entries.map((e) => e[1]));
      const col = DOT_COLORS[idx % DOT_COLORS.length];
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
        state.limit = 15;
        renderGrid3();
        renderExplorer();
        if (state.activeFilter) {
          document.getElementById("explorer").scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
    });
  }

  function renderMatrix() {
    const shocks = ["chatgpt_nov2022", "none", "multiple_or_continuous", "firm_ai_adoption_event", "platform_tool_rollout", "italy_chatgpt_ban", "github_copilot"];
    const ints = ["occ_index_literature", "worker_adoption_or_usage", "binary_shock_or_group", "firm_adoption_or_spend", "custom_text_classification", "ai_skill_mentions", "other"];
    const counts = new Map();
    let maxC = 1;
    DATA.papers.forEach((p) => {
      const k = p.shock_event + "|" + p.treatment_intensity_type;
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
        const sub = DATA.papers.filter((p) => p.shock_event === s && p.treatment_intensity_type === i);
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
          <div class="lm-tt-hint">Click bubble to filter studies in Section 04</div>`;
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
        state.limit = 15;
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
      return true;
    });
  }

  function bucketCounts(rows) {
    if (state.unit === "findings") {
      const c = { loss: 0, null: 0, gain: 0, other: 0 };
      rows.forEach((f) => {
        if (f.econ_dir === "contraction_or_loss") c.loss++;
        else if (f.econ_dir === "no_clear_change") c.null++;
        else if (f.econ_dir === "expansion_or_gain") c.gain++;
        else c.other++;
      });
      return { ...c, total: rows.length };
    } else {
      const byP = new Map();
      rows.forEach((f) => {
        if (!byP.has(f.pid)) byP.set(f.pid, new Set());
        byP.get(f.pid).add(f.econ_dir);
      });
      const c = { loss: 0, null: 0, gain: 0, other: 0 };
      byP.forEach((dirs) => {
        const hasLoss = dirs.has("contraction_or_loss");
        const hasGain = dirs.has("expansion_or_gain");
        const hasNull = dirs.has("no_clear_change");
        const nDistinct = (hasLoss ? 1 : 0) + (hasGain ? 1 : 0) + (hasNull ? 1 : 0);
        if (nDistinct > 1) c.other++;          // mixed (e.g. loss + null, or loss + gain) — never erase null!
        else if (hasLoss) c.loss++;
        else if (hasGain) c.gain++;
        else if (hasNull) c.null++;
        else c.other++;
      });
      return { ...c, total: byP.size };
    }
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
    if (segCls === "loss") return rows.filter((f) => f.econ_dir === "contraction_or_loss");
    if (segCls === "null") return rows.filter((f) => f.econ_dir === "no_clear_change");
    if (segCls === "gain") return rows.filter((f) => f.econ_dir === "expansion_or_gain");
    return rows.filter((f) => !["contraction_or_loss", "no_clear_change", "expansion_or_gain"].includes(f.econ_dir));
  }

  function parseNum(est) {
    if (!est) return null;
    const s = String(est).replace(/,/g, "").replace(/−/g, "-").trim();
    const m = s.match(/^-?\d+(?:\.\d+)?/);
    if (!m) return null;
    const v = parseFloat(m[0]);
    return Number.isFinite(v) ? v : null;
  }

  function buildRangeHtml(matchedF, segCls) {
    if (segCls !== "loss" && segCls !== "gain") return "";
    const buckets = [
      { key: "percent", label: "Percent (%)", fmt: (v) => `${v > 0 ? "+" : ""}${v.toFixed(Math.abs(v) < 10 ? 1 : 0)}%` },
      { key: "percentage_points", label: "Percentage pts", fmt: (v) => `${v > 0 ? "+" : ""}${v.toFixed(1)} pp` },
      { key: "log_points", label: "Log points", fmt: (v) => `${v > 0 ? "+" : ""}${v.toFixed(2)} log pts` },
    ];
    const lines = [];
    buckets.forEach((b) => {
      const vals = matchedF
        .filter((f) => f.unit === b.key)
        .map((f) => parseNum(f.estimate))
        .filter((v) => v !== null && Math.abs(v) < 500)
        .sort((a, b2) => a - b2);
      if (vals.length >= 2) {
        const lo = vals[0], hi = vals[vals.length - 1];
        const med = vals[Math.floor(vals.length / 2)];
        lines.push(`<div><strong>${b.label}:</strong> ${b.fmt(lo)} to ${b.fmt(hi)} <span class="meta">(median ${b.fmt(med)}, ${vals.length} est.)</span></div>`);
      } else if (vals.length === 1) {
        lines.push(`<div><strong>${b.label}:</strong> ${b.fmt(vals[0])} <span class="meta">(1 est.)</span></div>`);
      }
    });
    if (!lines.length) return "";
    return `<div class="lm-tt-range">${lines.join("")}</div>`;
  }

  function buildSegPopoverHtml(sp, segCls, segName, nVal, pct, unitWord, isPinned) {
    const matchedF = filterRowsBySeg(sp.rows, segCls);
    const matchedPids = [...new Set(matchedF.map((f) => f.pid))];
    const matchedPapers = matchedPids.map((id) => PAPER_MAP.get(id)).filter(Boolean);

    const topCtry = countBy(matchedPapers, (p) => p.countries.filter((c) => c !== "Not stated"));
    const topData = countBy(matchedPapers, (p) => p.data_source);
    const topCtryStr = topCtry.slice(0, 2).map(([k]) => k).join(" and ") || "multiple regions";
    const topDataStr = topData.slice(0, 2).map(([k]) => lbl(k).toLowerCase()).join(" and ") || "various datasets";

    let summary = "";
    if (segCls === "loss") {
      summary = `${matchedF.length} contraction findings across ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"}, drawn primarily from ${topDataStr} covering ${topCtryStr}.`;
    } else if (segCls === "gain") {
      summary = `${matchedF.length} expansion/gain findings across ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"}, drawn primarily from ${topDataStr} covering ${topCtryStr}.`;
    } else if (segCls === "null") {
      summary = `${matchedF.length} findings with no statistically clear change across ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"}, mainly using ${topDataStr} (${topCtryStr}).`;
    } else {
      summary = `${matchedF.length} descriptive shares/levels or mixed-direction findings across ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"} (${topDataStr}).`;
    }

    const rangeHtml = buildRangeHtml(matchedF, segCls);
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
      ? `<div class="lm-tt-action"><span class="meta">Pinned · Esc to close</span><button class="lm-tt-btn" id="lm-tt-filter-btn">View ${matchedPapers.length} ${matchedPapers.length === 1 ? "study" : "studies"} in Section 04 →</button></div>`
      : `<div class="lm-tt-hint">Click this block to pin summary &amp; filter studies</div>`;

    return {
      matchedPids,
      html: `
        <div class="lm-tt-head">
          <span class="lm-tt-title">${esc(sp.label)} — ${esc(segName)}</span>
          <span style="display:inline-flex;align-items:center;gap:6px">
            <span class="lm-tt-n">${nVal} ${unitWord} (${pct}%)</span>
            ${closeBtn}
          </span>
        </div>
        <div class="lm-tt-def">${esc(summary)}</div>
        ${rangeHtml}
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Countries covered</div>${pillsHtml(topCtry, 4)}</div>
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Data types used</div>${pillsHtml(topData, 4)}</div>
        <div class="lm-tt-sec"><div class="lm-tt-sec-label">Illustrative findings</div>${exHtml || '<span class="meta">—</span>'}</div>
        ${footer}`,
    };
  }

  function renderDirBars(containerId, specs, unitMode) {
    const el = document.getElementById(containerId);
    const tt = document.getElementById("lm-tooltip");
    const mode = unitMode || state.unit;
    const unitWord = mode === "findings" ? "findings" : "papers";
    unpinTooltip();

    el.innerHTML = specs.map((sp, rIdx) => {
      const saved = state.unit;
      state.unit = mode;
      const c = bucketCounts(sp.rows);
      state.unit = saved;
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
            state.limit = 15;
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

    const empDem = rows.filter((f) => f.type === "employment_hiring" || f.type === "labor_demand");
    renderDirBars("lm-chart-channel", [
      { label: "Automation / substitution", sub: "Replacement, labor-saving, displacement", rows: empDem.filter((f) => f.channel === "automation_substitution") },
      { label: "Augmentation / complementarity", sub: "Assistance, human-AI collaboration", rows: empDem.filter((f) => f.channel === "augmentation_complementarity") },
      { label: "General / undifferentiated", sub: "Overall exposure or adoption", rows: empDem.filter((f) => f.channel === "general_undifferentiated") },
    ]);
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
        if (p.shock_event !== s || p.treatment_intensity_type !== i) return false;
      } else if (["shock_event", "treatment_intensity_type", "id_strategy", "sector_focus", "scale"].includes(af.field)) {
        if (p[af.field] !== af.value) return false;
      }
    }
    if (state.search) {
      const hay = [
        p.title, p.authors, p.countries.join(" "), p.providers.join(" "),
        p.exposure_measure, p.treatment_intensity_detail,
        ...pFindings.map((f) => f.outcome + " " + f.population)
      ].join(" ").toLowerCase();
      if (!hay.includes(state.search)) return false;
    }
    return true;
  }

  function renderExplorer() {
    const chips = document.getElementById("lm-active-chips");
    if (state.activeFilter) {
      chips.innerHTML = `<span class="lm-chip">${esc(state.activeFilter.label)} <button id="lm-clear-chip" aria-label="Clear filter">×</button></span>`;
      document.getElementById("lm-clear-chip").addEventListener("click", () => {
        state.activeFilter = null;
        renderGrid3();
        renderExplorer();
      });
    } else {
      chips.innerHTML = `<span class="meta">Click any row in the 3×3 grid or bubble in the matrix above to filter studies.</span>`;
    }

    const matched = DATA.papers.filter((p) => paperMatchesFilter(p, FINDINGS_BY_PID.get(p.id) || []));
    document.getElementById("lm-explorer-count").textContent = `Showing ${Math.min(state.limit, matched.length)} of ${matched.length} studies`;

    const list = document.getElementById("lm-study-list");
    list.innerHTML = matched.slice(0, state.limit).map((p) => {
      const pF = FINDINGS_BY_PID.get(p.id) || [];
      const period = p.period_start && p.period_end ? `${p.period_start}–${p.period_end}` : "";
      const fHtml = pF.map((f) => {
        const dCls = f.econ_dir === "contraction_or_loss" ? "loss" : f.econ_dir === "expansion_or_gain" ? "gain" : f.econ_dir === "no_clear_change" ? "null" : "";
        const csTag = f.career_stage !== "all_workers" ? `<span class="lm-tag">${esc(lbl(f.career_stage))}${f.seniority_cutoff && f.seniority_cutoff !== "needs_full_text" ? " · " + esc(f.seniority_cutoff) : ""}</span>` : "";
        const est = f.estimate ? `<strong>${esc(f.estimate)}</strong> (${esc(f.unit)})` : "";
        return `
          <div class="lm-f-item">
            <div>
              <span class="lm-tag ${dCls}">${esc(f.econ_dir.replace(/_/g, " "))}</span>
              <span class="lm-tag">${esc(lbl(f.type))}</span>
              ${csTag}
              ${est ? `<span style="margin-left:6px">${est}</span>` : ""}
            </div>
            <div style="margin-top:4px"><strong>${esc(f.outcome)}</strong> — ${esc(f.population)}</div>
            ${f.quote ? `<div class="lm-quote">“${esc(f.quote)}” (p. ${esc(f.page)})</div>` : ""}
          </div>`;
      }).join("");

      return `
        <div class="lm-study">
          <div class="lm-study-head">
            <div>
              <h4 class="lm-study-title">${esc(p.title)}</h4>
              <div class="meta">${p.authors ? esc(p.authors) + " · " : ""}${esc(p.countries.join(", "))}${period ? " · " + period : ""} · ${esc(p.scale)}</div>
            </div>
          </div>
          <div class="lm-tags">
            <span class="lm-tag">${esc(lbl(p.id_strategy, { none: "Descriptive" }))}</span>
            <span class="lm-tag">Shock: ${esc(lbl(p.shock_event))}</span>
            <span class="lm-tag">Intensity: ${esc(lbl(p.treatment_intensity_type))}</span>
            <span class="lm-tag">${esc(lbl(p.sector_focus))}</span>
            ${(p.controls_confounders || []).filter((c) => c !== "needs_full_text" && c !== "none_applicable_descriptive").map((c) => `<span class="lm-tag" style="background:var(--cream);border-color:var(--stroke);color:var(--ink)">Control: ${esc(lbl(c))}</span>`).join("")}
            ${["yes_supported", "yes_violated_or_mixed", "yes_mentioned"].includes(p.pre_trends_tested) ? `<span class="lm-tag" style="background:var(--green);border-color:var(--stroke);color:var(--ink)">Pre-trends: ${esc(p.pre_trends_tested.replace("yes_", ""))}</span>` : ""}
            ${p.providers.filter((x) => x !== "Other / custom").slice(0, 3).map((pr) => `<span class="lm-tag">${esc(pr)}</span>`).join("")}
          </div>
          <details class="table" style="margin-top:8px">
            <summary>Inspect ${pF.length} main finding${pF.length === 1 ? "" : "s"}</summary>
            <div class="lm-findings-list">${fHtml}</div>
          </details>
        </div>`;
    }).join("");

    const btn = document.getElementById("lm-show-more");
    btn.style.display = matched.length > state.limit ? "inline-block" : "none";
  }

  function renderEntryLevelDeepDive() {
    const coreTypes = new Set(["employment_hiring", "labor_demand", "wages_earnings"]);
    const rows = DATA.findings.filter((f) => {
      if (!coreTypes.has(f.type) || f.job_scope === "ai_specific_jobs_or_skills") return false;
      return f.career_stage === state.elGroup;
    });

    const dimLabels = {
      data_source: "data type",
      country: "country",
      id_strategy: "identification strategy",
      treatment_intensity_type: "treatment intensity",
      seniority_def: "entry-level definition",
      channel: "automation vs. augmentation channel",
      controls_confounders: "confounder controls (v3 preview)",
      pre_trends_tested: "pre-trends test (v3 preview)",
      sector_focus: "sector",
    };
    const groupLabels = {
      entry_level_junior: "Entry-level / junior",
      senior_experienced: "Senior / experienced",
    };
    const nPapers = new Set(rows.map((r) => r.pid)).size;
    document.getElementById("lm-el-title").textContent = `${groupLabels[state.elGroup]} findings by ${dimLabels[state.elDim]}`;
    const ctryNote = state.elDim === "country"
      ? " Single-country studies are shown under their country; studies covering 2+ countries are grouped under Multi-country so no study is double-counted."
      : "";
    document.getElementById("lm-el-caption").textContent =
      `${rows.length} core labor-market main findings across ${nPapers} studies (employment, hiring, labor demand, wages; excl. AI-skill-only postings).${ctryNote} Click any color block to pin summary & filter studies.`;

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
      else if (state.elDim === "pre_trends_tested") keys = [p.pre_trends_tested || "needs_full_text"];
      else if (state.elDim === "sector_focus") keys = [p.sector_focus];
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

    if (!sorted.length) {
      document.getElementById("lm-el-chart").innerHTML = `<p class="meta">No matching findings for this combination.</p>`;
      return;
    }

    const specs = sorted.map(([k, kRows]) => {
      const name = state.elDim === "channel" ? (chLabels[k] || lbl(k)) : lbl(k, state.elDim === "id_strategy" ? idMap : null);
      const subN = new Set(kRows.map((r) => r.pid)).size;
      return {
        label: name,
        sub: `${subN} ${subN === 1 ? "study" : "studies"}`,
        rows: kRows,
      };
    });
    renderDirBars("lm-el-chart", specs, state.elUnit);
  }

  function renderAll() {
    renderGrid3();
    renderMatrix();
    renderDirections();
    renderEntryLevelDeepDive();
    renderExplorer();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
