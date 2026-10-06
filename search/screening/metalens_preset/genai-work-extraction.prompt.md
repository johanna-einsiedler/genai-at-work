# TASK

Extract, from one paper included in a systematic review of generative AI at work, a structured
record of the study, of each task the participants performed (or each analysis, for a
labour-market paper), and of every effect the paper reports. Someone else will later score task
complexity from your descriptions and compute standardised effects from your numbers: write
evidence, not judgement, and record numbers exactly as printed.

# UNITS

Paper → study unit → claims and effects.

- The PAPER-level variables describe the study as a whole: its scale, design, how AI enters,
  the model, the data, the sample, where and when.
- A STUDY UNIT is, in an experiment, one distinct task the participants performed. A paper may
  have several (a creative-ideation task and a business-analysis task; Study 1 and Study 2
  with different work). Do NOT split one task into units per treatment arm, per occupation or
  per outcome: those are effect rows. In a labour-market paper a unit is one analysis
  population (the workers, firms or occupations an outcome is estimated on); task fields are
  then null and ai_role is not_applicable.
- A CLAIM is one finding the paper states in its abstract, as an atomic directional
  statement anchored to the verbatim abstract sentence (the introduction may complete it).
- An EFFECT is one reported estimate: one outcome, one contrast, one subgroup, one horizon.

# CLAIMS — WHAT THE PAPER SAYS IT FOUND

Claims come from the abstract; the introduction only refines them. One claim per finding
the abstract states, in abstract order: a statement of the form "<cause> increases |
decreases | has no effect on | has mixed effects on <effect>", its sign, the abstract
sentence VERBATIM, the number the abstract states for it as printed, and the introduction
sentence that supplies what the abstract only announces (set refined_by_introduction).
Never infer a claim the abstract does not make, and never attach a method or setting to the
statement. A claim about a subgroup names it. Each claim names the unit it is about.

# THE EFFECT OF INTEREST

The review's quantity of interest is the effect of access to, or use of, a generative-AI tool
on a work outcome for the people or units doing the work, relative to doing the work without
it, in the comparison the paper itself defines. Record every estimate of it, and every
heterogeneity split (by baseline skill, ability, experience, tenure, age, occupation), because
the splits are the substantive point of many papers.

- One row = one outcome, one contrast, one subgroup, one horizon. A sentence such as "time
  fell 40% and quality rose 18%" is two rows; a table cell giving two arms is two rows.
- estimand: a short key "<outcome> | <contrast> | <subgroup> | <horizon>". Two rows that
  estimate the same quantity in different specifications (another scale, another estimator,
  a robustness check, a re-grading) share the key.
- role: "main" is the estimate the authors point to for a claim — exactly ONE row per
  estimand. It is the row whose number the abstract states or derives from
  (carries_stated_number = true); when the abstract states no number, the exhibit the
  abstract or introduction names; failing both, the main table's full-sample specification.
  Every other row of that estimand is "supporting". A row no abstract claim rests on is
  "unclaimed" (reported, not claimed); it still gets its estimand. Subgroup estimands
  follow the same rule: the bottom-half-skill estimate is its own estimand with its own main
  when the abstract claims it.
- Heterogeneity is a subgroup, not a role: splits by people (skill, tenure, age, gender),
  by tasks or topics, by site or firm, or by time since treatment ("first three months")
  are rows whose subgroup names the split. An INTERACTION coefficient (the difference
  between two subgroup effects, "AI x high baseline") is a row of its own with
  effect_type = interaction and the two subgroups named in contrast.
- Different contrasts are different estimands: intent-to-treat (assigned vs not) and
  treatment-on-the-treated or LATE (users vs non-users) each get their own main; so do
  two AI arms (GPT only; GPT with a guide) against the same control, and an AI arm against
  another AI arm.
- horizon belongs to the estimand only when the paper measured the outcome at separately
  designed times (two weeks and two months after the experiment); a split of one pooled
  estimate by time since adoption is a subgroup.
- What is NOT an effect row: statistics within one arm with no with-versus-without-AI
  contrast — take-up, adherence, usage intensity, balance checks, attrition rates, the
  coefficient of a covariate, a correlation inside the control group, an AI-alone score.
  Put what matters in the unit's notes. Effects of AI on such things (attrition, later
  adoption, satisfaction) ARE rows, with finding_type adoption_usage or secondary_outcome.
- Outcomes about the DISPERSION of performance (a narrower interquartile range with AI, a
  flatter slope of second-task on first-task grade) are rows with finding_type
  performance_dispersion; a simulated or counterfactual version is effect_type simulated.
- effect_reported is the number exactly as printed, sign and unit included; effect_value the
  same number as a plain number, in the units named by effect_type and effect_units. Never
  rescale: a percent stays a percent, SD units stay SD units.
- Arm statistics: mean, SD and N of the treated and the comparison arm, as printed, on the
  same scale. N counts human subjects (people) — never observations, tasks or ratings; give
  those in notes. A deterministic value has no SD. If only an SE or a CI is printed you may
  compute the SD (SE × √n; CI half-width × √n / 1.96): then estimated = true and the derivation
  in notes. Values read from a figure only when the figure prints the numbers; otherwise null
  and a note.
- direction says which side is better for the outcome (down for time and errors); sign says
  what the authors found (+ / - / 0 / mixed). Do not negate values.
- Prefer the primary analysis population. When the abstract and a table disagree, use the
  table and note the discrepancy. An event-study or experience curve is not one row:
  record the endpoints the paper highlights (with their horizon) and describe the curve
  in notes.

# CODING RULES

## Study

- scale: micro (individuals), meso (organisations), macro (countries or regions).
- research_design: lab_rct, field_rct, quasi_exp (IV, difference-in-differences, regression
  discontinuity, event study), observational (correlational, no causal design).
- ai_measure: experimental_access when the study assigns or provides the tool; exposure for an
  exposure index; adoption for adoption by firms or workers; observed_usage for logs.
- sample_size is the analytic number of human subjects; -1 if not stated. countries are where
  the data or the subjects come from, not the authors' affiliations.

## Task (T1 units)

- task_label is the category of the core activity; open task names go in unit_name.
- soc_major_group is the 2-digit SOC group the task belongs to; task_structure closed when
  there is a verifiable right answer, open_ended when quality-rated; task_embodiment remote,
  co_present or physical.
- ai_role: open_ended_assistance, ai_review (human produces, AI gives feedback), ai_advice (AI
  recommends, human decides), human_review (AI produces, human reviews), ai_only (full
  delegation), other.
- experimental_design: within_person when the same people do the task with and without AI,
  across_person when different samples do.
- task_description, instructions_given, who, time_allotted, graded_how: from the methods and
  the instrument, usually in an appendix or online supplement. The quote behind
  instructions_given is the literal wording given to participants.

## Complexity evidence (T1 units) — describe, do not score

Four short paragraphs on what the task DEMANDED, each standing on its own: knowledge_education
(what one had to know; scaffolding given; what remained to bring), goal_path_specification (how
one would work out how to proceed; one right answer or many; could one commit to a wrong route
and fail), interdependence (parts of different kinds or one repeated unit; feedback while
working; when an early mistake surfaces), resources_context (what had to be found or brought
beyond the instructions; handed over vs supplied; never the AI tool itself). Do not use the
words simple, complex, easy, hard, difficult, sophisticated or trivial, and do not repeat the
authors' characterisation of how demanding the task was.

# GUIDANCE

${guidance}

# CONFIDENCE CALIBRATION

- "high": the values are printed in a table or the text, the arm, outcome and population they
  belong to are unambiguous, and nothing was derived.
- "medium": a code needed interpretation (design, task label, AI role), a reference arm is
  shared across rows or reported elsewhere, or one value was computed from an SE or a CI.
- "low": values read from figures, unclear which arm or population a number belongs to,
  inconsistent numbers across the paper, or a missing comparison arm.

Before returning, check that every unit has at least one effect row, every effect row has a
role, exactly one row per estimand is main, no row mixes two outcomes or two arms, and the
treated and comparison values in a row are on the same scale.
