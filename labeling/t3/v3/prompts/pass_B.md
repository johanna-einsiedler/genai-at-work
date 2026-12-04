<!-- the T3 record v3, pass B; hash 6c13d6b17b (prompt and schema) -->

# Pass B. The numbers the paper reports

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The
paper was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Record
what the paper says; do not judge whether it is good.

Rules for every field
- Never guess. What the paper does not state is `not_reported` where the field is a code, and an empty text or an empty
  list otherwise. What cannot apply to this paper's design is `not_applicable` where that code is offered.
- A code is taken from the list given; where the list has `other`, the paper's own term goes into the field named for it.
- Every quote is copied exactly as it appears, from a single page, 10 to 60 words, with that page's number. Do not
  paraphrase, correct, translate or join passages with ellipses.

Read the tables and their notes first, then the text. Record the paper's main results and, for a result on entry-level,
junior or young workers, the result for the senior or comparison group of the same table. At most twenty-four results.
Robustness tables are summarised under the paper, not transcribed.

## specifications: the columns or models the main results come from, at most six

- **spec_id**: S1, S2, ... **where**: "Table 3, column 2".
- **is_preferred**: true for the specification behind the paper's headline results.
- **controls_confounders**: all that apply in this specification: remote_work_wfh (remote work, teleworkability),
  interest_rates_tech_cycle (rate rises, the technology boom and bust, the business cycle), covid_rebound (the
  pandemic, the 2020 to 2022 hiring surge and its reversal), offshoring_trade (offshorability, outsourcing, trade,
  immigration), pre_genai_automation_rbtc (routine-task intensity, earlier software, robots), education_demographics
  (age, education, gender, experience), firm_financials_size, other (the paper's terms in **controls_other**). An empty
  list for a regression without such controls and for a description without a regression.
- **fixed_effects**: all that apply: occupation_fe, firm_fe, worker_fe, industry_time_fe, region_time_fe,
  occupation_time_fe, time_fe, other (the paper's terms in **fixed_effects_other**). An empty list when there are none.
- **clustered_at**: the level the standard errors are clustered at; empty when not stated.
- **n_obs**: the observations of this specification; 0 when not printed.
- **quote**: from the specification or the table's notes, the passage that lists the controls and fixed effects.

## results: one per reported number

What the number is about, in the same terms as the paper's outcomes:
- **outcome_concept** (Finding type): the finer kind of outcome this row measures. One of: `productivity_time` (time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share); `productivity_quality` (the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts); `employment_hiring` (employment status, hiring, retention or attrition as the outcome); `wages_earnings` (pay, earnings or income as the outcome); `labor_demand` (demand for workers or for a kind of work: vacancies, postings, hours demanded); `skill_split` (Lower- vs higher-skill effect); `task_shift` (Change in share/volume of a kind of work); `output_diversity` (Collective output diversity across people or items); `performance_dispersion` (the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks); `adoption_usage` (adoption or usage of AI as the outcome); `secondary_outcome` (well-being, attitudes, beliefs, trust); `other` (A result fitting none of the rest). (taxonomy)
- **outcome_variable**: the variable as the table or the text names it.
- **group**: for whom, as printed ("workers aged 22 to 25", "all occupations"). **career_stage**: the group's career
  stage, and only that: all_workers when the group is not defined by seniority or age (all employees, an occupation, a
  sector, a kind of firm); entry_level_junior; mid_career; senior_experienced; junior_vs_senior_gap; other.
- **exposure**: the exposure or comparison the number belongs to, in the paper's words ("post-ChatGPT x high exposure",
  "per standard deviation of the exposure index").

Where it is printed and what it is:
- **spec_id**: the specification above it comes from; empty for a number from no regression.
- **source_kind**: table, figure, text. **source_label**: "Table 3". **source_row**, **source_column**: the row and
  column labels as printed; empty for text. **page**: the page.
- **cell_as_printed**: the cell or the number exactly as printed, with its stars and brackets ("-0.132***",
  "0.021 (0.008)"). **value**: the number alone, with its sign ("-0.132"); empty when a figure shows no number.
- **kind**: coefficient, percent_change, percentage_point_change, level, share, elasticity, ratio, other.
  **unit**: percent, percentage_points, log_points, standard_deviations, level, share, other, none.
- **se**, **ci_low**, **ci_high**, **ci_level** ("95"), **p_value** (a number the paper prints, never a threshold),
  **t_or_z**: as printed; empty when not printed. **stars**: the stars printed beside the number; empty when none.
- **horizon**: over what time ("12 months after the release"); empty when not stated.
- **direction_as_stated**: how the authors describe this result in words: increase, decrease, no_clear_change, mixed,
  not_stated.
- **text_quote**, **text_page**: the sentence in which the authors state this result, verbatim, and its page; empty
  and 0 when the text does not state it.
- **is_main**: true when the abstract or the introduction states this result.

## once for the paper

- **star_legend**: the legend of the significance stars as printed ("* p<0.10, ** p<0.05, *** p<0.01"); empty when
  the paper prints none.
- **pre_trends_tested**: yes_supported (pre-period coefficients near zero, parallel trends not rejected);
  yes_violated_or_mixed; yes_result_unclear (a test is mentioned, its result not reported); no (the design needs one
  and the paper reports none); not_applicable (descriptive, cross-sectional, randomised). **pre_trends_quote**: the
  passage; an empty quote with page 0 when there is none.
- **robustness_checks**: all that the paper reports beyond its main specification: exclude_covid_period,
  exclude_tech_or_it, exclude_remote_capable, placebo_shock_date, placebo_unexposed_group, alt_exposure_measure,
  alt_controls_or_fe, alt_estimator, alt_sample_or_data, other (the paper's terms in **robustness_other**). An empty
  list when it reports none.
- **robustness_result**: holds, weakens, fails_or_reverses, mixed; not_applicable when it reports no check.
  **robustness_quote**: the passage; an empty quote with page 0 when there is none.
- **remote_work_is_tested_mechanism**: true when remote work is an explanation the paper itself tests.
