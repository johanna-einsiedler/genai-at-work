# Screening criteria — title/abstract stage

This text is the protocol for human screeners **and** the fixed block of the LLM
screener's system prompt (`prompts/<version>.md`), so both work from identical
criteria. Edit it here only; the prompt files carry it verbatim, and only their
Guidance block may change between prompt versions. Every decision records the
prompt version and its hash.

## The review

A systematic review of the effects of generative AI on work, extending del Rio-Chanona
et al. (2025), "AI and jobs". Evidence is organised in three tiers:

- **T1 — experiments on work performance.** Randomized controlled trials, laboratory or
  field experiments, and natural or quasi-experiments (difference-in-differences,
  staggered rollout, event study, regression discontinuity, instrumental variables)
  that estimate the effect of people **using** a generative AI tool on the
  **performance of work**: productivity, speed, output quality, accuracy, creativity,
  or similar outcomes measured per person, team or firm.
- **T2 — exposure measures.** Papers that construct an estimate of how exposed tasks,
  occupations or skills are to AI, from theory, task mapping, expert or LLM labeling,
  or patents.
- **T3 — labour-market measurement.** Papers estimating AI's effect on labour-market
  quantities — employment, hiring, vacancies or job postings, wages or earnings,
  separations, freelance demand, adoption rates across firms or workers — from
  administrative, payroll, platform, vacancy or survey data mapped to occupations,
  industries or fields.

The boundary between T1 and T3: T1 needs an outcome that is **work output or task
performance**; T3 covers **labour-market** outcomes, even when measured per person.
A freelancer-platform study of jobs won and earnings is T3; a study of how many tickets
support agents resolve per hour is T1.

## Criteria (judge each separately)

1. **AI as the treatment.** A generative AI tool (LLM, chatbot, coding assistant, AI agent,
   image generator, AI scribe, machine translation) is used while the measured work is
   produced, compared with the same work done without it. **Not** met when the AI is used
   only before the measurement, as a tutor, feedback tool or practice aid whose effect is
   measured afterwards on unaided performance, whoever the participants are and whatever the
   task (a lesson plan written without ChatGPT at the posttest, a teacher's next classroom
   session, a coder's later problems). **Not** met either when both arms use AI (two tools or
   models, the same tool with and without a feature, different roles of the AI, the same AI
   with and without training in its use), or when AI is only the researchers' method
   (screening studies, annotating data, simulating participants, extracting information) or
   is evaluated on its own with no humans using it — benchmarks, "LLM vs physicians"
   accuracy comparisons, model-performance papers. At least one outcome measured with the AI
   in use is enough: it is met when the activity done with the AI is itself the work task and
   that activity's output or time is measured (a doctor researching a disease with the AI,
   students writing a business email with ChatGPT, a coder solving the problem with the AI's
   hints), whatever the paper calls the setting.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not, nor do recommender, scoring or
   feedback algorithms, computer-vision assessment and other non-generative tools, whatever
   the paper calls them.
2. **A work outcome.** The output of a work task, or of a task built to emulate one, judged
   on time, quantity, quality or accuracy (productivity, throughput, errors, creativity or
   novelty of the work produced). Students or online participants meet this when the task
   emulates job output, such as law students drafting a legal memo: what matters is the task,
   not who performs it. **Not** met: grades, exam or knowledge-test scores; puzzles and
   reasoning items that stand for no job, such as cognitive reflection items, anagrams or
   trivia; how people worked rather than what they produced, such as reliance, discourse or
   metacognition. Nor is it met by a patient's health or a consumer's experience, or by
   well-being, attitudes, trust, adoption intentions or perceptions alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. A test scored as the outcome counts when it
   measures the quality of the work done with the AI, not when it tests what participants
   know or learned.
   A worker's output measured only per recipient (sales per customer, consultation time per
   patient) is a work outcome; the per-recipient reporting fails criterion 3, not this one.
   Workload and strain (daily screen time, fatigue or stress scales, cognitive load) are not
   performance.
   A task that laypeople do for themselves (patients deciding on their own care, bystanders
   giving first aid, athletes training) is not a work task. Whether people take up, adopt
   or act on the AI's output (revising a manuscript, delegating a decision) is behaviour,
   not performance, and does not meet this.
3. **Measured per person, team or firm.** The outcome is reported per unit that does the
   work — a worker (possibly over time, as worker-weeks or worker-chats), a team (including
   a repository or project whose contributors use the AI) or a firm — so that those using
   AI can be compared with those who are not. **Not** met when the outcome is reported only
   per recipient (patient, customer, encounter) or per community, occupation, industry,
   market or country.
4. **An experimental or quasi-experimental design** with a comparison: RCT, lab or field
   experiment, randomized assignment, or a natural or quasi-experiment (see T1 above).
   Surveys, qualitative studies, case studies, reviews, meta-analyses, theory,
   commentary and descriptive studies do **not** meet this.
   A single group measured before and after using the AI counts as a comparison; a
   description or evaluation with no before/after or between-group contrast does not.
   A protocol or pre-registration with no results yet does not meet this. A paper with
   several studies meets it when at least one study does.
5. **Sample size.** Report the analytic sample of human participants if the abstract
   states it (−1 if not stated). The sample-size rules are applied in code, not by you: at the
   abstract, a record whose every run reads 100 people or fewer is excluded (`E17_small_sample`,
   in force for records screened from 24 November 2026); at full text, more than 200 people in
   one study. The number is always people, never teams, firms, repositories or
   observations: for a team or firm unit, the people those units contain (the lower bound
   the text supports); for a paper with several studies, the people in the largest study that meets criteria 1–4; −1 when
   the people behind the units cannot be counted (repositories, publications).

A paper is a T1 candidate when criteria 1–4 are met or unclear. A paper that fails T1
but fits T2 or T3 is **routed**, not excluded — say which tier it fits. The tiers are
screened in one pass over the pooled records, so judge every record against all three.

## T2 criteria — exposure measures

A paper is T2 when it **constructs, validates or substantively applies a measure of how
exposed work is to AI**. All of:

1. **An exposure construct.** An index, score, probability, rubric or labeling of how far
   tasks, occupations, skills or jobs can be done, assisted or displaced by AI. Built from
   theory, task descriptions (O*NET, ISCO, SOC), expert judgement, patents, LLM labeling,
   or a mapping of model capabilities onto work.
2. **The unit is work, not a person.** Tasks, occupations, skills, jobs, industries.
3. **Measurement is the contribution.** Constructing a measure, validating one, comparing
   or reconciling existing ones, or mapping one onto wages, demographics or geography.
   A paper that merely uses somebody else's index as a control belongs in T3 if its
   outcome is a labour-market quantity, and is otherwise excluded.
4. **Quantitative.** An essay arguing which jobs are at risk, with no measure, is not T2.

Record for each: the measure's name, how it was built, its unit, the occupational
taxonomy, its coverage (countries, occupations, years), and whether it was validated.

## T3 criteria — labour-market measurement

A paper is T3 when it **estimates AI's association with a labour-market quantity**. All of:

1. **AI as the treatment or exposure**, in the broad sense: generative AI, or AI and
   machine learning more generally, including adoption of AI tools by firms or workers.
   Industrial robots or digital technology in general, without an AI measure, do not count.
   Demand for AI skills or AI talent in job postings counts: AI is the implicit exposure.
   **Not** met when AI is only the researchers' method and neither AI exposure nor
   AI-related demand is the subject, when an AI system is built or evaluated on its own
   (a matching system, an LLM scored against human assessors), or when the record is a
   textbook, an index, a code or data deposit.
2. **A labour-market outcome.** Employment, hiring, vacancies or job postings, wages or
   earnings, hours, separations or layoffs, entry-level or junior hiring, freelance demand,
   skill demand, occupational mobility, or the rate of AI adoption across firms or workers.
   Demand for AI skills or AI talent in job postings is skill demand. Outcomes about firm
   value, revenue, profitability, operating performance or macroeconomic growth alone are
   not T3, and neither are perceived or intended outcomes (perceptions of job security,
   willingness to stay, willingness to pay, intentions to emigrate) on their own: a paper
   whose only outcomes are perceptions or intentions fails this criterion; it meets it when
   at least one named outcome is observed (adoption or usage of AI, turnover, retention,
   hiring), even beside perceptions. Recruitment efficiency, quality of hires, hiring
   practices and other HR processes are not labour-market outcomes; retention and
   separations are.
3. **Quantitative evidence from data** — administrative, payroll, platform, vacancy,
   survey, telemetry or census. Unlike T1, **no experimental design is required**: T3
   covers measurement, so descriptive and correlational work is in scope. Record the
   design so it can be reported. An essay, white paper, framework, review or synthesis of
   institutional reports that names no dataset and no analysis fails this criterion
   (answer **false**, not unclear), and so does a model calibrated to data without an
   analysis of the data, or a forecast of employment from a model. Answer **unclear** when
   the abstract presents the paper as a study but does not say what it rests on.
4. **Mapped to work units.** Occupations, industries, firms, regions, platforms, or
   workers in aggregate; workers or practitioners surveyed in aggregate are a work unit.

Simulations and forecasts with no data, and commentary, are excluded. An abstract given in
two languages is judged from its English part.

## Rules for uncertainty

- Judge only from the title and abstract you are given. Do not guess from the authors
  or venue.
- When the abstract does not let you decide a criterion, answer **unclear**. Unclear
  keeps a paper in; a relevant paper wrongly excluded here is lost for good, whereas a
  wrongly kept one is removed at full-text screening.
- Include from 2022 onward, any language of publication for the full text, English
  abstracts only.

## Exclusion codes (use the first that applies)

| code | meaning |
|---|---|
| `E1_not_ai` | no generative AI (or AI is only mentioned) |
| `E2_no_human_work` | AI evaluated on its own; no humans using it |
| `E10_ai_as_method` | AI is the researchers' tool, not the treatment |
| `E3_no_work_outcome` | outcome is not performance on a work task (learning outcomes, patient or consumer outcomes, attitudes only) |
| `E16_not_per_person_or_team` | work outcome reported only per recipient (patient, customer, encounter) or per community, occupation, industry, market or country — route to T3 if it fits |
| `E4_no_empirics` | review, meta-analysis, theory, commentary, protocol without results |
| `E13_no_comparison_design` | empirical but not experimental or quasi-experimental (survey, qualitative, descriptive) — route to T2/T3 if it fits |
| `E17_small_sample` | applied in code, not by the judge: the abstract states a sample of 100 people or fewer in every run (records screened from 24 November 2026; the full-text gate keeps the rule of more than 200) |
| `E14_no_measure` | T2 only: discusses exposure or automation without constructing or applying a measure |
| `E15_not_labour_outcome` | T3 only: AI and data, but the outcome is not a labour-market quantity |
| `none` | no exclusion (T1 candidate, or routed to T2/T3) |
