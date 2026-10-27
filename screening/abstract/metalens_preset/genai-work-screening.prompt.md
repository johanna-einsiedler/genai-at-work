# TASK

Screen the full text of this paper against the inclusion criteria of a systematic review of
generative AI at work. Answer every criterion of every tier — a paper may fit more than one
tier, and a clear T1 experiment still gets T2 and T3 answers — as "true" (met), "false"
(clearly not met) or "unclear" (the paper does not settle it). Unclear keeps the paper in;
a wrong "false" removes it for good, so answer "false" only when the full text shows the
criterion is not met.

Do not decide whether the paper is included, and do not apply any sample-size threshold:
both are derived afterwards in code from your answers.

Quote the evidence for every answer: a verbatim passage from the paper, copied exactly
(no paraphrase, no ellipsis), with the page it appears on. For t1_n quote the sentence or
table cell that gives the analytic number of participants.

# CRITERIA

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

1. **AI as the treatment.** People use, receive or work alongside a generative AI tool
   (LLM, chatbot, coding assistant, AI agent, image generator, AI scribe, machine
   translation), and the study estimates the effect of that. **Not** met when AI is only
   the researchers' method (screening studies, annotating data, simulating participants,
   extracting information), or when AI is evaluated on its own with no humans using it —
   benchmarks, "LLM vs physicians" accuracy comparisons, model-performance papers.
   A multimodal LLM or chatbot (a vision-language copilot, for instance) counts; image-analysis
   or diagnostic prediction software on its own does not. The study must compare using the
   AI with not using it: when every arm uses AI (two AI products, AI with and without a
   feature, erroneous versus correct AI advice) or when the treatment is training in AI use,
   AI is not the treatment.
2. **A work outcome.** The outcome is performance on a work task: productivity, time,
   throughput, output quality, accuracy, creativity or novelty of the work produced,
   errors. What matters is the task, not who performs it: students or online
   participants doing a task that stands in for professional work (law students
   drafting a legal memo, for instance) meet this. **Not** met when the outcome is
   learning, grades or course performance; a patient's health or a consumer's
   experience; or well-being, attitudes, trust, adoption intentions or perceptions
   alone.
   Writing and translation count as work tasks; foreign-language learning (EFL, ESL or L2
   writing, grammar, speaking, reading) does not. The AI must be used while the measured
   output is produced: an AI tutor, feedback tool or training whose effect is measured
   afterwards, on unaided performance, gives a learning outcome and does **not** meet this.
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
   states it (−1 if not stated). The ≥100 rule is applied afterwards, not by you.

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
2. **A labour-market outcome.** Employment, hiring, vacancies or job postings, wages or
   earnings, hours, separations or layoffs, entry-level or junior hiring, freelance demand,
   skill demand, occupational mobility, or the rate of AI adoption across firms or workers.
   Outcomes about firm value, revenue or macroeconomic growth alone are not T3, and neither
   are perceived or intended outcomes (perceptions of job security, willingness to stay,
   willingness to pay) on their own.
3. **Quantitative evidence from data** — administrative, payroll, platform, vacancy,
   survey, telemetry or census. Unlike T1, **no experimental design is required**: T3
   covers measurement, so descriptive and correlational work is in scope. Record the
   design so it can be reported. An essay, white paper, framework or synthesis of
   institutional reports that names no dataset and no analysis fails this criterion
   (answer **false**, not unclear).
4. **Mapped to work units.** Occupations, industries, firms, regions, platforms, or
   workers in aggregate.

Simulations and forecasts with no data, and commentary, are excluded.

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
| `E14_no_measure` | T2 only: discusses exposure or automation without constructing or applying a measure |
| `E15_not_labour_outcome` | T3 only: AI and data, but the outcome is not a labour-market quantity |
| `none` | no exclusion (T1 candidate, or routed to T2/T3) |

# GUIDANCE

${guidance}

# RECORDED, NOT JUDGED

- t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
- For a T2 paper, the measure's name and what it was built from; for a T3 paper, the design
  and the data source. Leave these null when the tier's criteria are false.
- language: of the full text. rationale: two or three sentences, no verdict.

# CONFIDENCE CALIBRATION

Rate each criterion's answer: "high" when the quoted passage settles it; "medium" when it
took interpretation (the design is described loosely, the outcome is work-like but the
participants are students, the unit is implicit); "low" when the paper leaves it open or
contradicts itself — those are the papers a human reads first.
