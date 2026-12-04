# T3 Labour-Market Impacts — `v3` Extraction Specification

**Status:** Specification for the next full-text T3 extraction pass (`t3_record_v3`), version of 3 December 2026. Section 11 keeps the results of the first-pass enrichment, which ran on the `v2` quotes only.
**Context:** `labeling/t3/` (`t3_record_v2`: 748 records, 468 `fits = yes`, 143 of them on generative AI). The PDFs are on Johanna's external drive.
**Companion files** (branch `t3-enrichment`, PR #13): `team_notes/t3_scope_review.md` (which papers the dashboard leaves out and why), `labeling/t3/genai_review.csv` (those decisions, one row per paper), `labeling/t3/genai_ai_role.csv` (first-pass `ai_role` and `primary_data_source` for the 138 GenAI papers).

---

## 1. Why a `v3` pass is needed

The `v2` extraction (`papers.csv` + `findings.csv`) gives sound study-level metadata and 96% quote-verified findings, but five gaps prevent clean comparison across studies on the dashboard:

1. **No seniority split at the finding level.** The paper-level `focus_topic == "entry_level"` misses 12 of the 32 GenAI papers that report junior or entry-level effects, and mixes junior, senior and all-worker findings within one paper. How "entry-level" is defined (age, years of experience, job title, recent graduates) is buried in free text.
2. **Shock timing and treatment intensity are conflated.** Many natural experiments interact a temporal shock (the ChatGPT release in November 2022) with a cross-sectional intensity measure (e.g. Eloundou et al. GPT-4 exposure). `v2` stores one `exposure_measure` string, so some records hold the shock and others the index.
3. **Literal sign is not economic direction, and AI-skill demand mixes with overall demand.** `direction` records the sign of `outcome_measure`, so more layoffs or platform exits count as `"increase"`; rising AI-skill mentions sit beside falling overall postings in `labor_demand`.
4. **Domain, channel, scope and harmonised metadata are missing.** `scale` gives the size of the unit, not whether a study is economy-wide or about software developers only. Automation and augmentation exposure, which often have opposite signs, are not separated. Countries, data providers and uncertainty are free text.
5. **Controls and robustness are invisible.** Controls, fixed effects and pre-trend tests sit in the Empirical Strategy, Robustness and table notes, which the three short `v2` quotes almost never reach (across 142 GenAI papers: `pre_trends` in 16 records, `covid_rebound` 3, `remote_work` 2, `fixed_effects` 2, `interest_rates` 0, `offshoring` 0). The first pass (Section 11) could settle controls for only 40 of 142 papers.

---

## 2. Scope and order of work

1. **Gate.** Only papers with `fits == "yes"`. Add `is_primary_empirical` (boolean) to drop the few reviews that passed, and `ai_role` (Section 6) to route studies that are not about AI changing work with a labour-market outcome. **Sample size:** as T1's `E17_small_sample`, studies whose unit is the individual and whose sample is 200 people or fewer are left out (applied in code). Exclusions made by hand are recorded with their reason in `labeling/t3/genai_review.csv`. Run the document check (language, thesis, abstract only) as for T1.
2. **First batch:** the 112 GenAI papers the scope review keeps (the 142 primary empirical GenAI papers less the 30 left out in `team_notes/t3_scope_review.md`). `v3` still codes `ai_role` for every paper, so the first pass's calls are checked on the full text and later batches are filtered the same way. **Second batch:** the remaining `fits = yes` papers. The 70 `fits = partly` papers wait until a person has checked a sample of them.
3. **Missing PDFs:** fetch the 664 still missing, post-2023 GenAI working papers first.

---

## 3. Design principles

1. **`v3` adds to `v2`, it does not replace it.** Every `v2` field is kept with its definition unchanged, so the two versions stay comparable.
2. **Not stated is an answer.** With the whole paper available, the `needs_full_text` and `unclear` values of the first pass are dropped. A field the paper does not report takes `not_reported` (or the field's own value where it has one: `none_stated`, `none_reported`, `not_stated_in_paper`); a field that does not apply to the design takes `not_applicable`.
3. **Orthogonal fields.** A study can have both a shock and an intensity measure, both an automation and an augmentation channel, and both controls and robustness checks; each is its own field.
4. **Every coded block is grounded.** Each block of fields carries one verbatim quote with its page (Section 7), checked by the existing quote check.
5. **Main specification.** Controls, fixed effects and uncertainty refer to the preferred specification behind the main findings, unless a field says otherwise.

---

## 4. Paper-level fields: identification (add to `papers.csv`)

- **`shock_event`** *(enum)* — The temporal onset or external shock, if any:
  - `chatgpt_nov2022` (public release of ChatGPT, late 2022)
  - `gpt4_mar2023` (GPT-4 release, March 2023)
  - `github_copilot` (GitHub Copilot launch or rollout)
  - `image_gen_2022` (Midjourney, DALL-E 2, Stable Diffusion launch)
  - `italy_chatgpt_ban` (Garante ban in Italy, March–April 2023)
  - `platform_tool_rollout` (a specific platform AI feature, e.g. Freelancer.com AI Bid Writer)
  - `firm_ai_adoption_event` (firm-specific adoption date or rollout)
  - `multiple_or_continuous` (several releases or continuous rollout over time)
  - `none` (cross-sectional or no discrete shock)
- **`shock_date`** *(YYYY-MM)* — Date of the shock as used in the paper; needed for platform and firm events, where `shock_event` alone gives no date. `not_applicable` when `shock_event == "none"`.
- **`treatment_timing`** *(enum)* — `single_event` (one common shock date), `staggered` (units treated at different times), `continuous_panel` (time-varying measure without a single cutoff), `cross_sectional` (one period, no pre/post variation).
- **`treatment_intensity_type`** *(enum)* — How exposure or treatment intensity is built:
  - `occ_index_literature` (published occupation or task exposure index: Eloundou, Felten AIOE, ILO/Gmyrek, Webb, Brynjolfsson)
  - `custom_text_classification` (authors classify tasks or skills in postings, CVs or filings)
  - `firm_adoption_or_spend` (firm adoption indicator, survey report or AI vendor spend)
  - `worker_adoption_or_usage` (self-reported use or observed usage logs)
  - `ai_skill_mentions` (share or count of AI skills or keywords in postings or CVs)
  - `binary_shock_or_group` (treated vs. control group without continuous intensity, e.g. Italy vs. other EU)
  - `experimental_assignment` (randomised access to a tool)
  - `other` (paper's own term required)
- **`treatment_intensity_detail`** *(short text)* — The named index or construction, e.g. `"Eloundou et al. (2024) GPT-4 beta"`, `"ILO-NASK GenAI exposure"`, `"monthly AI vendor spend per employee"`.
- **`instrument`** *(short text)* — When `identification_strategy == "instrumental_variable"`, the instrument (shift-share, historical tech exposure, broadband, peer adoption, …); otherwise `not_applicable`.
- **`post_shock_months`** *(integer)* — Months of data after the shock in the main specification. Lets the dashboard separate early three-month readings from two-year panels. `not_applicable` without a shock.
- **`identification_quote`** *(verbatim quote + page)*.

---

## 5. Paper-level fields: controls, specification checks and robustness

- **`controls_confounders`** *(multi-label — all that apply, main specification)*:
  - `remote_work_wfh` (remote work, working from home, teleworkability such as the Dingel–Neiman index, remote-job share, hybrid or on-site controls)
  - `interest_rates_tech_cycle` (2022–2023 rate rises, post-COVID tech boom and bust, VC slowdown, business cycle)
  - `covid_rebound` (the pandemic shock, the 2020–2022 hiring surge and its reversal)
  - `offshoring_trade` (offshorability, outsourcing, trade exposure, immigration and visas)
  - `pre_genai_automation_rbtc` (routine-task intensity, earlier software, robots, prior automation)
  - `education_demographics` (age, education, gender, experience)
  - `firm_financials_size` (firm size, revenue, profitability, R&D, capital intensity)
  - `other` (paper's own term required)
  - `none_stated` (regression without confounder controls)
  - `not_applicable` (descriptive, no regression)
- **`controls_remote_work`** *(enum, quick flag for the entry-level analyses)* — `yes_controlled`, `yes_main_mechanism` (remote work is the explanation the paper tests), `robustness_only`, `no`, `not_applicable`.
- **`fixed_effects`** *(multi-label)* — `occupation_fe`, `firm_fe`, `worker_fe`, `industry_time_fe`, `region_time_fe`, `occupation_time_fe`, `time_fe`, `none`, `not_applicable`.
- **`main_spec_varies`** *(boolean)* — `true` when the main findings come from specifications with different controls or fixed effects; the fields above then describe the specification behind the headline finding.
- **`pre_trends_tested`** *(enum)* — Whether an event-study or parallel-trends test is reported before the shock:
  - `yes_supported` (pre-period coefficients near zero, parallel trends not rejected)
  - `yes_violated_or_mixed` (pre-trends for some outcomes or groups, or the authors call the assumption doubtful)
  - `yes_result_unclear` (a test is mentioned but its result is not reported)
  - `no` (the design needs one — DiD, event study, staggered adoption — but the paper reports none)
  - `not_applicable` (descriptive, cross-sectional, RCT or other design without a pre-period comparison)
- **`controls_quote`** *(verbatim quote + page)* — From the specification or the main table notes, listing controls and fixed effects.
- **`robustness_checks`** *(multi-label — all that apply)* — Checks reported beyond the main specification. A confounder handled only here (e.g. a pre-COVID baseline) is recorded here, not in `controls_confounders`:
  - `exclude_covid_period` (drops 2020–2021, or uses a pre-COVID baseline)
  - `exclude_tech_or_it` (drops the tech sector, IT occupations or tech firms)
  - `exclude_remote_capable` (drops or separates remote-capable jobs)
  - `placebo_shock_date` (fake treatment dates before the real shock)
  - `placebo_unexposed_group` (outcome tested where no effect is expected, e.g. low-exposure or manual occupations)
  - `alt_exposure_measure` (another exposure index or threshold)
  - `alt_controls_or_fe` (adding or changing controls or fixed effects)
  - `alt_estimator` (Callaway–Sant'Anna or Sun–Abraham for staggered timing, synthetic control, matching)
  - `alt_sample_or_data` (other data source, period, geography or sample restriction)
  - `other` (paper's own term required)
  - `none_reported`
- **`robustness_result`** *(enum)* — `holds`, `weakens`, `fails_or_reverses`, `mixed`, `not_applicable`.
- **`robustness_quote`** *(verbatim quote + page)*.
- **`confounders_addressed`** *(derived, not extracted)* — Union of `controls_confounders` and the confounder-type robustness checks, so the dashboard can show e.g. "addresses the COVID rebound" whether by a control or by a robustness check.

---

## 6. Paper-level fields: domain, channel and metadata

- **`sector_focus`** *(enum, orthogonal to `scale`)* — `economy_wide`, `white_collar_broad`, `software_dev_it`, `creative_writing_design`, `accounting_finance_legal`, `customer_support_bpo`, `freelance_online_markets`, `other_specific` (e.g. healthcare, academia, airlines, manufacturing; paper's own term required).
- **`exposure_channel`** *(enum)* — Whether the paper separates automation from augmentation:
  - `automation_substitution`
  - `augmentation_complementarity`
  - `both_tested_separately`
  - `general_undifferentiated`

  Synonyms to recognise: *replacement, labour-saving, displacement, substitution* vs. *complementarity, assistance, augmentation, human–AI collaboration*.
- **`countries_harmonised`** *(pipe-separated, fixed list)* — e.g. `United States`, `United Kingdom`, `European Union`, `Multi-country`, `Not stated`; variants collapsed (`US`/`USA` → `United States`, `EU27`/`EU-27` → `European Union`, `Global`/`many` → `Multi-country`).
- **`data_providers_harmonised`** *(pipe-separated, fixed list)* — Canonical provider names (`Lightcast`, `Revelio Labs`, `Indeed`, `Glassdoor`, `LinkedIn`, `Upwork`, `Freelancer.com`, `CPS`, `ACS`, `BLS OEWS`, `QCEW`, `JOLTS`, `ADP`, `Compustat`, `Anthropic Economic Index`, `O*NET`, `VDAB`, `BOSS Zhipin`, …). `data_source` keeps the general type.
- **`is_primary_empirical`** *(boolean)*.
- **`ai_role`** *(enum)* — The role AI plays in the study. Only `production_technology` enters the labour-market dashboard; the others are routed (decisions of 3 December 2026, see `team_notes/t3_scope_review.md`):
  - `production_technology` (AI changes the work itself — exposure, adoption or use in jobs, a tool released to do work, demand for AI skills — and at least one finding is a labour-market quantity: employment, hiring, postings, wages, hours, separations, transitions)
  - `employer_hiring_tool` (an employer uses AI inside hiring or HR — screening, interviewing, onboarding, managing; e.g. an AI job interviewer). Excluded.
  - `applicant_side_ai` (job seekers use AI to search or apply, e.g. an AI bid writer or AI-written cover letters). A separate strand; routed to T1, since the outcome is the effect of AI on the applicant's work output.
  - `no_labour_market_outcome` (AI is used in the work, but outcomes are only productivity, quality, skills or well-being). Routed to T1.
  - `adoption_or_use_only` (outcomes are only rates of AI adoption or use, or observed usage shares). Kept in the T3 records but not shown on the labour-market dashboard; belongs with T2.
  - `not_ai_in_work` (the treatment is not AI used in work, e.g. a platform's data-policy change). Excluded.
- **`primary_data_source`** *(enum, one value)* — The source the main labour-market outcomes are measured from, from the `data_source` list. Charts by data type count each study once, under this source. Exposure indices are not an outcome source. Coding rules, so that the same source gets the same code in every paper:
  - job boards (e.g. Indeed, BOSS Zhipin, Glassdoor) are `job_postings`; freelancing marketplaces (Upwork, Freelancer.com) are `online_freelancing_data`, also for their job posts;
  - `online_platform_data` is reserved for developer and web platforms (GitHub, Stack Overflow, Crunchbase, BuiltWith);
  - surveys and censuses run by a government or statistical office, of households or of employers, are `official_survey_or_census` (a code added in `v3`, for this field only): e.g. CPS, ACS, national labour force surveys, BLS OEWS, JOLTS, decennial censuses;
  - administrative records kept by government, not collected by a survey, are `public_admin_data`: e.g. QCEW (unemployment-insurance records), social-security and tax registers, public employment-service vacancies;
  - `worker_household_survey` and `firm_survey` are then surveys run by researchers, firms or other private bodies;
  - `private_admin_data` is a firm's own HR, payroll or spending records; commercial financial databases (Compustat, CRSP, Capital IQ) are `other`.
- **`methods_summary`** *(one paragraph, 3–5 sentences)* — What the study did, written for an informed lay reader with some economics (a policy analyst or journalist, not a specialist), who has not seen the paper. It covers: the AI variable and how it is measured; the data (provider and type), country and period; who or what is compared, and how; the main outcomes. Technical terms are either avoided or explained in a few words (e.g. "difference-in-differences, which compares the change over time in more and less exposed occupations"). Descriptive only: no results and no judgement of quality. It is shown on the dashboard's study card. An illustrative example, not a real paper: *"The authors use monthly payroll records from a large US payroll provider, 2021–2025, covering millions of workers. Each occupation is scored by how much of its work a large language model could do, using a published exposure index. They compare how employment changed after ChatGPT's release in November 2022 for workers aged 22–25 and for older workers, in more and less exposed occupations, comparing workers within the same firm to rule out firm-wide trends. Outcomes are the number of people employed and their earnings."*
- **Bibliography join (deterministic, not extracted):** `authors`, `publication_year`, `url` from the master search and bibliography table (the first pass matched only 55 of 143 from `index.csv` and the missing-PDF list).

---

## 7. Finding-level fields (add to `findings.csv`)

### A. Career stage and the definition of entry-level

- **`career_stage`** *(enum)* — `all_workers`, `entry_level_junior` (entry-level, junior, early-career, young workers, recent graduates), `mid_career`, `senior_experienced` (senior, experienced, older workers, managers, incumbents), `junior_vs_senior_gap` (one finding measuring the gap, ratio or junior share relative to senior), `other`.
- **`seniority_definition_type`** *(enum)* — `age_band`, `years_experience_posting` (requirement in the job ad), `years_experience_cv_or_admin`, `job_title_or_seniority_tier` (including Job Zones), `recent_graduates`, `firm_tenure`, `platform_experience_tier` (the platform's own label on jobs or freelancers, e.g. Upwork Entry / Intermediate / Expert), `platform_tenure_or_history` (time on the platform, past jobs, cumulative earnings, reviews), `not_stated_in_paper`, `not_applicable` (for `all_workers`).
- **`seniority_cutoff`** *(short text)* — The threshold as printed (`"ages 22–25"`, `"0–2 years"`, `"<1 year"`, `"Job Zones 3–5"`), or `not_stated_in_paper`.
- **`paired_finding_id`** *(finding id)* — Links an entry-level finding to the senior or comparison-group finding from the same specification.
- **Pairing rule.** When a paper reports an effect for entry-level or junior workers, also extract the estimate for the senior or comparison group from the same specification if it is printed anywhere (tables, figures, appendix), and link the two. The first pass found 33 entry-level findings but only 6 senior ones; the senior side often sits only in tables.

### B. Polarity, direction and scope

- **`outcome_polarity`** *(enum)* — `higher_is_more_work_or_pay` (employment, hiring, postings, hours, wages, callbacks), `higher_is_slack_or_loss` (unemployment, layoffs, separations, quits, platform exit, unemployed per vacancy), `reallocation_or_neutral` (task shares, skill mix, dispersion, adoption rate).
- **`economic_direction`** *(derived from `direction` + `outcome_polarity`)* — `expansion_or_gain`, `contraction_or_loss`, `no_clear_change`, `mixed`, `reallocation_or_descriptive`.
- **`job_scope`** *(enum)* — `overall_market`, `ai_specific_jobs_or_skills` (postings or roles that require AI skills), `exposed_or_specific_roles`, `complementary_or_augmented_roles`.
- **`effect_scope`** *(enum)* — `relative_comparison` (high- vs. low-exposure or treated vs. control, e.g. a DiD coefficient), `aggregate_level` (market-wide change or total), `descriptive_share_or_level` (level, share or correlation without a counterfactual).
- **`finding_channel`** *(enum)* — `automation_substitution`, `augmentation_complementarity`, `general_undifferentiated`; tags each finding separately when a paper tests both channels.

### C. Uncertainty

`v2` already has `estimate` and `estimate_unit`; `uncertainty` is free text and filled for 55% of findings. `v3` reads the tables and adds:

- **`se`**, **`ci_low`**, **`ci_high`**, **`p_value`** *(numbers, as printed; empty when not printed)*. When the paper prints only stars, record the threshold in `p_value` as `"<0.05"` etc.
- **`stat_sig`** *(derived from the numbers where printed)* — `significant_p05`, `marginal_p10`, `null_not_sig`, `not_tested_descriptive`, `not_reported`.
- **`n_obs_finding`** *(integer)* — Observations behind the estimate, when it differs from the paper-level `n_observations`.

---

## 8. Quotes and grounding

One verbatim quote with page per block, not per field:

| Quote | Grounds |
|---|---|
| `identification_quote` | shock, date, timing, intensity, instrument |
| `controls_quote` | controls, fixed effects, pre-trends |
| `robustness_quote` | robustness checks and their result |
| `seniority_quote` (per finding) | career stage, definition, cutoff |
| `quote` (per finding, as in `v2`) | estimate and uncertainty; may cite a table |

All quotes go through the existing quote check (`page`, `near_page`, …, `not_found`). A coded value whose quote is `not_found` is routed to review.

---

## 9. Prompt rules

1. Read the Empirical Strategy, Robustness and Data sections, the notes to the main regression tables and the appendix event-study figures, not only the abstract and results.
2. Use the fixed lists for countries and data providers (Section 6); anything else goes to `other` with the paper's term.
3. Recognise the automation/augmentation synonyms in Section 6.
4. Record both shock and intensity when a paper uses both.
5. Apply the pairing rule for seniority findings (Section 7A). On freelancing platforms, look for results by the platform's experience tier and by freelancer tenure or history.
6. Use `not_reported` and `not_applicable` as defined in Section 3; never guess a value the paper does not state.
7. Write `methods_summary` last, from the fields already coded, so it agrees with them (same data, country, period and design).

---

## 10. Validation before anything reaches the dashboard

1. **Trial:** run `v3` twice on the ten papers in `labeling/t3/trial*/`, as for `v0`–`v2`, and report agreement field by field.
2. **Against the first pass:** where the first pass (Section 11) took a value explicitly from a quote, `v3` should agree; disagreements go to a person. This also tests whether the first pass's `needs_full_text` list was right.
3. **Human check:** a person codes a stratified sample (about 20 papers, spread over design and sector) before release. Nothing in T3 has yet been checked by a person.
4. **Consistency:** counts on the dashboard, in the tables and in this file must agree; any difference in sample or period is labelled.

---

## 11. First-Pass Enrichment Results (143 GenAI `fits = yes` Papers, 558 Main Findings)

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

*The counts above are for the 142 primary empirical GenAI papers before the scope review of 3 December 2026, which leaves 112 on the dashboard (`team_notes/t3_scope_review.md`).*

### Exact `needs_full_text` / Unclear Gaps for Johanna's Full-Text `v3` Run
- **`treatment_timing == needs_full_text`:** **8 / 143** papers (5.6%).
- **`instrument == needs_full_text`:** **2 / 2** GenAI IV papers (`ecad56c19b01`, `ed6b46314581`).
- **`seniority_definition_type == not_specified`:** **35 / 103** seniority-specific findings (exact age/experience cutoff sits in methods/tables rather than the results quote).
- **`stat_sig == unclear`:** **139 / 558** main findings (24.9% — SEs/p-values not present in the extracted `v2` quote/uncertainty field).
- **Freelancing seniority:** four papers mention experience tiers or skill levels with no result by tier in the `v2` quotes: `a533279894d0` (*AI and Freelancers: Has the Inflection Point Arrived?*), `d4c871c0b545` (*Worker Repositioning*), `91d34aa18ba3` (*Strategic Responses*), `8161a65c81e0` (*Human Capital, AI, and Labor Commoditization*).
- **Possible duplicate:** `204655ba5d96` and `d3667fda83a6` (same data, design and almost the same findings); check before extracting both.
- **Bibliography join:** `index.csv` + `missing_pdf_20261203.csv` matched **55 / 143** GenAI papers for `authors` and `pub_date`; the remaining 88 need a join against the master search/bibliography table.

---

## 6. Tightening `task_shift` (Task & Skill Reallocation) in Future Filtering / `v4`

Reviewing the 17 GenAI papers tagged `task_shift` in `v3` (`labeling/t3/v3_task_shift_kinds.csv`) shows that the category is currently too broad to treat as a single headline chart. To make task reallocation clean and interpretable, future filtering / extraction should:

1. **Restrict core `task_shift` to direct changes in work content** (currently only ~7–8 GenAI papers):
   - **Within-posting skill/task mix** (e.g., Creative Hybrids in China, Data Science MLOps vs. R/A-B testing, exposed task share in US postings).
   - **Within-job worker task allocation** (e.g., new chatbot-enabled tasks in Denmark, coder rotation toward strategic tasks).
2. **Separate out non-task-shift constructs currently mixed in:**
   - **Pure exposure/automation-potential mappings** (e.g. `e6175dd662f0` mapping automation potential of Russian job postings without measuring a temporal shift) → belong in Exposure (T2), not T3 `task_shift`.
   - **Cross-occupation employment / hiring shares** (e.g. `5ec4f0ae4daa` exposed employment share, `a8e1447905d6` senior hiring share) → belong under `employment_hiring` / `labor_demand` composition, not within-job task reallocation.
   - **Freelance contract pricing / bidding format** (e.g. `14a74f8e91de` fixed-price share & median bid, `5afa0da6ea95` `log(Budget)`) → belong under `wages_earnings` / platform contracting.
3. **Deduplicate working-paper versions:** Check near-duplicate pairs (e.g., `91d34aa18ba3` *Strategic Responses to Technological Change* and `d4c871c0b545` *Worker Repositioning and Technological Change*) so the same underlying study is not counted twice.
