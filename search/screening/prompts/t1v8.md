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

**The contrast requirement.** The study must compare using AI with not using it. Criterion 1 is **false** when:
- Both arms use AI (e.g., two AI products, AI with vs. without a feature, guidance-based vs. traditional GenAI use, both groups using the same LLM).
- The randomised treatment is training, literacy, or instruction in how to use AI—even if both arms later use the same AI tool. The training is the treatment, not the AI.
- AI advice is given to all participants and only the framing, correctness, or prompting strategy varies.

**Generative AI boundary.** Generative AI includes LLMs, chatbots, coding assistants, image/text generators, AI scribes, and machine translation. It does **not** include:
- Diagnostic, predictive, or classification software (image-analysis models, sepsis alerts, risk scores, registration algorithms).
- Traditional ML pipelines (LSTM, DQN, clustering, NLP classifiers, recommendation engines) unless wrapped in a conversational or text-generation interface.
- Deep learning models described generically (e.g., "deep learning–based counseling," "AI-based platform with adaptive learning") without explicit mention of an LLM, chatbot, or generative text/image capability—mark **false** unless a generative component is clearly stated.
- AI used solely by researchers (annotating data, screening studies, simulating participants).

When the abstract says only "AI" without specifying the type, mark **unclear** if a chatbot or LLM is plausible given the task; mark **false** when the described function (risk prediction, image segmentation, clustering, adaptive learning paths) excludes generative AI.

### Criterion 2 – A work outcome

**Foreign-language learning is not a work outcome.** Studies with EFL, ESL, L2, or foreign-language learners where the goal is language acquisition (grammar, fluency, reading comprehension, speaking, listening, writing proficiency in the target language) are excluded. Translation taught in a language-learning curriculum counts as language learning; professional translation practice does not.

**Learning, training, and educational outcomes are excluded.** Grades, test scores, course performance, exam results, conceptual understanding, skill retention, knowledge gains, and Mini-CEX or OSCE scores in a training context are learning outcomes, not work performance.

**Behaviour and uptake are not performance.** Whether participants revise a manuscript, adopt AI suggestions, delegate decisions, or change their workflow is behaviour, not task performance.

**Patient, consumer, and personal outcomes are excluded.** Health outcomes, anxiety, well-being, self-management for one's own condition, and consumer trust or purchase intent do not count. A task laypeople perform for themselves (patients managing their care, bystanders giving first aid) is not a work task.

**Writing and translation as work.** Business communication, professional reports, legal drafts, and translation practice (not for language learning) are work tasks. Academic writing by students for a class assignment may be a work task if the product itself is assessed; mark **unclear** when the abstract does not clarify.

**Self-reported perceptions alone do not count.** If the only measured outcomes are confidence, self-efficacy, satisfaction, or attitudes—without an objective work-product measure—criterion 2 is **false**.

### Criterion 4 – Experimental or quasi-experimental design

**Protocols and pre-registrations without results.** A protocol, pre-registration, or registered report that describes a planned study but reports no empirical results yet does not meet this criterion—mark **false**.

**A single group measured before and after** using AI counts as a comparison. A description, feasibility pilot, or evaluation with only post-intervention data and no contrast does not.

**Descriptive and qualitative studies fail this criterion.** Surveys, case studies, interview-only studies, reviews, meta-analyses, and commentaries do not meet this criterion—even if they mention "experimental group" or "control group" without reporting a between-group or before-after contrast with results.

### Sample size

Report the number of human participants in the analytic sample as an integer. If unstated, return −1. Do not infer from number of responses, notes, or vignettes unless clearly equated to participants.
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
