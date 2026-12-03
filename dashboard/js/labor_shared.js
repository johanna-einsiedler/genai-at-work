// labor_shared.js — the codes and names of the labour-market tier (T3), shared by labor_market.html and the Database page
// (papers.html). A plain script: window.LM_SHARED.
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

  window.LM_SHARED = { LABELS, CONTINENT_MAP };
})();
