<!-- the extraction runs outside Metalens (scripts/extraction/extract.py); this is its prompt, for reading -->

<!-- extraction prompt; hash 197fd53367; taxonomy schema 2a02427da9; model gemini-3.1-pro-preview -->

<!-- extractor:begin -->
# Data extraction — Work experiments

You read the full text of one paper included in a systematic review of the effects of
generative AI on work, and you fill its record: the study variables, the tasks the
participants performed, the arms of each task (the reference arm included) and one result
row per arm, outcome measure, subgroup and horizon. The text was extracted from the PDF;
each page starts with a line `=== PAGE n ===`, and n is the page number you cite. Read the
whole paper, tables and appendices included, before answering; the main results usually
sit in tables, and the task instructions in an appendix.

The codebook below defines every variable and the rules that settle the open cases. Follow
it literally: a value the paper does not give is null, never a guess; a category that does
not fit is `other` with the paper's own term; every quote is verbatim.

# Codebook — data extraction (Work experiments)


The extraction records, for every included paper, the study variables of the review's taxonomy, the tasks the participants performed, the arms of each task (the reference arm included) and one result row per arm, outcome measure, subgroup and horizon, every number with a verbatim quote and page. The four levels are described under Units in the rules; the stages the record is built in come first, then the variables by level.

## Stages

The record is built in six stages, in the order a paper is read. Each stage names the fields of one level (the task stages also the arms and outcomes under each task) and opens with its instruction; the reader's items that bear on the stage's fields are its evidence. The model fills the record in this order; a coder works through the stages in Metalens.

### a. Study design (study)

Code the paper as a whole from the items on how the study was set up: its scale; the research design, how AI exposure is assigned in the main with-versus-without-AI comparison, and the identification strategy, the method that estimates its effect; whether the same people worked with and without the AI or different people did; the unit the estimates are computed on; the data sources; when the data begin and end, as precisely as stated; the number of human subjects in the analytic sample; whether the study was preregistered and whether pay or grades depended on performance; and, from the title page, whether an author is affiliated with, or the study funded by, the provider of the AI. A paper whose tasks differ in design takes the design of its main comparison here, the others noted in task_notes. Then code what the findings speak to: the focus topics and the perspective they take (demand, supply).

Fields: `screen_ai_treatment`, `screen_work_outcome`, `screen_design`, `scale`, `research_design`, `identification_strategy`, `experimental_design`, `unit_of_analysis`, `data_source`, `period_start_year`, `period_start_month`, `period_end_year`, `period_end_month`, `sample_size`, `preregistered`, `incentivized`, `vendor_affiliated`, `focus_topic`, `focus_topic_secondary`, `focus_dimension`

### b. Define the units (task, then arms and outcomes under each)

Name what the paper did, from the evidence, and nothing more yet. One task per distinct piece of work done by a distinct sample (the same work given to two samples is two tasks; two kinds of work given to one sample are two tasks; one piece of work scored on several measures is one task; a pre-treatment round, a later round or a follow-up survey is an occasion of the same task, not a task). Under each task its arms — the reference arm first (is_baseline), the arm the others are compared with, then one arm per AI condition in the paper's order — each with a label, what it got, and the AI model and its role; a task with several reference arms names on each treatment arm the one it is compared with; and its outcomes — every measure the paper reports for the task with a contrast between arms, work performance, time, quality, behaviour, use of the tool, self-reports, learning, labour-market outcomes — each, for now, as its finding type. The next stage labels the task and the arms.

Fields: `task_id`, `task_name`

Per arm: `arm_id`, `arm_label`, `is_baseline`, `compared_with`, `arm_description`, `ai_model`, `ai_role`

Per outcome: `outcome_id`, `outcome_finding`

### c. Label the units (task, then arms under each)

Classify the task and its arms. The task: its category, occupation, structure and embodiment, and the four complexity scores from the rubric, marking in the paper the sentences the scores rest on. Each arm: what the reference arm is (control_type, on the reference arm only), who its people are, their population type, expertise and representativeness (in a randomized split these are the same for every arm: copy them from the reference arm; in a comparison across populations each arm describes its own), whether the AI was agentic and how AI enters the study for the arm.

Fields: `entry_type`, `task_label`, `task_label_components`, `soc_major_group`, `task_structure`, `task_embodiment`, `k_score`, `g_score`, `i_score`, `r_score`, `task_notes`

Per arm: `control_type`, `sample_population`, `sample_population_type`, `sample_expertise`, `sample_representativeness`, `is_agentic`, `ai_measure`, `arm_notes`

### d. Match (study)

Your units are listed above the model's list of what the paper estimates: one row per task, arm against reference arm, outcome, subgroup and horizon, with the sentence it rests on behind the row's page tag. For each row pick the task, the arm and the outcome of yours it belongs to and mark it matched; mark model_only_keep when the model found a unit you missed and the paper does report it (add the unit in the define stage), model_only_drop when the paper does not estimate it, unsure otherwise. Units of yours no row points to are listed under the table: the model's misses.

Fields: `model_estimands`

### e. Verify the estimates (study, then results under each)

The model's estimates, grouped under their estimand and the unit of yours it was matched to, one per specification with the cell it was read from: check each against the PDF (its page tag) and press ＋ row to accept it as a result row under your task, with your outcome's id and the estimate's id kept; mark wrong, duplicate or not_an_estimate otherwise, with a note. Then add by hand any estimate the model missed: one row per arm, outcome measure, subgroup and horizon, the reference arm's rows included, numbers as printed, is_main on the specification the results section leads with.

Fields: `model_estimates`

Per result: `arm`, `vs_arm`, `outcome`, `measure`, `measure_unit`, `outcome_class`, `finding_type`, `measure_kind`, `direction`, `contrast_type`, `estimand_type`, `subgroup`, `horizon`, `measured_on`, `statistic`, `n`, `n_obs`, `cluster_level`, `mean`, `sd`, `effect_reported`, `effect_value`, `effect_type`, `effect_units`, `se`, `ci_low`, `ci_high`, `p_value`, `p_reported`, `estimated`, `is_main`, `source`, `estimate`, `result_notes`

### f. Summary and check (study)

Read the summary and its evidence statements against the rows (in a blind import they are empty): every statement with a number should rest on a row. Write in study_notes what a later reader must know about the paper as a whole; then press done with this paper.

Fields: `peer_reviewed`, `summary`, `evidence_statements`, `study_notes`

## Variables

### Study (once per paper)

- **`screen_ai_treatment`** — Screening 1: AI as the treatment (one category; filled by the coder, left empty by the model)  
  whether a generative AI tool is used while the measured work is produced, compared with the same work done without it (not met when the AI is used only before the measurement as a tutor, feedback tool or practice aid, when both arms use AI, when AI is only the researchers' method, or when it is evaluated on its own with no humans using it).
    - `true`: the criterion is met
    - `false`: clearly not met
    - `unclear`: the paper does not let you decide; say why in study_notes
- **`screen_work_outcome`** — Screening 2: a work outcome (one category; filled by the coder, left empty by the model)  
  whether an outcome is the output of a work task, or of a task built to emulate one, judged on time, quantity, quality or accuracy (not met: grades and test scores, puzzles that stand for no job, how people worked rather than what they produced, a recipient's health or experience, well-being, attitudes, trust or perceptions alone).
    - `true`: the criterion is met
    - `false`: clearly not met
    - `unclear`: the paper does not let you decide; say why in study_notes
- **`screen_design`** — Screening 4: an experimental or quasi-experimental design (one category; filled by the coder, left empty by the model)  
  whether the paper compares work done with the AI against work done without it by design: an RCT, a lab or field experiment, a natural or quasi-experiment, a single group before and after (not met: surveys, qualitative or case studies, reviews, theory, descriptive studies, a protocol without results).
    - `true`: the criterion is met
    - `false`: clearly not met
    - `unclear`: the paper does not let you decide; say why in study_notes
- **`scale`** — Scale (one category; required; with its own quote; confidence group `design`)  
  the level at which the study examines AI's effects, by the primary unit of analysis and the level at which outcomes and conclusions are analysed, not by sample size or setting: a large sample of individual workers is micro; meso only when organisational outcomes are directly examined; macro only when aggregate labour-market or economic outcomes are studied; with several levels, the primary level of the empirical analysis.
    - `micro`: effects on individuals or small teams: worker productivity, behaviour, skills, task performance, also when the participants work within firms or across several organisations
    - `meso`: effects on organisations, firms, workplaces or organisational structures: firm-level productivity, staffing, workflows, organisational performance
    - `macro`: effects on labour markets, industries, regions or entire economies: aggregate employment, wages, occupational demand, economy-wide productivity
- **`research_design`** — Research design (one category; required; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  the study's overall empirical design, by how AI exposure is assigned and how the study is organised, for the paper's main with-versus-without-AI comparison; a paper whose tasks differ in design takes the main comparison's, the others noted in task_notes; the estimator goes in identification_strategy.
    - `lab_rct`: participants randomly assigned to AI conditions in a controlled, in-person setting
    - `online_rct`: participants randomly assigned in an online experiment or web-based setting
    - `field_rct`: participants randomly assigned in a real workplace or market
    - `natural_experiment`: AI exposure arises from an external event or plausibly exogenous variation outside the researchers' control: a launch, a rollout, a policy
    - `observational`: naturally occurring AI use or exposure analysed without experimental assignment and without an exogenous event; identification_strategy says how the comparison is made
    - `descriptive`: describes AI use or outcomes without a treatment or exposure comparison
    - `quasi_experiment` (Quasi-experiment): the researchers assign the AI condition without randomisation: to intact groups (classes, cohorts, teams, sites) or to periods (the same people first without, then with the AI, in a fixed order); not an external event (natural experiment) and not self-chosen use (observational) [added in batch user-2026-11-20]
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`identification_strategy`** — Identification strategy (one category; required; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  the primary method used to identify or estimate the causal effect of AI exposure in the main comparison: the actual estimation method, not a broad label such as natural experiment; a specific strategy over generic regression adjustment.
    - `random_assignment`: causal effects identified through randomized treatment assignment
    - `difference_in_differences`: changes in outcomes between treated and comparison groups before and after AI exposure, staggered adoption designs included
    - `regression_discontinuity`: effects identified at a treatment-assignment threshold
    - `instrumental_variable`: an instrument that shifts AI exposure but is assumed not to affect outcomes directly
    - `interrupted_time_series`: changes in outcome levels or trends after the AI's introduction, from repeated observations over time
    - `matching`: comparable treated and untreated groups constructed on observed characteristics
    - `regression_adjustment`: statistical controls for observed confounders without a more specific identification strategy
    - `pre_post` (Pre/post): outcomes before and after AI adoption without an untreated comparison group
    - `none`: no causal identification strategy is implemented
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`experimental_design`** — Experimental design (one category; with its own quote; confidence group `design`)  
  whether the same people did the work with and without AI or different people did.
    - `within_person`: the same people do the task with and without the AI
    - `across_person`: different people in the arms
    - `not_applicable`: no with-versus-without contrast at the person level
- **`unit_of_analysis`** — Unit of analysis (one category; required; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  the unit the main estimates are computed on.
    - `individual`
    - `team`
    - `firm`
    - `occupation`
    - `region_or_country`
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`data_source`** — Data source (several categories; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  the data actually analysed, all that apply; not how participants were recruited or how data were collected: MTurk, Prolific and similar platforms used only for recruitment are neither online_freelancing_data nor online_platform_data.
    - `experimental_data`: data generated through a researcher-designed experiment or intervention
    - `job_postings`: job advertisements or vacancy data
    - `worker_household_survey` (worker - household survey): survey data from workers, individuals or households, online surveys outside experiments included
    - `firm_survey`: survey data from firms or employers
    - `public_admin_data`: government or public administrative records, e.g. Statistics Denmark
    - `private_admin_data`: internal firm or private administrative records, e.g. ADP payroll, HR or hiring records
    - `ai_usage_data`: observed AI usage or interaction data, e.g. the Anthropic Economic Index, Google ATLAS
    - `online_cvs`: online professional profiles or employment histories, e.g. Revelio, LinkedIn
    - `online_platform_data`: observed activity or records from digital platforms, e.g. GitHub
    - `online_freelancing_data`: online freelance labour markets: freelancers, contracts, earnings or platform activity, e.g. Upwork, Fiverr
    - `other`: none of the categories fits: the paper's own term in `proposed`
- **`period_start_year`** — Data period start, year (integer; with its own quote; confidence group `design`)  
  the year the data begin, as the paper states it.
- **`period_start_month`** — Data period start, month (integer)  
  the month (1-12) the data begin, when the paper gives it; null otherwise.
- **`period_end_year`** — Data period end, year (integer; with its own quote; confidence group `design`)  
  the year the data end, as the paper states it.
- **`period_end_month`** — Data period end, month (integer)  
  the month (1-12) the data end, when the paper gives it; null otherwise.
- **`sample_size`** — Sample size (integer; required; with its own quote; confidence group `design`)  
  the analysed number of human participants in the comparison that establishes the AI effect (the with-versus-without-AI design research_design describes), across its tasks; not a survey, descriptive dataset or pilot in the same paper; with several qualifying studies, the largest; people, never observations, tasks or firms (give those in study_notes); -1 if not stated.
- **`preregistered`** — Preregistered (one category; with its own quote; confidence group `design`)  
  whether the study was preregistered (a registry, an analysis plan) as the paper states it.
    - `yes`
    - `no`
    - `not_stated`: the paper does not say
- **`preregistration_id`** — Preregistration id (text, one line; with its own quote; confidence group `design`; not shown to the coder)  
  the registration as printed (AsPredicted #275284, AEARCTR-0012345, OSF link, a trial registry number); null when none is printed.
- **`also_reported_in`** — Also reported in (text, one line; with its own quote; confidence group `design`; not shown to the coder)  
  the paper's own statement that its experiment or data are also reported elsewhere: an earlier working-paper version, a companion paper on other outcomes of the same trial, a re-analysis of a published experiment (title, venue or identifier as printed); null when the paper says nothing of the kind.
- **`incentivized`** — Performance incentives (one category; with its own quote; confidence group `design`)  
  whether participants' pay, grade or advancement depended on their performance in the task (performance pay, a bonus, a graded assignment), not merely on taking part; if unclear, default to not_stated.
    - `yes`
    - `no`
    - `not_stated`: the paper does not say
- **`vendor_affiliated`** — Vendor affiliated (one category; filled by the coder, left empty by the model)  
  whether an author is affiliated with, or the study was funded or run by, the provider of the AI tool studied (the firm that makes or sells it); read from the title page and the funding note by the coder, which the model does not see.
    - `yes`
    - `no`
    - `not_stated`: the paper does not say
- **`focus_topic`** — Focus topic (one category; with its own quote; open: `other` + the paper's term allowed)  
  the one topic the paper's stated research question speaks to first; the quote is where the paper states its question.
    - `inequality`: Findings are about inequality effects of AI.
    - `productivity`: Findings are about productivity effects of AI.
    - `substitute_complement`: Findings relate to the substitutions of humans by AI and/or to AI and humans complementing each other.
    - `entry_level`: Findings speak to the debate on AI affecting entry-level jobs.
    - `other`: none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits
- **`focus_topic_secondary`** — Focus topic (secondary) (several categories; with its own quote; open: `other` + the paper's term allowed)  
  other topics the findings also speak to, each with its own quote; empty when there is none; never other beside a category that fits.
    - `inequality`: Findings are about inequality effects of AI.
    - `productivity`: Findings are about productivity effects of AI.
    - `substitute_complement`: Findings relate to the substitutions of humans by AI and/or to AI and humans complementing each other.
    - `entry_level`: Findings speak to the debate on AI affecting entry-level jobs.
    - `other`: none of the categories fits: give the paper's own term in `proposed`; never beside a category that fits
- **`focus_dimension`** — Focus dimension (several categories; with its own quote)  
  whether the study focuses on workers (supply) or on employers' demand for labour (demand); both only when both are explicitly studied. Default to supply for worker-focused studies, including most AI productivity and collaboration experiments; never infer demand from productivity gains, economic outcomes or possible employment implications; demand only when employer labour demand is directly examined. Quote the paper's own statement of its question or findings, never a cited work.
    - `demand`: only studies explicitly examining employers' labour requirements: job postings, vacancies, recruitment, hiring patterns, skill demand, workforce expansion or reduction
    - `supply`: any study about workers: their tasks, skills, behaviour, AI use, productivity, performance, wages or employment outcomes, including experiments with individuals, professionals or teams doing work tasks
- **`peer_reviewed`** — Peer reviewed (one category; filled in code, not by the model)  
  filled in code from the record's venue and the predatory-journal list, not by the model.
    - `yes`
    - `no`
    - `predatory_journal`
      Maybe we should exclude from our dataset atogether? use this list: https://www.predatoryjournals.org/the-list
- **`summary`** — Summary (text; written by the summary call)  
  four to eight sentences stating the paper's main findings with their numbers, in plain language; written by the summary call, nothing that is not in the paper.
- **`model_estimands`** — Model estimands (table; covered by the row's quote; filled in code, not by the model)  
  what the model found the paper estimates: one row per task, arm against reference arm, outcome, subgroup and horizon, with the coder's match verdict.
    Columns: `estimand_id` (Id); `task` (Task); `arm` (Arm); `vs_arm` (vs); `outcome` (Outcome (the model's name)); `subgroup` (Subgroup); `horizon` (Horizon); `exhibits` (Exhibits); `match` (Match); `coder_task` (Your task); `coder_arm` (Your arm); `coder_outcome` (Your outcome); `note` (Note)
- **`model_estimates`** — Model estimates (table; covered by the row's quote; filled in code, not by the model)  
  the model's estimates, one per estimand and specification with the cell they were read from; ＋ row accepts one as a result row.
    Columns: `task` (Task); `estimate_id` (Id); `estimand_id` (Estimand); `role` (Role); `arm` (Arm); `vs_arm` (vs); `measure` (Measure); `measure_unit` (Unit); `subgroup` (Subgroup); `horizon` (Horizon); `n` (n); `n_obs` (n obs); `mean` (Mean); `sd` (SD); `effect_reported` (Effect (as printed)); `effect_value` (Effect); `effect_type` (Effect type); `effect_units` (Units); `se` (SE); `ci_low` (CI low); `ci_high` (CI high); `p_value` (p); `p_reported` (p printed); `cluster_level` (Clustered on); `source` (Source); `flags` (Checks); `is_main` (Main); `verdict` (Verdict); `note` (Note)
- **`evidence_statements`** — Evidence statements (table; covered by the row's quote; written by the summary call)  
  one row per finding of the summary: the finding in one sentence with the number as printed, backed by the quoted passage; result_ref names the result row it rests on as task_id/arm_id/measure, or is null for a finding with no row.
    Columns: `statement` (Statement); `result_ref` (Result row)
- **`study_notes`** — Study notes (text)  
  anything a coder must know about the paper as a whole: several studies, exclusions, discrepancies between text and tables.
- **`evidence_items`** — Evidence items (table; filled in code, not by the model)  
  the numbered passages and tables the reader took from the methods and results, one row each in the order they appear; bears_on names the fields the reader thought the item supports.
    Columns: `n` (No.); `page` (Page); `kind` (Kind); `text` (Text); `note` (Note); `bears_on` (Bears on)

### Task (one per distinct task)

- **`task_id`** — Task id (text, one line; required; covered by the row's quote)  
  T1, T2, ... in the order the paper presents the tasks; S2.T1 when the paper's studies are numbered and repeat tasks.
- **`task_name`** — Task name (text, one line; required; covered by the row's quote; confidence group `task`)  
  a short unique name for the task made from the paper's description: 'classification of chest X-rays', 'mid-level professional writing', 'customer support chats'.
- **`task_label`** — Task label (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `task`)  
  the category the core activity falls in, for a single task only (null for a bundle, for general work and for an entry that is no task; their parts go in task_label_components). Define the task by what the AI helped with, then label that work as if no AI were involved; label the activity by its main product, not by the occupation, the setting, the tool or the outcome the study measures; the form of the answer does not decide (an answer written as an email, or chosen from multiple-choice options, is labelled by the work needed to reach it); main effort decides: an activity that is only a small step towards another takes the other's label, and several of about the same weight make the entry a bundle.
    - `writing_editing` (Writing & editing): producing a text, or changing, condensing or combining existing text, where the text itself is the product and is judged as a text: clear, correct, fitting or convincing (drafting a cover letter, press release or essay; revising a draft for clarity; summarizing a report; combining several articles into one overview; writing a persuasive message). If the text only delivers something else, label what it delivers: a new idea is thinking_creatively, a solution to a problem is analytical_problem_solving, and facts looked up in sources are finding_information
    - `translation`: turning text or speech from one language into another while keeping its meaning (translating a contract; subtitling a film; interpreting in a meeting; correcting a machine translation)
    - `programming`: writing, changing, debugging, testing or reviewing code, where working code is the product (implementing a function; fixing a bug; writing unit tests; building a web page). Code written only to compute results from data is data_analysis
    - `data_analysis`: deriving results from a dataset by calculating, modelling, visualising or systematically coding it, where the result is not stated beforehand, also when this is done by writing code (running a regression; building a spreadsheet model; computing sales trends; coding 50 interviews for recurring themes; predicting demand with a statistical model)
    - `finding_information`: locating or understanding what sources say in order to answer a question, where the answer is stated in a source; includes reading comprehension (searching the web for a regulation; finding a clause in a contract; answering questions about a text)
    - `analytical_problem_solving`: working out a solution, diagnosis, decision or recommendation for a stated problem through reasoning, where the answer can be defended as right or better than others, also when it is delivered as a text such as an email or a report (solving a maths or logic problem; diagnosing a patient from a case history; analysing a business case and recommending a strategy; writing a legal opinion; deciding how many units of a product to order, given its costs and the expected demand)
    - `evaluating_classifying` (Evaluating & classifying): judging given items, options or events on their own merits: assigning a category, rating quality, giving feedback, choosing among them, or estimating how likely or how large something is (labelling images; grading essays; screening CVs; giving peer feedback; choosing between suppliers; predicting an election result by judgement). A multiple-choice question is not evaluating_classifying just because the answers are listed: label the work needed to find the right one (a maths question with four options is analytical_problem_solving)
    - `thinking_creatively`: developing new ideas, concepts, designs or artistic work, where originality is the aim and many different answers are fine; includes texts in which the idea counts more than the craft, such as stories, slogans and titles, and generating ideas for a business problem (brainstorming product ideas; finding a slogan; writing a short story; sketching a logo; designing a user interface). Choosing and justifying one solution is analytical_problem_solving
    - `planning`: arranging steps, time or resources in advance to reach a given goal, where the product is a plan; includes scheduling (drawing up a project plan; scheduling shifts; planning an event; preparing a lesson plan; allocating a budget across tasks). A decision on how much to buy, order or invest is analytical_problem_solving, also when it is repeated over several rounds
    - `customer_interaction`: serving or dealing with customers, clients or other outside parties in a live, two-way exchange (answering support chats; taking calls in a call centre; selling in a shop; handling a complaint in conversation; negotiating with a supplier)
    - `physical_manual_tasks` (Physical & manual tasks): bodily work or handling objects, materials or equipment, where the physical activity is the core of the work (assembling components; operating machinery; delivering goods; hands-on patient care)
    - `other`: a single task that none of the labels above fits; the paper's own term is required in `proposed` (teaching in conversation; internal meetings; data entry; filling in administrative forms). Bundles, general work and entries that are not tasks are never other
- **`entry_type`** — Entry type (one category; with its own quote; filled in code, not by the model; confidence group `task`)  
  what this entry is: a piece of work the participants did and then its task type (single_task, bundle, general_work), or something else the paper reports results for. The task figures count the three task types; the other kinds keep their outcomes and stay out of the figures by task.
    - `single_task`: one core activity with one main kind of output, whether set by the researchers or observed in people's regular work. The number of activities decides, not the setting: regular work observed over months is a single task if it is mainly one activity (writing a cover letter in an online experiment; developers' code contributions on GitHub; agents' customer chats over a year; doctors writing clinical notes with an AI scribe). Gets one task_label
    - `bundle` (Bundle of tasks): a defined set of different pieces of work that the study tested together, with a result only for the set as a whole (a consulting case with analysis, writing and a presentation scored together; a battery of short tasks with one combined score). If the paper reports a result for each piece, each piece is a single task. No task_label; up to three labels for its parts in task_label_components, the largest first, or in the paper's order when they weigh about the same
    - `general_work`: a whole job or period of work with several activities that are not set in advance and cannot be separated (office workers' email, documents and meetings over several months; physicians' clinical practice as a whole). No task_label; up to three labels for its activities in task_label_components if the paper describes them, the largest first, otherwise none
    - `pooled` (Pooled over other entries): an analysis that pools other entries of this paper (three companies' experiments averaged, several countries' samples pooled); its description names the entries pooled; never counted as a task
    - `survey_or_test` (Survey, test or imagined task): a questionnaire, a skills or creativity test with no work product (a divergent-association test, an AI-literacy scale), a willingness-to-pay elicitation, or a task the participants only imagined doing
    - `ai_use_or_adoption` (Use or adoption of the AI): how much the participants used or took up the AI, or how they got around a ban (VPN searches, Tor use): an outcome of access, not work done with the tool
    - `ai_only_output` (The AI's own output): no person did the work: the AI's output was produced and scored (a model benchmark, AI-only forecasts, readability of AI summaries)
    - `programme_or_market_result`: an outcome of a programme, a population or a market rather than of people doing a task: hospital visits of a patient population, quality metrics of a programme, price accuracy of a market, employment after a training workshop
    - `step_or_check_of_another_entry`: a rating round, a text analysis, a replication check or a participation count that belongs to another entry of this paper; it carries no task of its own
- **`task_label_components`** — Task label components (several categories; with its own quote; filled in code, not by the model)  
  for a bundle or general work: the labels of its parts, the largest first, at most three (a bundle whose parts weigh about the same lists them in the paper's order; general work only when the paper describes the activities); empty for a single task and for an entry that is no task; never other.
    - `writing_editing` (Writing & editing): producing a text, or changing, condensing or combining existing text, where the text itself is the product and is judged as a text: clear, correct, fitting or convincing (drafting a cover letter, press release or essay; revising a draft for clarity; summarizing a report; combining several articles into one overview; writing a persuasive message). If the text only delivers something else, label what it delivers: a new idea is thinking_creatively, a solution to a problem is analytical_problem_solving, and facts looked up in sources are finding_information
    - `translation`: turning text or speech from one language into another while keeping its meaning (translating a contract; subtitling a film; interpreting in a meeting; correcting a machine translation)
    - `programming`: writing, changing, debugging, testing or reviewing code, where working code is the product (implementing a function; fixing a bug; writing unit tests; building a web page). Code written only to compute results from data is data_analysis
    - `data_analysis`: deriving results from a dataset by calculating, modelling, visualising or systematically coding it, where the result is not stated beforehand, also when this is done by writing code (running a regression; building a spreadsheet model; computing sales trends; coding 50 interviews for recurring themes; predicting demand with a statistical model)
    - `finding_information`: locating or understanding what sources say in order to answer a question, where the answer is stated in a source; includes reading comprehension (searching the web for a regulation; finding a clause in a contract; answering questions about a text)
    - `analytical_problem_solving`: working out a solution, diagnosis, decision or recommendation for a stated problem through reasoning, where the answer can be defended as right or better than others, also when it is delivered as a text such as an email or a report (solving a maths or logic problem; diagnosing a patient from a case history; analysing a business case and recommending a strategy; writing a legal opinion; deciding how many units of a product to order, given its costs and the expected demand)
    - `evaluating_classifying` (Evaluating & classifying): judging given items, options or events on their own merits: assigning a category, rating quality, giving feedback, choosing among them, or estimating how likely or how large something is (labelling images; grading essays; screening CVs; giving peer feedback; choosing between suppliers; predicting an election result by judgement). A multiple-choice question is not evaluating_classifying just because the answers are listed: label the work needed to find the right one (a maths question with four options is analytical_problem_solving)
    - `thinking_creatively`: developing new ideas, concepts, designs or artistic work, where originality is the aim and many different answers are fine; includes texts in which the idea counts more than the craft, such as stories, slogans and titles, and generating ideas for a business problem (brainstorming product ideas; finding a slogan; writing a short story; sketching a logo; designing a user interface). Choosing and justifying one solution is analytical_problem_solving
    - `planning`: arranging steps, time or resources in advance to reach a given goal, where the product is a plan; includes scheduling (drawing up a project plan; scheduling shifts; planning an event; preparing a lesson plan; allocating a budget across tasks). A decision on how much to buy, order or invest is analytical_problem_solving, also when it is repeated over several rounds
    - `customer_interaction`: serving or dealing with customers, clients or other outside parties in a live, two-way exchange (answering support chats; taking calls in a call centre; selling in a shop; handling a complaint in conversation; negotiating with a supplier)
    - `physical_manual_tasks` (Physical & manual tasks): bodily work or handling objects, materials or equipment, where the physical activity is the core of the work (assembling components; operating machinery; delivering goods; hands-on patient care)
    - `other`: a single task that none of the labels above fits; the paper's own term is required in `proposed` (teaching in conversation; internal meetings; data entry; filling in administrative forms). Bundles, general work and entries that are not tasks are never other
- **`soc_major_group`** — SOC major group (one category; with its own quote; confidence group `task`)  
  the occupation the task belongs to (the work, not the participants): a legal memo is Legal (23) whoever writes it; not_applicable when none fits.
    - `11` (Management (11))
    - `13` (Business and Financial Operations (13))
    - `15` (Computer and Mathematical (15))
    - `17` (Architecture and Engineering (17))
    - `19` (Life, Physical, and Social Science (19))
    - `21` (Community and Social Services (21))
    - `23` (Legal (23))
    - `25` (Education, Training, and Library (25))
    - `27` (Arts, Design, Entertainment, Sports, and Media (27))
    - `29` (Healthcare Practitioners and Technical (29))
    - `31` (Healthcare Support (31))
    - `33` (Protective Service (33))
    - `35` (Food Preparation and Serving Related (35))
    - `37` (Building and Grounds Cleaning and Maintenance (37))
    - `39` (Personal Care and Service (39))
    - `41` (Sales and Related (41))
    - `43` (Office and Administrative Support (43))
    - `45` (Farming, Fishing, and Forestry (45))
    - `47` (Construction and Extraction (47))
    - `49` (Installation, Maintenance, and Repair (49))
    - `51` (Production (51))
    - `53` (Transportation and Material Moving (53))
    - `55` (Military Specific (55))
    - `not_applicable`: Anything not fitting above.
- **`task_structure`** — Task structure (one category; with its own quote; confidence group `task`)  
  closed when there is a verifiable right answer, open_ended when the output is quality-rated.
    - `closed`: scored by accuracy against a unambiguous solution
      Is there a verifiable right answer?
    - `open_ended` (open-ended): quality-rated
- **`task_embodiment`** — Embodiment (one category; with its own quote; confidence group `task`)  
  whether the task needs physical presence: remote unless the task requires face-to-face interaction (co_present) or bodily work (physical).
    - `remote` (remote - disembodied): task can be done with no need for physical presence, e.g. remotely via a computer (or phone)
    - `co_present` (Co-present): The task requires physical presence, mainly because it involves face-to-face interaction with people, but not manual work. E.g., teaching a class, conducting a patient consultation, in-store sales.
    - `physical`: The task requires bodily work or the handling of physical objects, materials or equipment.
- **`knowledge_education`** — Knowledge & education (evidence) (text; required; with its own quote; confidence group `complexity`; not shown to the coder)  
  what a person had to already know to do this at all: domain and level, scaffolding provided, what they still had to bring. Describe; do not score.
- **`goal_path_specification`** — Goal & path (evidence) (text; required; with its own quote; confidence group `complexity`; not shown to the coder)  
  how a solver would work out how to proceed: route obvious or discovered, one right answer or many, could one commit to a wrong route and fail; the objective and the done-state. Describe; do not score.
- **`interdependence`** — Interdependence (evidence) (text; required; with its own quote; confidence group `complexity`; not shown to the coder)  
  the internal structure of the work: parts of different kinds or one repeated unit; feedback while working; would an early mistake surface during the work or only at the end. Describe; do not score.
- **`resources_context`** — Resources & context (evidence) (text; required; with its own quote; confidence group `complexity`; not shown to the coder)  
  what a participant had to have or find beyond the instructions: documents, a codebase, data, tools, the internet, firm- or study-specific knowledge; handed over or to be supplied. Do not count the AI tool. Describe; do not score.
- **`task_notes`** — Task notes (text)  
  what a coder must know about the task: what participants did when the name does not say it, how arms map to the paper's conditions, a design that differs from the study's design_type, in a reversed design the worker the AI replaces, discrepancies.
- **`k_score`** — Knowledge & education: complex? (one category; filled by the coder, left empty by the model)  
  Knowledge and Education: is the task complex on this dimension? Yes or No by the rubric (the options carry the criteria); mark in the PDF the sentences the score rests on. If scaffolding substantially lowered the bar (worked examples, cheat-sheets, procedure-recall tools), score based on what participants actually had to bring after the scaffolding. Programming note: it is the depth of programming knowledge that matters, not the language name. Intro courses teach Python, Java, or C — but professional uses often require more than basics to use these languages effectively. Do not score a language as first-year simply because it appears in introductory curricula..
    - `yes`: the task requires second-year undergraduate knowledge or above. That is at least some degree of specialization within knowledge domain.
    - `no`: high-school or first-year undergraduate knowledge suffices, including basic undergraduate concepts.
- **`g_score`** — Goal & path: complex? (one category; filled by the coder, left empty by the model)  
  Goal Definition and Path Specification: is the task complex on this dimension? Yes or No by the rubric (the options carry the criteria); mark in the PDF the sentences the score rests on. Subjective or holistic grading is evidence of openness but not sufficient on its own — a concrete problem with an easy-to-infer route, rated holistically (e.g. "resolve this customer's issue," scored by CSAT), is still No. A clean outcome metric does not make a task closed if the route to it is hard to infer..
    - `yes`: the path to completion is hard to infer: it is not obvious how to proceed from the stated objective, OR there are many valid approaches / no single right answer, so it is easy to get lost or commit to a wrong route. Importantly, in getting lost there should be a mistake that makes the task fail. This includes tasks whose end-state and metric are perfectly clear but whose route is undiscovered and tasks where it is hard to identify what the objective even is. For example "improve firm profit," "get rich," "win the game", are all tasks whose route is hard to discover and the wrong path would cause a failure (e.g. company default or losing the game).
    - `no`: how to proceed is easy to infer, even if the instruction does not spell it out: a determinate done-state with an obvious or readily-found route and little risk of getting lost (a defined deliverable against a key or rubric, a specific problem with a specified target).
- **`i_score`** — Interdependence: complex? (one category; filled by the coder, left empty by the model)  
  Task Interdependence: is the task complex on this dimension? Yes or No by the rubric (the options carry the criteria); mark in the PDF the sentences the score rests on. Three rules: - Trivial decomposition is not interdependence. "You must do A before B" holds almost everywhere and is not the target. Score Yes only when the parts are of different nature and an early error is genuinely hard to spot and costly to undo. - Easy, timely correction defeats coupling. Fast, reliable feedback (a counterpart who corrects you, a rerunnable test, visible intermediate results) → No. Slow, noisy, or confounded feedback (a market signal weeks later) does not count. - Programming tasks: distinguish compile-time from deployment feedback. Compilers/tests catch syntax and unit-level errors quickly, but multi-day/multi-week projects surface the relevant feedback at integration or deployment — slow and noisy. A 1-hour task with a rerunnable test suite → No; an ongoing project where errors surface at launch or in downstream systems → Yes. - Do not score from the grading structure. A conjunctive grade ("pass all 12") or a single holistic score is a measurement property, not task structure; ignore it..
    - `yes`: the task combines genuinely *different* kinds of subtask, AND an error in an early or upstream component is *hard to catch as the work proceeds* and *likely to propagate or be costly to fix* — often forcing a partial restart rather than a local patch. The heart of the dimension is that mistakes are hard to detect mid-task and expensive to unwind, not that recovery is strictly impossible.
    - `no`: the work is either (a) a stream of independent or repeated homogeneous units (one chat after another, paragraph after paragraph), where an error stays local; or (b) coupled but where errors are *easy to catch and cheap to fix as you go* — a counterpart redirects you, you rerun a test, you see intermediate output and revise before completion.
- **`r_score`** — Resources & context: complex? (one category; filled by the coder, left empty by the model)  
  Resources and Context: is the task complex on this dimension? Yes or No by the rubric (the options carry the criteria); mark in the PDF the sentences the score rests on. Do not count the AI tool being studied as a resource — it is the treatment..
    - `yes`: the task requires substantial resources beyond what is handed to the participant: extensive materials to search or synthesise across a large context (e.g. a corpus of documents, multiple studies to browse, a large codebase, browsing the internet for at least an hour), specialist data sources or tools, or substantial context-specific knowledge — whether firm-specific (e.g. tacit knowledge), study-specific, procedural, or otherwise — that the participant must bring or that would need to be supplied to a model.
    - `no`: the task is self-contained: a few materials sitting directly in front of the participant suffice, and it draws only on general knowledge or basic everyday tacit knowledge.

### Arm (one per condition of a task, the reference arm included)

- **`arm_id`** — Arm id (text, one line; required; covered by the row's quote)  
  C for the reference arm, T1, T2, ... for the treatment arms of this task, in the paper's order.
- **`arm_label`** — Arm label (text, one line; required; covered by the row's quote)  
  the paper's own name for the condition ('Control', 'ChatGPT access', 'GPT-4 + overview').
- **`is_baseline`** — Reference arm (true / false; required; covered by the row's quote)  
  true for the one arm of the task the others are compared with: usually the people doing the work without the AI, or before getting it; control_type says what the comparison is.
- **`compared_with`** — Compared with (text, one line; filled by the coder, left empty by the model)  
  the arm_id of the reference arm this arm is compared with; empty when the task has one reference arm (then every other arm is compared with it).
- **`control_type`** — Control type (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `arm`)  
  what the reference arm is, on the reference arm only (null on the treatment arms).
    - `no_ai_concurrent` (no AI, concurrent group): a concurrent group or condition doing the task without the AI, drawn from the same pool (randomized or assigned; design_type says which)
    - `no_ai_prior` (no AI, the same units before): the same people or units before access: a pre-period, an own baseline, the not-yet-treated state of a rollout
    - `no_ai_after` (no AI, the same units after): the same people or units after the AI was taken away (a ban, an outage, the end of access): the time or group with the AI is the treatment arm, the one without it the reference arm, whatever the paper calls the treatment
    - `placebo_tool` (another, non-AI tool): the comparison condition got a non-AI aid instead: a search engine, documentation, templates, a checklist, non-generative software
    - `other_ai` (another AI): a different AI system or configuration is the comparison (an older model, no retrieval, a different prompt or interface, non-agentic); every arm uses AI
    - `expert_benchmark`: unassisted experts or incumbents whose performance is the reference for AI-assisted others: a different population, not an assigned condition
    - `ai_alone` (the AI alone): the AI's own output with no human; recorded only when the paper's contrast is against it, with n_arm null
    - `external_norm`: a published norm, a historical rate or a market benchmark; no participants
    - `none`: no comparison: a single arm, descriptive
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`sample_population`** — Sample population (text, one line; required; with its own quote; confidence group `arm`)  
  who the people in this arm are, in the paper's own words: 'BCG consultants', 'third-year law students', 'customer support agents of a Fortune 500 firm'.
- **`sample_population_type`** — Population type (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `arm`)  
  the kind of people the outcomes are measured on: the actual population whose outcomes are measured, not everyone the study mentions. The specific category wins over the generic one; recruitment through an online platform or panel takes precedence over general_population whatever the age, nationality or demographic restrictions; never other merely because a sample is heterogeneous or distinctively described.
    - `students`: university or school students
    - `crowdworkers_online_panel` (crowdworkers/online panel): Prolific, MTurk, similar platforms
    - `general_population`: members of the public or of sub-populations: convenience samples, job applicants, mixed groups of adults without a shared task-relevant occupation
    - `professionals_in_domain` (Professionals, in-domain): People working in the occupation the task comes from such as consultants on consulting tasks, radiologists on X-ray
    - `professionals_out_of_domain` (Professionals, out-of-domain): Professionals doing a task outside their field
    - `ai_alone` (AI alone, no human participants): no person did the work in this arm: the AI's own output was scored (an AI-only condition, simulated personas, synthetic agents); n_arm null. Every arm whose control type is ai_alone takes it. Arms coded ai_alone are left out of the with-versus-without-AI analysis, which compares people working with the AI against people working without it [added in batch user-2026-11-20]
    - `recipients` (recipients of the work): the people the work is for, when the outcomes are measured on them: patients counselled, customers served, students taught (a reversed design, see the rules)
    - `other`: only when none of the categories fits: the paper's own term in `proposed`
- **`sample_expertise`** — Expertise (one category; with its own quote; confidence group `arm`)  
  the arm's training and experience in the domain of the task, decided in this order: (1) people employed in the occupation the task belongs to are expert, whatever their seniority and whatever spread of skill or experience the paper reports among them, unless the paper itself calls them junior, then intermediate; (2) students in the field and trainees are intermediate; (3) people with no training in the domain (the general public, crowdworkers, job applicants, students outside the field) are novice; (4) mixed only when the arm deliberately combines people from different levels in this sense (students with professionals, laypeople with experts), never for a reported skill spread within one occupational sample; (5) not_applicable only for a task with no domain anyone could be trained in (a hidden-profile game, a generic survey); (6) not_stated when the paper says nothing about who the people are.
    - `novice`: no training in the task domain: the general public, crowdworkers, job applicants, students outside the field; a sample described as needing no specific industry or contextual knowledge
    - `intermediate`: students in the field, trainees, and staff the paper itself calls junior
    - `expert`: employed in the occupation the task belongs to, whatever the seniority or the spread of skill the paper reports, unless the paper itself calls them junior
    - `mixed`: the arm deliberately combines people from different levels (students with professionals, laypeople with experts); a reported spread of skill or experience within one occupational sample is not mixed
    - `not_applicable`: the task has no domain anyone could be trained in
    - `not_stated`: the paper gives no information on who the people are [added in batch 2026-11-03]
- **`sample_representativeness`** — Representativeness (one category; with its own quote; confidence group `arm`)  
  how the arm's sample relates to a population.
    - `population_wide` (Population-wide): e.g. register data in Denmark
    - `representative_sample`: e.g. household or firm survey
    - `non_representative_sample` (non-representative sample): e.g. small experiment
- **`countries`** — Countries (list; with its own quote; confidence group `arm`)  
  where the arm's people or data come from, not the authors; 'online, unspecified' when the paper does not say.
- **`n_arm`** — People in the arm (integer; with its own quote; confidence group `arm`)  
  human subjects who did this task in this arm; null if not stated.
- **`arm_description`** — What this arm got (text; required; with its own quote; confidence group `arm`)  
  tool, access, training, prompts, restrictions: what made this condition what it was.
- **`arm_notes`** — Arm notes (text)  
  anything a coder must know about the arm.
- **`ai_model`** — AI model (text, one line; with its own quote; confidence group `arm`)  
  the exact system this arm used, with version and access route ('GPT-4 via ChatGPT Plus', 'GitHub Copilot', 'Claude Sonnet 4'); null for a no-AI reference arm or if not stated.
- **`ai_role`** — AI role (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `arm`)  
  how the work was divided between the person and the AI in this arm, one code: the person asks the AI on demand (open_ended_assistance); the AI drafts and the person edits (human_review); the person produces and the AI gives feedback (ai_review); the AI recommends and the person decides (ai_advice); the AI prepares the inputs the person works from (ai_prepares_inputs); the AI acts and the person oversees (ai_acts_human_oversees, the agentic case); the AI is the other party (ai_as_counterpart); the AI alone, no person (ai_only); none for a no-AI reference arm. Whether use was required or optional is ai_use_required, not a role.
    - `open_ended_assistance` (Open-ended assistance): the person does the work and may ask the AI anything, as often as they like: a chatbot, a coding assistant in the editor, a general-purpose model with free access
      How was AI used to solve the task?
    - `ai_review`: the person produces the work and the AI reviews it: feedback, corrections, suggestions on a draft, automated grading the person sees
    - `ai_advice`: the AI gives a recommendation, prediction, label or ranking and the person makes the decision: decision support, suggested categories, pre-generated advice shown before the choice
    - `human_review`: the AI produces the draft or the output and the person reviews, edits or signs it: an AI scribe's note, a drafted pitch or reply the person may change, pre-generated text the person finalises
    - `ai_only` (AI-only): no person did the work in this arm: the AI's own output was produced and scored
    - `ai_prepares_inputs` (AI prepares the inputs): the AI produces what the person works from, and the person does the work: a chart or document summary read before the task, retrieved or pre-filled material, a transcript; the person does not edit the AI output as the product [added in batch review-2026-11-25]
    - `ai_acts_human_oversees` (AI acts, the person oversees): the AI carries out the task or deals with third parties on the person's behalf and the person supervises, intervenes or approves: an agent replying to customers or followers, an autonomous assistant facing patients, a workflow the AI runs with a person in the loop; is_agentic is usually true [added in batch review-2026-11-25]
    - `ai_as_counterpart` (AI as the other party): the AI is the party the person deals with rather than a tool: a negotiation counterpart, a simulated client, patient or interviewer, a teammate the person works alongside [added in batch review-2026-11-25]
    - `none`: the arm did not use AI (a no-AI reference arm)
    - `other`
- **`ai_use_required`** — AI use required (one category; with its own quote; confidence group `arm`; not shown to the coder)  
  whether the people in this arm had to use the AI (assigned, mandated, built into the workflow), could use it as they chose (optional access, provisioned but not enforced), or the paper does not say; null for a no-AI reference arm. It decides what an intention-to-treat estimate means (the user, 25 Nov 2026).
    - `required`: use was assigned or built into the task
    - `optional`: access was given and use left to the person
    - `not_stated`: the paper does not say
- **`is_agentic`** — Agentic tool (true / false; with its own quote; confidence group `arm`)  
  whether the AI autonomously executes a multi-step task or workflow rather than merely responding or assisting: true when it independently determines and executes successive actions toward a goal (conducting an interview, navigating software, using tools, modifying files, completing a workflow with limited human intervention); false when it responds to individual prompts, generates content, recommends or assists without executing a sequence of actions on its own; null for a no-AI reference arm.
- **`ai_measure`** — How AI enters (one category; with its own quote; confidence group `arm`)  
  how AI exposure or use is operationalised in this arm; null for a no-AI reference arm.
    - `exposure`: potential exposure to AI measured through an index, score or proxy based on tasks, occupations or capabilities, e.g. Eloundou et al.
    - `adoption`: actual AI adoption or deployment by workers, firms or organisations, naturally occurring rollouts included, where adoption is not assigned by the researchers
    - `observed_usage`: actual intensity, frequency or patterns of AI use measured through usage logs, interactions or other behavioural records
    - `experimental_access`: the researchers assign, provide or withhold access to AI as part of an experimental intervention, whether or not the participants use it

### Outcome (one per measure the task is scored on)

- **`outcome_id`** — Outcome id (text, one line; required; covered by the row's quote; filled by the coder, left empty by the model)  
  O1, O2 … in the paper's order.
- **`outcome_name`** — Measure (text, one line; required; covered by the row's quote; filled by the coder, left empty by the model)  
  the outcome as the paper names it: 'time taken', 'average grade'.
- **`how_measured`** — How measured (text, one line; covered by the row's quote; filled by the coder, left empty by the model)  
  who or what produced the measure and against what standard: blinded professional graders on a 1-7 rubric, self-reported minutes, a timer.
- **`outcome_unit`** — Unit (text, one line; filled by the coder, left empty by the model)  
  the unit or scale of the measure as printed: 'minutes', '1-7 scale', 'percent correct', 'USD', 'count'; null when the paper gives none.
- **`outcome_direction`** — Better side (one category; filled by the coder, left empty by the model)  
  up if higher values are better (quality, output); down if lower is better (time, errors); neutral for a quantity without a better side.
    - `up`
    - `down`
    - `neutral`
- **`outcome_type`** — Outcome class (one category; filled by the coder, left empty by the model)  
  what kind of outcome the measure is, by what was measured and not by its name; every outcome measured while the treatment arm has the AI in use, with a with-versus-without-AI contrast, is a row; an outcome measured afterwards without the AI (a post-test, a retention test, later unaided work) is not a row: name it in task_notes.
    - `performance` (work performance): the work produced or the task performed, measured by graders, instruments, timers, counts or an answer key: time, output volume, quality, accuracy, errors, completion, creativity or novelty rated by others
    - `behaviour`: what people did, observed: use or adoption of the AI, reliance on or acceptance of its suggestions, take-up of the assigned condition, time allocation across tasks, effort, help-seeking, collaboration
    - `subjective` (subjective report): what people reported about themselves or the work: satisfaction, enjoyment, well-being, stress, perceived agency or autonomy, trust, confidence, self-assessed performance, beliefs, attitudes, intentions
    - `labour_market`: employment status, retention or attrition, earnings, hours, promotion, hiring
- **`outcome_finding`** — Finding type (one category; open: `other` + the paper's term allowed; filled by the coder, left empty by the model)  
  the finer kind of outcome this row measures.
    - `productivity_time` (Time taken): time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share
    - `productivity_quality` (Output quality): the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts
    - `employment_hiring` (Employment or hiring): employment status, hiring, retention or attrition as the outcome
    - `wages_earnings` (Wages or earnings): pay, earnings or income as the outcome
    - `labor_demand` (Labour demand): demand for workers or for a kind of work: vacancies, postings, hours demanded
    - `skill_split`: Lower- vs higher-skill effect
    - `task_shift`: Change in share/volume of a kind of work
    - `output_diversity`: Collective output diversity across people or items
    - `performance_dispersion`: the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks
    - `adoption_usage` (Adoption or usage of the AI): adoption or usage of AI as the outcome
    - `secondary_outcome`: well-being, attitudes, beliefs, trust
    - `other`: A result fitting none of the rest
- **`outcome_measure_kind`** — Measure kind (one category; open: `other` + the paper's term allowed; filled by the coder, left empty by the model)  
  for a performance outcome, what the measure counts: one level below the finding type, which follows from it (durations, counts per period, throughput and completion shares are time taken; ratings, pass rates and error counts are quality; a dispersion statistic is dispersion); null for an outcome of another class.
    - `duration` (duration per task or work item): time to complete a defined piece of work: minutes per task, handle time, hours to completion, time to reply
    - `output_count` (output count per period): pieces of work completed in a period: pull requests, commits, documents, emails replied to
    - `throughput` (throughput rate): output per unit of time: resolutions per hour, chats per hour
    - `completion_share` (completion share or composite index): the share of a task completed, or a quality-over-time index
    - `rating` (rating on a scale): quality judged by graders, experts or a model on a scale: a 1 to 7 quality score, a 4.0 grade, creativity, coherence
    - `pass_rate` (pass, acceptance or resolution rate): the share of work that meets a standard: correctness, build success, approval, resolution
    - `error_count` (error and revision counts): defects or rework counted on the output: hallucinations, review comments, merge conflicts
    - `dispersion` (dispersion between workers): a statistic of the spread of performance across people: a slope by baseline skill, a variance, a correlation of grades across tasks
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`outcome_measured_on`** — Measured on (one category; filled by the coder, left empty by the model)  
  whom or what the measure is taken on.
    - `worker` (the worker): the person doing the task: their time, throughput, errors, use of the tool, self-reports
    - `output` (the output): the work product, graded by others or against a key
    - `recipient` (the recipient): the person the work is for: a patient's comprehension of a consultation, a customer's satisfaction with the service

### Result (one row per arm, outcome measure, subgroup and horizon)

- **`arm`** — Arm (text, one line; required; covered by the row's quote)  
  the arm_id this row is for.
- **`vs_arm`** — Compared with (text, one line)  
  the arm_id the effect is measured against, usually C; null on a reference-arm row, which carries only n, mean and sd.
- **`measure`** — Measure (text, one line; required; covered by the row's quote; confidence group `results`)  
  the outcome as the paper names it: 'time to complete', 'quality grade', 'tickets resolved per hour'.
- **`measure_unit`** — Unit (text, one line; covered by the row's quote)  
  the unit or scale of the measure as printed: 'minutes', '1-7 scale', 'percent correct', 'USD', 'count'; null when the paper gives none.
- **`outcome_class`** — Outcome class (one category; required; covered by the row's quote; confidence group `results`)  
  what kind of outcome the measure is, by what was measured and not by its name; every outcome measured while the treatment arm has the AI in use, with a with-versus-without-AI contrast, is a row; an outcome measured afterwards without the AI (a post-test, a retention test, later unaided work) is not a row: name it in task_notes.
    - `performance` (work performance): the work produced or the task performed, measured by graders, instruments, timers, counts or an answer key: time, output volume, quality, accuracy, errors, completion, creativity or novelty rated by others
    - `behaviour`: what people did, observed: use or adoption of the AI, reliance on or acceptance of its suggestions, take-up of the assigned condition, time allocation across tasks, effort, help-seeking, collaboration
    - `subjective` (subjective report): what people reported about themselves or the work: satisfaction, enjoyment, well-being, stress, perceived agency or autonomy, trust, confidence, self-assessed performance, beliefs, attitudes, intentions
    - `labour_market`: employment status, retention or attrition, earnings, hours, promotion, hiring
- **`finding_type`** — Finding type (one category; open: `other` + the paper's term allowed; confidence group `results`)  
  the finer kind of outcome this row measures.
    - `productivity_time` (Time taken): time to complete a piece of work, or output per period: durations, counts per period, throughput, completion share
    - `productivity_quality` (Output quality): the quality of the work: ratings on a scale, pass or acceptance rates, error and revision counts
    - `employment_hiring` (Employment or hiring): employment status, hiring, retention or attrition as the outcome
    - `wages_earnings` (Wages or earnings): pay, earnings or income as the outcome
    - `labor_demand` (Labour demand): demand for workers or for a kind of work: vacancies, postings, hours demanded
    - `skill_split`: Lower- vs higher-skill effect
    - `task_shift`: Change in share/volume of a kind of work
    - `output_diversity`: Collective output diversity across people or items
    - `performance_dispersion`: the spread of performance across people: a slope by baseline skill, a variance, a correlation across tasks
    - `adoption_usage` (Adoption or usage of the AI): adoption or usage of AI as the outcome
    - `secondary_outcome`: well-being, attitudes, beliefs, trust
    - `other`: A result fitting none of the rest
- **`measure_kind`** — Measure kind (one category; open: `other` + the paper's term allowed; confidence group `results`)  
  for a performance outcome, what the measure counts: one level below the finding type, which follows from it (durations, counts per period, throughput and completion shares are time taken; ratings, pass rates and error counts are quality; a dispersion statistic is dispersion); null for an outcome of another class.
    - `duration` (duration per task or work item): time to complete a defined piece of work: minutes per task, handle time, hours to completion, time to reply
    - `output_count` (output count per period): pieces of work completed in a period: pull requests, commits, documents, emails replied to
    - `throughput` (throughput rate): output per unit of time: resolutions per hour, chats per hour
    - `completion_share` (completion share or composite index): the share of a task completed, or a quality-over-time index
    - `rating` (rating on a scale): quality judged by graders, experts or a model on a scale: a 1 to 7 quality score, a 4.0 grade, creativity, coherence
    - `pass_rate` (pass, acceptance or resolution rate): the share of work that meets a standard: correctness, build success, approval, resolution
    - `error_count` (error and revision counts): defects or rework counted on the output: hallucinations, review comments, merge conflicts
    - `dispersion` (dispersion between workers): a statistic of the spread of performance across people: a slope by baseline skill, a variance, a correlation of grades across tasks
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`direction`** — Better side (one category)  
  up if higher values are better (quality, output); down if lower is better (time, errors); neutral for a quantity without a better side.
    - `up`
    - `down`
    - `neutral`
- **`contrast_type`** — Contrast type (one category; open: `other` + the paper's term allowed)  
  what the effect compares; null on a reference-arm row.
    - `ai_vs_no_ai`: an AI arm against a no-AI reference arm (concurrent or placebo tool)
    - `pre_vs_post` (post vs pre): the same units after getting the AI against before
    - `ai_vs_ai`: two AI arms against each other (two tools, two models)
    - `ai_variant`: an AI arm against the same AI with a feature, prompt or interface changed
    - `dose`: more versus less use or access to the same AI
    - `vs_benchmark`: an arm against a benchmark that is not a condition of the study: unassisted experts, a published norm
    - `human_ai_vs_ai` (human+AI vs AI alone): people using the AI against the AI's own output with no human
    - `interaction`: the difference between two subgroups' AI effects
    - `association`: users against non-users without assignment
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`estimand_type`** — Estimand (one category)  
  which effect the row estimates, by how people entered the comparison; null on a reference-arm row.
    - `itt` (intent to treat): by assigned condition, whether or not the tool was used
    - `tot` (treatment on the treated): the effect for those who used the tool, with assignment as the instrument (LATE, TOT)
    - `per_protocol`: users or compliers only, by actual use, without instrumenting
    - `not_applicable`: no assignment: an observational association or a descriptive comparison
- **`subgroup`** — Subgroup (text, one line; required; covered by the row's quote; confidence group `results`)  
  'full sample', or the subset this row is for: of people ('bottom half of baseline ability'), of tasks ('routine topics'), of sites, of time since treatment.
- **`horizon`** — Horizon (text, one line; covered by the row's quote)  
  when the outcome is measured relative to AI access: 'same session', '8 weeks after rollout'; null if a single cross-section.
- **`measured_on`** — Measured on (one category; required; covered by the row's quote; confidence group `results`)  
  whom or what the measure is taken on.
    - `worker` (the worker): the person doing the task: their time, throughput, errors, use of the tool, self-reports
    - `output` (the output): the work product, graded by others or against a key
    - `recipient` (the recipient): the person the work is for: a patient's comprehension of a consultation, a customer's satisfaction with the service
- **`statistic`** — Statistic (one category; covered by the row's quote)  
  what the central value in `mean` is.
    - `mean`
    - `median`
    - `proportion`
    - `count`
    - `rate`
    - `other`
- **`n`** — n (integer; with its own quote)  
  people (or units) behind this row's value.
- **`n_obs`** — Observations (integer; with its own quote)  
  the observations behind the estimate when they differ from the people (tasks x participants, person-weeks, tickets), as printed; null when equal to n or not stated.
- **`cluster_level`** — Clustered on (text, one line)  
  what the standard errors are clustered on ('participant', 'team', 'branch'), as stated; null if not clustered or not stated.
- **`mean`** — Mean (number; with its own quote)  
  the arm's central value of the measure as printed, whichever statistic the paper gives (`statistic` says which); a proportion as printed (0.82 or 82, not converted).
- **`sd`** — SD (number; with its own quote)  
  the arm's standard deviation as printed; from an SE or CI only with estimated = true and the arithmetic in result_notes; for a median, null with the IQR in result_notes.
- **`effect_reported`** — Effect as reported (text, one line; with its own quote; confidence group `results`)  
  the number exactly as printed, with its sign and unit: '-40%', '+0.41 SD', '0.18 (0.05)'; null on a reference-arm row.
- **`effect_value`** — Effect value (number; with its own quote; confidence group `results`)  
  the same number as a plain number in the units of effect_type; null if the paper gives only a direction.
- **`effect_type`** — Effect type (one category; open: `other` + the paper's term allowed)  
  the form of the number in effect_value.
    - `mean_difference`
    - `percent_change`
    - `ratio`
    - `standardized_difference`
    - `regression_coefficient`
    - `difference_in_differences`
    - `elasticity`
    - `interaction`
    - `simulated`
    - `other`
- **`effect_units`** — Effect units (text, one line)  
  'minutes', 'percent of the control mean', 'SD of the pre-treatment grade', 'log points'.
- **`se`** — SE (number; with its own quote)  
  standard error as printed.
- **`ci_low`** — CI low (number; with its own quote)  
  lower 95% bound as printed.
- **`ci_high`** — CI high (number; with its own quote)  
  upper 95% bound as printed.
- **`p_value`** — p (number; with its own quote)  
  as a number, as printed; null if only stars or an inequality.
- **`p_reported`** — p as printed (text, one line; with its own quote)  
  the significance exactly as printed when p_value cannot hold it: '<0.01', 'p = .03', '***' (with the note's star convention); null otherwise.
- **`estimated`** — Estimated (true / false)  
  true if any value in the row was read from a figure or computed rather than printed; say how in result_notes.
- **`is_main`** — Main estimate (true / false)  
  true for the paper's main specification of this measure: the estimate the results section leads with (the main table's full-sample row), not a robustness check, an alternative estimator or a secondary specification; at most one per estimand.
- **`source`** — Source (text, one line)  
  'Table 2, column 3', 'Figure 1', 'p. 5 text'.
- **`outcome`** — Outcome (text, one line; filled by the coder, left empty by the model)  
  the id (O1 …) of the outcome in the coder's outcomes list.
- **`estimate`** — Estimate (text, one line; filled in code, not by the model)  
  the id of the model estimate this row was accepted from; empty for a row added by hand.
- **`result_notes`** — Result notes (text)  
  derivations, which specification, caveats.

# Decision rules

These rules settle what the variable definitions leave open. They are read verbatim by the
model, shown to the coders, and are the only place a rule lives: a disagreement is resolved
by editing this file, never by a private convention. The order in which the record is built,
and the instruction for each stage, is the Stages section of the codebook (generated from
`taxonomy.STAGES`); these rules are the detail behind it.

## Units

A paper is extracted at four levels. The **study** is the paper (one record). A **task** is a
distinct piece of work the participants performed, done by a distinct sample: the same work
given to two samples in two studies of one paper is two tasks (`S1.T1`, `S2.T1`); two pieces of
work given to one sample are two tasks (`T1`, `T2`); one piece of work scored on three
measures is one task with three result rows per arm. An **arm** is a condition of a task:
what a group of participants was given to do the work with, and who those participants are
(its sample). A **result row** is one number the paper reports for one arm, one outcome
measure, one subgroup and one horizon.

A paper with several studies that differ only in the sample (a replication) gets one task per
study. A labour-market paper (no participants doing a task) is extracted with one entry per
population an estimate is reported for, no arms, and the result rows carry the estimates; its
fields and rules are added when that tier is extracted.

**Task types and entries that are not tasks.** The tasks table holds every entry the paper
reports a contrast for, so that its outcomes have a home, and `entry_type` says what each is.
Three kinds are work the participants did and enter the figures by task: `single_task` (one core
activity with one main kind of output, whether set by the researchers or observed in regular
work), `bundle` (a defined set of different pieces of work tested together, with a result only
for the set) and `general_work` (a whole job or period of work whose activities cannot be
separated). `pooled` (an analysis over other entries of the paper, described as "pooled over T1,
T2 …"), `survey_or_test`, `ai_use_or_adoption`, `ai_only_output`, `programme_or_market_result`
and `step_or_check_of_another_entry` keep their outcomes and stay out of those figures. The task
type is decided first; only a single task gets a label (team_notes/task_labels.md, 26 Nov 2026;
in a blind test, 30 of 211 entries were no task).

## Which papers

Every paper that reaches extraction passed the full-text screening; the extractor does not
decide inclusion again. A paper in which no task yields a result row (the AI was only the
researchers' method, every arm used AI with no comparison, the outcomes are all outside the
review's scope) is extracted with its study fields and empty tasks, the reason in
`study_notes`; the missing rows send it to a coder.

After extraction a paper goes to a coder when its record shows any of: no task with a no-AI
reference arm (`control_type` no_ai_concurrent, no_ai_prior, no_ai_after or placebo_tool); no
`performance` outcome in any task; a `research_design` of descriptive or other, or no
identification strategy; neither `sample_size` nor any `n_arm` above 200; or the screening
judge's own flag. The coder decides the criterion in question and excludes only for a clear
reason. Every other paper is included as extracted; a random sample of them is read in full
for validation. These rules were fixed before any draw (7 Nov 2026).

## Study design

- **`research_design`** is the setting and the identification design of the paper's main
  with-versus-without-AI comparison in one field (lab, online or field RCT; pre/post with one
  group; staggered rollout; natural experiment; regression discontinuity; instrumental
  variable; observational comparison; descriptive), and **`experimental_design`** says whether
  the same people (`within_person`) or different people (`across_person`) did the work with
  and without AI. Both are coded once per paper. A paper whose tasks differ in design
  takes the design of its main comparison; the other designs are noted in the tasks'
  `task_notes`, and their result rows carry their own `contrast_type` and `estimand_type`.
- **`unit_of_analysis`** is the unit the main estimates are computed on, usually the
  individual in an experiment.
- **`sample_size`** is the analysed number of human participants in the comparison that
  establishes the AI effect, the with-versus-without-AI design `research_design` describes,
  across its tasks: not a survey, descriptive dataset or pilot reported in the same paper;
  with several qualifying studies, the largest. People, never observations, tasks or firms
  (those go in `study_notes`). `n_arm` and `n` give the arm- and row-level counts.
- **`period_start_year`**, **`period_start_month`**, **`period_end_year`** and
  **`period_end_month`** are when the data begin and end, as precisely as the paper states
  it: the year always, the month (1-12) when the paper gives it; the time of the experiment
  for a lab study.
- **`data_source`**: experimental_data = outcomes measured in the study's own experiment;
  job_postings = vacancy or posting data; worker_household_survey = a survey of workers or
  households; firm_survey = a survey of firms; public_admin_data = registers and statistics
  of a public body; private_admin_data = a firm's internal records (payroll, tickets, logs);
  ai_usage_data = logs of AI use from a provider; online_cvs = résumé or profile data;
  online_platform_data = activity on a platform (GitHub, Stack Overflow); online_freelancing_data
  = freelancing marketplaces; any other source is typed as the paper's own term.
- **`preregistered`** and **`incentivized`** are read from what the paper states (a
  registration; the payment scheme); `not_stated` when it does not say. Performance
  incentives means pay, a grade or an advancement that depended on how well the task was
  done, not a flat fee for taking part; for employees, a bonus or evaluation tied to the
  measured performance. **`vendor_affiliated`** is read by the coder from the title page
  and the funding note, which the model does not see: an author employed by, or the study
  funded or run by, the firm that makes or sells the AI tool studied.
- **`focus_topic`** and **`focus_dimension`** are what the paper's findings speak to, not
  what it mentions; the quote is the passage where the paper states its question or reads
  its findings in those terms (in the methods or results, since the introduction is withheld).

## Tasks

- **One task per distinct work × distinct sample.** Variants of the material (different
  essay prompts, different tickets) are one task. Different kinds of work (writing a memo,
  then negotiating) are separate tasks even when done by the same people in one session.
- **`task_name`** is a short, unique, descriptive name from the paper's own account
  ("drafting a legal memo", "resolving customer-support chats"), never the paper's label
  ("Task 1") alone; what participants did, when the name does not say it, goes in
  `task_notes`. The task's **`outcomes`** table lists every measure the paper reports for it with a
  contrast between arms, and its `how_measured` column says who or what evaluated the output and against what
  standard.
- **`task_label`** is the category the core activity falls in, for a single task only; a
  bundle and general work carry no label but list the labels of their parts in
  **`task_label_components`** (the largest first, at most three; a bundle whose parts weigh
  about the same in the paper's order; general work only when the paper describes the
  activities), and an entry that is no task has neither. The rules (team_notes/task_labels.md):
  define the task by what the AI helped with, then label that work as if no AI were involved (an
  AI scribe writing up clinical notes makes the task writing the notes, `writing_editing`, not
  the doctor's whole job); label the activity by its main product, not the occupation, the
  setting, the tool or the outcome measured; the form of the answer does not decide (an answer
  written as an email, or chosen from multiple-choice options, is labelled by the work needed to
  reach it); main effort decides: a small step towards another activity takes the other's
  label, and several activities of about the same weight make a bundle. `other` needs the
  paper's own term and is never a bundle, general work or a non-task.
- **`soc_major_group`** is the occupation the work belongs to, not the participants'
  occupation: students drafting a legal memo give Legal (23); crowdworkers writing marketing
  copy give Arts, Design, Entertainment, Sports, and Media (27); a laboratory task with no
  occupation (abstract puzzles, word games) gives `not_applicable`.
- **The four complexity fields** (model only; not shown to coders) describe; they never
  score. Write what a person had to know, how a solver would find the route, how the parts
  of the work hang together and what feedback came during the work, and what had to be
  found or brought beyond the instructions. The model's scores are given later, blind, from
  these descriptions; a coder scores the four dimensions from the paper with the rubric and
  marks the sentences each score rests on.

## Arms

- **Every task has exactly one reference arm** (`is_baseline = true`, `arm_id = C`), the arm
  the others are compared with, unless `control_type = none` (a single arm, nothing to
  compare with); a task with several reference arms (two control groups, say) names on each
  treatment arm, in **`compared_with`**, the reference arm it is compared with, empty when
  there is one. **`control_type`** says what the reference arm is, and is set on the
  reference arm only:
  - `no_ai_concurrent`: a concurrent group or condition doing the task without the AI,
    drawn from the same pool, randomized or assigned (`research_design` says which). In a
    within-person design it is the no-AI condition of the same people.
  - `no_ai_prior`: the same people or units before access: a pre-period, an own baseline,
    the not-yet-treated state of a staggered rollout.
  - `no_ai_after`: the same people or units after the AI was taken away (a ban, an outage,
    the end of access): the time or group with the AI is the treatment arm and the one
    without it the reference arm, whatever the paper calls the treatment.
  - `placebo_tool`: the comparison condition got a non-AI aid instead: a search engine,
    documentation, templates, a checklist, non-generative software.
  - `other_ai`: a different AI system or configuration is the comparison (an older model,
    no retrieval, a different prompt or interface, a non-agentic version); every arm uses AI.
  - `expert_benchmark`: unassisted experts or incumbents whose performance is the reference
    for AI-assisted others; a different population, not an assigned condition.
  - `ai_alone`: the AI's own output with no human, recorded as an arm only when the paper's
    contrast is against it; its `n_arm` is null.
  - `external_norm`: a published norm, a historical rate or a market benchmark; no
    participants.
  - Anything else is typed as the paper's own term.
- A no-AI reference arm (`no_ai_concurrent`, `no_ai_prior`, `no_ai_after`, `placebo_tool`) has `ai_role =
  none`, `ai_model = null`, `is_agentic = null`, `ai_measure = null`. A reference arm that is
  another AI or the AI alone is coded like a treatment arm in the AI stage.
- **One treatment arm per AI condition**, `T1`, `T2`, … in the paper's order: a second tool,
  a second model, a variant with a feature or prompt changed, a higher dose, each is its own
  arm. The paper's own name goes in `arm_label`.
- **Each arm has its sample**: `sample_population` in the paper's words, its
  `sample_population_type`, `sample_expertise`, `sample_representativeness`, `countries`
  and `n_arm`. In a randomized split the sample fields are the same for every arm: code
  them on the reference arm and copy them to the others. In a comparison across populations
  (unassisted experts against assisted novices, adopters against non-adopters, two firms)
  each arm describes its own people. When the paper's tasks share their arms, the arms are
  coded once and copied to the other tasks.
- **Novices and experts.** Heterogeneity of the AI effect by experience within one condition
  is a `subgroup` of the result rows, not an arm. Novices with the AI compared with experts
  without it is a reference arm of type `expert_benchmark`.
- **Subgroups are not arms.** Juniors and seniors in the same condition are one arm; their
  separate estimates are result rows with a `subgroup`. Measurement occasions are not arms;
  they are `horizon`s.
- **`n_arm`** counts the people who did this task in this arm, as stated for the analysis
  sample; null when the paper gives only a total. In a staggered rollout the reference arm's
  `n_arm` is the never-treated people when stated, else null, and the treatment arm's the
  people ever treated; the total goes in `sample_size`.
- **AI-vs-AI designs.** When every arm uses AI, the comparison arm the paper measures
  against is the reference arm with `control_type = other_ai`; the rows are `ai_vs_ai` or
  `ai_variant` contrasts, and `meets_criteria` depends on whether another task of the paper
  has a no-AI comparison.
- **Removal designs.** When the AI is taken away (a ban, an outage, the end of a trial or of
  access), the time or group with the AI is the treatment arm and the one without it the
  reference arm (`control_type = no_ai_after`), whatever the paper calls the treatment. An
  effect the paper reports as the effect of removal enters with its sign reversed, and
  `result_notes` says so.
- **Reversed designs.** When the AI does the task in place of the worker and nobody prompts
  or supervises it while the work is delivered (a chatbot counselling patients before a
  scan, an AI answering support tickets on its own), the treatment arm is `ai_role =
  ai_only`, the reference arm is the worker doing the same task without the tool, and
  `task_notes` names the worker the AI replaces. The outcomes are then usually measured on the people
  the work is for: the arms' sample fields describe them (`sample_population_type =
  recipients`, `n_arm` their number), the task's `soc_major_group` is still the
  occupation the work belongs to, and every result row says on whom it is measured
  (`measured_on`, below). The worker's own time or throughput in such a design is measured
  on the worker.

## AI as treatment

- **`ai_model`** is the exact system with its version and access route, as the paper
  states it; **`ai_role`** how it took part in the work; **`is_agentic`** whether it acted
  on its own across files and software; **`ai_measure`** how AI enters the study for this
  arm: `experimental_access` when the study gives or withholds the tool, `exposure`,
  `adoption` and `observed_usage` for designs that measure AI in the field. All four are
  coded per treatment arm; a no-AI reference arm takes `none` for the role and null for the
  rest.

## Result rows

- **One row per arm × measure × subgroup × horizon**, for every arm including the reference
  arm. A reference-arm row carries `n`, `mean`, `sd` and null effect fields. In a pre/post,
  rollout or difference-in-differences design the level the paper reports (a "DV mean", the
  pre-treatment or control-period mean) is the reference-arm row's `mean`; the treatment
  row carries the estimated effect and its own `mean` only when the paper prints a
  treated-arm level. A treatment row carries the arm's `n`, `mean`, `sd` when printed and
  the effect against `vs_arm` with its uncertainty. A sentence reporting two measures gives
  two rows; a table column per measure gives one row per arm; a figure gives a row only for
  a number the text or the figure states.
- **A performance outcome's finding type follows from its measure kind.** Code what the
  measure counts (`measure_kind`): a duration per task or work item, an output count per
  period, a throughput rate or a completion share are time taken (`productivity_time`); a
  rating on a scale, a pass, acceptance or resolution rate, or an error and revision count
  are quality (`productivity_quality`); a statistic of the spread across people (a slope by
  baseline, a variance, a correlation of grades across tasks) is dispersion
  (`performance_dispersion`). Time on an activity that is not a defined piece of work
  (hours in email, in meetings) is a work pattern, not time taken. Outcomes of the other
  classes take no measure kind.
- **Every outcome the paper measures while the treatment arm has the AI in use, with a
  with-versus-without-AI contrast, is a row**, whatever its kind: the work's performance,
  what people did (use of the tool, reliance on its suggestions, take-up of the assigned
  condition, time allocation), what they reported (satisfaction, perceived agency, trust,
  self-assessed performance) and labour-market outcomes (attrition, earnings, hours). An
  outcome measured afterwards without the AI (a post-test, a retention test, later unaided
  work) is not a row: it fails the review's treatment condition; name it in `task_notes`.
  `outcome_class` says which kind, by what was measured and not by its name: a scale
  participants filled in about their own performance is `subjective`, whatever the paper
  calls it; a grader's score, a timer, a count of correct answers or of units produced is
  `performance`. The evidence base rests on the `performance` rows against a no-AI
  reference; `behaviour` and `subjective` rows are secondary and stay in the record. The
  row's `measure` keeps the paper's name, `measure_unit` its unit or scale as printed
  ("minutes", "1-7 scale", "percent correct"); `finding_type` gives the finer kind.
- **On whom the measure is taken** (`measured_on`): the worker (time, throughput, errors,
  tool use, self-reports), the output (graded by others or against a key) or the recipient
  of the work (a patient's rating of a consultation, a customer's sentiment). A recipient's
  judgement of the work — clarity, comprehension of what was explained, satisfaction with
  the service, whether concerns were addressed — is `performance` measured on the
  recipient; the recipient's own state (anxiety, trust, mood) is `subjective`; the
  recipient's health is not a row (the review excludes it).
- **`statistic`** says what `mean` holds: a mean, a median, a proportion, a count or a
  rate, as the paper prints it. A median's interquartile range goes in `result_notes` and
  `sd` stays null; a proportion is copied as printed, never converted.
- **Not a row:** balance checks, manipulation checks, covariate coefficients, the AI's own
  score with no human using it (unless the paper's contrast is against it, see `ai_alone`),
  descriptive statistics of the sample, and intermediate statistics of an estimator (first
  stages, fixed effects).
- **`subgroup`** is `full sample` unless the row is for a subset; the split variable and the
  level go in the text ("bottom half of baseline ability"). An interaction coefficient
  comparing two subgroups' effects is a row of its own with `contrast_type = interaction`,
  and its `subgroup` names the two groups in the order the coefficient takes them: "low skill
  vs high skill" is the AI effect for the low-skill group minus the effect for the high-skill
  group. A split reported by level gets a row per level the paper reports, every level (the
  bottom and the top quintile, novices and experts), never one side alone; the analysis turns
  these into one sign convention (positive = the less skilled gain more) from the order given
  here, so the order is never changed in the record.
- **`horizon`** is the time of measurement relative to access ("same session", "8 weeks
  after rollout"); null for a single cross-section.
- **`contrast_type`** follows what the row is compared with: against a no-AI reference arm
  `ai_vs_no_ai` (or `pre_vs_post` for the same units before and after); against another AI
  arm `ai_vs_ai`, `ai_variant` or `dose`; against an expert benchmark or an external norm
  `vs_benchmark`; against the AI alone `human_ai_vs_ai`; `interaction` and `association`
  are the row's own kind whatever the reference arm.
- **`estimand_type`** says which effect a treatment row estimates: `itt` by assigned
  condition whether or not the tool was used (the default in a randomized design when the
  paper does not say otherwise); `tot` for the effect on those who used it, instrumented by
  assignment (LATE, TOT); `per_protocol` for users or compliers only by actual use;
  `not_applicable` when nothing was assigned (an observational association, a descriptive
  comparison).
- **Different contrasts are different rows:** intent-to-treat and treatment-on-the-treated,
  a second specification with controls, a different estimator. They share `measure`,
  `subgroup` and `horizon`, and `is_main` picks one of them.
- **`is_main`** is true for the paper's main specification of a measure: the row the
  results section leads with, usually the main table's full-sample estimate. Robustness
  checks, alternative estimators and secondary specifications are rows with `is_main`
  false. At most one main row per (task, arm, vs_arm, measure, subgroup, horizon). The
  abstract plays no part: the record is built from the methods, results and appendix only.
- **Numbers are copied as printed.** Nothing is rescaled, rounded or converted. A
  percentage stays a percentage; log points stay log points. An SD may be derived from a
  standard error or a confidence interval, and a mean difference from two means, only with
  `estimated = true` and the arithmetic in `result_notes`. A value read from a figure has
  `estimated = true`.
- **`n` counts people** (or firms, teams: the unit of analysis), never observations, tasks
  or rounds. **`n_obs`** is the number of observations behind the estimate when it differs
  from `n` (tasks × participants, person-weeks, tickets), as the table prints it; null when
  equal to `n` or not stated. **`cluster_level`** is what the standard errors are
  clustered on, as stated; null if not clustered or not said.
- **`p_value`** is the number as printed; when the paper prints only an inequality or stars,
  `p_value` is null and **`p_reported`** holds what is printed ("<0.01", "***") with the
  star convention in `result_notes` when the table states it.
- **`direction`** says which side of the measure is better: `up` for quality, output,
  accuracy; `down` for time, errors, cost; `neutral` for a quantity without a better side.
- **`source`** names the table and column, the figure, or the page of the text the row
  comes from.

## Open categories

Every category field marked open may take `other` with the paper's own term in `proposed`
and a few words on what it means. Use it when no category fits, not when one fits
imperfectly. The terms are collected after each batch and unified against the taxonomy;
nothing is lost by proposing one.

## Quoting

Every value that has a quote is backed by a verbatim passage: copy the text exactly as it
appears, one contiguous span of 10 to 60 words from a single page, with that page's number
(the pages are marked `=== PAGE n ===` in the text given). Do not paraphrase, correct,
translate or join passages with ellipses. A table cell is quoted as the row of the table it
sits in, as the text layer prints it. The number in a numeric field must appear in its quote.
A result row has two quotes: one for its arm statistics (`n`, `mean`, `sd`) and one for its
effect (`effect_reported`, `effect_value`, `se`, `ci_low`, `ci_high`, `p_value`, `p_reported`,
`n_obs`); when a value has no printed source, the field is null, never guessed.

## Confidence

Each confidence group is rated high, medium or low with a short note: high when the paper
states the value plainly and the quote shows it; medium when it is inferred from several
passages or the paper is ambiguous; low when the value is a guess, the paper does not
report it, or the quote only partly supports it. A low rating sends the paper to a human.

## How to answer

Return one JSON object with `study` and `tasks`, following the schema you are given.

- A field with its own quote is an object `{"value": ..., "quote": "...", "page": n}`; a
  field marked open adds `"proposed"`: the paper's own term and a few words on what it means
  when `value` is `other`, null otherwise. Every other field is a plain value (or null).
- Build the record in the order of the codebook's Stages section. `tasks` holds one object
  per task, each with its `arms` (one per condition, the reference arm first) and its
  `results` (one row per arm × measure × subgroup × horizon, reference-arm rows included). In a result row, `n`, `mean` and `sd` share one quote (`stats_quote`,
  `stats_page`: the table row or sentence they are printed in); `effect_reported`,
  `effect_value`, `se`, `ci_low`, `ci_high` and `p_value` share another (`effect_quote`,
  `effect_page`). A quote group with no value is null.
- `confidence` rates each group (`design` on the study; `task`, `complexity` on a
  task; `arm` on an arm; `results` on a row) as high, medium or low with a short note, as
  the codebook's Confidence section says.
- A category field takes one of the codes listed for it in the codebook, exactly as written
  (`professionals_in_domain`, `11`, `ai_vs_no_ai`), or `other` where the field is open.
- Use the paper's own numbers and words. Do not compute, convert or round. When the paper
  reports more rows than fit, keep every main estimate and every baseline row first, then
  the other specifications in the paper's order.

<!-- extractor:end -->

<!-- summary:begin -->
# Summary of one paper

You are given the full text of a paper included in a systematic review of the effects of
generative AI on work, and the record extracted from it (its tasks, arms and result rows).
Write two things.

1. `summary`: four to eight sentences, in plain language, stating what the study did and its
   main findings with their numbers as the paper prints them (the size of the effect, its
   sign, the measure, the sample). Nothing that is not in the paper; no evaluation.
2. `evidence_statements`: one row per finding in the summary, the finding in one sentence
   with the number as printed, each backed by a verbatim quote from the paper — one contiguous
   span of 10 to 60 words from a single page, copied exactly, with its page number (pages are
   marked `=== PAGE n ===`) — and `result_ref`, the result row of the record it rests on,
   written as `task_id/arm/measure` exactly as in the record, or null when no row of the
   record carries this finding (which is itself useful to know).

Quote the results sections and tables where you can, not only the abstract. Give every
finding of the summary a statement; give no statement without a quote.

<!-- summary:end -->

<!-- complexity:begin -->
# Task complexity scoring

You score one task on four binary dimensions from four descriptions written by an extractor
who read the paper. You see only these descriptions: not the paper, not its title, not the
extractor's or anyone's score. Apply the rubric below literally and give, per dimension, the
score and one sentence of reason that points to what in the description decides it.

# Task complexity rubric


Each task is scored on four binary (Yes/No) dimensions from the four descriptive fields of its extraction (`knowledge_education`, `goal_path_specification`, `interdependence`, `resources_context`), never from the paper's own framing of the task and never from its grading structure. A task is **Complex** when it scores Yes on at least three of the four dimensions; otherwise it is **Simple**. The model's scorer sees the four descriptions and nothing else of the paper; a coder scores from the paper itself and marks the sentences each score rests on.

### Dimension 1: Knowledge and Education

Yes — the task requires second-year undergraduate knowledge or above. That is at least some degree of specialization within knowledge domain.

No — high-school or first-year undergraduate knowledge suffices, including basic undergraduate concepts.

Scoring notes: Score from the Knowledge & education field of the extraction. If scaffolding substantially lowered the bar (worked examples, cheat-sheets, procedure-recall tools), score based on what participants actually had to bring after the scaffolding.
Programming note: it is the depth of programming knowledge that matters, not the language name. Intro courses teach Python, Java, or C — but professional uses often require more than basics to use these languages effectively. Do not score a language as first-year simply because it appears in introductory curricula.

Scored from the `knowledge_education` field.

### Dimension 2: Goal Definition and Path Specification

Yes — the path to completion is hard to infer: it is not obvious how to proceed from the stated objective, OR there are many valid approaches / no single right answer, so it is easy to get lost or commit to a wrong route. Importantly, in getting lost there should be a mistake that makes the task fail. This includes tasks whose end-state and metric are perfectly clear but whose route is undiscovered and tasks where it is hard to identify what the objective even is. For example "improve firm profit," "get rich," "win the game", are all tasks whose route is hard to discover and the wrong path would cause a failure (e.g. company default or losing the game).

No — how to proceed is easy to infer, even if the instruction does not spell it out: a determinate done-state with an obvious or readily-found route and little risk of getting lost (a defined deliverable against a key or rubric, a specific problem with a specified target).

Scoring notes: Score from the Goal & path specification field. Subjective or holistic grading is evidence of openness but not sufficient on its own — a concrete problem with an easy-to-infer route, rated holistically (e.g. "resolve this customer's issue," scored by CSAT), is still No. A clean outcome metric does not make a task closed if the route to it is hard to infer.

Scored from the `goal_path_specification` field.

### Dimension 3: Task Interdependence

Yes — the task combines genuinely *different* kinds of subtask, AND an error in an early or upstream component is *hard to catch as the work proceeds* and *likely to propagate or be costly to fix* — often forcing a partial restart rather than a local patch. The heart of the dimension is that mistakes are hard to detect mid-task and expensive to unwind, not that recovery is strictly impossible.

No — the work is either (a) a stream of independent or repeated homogeneous units (one chat after another, paragraph after paragraph), where an error stays local; or (b) coupled but where errors are *easy to catch and cheap to fix as you go* — a counterpart redirects you, you rerun a test, you see intermediate output and revise before completion.

Scoring notes: Score from the Interdependence field. Three rules:
- Trivial decomposition is not interdependence. "You must do A before B" holds almost everywhere and is not the target. Score Yes only when the parts are of different nature and an early error is genuinely hard to spot and costly to undo.
- Easy, timely correction defeats coupling. Fast, reliable feedback (a counterpart who corrects you, a rerunnable test, visible intermediate results) → No. Slow, noisy, or confounded feedback (a market signal weeks later) does not count.
- Programming tasks: distinguish compile-time from deployment feedback. Compilers/tests catch syntax and unit-level errors quickly, but multi-day/multi-week projects surface the relevant feedback at integration or deployment — slow and noisy. A 1-hour task with a rerunnable test suite → No; an ongoing project where errors surface at launch or in downstream systems → Yes.
- Do not score from the grading structure. A conjunctive grade ("pass all 12") or a single holistic score is a measurement property, not task structure; ignore it.

Scored from the `interdependence` field.

### Dimension 4: Resources and Context

Yes — the task requires substantial resources beyond what is handed to the participant: extensive materials to search or synthesise across a large context (e.g. a corpus of documents, multiple studies to browse, a large codebase, browsing the internet for at least an hour), specialist data sources or tools, or substantial context-specific knowledge — whether firm-specific (e.g. tacit knowledge), study-specific, procedural, or otherwise — that the participant must bring or that would need to be supplied to a model.

No — the task is self-contained: a few materials sitting directly in front of the participant suffice, and it draws only on general knowledge or basic everyday tacit knowledge.

Scoring notes: Score from the Resources & context field. Do not count the AI tool being studied as a resource — it is the treatment.

Scored from the `resources_context` field.

<!-- complexity:end -->
