<!-- the T3 record, draft v0; hash ec36131808 (prompt and schema) -->

# A record of one paper on AI and the labour market

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The paper
was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Fill the
record below from the paper alone. Do not judge whether the paper is good; record what it is and what it finds.

## paper

- **ai_scope**: what the AI in the paper is: generative_ai (large language models, ChatGPT, image generators, AI
  coding assistants), ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **exposure_kind**: what the AI variable is: exposure_index (occupations, tasks, firms or regions scored for how
  exposed they are), adoption_or_use (firms or workers that use AI, from a survey, usage logs or records),
  release_or_policy_shock (before and after the release of a tool or a rule), ai_skill_demand (AI skills in job
  postings), ai_investment_or_patents, other.
- **exposure_measure**: the measure by its name and source, in a few words ("Felten et al. AIOE index", "share of
  firms reporting AI use in the Business Trends and Outlook Survey", "release of ChatGPT, November 2022").
- **design**: descriptive (shares, trends, cross-tabulations and nothing else), cross_sectional_association,
  panel_with_fixed_effects, difference_in_differences_or_event_study, instrumental_variable, experiment,
  synthetic_control, structural_or_calibrated_model, other. The strongest design the main findings rest on.
- **identification**: one sentence on what the comparison is and what the paper says makes it credible; empty for a
  descriptive paper.
- **data_kinds**: every kind of data the findings rest on (a list). **data_names**: the datasets by name ("Lightcast
  job postings", "Upwork", "Current Population Survey").
- **unit**: the unit the outcomes are measured on: worker, occupation, firm, industry, region, posting_or_job,
  country, other.
- **countries**: the countries the data cover (a list; "many" as one entry when the paper covers more than ten).
- **period_start_year**, **period_end_year**: the years the data cover (0 when not stated).
- **n_units**: the number of units of the kind you gave (0 when not stated). **n_observations**: the number of
  observations in the main analysis (0 when not stated).
- **document_type**: what the file is: journal_article, working_paper_or_preprint, conference_paper, thesis, report,
  book_or_chapter, abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **evidence**: three passages, each a verbatim quote of 10 to 60 words from a single page with that page's number:
  one that states the AI measure, one that states the data, one that states the design or the main comparison.

## findings

The paper's findings on labour-market outcomes, the main ones first, at most twelve. A finding is one statement the
paper supports with its data: an outcome, a group, a comparison and what was found. For each:

- **outcome_kind**: employment, hiring_or_vacancies, wages_or_earnings, hours, separations_or_layoffs,
  entry_level_hiring, freelance_demand, skill_demand, occupational_mobility, ai_adoption_rate, other.
- **outcome_measure**: the measure in the paper's words ("log monthly employment", "number of job posts per month").
- **population**: for whom ("software developers aged 22 to 25", "US firms with more than 250 employees").
- **comparison**: what is compared with what ("occupations in the top exposure quintile against the bottom
  quintile", "after November 2022 against before, exposed against unexposed job categories"); for a share or a
  level with no comparison, what the number is of.
- **direction**: increase, decrease, no_clear_change (the paper finds none, or the estimate is not distinguishable
  from zero), mixed, not_a_comparison (a share or a level, such as an adoption rate).
- **estimate**: the number as printed, with its unit ("-13%", "0.021 log points", "23% of firms"); empty when the
  paper gives none. **estimate_unit**: percent, percentage_points, log_points, standard_deviations, level, share,
  other, none.
- **uncertainty**: the standard error, interval or p-value as printed; empty when none.
- **horizon**: over what time ("18 months after the release"); empty when not stated.
- **is_main**: true for the findings the abstract, introduction or conclusion present as the paper's results.
- **quote**, **page**: the sentence or table row that states the finding, verbatim, one page.

## fit

- **fits**: yes when the paper relates an AI variable to a labour-market quantity in data, as described above; partly
  when only some of its analysis does; no when it does not (an essay, a forecast from a model, a paper on something
  else). **fit_note**: one sentence, and what the record could not hold when something important did not fit it.

Every quote is copied exactly as it appears. Do not paraphrase, correct, translate or join passages with ellipses.
