# T3 Labor Market Impacts — Proposed `v3` Extraction Specification

**Status:** Draft specification for the next full-text T3 extraction pass (`t3_record_v3`) and schema for our first-pass enrichment of the 143 Generative AI (`fits = yes`) papers.  
**Context:** Based on `labeling/t3/` (`t3_record_v2`, 748 extracted records / 468 `fits = yes` / 143 GenAI `fits = yes`).

---

## 1. Why a `v3` Layer Is Needed

The `v2` extraction (`papers.csv` + `findings.csv`) gives strong study-level metadata and 96% quote-verified findings, but four structural gaps prevent clean cross-study visualization on the Observatory dashboard:

1. **No finding-level career stage / seniority split:** Relying on paper-level `focus_topic == "entry_level"` misses more than a third of GenAI papers that report junior/entry-level effects (12 of 32 papers) and mixes junior, senior, and all-worker findings within the same paper. Operational definitions of "entry-level" (age bands vs. years of experience vs. job titles vs. recent graduates) are buried in free text.
2. **Shock timing and treatment intensity are conflated:** Many GenAI natural experiments interact a *temporal shock* (e.g., ChatGPT launch in Nov 2022) with a *cross-sectional intensity measure* (e.g., Eloundou et al. GPT-4 exposure). `v2` stores only one `exposure_measure` string, so some papers record the shock and others record the index. Staggered vs. single-event timing and IV instruments are not captured.
3. **Literal sign ≠ economic direction, and AI-skill demand mixes with overall demand:** `direction` records the literal sign of `outcome_measure`, so higher *layoffs*, *platform exits*, or *unemployed workers per job ad* count as `"increase"`. Inside `labor_demand`, rising *AI-skill mentions* sit alongside falling *overall job postings*.
4. **Missing domain, channel, scope, and harmonisation fields:** `scale` (`macro`/`meso`/`micro`) captures the *unit size*, not whether a macro study is **economy-wide** or **software-developer-only** (`sector_focus`). Studies that separate **automation/substitution** from **augmentation/complementarity** (`exposure_channel`) find opposite signs. Free-text `countries`, `data_names`, and `uncertainty` (`stat_sig`) need structured harmonisation.

---

## 2. New Paper-Level Fields (Add to `papers.csv`)

### A. Shock, Treatment & Identification Mechanics
*Keep `shock_event` and `treatment_intensity_type` strictly orthogonal so studies using **both** (e.g., ChatGPT launch × Eloundou exposure) record both.*

- **`shock_event`** *(enum)* — The temporal onset / external shock, if any:
  - `chatgpt_nov2022` (public release of ChatGPT, late 2022)
  - `gpt4_mar2023` (GPT-4 release, Mar 2023)
  - `github_copilot` (GitHub Copilot launch/rollout)
  - `image_gen_2022` (Midjourney, DALL-E 2, Stable Diffusion launch)
  - `italy_chatgpt_ban` (Garante ban in Italy, Mar–Apr 2023)
  - `platform_tool_rollout` (specific platform AI feature, e.g. Freelancer.com AI Bid Writer)
  - `firm_ai_adoption_event` (firm-specific adoption date or rollout)
  - `multiple_or_continuous` (several releases or continuous rollout over time)
  - `none` (cross-sectional or no discrete shock)
- **`treatment_timing`** *(enum)* — How treatment varies over time:
  - `single_event` (one common shock date across units)
  - `staggered` (units adopt or are treated at different times)
  - `continuous_panel` (continuous time-varying measure across periods without a single cutoff)
  - `cross_sectional` (single period / no pre-post variation)
  - `needs_full_text` *(first-pass only, when timing is not stated in extracted quotes)*
- **`treatment_intensity_type`** *(enum)* — How cross-sectional exposure or treatment intensity is constructed:
  - `occ_index_literature` (published occupational/task exposure index, e.g. Eloundou, Felten AIOE, ILO/Gmyrek, Webb, Brynjolfsson)
  - `custom_text_classification` (authors classify tasks/skills directly inside job postings, resumes, or firm filings)
  - `firm_adoption_or_spend` (firm-level AI adoption indicator, survey report, or AI vendor spend)
  - `worker_adoption_or_usage` (individual self-reported use or observed usage logs)
  - `ai_skill_mentions` (share or count of AI skills/keywords in job postings or CVs)
  - `binary_shock_or_group` (treated vs. control group without continuous intensity, e.g. Italy vs. EU, treated category vs. control category)
  - `experimental_assignment` (randomized access/tool assignment)
  - `other`
- **`treatment_intensity_detail`** *(short text)* — Named index or construction (e.g., `"Eloundou et al. (2024) GPT-4 beta"`, `"ILO-NASK GenAI exposure"`, `"monthly AI vendor spend per employee"`).
- **`instrument`** *(short text or `not_applicable` / `needs_full_text`)* — When `identification_strategy == "instrumental_variable"`, the exact instrument used (e.g., Bartik/shift-share, historical patent/tech exposure, broadband/infrastructure, peer adoption).

### A2. Confounders, Controls & Specification Checks *(Full-Text `v3` Priority)*
*In `v2`, regression control lists and robustness checks are rarely present in the 3 short evidence quotes (across 142 GenAI papers: `pre_trends` appears in 16 records, `covid_rebound` in 3, `remote_work` in 2, `fixed_effects` in 2, `interest_rates` in 0, `offshoring` in 0). Extracting these directly from the Empirical Strategy / Robustness sections and main table notes is high value for interpreting post-2022 labor-market findings:*

- **`controls_confounders`** *(multi-label list — all that apply)*:
  - `remote_work_wfh` (remote work / work-from-home / teleworkability, e.g. Dingel–Neiman index, remote-job share, hybrid/on-site controls)
  - `interest_rates_tech_cycle` (monetary policy / 2022–2023 interest rate hikes, post-COVID tech boom–bust, VC funding slowdown, macro business cycle)
  - `covid_rebound` (COVID-19 pandemic shock, 2020–2022 hiring surge and mean reversion)
  - `offshoring_trade` (offshorability index, outsourcing, trade exposure, immigration/visas)
  - `pre_genai_automation_rbtc` (routine-task intensity, pre-GenAI software, industrial robots, prior automation)
  - `education_demographics` (worker age, education, gender, experience)
  - `firm_financials_size` (firm size, revenue, profitability, R&D, capital intensity)
  - `none_stated` (descriptive or no explicit confounder controls)
- **`controls_remote_work`** *(enum, quick flag for entry-level analyses)* — `yes_controlled`, `yes_main_mechanism`, `no`, `not_applicable`, `needs_full_text`.
- **`fixed_effects`** *(multi-label list — all that apply)* — `occupation_fe`, `firm_fe`, `worker_fe`, `industry_time_fe`, `region_time_fe`, `occupation_time_fe`, `time_fe`, `none`.
- **`pre_trends_tested`** *(enum)* — Whether an event-study / parallel-trends test is reported before the shock: `yes_supported`, `yes_violated_or_mixed`, `no`, `not_applicable`.
- **`controls_quote`** *(verbatim quote + page)* — Quote from the empirical specification or main regression table notes listing the controls and fixed effects.

### B. Sector / Domain & Exposure Channel
- **`sector_focus`** *(enum)* — Distinguishes economy-wide studies from domain-specific ones (orthogonal to `scale`):
  - `economy_wide` (all or broad cross-section of occupations/industries)
  - `white_collar_broad` (broad white-collar / professional / knowledge workers)
  - `software_dev_it` (software engineering, coding, IT, tech startups)
  - `creative_writing_design` (writing, copywriting, translation, graphic design, media)
  - `accounting_finance_legal` (accounting, finance, consulting, legal)
  - `customer_support_bpo` (customer service, call centers, BPO)
  - `freelance_online_markets` (multi-category online freelance platforms like Upwork/Freelancer.com)
  - `other_specific` (e.g., healthcare, academia/postdocs, airlines, manufacturing)
- **`exposure_channel`** *(enum)* — Whether the paper distinguishes **automation/substitution** from **augmentation/complementarity** *(watch for synonyms: replacement, labor-saving, displacement vs. complementarity, assistance, human-AI collaboration)*:
  - `automation_substitution` (focuses on automating / labor-substituting exposure)
  - `augmentation_complementarity` (focuses on augmenting / labor-complementing exposure)
  - `both_tested_separately` (explicitly separates automation and augmentation indices/channels)
  - `general_undifferentiated` (overall AI exposure/adoption without separating channels)

### C. Harmonised Metadata (Deterministic + `v3` Prompt Constraint)
- **`countries_harmonised`** *(pipe-separated ISO/standard names)* — Collapse variants (`US`/`USA`/`United States` → `United States`; `UK`/`United Kingdom` → `United Kingdom`; `EU27`/`EU-27`/`European Union` → `European Union`; `many`/`Global` → `Multi-country`; `not stated`/`Not stated` → `Not stated`).
- **`data_providers_harmonised`** *(pipe-separated canonical provider names)* — Keep `data_source` for general type (`job_postings`, `online_cvs`, `online_freelancing_data`, etc.) and normalise `data_names` into canonical provider tags (`Lightcast`, `Revelio Labs`, `Indeed`, `Glassdoor`, `LinkedIn`, `Upwork`, `Freelancer.com`, `CPS`, `ACS`, `BLS OEWS`, `QCEW`, `JOLTS`, `ADP`, `Compustat`, `Anthropic Economic Index`, `O*NET`, `VDAB`, `BOSS Zhipin`, etc.).
- **Bibliography join:** Attach `authors`, `publication_year`, and `url` from the screening bibliography so dashboard cards have full citations.

---

## 3. New Finding-Level Fields (Add to `findings.csv`)

### A. Career Stage / Seniority Split & Definition
- **`career_stage`** *(enum)*:
  - `all_workers` (overall workforce / no seniority split)
  - `entry_level_junior` (entry-level, junior, early-career, young workers, recent graduates, novices)
  - `mid_career` (mid-career / intermediate experience)
  - `senior_experienced` (senior, experienced, older workers, managers, incumbents/veterans)
  - `junior_vs_senior_gap` (a single finding directly measuring the gap, ratio, or junior share relative to senior)
  - `other` (e.g., specific non-seniority subgroup)
- **`seniority_definition_type`** *(enum)* — How the paper operationalizes career stage for this finding:
  - `age_band` (e.g., ages 22–25, 15–24, 35–49)
  - `years_experience_posting` (experience requirement tagged in job postings, e.g., 0–2 years)
  - `years_experience_cv_or_admin` (years since graduation / career length in CVs or admin records)
  - `job_title_or_seniority_tier` (explicit "junior"/"senior"/"entry-level"/"staff"/"manager" job title or Job Zone)
  - `recent_graduates` (university/degree graduation cohorts)
  - `firm_tenure` (tenure at current employer)
  - `not_specified` (uses term like "junior" or "entry-level" without stating the cutoff in the record)
  - `not_applicable` (when `career_stage == "all_workers"`)
- **`seniority_cutoff`** *(short text)* — Exact cutoff as printed (e.g., `"ages 22–25"`, `"0–2 years"`, `"<1 year"`, `"Job Zones 3–5"`, or `"needs_full_text"` if unspecified in the quote).

### B. Outcome Polarity, Economic Direction & Scope
- **`outcome_polarity`** *(enum)*:
  - `higher_is_more_work_or_pay` (employment, hiring, job postings, hours, wages, earnings, callbacks, job offers)
  - `higher_is_slack_or_loss` (unemployment, layoffs, separations, attrition, quits, platform exit, unemployed-per-vacancy)
  - `reallocation_or_neutral` (task shares, skill mix, dispersion, AI adoption rate, study time, non-directional share)
- **`economic_direction`** *(enum, derived from `direction` + `outcome_polarity`)*:
  - `expansion_or_gain` (higher employment/hiring/demand/wages, OR lower layoffs/unemployment)
  - `contraction_or_loss` (lower employment/hiring/demand/wages, OR higher layoffs/unemployment)
  - `no_clear_change`
  - `mixed`
  - `reallocation_or_descriptive` (level/share with no comparison, or neutral task/skill shift)
- **`job_scope`** *(enum)* — Distinguishes overall labor-market effects from AI-specific job demand:
  - `overall_market` (overall jobs/workers across the study's population)
  - `ai_specific_jobs_or_skills` (postings/roles specifically requiring AI skills or AI titles, e.g. "share of job ads mentioning AI")
  - `exposed_or_specific_roles` (targeted high-exposure occupations or functions, e.g., core accounting, junior software devs, freelance writing)
  - `complementary_or_augmented_roles` (explicitly AI-complementary or augmented roles)
- **`effect_scope`** *(enum)*:
  - `relative_comparison` (high- vs. low-exposure or treated vs. control relative difference, e.g., DiD slope)
  - `aggregate_level` (market-wide / aggregate change or total count)
  - `descriptive_share_or_level` (cross-sectional share, level, or correlation without counterfactual)
- **`finding_channel`** *(enum)* — Finding-level automation vs. augmentation tag (`automation_substitution`, `augmentation_complementarity`, `general_undifferentiated`) so papers that test *both* channels can have each finding tagged separately.
- **`stat_sig`** *(enum)*:
  - `significant_p05` (p < 0.05, 95% CI excludes 0, or explicitly reported as statistically significant)
  - `marginal_p10` (0.05 ≤ p < 0.10)
  - `null_not_sig` (insignificant / no clear change / imprecise)
  - `not_tested_descriptive` (descriptive share/level with no inferential test)
  - `unclear` (significance not stated in the extracted record)

---

## 4. Recommendations for Johanna's Full-Text `v3` Pipeline

1. **Tighten the full-text gate or exclude `fits == "no"`:** Filtering out the 210 `fits == "no"` papers (plus adding a `is_primary_empirical` boolean to catch the few systematic reviews that slipped into `fits == "yes"`) will immediately clean the corpus.
2. **Run the document check** (language, thesis, abstract-only) as done for T1, and prioritise fetching the remaining **664 missing PDFs** (especially post-2023 GenAI working papers).
3. **Enforce controlled vocabularies for `countries` and `data_names`** directly in the `v3` prompt (or via a post-export harmonisation table in `t3_record.py`).
4. **Priority fields requiring full-text PDFs:** `controls_confounders`, `fixed_effects`, and `pre_trends_tested` (checking whether specifications control for remote work/WFH, interest rates/tech boom–bust, COVID rebound, offshoring, and pre-GenAI automation — almost never present in `v2` short quotes), `treatment_timing` (staggered vs. single-event), `instrument` (for IV papers), exact `seniority_cutoff` (when omitted from the abstract/results quote), and `stat_sig` (when SEs/p-values appear only in tables).

---

## 5. First-Pass Enrichment Results (143 GenAI `fits = yes` Papers, 558 Main Findings)

We ran a first-pass agent enrichment over the existing `v2` records and quotes for all **143 GenAI (`fits = yes`) papers** (`142` primary empirical; `1` systematic review flagged and excluded below). Outputs are saved in `labeling/t3/genai_enriched_papers.csv`, `labeling/t3/genai_enriched_findings.csv`, and `labeling/t3/genai_enriched_summary.json`.

### Key Empirical Patterns Revealed by the New Fields

1. **Cleaning polarity and removing AI-skill postings sharpens the headline direction** *(primary empirical, excluding `ai_specific_jobs_or_skills`)*:
   - **`labor_demand` (`n = 78`):** **39 contraction/loss** vs. **9 expansion/gain**, 13 no clear change, 2 mixed, 15 descriptive *(in raw `v2` it looked like 42 decrease vs. 26 increase)*.
   - **`employment_hiring` (`n = 134`):** **46 contraction/loss** vs. **35 expansion/gain**, 35 no clear change, 3 mixed, 15 descriptive *(flipped from raw `v2` 51 increase vs. 48 decrease)*.
   - **`wages_earnings` (`n = 79`):** **33 expansion/gain** vs. **26 contraction/loss**, 14 no clear change, 6 descriptive.

2. **Career stage (`employment_hiring` + `labor_demand`, excl. AI-specific):**
   - **`entry_level_junior`** (33 findings across 18 papers): **14 loss**, 8 no clear change, 7 gain, 4 descriptive.
   - **`senior_experienced`** (6 findings across 6 papers): **5 gain**, **0 loss**, 0 no clear change, 1 descriptive.
   - **`junior_vs_senior_gap`** (13 findings across 8 papers): **3 loss (junior penalized)**, 4 no clear change, 1 gain, 5 descriptive.
   - **`all_workers`** (159 findings across 70 papers): **67 loss**, 36 no clear change, 31 gain, 5 mixed, 20 descriptive.
   - **Operational definitions of seniority** (across all 103 non-`all_workers` findings): `age_band` (27), `job_title_or_seniority_tier` (16), `years_experience_cv_or_admin` (13), `years_experience_posting` (9), `recent_graduates` (3), `not_specified` (35).

3. **Automation/substitution vs. augmentation/complementarity (`employment_hiring` + `labor_demand`, excl. AI-specific):**
   - **`automation_substitution` (`n = 58`):** **35 loss**, 12 no clear change, **5 gain**.
   - **`augmentation_complementarity` (`n = 11`):** **5 gain**, 2 loss, 1 no clear change.
   - **`general_undifferentiated` (`n = 143`):** 48 loss, 35 no clear change, 34 gain, 5 mixed.

4. **Orthogonal `shock_event` × `treatment_intensity_type` (142 primary empirical papers):**
   - `chatgpt_nov2022` × `occ_index_literature`: **31** (dominant design)
   - `none` × `worker_adoption_or_usage`: **17**
   - `chatgpt_nov2022` × `binary_shock_or_group`: **14**
   - `none` × `occ_index_literature`: **9**
   - `chatgpt_nov2022` × `custom_text_classification`: **6**
   - `firm_ai_adoption_event` × `firm_adoption_or_spend`: **4**
   - `italy_chatgpt_ban`: **2**; `platform_tool_rollout`: **3**; `github_copilot`: **1**
   - **Treatment timing:** `single_event` (79), `cross_sectional` (38), `continuous_panel` (13), `staggered` (5), `needs_full_text` (8).

5. **Sector focus & harmonised coverage (142 primary empirical papers):**
   - **Sector focus:** `economy_wide` (87), `software_dev_it` (17), `other_specific` (15), `freelance_online_markets` (13), `creative_writing_design` (4), `white_collar_broad` (3), `accounting_finance_legal` (2), `customer_support_bpo` (2).
   - **Top harmonised countries:** United States (70), Multi-country (23), China (9), United Kingdom (8), Canada (5), Denmark (4), European Union (4), Italy (4), India (4), Germany (3), Australia (3).
   - **Top harmonised data providers:** O*NET (24), Revelio Labs (16), BLS OEWS (14), ACS (11), Anthropic Economic Index (10), Indeed (8), CPS (8), Lightcast (8), LinkedIn (8), Compustat (6), Upwork (6), BLS QCEW (5), CRSP (5), Stack Overflow (4).

### Exact `needs_full_text` / Unclear Gaps for Johanna's Full-Text `v3` Run
- **`treatment_timing == needs_full_text`:** **8 / 143** papers (5.6%).
- **`instrument == needs_full_text`:** **2 / 2** GenAI IV papers (`ecad56c19b01`, `ed6b46314581`).
- **`seniority_definition_type == not_specified`:** **35 / 103** seniority-specific findings (exact age/experience cutoff sits in methods/tables rather than the results quote).
- **`stat_sig == unclear`:** **139 / 558** main findings (24.9% — SEs/p-values not present in the extracted `v2` quote/uncertainty field).
- **Bibliography join:** `index.csv` + `missing_pdf_20261203.csv` matched **55 / 143** GenAI papers for `authors` and `pub_date`; the remaining 88 need a join against the master search/bibliography table.
