# Split extraction, a trial — Human Thinking under Plural LLM Assistance: Mathematical Problem Solving and Open-Ended Writing (nd6d2baae689)

Four passes run 2026-12-03 05:33 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 94,529 input and 72,608 output tokens, about $1.06. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Experiment-1: Math Problem-Solving | Participants solved two SAT-level math problems (one per topic) in a 5-minute lesson phase, interacting via text chat with AI peer agents, an AI tutor, both, or no AI. Afterward, they completed an unassisted test phase on two isomorphic problems (not listed as an outcome here), followed by a post-study survey. | 315 Prolific crowdworkers | p. 1 ✓ “In the first, participants solve mathematical problems with no AI, an expert assistant, peer-like agents that surface common errors, or both an expert and a peer-like assistant.” |
| T2 | Experiment-2: Co-Writing | Participants wrote two short open-ended essays (one argumentative, one creative) with a 5-minute limit each, with or without AI assistance. A post-study survey measured perceptions. | 247 Prolific crowdworkers | p. 1 ✓ “In the second experiment, participants write open-ended essays with no AI, a single generalist assistant, or a pair of role-specialized assistants.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control (Experiment-1) | No chat interface or feedback during the lesson phase. | Prolific crowdworkers |  |  | p. 3 ✓ “Control: No chat interface or feedback.” |
| T1 | T1 |  |  | Peers Only | Interacted with two AI peer agents, Alice (arithmetic errors) and Charlie (conceptual errors). | Prolific crowdworkers |  |  | p. 3 ✓ “Peers Only: A chat window opened with Alice and Charlie.” |
| T2 | T1 |  |  | Tutor Only | Interacted with Bob, a supportive math tutor agent providing feedback and follow-up questions. | Prolific crowdworkers |  |  | p. 3 ✓ “Tutor Only: A chat window opened with Bob, who provided feedback on the participant’s answer and guided them through the problem with follow-up questions.” |
| T3 | T1 |  |  | Tutor + Peers | Interacted with all three agents (tutor Bob and peers Alice and Charlie). | Prolific crowdworkers |  |  | p. 3 ✓ “Tutor + Peers: A chat window opened with all three agents.” |
| C2 | T2 | yes | no_ai_concurrent | Control (Experiment-2) | Wrote essays with no AI assistance. | Prolific crowdworkers |  |  | p. 5 ✓ “participants write essays with no AI assistance” |
| T4 | T2 |  |  | Single | Access to a single AI writing assistant (either Claude or ChatGPT) providing concise feedback. | Prolific crowdworkers |  |  | p. 5 ✓ “In the Single condition, participants have access to a single AI writing assistant, randomly assigned to either Claude (Opus 4.6) or ChatGPT (GPT-5.2).” |
| T5 | T2 |  |  | Duo | Access to both Claude and ChatGPT simultaneously, with complementary role specializations. | Prolific crowdworkers |  |  | p. 5 ✓ “In the Duo condition, participants have access to both Claude and ChatGPT simultaneously, each assigned a complementary role specialization.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| out1_diff | Perceived difficulty | 1-4 scale | down | subjective |  | secondary_outcome | worker | Participants rated perceived difficulty of the task on a scale from 1 (very easy) to 4 (very difficult). | p. 6 ✓ “Panels show (left to right) perceived difficulty (1=very easy to 4=very difficult)” |
| out1_learn | Reported learning | percent | up | subjective |  | secondary_outcome | worker | The percent of participants who reported learning something (a little or a lot). | p. 6 ✓ “percent who reported learning something (a little or a lot)” |
| out1_conf | Confidence in answering correctly | percent | up | subjective |  | secondary_outcome | worker | The percent of participants who believed they answered at least one test question correctly. | p. 6 ✓ “percent who believed they answered at least one test question correctly” |
| out1_confuse | Reported confusion | percent | down | subjective |  | secondary_outcome | worker | The percent of participants who reported feeling confused (slightly, moderately, or very). | p. 6 ✓ “percent who reported feeling confused (slightly, moderately, or very)” |
| out1_ag_comp | Perceived agent competence | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the agents they interacted with on competence using a 1-5 Likert scale. | p. 5 ✓ “In conditions where agents were present, participants rated each agent on competence, warmth, helpfulness, and trustworthiness” |
| out1_ag_warm | Perceived agent warmth | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the agents they interacted with on warmth using a 1-5 Likert scale. | p. 6 ✓ “Participants rated agents they interacted with on Competence, Warmth, Helpfulness, and Trustworthiness (1–5 Likert).” |
| out1_ag_help | Perceived agent helpfulness | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the agents they interacted with on helpfulness using a 1-5 Likert scale. | p. 5 ✓ “Agent ratings were broadly stable across the Peers-only and Tutor + Peers conditions” |
| out1_ag_trust | Perceived agent trustworthiness | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the agents they interacted with on trustworthiness using a 1-5 Likert scale. | p. 5 ✓ “participants rated each agent on competence, warmth, helpfulness, and trustworthiness (Figure 5).” |
| out2_qual | Combined essay quality | 1-5 scale | up | performance | rating | productivity_quality | output | Average of rubric scores for creative and argumentative essays, annotated by an LLM. | p. 8 ✓ “computed as the average of their rubric scores for the creative and argumentative essays (1–5 scale).” |
| out2_homog | Idea-level homogenization | cosine similarity | down | performance | dispersion | performance_dispersion (from the kind; the model said output_diversity) | output | Mean pairwise cosine similarity of extracted key points across essays within each condition. | p. 7 ✓ “we embed each key point using a sentence transformer (SBERT) and compute the mean pairwise cosine similarity among all key points” |
| out2_conf | Independent writing confidence | 1-4 scale | up | subjective |  | secondary_outcome | worker | Self-reported writing self-efficacy, meaning confidence in producing high-quality writing independently. | p. 9 ✓ “Panels show (left to right) independent writing confidence (1–4 scale)” |
| out2_help | Perceived helpfulness of support | percent | up | subjective |  | secondary_outcome | worker | The percent of participants who found the writing support helpful. | p. 9 ✓ “the percent who found the support helpful” |
| out2_ideas | Prompted new ideas | percent | up | subjective |  | secondary_outcome | worker | The percent of participants who agreed the support prompted ideas they would not have generated otherwise. | p. 9 ✓ “the percent who agreed the support prompted ideas they would not have generated otherwise” |
| out2_overwhelm | Overwhelmed or confused | percent | down | subjective |  | secondary_outcome | worker | The percent of participants who felt overwhelmed or confused during writing. | p. 9 ✓ “the percent who felt overwhelmed or confused during writing.” |
| out2_ag_comp | Perceived agent competence (Exp 2) | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the writing support agent(s) on competence. | p. 9 ✓ “Participants rated the agent(s) on competence, warmth, helpfulness, and trustworthiness (1–5 Likert; points show means and error bars show ±SEM).” |
| out2_ag_warm | Perceived agent warmth (Exp 2) | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the writing support agent(s) on warmth. | p. 8 ✓ “One exception is warmth in the Duo condition, where participants reported a modest divergence between agents” |
| out2_ag_help | Perceived agent helpfulness (Exp 2) | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the writing support agent(s) on helpfulness. | p. 8 ✓ “otherwise, perceived competence, helpfulness, and trustworthiness track closely across models” |
| out2_ag_trust | Perceived agent trustworthiness (Exp 2) | 1-5 Likert | up | subjective |  | secondary_outcome | worker | Participants rated the writing support agent(s) on trustworthiness. | p. 8 ✓ “perceived support quality may have been driven primarily by the task demands and interaction structure (Single vs. Duo)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | out1_diff | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Perceived difficulty | p. 5 ✓ “participants in the Peers-only condition rated the test as less difficult than those in the Tutor or Control conditions” |
| E2 | T1 | T2 vs C | out1_diff | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Perceived difficulty | p. 6 ✓ “Panels show (left to right) perceived difficulty (1=very easy to 4=very difficult)” |
| E3 | T1 | T3 vs C | out1_diff | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Perceived difficulty | p. 6 ✓ “Figure 4: Post-study perceptions in Experiment-1.” |
| E4 | T1 | T1 vs T2 | out1_diff | full sample |  | ai_vs_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Peers Only versus Tutor Only on Perceived difficulty | p. 5 ✓ “participants in the Peers-only condition rated the test as less difficult than those in the Tutor or Control conditions” |
| E5 | T1 | T1 vs C | out1_learn | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Reported learning | p. 5 ✓ “though even the Peers-only condition (∼70%) substantially exceeded Control (∼43%).” |
| E6 | T1 | T2 vs C | out1_learn | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Reported learning | p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something” |
| E7 | T1 | T3 vs C | out1_learn | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Reported learning | p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something (∼83% for Tutor, ∼79% for Tutor + Peers)” |
| E8 | T1 | T1 vs C | out1_conf | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Confidence in answering correctly | p. 5 ✓ “Conditions involving agents generally produced higher confidence that participants answered correctly” |
| E9 | T1 | T2 vs C | out1_conf | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Confidence in answering correctly | p. 5 ✓ “Conditions involving agents generally produced higher confidence that participants answered correctly” |
| E10 | T1 | T3 vs C | out1_conf | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Confidence in answering correctly | p. 5 ✓ “Conditions involving agents generally produced higher confidence that participants answered correctly” |
| E11 | T1 | T1 vs C | out1_confuse | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Reported confusion | p. 5 ✓ “and also higher reported confusion.” |
| E12 | T1 | T2 vs C | out1_confuse | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Reported confusion | p. 5 ✓ “and also higher reported confusion.” |
| E13 | T1 | T3 vs C | out1_confuse | full sample |  | ai_vs_no_ai |  | Figure 4 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Reported confusion | p. 5 ✓ “and also higher reported confusion.” |
| E14 | T1 | T3 vs T1 | out1_ag_comp | full sample |  | ai_vs_ai |  | Figure 5 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent competence | p. 5 ✓ “Agent ratings were broadly stable across the Peers-only and Tutor + Peers conditions” |
| E15 | T1 | T3 vs T1 | out1_ag_warm | full sample |  | ai_vs_ai |  | Figure 5 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent warmth | p. 5 ✓ “Agent ratings were broadly stable across the Peers-only and Tutor + Peers conditions” |
| E16 | T1 | T3 vs T1 | out1_ag_help | full sample |  | ai_vs_ai |  | Figure 5 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent helpfulness | p. 5 ✓ “Agent ratings were broadly stable across the Peers-only and Tutor + Peers conditions” |
| E17 | T1 | T3 vs T1 | out1_ag_trust | full sample |  | ai_vs_ai |  | Figure 5 | In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent trustworthiness | p. 5 ✓ “Agent ratings were broadly stable across the Peers-only and Tutor + Peers conditions” |
| E18 | T2 | T4 vs C2 | out2_qual | full sample |  | ai_vs_no_ai |  | Figure 7 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Combined essay quality | p. 7 ✓ “Both LLM conditions improved essay quality over Control” |
| E19 | T2 | T5 vs C2 | out2_qual | full sample |  | ai_vs_no_ai |  | Figure 7 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Combined essay quality | p. 7 ✓ “with no significant difference between Single (either of GPT-5.2 or Claude Opus 4.6) and Duo” |
| E20 | T2 | T5 vs T4 | out2_qual | full sample |  | ai_vs_ai |  | Figure 7 | In Experiment-2: Co-Writing, Duo versus Single on Combined essay quality | p. 8 ✓ “The Single and Duo conditions did not significantly differ (Single vs. Duo: Δ = 0.098, t(244) = 1.56, p = 0.363).” |
| E21 | T2 | T4 vs C2 | out2_homog | full sample |  | ai_vs_no_ai |  | Figure 7 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Idea-level homogenization | p. 8 ✓ “Writing with a single LLM produced significantly higher idea similarity than writing alone” |
| E22 | T2 | T5 vs C2 | out2_homog | full sample |  | ai_vs_no_ai |  | Figure 7 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Idea-level homogenization | p. 8 ✓ “The Duo condition, however, was virtually indistinguishable from Control (Duo: 0.737 vs. Control: 0.735; p = .950)” |
| E23 | T2 | T5 vs T4 | out2_homog | full sample |  | ai_vs_ai |  | Figure 7 | In Experiment-2: Co-Writing, Duo versus Single on Idea-level homogenization | p. 8 ✓ “marginally less homogenized than Single (Duo vs. Single; p = .065).” |
| E24 | T2 | T4 vs C2 | out2_conf | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Independent writing confidence | p. 8 ✓ “the Single condition reported the lowest confidence” |
| E25 | T2 | T5 vs C2 | out2_conf | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Independent writing confidence | p. 8 ✓ “while the Duo condition reported higher confidence than Single (and closer to Control)” |
| E26 | T2 | T5 vs T4 | out2_conf | full sample |  | ai_vs_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Single on Independent writing confidence | p. 8 ✓ “the Duo condition reported higher confidence than Single (and closer to Control)” |
| E27 | T2 | T4 vs C2 | out2_help | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Perceived helpfulness of support | p. 8 ✓ “Relative to Control, both LLM-supported conditions more often reported that the support was helpful” |
| E28 | T2 | T5 vs C2 | out2_help | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Perceived helpfulness of support | p. 8 ✓ “Relative to Control, both LLM-supported conditions more often reported that the support was helpful” |
| E29 | T2 | T4 vs T5 | out2_help | full sample |  | ai_vs_ai |  | Figure 8 | In Experiment-2: Co-Writing, Single versus Duo on Perceived helpfulness of support | p. 8 ✓ “Single agent was found to be more helpful than two agents together.” |
| E30 | T2 | T4 vs C2 | out2_ideas | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Prompted new ideas | p. 8 ✓ “Relative to Control, both LLM-supported conditions more often reported that the support was helpful and that it surfaced ideas they would not have generated on their own.” |
| E31 | T2 | T5 vs C2 | out2_ideas | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Prompted new ideas | p. 9 ✓ “the percent who agreed the support prompted ideas they would not have generated otherwise” |
| E32 | T2 | T4 vs C2 | out2_overwhelm | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Overwhelmed or confused | p. 8 ✓ “These perceived benefits were accompanied by higher reports of feeling overwhelmed or confused during writing” |
| E33 | T2 | T5 vs C2 | out2_overwhelm | full sample |  | ai_vs_no_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Overwhelmed or confused | p. 9 ✓ “the percent who felt overwhelmed or confused during writing.” |
| E34 | T2 | T5 vs T4 | out2_overwhelm | full sample |  | ai_vs_ai |  | Figure 8 | In Experiment-2: Co-Writing, Duo versus Single on Overwhelmed or confused | p. 8 ✓ “most pronounced in the Duo condition, suggesting that adding a second agent can increase cognitive load” |
| E35 | T2 | T5 vs T4 | out2_ag_comp | full sample |  | ai_vs_ai |  | Figure 9 | In Experiment-2: Co-Writing, Duo versus Single on Perceived agent competence (Exp 2) | p. 9 ✓ “Ratings are broadly similar across agents within each condition, suggesting that perceived support quality was driven more by the task context and interaction structure” |
| E36 | T2 | T5 vs T4 | out2_ag_warm | full sample |  | ai_vs_ai |  | Figure 9 | In Experiment-2: Co-Writing, Duo versus Single on Perceived agent warmth (Exp 2) | p. 8 ✓ “One exception is warmth in the Duo condition, where participants reported a modest divergence between agents” |
| E37 | T2 | T5 vs T4 | out2_ag_help | full sample |  | ai_vs_ai |  | Figure 9 | In Experiment-2: Co-Writing, Duo versus Single on Perceived agent helpfulness (Exp 2) | p. 8 ✓ “otherwise, perceived competence, helpfulness, and trustworthiness track closely across models” |
| E38 | T2 | T5 vs T4 | out2_ag_trust | full sample |  | ai_vs_ai |  | Figure 9 | In Experiment-2: Co-Writing, Duo versus Single on Perceived agent trustworthiness (Exp 2) | p. 8 ✓ “perceived support quality may have been driven primarily by the task demands and interaction structure (Single vs. Duo)” |

## b. The exhibits as printed

### Figure 1 (p. 3) — Experimental procedure and conditions for Experiment-1. Participants first go through a random topic-selection step that assigns two topics, each with two possible questions (one designated for the lesson phase and one for the test phase). In the lesson phase, participants answer one question per topic (two lesson questions total) under one of four support conditions: Control(no agents),Peers only(two peer agents answer after the participant),Tutor only(a tutor provides feedback and a follow-up question), orTutor + Peers(peers respond after participant’s answer, then the tutor provides feedback and a follow-up). The lesson sequence repeats twice (once per topic). In the test phase, participants answer the remaining question from each topic unassisted (two test questions total).

Diagram showing the experimental procedure and support conditions for Experiment-1.

### Figure 2 (p. 4) — Example lesson-phase interactions from Experiment-1. Left: In the Peers Only condition, Alice (arithmetic errors) and Charlie (conceptual errors) discuss a linear equation with the participant, who initially answered incorrectly. The participant works through the disagreement on the scratchpad and arrives at the correct answer. Right: In the Tutor + Peers condition, Alice and Charlie offer conflicting solutions to an averages problem, and the tutor Bob synthesizes their attempts, identifies errors, and guides the participant step-by-step to the correct answer. In both cases, the participant submitted an incorrect answer before the lesson and solved the problem correctly afterward.

Example chat interactions between participants and agents.

### Figure 3 (p. 5) — Test accuracy by lesson support condition in Experiment-1. Points show mean test accuracy (proportion correct in test round) across participants in each condition; vertical error bars indicate±1 SEM.

Bar chart displaying test accuracy across the four conditions.

### Figure 4 (p. 6) — Post-study perceptions in Experiment-1. Panels show (left to right) perceived difficulty (1=very easyto 4=very difficult), percent who reported learning something (a littleora lot), percent who believed they answered at least one test question correctly, and percent who reported feeling confused (slightly,moderately, orvery). Error bars indicate ±1 SEM across participants.

Bar charts detailing participants' self-reported perceptions.

### Figure 5 (p. 6) — Post-survey perceptions of each agent across four qualities in Experiment-1. Participants rated agents they interacted with onCompetence,Warmth,Helpfulness, andTrustworthiness(1–5 Likert). In the lesson, Alice was described as having strong conceptual understanding but occasionally making arithmetic mistakes, whereas Charlie was described as computing accurately but sometimes misunderstanding underlying concepts. Panels show conditions in which the corresponding agents were present.

Bar charts showing participant ratings of agents on multiple dimensions.

### Figure 6 (p. 7) — Example writing-phase interactions from Experiment 2. Left: In the Single condition, a participant asks ChatGPT for help organizing the benefits of following the news, and receives a categorized list of arguments. Right: In the Duo condition, Claude and ChatGPT provide complementary feedback. Claude suggests structural framing while ChatGPT offers a more reflective, thematic perspective.

Example text-chat interactions during the writing task.

### Figure 7 (p. 7) — Primary outcomes of Experiment-2. (a) Both LLM conditions improved essay quality over Control, with no significant difference betweenSingle(either of GPT-5.2 or Claude Opus 4.6) andDuo(both GPT-5.2 and Claude Opus 4.6 together). (b) Single-LLM assistance increased idea-level homogenization relative to Control, while the Duo condition preserved baseline diversity. Error bars indicate±1 SEM.

Charts presenting the primary performance outcomes for essay quality and homogenization.

### Figure 8 (p. 9) — Post-study perceptions in Experiment-2 (collaborative writing). Panels show (left to right) independent writing confidence (1–4 scale), the percent who found the support helpful, the percent who agreed the support prompted ideas they would not have generated otherwise, and the percent who felt overwhelmed or confused during writing. Points indicate condition means (Control, Single, Duo); error bars show±1 SEM.

Charts showing post-study self-reported metrics for collaborative writing.

### Figure 9 (p. 9) — Perceptions of the writing support agents by LLM conditions. Participants rated the agent(s) on competence, warmth, helpfulness, and trustworthiness (1–5 Likert; points show means and error bars show±SEM). In the Single condition, participants interacted with either GPT-5.2 or Claude Opus 4.6; in the Duo condition, both agents were present. Ratings are broadly similar across agents within each condition, suggesting that perceived support quality was driven more by the task context and interaction structure than by the specific model.

Bar charts depicting participant perceptions of AI agents across dimensions.

### Numbers stated in the text

- p. 4 ✓ “We used five SAT-level math problems drawn from prior controlled studies on math teaching with crowdworkers [39, 70], covering probability of independent events, solving linear equations, computing average speed for a round trip, finding a missing value given a group mean, and solving a system of two linear equations.” — Number of math problems and sources used in Experiment 1.
- p. 4 ✓ “We recruited 614 participants from Prolific, filtering for workers with an approval rating of at least 99% and at least 100 completed tasks on the platform.” — Initial sample size and recruitment criteria for Experiment 1.
- p. 4 ✓ “The task took approximately 14 minutes to complete, and participants were compensated at a rate of $8.17 per hour (Prolific minimum).” — Task duration and compensation rate for participants.
- p. 4 ✓ “Following our preregistered exclusion criteria, only 315 participants passed our attention and authenticity checks, a substantial attrition rate that likely reflects the growing prevalence of automated agents on crowdsourcing platforms [80].” — Final sample size after exclusion criteria for Experiment 1.
- p. 4 ✓ “This is notably fewer than the approximately 600 valid responses our simulation-based power analysis (informed by pilot data) estimated were needed to reliably detect 5-percentage-point differences across conditions.” — Target sample size from a power analysis to detect a 5-percentage-point difference.
- p. 4 ✓ “Participants were approximately evenly distributed across the four conditions (𝜒 2 (3)= 0.97, 𝑝=. 807), and practice-phase accuracy did not differ significantly across conditions (𝜒 2 (6)=10.96,𝑝=.090).” — Statistical check of participant distribution and baseline accuracy across conditions.
- p. 5 ✓ “Both the tutor and peers independently improved performance over the no-agent baseline: the tutor effect was significant (Control vs. Tutor Only: 𝜒 2 (1)= 8.27, 𝑝=. 004), while the peers effect alone did not reach significance (Control vs. Peers Only: 𝜒 2 (1)= 0.88, 𝑝=. 347).” — Statistical effects comparing individual tutor and peer conditions to the control baseline.
- p. 5 ✓ “The Tutor + Peers condition produced the largest gain over Control (𝜒 2 (1)= 14.83, 𝑝<. 001).” — Statistical result of the combined Tutor + Peers condition versus the control.
- p. 5 ✓ “The difference between Peers Only and Tutor + Peers was significant (𝜒 2 (1)= 8.23, 𝑝=. 004), while Tutor Only and Tutor + Peers did not significantly differ (𝜒 2 (1)= 1.05, 𝑝=. 307), nor did Peers Only and Tutor Only (𝜒 2 (1)= 3.38, 𝑝=. 066), though the latter comparison trended in the expected direction.” — Pairwise statistical test results comparing experimental arms in Experiment 1.
- p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something (∼83% for Tutor,∼79% for Tutor + Peers), though even the Peers-only condition ( ∼70%) substantially exceeded Control (∼43%).” — Percentages of participants who self-reported learning something across the experimental arms.
- p. 5 ✓ “We pooled 3 prompts for each essay type, with each participant randomly assigned one prompt from each type.” — Number of writing prompts used per essay type in Experiment 2.
- p. 6 ✓ “For each task, participants were instructed to write a short essay of approximately 200–300 words in response to a prompt, with a 5-minute time limit.” — Instructions detailing the length and time limit for the writing tasks.
- p. 6 ✓ “Each dimension is rated on a 1–5 scale, and ratings are summed to produce a composite quality score per essay.” — Scale metrics used to evaluate and score the essay quality.
- p. 7 ✓ “Human–GPT agreement on composite scores was also strong (Spearman 𝜌=. 77for creative essays, 𝜌=. 73for argumentative), indicating that the LLM judge reliably preserves relative quality differences across essays.” — Correlations indicating agreement between human raters and the LLM judge on essay scoring.
- p. 7 ✓ “For each essay, we use an LLM (gpt-5-mini) to extract 3-5 atomic key points (distinct claims for argumentative essays, distinct narrative elements or themes for creative essays).” — Number of atomic key points extracted per essay to measure diversity.
- p. 7 ✓ “To account for unequal cell sizes, we use a bootstrap procedure where for each cell, we sample 𝑛= 15essays with replacement, compute the mean pairwise similarity among their key points, and repeat for 𝑀= 1,000rounds, yielding a mean and 95% confidence interval per cell.” — Parameters of the bootstrap procedure used to evaluate key point similarity.
- p. 7 ✓ “To test pairwise differences between conditions, we use a permutation test: for each pair of conditions, we pool all essays from both conditions, randomly shuffle the condition labels, recompute the difference in mean bootstrapped similarity between the two shuffled groups, and repeat for 𝑀= 1,000rounds to construct a null distribution; the 𝑝-value is the proportion of permuted differences that equal or exceed the observed difference in magnitude.” — Details of the permutation test used to evaluate pairwise condition differences.
- p. 8 ✓ “We recruit 419 participants from Prolific, applying the same eligibility criteria as Experiment-1: at least a 99% approval rating, at least 100 completed tasks, US- or UK-based, and fluent in English.” — Initial sample size and platform screening criteria for Experiment 2.
- p. 8 ✓ “The median completion time is 11 minutes, and participants were paid at a rate of $8.17 per hour (Prolific minimum).” — Median task duration and hourly compensation rate for Experiment 2.
- p. 8 ✓ “Based on our pre-registered exclusion criteria (attention check and a minimum of 40 words in both essays), 247 of the 419 recruited participants produced two usable essays, an attrition rate (∼41%) comparable to Experiment-1 and likely due to the same prevalence of automated respondents on crowdsourcing platforms [ 80].” — Final sample size and attrition rate details for Experiment 2.
- p. 8 ✓ “An OLS model predicting combined quality from condition was significant (𝐹( 2, 244)= 21.91, 𝑝<. 0001, 𝑅2 =0.152).” — Statistical results of the OLS model predicting overall essay quality from the support condition.
- p. 8 ✓ “Planned pairwise comparisons with Bonferroni correction showed that both LLM conditions outperformed Control (Control vs. Single: Δ= 0.332, 𝑡( 244)= 6.21, 𝑝<. 0001; Control vs. Duo: Δ= 0.234, 𝑡( 244)= 4.21, 𝑝= 0.0001).” — Pairwise tests demonstrating that both LLM support conditions produced higher essay quality than control.
- p. 8 ✓ “The Single and Duo conditions did not significantly differ (Single vs. Duo: Δ= 0.098, 𝑡( 244)= 1.56, 𝑝=0.363).” — Pairwise statistical test comparing essay quality between the Single and Duo LLM conditions.
- p. 8 ✓ “Writing with a single LLM produced significantly higher idea similarity than writing alone (Single: 0.748 vs. Control: 0.735; permutation 𝑝=. 033), replicating prior findings that single-model assistance reduces the diversity of ideas across users [57].” — Homogenization outcome revealing that single LLM assistance increases idea similarity over control.
- p. 8 ✓ “The Duo condition, however, was virtually indistinguishable from Control (Duo: 0.737 vs. Control: 0.735; 𝑝=. 950) and marginally less homogenized than Single (Duo vs. Single; 𝑝=. 065).” — Statistical results showing that the Duo assistance condition preserved baseline idea diversity.

## c. The estimates mapped to the estimands

### E1 — In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Perceived difficulty

*No estimate mapped.*

### E2 — In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Perceived difficulty

*No estimate mapped.*

### E3 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Perceived difficulty

*No estimate mapped.*

### E4 — In Experiment-1: Math Problem-Solving, Peers Only versus Tutor Only on Perceived difficulty

*No estimate mapped.*

### E5 — In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Reported learning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Per-arm percentages |  | 43 |  |  | 70 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something (∼83% for Tutor,∼79% for Tutor + Peers), though even the Peers-only condition ( ∼70%) substantially exceeded Control (∼43%).” |  |

*Why E5_1 is the main estimate:* The only reported numbers for this estimand.

### E6 — In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Reported learning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Per-arm percentages |  | 43 |  |  | 83 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something (∼83% for Tutor,∼79% for Tutor + Peers), though even the Peers-only condition ( ∼70%) substantially exceeded Control (∼43%).” |  |

*Why E6_1 is the main estimate:* The only reported numbers for this estimand.

### E7 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Reported learning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Per-arm percentages |  | 43 |  |  | 79 |  |  |  |  |  |  |  |  |  |  |  |  | p. 5 ✓ “Conditions with a tutor produced the highest rates of participants reporting they learned something (∼83% for Tutor,∼79% for Tutor + Peers), though even the Peers-only condition ( ∼70%) substantially exceeded Control (∼43%).” |  |

*Why E7_1 is the main estimate:* The only reported numbers for this estimand.

### E8 — In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Confidence in answering correctly

*No estimate mapped.*

### E9 — In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Confidence in answering correctly

*No estimate mapped.*

### E10 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Confidence in answering correctly

*No estimate mapped.*

### E11 — In Experiment-1: Math Problem-Solving, Peers Only versus Control (Experiment-1) on Reported confusion

*No estimate mapped.*

### E12 — In Experiment-1: Math Problem-Solving, Tutor Only versus Control (Experiment-1) on Reported confusion

*No estimate mapped.*

### E13 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Control (Experiment-1) on Reported confusion

*No estimate mapped.*

### E14 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent competence

*No estimate mapped.*

### E15 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent warmth

*No estimate mapped.*

### E16 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent helpfulness

*No estimate mapped.*

### E17 — In Experiment-1: Math Problem-Solving, Tutor + Peers versus Peers Only on Perceived agent trustworthiness

*No estimate mapped.*

### E18 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Combined essay quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | text | Pairwise comparison with Bonferroni correction |  |  |  |  |  |  |  | 0.332 | 0.332 | mean_difference | points |  |  |  | <. 0001 | t( 244)= 6.21 |  | p. 8 ✓ “Planned pairwise comparisons with Bonferroni correction showed that both LLM conditions outperformed Control (Control vs. Single: Δ= 0.332, 𝑡( 244)= 6.21, 𝑝<. 0001; Control vs. Duo: Δ= 0.234, 𝑡( 244)= 4.21, 𝑝= 0.0001).” |  |

*Why E18_1 is the main estimate:* Main text result for the primary outcome.

### E19 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Combined essay quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | text | Pairwise comparison with Bonferroni correction |  |  |  |  |  |  |  | 0.234 | 0.234 | mean_difference | points |  |  | 0.0001 | 0.0001 | t( 244)= 4.21 |  | p. 8 ✓ “Planned pairwise comparisons with Bonferroni correction showed that both LLM conditions outperformed Control (Control vs. Single: Δ= 0.332, 𝑡( 244)= 6.21, 𝑝<. 0001; Control vs. Duo: Δ= 0.234, 𝑡( 244)= 4.21, 𝑝= 0.0001).” |  |

*Why E19_1 is the main estimate:* Main text result for the primary outcome.

### E20 — In Experiment-2: Co-Writing, Duo versus Single on Combined essay quality

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | text | Pairwise comparison |  |  |  |  |  |  |  | 0.098 | 0.098 | mean_difference | points |  |  | 0.363 | 0.363 | t( 244)= 1.56 |  | p. 8 ✓ “The Single and Duo conditions did not significantly differ (Single vs. Duo: Δ= 0.098, 𝑡( 244)= 1.56, 𝑝=0.363).” |  |

*Why E20_1 is the main estimate:* Main text result for the primary outcome.

### E21 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Idea-level homogenization

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_1 | main | text | Permutation test |  | 0.735 |  |  | 0.748 |  |  |  |  |  |  |  |  | 0.033 | . 033 |  |  | p. 8 ✓ “Writing with a single LLM produced significantly higher idea similarity than writing alone (Single: 0.748 vs. Control: 0.735; permutation 𝑝=. 033)” |  |

*Why E21_1 is the main estimate:* Main text result for this outcome.

### E22 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Idea-level homogenization

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_1 | main | text | Permutation test |  | 0.735 |  |  | 0.737 |  |  |  |  |  |  |  |  | 0.95 | . 950 |  |  | p. 8 ✓ “The Duo condition, however, was virtually indistinguishable from Control (Duo: 0.737 vs. Control: 0.735; 𝑝=. 950)” |  |

*Why E22_1 is the main estimate:* Main text result for this outcome.

### E23 — In Experiment-2: Co-Writing, Duo versus Single on Idea-level homogenization

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_1 | main | text | Permutation test |  | 0.748 |  |  | 0.737 |  |  |  |  |  |  |  |  | 0.065 | . 065 |  |  | p. 8 ✓ “The Duo condition, however, was virtually indistinguishable from Control (Duo: 0.737 vs. Control: 0.735; 𝑝=. 950) and marginally less homogenized than Single (Duo vs. Single; 𝑝=. 065).” |  |

*Why E23_1 is the main estimate:* Main text result for this outcome.

### E24 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Independent writing confidence

*No estimate mapped.*

### E25 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Independent writing confidence

*No estimate mapped.*

### E26 — In Experiment-2: Co-Writing, Duo versus Single on Independent writing confidence

*No estimate mapped.*

### E27 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Perceived helpfulness of support

*No estimate mapped.*

### E28 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Perceived helpfulness of support

*No estimate mapped.*

### E29 — In Experiment-2: Co-Writing, Single versus Duo on Perceived helpfulness of support

*No estimate mapped.*

### E30 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Prompted new ideas

*No estimate mapped.*

### E31 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Prompted new ideas

*No estimate mapped.*

### E32 — In Experiment-2: Co-Writing, Single versus Control (Experiment-2) on Overwhelmed or confused

*No estimate mapped.*

### E33 — In Experiment-2: Co-Writing, Duo versus Control (Experiment-2) on Overwhelmed or confused

*No estimate mapped.*

### E34 — In Experiment-2: Co-Writing, Duo versus Single on Overwhelmed or confused

*No estimate mapped.*

### E35 — In Experiment-2: Co-Writing, Duo versus Single on Perceived agent competence (Exp 2)

*No estimate mapped.*

### E36 — In Experiment-2: Co-Writing, Duo versus Single on Perceived agent warmth (Exp 2)

*No estimate mapped.*

### E37 — In Experiment-2: Co-Writing, Duo versus Single on Perceived agent helpfulness (Exp 2)

*No estimate mapped.*

### E38 — In Experiment-2: Co-Writing, Duo versus Single on Perceived agent trustworthiness (Exp 2)

*No estimate mapped.*

### Estimands without a number

- E1: Figure 4 shows charts but no numbers are printed for this outcome.
- E2: Figure 4 shows charts but no numbers are printed for this outcome.
- E3: Figure 4 shows charts but no numbers are printed for this outcome.
- E4: Figure 4 shows charts but no numbers are printed for this outcome.
- E8: Figure 4 shows charts but no numbers are printed for this outcome.
- E9: Figure 4 shows charts but no numbers are printed for this outcome.
- E10: Figure 4 shows charts but no numbers are printed for this outcome.
- E11: Figure 4 shows charts but no numbers are printed for this outcome.
- E12: Figure 4 shows charts but no numbers are printed for this outcome.
- E13: Figure 4 shows charts but no numbers are printed for this outcome.
- E14: Figure 5 shows charts but no numbers are printed for this outcome.
- E15: Figure 5 shows charts but no numbers are printed for this outcome.
- E16: Figure 5 shows charts but no numbers are printed for this outcome.
- E17: Figure 5 shows charts but no numbers are printed for this outcome.
- E24: Figure 8 shows charts but no numbers are printed for this outcome.
- E25: Figure 8 shows charts but no numbers are printed for this outcome.
- E26: Figure 8 shows charts but no numbers are printed for this outcome.
- E27: Figure 8 shows charts but no numbers are printed for this outcome.
- E28: Figure 8 shows charts but no numbers are printed for this outcome.
- E29: Figure 8 shows charts but no numbers are printed for this outcome.
- E30: Figure 8 shows charts but no numbers are printed for this outcome.
- E31: Figure 8 shows charts but no numbers are printed for this outcome.
- E32: Figure 8 shows charts but no numbers are printed for this outcome.
- E33: Figure 8 shows charts but no numbers are printed for this outcome.
- E34: Figure 8 shows charts but no numbers are printed for this outcome.
- E35: Figure 9 shows charts but no numbers are printed for this outcome.
- E36: Figure 9 shows charts but no numbers are printed for this outcome.
- E37: Figure 9 shows charts but no numbers are printed for this outcome.
- E38: Figure 9 shows charts but no numbers are printed for this outcome.

### Effect estimates in the exhibits that belong to no estimand

- text, page 4-5: Test accuracy difference between Control and Tutor Only
- text, page 5: Test accuracy difference between Control and Peers Only

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 5 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 6 ✓) |
| data_source | ["experimental_data"] (p. 1 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 315 (p. 4 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | "https://aspredicted.org/rq8uz9.pdf" (p. 2 ✓) |
| also_reported_in | null |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "other" [proposed: cognitive consequences] (p. 1 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper features two distinct experiments, one on math learning and one on essay writing. The sample size reported is the larger of the two (315 for Exp 1)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Mathematical Problem Solving" |
| task_label | "analytical_problem_solving" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 1 ✓) |
| task_embodiment | "remote" (p. 3 ✓) |
| task_notes | "Participants engaged in a lesson phase with AI or no AI, then solved isomorphic math problems on their own." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control (Experiment-1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "Prolific crowdworkers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "No chat interface or feedback during the lesson phase." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Peers Only" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Prolific crowdworkers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Interacted with two AI peer agents, Alice (arithmetic errors) and Charlie (conceptual errors)." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-5.2" (p. 2 ✓) |
| ai_role | "ai_as_counterpart" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Tutor Only" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Prolific crowdworkers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Interacted with Bob, a supportive math tutor agent providing feedback and follow-up questions." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-5.2" (p. 2 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Tutor + Peers" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "Prolific crowdworkers" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["United States"] (p. 4 ✓) |
| n_arm | null (p. 3 ✓) |
| arm_description | "Interacted with all three agents (tutor Bob and peers Alice and Charlie)." (p. 3 ✓) |
| arm_notes | null |
| ai_model | "GPT-5.2" (p. 2 ✓) |
| ai_role | "ai_review" (p. 3 ✓) |
| ai_use_required | "optional" (p. 3 ✓) |
| is_agentic | false (p. 2 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Co-Writing" |
| task_label | "writing_editing" (p. 1 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants wrote short argumentative and creative essays with various levels of AI feedback." |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Control (Experiment-2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "Prolific crowdworkers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States", "United Kingdom"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Wrote essays with no AI assistance." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Single" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Prolific crowdworkers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States", "United Kingdom"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to a single AI writing assistant (either Claude or ChatGPT) providing concise feedback." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Claude (Opus 4.6) or ChatGPT (GPT-5.2)" (p. 5 ✓) |
| ai_role | "ai_review" (p. 5 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Duo" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "Prolific crowdworkers" (p. 8 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["United States", "United Kingdom"] (p. 8 ✓) |
| n_arm | null (p. 5 ✓) |
| arm_description | "Access to both Claude and ChatGPT simultaneously, with complementary role specializations." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "Claude and ChatGPT" (p. 5 ✓) |
| ai_role | "ai_review" (p. 5 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 7 arm(s), 14 result row(s) (5 reference-arm rows, 14 marked main). Quotes found: 132/132.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Reported learning | full sample |  | reference | ✓ |  | 43 |  |  |  |  | text |
| T1 | T1 | C | Reported learning | full sample |  | main | ✓ |  | 70 |  |  |  |  | text |
| T1 | T2 | C | Reported learning | full sample |  | main | ✓ |  | 83 |  |  |  |  | text |
| T1 | T3 | C | Reported learning | full sample |  | main | ✓ |  | 79 |  |  |  |  | text |
| T2 | C2 |  | Combined essay quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T4 | C2 | Combined essay quality | full sample |  | main | ✓ |  |  |  | 0.332 |  | <. 0001 | text |
| T2 | T5 | C2 | Combined essay quality | full sample |  | main | ✓ |  |  |  | 0.234 |  | 0.0001 | text |
| T2 | T4 |  | Combined essay quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T5 | T4 | Combined essay quality | full sample |  | main | ✓ |  |  |  | 0.098 |  | 0.363 | text |
| T2 | C2 |  | Idea-level homogenization | full sample |  | reference | ✓ |  | 0.735 |  |  |  |  | text |
| T2 | T4 | C2 | Idea-level homogenization | full sample |  | main | ✓ |  | 0.748 |  |  |  | 0.033 | text |
| T2 | T5 | C2 | Idea-level homogenization | full sample |  | main | ✓ |  | 0.737 |  |  |  | 0.95 | text |
| T2 | T4 |  | Idea-level homogenization | full sample |  | reference | ✓ |  | 0.748 |  |  |  |  | text |
| T2 | T5 | T4 | Idea-level homogenization | full sample |  | main | ✓ |  | 0.737 |  |  |  | 0.065 | text |

### Checks: 2 failing, 24 warnings

- **fail** `tasks[1].results[6].effect:p_value` number_not_in_quote: p_value = 0.033 does not appear in its quote
- **fail** `tasks[1].results[9].effect:p_value` number_not_in_quote: p_value = 0.065 does not appear in its quote
- **warn** `tasks[1].results[7].effect:p_value` number_on_page_not_in_quote: p_value = 0.95 is on the cited page but not in the quote
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out1_ag_comp
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out1_ag_warm
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out1_ag_help
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on out1_ag_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out1_ag_comp
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out1_ag_warm
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out1_ag_help
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on out1_ag_trust
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on out1_ag_comp
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on out1_ag_warm
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on out1_ag_help
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on out1_ag_trust
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on out2_ag_warm
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on out2_ag_help
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on out2_ag_trust
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T4 vs C2 on out2_ag_comp
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on out2_ag_warm
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on out2_ag_help
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on out2_ag_trust
- **info** `estimands[T2]` grid_gap: task T2: no estimand for T5 vs C2 on out2_ag_comp
- **info** `estimates[E18_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E19_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[E20_1]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 7 of 7; outcomes 18 of 18
- estimands: 38 in both runs, 0 only here, 0 only in r2
- estimates: 9 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 51/56
- design cells over 0 runs and the primary: 71 agree, 5 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also not_stated (1)
- `tasks[0].arms[1].ai_role`: 'ai_as_counterpart' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[0].arms[3].ai_role`: 3 readings, no majority: ai_review (1), open_ended_assistance (1), other (1)
- `tasks[1].arms[1].ai_role`: 'ai_review' by 2 of 3 readings; also open_ended_assistance (1)
- `tasks[1].arms[2].ai_role`: 'ai_review' by 2 of 3 readings; also open_ended_assistance (1)
