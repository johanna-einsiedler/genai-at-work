<!-- the T3 record, v2; hash f4be635b1c (prompt and schema) -->

# A record of one paper on AI and the labour market

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The paper
was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Fill the
record below from the paper alone. Do not judge whether the paper is good; record what it is and what it finds. The
variables marked (taxonomy) are those of the review's taxonomy, which also codes experiments: take the code whose
definition fits this paper's main analysis, also where the wording of a definition has an experiment in mind.

## paper

- **scale** (Scale): the scale of the study, by the size of the human population studied. One of: `micro` (effects on individuals or small teams: worker productivity, behaviour, skills, task performance, also when the participants work within firms or across several organisations); `meso` (effects on organisations, firms, workplaces or organisational structures: firm-level productivity, staffing, workflows, organisational performance); `macro` (effects on labour markets, industries, regions or entire economies: aggregate employment, wages, occupational demand, economy-wide productivity). (taxonomy)
- **research_design** (Research design): the study's overall empirical design, by how AI exposure is assigned and how the study is organised, for the paper's main with-versus-without-AI comparison; a paper whose tasks differ in design takes the main comparison's, the others noted in task_notes; the estimator goes in identification_strategy. One of: `lab_rct` (participants randomly assigned to AI conditions in a controlled, in-person setting); `online_rct` (participants randomly assigned in an online experiment or web-based setting); `field_rct` (participants randomly assigned in a real workplace or market); `natural_experiment` (AI exposure arises from an external event or plausibly exogenous variation outside the researchers' control: a launch, a rollout, a policy); `observational` (naturally occurring AI use or exposure analysed without experimental assignment and without an exogenous event; identification_strategy says how the comparison is made); `descriptive` (describes AI use or outcomes without a treatment or exposure comparison); `quasi_experiment` (the researchers assign the AI condition without randomisation: to intact groups (classes, cohorts, teams, sites) or to periods (the same people first without, then with the AI, in a fixed order); not an external event (natural experiment) and not self-chosen use (observational)); `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **identification_strategy** (Identification strategy): the primary method used to identify or estimate the causal effect of AI exposure in the main comparison: the actual estimation method, not a broad label such as natural experiment; a specific strategy over generic regression adjustment. One of: `random_assignment` (causal effects identified through randomized treatment assignment); `difference_in_differences` (changes in outcomes between treated and comparison groups before and after AI exposure, staggered adoption designs included); `regression_discontinuity` (effects identified at a treatment-assignment threshold); `instrumental_variable` (an instrument that shifts AI exposure but is assumed not to affect outcomes directly); `interrupted_time_series` (changes in outcome levels or trends after the AI's introduction, from repeated observations over time); `matching` (comparable treated and untreated groups constructed on observed characteristics); `regression_adjustment` (statistical controls for observed confounders without a more specific identification strategy); `pre_post` (outcomes before and after AI adoption without an untreated comparison group); `none` (no causal identification strategy is implemented); `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **unit_of_analysis** (Unit of analysis): the unit the main estimates are computed on. One of: `individual`; `team`; `firm`; `occupation`; `region_or_country`; `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **data_source** (Data source): all that apply. A list: all that apply. One of: `experimental_data` (data generated through a researcher-designed experiment or intervention); `job_postings` (job advertisements or vacancy data); `worker_household_survey` (survey data from workers, individuals or households, online surveys outside experiments included); `firm_survey` (survey data from firms or employers); `public_admin_data` (government or public administrative records, e.g. Statistics Denmark); `private_admin_data` (internal firm or private administrative records, e.g. ADP payroll, HR or hiring records); `ai_usage_data` (observed AI usage or interaction data, e.g. the Anthropic Economic Index, Google ATLAS); `online_cvs` (online professional profiles or employment histories, e.g. Revelio, LinkedIn); `online_platform_data` (observed activity or records from digital platforms, e.g. GitHub); `online_freelancing_data` (online freelance labour markets: freelancers, contracts, earnings or platform activity, e.g. Upwork, Fiverr); `other` (none of the categories fits: the paper's own term in `proposed`). (taxonomy)
- **sample_representativeness** (Representativeness): how the arm's sample relates to a population. One of: `population_wide` (e.g. register data in Denmark); `representative_sample` (e.g. household or firm survey); `non_representative_sample` (e.g. small experiment). (taxonomy)
- **ai_measure** (How AI enters): how AI enters the study for this arm: given or withheld by the experimenters, an exposure index, adoption by firms or workers, or observed usage; null for a no-AI reference arm. One of: `exposure` (potential exposure to AI measured through an index, score or proxy based on tasks, occupations or capabilities, e.g. Eloundou et al.); `adoption` (actual AI adoption or deployment by workers, firms or organisations, naturally occurring rollouts included, where adoption is not assigned by the researchers); `observed_usage` (actual intensity, frequency or patterns of AI use measured through usage logs, interactions or other behavioural records); `experimental_access` (the researchers assign, provide or withhold access to AI as part of an experimental intervention, whether or not the participants use it); `ai_skill_demand` (the AI variable is the demand for AI skills or AI talent, read from job postings, CVs or similar text: how often employers ask for AI-related skills, not whether they or their workers use AI). (taxonomy)
- **focus_topic** (Focus topic): the one topic the paper's stated research question speaks to first; the quote is where the paper states its question. One of: `inequality` (Findings are about inequality effects of AI.); `productivity` (Findings are about productivity effects of AI.); `substitute_complement` (Findings relate to the substitutions of humans by AI and/or to AI and humans complementing each other.); `entry_level` (Findings speak to the debate on AI affecting entry-level jobs.); `other` (none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits). (taxonomy)
- **focus_dimension** (Focus dimension): whose perspective the findings take: workers' supply of labour or firms' demand for it; quoted as focus_topic. A list: all that apply. One of: `demand` (only studies explicitly examining employers' labour requirements: job postings, vacancies, recruitment, hiring patterns, skill demand, workforce expansion or reduction); `supply` (any study about workers: their tasks, skills, behaviour, AI use, productivity, performance, wages or employment outcomes, including experiments with individuals, professionals or teams doing work tasks). (taxonomy)
- **ai_scope**: what the AI in the paper is: generative_ai (large language models, ChatGPT, image generators, AI
  coding assistants), ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **exposure_measure**: the paper's AI variable by its name and source, in a few words ("Felten et al. AIOE index",
  "share of firms reporting AI use in the Business Trends and Outlook Survey", "release of ChatGPT, November 2022").
- **exposure_basis**: what the AI variable is built from: expert_judgement (experts or crowd workers rate tasks or
  occupations), model_or_llm_annotation (a language model or classifier rates them), patents, usage_data (logs of what
  people do with an AI tool), job_postings_or_text (AI terms in postings, reports or filings), survey_or_firm_records
  (stated or recorded use), event_or_release_date (before and after a release or a rule), other; not_applicable when
  the paper has no AI variable of its own.
- **data_names**: the datasets by name ("Lightcast job postings", "Upwork", "Current Population Survey").
- **countries**: the countries the data cover (a list; "many" as one entry when the paper covers more than ten).
- **period_start_year**, **period_end_year**: the years the data cover (0 when not stated).
- **sample_size**: the number of units of the kind given under unit_of_analysis in the main analysis (0 when not
  stated). **n_observations**: the number of observations in the main analysis (0 when not stated).
- **document_type**: what the file is: journal_article, working_paper_or_preprint, conference_paper, thesis, report,
  book_or_chapter, abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **evidence**: three passages, each a verbatim quote of 10 to 60 words from a single page with that page's number:
  one that states the AI measure, one that states the data, one that states the design or the main comparison.

## findings

The paper's findings on labour-market outcomes, the main ones first, at most twelve. A finding is one statement the
paper supports with its data: an outcome, a group, a comparison and what was found. For each:

- **finding_type** (Finding type): the finer kind of outcome this row measures. One of: `productivity_time` (time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share); `productivity_quality` (the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts); `employment_hiring` (employment status, hiring, retention or attrition as the outcome); `wages_earnings` (pay, earnings or income as the outcome); `labor_demand` (demand for workers or for a kind of work: vacancies, postings, hours demanded); `skill_split` (Lower- vs higher-skill effect); `task_shift` (Change in share/volume of a kind of work); `output_diversity` (Collective output diversity across people or items); `performance_dispersion` (the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks); `adoption_usage` (adoption or usage of AI as the outcome); `secondary_outcome` (well-being, attitudes, beliefs, trust); `other` (A result fitting none of the rest). (taxonomy)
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
  when only some of its analysis does; no when it does not (an essay, a forecast from a model, a paper whose only
  outcomes are perceptions or intentions, a paper on something else). **fit_note**: one sentence, and what the record
  could not hold when something important did not fit it.

Every quote is copied exactly as it appears. Do not paraphrase, correct, translate or join passages with ellipses.
