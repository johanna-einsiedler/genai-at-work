<!-- the T3 record v3, pass C; hash f2c45a5aaa (prompt and schema) -->

# Pass C. What the paper estimates

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The
paper was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Record
what the paper says; do not judge whether it is good.

Rules for every field
- Never guess. What the paper does not state is `not_reported` where the field is a code, and an empty text or an empty
  list otherwise. What cannot apply to this paper's design is `not_applicable` where that code is offered.
- A code is taken from the list given; where the list has `other`, the paper's own term goes into the field named for it.
- Every quote is copied exactly as it appears, from a single page, 10 to 60 words, with that page's number. Do not
  paraphrase, correct, translate or join passages with ellipses.

List the paper's estimands, the main ones first, at most twelve. An estimand is one outcome, under one exposure, for one
group: a paper that studies employment and wages, for young workers and for all workers, has four. Give no numbers here.
When the paper reports an estimand for entry-level, junior or young workers, the senior or comparison group of the same
analysis is an estimand of its own, also when its result is printed in a table only.

For each estimand:
- **outcome_concept** (Finding type): the finer kind of outcome this row measures. One of: `productivity_time` (time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share); `productivity_quality` (the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts); `employment_hiring` (employment status, hiring, retention or attrition as the outcome); `wages_earnings` (pay, earnings or income as the outcome); `labor_demand` (demand for workers or for a kind of work: vacancies, postings, hours demanded); `skill_split` (Lower- vs higher-skill effect); `task_shift` (Change in share/volume of a kind of work); `output_diversity` (Collective output diversity across people or items); `performance_dispersion` (the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks); `adoption_usage` (adoption or usage of AI as the outcome); `secondary_outcome` (well-being, attitudes, beliefs, trust); `other` (A result fitting none of the rest). (taxonomy)
- **outcome_other**: the paper's term when outcome_concept is `other`; empty otherwise.
- **outcome_variable**: the variable as the paper defines it ("log monthly employment", "new job posts per firm and month").
- **outcome_transform**: level, log, share, rate, count, index, other: how the variable enters the analysis.
- **outcome_polarity**: higher_is_more_work_or_pay (employment, hiring, postings, hours, wages, callbacks),
  higher_is_slack_or_loss (unemployment, layoffs, separations, quits, exits from a platform),
  reallocation_or_neutral (task shares, skill mix, dispersion, an adoption rate).
- **job_scope**: overall_market; ai_specific_jobs_or_skills (postings or roles that ask for AI skills);
  exposed_or_specific_roles; complementary_or_augmented_roles.
- **shock_event**: the event in time the analysis uses, if any: chatgpt_nov2022, gpt4_mar2023, github_copilot,
  image_gen_2022 (Midjourney, DALL-E 2, Stable Diffusion), italy_chatgpt_ban, platform_tool_rollout (an AI feature of
  one platform), firm_ai_adoption_event (a firm's own adoption date), multiple_or_continuous, other (the paper's term
  in **shock_other**: the release of another model, a rule), none (cross-sectional, or no event).
- **shock_date**: the date of the event as the paper uses it, YYYY-MM; empty when there is none.
- **treatment_timing**: single_event (one common date), staggered (units treated at different times),
  continuous_panel (a measure that varies over time without one cutoff), cross_sectional (one period).
- **treatment_intensity_type**: how exposure or treatment intensity is built: occ_index_literature (a published
  occupation or task exposure index), custom_text_classification (the authors classify tasks or skills in postings, CVs
  or filings), firm_adoption_or_spend, worker_adoption_or_usage (stated use or usage logs), ai_skill_mentions (the share
  or count of AI skills in postings or CVs), binary_shock_or_group (treated against control with no intensity),
  experimental_assignment (randomised access to a tool), other (the paper's term in **intensity_other**).
- **treatment_intensity_detail**: the named index or construction ("Eloundou et al. GPT-4 exposure", "monthly AI vendor
  spend per employee"); empty when there is none.
- **contrast**: what is compared, and what one unit of the exposure is ("top against bottom quartile of exposure, after
  against before November 2022", "per standard deviation of the index", "treated against control firms").
- **instrument**: the instrument when the analysis uses one; empty otherwise.
- **channel**: automation_substitution (replacement, labour-saving, displacement), augmentation_complementarity
  (assistance, human and AI working together), general_undifferentiated.
- **group_kind**: which split defines the group: all, career_stage, occupation, sector, firm_size, gender, education,
  region, other. **group**: the group as the paper names it ("workers aged 22 to 25", "all occupations").
- **career_stage**: the group's career stage, and only that: all_workers when the group is not defined by seniority
  or age (all employees, an occupation, a sector, a kind of firm); entry_level_junior (entry-level, junior,
  early-career, young, recent graduates); mid_career; senior_experienced (senior, experienced, older, managers,
  incumbents); junior_vs_senior_gap (the estimand is the gap or ratio between the two); other.
- **seniority_definition_type**: how the career stage is defined: age_band, years_experience_posting (the requirement
  in the job ad), years_experience_cv_or_admin, job_title_or_seniority_tier, recent_graduates, firm_tenure,
  platform_experience_tier (the platform's own label), platform_tenure_or_history, not_reported, or not_applicable
  for all_workers. **seniority_cutoff**: the threshold as printed ("ages 22 to 25", "0 to 2 years"); empty otherwise.
- **effect_scope**: relative_comparison (more against less exposed, treated against control); aggregate_level (a
  market-wide change or total); descriptive_share_or_level (a level, share or correlation with no counterfactual).
- **is_main**: true when the abstract or the introduction states a result for this estimand.
- **quote**: the passage that defines the outcome, the exposure or the group of this estimand.
