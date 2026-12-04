// labor_shared.js — the codes and names of the labour-market tier (T3), shared by labor_market.html and the Database page
// (papers.html). A plain script: window.LM_SHARED.
(() => {
  const LABELS = {
    // v3 controls, fixed effects and robustness checks (4 Dec 2026)
    none_stated: "None stated",
    occupation_fe: "Occupation FE",
    firm_fe: "Firm FE",
    worker_fe: "Worker FE",
    industry_time_fe: "Industry × time FE",
    region_time_fe: "Region × time FE",
    occupation_time_fe: "Occupation × time FE",
    time_fe: "Time FE",
    exclude_covid_period: "Excludes the COVID period",
    exclude_tech_or_it: "Excludes tech / IT",
    exclude_remote_capable: "Excludes remote-capable jobs",
    placebo_shock_date: "Placebo shock date",
    placebo_unexposed_group: "Placebo unexposed group",
    alt_exposure_measure: "Other exposure measure",
    alt_controls_or_fe: "Other controls / FE",
    alt_estimator: "Other estimator",
    alt_sample_or_data: "Other sample or data",
    none_reported: "None reported",
    holds: "Holds",
    weakens: "Weakens",
    fails_or_reverses: "Fails or reverses",
    mixed: "Mixed",
    yes_controlled: "Controlled for",
    yes_main_mechanism: "Main mechanism tested",
    robustness_only: "In robustness checks only",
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
    custom_text_classification: "Text-based AI measure",
    ai_skill_mentions: "AI skill mentions",
    experimental_assignment: "Experimental access",
    // Data sources
    public_admin_data: "Public admin data",
    official_survey_or_census: "Government surveys & census",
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
    not_reported: "Not stated in the paper",
    not_stated_in_paper: "Not stated in the paper",
    platform_experience_tier: "Platform experience tier",
    platform_tenure_or_history: "Platform tenure / history",
    // Controls & confounders
    yes_in_record: "Yes (explicit in record)",
    yes_supported: "Yes — pre-trends supported",
    yes_result_unclear: "Yes — result not reported",
    no: "No",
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

  const CONTINENT_MAP = {
    "United States": "North America", "Canada": "North America", "Mexico": "North America", "North America": "North America",
    "United Kingdom": "Europe", "Denmark": "Europe", "Italy": "Europe", "Germany": "Europe", "European Union": "Europe",
    "Finland": "Europe", "Sweden": "Europe", "Belgium": "Europe", "Europe": "Europe", "Poland": "Europe", "Norway": "Europe",
    "Ukraine": "Europe", "Georgia": "Europe", "Russia": "Europe", "France": "Europe", "Netherlands": "Europe", "Spain": "Europe",
    "China": "Asia-Pacific", "India": "Asia-Pacific", "Australia": "Asia-Pacific", "Taiwan": "Asia-Pacific", "Japan": "Asia-Pacific",
    "Singapore": "Asia-Pacific", "Philippines": "Asia-Pacific", "Hong Kong": "Asia-Pacific", "South Korea": "Asia-Pacific", "Vietnam": "Asia-Pacific",
    "Colombia": "Latin America", "Chile": "Latin America", "Venezuela": "Latin America", "Brazil": "Latin America",
    "Israel": "Middle East & Africa",
    "Serbia": "Europe", "Cyprus": "Europe", "Luxembourg": "Europe", "Malta": "Europe", "Austria": "Europe", "Greece": "Europe",
    "Pakistan": "Asia-Pacific", "America": "North America",
  };

  // Country or region, as the paper puts it (4 Dec 2026): one country by its name; the EU, or several European countries, as
  // "EU / Europe"; countries in more than one region, or a global study, as "Multi-region"; a region the paper names without
  // countries ("Asia") by that region.
  const EUROPE = new Set(["Europe", "European Union", "EU-27", "EU27", "European Economic Area"]);
  const placeOf = (p) => {
    const all = p.countries_named || [];
    const named = all.filter((c) => !EUROPE.has(c)), regs = [...(p.regions_named || []), ...all.filter((c) => EUROPE.has(c))];
    if (regs.includes("global")) return "Multi-region";
    if (named.length === 1 && !regs.length) return named[0];
    const conts = new Set(named.map((c) => CONTINENT_MAP[c] || "Other"));
    const euOnly = (named.length || regs.length) && [...conts].every((c) => c === "Europe") && regs.every((r) => EUROPE.has(r));
    if (euOnly) return "EU / Europe";
    if (named.length + regs.length > 1) return "Multi-region";
    if (regs.length === 1) return { Asia: "Asia", "North America": "North America", Americas: "Americas", Africa: "Africa", "Middle East and Africa": "Middle East & Africa" }[regs[0]] || regs[0];
    return "Not stated";
  };

  window.LM_SHARED = { LABELS, CONTINENT_MAP, placeOf };
})();
