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

### Criterion 1 — AI as the treatment

**The contrast requirement.** The study must compare using generative AI with not using it. Mark **false** when:
- Every arm uses AI (e.g., two AI products compared, AI with vs. without a feature, two prompting styles, erroneous vs. correct AI advice).
- The treatment is *training in AI use* and the outcome is measured while all participants use the AI tool afterwards—there is no no-AI arm.
- One AI product is compared against another AI product (e.g., ambient scribe A vs. ambient scribe B).

**AI as the researchers' method, not the treatment.** Mark **false** when AI is used only by the researchers to screen studies, annotate data, grade responses, detect contamination, simulate participants, transcribe interviews, or extract information—participants are not using AI to perform the task being measured.

**Not generative AI.** Mark **false** when the technology is traditional machine learning, image-classification software, diagnostic-prediction models, LSTM networks, clustering algorithms, or computer-vision systems without a conversational or generative component. A multimodal LLM or chatbot (e.g., GPT-4o, a vision-language copilot) counts; standalone image-analysis or pattern-recognition software does not.

**Benchmarking without human users.** Mark **false** when the study evaluates AI performance on its own (accuracy comparisons, benchmark datasets) without humans using the AI to accomplish a task.

### Criterion 2 — A work outcome

**Foreign-language learning is excluded.** Any study of EFL, ESL, L2 writing, reading, speaking, listening, grammar, or vocabulary—even if framed as a "course" or "skills development"—is foreign-language learning, not a work task. Mark **false**.

**Translation and professional writing count.** Translation tasks (e.g., machine-translation post-editing) and professional writing (business communication, technical writing, scientific editing) are work tasks. Writing in a foreign-language-learning context (e.g., "letter writing skills in EFL learners") is still foreign-language learning and does not count.

**Learning and educational outcomes do not count.** Mark **false** when the primary outcome is learning gains, grades, course performance, test scores in academic settings, knowledge acquisition, or skill development measured by educational exams—even if measured pre/post.

**Tutor and feedback-tool rule.** When AI provides tutoring, feedback, or training and the effect is measured afterwards on unaided performance, the outcome is learning, not work performance. Mark **false**. If the scored output is produced *while* the AI is available, the outcome may be a work task—mark **unclear** if the abstract does not specify.

**Behaviour and uptake are not performance.** Whether people revise a manuscript, adopt AI suggestions, delegate decisions, or change their workflow is behaviour or uptake—not task performance. Mark **false** unless an objective performance metric (quality, accuracy, speed of the output) is also measured.

**Attitudes, confidence, and perceptions alone do not count.** Self-reported confidence, self-efficacy, satisfaction, trust, or intentions are not work outcomes. Mark **false** when these are the only outcomes.

**Patient, consumer, and health outcomes do not count.** Mark **false** when the outcome is patient health, consumer experience, or personal well-being rather than performance on a work task.

**Laypeople acting for themselves.** A task that laypeople do for themselves (patients managing their own care, bystanders giving first aid, students managing personal anxiety) is not a work task.

### Criterion 3 — Measured per person, team or firm

Straightforward: the outcome must be observed at the level of individuals, teams, or firms so that those using AI can be compared with those not using it. Mark **false** only when outcomes exist solely as aggregates for occupations, industries, markets, or countries.

### Criterion 4 — Experimental or quasi-experimental design

**Protocols and pre-registrations without results.** Mark **false** when the paper is a protocol, pre-registration, or prospective design document that reports no empirical results yet.

**Surveys, qualitative studies, and descriptive work.** Mark **false** for surveys, case studies, qualitative interviews, reviews, meta-analyses, commentaries, or descriptive evaluations with no between-group or before/after contrast.

**Single-group pre/post counts.** A single group measured before and after using AI is a comparison and meets this criterion.

**Mixed-methods with no comparison.** A "mixed-methods" or "qualitative experimental" label does not guarantee a comparison. Mark **false** if the abstract describes only questionnaires, interviews, or artifact analysis without a control group or pre/post measurement of the same participants.

**Workshop or intervention without control.** A qualitative case study or field observation of teachers or workers using AI in a workshop, with no control group and no pre/post measurement, does not meet this criterion.

### Edge cases and worked examples

| Scenario | Criterion | Verdict |
|----------|-----------|---------|
| RCT comparing ChatGPT-assisted writing to no AI; outcome is essay quality | 1–4 | All true |
| Students use ChatGPT to improve English reading comprehension (EFL course) | 2 | False — foreign-language learning |
| Trial of AI-literacy training; post-training, both arms collaborate with LLM on diagnosis | 1 | False — no no-AI contrast |
| Crossover trial comparing two ambient AI scribe products | 1 | False — both arms use AI |
| Study of machine-learning clustering and LSTM risk prediction in education | 1 | False — not generative AI |
| Protocol for a chatbot RCT, no results reported | 4 | False — protocol only |
| Qualitative workshop study; teachers use AI tools; no control, no pre/post | 4 | False — descriptive |
| Pre/post design: outcome is whether authors revised their manuscript | 2 | False — behaviour, not performance |
| Pre/post design: self-reported confidence after AI roleplay | 2 | False — attitudes only |
| Quasi-experiment: translation post-editing quality with vs. without AI | 1–4 | All true — translation is work |
| Experiment: business-communication assignment quality with vs. without ChatGPT | 1–4 | All true — professional writing |

### When in doubt

Prefer **unclear** over **false** when the abstract is genuinely ambiguous. A wrong "false" removes the paper permanently; a wrong "unclear" costs only a full-text read.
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
