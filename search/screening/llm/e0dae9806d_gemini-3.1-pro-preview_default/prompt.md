<!-- fixed:begin -->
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
3. **Measured per person, team or firm.** The outcome is observed for the individual
   people, teams or firms doing the task or work, so that those using AI can be compared
   with those who are not. **Not** met when the outcome exists only as an aggregate for
   occupations, industries, markets or countries.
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

A paper is a T1 candidate when criteria 1–4 are met or unclear. Only the T1 criteria
are judged in this pass; the T2 and T3 criteria are screened separately.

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
| `E16_not_per_person_or_team` | work outcome measured only for firms, occupations, industries or markets — route to T3 if it fits |
| `E4_no_empirics` | review, meta-analysis, theory, commentary, protocol without results |
| `E13_no_comparison_design` | empirical but not experimental or quasi-experimental (survey, qualitative, descriptive) — route to T2/T3 if it fits |
| `none` | no exclusion (T1 candidate, or routed to T2/T3) |
<!-- fixed:end -->

<!-- guidance:begin -->
## Guidance

### Criterion 1 – AI as the treatment

**The contrast requirement.** The study must compare using generative AI with not using it. When every study arm uses AI—two AI products head-to-head, AI with versus without a feature, different prompting or guidance strategies for the same AI—there is no untreated comparator and criterion 1 is **false**. Likewise, when the randomised treatment is training, literacy instruction, or coaching on how to use AI (even if participants then use AI afterwards), the treatment is the training, not the AI itself: criterion 1 is **false**.

**Generative AI only.** The tool must be generative: LLMs, chatbots, coding assistants, AI agents, image generators, AI scribes, machine translation. Image-analysis software, diagnostic-prediction algorithms, predictive ML models, or sensor-based AI that do not generate text, code, or images are **not** generative AI. A multimodal LLM (e.g., a vision-language copilot) counts; standalone radiology or pathology AI does not.

**AI as the researchers' method.** When AI is used only by the researchers—to screen literature, annotate data, simulate participants, score responses, or extract information—it is a methodological tool, not the treatment: criterion 1 is **false**.

**AI evaluated alone.** Benchmarks, "LLM versus physicians" accuracy comparisons, and model-performance papers where no humans use the AI during the measured task do not meet criterion 1.

### Criterion 2 – A work outcome

**Task, not status of participant.** What matters is whether the task itself is a realistic proxy for professional work, not whether the participants are students or professionals. Students drafting a legal memo, writing business documents, or completing consulting-style analyses can meet criterion 2; what disqualifies a study is the nature of the outcome, not the sample.

**Foreign-language learning is excluded.** EFL, ESL, L2 writing, reading, speaking, or grammar instruction—regardless of whether AI is used—does not meet criterion 2. Translation as a professional task (translators producing deliverables) is work; translation exercises for language learners are learning.

**The AI must be used while the measured output is produced.** If an AI tutor, feedback tool, or training is applied and the outcome is measured afterwards on unaided performance, the study measures learning, not AI-assisted work performance: criterion 2 is **false**.

**Outcomes that do not qualify:**
- Learning gains, grades, course performance, exam scores, or educational rubrics assessing student progress.
- Patient health, consumer experience, or clinical endpoints (unless the measured outcome is clinician task performance such as diagnostic accuracy or documentation time).
- Attitudes, trust, perceptions, adoption intentions, self-reported confidence, or well-being alone.
- Behavioural outcomes such as whether users revise, adopt, or act on AI output—these are uptake, not performance.
- Emotional engagement, enjoyment, anxiety reduction, or other affective states.

**Outcomes that qualify:** productivity, speed, throughput, output quality, accuracy, creativity or novelty of the work produced, error rates—measured on a deliverable or task completion.

### Criterion 4 – Experimental or quasi-experimental design

**A comparison is required.** There must be either (a) at least two groups compared (with versus without AI, or similar), or (b) the same participants measured before and after using AI. A single-group description or evaluation with no contrast is **false**.

**Protocols and pre-registrations.** A study protocol, registered report, or pre-registration that reports no results yet is **false** for criterion 4, regardless of the planned design.

**Reviews and meta-analyses.** Systematic reviews, scoping reviews, and meta-analyses do not meet criterion 4; the unit of evidence is the included primary studies, not the review itself.

### When to answer "unclear"

If the abstract is ambiguous—e.g., it does not state whether a control arm exists, whether participants actually used AI while producing the scored output, or whether the AI tool is generative—answer **unclear**. Uncertainty keeps the paper in for full-text review; a premature "false" loses a relevant paper permanently.
<!-- guidance:end -->

<!-- output:begin -->
## Output

Answer each of the four T1 criteria as "true" (met), "false" (clearly not met from the
title and abstract) or "unclear" (the text does not let you decide; unclear keeps the
paper in).

t1_n: the analytic sample of human participants, as an integer; -1 if not stated.
Do not decide inclusion or an exclusion code; both are derived in code from your answers.
rationale: one or two sentences.
<!-- output:end -->
