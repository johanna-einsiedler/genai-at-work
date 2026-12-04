<!-- the T3 record v3, pass A; hash f549ce4042 (prompt and schema) -->

# Pass A. What kind of study this is

You read the full text of one paper (each page starts with a line `=== PAGE n ===`; n is the page you cite). The
paper was kept by a review of studies that relate artificial intelligence to a labour-market quantity in data. Record
what the paper says; do not judge whether it is good.

Rules for every field
- Never guess. What the paper does not state is `not_reported` where the field is a code, and an empty text or an empty
  list otherwise. What cannot apply to this paper's design is `not_applicable` where that code is offered.
- A code is taken from the list given; where the list has `other`, the paper's own term goes into the field named for it.
- Every quote is copied exactly as it appears, from a single page, 10 to 60 words, with that page's number. Do not
  paraphrase, correct, translate or join passages with ellipses.

Fill one record for the paper. The variables marked (taxonomy) are those of the review's taxonomy, which also codes
experiments: take the code whose definition fits this paper's main analysis.

- **scale** (Scale): the scale of the study, by the size of the human population studied. One of: `micro` (effects on individuals or small teams: worker productivity, behaviour, skills, task performance, also when the participants work within firms or across several organisations); `meso` (effects on organisations, firms, workplaces or organisational structures: firm-level productivity, staffing, workflows, organisational performance); `macro` (effects on labour markets, industries, regions or entire economies: aggregate employment, wages, occupational demand, economy-wide productivity). (taxonomy)
- **research_design** (Research design): the study's overall empirical design, by how AI exposure is assigned and how the study is organised, for the paper's main with-versus-without-AI comparison; a paper whose tasks differ in design takes the main comparison's, the others noted in task_notes; the estimator goes in identification_strategy. One of: `lab_rct` (participants randomly assigned to AI conditions in a controlled, in-person setting); `online_rct` (participants randomly assigned in an online experiment or web-based setting); `field_rct` (participants randomly assigned in a real workplace or market); `natural_experiment` (AI exposure arises from an external event or plausibly exogenous variation outside the researchers' control: a launch, a rollout, a policy); `observational` (naturally occurring AI use or exposure analysed without experimental assignment and without an exogenous event; identification_strategy says how the comparison is made); `descriptive` (describes AI use or outcomes without a treatment or exposure comparison); `quasi_experiment` (the researchers assign the AI condition without randomisation: to intact groups (classes, cohorts, teams, sites) or to periods (the same people first without, then with the AI, in a fixed order); not an external event (natural experiment) and not self-chosen use (observational)); `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **identification_strategy** (Identification strategy): the primary method used to identify or estimate the causal effect of AI exposure in the main comparison: the actual estimation method, not a broad label such as natural experiment; a specific strategy over generic regression adjustment. One of: `random_assignment` (causal effects identified through randomized treatment assignment); `difference_in_differences` (changes in outcomes between treated and comparison groups before and after AI exposure, staggered adoption designs included); `regression_discontinuity` (effects identified at a treatment-assignment threshold); `instrumental_variable` (an instrument that shifts AI exposure but is assumed not to affect outcomes directly); `interrupted_time_series` (changes in outcome levels or trends after the AI's introduction, from repeated observations over time); `matching` (comparable treated and untreated groups constructed on observed characteristics); `regression_adjustment` (statistical controls for observed confounders without a more specific identification strategy); `pre_post` (outcomes before and after AI adoption without an untreated comparison group); `none` (no causal identification strategy is implemented); `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **unit_of_analysis** (Unit of analysis): the unit the main estimates are computed on. One of: `individual`; `team`; `firm`; `occupation`; `region_or_country`; `other` (none of the categories fits: give the paper's own term in `proposed`). (taxonomy)
- **data_source** (Data source): all that apply. A list: all that apply. One of: `experimental_data` (data generated through a researcher-designed experiment or intervention); `job_postings` (job advertisements or vacancy data); `worker_household_survey` (survey data from workers, individuals or households, online surveys outside experiments included); `firm_survey` (survey data from firms or employers); `public_admin_data` (government or public administrative records, e.g. Statistics Denmark); `private_admin_data` (internal firm or private administrative records, e.g. ADP payroll, HR or hiring records); `ai_usage_data` (observed AI usage or interaction data, e.g. the Anthropic Economic Index, Google ATLAS); `online_cvs` (online professional profiles or employment histories, e.g. Revelio, LinkedIn); `online_platform_data` (observed activity or records from digital platforms, e.g. GitHub); `online_freelancing_data` (online freelance labour markets: freelancers, contracts, earnings or platform activity, e.g. Upwork, Fiverr); `other` (none of the categories fits: the paper's own term in `proposed`). (taxonomy)
- **sample_representativeness** (Representativeness): how the arm's sample relates to a population. One of: `population_wide` (e.g. register data in Denmark); `representative_sample` (e.g. household or firm survey); `non_representative_sample` (e.g. small experiment). (taxonomy)
- **ai_measure** (How AI enters): how AI enters the study for this arm: given or withheld by the experimenters, an exposure index, adoption by firms or workers, or observed usage; null for a no-AI reference arm. One of: `exposure` (potential exposure to AI measured through an index, score or proxy based on tasks, occupations or capabilities, e.g. Eloundou et al.); `adoption` (actual AI adoption or deployment by workers, firms or organisations, naturally occurring rollouts included, where adoption is not assigned by the researchers); `observed_usage` (actual intensity, frequency or patterns of AI use measured through usage logs, interactions or other behavioural records); `experimental_access` (the researchers assign, provide or withhold access to AI as part of an experimental intervention, whether or not the participants use it); `ai_skill_demand` (the AI variable is the demand for AI skills or AI talent, read from job postings, CVs or similar text: how often employers ask for AI-related skills, not whether they or their workers use AI). (taxonomy)
- **focus_topic** (Focus topic): the one topic the paper's stated research question speaks to first; the quote is where the paper states its question. One of: `inequality` (Findings are about inequality effects of AI.); `productivity` (Findings are about productivity effects of AI.); `substitute_complement` (Findings relate to the substitutions of humans by AI and/or to AI and humans complementing each other.); `entry_level` (Findings speak to the debate on AI affecting entry-level jobs.); `other` (none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits). (taxonomy)
- **focus_dimension** (Focus dimension): whose perspective the findings take: workers' supply of labour or firms' demand for it; quoted as focus_topic. A list: all that apply. One of: `demand` (only studies explicitly examining employers' labour requirements: job postings, vacancies, recruitment, hiring patterns, skill demand, workforce expansion or reduction); `supply` (any study about workers: their tasks, skills, behaviour, AI use, productivity, performance, wages or employment outcomes, including experiments with individuals, professionals or teams doing work tasks). (taxonomy)
- **primary_data_source**: the one source the paper's main labour-market outcomes are measured from, a code of
  data_source or `official_survey_or_census`. An exposure index is not an outcome source. So that the same source gets
  the same code in every paper: job boards (Indeed, BOSS Zhipin, Glassdoor) are `job_postings`; freelancing marketplaces
  (Upwork, Freelancer.com) are `online_freelancing_data`, also for their job posts; `online_platform_data` is for
  developer and web platforms (GitHub, Stack Overflow); surveys and censuses run by a government or statistical office
  (CPS, ACS, labour force surveys, BLS OEWS, JOLTS) are `official_survey_or_census`; administrative records kept by
  government (unemployment-insurance, social-security and tax registers, public employment services) are
  `public_admin_data`; `worker_household_survey` and `firm_survey` are surveys run by researchers, firms or other
  private bodies; a firm's own HR, payroll or spending records are `private_admin_data`; commercial financial
  databases (Compustat, CRSP) are `other`.
- **data_names**: the datasets by the names the paper uses ("Lightcast job postings", "Current Population Survey").
- **countries**: the countries the data cover, as the paper writes them, one entry each; a region or "global" as the
  paper writes it when it names no countries.
- **period_start**, **period_end**: the first and last period of the data, as YYYY-MM or YYYY; empty when not stated.
- **sample_size**: the number of units of the kind given under unit_of_analysis in the main analysis; 0 when not
  stated. **n_observations**: the number of observations in the main analysis; 0 when not stated.
- **document_type**: journal_article, working_paper_or_preprint, conference_paper, thesis, report, book_or_chapter,
  abstract_or_poster (the file holds an abstract, a poster or slides and not the study), other.
- **is_primary_empirical**: true when the paper analyses data itself; false for a review, a survey of the literature,
  a commentary or a forecast from a model without data.
- **ai_scope**: generative_ai (large language models, ChatGPT, image generators, AI coding assistants),
  ai_and_machine_learning (AI in the broad sense), automation_or_robots_with_an_ai_measure, other.
- **ai_role**: the role AI plays in the study. Test in this order and take the first that holds:
  1. `not_ai_in_work`: the treatment or exposure is not AI used in work (a platform's data-policy change, say).
  2. `employer_hiring_tool`: an employer uses AI inside hiring or personnel work (screening, interviewing, managing).
  3. `applicant_side_ai`: job seekers use AI to search or apply (an AI bid writer, AI-written cover letters).
  Otherwise AI changes the work itself (exposure, adoption or use in jobs, a tool released to do work, demand for AI
  skills), and the outcomes decide:
  4. `production_technology`: at least one outcome is a labour-market quantity (employment, hiring, job postings,
     wages, hours, separations, transitions between jobs).
  5. `adoption_or_use_only`: the outcomes are only rates of AI adoption or use.
  6. `no_labour_market_outcome`: the outcomes are only productivity, quality, skills or well-being.
- **sector_focus**: economy_wide, white_collar_broad, software_dev_it, creative_writing_design,
  accounting_finance_legal, customer_support_bpo, freelance_online_markets, or other_specific with the paper's term in
  **sector_term** (healthcare, academia, manufacturing).
- **fits**: yes when the paper relates an AI variable to a labour-market quantity in data; partly when only some of
  its analysis does; no when it does not (an essay, a forecast, a paper whose only outcomes are perceptions or
  intentions). **fit_note**: one sentence.
- **quote_ai_role**, **quote_data**, **quote_design**: one quote each: the passage that shows the role of the AI, the
  passage that states the data, and the passage that states the design or the main comparison.
