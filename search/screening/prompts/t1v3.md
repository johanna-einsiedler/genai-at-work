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
- Every arm uses AI (e.g., two AI scribes compared, two prompting styles, guidance-based vs. traditional GenAI-assisted methods, AI with/without a feature).
- One AI product is compared against another with no non-AI control.
- The treatment is training, literacy education, or instruction *about* AI, even when both arms subsequently use AI for the measured task—the training is the treatment, not the AI.

**AI as the researchers' method.** Mark **false** when AI is used only by researchers to screen, annotate, grade, transcribe, simulate participants, or extract data—participants do not use AI to perform the measured task.

**Not generative AI.** Mark **false** for traditional ML, image-classification, diagnostic-prediction models, LSTM networks, deep-learning classifiers, computer-vision systems, or decision-support software without a conversational or generative component. A model labelled "deep learning" or "neural network" is not generative AI unless it is explicitly a large language model, chatbot, or generative system. Multimodal LLMs and chatbots count; standalone image-analysis or risk-prediction software does not.

**Benchmarking without human users.** Mark **false** when AI is evaluated on its own (accuracy comparisons, benchmarks, LLM vs. physicians) without humans using it to perform the measured task.

### Criterion 2 — A work outcome

**Foreign-language learning is excluded.** Any study of EFL, ESL, L2 writing, reading, speaking, listening, grammar, or vocabulary is foreign-language learning—even when framed as a "course," "skills development," or involving professional-seeming tasks like "letter writing," "oral presentations," "business communication," or "research reports" by language learners. Mark **false**.

**Translation and professional writing count.** Machine-translation post-editing and professional writing (business communication, technical writing, scientific editing) by native or fluent speakers are work tasks—unless the population is explicitly foreign-language learners, in which case the foreign-language rule applies.

**Learning and educational outcomes.** Mark **false** when the primary outcome is grades, course performance, test scores, knowledge acquisition, skill development measured by educational exams, conceptual understanding, or clinical-skills exams (e.g., Mini-CEX used for trainee assessment)—even with pre/post measurement.

**Tutor and feedback-tool rule.** When AI provides tutoring, feedback, or training and the effect is measured afterwards on unaided performance, the outcome is learning. Mark **false**. If the scored output is produced while the AI is available for use during that output, the criterion may be met; mark **unclear** when the abstract does not specify.

**Behaviour and uptake are not performance.** Whether people revise manuscripts, adopt AI suggestions, delegate decisions, or change workflows is behaviour—not task performance. Mark **false** unless an objective performance metric (quality, accuracy, speed of the work product) is also measured.

**Attitudes, confidence, and perceptions alone.** Self-reported confidence, self-efficacy, satisfaction, trust, or intentions are not work outcomes. Mark **false** when these are the only outcomes.

**Patient, consumer, and personal outcomes.** Mark **false** when the outcome is patient health, consumer experience, personal well-being, anxiety reduction, or quality of life in non-work contexts (e.g., diabetes self-management, career anxiety, school refusal).

**Laypeople acting for themselves.** A task that laypeople do for themselves (patients managing own care, bystanders giving first aid, students managing their own learning) is not a work task.

### Criterion 3 — Measured per person, team or firm

The outcome must be observed at the level of individuals, teams, or firms so users of AI can be compared with non-users. Mark **false** only when outcomes exist solely as aggregates for occupations, industries, markets, or countries.

### Criterion 4 — Experimental or quasi-experimental design

**Protocols and pre-registrations.** Mark **false** when the paper is a protocol, pre-registration, prospective design document, or registered study plan reporting no empirical results yet—even if it describes a planned RCT or experiment. Look for phrases like "protocol," "pre-registration," "prospective programme," "will be conducted," or "study plan."

**Surveys, qualitative, and descriptive work.** Mark **false** for surveys, case studies, qualitative interviews, reviews, meta-analyses, systematic reviews, commentaries, or evaluations with no between-group or before/after contrast.

**Single-group pre/post counts.** A single group measured before and after using AI is a comparison and meets this criterion.

**Mixed-methods or workshop studies.** A "mixed-methods," "qualitative experimental," or field-experiment label does not guarantee a valid comparison. Mark **false** if the abstract describes only questionnaires, interviews, focus groups, or artifact analysis without a control group or pre/post measurement of the same participants.

### Edge cases

| Scenario | Criterion | Verdict |
|----------|-----------|---------|
| RCT: ChatGPT-assisted writing vs. no AI; outcome is essay quality | 1–4 | All true |
| Students use ChatGPT to improve EFL reading comprehension | 2 | False — foreign-language learning |
| EFL learners write research reports with ChatGPT | 2 | False — foreign-language learning |
| AI-literacy training; both arms then collaborate with LLM on diagnosis | 1 | False — no no-AI contrast (training is treatment) |
| Crossover trial comparing two ambient AI scribes | 1 | False — both arms use AI |
| Guidance-based vs. traditional GenAI-assisted translation post-editing | 1 | False — both arms use AI |
| LSTM risk-prediction, deep-learning classifier, or image-classification | 1 | False — not generative AI |
| Protocol or pre-registration for chatbot RCT, no results reported | 4 | False — protocol only |
| Qualitative workshop; teachers use AI; no control, no pre/post | 4 | False — descriptive |
| Pre/post: outcome is whether authors revised their manuscript | 2 | False — behaviour |
| Pre/post: self-reported confidence after AI roleplay | 2 | False — attitudes only |
| Field experiment: LLM feedback to authors; outcome is revision likelihood | 2 | False — behaviour |
| Quasi-experiment: translation post-editing quality with vs. without AI | 1–4 | All true |
| Business-communication assignment quality with vs. without ChatGPT (fluent speakers) | 1–4 | All true |
| Chatbot for diabetes self-management; outcome is anxiety/quality of life | 2 | False — patient outcome |
| Mixed-methods thesis: questionnaires and written artifacts, no control or pre/post | 4 | False — no comparison |
| Deep-learning counseling chatbot for emotional intelligence | 1 | False — not generative AI unless explicitly LLM-based |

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
