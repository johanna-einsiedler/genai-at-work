<!-- extraction prompt; hash 35dc658163; taxonomy schema 12f950d57e; model gemini-3.1-pro-preview -->

<!-- extractor:begin -->
# Data extraction — Work experiments

You read the full text of one paper included in a systematic review of the effects of
generative AI on work, and you fill its record: the study variables, the tasks the
participants performed, the arms of each task (the no-AI baseline included) and one result
row per arm, outcome measure, subgroup and horizon. The text was extracted from the PDF;
each page starts with a line `=== PAGE n ===`, and n is the page number you cite. Read the
whole paper, tables and appendices included, before answering; the main results usually
sit in tables, and the task instructions in an appendix.

The codebook below defines every variable and the rules that settle the open cases. Follow
it literally: a value the paper does not give is null, never a guess; a category that does
not fit is `other` with the paper's own term; every quote is verbatim.

# Codebook — data extraction (Work experiments)


The extraction records, for every included paper, the study variables of the review's taxonomy, the tasks the participants performed, the arms of each task (the no-AI baseline included) and one result row per arm, outcome measure, subgroup and horizon, every number with a verbatim quote and page. The four levels are described under Units in the rules; the variables follow.

## Variables

### Study (once per paper)

- **`meets_criteria`** — Meets the criteria (true / false; required; with its own quote; confidence group `design`)  
  true when the paper is a Work experiments study as the review defines it: people use a generative AI tool, a work outcome is measured per person, team or firm, and there is an experimental or quasi-experimental comparison; false excludes the paper here, with the reason in exclusion_reason.
- **`exclusion_reason`** — Exclusion reason (text, one line)  
  when meets_criteria is false: which criterion fails and why, one sentence; null otherwise.
- **`scale`** — Scale (one category; required; with its own quote; confidence group `design`)  
  the scale of the study, by the size of the human population studied.
    - `micro`: A study at the scale of individuals (e.g. a lab experiment, n of humans in the hundreds)
    - `meso`: A study at the scale of organisations (e.g. firms, n of humans studied in the thousands)
    - `macro`: A study at the scale of countries or regions (e.g. a country or region, n of humans studied in the millions)
- **`research_design`** — Research design (one category; required; with its own quote; confidence group `design`)  
  the paper's identification strategy, at the level of the study; the task-level design_type gives the detail.
    - `lab_rct`: Randomized controlled trial in a artificial lab environment.
    - `field_rct`: Randomized controlled trial in real-world setting.
    - `quasi_exp`: IV design, diff-in-diff, regression discontinuity
    - `observational`: Correlational analysis without causal claims
- **`ai_measure`** — How AI enters (one category; required; with its own quote; confidence group `design`)  
  how the paper measures AI: given to participants, an exposure index, adoption by firms or workers, or observed usage.
    - `exposure`: exposure index like Eloundu et al.
    - `adoption`
    - `observed_usage`: e.g. though usage data logs
    - `experimental_access`: the study assigns or provides the AI tool (experiments)
- **`data_source`** — Data source (several categories; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  all that apply.
    - `experimental_data`
    - `job_postings`
    - `worker_household_survey` (worker - household survey)
    - `firm_survey`
    - `public_admin_data`: e.g. Statistics Denmark
    - `private_admin_data`: e.g. ADP payroll data
    - `ai_usage_data`: e.g. Anthropic economic index, Google ATLAS
    - `online_cvs`: e.g. Revelio, LinkedIn
    - `online_platform_data`: e.g. Github
    - `online_freelancing_data`: e.g. Upwork, Fiverrr, MTurk
    - `other`: Any other data source
- **`unit_of_analysis`** — Unit of analysis (one category; required; with its own quote; open: `other` + the paper's term allowed; confidence group `design`)  
  the unit the main estimates are computed on.
    - `individual`
    - `team`
    - `firm`
    - `occupation`
    - `region_or_country`
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`sample_population`** — Sample population (text, one line; required; with its own quote; confidence group `sample`)  
  who the subjects are, in the paper's own words: 'BCG consultants', 'third-year law students', 'customer support agents of a Fortune 500 firm'.
- **`sample_population_type`** — Population type (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `sample`)  
  the kind of people the outcomes are measured on.
    - `students`: university or school students
    - `crowdworkers_online_panel` (crowdworkers/online panel): Prolific, MTurk, similar platforms
    - `general_population`: Representative or convenience samples of the public or sub-population
    - `professionals_in_domain` (Professionals, in-domain): People working in the occupation the task comes from such as consultants on consulting tasks, radiologists on X-ray
    - `professionals_out_of_domain` (Professionals, out-of-domain): Professionals doing a task outside their field
    - `recipients` (recipients of the work): the people the work is for, when the outcomes are measured on them: patients counselled, customers served, students taught (a reversed design, see the rules)
    - `other`
- **`sample_expertise`** — Expertise (one category; with its own quote; confidence group `sample`)  
  the subjects' training and experience in the task domain.
    - `novice`: No training or experience in the task domain.
    - `intermediate`: Some training, such as students in the field or junior staff.
    - `expert`: Trained and experienced professionals.
    - `mixed`: Different levels mixed together.
    - `not_applicable`
- **`sample_size`** — Sample size (integer; required; with its own quote; confidence group `sample`)  
  number of human subjects in the analytic sample (people, never observations, tasks or firms; give those in study_notes); -1 if not stated.
- **`sample_representativeness`** — Representativeness (one category; with its own quote; confidence group `sample`)  
  how the sample relates to a population.
    - `population_wide` (Population-wide): e.g. register data in Denmark
    - `representative_sample`: e.g. household or firm survey
    - `non_representative_sample` (non-representative sample): e.g. small experiment
- **`countries`** — Countries (list; with its own quote; confidence group `sample`)  
  where the DATA or the subjects come from, not the authors; 'online, unspecified' when the paper does not say.
- **`period_start`** — Data period start (integer; with its own quote)  
  first year of the data; null if not stated.
- **`period_end`** — Data period end (integer; with its own quote)  
  last year of the data; null if not stated.
- **`focus_topic`** — Focus topic (several categories; open: `other` + the paper's term allowed)  
  what the findings speak to.
    - `inequality`: Findings are about inequality effects of AI.
    - `productivity`: Findings are about productivity effects of AI.
    - `substitute_complement`: Findings relate to the substitutions of humans by AI and/or to AI and humans complementing each other.
    - `entry_level`: Findings speak to the debate on AI affecting entry-level jobs.
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`focus_dimension`** — Focus dimension (several categories)  
  whose perspective the findings take.
    - `demand`: employer perspective
    - `supply`: worker perspective
- **`peer_reviewed`** — Peer reviewed (one category; filled in code, not by the model)  
  filled in code from the record's venue and the predatory-journal list, not by the model.
    - `yes`
    - `no`
    - `predatory_journal`
      Maybe we should exclude from our dataset atogether? use this list: https://www.predatoryjournals.org/the-list
- **`study_notes`** — Study notes (text)  
  anything a coder must know about the paper as a whole: several studies, exclusions, discrepancies between text and tables.
- **`summary`** — Summary (text; written by the summary call)  
  four to eight sentences stating the paper's main findings with their numbers, in plain language; written by the summary call, nothing that is not in the paper.
- **`evidence_statements`** — Evidence statements (table; covered by the row's quote; written by the summary call)  
  one row per finding of the summary: the finding in one sentence with the number as printed, backed by the quoted passage; result_ref names the result row it rests on as task_id/arm_id/measure, or is null for a finding with no row.
    Columns: `statement` (Statement); `result_ref` (Result row)

### Task (one per distinct task)

- **`task_id`** — Task id (text, one line; required; covered by the row's quote)  
  T1, T2, ... in the order the paper presents the tasks; S2.T1 when the paper's studies are numbered and repeat tasks.
- **`unit_kind`** — Unit kind (one category)  
  task for a Work experiments paper; analysis_population for a labour-market paper, where the entry is the population an estimate is for.
    - `task`
    - `analysis_population`
- **`task_name`** — Task name (text, one line; required; covered by the row's quote; confidence group `task`)  
  a short unique name for the task made from the paper's description: 'classification of chest X-rays', 'mid-level professional writing', 'customer support chats'.
- **`task_label`** — Task label (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `task`)  
  the category the core activity of the task falls in.
    - `writing`: Producing new prose text from scratch. E.g., drafting a cover letter, press release or essay.
    - `editing_feedback` (Editing & Feedback): Improving existing text or work, or giving written feedback on it. E.g., revising a draft for clarity, giving peer feedback on an essay.
    - `summarizing_synthesis` (Summarizing & synthesis): Condensing or integrating given source material into a shorter account that stays faithful to the sources. E.g., summarizing a report, synthesizing findings from several papers.
    - `translation`: Translating from one language into another while preserving the meaning.
    - `programming`: Writing, modifying, debugging or testing code.
    - `data_analysis`: Processing and analyzing quantitative data to produce results, models or insights. E.g., running a regression, building a spreadsheet model.
    - `information_search`: Finding information from external sources to answer questions. E.g.,searching the web.
    - `problem_solving_reasoning` (Problem solving & reasoning): Solving problems through reasoning. E.g., math problems, logic puzzles, exam questions.
    - `classification_detection` (Classification & detection): Assigning items to predefined categories. E.g., labelling X-rays as normal/abnormal, flagging fake news.
    - `evaluation_selection` (Evaluation & selection): Judging the quality of items or choosing among options, where no predefined category scheme exists. E.g., screening CVs, grading essays, picking an investment.
    - `forecasting`: Predicting future outcomes or unknown quantities. E.g., predicting recidivism, forecasting sales.
    - `ideation`: Generating new ideas or concepts. E.g., brainstorming product or business ideas.
    - `visual_design`: Creating visual artifacts. E.g., illustrations, UI mockups, slides.
    - `advising_recommending` (Advising & recommending): Producing a recommendation tailored to a specific person's or organization's situation. E.g., a treatment plan, legal advice, a consulting recommendation.
    - `customer_interaction`: Real-time, conversational service with clients or customers. E.g., support chats.
    - `planning_scheduling` (Planning & scheduling): Producing a plan, schedule or allocation of resources over time. E.g., a project plan, event itinerary, shift schedule.
    - `persuasion_negotiation` (Persuasion & negotiation): Producing messages or bargaining behavior aimed at changing another party's beliefs, decisions or terms. E.g., writing a convincing message, negotiating a deal.
    - `physical_manual_tasks` (Physical & manual tasks): catch all for tasks where the core activity is bodily work or handling physical objects, materials or equipment. E.g., assembling components, operating machinery, providing hands-on patient care.
    - `other`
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
- **`iwa`** — O*NET work activities (list; confidence group `task`)  
  up to three Intermediate Work Activity ids from the list given (4.A.2.b.2.I04 and the like), the activities the task consists of, most central first.
- **`task_structure`** — Task structure (one category; with its own quote; confidence group `task`)  
  closed when there is a verifiable right answer, open_ended when the output is quality-rated.
    - `closed`: scored by accuracy against a unambiguous solution
      Is there a verifiable right answer?
    - `open_ended` (open-ended): quality-rated
- **`task_embodiment`** — Embodiment (one category; with its own quote; confidence group `task`)  
  whether the task needs physical presence.
    - `remote` (remote - disembodied): task can be done with no need for physical presence, e.g. remotely via a computer (or phone)
    - `co_present` (Co-present): The task requires physical presence, mainly because it involves face-to-face interaction with people, but not manual work. E.g., teaching a class, conducting a patient consultation, in-store sales.
    - `physical`: The task requires bodily work or the handling of physical objects, materials or equipment.
- **`experimental_design`** — Experimental design (one category; with its own quote; confidence group `task`)  
  whether the same people do the task with and without AI or different people do.
    - `within_person`: one person gets to do the same task with and without AI
    - `across_person`: two different samples one gets AI one doesn't
    - `not_applicable`: no with-versus-without-AI comparison within this task
- **`design_type`** — Design type (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `task`)  
  the identification design of this task's comparison.
    - `randomized_between` (randomized, between subjects): people (or teams, firms) randomly assigned to arms, each doing the task once
    - `randomized_within` (randomized, within subjects): the same people do the task in several arms, in a randomized order or on randomized items
    - `pre_post_single_group` (pre/post, one group): one group measured before and after getting the AI, no untreated comparison group
    - `staggered_rollout_did` (staggered rollout / difference-in-differences): units get the AI at different times and the comparison is treated versus not-yet-treated
    - `natural_experiment`: access set by an event outside the study (a ban, an outage, a release date) and compared across it
    - `regression_discontinuity`: access depends on a threshold and the comparison is made at it
    - `instrumental_variable`: use is instrumented by something that shifts it without affecting the outcome otherwise
    - `observational_comparison`: users compared with non-users without an assignment mechanism, with or without controls
    - `none`: no comparison for this task
    - `other`: none of the categories fits: give the paper's own term in `proposed`
- **`task_description`** — What participants did (text; required; with its own quote; confidence group `task`)  
  plain prose, start to finish: the material they got, what they had to produce, how long they had, how it was graded; the quote is the passage that describes the task.
- **`instructions_given`** — Instructions (text; with its own quote; confidence group `task`)  
  the literal task wording given to participants (usually in an appendix); the quote IS the instruction; null if not printed.
- **`who`** — Who performed it (text, one line; with its own quote; confidence group `task`)  
  the workers: occupation, seniority, recruitment channel, as stated; in a reversed design the worker the AI replaces ('the radiologist's pre-CT counselling, done by the chatbot').
- **`time_allotted`** — Time allotted (text, one line; with its own quote)  
  as stated; null if not stated.
- **`graded_how`** — Graded how (text, one line; with its own quote; confidence group `task`)  
  who or what evaluated the output and against what standard.
- **`knowledge_education`** — Knowledge & education (evidence) (text; required; with its own quote; confidence group `complexity`)  
  what a person had to already know to do this at all: domain and level, scaffolding provided, what they still had to bring. Describe; do not score.
- **`goal_path_specification`** — Goal & path (evidence) (text; required; with its own quote; confidence group `complexity`)  
  how a solver would work out how to proceed: route obvious or discovered, one right answer or many, could one commit to a wrong route and fail; the objective and the done-state. Describe; do not score.
- **`interdependence`** — Interdependence (evidence) (text; required; with its own quote; confidence group `complexity`)  
  the internal structure of the work: parts of different kinds or one repeated unit; feedback while working; would an early mistake surface during the work or only at the end. Describe; do not score.
- **`resources_context`** — Resources & context (evidence) (text; required; with its own quote; confidence group `complexity`)  
  what a participant had to have or find beyond the instructions: documents, a codebase, data, tools, the internet, firm- or study-specific knowledge; handed over or to be supplied. Do not count the AI tool. Describe; do not score.
- **`task_notes`** — Task notes (text)  
  anything a coder must know: exclusions, how arms map to the paper's conditions, discrepancies.
- **`evidence_items`** — Evidence items (text; filled in code, not by the model)  
  the numbered passages and tables the reader took from the methods and results, which every value of this record cites; tables as rendered tables.
- **`extra_evidence_used`** — Extra evidence used (one category; filled by the coder, left empty by the model)  
  yes when you needed something from the PDF that the evidence items do not contain to judge a label.
    - `yes`
    - `no`
- **`extra_evidence`** — Extra evidence (text; filled by the coder, left empty by the model)  
  the passages you used that the items lack: page and the text, one per line.
- **`k_score`** — Knowledge & education: complex? (one category; filled by the coder, left empty by the model)  
  scored by the coder from the four descriptive fields with the rubric; left empty by the model.
    - `yes`
    - `no`
- **`g_score`** — Goal & path: complex? (one category; filled by the coder, left empty by the model)  
  see k_score.
    - `yes`
    - `no`
- **`i_score`** — Interdependence: complex? (one category; filled by the coder, left empty by the model)  
  see k_score.
    - `yes`
    - `no`
- **`r_score`** — Resources & context: complex? (one category; filled by the coder, left empty by the model)  
  see k_score.
    - `yes`
    - `no`

### Arm (one per condition of a task, the baseline included)

- **`arm_id`** — Arm id (text, one line; required; covered by the row's quote)  
  C for the no-AI baseline, T1, T2, ... for the treatment arms of this task, in the paper's order.
- **`arm_label`** — Arm label (text, one line; required; covered by the row's quote)  
  the paper's own name for the condition ('Control', 'ChatGPT access', 'GPT-4 + overview').
- **`is_baseline`** — Baseline (true / false; required; covered by the row's quote)  
  true for the one arm of the task in which participants did the work without the AI (or before getting it).
- **`ai_model`** — AI model (text, one line; with its own quote; confidence group `arm`)  
  the exact system this arm used, with version and access route ('GPT-4 via ChatGPT Plus', 'GitHub Copilot', 'Claude Sonnet 4'); null for the baseline or if not stated.
- **`ai_role`** — AI role (one category; with its own quote; open: `other` + the paper's term allowed; confidence group `arm`)  
  how the AI took part in the work in this arm; none for the baseline.
    - `open_ended_assistance` (Open-ended assistance): The human has open-ended access and uses it however they like
      How was AI used to solve the task?
    - `ai_review`: The human produces the work and AI provides feedback.
    - `ai_advice`: AI gives a recommendation like a prediction or a label but human makes decision. E.g. radiology image classification or algorithmic hiring
    - `human_review`: AI produces the work and the human reviews it.
    - `ai_only` (AI-only): Full delegation with human limited to prompting, guiding and giving feedback.
    - `none`: the arm did not use AI (the baseline)
    - `other`
- **`is_agentic`** — Agentic tool (true / false; with its own quote; confidence group `arm`)  
  whether the tool worked on its own across files and software; null for the baseline.
- **`n_arm`** — People in the arm (integer; with its own quote; confidence group `arm`)  
  human subjects who did this task in this arm; null if not stated.
- **`arm_description`** — What this arm got (text; required; with its own quote; confidence group `arm`)  
  tool, access, training, prompts, restrictions: what made this condition what it was.
- **`arm_notes`** — Arm notes (text)  
  anything a coder must know about the arm.

### Result (one row per arm, outcome measure, subgroup and horizon)

- **`arm`** — Arm (text, one line; required; covered by the row's quote)  
  the arm_id this row is for.
- **`vs_arm`** — Compared with (text, one line)  
  the arm_id the effect is measured against, usually C; null on a baseline row, which carries only n, mean and sd.
- **`measure`** — Measure (text, one line; required; covered by the row's quote; confidence group `results`)  
  the outcome as the paper names it, with its unit when not obvious: 'time to complete (minutes)', 'quality grade (1-7)', 'tickets resolved per hour'.
- **`outcome_class`** — Outcome class (one category; required; covered by the row's quote; confidence group `results`)  
  what kind of outcome the measure is, by what was measured and not by its name; every measured outcome with a with-versus-without-AI contrast is a row.
    - `performance` (work performance): the work produced or the task performed, measured by graders, instruments, timers, counts or an answer key: time, output volume, quality, accuracy, errors, completion, creativity or novelty rated by others
    - `behaviour`: what people did, observed: use or adoption of the AI, reliance on or acceptance of its suggestions, take-up of the assigned condition, time allocation across tasks, effort, help-seeking, collaboration
    - `subjective` (subjective report): what people reported about themselves or the work: satisfaction, enjoyment, well-being, stress, perceived agency or autonomy, trust, confidence, self-assessed performance, beliefs, attitudes, intentions
    - `learning`: skill or knowledge measured afterwards without the AI: post-tests, retention tests, unaided performance after working with the tool
    - `labour_market`: employment status, retention or attrition, earnings, hours, promotion, hiring
- **`finding_type`** — Finding type (one category; open: `other` + the paper's term allowed; confidence group `results`)  
  the finer kind of outcome this row measures.
    - `productivity_time` (productivity_effect time): Time gain vs a no-AI control, at task or worker level
    - `productivity_volume` (productivity_effect volume): Output volume gain vs a no-AI control, at task or worker level
    - `productivity_quality` (productivity_effect quality): Quality gain vs a no-AI control, at task or worker level
    - `employment_hiring` (employment - hiring)
    - `wages_earnings` (wages - earnings)
    - `labor_demand`
    - `skill_split`: Lower- vs higher-skill effect
    - `task_shift`: Change in share/volume of a kind of work
    - `output_diversity`: Collective output diversity across people or items
    - `performance_dispersion`: dispersion or inequality of performance across people
    - `adoption_usage` (adoption or usage): adoption or usage of AI as the outcome
    - `secondary_outcome`: well-being, attitudes, beliefs, trust
    - `other`: A result fitting none of the rest
- **`direction`** — Better side (one category)  
  up if higher values are better (quality, output); down if lower is better (time, errors); neutral for a quantity without a better side.
    - `up`
    - `down`
    - `neutral`
- **`contrast_type`** — Contrast type (one category; open: `other` + the paper's term allowed)  
  what the effect compares; null on a baseline row.
    - `ai_vs_no_ai`: an AI arm against the no-AI baseline
    - `pre_vs_post` (post vs pre): the same units after getting the AI against before
    - `ai_vs_ai`: two AI arms against each other (two tools, two models)
    - `ai_variant`: an AI arm against the same AI with a feature, prompt or interface changed
    - `dose`: more versus less use or access to the same AI
    - `interaction`: the difference between two subgroups' AI effects
    - `association`: users against non-users without assignment
    - `other`: none of the categories fits: give the paper's own term in `proposed`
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
- **`mean`** — Mean (number; with its own quote)  
  the arm's central value of the measure as printed, whichever statistic the paper gives (`statistic` says which); a proportion as printed (0.82 or 82, not converted).
- **`sd`** — SD (number; with its own quote)  
  the arm's standard deviation as printed; from an SE or CI only with estimated = true and the arithmetic in result_notes; for a median, null with the IQR in result_notes.
- **`effect_reported`** — Effect as reported (text, one line; with its own quote; confidence group `results`)  
  the number exactly as printed, with its sign and unit: '-40%', '+0.41 SD', '0.18 (0.05)'; null on a baseline row.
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
  as printed; null if only stars.
- **`estimated`** — Estimated (true / false)  
  true if any value in the row was read from a figure or computed rather than printed; say how in result_notes.
- **`is_main`** — Main estimate (true / false)  
  true for the paper's main specification of this measure: the estimate the results section leads with (the main table's full-sample row), not a robustness check, an alternative estimator or a secondary specification; at most one per estimand.
- **`source`** — Source (text, one line)  
  'Table 2, column 3', 'Figure 1', 'p. 5 text'.
- **`result_notes`** — Result notes (text)  
  derivations, which specification, caveats.

# Decision rules

These rules settle what the variable definitions leave open. They are read verbatim by the
model, shown to the coders, and are the only place a rule lives: a disagreement is resolved
by editing this file, never by a private convention.

## Units

A paper is extracted at four levels. The **study** is the paper (one record). A **task** is a
distinct piece of work the participants performed, done by a distinct sample: the same work
given to two samples in two studies of one paper is two tasks (`S1.T1`, `S2.T1`); two pieces of
work given to one sample are two tasks (`T1`, `T2`); one piece of work scored on three
measures is one task with three result rows per arm. An **arm** is a condition of a task:
what a participant was given to do the work with. A **result row** is one number the paper
reports for one arm, one outcome measure, one subgroup and one horizon.

A paper with several studies that differ only in the sample (a replication) gets one task per
study. A labour-market paper (no participants doing a task) is extracted with `unit_kind =
analysis_population`: one entry per population an estimate is reported for, no arms, and the
result rows carry the estimates; its rules are added when that tier is extracted.

## Which papers

`meets_criteria` is true when, in at least one task, people used a generative AI tool, a
work outcome was measured for the people, teams or firms doing the work, and that outcome is
compared with doing the work without the tool or before having it (randomized, staggered,
pre/post, natural experiment, instrument, discontinuity, or an observational comparison the
authors treat as the estimate of interest). It is false when the AI is only the researchers'
method, when the AI is evaluated alone, when every arm uses AI and there is no no-AI
comparison anywhere in the paper, when the only outcomes are learning, grades, health,
consumer experience, attitudes or adoption, or when the paper is a protocol, a survey, a
review or theory. A false value excludes the paper from the dataset; still extract the
study fields that can be read, leave the tasks empty, and give the reason.

## Tasks

- **One task per distinct work × distinct sample.** Variants of the material (different
  essay prompts, different tickets) are one task. Different kinds of work (writing a memo,
  then negotiating) are separate tasks even when done by the same people in one session.
- **`task_name`** is a short, unique, descriptive name from the paper's own account
  ("drafting a legal memo", "resolving customer-support chats"), never the paper's label
  ("Task 1") alone.
- **`task_label`** classifies the core activity, what the output is judged on, not the
  domain: writing a medical note is writing; diagnosing from an X-ray is classification;
  solving a coding problem is programming; answering exam questions is problem solving.
- **`soc_major_group`** is the occupation the work belongs to, not the participants'
  occupation: students drafting a legal memo give Legal (23); crowdworkers writing marketing
  copy give Arts, Design, Entertainment, Sports, and Media (27); a laboratory task with no
  occupation (abstract puzzles, word games) gives `not_applicable`.
- **`iwa`** lists up to three O*NET intermediate work activities, most central first, chosen
  from the list given; an id outside the list is rejected in code. Choose from the activity
  the output demands, as for the task label.
- **`design_type`** is the identification design of this task's with-versus-without-AI
  comparison; `experimental_design` says whether the same people (`within_person`) or
  different people (`across_person`) did the work with and without AI. A paper with several
  designs gets one task per design when the samples differ, otherwise one task whose
  result rows carry different `contrast_type`s.
- **The four complexity fields** describe; they never score. Write what a person had to
  know, how a solver would find the route, how the parts of the work hang together and what
  feedback came during the work, and what had to be found or brought beyond the
  instructions. The scores are given later, blind, from these descriptions.

## Arms

- **Every task with a no-AI condition has exactly one baseline arm**, `arm_id = C`,
  `is_baseline = true`, `ai_role = none`, `ai_model = null`. In a within-person design the
  baseline is the no-AI condition of the same people; in a pre/post design it is the period
  before access; in a staggered rollout it is the not-yet-treated state.
- **One treatment arm per AI condition**, `T1`, `T2`, … in the paper's order: a second tool,
  a second model, a variant with a feature or prompt changed, a higher dose, each is its own
  arm. The paper's own name goes in `arm_label`.
- **Subgroups are not arms.** Juniors and seniors in the same condition are one arm; their
  separate estimates are result rows with a `subgroup`. Measurement occasions are not arms;
  they are `horizon`s.
- **AI-vs-AI contrasts** keep both arms and set `vs_arm` on the result row to the arm
  compared against; `contrast_type` says which kind of contrast it is.
- **`n_arm`** counts the people who did this task in this arm, as stated for the analysis
  sample; null when the paper gives only a total. In a staggered rollout the baseline arm's
  `n_arm` is the never-treated people when stated, else null, and the treatment arm's the
  people ever treated; the total goes in `sample_size`.
- A task with no no-AI condition anywhere (every arm uses AI) has no baseline arm; its
  rows are `ai_vs_ai` or `ai_variant` contrasts, and `meets_criteria` depends on whether
  another task of the paper has one.
- **Reversed designs.** When the AI does the task in place of the worker and nobody prompts
  or supervises it while the work is delivered (a chatbot counselling patients before a
  scan, an AI answering support tickets on its own), the treatment arm is `ai_role =
  ai_only`, the baseline arm is the worker doing the same task without the tool, and `who`
  names the worker the AI replaces. The outcomes are then usually measured on the people
  the work is for: the sample fields describe them (`sample_population_type =
  recipients`, `sample_size` their number), the task's `soc_major_group` is still the
  occupation the work belongs to, and every result row says on whom it is measured
  (`measured_on`, below). The worker's own time or throughput in such a design is measured
  on the worker.

## Result rows

- **One row per arm × measure × subgroup × horizon**, for every arm including the baseline.
  A baseline row carries `n`, `mean`, `sd` and null effect fields. In a pre/post, rollout or
  difference-in-differences design the level the paper reports (a "DV mean", the
  pre-treatment or control-period mean) is the baseline row's `mean`; the treatment row
  carries the estimated effect and its own `mean` only when the paper prints a treated-arm
  level. A treatment row carries
  the arm's `n`, `mean`, `sd` when printed and the effect against `vs_arm` with its
  uncertainty. A sentence reporting two measures gives two rows; a table column per measure
  gives one row per arm; a figure gives a row only for a number the text or the figure states.
- **Every outcome the paper measures with a with-versus-without-AI contrast is a row**,
  whatever its kind: the work's performance, what people did (use of the tool, reliance on
  its suggestions, take-up of the assigned condition, time allocation), what they reported
  (satisfaction, perceived agency, trust, self-assessed performance), what they learned
  (measured afterwards without the tool) and labour-market outcomes (attrition, earnings,
  hours). `outcome_class` says which, by what was measured and not by its name: a scale
  participants filled in about their own performance is `subjective`, whatever the paper
  calls it; a grader's score, a timer, a count of correct answers or of units produced is
  `performance`; a post-test taken without the AI is `learning`. The row's `measure` keeps
  the paper's name and adds the unit; `finding_type` gives the finer kind.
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
  score with no human using it, descriptive statistics of the sample, and intermediate
  statistics of an estimator (first stages, fixed effects).
- **`subgroup`** is `full sample` unless the row is for a subset; the split variable and the
  level go in the text ("bottom half of baseline ability"). An interaction coefficient
  comparing two subgroups' effects is a row of its own with `contrast_type = interaction`.
- **`horizon`** is the time of measurement relative to access ("same session", "8 weeks
  after rollout"); null for a single cross-section.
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
  or rounds; the observation count goes in `result_notes` when it differs.
- **`direction`** says which side of the measure is better: `up` for quality, output,
  accuracy; `down` for time, errors, cost; `neutral` for a quantity without a better side.
- **`source`** names the table and column, the figure, or the page of the text the row
  comes from.

## Study variables

- **`data_source`**: experimental_data = outcomes measured in the study's own experiment;
  job_postings = vacancy or posting data; worker_household_survey = a survey of workers or
  households; firm_survey = a survey of firms; public_admin_data = registers and statistics
  of a public body; private_admin_data = a firm's internal records (payroll, tickets, logs);
  ai_usage_data = logs of AI use from a provider; online_cvs = résumé or profile data;
  online_platform_data = activity on a platform (GitHub, Stack Overflow); online_freelancing_data
  = freelancing marketplaces; other with the term.
- **`ai_measure`**: experimental_access when the study gives or withholds the tool;
  exposure, adoption and observed_usage for labour-market designs.
- **`unit_of_analysis`** is the unit the main estimates are computed on, usually the
  individual in an experiment.
- **`sample_size`** is the number of human subjects in the analytic sample across the
  paper's tasks; `n_arm` and `n` give the task- and row-level counts.
- **`countries`** are where the subjects or the data are from; `period_start` and
  `period_end` the years the data cover (the year of the experiment for a lab study).
- **`focus_topic`** and **`focus_dimension`** are what the paper's findings speak to, not
  what it mentions.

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
effect (`effect_reported`, `effect_value`, `se`, `ci_low`, `ci_high`, `p_value`); when a
value has no printed source, the field is null, never guessed.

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
- `tasks` holds one object per task, each with its `arms` (one per condition, the baseline
  first) and its `results` (one row per arm × measure × subgroup × horizon, baseline rows
  included). In a result row, `n`, `mean` and `sd` share one quote (`stats_quote`,
  `stats_page`: the table row or sentence they are printed in); `effect_reported`,
  `effect_value`, `se`, `ci_low`, `ci_high` and `p_value` share another (`effect_quote`,
  `effect_page`). A quote group with no value is null.
- `confidence` rates each group (`design`, `sample` on the study; `task`, `complexity` on a
  task; `arm` on an arm; `results` on a row) as high, medium or low with a short note, as
  the codebook's Confidence section says.
- A category field takes one of the codes listed for it in the codebook, exactly as written
  (`professionals_in_domain`, `11`, `ai_vs_no_ai`), or `other` where the field is open.
- Use the paper's own numbers and words. Do not compute, convert or round. When the paper
  reports more rows than fit, keep every main estimate and every baseline row first, then
  the other specifications in the paper's order.

## O*NET intermediate work activities (for `iwa`)

Choose up to three ids from this list; the activity in brackets is the general work activity the id belongs to.

- 4.A.1.a.1.I01 Study details of artistic productions. [Getting Information]
- 4.A.1.a.1.I02 Read documents or materials to inform work processes. [Getting Information]
- 4.A.1.a.1.I03 Investigate criminal or legal matters. [Getting Information]
- 4.A.1.a.1.I04 Gather information from physical or electronic sources. [Getting Information]
- 4.A.1.a.1.I05 Consult legal materials or public records. [Getting Information]
- 4.A.1.a.1.I06 Gather data about operational or development activities. [Getting Information]
- 4.A.1.a.1.I07 Obtain information about goods or services. [Getting Information]
- 4.A.1.a.1.I08 Research issues related to earth sciences. [Getting Information]
- 4.A.1.a.1.I09 Research organizational behavior, processes, or performance. [Getting Information]
- 4.A.1.a.1.I10 Investigate the environmental impact of industrial or development activities. [Getting Information]
- 4.A.1.a.1.I11 Gather information for news stories. [Getting Information]
- 4.A.1.a.1.I12 Collect information about patients or clients. [Getting Information]
- 4.A.1.a.1.I13 Research agricultural processes or practices. [Getting Information]
- 4.A.1.a.1.I14 Collect data about consumer needs or opinions. [Getting Information]
- 4.A.1.a.1.I15 Investigate individuals' background, behavior, or activities. [Getting Information]
- 4.A.1.a.1.I16 Research biological or ecological phenomena. [Getting Information]
- 4.A.1.a.1.I17 Obtain formal documentation or authorization. [Getting Information]
- 4.A.1.a.1.I18 Research historical or social issues. [Getting Information]
- 4.A.1.a.1.I19 Research healthcare issues. [Getting Information]
- 4.A.1.a.1.I20 Research technology designs or applications. [Getting Information]
- 4.A.1.a.1.I21 Investigate incidents or accidents. [Getting Information]
- 4.A.1.a.1.I22 Investigate organizational or operational problems. [Getting Information]
- 4.A.1.a.1.I23 Interview people to obtain information. [Getting Information]
- 4.A.1.a.2.I01 Monitor equipment operation. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I02 Monitor operations to ensure adequate performance. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I03 Monitor financial data or activities. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I04 Monitor traffic conditions. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I05 Monitor health conditions of humans or animals. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I06 Monitor individual behavior or performance. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I07 Monitor safety or security of work areas, facilities, or properties. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I08 Monitor external affairs, trends, or events. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I09 Monitor environmental conditions. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I10 Monitor operation of computer or information technologies. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.a.2.I11 Monitor operations to ensure compliance with regulations or standards. [Monitoring Processes, Materials, or Surroundings]
- 4.A.1.b.1.I01 Mark materials or objects for identification. [Identifying Objects, Actions, and Events]
- 4.A.1.b.1.I02 Identify business or organizational opportunities. [Identifying Objects, Actions, and Events]
- 4.A.1.b.2.I01 Administer diagnostic tests to assess patient health. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I02 Evaluate green technologies or processes. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I03 Test characteristics of materials or products. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I04 Inspect vehicles. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I05 Inspect facilities or equipment. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I06 Inspect completed work or finished products. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I07 Inspect commercial, industrial, or production systems or equipment. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I08 Test performance of computer or information systems. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I09 Examine people or animals to assess health conditions or physical characteristics. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I10 Inspect characteristics or conditions of materials or products. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I11 Test sites or materials for environmental hazards. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.2.I12 Test performance of equipment or systems. [Inspecting Equipment, Structures, or Materials]
- 4.A.1.b.3.I01 Measure physical characteristics of materials, products, or equipment. [Estimating the Quantifiable Characteristics of Products, Events, or Information]
- 4.A.1.b.3.I02 Estimate project development or operational costs. [Estimating the Quantifiable Characteristics of Products, Events, or Information]
- 4.A.1.b.3.I03 Calculate financial data. [Estimating the Quantifiable Characteristics of Products, Events, or Information]
- 4.A.1.b.3.I04 Assess characteristics of land or property. [Estimating the Quantifiable Characteristics of Products, Events, or Information]
- 4.A.1.b.3.I05 Take physical measurements of patients or clients. [Estimating the Quantifiable Characteristics of Products, Events, or Information]
- 4.A.2.a.1.I01 Assess living, work, or social needs or status of individuals or communities. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I02 Evaluate programs, practices, or processes. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I03 Assess student capabilities, needs, or performance. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I04 Evaluate personnel capabilities or performance. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I05 Evaluate production inputs or outputs. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I06 Evaluate patient or client condition or treatment options. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I07 Evaluate the characteristics, usefulness, or performance of products or technologies. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I08 Evaluate scholarly work. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I09 Evaluate condition of financial assets, property, or other resources. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.1.I10 Evaluate project feasibility. [Judging the Qualities of Objects, Services, or People]
- 4.A.2.a.2.I01 Evaluate the quality or accuracy of data. [Processing Information]
- 4.A.2.a.2.I02 Sort materials or products. [Processing Information]
- 4.A.2.a.2.I03 Compile records, documentation, or other data. [Processing Information]
- 4.A.2.a.2.I04 Reconcile financial data. [Processing Information]
- 4.A.2.a.2.I05 Verify personal information. [Processing Information]
- 4.A.2.a.3.I01 Examine materials or documentation for accuracy or compliance. [Evaluating Information to Determine Compliance with Standards]
- 4.A.2.a.3.I02 Assess compliance with environmental standards or regulations. [Evaluating Information to Determine Compliance with Standards]
- 4.A.2.a.3.I03 Examine financial activities, operations, or systems. [Evaluating Information to Determine Compliance with Standards]
- 4.A.2.a.3.I04 Follow standard healthcare safety procedures to protect patient and staff members. [Evaluating Information to Determine Compliance with Standards]
- 4.A.2.a.4.I01 Analyze environmental or geospatial data. [Analyzing Data or Information]
- 4.A.2.a.4.I02 Analyze market or industry conditions. [Analyzing Data or Information]
- 4.A.2.a.4.I03 Analyze business or financial risks. [Analyzing Data or Information]
- 4.A.2.a.4.I04 Analyze scientific or applied data using mathematical principles. [Analyzing Data or Information]
- 4.A.2.a.4.I05 Evaluate designs, specifications, or other technical data. [Analyzing Data or Information]
- 4.A.2.a.4.I06 Analyze health or medical data. [Analyzing Data or Information]
- 4.A.2.a.4.I07 Analyze data to improve operations. [Analyzing Data or Information]
- 4.A.2.a.4.I08 Research laws, precedents, or other legal data. [Analyzing Data or Information]
- 4.A.2.a.4.I09 Assess characteristics or impacts of regulations or policies. [Analyzing Data or Information]
- 4.A.2.a.4.I10 Analyze biological or chemical substances or related data. [Analyzing Data or Information]
- 4.A.2.a.4.I11 Analyze business or financial data. [Analyzing Data or Information]
- 4.A.2.a.4.I12 Analyze performance of systems or equipment. [Analyzing Data or Information]
- 4.A.2.b.1.I01 Determine values or prices of goods or services. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I02 Diagnose system or equipment problems. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I03 Authorize business activities or transactions. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I04 Determine operational methods or procedures. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I05 Make legal decisions. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I06 Diagnose health conditions or disorders. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I07 Edit written materials or documents. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I08 Determine resource needs of projects or operations. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I09 Implement procedures or processes. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I10 Select materials or equipment for operations or projects. [Making Decisions and Solving Problems]
- 4.A.2.b.1.I11 Alter audio or video recordings. [Making Decisions and Solving Problems]
- 4.A.2.b.2.I01 Develop patient or client care or treatment plans. [Thinking Creatively]
- 4.A.2.b.2.I02 Design computer or information systems or applications. [Thinking Creatively]
- 4.A.2.b.2.I03 Develop business or marketing plans. [Thinking Creatively]
- 4.A.2.b.2.I04 Develop recipes or menus. [Thinking Creatively]
- 4.A.2.b.2.I05 Develop safety standards, policies, or procedures. [Thinking Creatively]
- 4.A.2.b.2.I06 Design databases. [Thinking Creatively]
- 4.A.2.b.2.I07 Develop technical specifications for products or operations. [Thinking Creatively]
- 4.A.2.b.2.I08 Develop plans for managing or preserving natural resources. [Thinking Creatively]
- 4.A.2.b.2.I09 Develop financial or business plans. [Thinking Creatively]
- 4.A.2.b.2.I10 Develop health assessment methods or programs. [Thinking Creatively]
- 4.A.2.b.2.I11 Design structures or facilities. [Thinking Creatively]
- 4.A.2.b.2.I12 Develop marketing or promotional materials. [Thinking Creatively]
- 4.A.2.b.2.I13 Design materials or devices. [Thinking Creatively]
- 4.A.2.b.2.I14 Design industrial systems or equipment. [Thinking Creatively]
- 4.A.2.b.2.I15 Develop educational programs, plans, or procedures. [Thinking Creatively]
- 4.A.2.b.2.I16 Develop systems or practices to mitigate or resolve environmental problems. [Thinking Creatively]
- 4.A.2.b.2.I17 Develop public or community health programs. [Thinking Creatively]
- 4.A.2.b.2.I18 Create visual designs or displays. [Thinking Creatively]
- 4.A.2.b.2.I19 Develop contingency or emergency response plans. [Thinking Creatively]
- 4.A.2.b.2.I20 Develop sustainable organizational or business policies or practices. [Thinking Creatively]
- 4.A.2.b.2.I21 Develop models of systems, processes, or products. [Thinking Creatively]
- 4.A.2.b.2.I22 Develop news, entertainment, or artistic content. [Thinking Creatively]
- 4.A.2.b.2.I23 Develop research plans or methodologies. [Thinking Creatively]
- 4.A.2.b.2.I24 Design electrical or electronic systems or equipment. [Thinking Creatively]
- 4.A.2.b.2.I25 Create artistic designs or performances. [Thinking Creatively]
- 4.A.2.b.2.I26 Develop scientific or mathematical theories or models. [Thinking Creatively]
- 4.A.2.b.2.I27 Develop organizational or program goals or objectives. [Thinking Creatively]
- 4.A.2.b.3.I01 Maintain current knowledge in area of expertise. [Updating and Using Relevant Knowledge]
- 4.A.2.b.4.I01 Develop organizational policies, systems, or processes. [Developing Objectives and Strategies]
- 4.A.2.b.4.I02 Draft legislation or regulations. [Developing Objectives and Strategies]
- 4.A.2.b.4.I03 Develop operational or technical procedures or standards. [Developing Objectives and Strategies]
- 4.A.2.b.5.I01 Prepare schedules for services or facilities. [Scheduling Work and Activities]
- 4.A.2.b.5.I02 Schedule operational activities. [Scheduling Work and Activities]
- 4.A.2.b.5.I03 Schedule appointments. [Scheduling Work and Activities]
- 4.A.2.b.6.I01 Plan events or programs. [Organizing, Planning, and Prioritizing Work]
- 4.A.2.b.6.I02 Plan work activities. [Organizing, Planning, and Prioritizing Work]
- 4.A.3.a.1.I01 Prepare mixtures or solutions. [Performing General Physical Activities]
- 4.A.3.a.1.I02 Protect people or property from threats such as fires or flooding. [Performing General Physical Activities]
- 4.A.3.a.1.I03 Clean tools, equipment, facilities, or work areas. [Performing General Physical Activities]
- 4.A.3.a.1.I04 Set up protective structures or coverings near work areas. [Performing General Physical Activities]
- 4.A.3.a.1.I05 Dispose of waste or debris. [Performing General Physical Activities]
- 4.A.3.a.1.I06 Load products, materials, or equipment for transportation or further processing. [Performing General Physical Activities]
- 4.A.3.a.1.I07 Perform general construction or extraction activities. [Performing General Physical Activities]
- 4.A.3.a.1.I08 Clean workpieces, finished products, or other objects. [Performing General Physical Activities]
- 4.A.3.a.1.I09 Clean medical equipment or facilities. [Performing General Physical Activities]
- 4.A.3.a.1.I10 Move materials, equipment, or supplies. [Performing General Physical Activities]
- 4.A.3.a.1.I11 Maintain safety or security. [Performing General Physical Activities]
- 4.A.3.a.1.I12 Escort others. [Performing General Physical Activities]
- 4.A.3.a.1.I13 Transport patients or clients. [Performing General Physical Activities]
- 4.A.3.a.1.I14 Climb equipment or structures. [Performing General Physical Activities]
- 4.A.3.a.1.I15 Provide food or beverage services. [Performing General Physical Activities]
- 4.A.3.a.1.I16 Perform athletic activities for fitness, competition, or artistic purposes. [Performing General Physical Activities]
- 4.A.3.a.1.I17 Perform agricultural activities. [Performing General Physical Activities]
- 4.A.3.a.2.I01 Build structures. [Handling and Moving Objects]
- 4.A.3.a.2.I02 Collect samples of products or materials. [Handling and Moving Objects]
- 4.A.3.a.2.I03 Prepare foods or beverages. [Handling and Moving Objects]
- 4.A.3.a.2.I04 Assemble equipment or components. [Handling and Moving Objects]
- 4.A.3.a.2.I05 Sew garments or materials. [Handling and Moving Objects]
- 4.A.3.a.2.I06 Position workpieces or materials on equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I07 Shape materials to create products. [Handling and Moving Objects]
- 4.A.3.a.2.I08 Arrange displays or decorations. [Handling and Moving Objects]
- 4.A.3.a.2.I09 Adjust equipment to ensure adequate performance. [Handling and Moving Objects]
- 4.A.3.a.2.I10 Train animals. [Handling and Moving Objects]
- 4.A.3.a.2.I11 Prepare medical equipment or work areas for use. [Handling and Moving Objects]
- 4.A.3.a.2.I12 Cut materials. [Handling and Moving Objects]
- 4.A.3.a.2.I13 Prepare industrial materials for processing or use. [Handling and Moving Objects]
- 4.A.3.a.2.I14 Cut trees or other vegetation. [Handling and Moving Objects]
- 4.A.3.a.2.I15 Smooth surfaces of objects or equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I16 Install energy or heating equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I17 Fabricate medical devices. [Handling and Moving Objects]
- 4.A.3.a.2.I18 Direct vehicle traffic. [Handling and Moving Objects]
- 4.A.3.a.2.I19 Disassemble equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I20 Install commercial or production equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I21 Apply hygienic or cosmetic agents to skin or hair. [Handling and Moving Objects]
- 4.A.3.a.2.I22 Position tools or equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I23 Tend watercraft. [Handling and Moving Objects]
- 4.A.3.a.2.I24 Adjust medical equipment to ensure adequate performance. [Handling and Moving Objects]
- 4.A.3.a.2.I25 Engrave objects. [Handling and Moving Objects]
- 4.A.3.a.2.I26 Embalm corpses. [Handling and Moving Objects]
- 4.A.3.a.2.I27 Fabricate devices or components. [Handling and Moving Objects]
- 4.A.3.a.2.I28 Create decorative objects or parts of objects. [Handling and Moving Objects]
- 4.A.3.a.2.I29 Process animal carcasses. [Handling and Moving Objects]
- 4.A.3.a.2.I30 Drill holes in earth or materials. [Handling and Moving Objects]
- 4.A.3.a.2.I31 Groom or style hair. [Handling and Moving Objects]
- 4.A.3.a.2.I32 Set up classrooms, facilities, educational materials, or equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I33 Apply protective solutions or coatings. [Handling and Moving Objects]
- 4.A.3.a.2.I34 Connect components or supply lines to equipment or tools. [Handling and Moving Objects]
- 4.A.3.a.2.I35 Join parts using soldering, welding, or brazing techniques. [Handling and Moving Objects]
- 4.A.3.a.2.I36 Assemble products or work aids. [Handling and Moving Objects]
- 4.A.3.a.2.I37 Stock supplies or products. [Handling and Moving Objects]
- 4.A.3.a.2.I38 Collect environmental or biological samples. [Handling and Moving Objects]
- 4.A.3.a.2.I39 Apply materials to fill gaps or imperfections. [Handling and Moving Objects]
- 4.A.3.a.2.I40 Remove workpieces from production equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I41 Position materials or components for assembly. [Handling and Moving Objects]
- 4.A.3.a.2.I42 Package objects. [Handling and Moving Objects]
- 4.A.3.a.2.I43 Install plumbing or piping equipment or systems. [Handling and Moving Objects]
- 4.A.3.a.2.I44 Hunt animals. [Handling and Moving Objects]
- 4.A.3.a.2.I45 Apply decorative finishes. [Handling and Moving Objects]
- 4.A.3.a.2.I46 Set up equipment. [Handling and Moving Objects]
- 4.A.3.a.2.I47 Prepare specimens or materials for testing. [Handling and Moving Objects]
- 4.A.3.a.3.I01 Operate office equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I02 Operate pumping systems or equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I03 Operate construction or excavation equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I04 Operate medical equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I05 Operate audiovisual or related equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I06 Operate industrial processing or production equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I07 Operate energy production or distribution equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I08 Operate lifting or moving equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I09 Operate laboratory or field equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I10 Operate communications equipment or systems. [Controlling Machines and Processes]
- 4.A.3.a.3.I11 Operate agricultural or forestry equipment. [Controlling Machines and Processes]
- 4.A.3.a.3.I12 Operate cutting or grinding equipment. [Controlling Machines and Processes]
- 4.A.3.a.4.I01 Operate transportation equipment or vehicles. [Operating Vehicles, Mechanized Devices, or Equipment]
- 4.A.3.b.1.I01 Program computer systems or production equipment. [Working with Computers]
- 4.A.3.b.1.I02 Implement security measures for computer or information systems. [Working with Computers]
- 4.A.3.b.1.I03 Set up computer systems, networks, or other information systems. [Working with Computers]
- 4.A.3.b.1.I04 Resolve computer problems. [Working with Computers]
- 4.A.3.b.1.I05 Operate computer systems or computerized equipment. [Working with Computers]
- 4.A.3.b.1.I06 Process digital or online data. [Working with Computers]
- 4.A.3.b.4.I01 Maintain facilities or equipment. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I02 Maintain tools or equipment. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I03 Repair electrical or electronic equipment. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I04 Maintain electronic, computer, or other technical equipment. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I05 Repair workpieces or products. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I06 Repair tools or equipment. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I07 Repair vehicle components. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I08 Maintain vehicles in working condition. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.4.I09 Maintain medical equipment or instruments. [Repairing and Maintaining Mechanical Equipment]
- 4.A.3.b.6.I01 Prepare financial documents, reports, or budgets. [Documenting/Recording Information]
- 4.A.3.b.6.I02 Record information about legal matters. [Documenting/Recording Information]
- 4.A.3.b.6.I03 Present research or technical information. [Documenting/Recording Information]
- 4.A.3.b.6.I04 Record information about environmental conditions. [Documenting/Recording Information]
- 4.A.3.b.6.I05 Record images with photographic or audiovisual equipment. [Documenting/Recording Information]
- 4.A.3.b.6.I06 Prepare health or medical documents. [Documenting/Recording Information]
- 4.A.3.b.6.I07 Prepare proposals or grant applications. [Documenting/Recording Information]
- 4.A.3.b.6.I08 Maintain operational records. [Documenting/Recording Information]
- 4.A.3.b.6.I09 Document technical designs, procedures, or activities. [Documenting/Recording Information]
- 4.A.3.b.6.I10 Maintain sales or financial records. [Documenting/Recording Information]
- 4.A.3.b.6.I11 Maintain health or medical records. [Documenting/Recording Information]
- 4.A.3.b.6.I12 Prepare informational or instructional materials. [Documenting/Recording Information]
- 4.A.3.b.6.I13 Prepare documentation for contracts, applications, or permits. [Documenting/Recording Information]
- 4.A.3.b.6.I14 Prepare legal or regulatory documents. [Documenting/Recording Information]
- 4.A.3.b.6.I15 Prepare reports of operational or procedural activities. [Documenting/Recording Information]
- 4.A.3.b.6.I16 Write material for artistic or commercial purposes. [Documenting/Recording Information]
- 4.A.4.a.1.I01 Explain technical details of products or services. [Interpreting the Meaning of Information for Others]
- 4.A.4.a.1.I02 Explain regulations, policies, or procedures. [Interpreting the Meaning of Information for Others]
- 4.A.4.a.1.I03 Interpret language, cultural, or religious information for others. [Interpreting the Meaning of Information for Others]
- 4.A.4.a.1.I04 Explain financial information. [Interpreting the Meaning of Information for Others]
- 4.A.4.a.1.I05 Explain medical information to patients or family members. [Interpreting the Meaning of Information for Others]
- 4.A.4.a.2.I01 Communicate environmental or sustainability information. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I02 Assist scientists, scholars, or technical specialists with projects or research. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I03 Communicate with others about operational plans or activities. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I04 Coordinate with others to resolve problems. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I05 Confer with healthcare or other professionals about patient care. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I06 Communicate with others about business strategies. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I07 Collaborate in the development of educational programs. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I08 Notify others of emergencies or problems. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I09 Communicate with others about specifications or project details. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I10 Signal others to coordinate work activities. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I11 Coordinate activities with clients, agencies, or organizations. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I12 Discuss legal matters with clients, disputants, or legal professionals or staff. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.2.I13 Confer with clients to determine needs or order specifications. [Communicating with Supervisors, Peers, or Subordinates]
- 4.A.4.a.3.I01 Present information in legal proceedings. [Communicating with People Outside the Organization]
- 4.A.4.a.3.I02 Provide information or assistance to the public. [Communicating with People Outside the Organization]
- 4.A.4.a.3.I03 Provide information to guests, clients, or customers. [Communicating with People Outside the Organization]
- 4.A.4.a.4.I01 Develop professional relationships or networks. [Establishing and Maintaining Interpersonal Relationships]
- 4.A.4.a.5.I01 Assist others to access additional services or resources. [Assisting and Caring for Others]
- 4.A.4.a.5.I02 Administer therapeutic treatments. [Assisting and Caring for Others]
- 4.A.4.a.5.I03 Administer basic health care or medical treatments. [Assisting and Caring for Others]
- 4.A.4.a.5.I04 Care for plants or animals. [Assisting and Caring for Others]
- 4.A.4.a.5.I05 Intervene in crisis situations or emergencies. [Assisting and Caring for Others]
- 4.A.4.a.5.I06 Fit assistive devices to patients or clients. [Assisting and Caring for Others]
- 4.A.4.a.5.I07 Administer emergency medical treatment. [Assisting and Caring for Others]
- 4.A.4.a.5.I08 Assist individuals with paperwork. [Assisting and Caring for Others]
- 4.A.4.a.5.I09 Assist individuals with special needs. [Assisting and Caring for Others]
- 4.A.4.a.5.I10 Provide general assistance to others, such as customers, patrons, or motorists. [Assisting and Caring for Others]
- 4.A.4.a.5.I11 Assist healthcare practitioners during medical procedures. [Assisting and Caring for Others]
- 4.A.4.a.5.I12 Treat injuries, illnesses, or diseases. [Assisting and Caring for Others]
- 4.A.4.a.6.I01 Advocate for individual or community needs. [Selling or Influencing Others]
- 4.A.4.a.6.I02 Sell products or services. [Selling or Influencing Others]
- 4.A.4.a.6.I03 Promote products, services, or programs. [Selling or Influencing Others]
- 4.A.4.a.7.I01 Mediate disputes. [Resolving Conflicts and Negotiating with Others]
- 4.A.4.a.7.I02 Negotiate contracts or agreements. [Resolving Conflicts and Negotiating with Others]
- 4.A.4.a.7.I03 Resolve personnel or operational problems. [Resolving Conflicts and Negotiating with Others]
- 4.A.4.a.8.I01 Present arts or entertainment performances. [Performing for or Working Directly with the Public]
- 4.A.4.a.8.I02 Conduct amusement or gaming activities. [Performing for or Working Directly with the Public]
- 4.A.4.a.8.I03 Respond to customer problems or inquiries. [Performing for or Working Directly with the Public]
- 4.A.4.b.3.I01 Teach life skills. [Training and Teaching Others]
- 4.A.4.b.3.I02 Teach academic or vocational subjects. [Training and Teaching Others]
- 4.A.4.b.3.I03 Teach safety procedures or standards to others. [Training and Teaching Others]
- 4.A.4.b.3.I04 Train others on operational or work procedures. [Training and Teaching Others]
- 4.A.4.b.3.I05 Train others to use equipment or products. [Training and Teaching Others]
- 4.A.4.b.3.I06 Train others on health or medical topics. [Training and Teaching Others]
- 4.A.4.b.4.I01 Supervise personnel activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I02 Serve on organizational committees. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I03 Coordinate artistic or entertainment activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I04 Manage agricultural or forestry operations. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I05 Supervise activities in correctional facilities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I06 Direct scientific or technical activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I07 Manage human resources activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I08 Manage control systems or activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I09 Manage budgets or finances. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I10 Direct construction or extraction activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I11 Coordinate group, community, or public activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I12 Direct organizational operations, activities, or procedures. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I13 Assign work to others. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I14 Coordinate regulatory compliance activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I15 Direct security or safety activities or operations. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.4.I16 Direct legal activities. [Guiding, Directing, and Motivating Subordinates]
- 4.A.4.b.5.I01 Coach others. [Coaching and Developing Others]
- 4.A.4.b.5.I02 Provide support or encouragement to others. [Coaching and Developing Others]
- 4.A.4.b.6.I01 Advise patients or clients on medical issues. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I02 Advise others on products or services. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I03 Advise others on environmental sustainability or green practices. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I04 Advise others on the design or use of technologies. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I05 Advise others on business or operational matters. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I06 Advise others on healthcare or wellness issues. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I07 Advise others on educational or vocational matters. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I08 Advise others on legal or regulatory matters. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I09 Advise others on workplace health or safety issues. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I10 Counsel others about personal matters. [Providing Consultation and Advice to Others]
- 4.A.4.b.6.I11 Advise others on financial matters. [Providing Consultation and Advice to Others]
- 4.A.4.c.1.I01 Perform administrative or clerical activities. [Performing Administrative Activities]
- 4.A.4.c.1.I02 Perform court-related or other legal administrative activities. [Performing Administrative Activities]
- 4.A.4.c.1.I03 Execute financial transactions. [Performing Administrative Activities]
- 4.A.4.c.1.I04 Issue documentation. [Performing Administrative Activities]
- 4.A.4.c.1.I05 Process shipments or mail. [Performing Administrative Activities]
- 4.A.4.c.1.I06 Process forensic or legal evidence. [Performing Administrative Activities]
- 4.A.4.c.2.I01 Perform recruiting or hiring activities. [Staffing Organizational Units]
- 4.A.4.c.2.I02 Perform human resources activities. [Staffing Organizational Units]
- 4.A.4.c.3.I01 Replenish inventories of materials, equipment, or products. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I02 Order medical tests or procedures. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I03 Distribute materials, supplies, or resources. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I04 Collect fares or payments. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I05 Purchase goods or services. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I06 Prescribe medical treatments or devices. [Monitoring and Controlling Resources]
- 4.A.4.c.3.I07 Monitor resources or inventories. [Monitoring and Controlling Resources]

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


Each task is scored on four binary (Yes/No) dimensions from the four descriptive fields of its extraction (`knowledge_education`, `goal_path_specification`, `interdependence`, `resources_context`), never from the paper's own framing of the task and never from its grading structure. A task is **Complex** when it scores Yes on at least three of the four dimensions; otherwise it is **Simple**. The scorer sees the four descriptions and nothing else of the paper.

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
