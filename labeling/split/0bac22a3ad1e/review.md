# Split extraction, a trial — Who Thrives in Collaboration with AI? Dispositional and Cognitive Predictors of Human-AI Augmentation (0bac22a3ad1e)

Four passes run 2026-11-17 23:38 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 57,757 input and 100,289 output tokens, about $1.32. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Analytical tasks | Participants wrote a short report analyzing the causes of declining local traditional markets and proposing solutions. They completed the original task without AI, repeated it with AI, and also completed a novel analytical task with AI. | 219 university students in South Korea | p. 5 ✓ “The analytical task required participants to write a short report analyzing the causes of declining local traditional markets and proposing solutions to revitalize them” |
| T2 | Creative task | Participants developed a brief promotional proposal and an advertising tagline for a local-market festival, first without AI and then with AI. | 219 university students in South Korea | p. 5 ✓ “The creative task asked participants to develop a brief promotional proposal and an advertising tagline for a local-market festival” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2 | yes | no_ai_prior | Phase 1 (without AI) | No AI support | University students | 219 | p. 3 ✓ “A total of 219 university students (51% male; all Koreans) participated in this laboratory experiment” | p. 5 ✓ “In the first phase (Phase 1), participants completed two tasks independently (without access to gen AI tools): one analytical and one creative.” |
| T1 | T1, T2 |  |  | Phase 2 (with AI, repeated tasks) | Unrestricted access to chats with gen AI through the web browser on the original tasks | University students | 219 | p. 3 ✓ “A total of 219 university students (51% male; all Koreans) participated in this laboratory experiment” | p. 5 ✓ “In the second phase (Phase 2), participants performed the same tasks while granted unrestricted access to chats with gen AI through the web browser.” |
| T2 | T1 |  |  | Phase 2 (with AI, novel task) | Unrestricted access to chats with gen AI on a novel analytical-reasoning task | University students | 162 | p. 11 ✓ “One hundred and sixty-two participants completed this extended protocol.” | p. 11 ✓ “To disentangle genuine augmentation from mere practice, we introduced a novel analytical-reasoning task (Task 3) that participants encountered only in the AI-assisted phase” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Task efficiency (completion time) | minutes | down | performance | duration | productivity_time | worker | automatically recorded by the online platform | p. 6 ✓ “task efficiency was measured by the total completion time (in minutes) automatically recorded by the online platform for each task instance.” |
| O2 | Task quality (Hybrid score) | points | up | performance | rating | productivity_quality | output | average rubric score from human assessors and AI agents | p. 7 ✓ “the average rubric score from three human assessors was utilized along with the score assessed by the AI agent” |
| O3 | Task quality (Human score) | points | up | performance | rating | productivity_quality | output | average rubric score from three human assessors | p. 8 ✓ “we correlated each trait with three augmentation indicators derived from the analytical task: the Human score, the AI score, and the Human + AI score.” |
| O4 | Task quality (AI score) | points | up | performance | rating | productivity_quality | output | rubric score assessed by the AI agent | p. 8 ✓ “we correlated each trait with three augmentation indicators derived from the analytical task: the Human score, the AI score, and the Human + AI score.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | pre_vs_post |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample | p. 8 ✓ “Mean completion time fell from 28.8 minutes in the baseline phase to 26.9 minutes when participants were allowed to consult the agent” |
| E2 | T1 | T1 vs C | O2 | full sample |  | pre_vs_post |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample | p. 8 ✓ “Concomitantly, analytic performance improved from an average rubric score of 3.74 to 4.92” |
| E3 | T2 | T1 vs C | O1 | full sample |  | pre_vs_post |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample | p. 8 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes” |
| E4 | T2 | T1 vs C | O2 | full sample |  | pre_vs_post |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample | p. 8 ✓ “while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points” |
| E5 | T1 | T2 vs C | O1 | full sample |  | pre_vs_post |  |  | In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample | p. 11 ✓ “When Task 3 was tackled with AI assistance, mean completion time fell to 26.8 minutes, 1.87 minutes faster than the no-AI baseline of 28.7 minutes” |
| E6 | T1 | T2 vs C | O2 | full sample |  | pre_vs_post |  |  | In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample | p. 11 ✓ “Quality scores rose from 3.85 to 4.82, a gain of 0.97 points” |
| E7 | T1 | T2 vs T1 | O1 | full sample |  | other |  |  | In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 2 (with AI, repeated tasks) on Task efficiency (completion time), for full sample | p. 12 ✓ “Thus, no significant differences were observed in either completion time or output quality.” |
| E8 | T1 | T2 vs T1 | O2 | full sample |  | other |  |  | In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 2 (with AI, repeated tasks) on Task quality (Hybrid score), for full sample | p. 12 ✓ “Thus, no significant differences were observed in either completion time or output quality.” |
| E9 | T1 | T1 vs C | O3 | by Action Orientation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Action Orientation | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E10 | T1 | T1 vs C | O4 | by Action Orientation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Action Orientation | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E11 | T1 | T1 vs C | O2 | by Action Orientation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Action Orientation | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E12 | T1 | T1 vs C | O3 | by Leadership |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Leadership | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E13 | T1 | T1 vs C | O4 | by Leadership |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Leadership | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E14 | T1 | T1 vs C | O2 | by Leadership |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Leadership | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E15 | T1 | T1 vs C | O3 | by Understanding Others' Behavior |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Understanding Others' Behavior | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E16 | T1 | T1 vs C | O4 | by Understanding Others' Behavior |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Understanding Others' Behavior | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E17 | T1 | T1 vs C | O2 | by Understanding Others' Behavior |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Understanding Others' Behavior | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E18 | T1 | T1 vs C | O3 | by Perseverance |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Perseverance | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E19 | T1 | T1 vs C | O4 | by Perseverance |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Perseverance | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E20 | T1 | T1 vs C | O2 | by Perseverance |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Perseverance | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E21 | T1 | T1 vs C | O3 | by Humility |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Humility | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E22 | T1 | T1 vs C | O4 | by Humility |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Humility | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E23 | T1 | T1 vs C | O2 | by Humility |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Humility | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E24 | T1 | T1 vs C | O3 | by Social Boldness |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Social Boldness | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E25 | T1 | T1 vs C | O4 | by Social Boldness |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Social Boldness | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E26 | T1 | T1 vs C | O2 | by Social Boldness |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Social Boldness | p. 9 ✓ “Seven traits exceeded the preregistered effect-size threshold in at least two of the three metrics and were therefore retained as correlates of AIAC.” |
| E27 | T1 | T1 vs C | O3 | by Internal Locus of Control |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Internal Locus of Control | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E28 | T1 | T1 vs C | O4 | by Internal Locus of Control |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Internal Locus of Control | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E29 | T1 | T1 vs C | O2 | by Internal Locus of Control |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Internal Locus of Control | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E30 | T1 | T1 vs C | O3 | by Linguistic Comprehension |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Linguistic Comprehension | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E31 | T1 | T1 vs C | O4 | by Linguistic Comprehension |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Linguistic Comprehension | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E32 | T1 | T1 vs C | O2 | by Linguistic Comprehension |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Linguistic Comprehension | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E33 | T1 | T1 vs C | O3 | by Linguistic Reasoning |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Linguistic Reasoning | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E34 | T1 | T1 vs C | O4 | by Linguistic Reasoning |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Linguistic Reasoning | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E35 | T1 | T1 vs C | O2 | by Linguistic Reasoning |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Linguistic Reasoning | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E36 | T1 | T1 vs C | O3 | by Data Interpretation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Data Interpretation | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E37 | T1 | T1 vs C | O4 | by Data Interpretation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Data Interpretation | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E38 | T1 | T1 vs C | O2 | by Data Interpretation |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Data Interpretation | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E39 | T1 | T1 vs C | O3 | by Mathematical Creativity |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Mathematical Creativity | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E40 | T1 | T1 vs C | O4 | by Mathematical Creativity |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Mathematical Creativity | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E41 | T1 | T1 vs C | O2 | by Mathematical Creativity |  | interaction |  |  | In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Mathematical Creativity | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E42 | T2 | T1 vs C | O3 | by Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Action Orientation | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E43 | T2 | T1 vs C | O4 | by Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Action Orientation | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E44 | T2 | T1 vs C | O2 | by Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Action Orientation | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E45 | T2 | T1 vs C | O3 | by Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Cooperativeness | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E46 | T2 | T1 vs C | O4 | by Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Cooperativeness | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E47 | T2 | T1 vs C | O2 | by Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Cooperativeness | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E48 | T2 | T1 vs C | O3 | by Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Learning Agility | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E49 | T2 | T1 vs C | O4 | by Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Learning Agility | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E50 | T2 | T1 vs C | O2 | by Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Learning Agility | p. 9 ✓ “Four traits exceeded the threshold in at least two of the three metrics and were identified as correlates of AI-augmented creative thinking.” |
| E51 | T2 | T1 vs C | O3 | by Trustingness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Trustingness | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |
| E52 | T2 | T1 vs C | O4 | by Trustingness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Trustingness | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |
| E53 | T2 | T1 vs C | O2 | by Trustingness |  | interaction |  |  | In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Trustingness | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |

## b. The exhibits as printed

### Figure 1 (p. 18) — Figure 1.

Placeholder figure without data

### Numbers stated in the text

- p. 3 ✓ “We predetermined the sample size (N = 206), using G*Power 3.1 (Faul et al., 2009) to achieve 95% power to detect a small effect (f = .15) at α = .05 (two-tailed), based on standard assumptions for repeated-measures designs in social psychology research (Lakens, 2013).” — Pre-determined sample size and power
- p. 4 ✓ “Participants majored in science or engineering (51%), humanities or social sciences (47%), and arts (2%).” — Participant majors
- p. 4 ✓ “Seventy-nine percent are in their third or fourth years, and 21% in the first and second years.” — Participant academic years
- p. 4 ✓ “Fifty-five percent were enrolled at Seoul National University, Yonsei University, or Korea University; 23% at Sogang, Kyung Hee, Chung-Ang, Hankuk University of Foreign Studies, or the University of Seoul; 7% at Konkuk or Dongguk University; and 15% at other institutions .” — Participant universities
- p. 4 ✓ “A total of 219 participants signed up and all of them showed up in laboratory sessions.” — Final sample size and attendance
- p. 4 ✓ “The experimenter (who was blind to the study hypotheses) facilitated and monitored each session in person, typically overseeing groups of approximately 20 students at a time.” — Session group size
- p. 6 ✓ “Next, we rated task quality on both analytical and creative tasks using a 7-point Likert scale (analytical tasks: 1 = not at all analytical to 7 = highly analytical; creative tasks: 1 = not at all creative to 7 = highly creative).” — Rating scale for task quality
- p. 6 ✓ “For submissions generated in the AI-assisted phase, each prompting transcript was additionally evaluated on six binary criteria—explicit role assignment to the AI, statement of goals and constraints, provision of situational context, inclusion of clarifying examples, solicitation of critical feedback or refinements, and evidence of iterative extension beyond the AI’s initial answer—yielding a discrete prompt-quality score (0–6).” — Prompt quality rubric score scale
- p. 7 ✓ “Across the two report-writing tasks, the agents as a group showed high concordance with humans (mean r = .69–.75), comfortably above the .60 threshold usually considered strong inter-rater reliability (Claude 3.7 Sonnet displayed the highest agreement (Task 1 r = .75; Task 2 r = .78; Task 3 r = .84), while GPT-4o (r = .35–.39) and Gemini 2.0 (r = .23–.55) yielded moderate yet significant correlations.” — AI-human rater reliability for report writing tasks
- p. 7 ✓ “A parallel analysis of the prompt-quality rubric produced similarly strong AI–human agreement (GPT-4o r = .64; Claude-4 Sonnet Pro r = .66; Claude-4 Sonnet Max r = .56; overall mean r = .62).” — AI-human rater agreement for prompt quality
- p. 7 ✓ “This decision was justified by the strong and statistically significant human-AI correlations established in the reliability analysis (average r = .69–.75 for report quality; r ≈ .62 for prompt quality).” — Average inter-rater reliability justifications
- p. 8 ✓ “Mean completion time fell from 28.8 minutes in the baseline phase to 26.9 minutes when participants were allowed to consult the agent, a reduction of 1.9 minutes (t(218)=-5.939, p < .001).” — Completion time reduction in analytical task
- p. 8 ✓ “Concomitantly, analytic performance improved from an average rubric score of 3.74 to 4.92, yielding a mean increment of 1.18 points (t(218)=15.001, p < .001).” — Performance score improvement in analytical task
- p. 8 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes (-0.72 minutes, t(218)=-4.727, p < .001), while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points (t(218)=22.063, p < .001).” — Completion time and quality improvement in creative task
- p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” — Negative correlate for analytical task augmentation
- p. 9 ✓ “Internal Locus of Control emerged as the sole negative correlate (-.216, -.181), suggesting that individuals who attribute outcomes primarily to their own agency may invest less cognitive effort in exploiting external AI resources, thereby realizing smaller augmentation gains.” — Internal Locus of Control correlation
- p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” — Negative correlate for creative task
- p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” — Linguistic comprehension correlation
- p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” — Linguistic reasoning correlation
- p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” — Data interpretation correlation
- p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” — Mathematical creativity correlation
- p. 11 ✓ “When Task 3 was tackled with AI assistance, mean completion time fell to 26.8 minutes, 1.87 minutes faster than the no-AI baseline of 28.7 minutes (t(161)=-5.265, p < .001).” — Completion time for Task 3 with AI assistance
- p. 11 ✓ “Quality scores rose from 3.85 to 4.82, a gain of 0.97 points (t(161)=9.649, p < .001).” — Quality score improvement for Task 3
- p. 12 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster ( −2.2%, p = .127) but this difference was not statistically significant.” — AI-supported novel vs repeated task completion time
- p. 12 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” — AI-supported novel vs repeated task quality difference
- p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” — Overall performance and efficiency improvements from AI

## c. The estimates mapped to the estimands

### E1 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Raw difference |  | 28.8 |  |  | 26.9 |  | 219 | 1.9 | 1.9 | mean_difference | minutes |  |  |  | < .001 | t(218)=-5.939 |  | p. 8 ✓ “Mean completion time fell from 28.8 minutes in the baseline phase to 26.9 minutes when participants were allowed to consult the agent, a reduction of 1.9 minutes (t(218)=-5.939, p < .001).” |  |
| E1_supp | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 6.6% | 6.6 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why E1_main is the main estimate:* Main estimate presented in the text reporting the raw difference in completion time.

### E2 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Raw difference |  | 3.74 |  |  | 4.92 |  | 219 | 1.18 | 1.18 | mean_difference | points |  |  |  | < .001 | t(218)=15.001 |  | p. 8 ✓ “Concomitantly, analytic performance improved from an average rubric score of 3.74 to 4.92, yielding a mean increment of 1.18 points (t(218)=15.001, p < .001).” |  |
| E2_supp | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 31.7% | 31.7 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why E2_main is the main estimate:* Main estimate presented in the text reporting the raw difference in quality score.

### E3 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Raw difference |  | 19.2 |  |  | 18.5 |  | 219 | -0.72 | -0.72 | mean_difference | minutes |  |  |  | < .001 | t(218)=-4.727 |  | p. 8 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes (-0.72 minutes, t(218)=-4.727, p < .001), while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points (t(218)=22.063, p < .001).” |  |
| E3_supp | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 3.7% | 3.7 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why E3_main is the main estimate:* Main estimate presented in the text reporting the raw difference in completion time.

### E4 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Raw difference |  | 2.95 |  |  | 4.5 |  | 219 | 1.55 | 1.55 | mean_difference | points |  |  |  | < .001 | t(218)=22.063 |  | p. 8 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes (-0.72 minutes, t(218)=-4.727, p < .001), while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points (t(218)=22.063, p < .001).” |  |
| E4_supp | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 52.4% | 52.4 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why E4_main is the main estimate:* Main estimate presented in the text reporting the raw difference in creativity score.

### E5 — In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 1 (without AI) on Task efficiency (completion time), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | text | Raw difference |  | 28.7 |  |  | 26.8 |  | 162 | 1.87 | 1.87 | mean_difference | minutes |  |  |  | < .001 | t(161)=-5.265 |  | p. 11 ✓ “When Task 3 was tackled with AI assistance, mean completion time fell to 26.8 minutes, 1.87 minutes faster than the no-AI baseline of 28.7 minutes (t(161)=-5.265, p < .001).” |  |

*Why E5_main is the main estimate:* Main estimate presented in the text reporting the raw difference in completion time for the novel task.

### E6 — In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 1 (without AI) on Task quality (Hybrid score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | text | Raw difference |  | 3.85 |  |  | 4.82 |  | 162 | 0.97 | 0.97 | mean_difference | points |  |  |  | < .001 | t(161)=9.649 |  | p. 11 ✓ “Quality scores rose from 3.85 to 4.82, a gain of 0.97 points (t(161)=9.649, p < .001).” |  |

*Why E6_main is the main estimate:* Main estimate presented in the text reporting the raw difference in quality score for the novel task.

### E7 — In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 2 (with AI, repeated tasks) on Task efficiency (completion time), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | text | Raw difference |  | 27.4 |  |  |  |  | 162 | 0.59 | 0.59 | mean_difference | minutes |  |  | 0.127 |  |  |  | p. 12 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster ( −2.2%, p = .127) but this difference was not statistically significant.” |  |
| E7_supp | supporting | text | Percentage change |  | 27.4 |  |  |  |  | 162 | -2.2% | -2.2 | percent_change | percent |  |  | 0.127 |  |  |  | p. 12 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster ( −2.2%, p = .127) but this difference was not statistically significant.” |  |

*Why E7_main is the main estimate:* Main estimate presented in the text reporting the raw difference in completion time comparing novel and repeated AI tasks.

### E8 — In Analytical tasks, Phase 2 (with AI, novel task) versus Phase 2 (with AI, repeated tasks) on Task quality (Hybrid score), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | text | Raw difference |  |  |  |  |  |  | 162 | -0.09 | -0.09 | mean_difference | points |  |  | 0.236 |  |  |  | p. 12 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” |  |
| E8_supp | supporting | text | Percentage change |  |  |  |  |  |  | 162 | -1.8% | -1.8 | percent_change | percent |  |  | 0.236 |  |  |  | p. 12 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” |  |

*Why E8_main is the main estimate:* Main estimate presented in the text reporting the raw difference in quality score comparing novel and repeated AI tasks.

### E9 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Action Orientation

*No estimate mapped.*

### E10 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Action Orientation

*No estimate mapped.*

### E11 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Action Orientation

*No estimate mapped.*

### E12 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Leadership

*No estimate mapped.*

### E13 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Leadership

*No estimate mapped.*

### E14 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Leadership

*No estimate mapped.*

### E15 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Understanding Others' Behavior

*No estimate mapped.*

### E16 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Understanding Others' Behavior

*No estimate mapped.*

### E17 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Understanding Others' Behavior

*No estimate mapped.*

### E18 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Perseverance

*No estimate mapped.*

### E19 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Perseverance

*No estimate mapped.*

### E20 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Perseverance

*No estimate mapped.*

### E21 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Humility

*No estimate mapped.*

### E22 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Humility

*No estimate mapped.*

### E23 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Humility

*No estimate mapped.*

### E24 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Social Boldness

*No estimate mapped.*

### E25 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Social Boldness

*No estimate mapped.*

### E26 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Social Boldness

*No estimate mapped.*

### E27 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E27_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.216 | -0.216 | other |  |  |  | 0.001 |  |  |  | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |  |

*Why E27_main is the main estimate:* Main estimate of the correlation reported in the text.

### E28 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E28_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.119 | -0.119 | other |  |  |  | 0.078 |  |  |  | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |  |

*Why E28_main is the main estimate:* Main estimate of the correlation reported in the text.

### E29 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E29_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.181 | -0.181 | other |  |  |  | 0.007 |  |  |  | p. 9 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |  |

*Why E29_main is the main estimate:* Main estimate of the correlation reported in the text.

### E30 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E30_main | main | text | Correlation |  |  |  |  |  |  | 219 | .177 | 0.177 | other |  |  |  | 0.009 |  |  |  | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why E30_main is the main estimate:* Main estimate of the correlation reported in the text.

### E31 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | text | Correlation |  |  |  |  |  |  | 219 | .133 | 0.133 | other |  |  |  | 0.049 |  |  |  | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why E31_main is the main estimate:* Main estimate of the correlation reported in the text.

### E32 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_main | main | text | Correlation |  |  |  |  |  |  | 219 | .168 | 0.168 | other |  |  |  | 0.013 |  |  |  | p. 10 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why E32_main is the main estimate:* Main estimate of the correlation reported in the text.

### E33 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_main | main | text | Correlation |  |  |  |  |  |  | 219 | .144 | 0.144 | other |  |  |  | 0.033 |  |  |  | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why E33_main is the main estimate:* Main estimate of the correlation reported in the text.

### E34 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_main | main | text | Correlation |  |  |  |  |  |  | 219 | .130 | 0.13 | other |  |  |  | 0.054 |  |  |  | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why E34_main is the main estimate:* Main estimate of the correlation reported in the text.

### E35 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_main | main | text | Correlation |  |  |  |  |  |  | 219 | .148 | 0.148 | other |  |  |  | 0.029 |  |  |  | p. 10 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why E35_main is the main estimate:* Main estimate of the correlation reported in the text.

### E36 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_main | main | text | Correlation |  |  |  |  |  |  | 219 | .186 | 0.186 | other |  |  |  | 0.006 |  |  |  | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why E36_main is the main estimate:* Main estimate of the correlation reported in the text.

### E37 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_main | main | text | Correlation |  |  |  |  |  |  | 219 | .107 | 0.107 | other |  |  |  | 0.115 |  |  |  | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why E37_main is the main estimate:* Main estimate of the correlation reported in the text.

### E38 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E38_main | main | text | Correlation |  |  |  |  |  |  | 219 | .158 | 0.158 | other |  |  |  | 0.019 |  |  |  | p. 10 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why E38_main is the main estimate:* Main estimate of the correlation reported in the text.

### E39 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | text | Correlation |  |  |  |  |  |  | 219 | .138 | 0.138 | other |  |  |  | 0.042 |  |  |  | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why E39_main is the main estimate:* Main estimate of the correlation reported in the text.

### E40 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E40_main | main | text | Correlation |  |  |  |  |  |  | 219 | .072 | 0.072 | other |  |  |  | 0.287 |  |  |  | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why E40_main is the main estimate:* Main estimate of the correlation reported in the text.

### E41 — In Analytical tasks, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_main | main | text | Correlation |  |  |  |  |  |  | 219 | .114 | 0.114 | other |  |  |  | 0.094 |  |  |  | p. 10 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why E41_main is the main estimate:* Main estimate of the correlation reported in the text.

### E42 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Action Orientation

*No estimate mapped.*

### E43 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Action Orientation

*No estimate mapped.*

### E44 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Action Orientation

*No estimate mapped.*

### E45 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Cooperativeness

*No estimate mapped.*

### E46 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Cooperativeness

*No estimate mapped.*

### E47 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Cooperativeness

*No estimate mapped.*

### E48 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Learning Agility

*No estimate mapped.*

### E49 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Learning Agility

*No estimate mapped.*

### E50 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Learning Agility

*No estimate mapped.*

### E51 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Human score), for by Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E51_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.198 | -0.198 | other |  |  |  | 0.003 |  |  |  | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |  |

*Why E51_main is the main estimate:* Main estimate of the correlation reported in the text.

### E52 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (AI score), for by Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E52_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.056 | -0.056 | other |  |  |  | 0.408 |  |  |  | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |  |

*Why E52_main is the main estimate:* Main estimate of the correlation reported in the text.

### E53 — In Creative task, Phase 2 (with AI, repeated tasks) versus Phase 1 (without AI) on Task quality (Hybrid score), for by Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E53_main | main | text | Correlation |  |  |  |  |  |  | 219 | -.147 | -0.147 | other |  |  |  | 0.029 |  |  |  | p. 10 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029), which demonstrated inverse associations, particularly pronounced in the Human evaluation metric.” |  |

*Why E53_main is the main estimate:* Main estimate of the correlation reported in the text.

### Estimands without a number

- E9: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E10: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E11: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E12: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E13: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E14: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E15: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E16: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E17: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E18: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E19: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E20: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E21: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E22: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E23: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E24: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E25: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E26: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E42: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E43: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E44: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E45: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E46: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E47: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E48: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E49: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.
- E50: The correlation is stated in the full text but is missing from the extracted 'Numbers stated in the text' in Pass b.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "other" [proposed: within-subjects laboratory experiment] (p. 3 ✓) |
| identification_strategy | "pre_post" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 3 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 219 (p. 3 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Analytical tasks" |
| task_label | "problem_solving_reasoning" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Phase 1 (without AI)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "No AI support" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Phase 2 (with AI, repeated tasks)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "Unrestricted access to chats with gen AI through the web browser on the original tasks" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Phase 2 (with AI, novel task)" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 162 (p. 11 ✓) |
| arm_description | "Unrestricted access to chats with gen AI on a novel analytical-reasoning task" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Creative task" |
| task_label | "ideation" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Phase 1 (without AI)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "No AI support" (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Phase 2 (with AI, repeated tasks)" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "Unrestricted access to chats with gen AI through the web browser on the original tasks" (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

2 task(s), 5 arm(s), 56 result row(s) (24 reference-arm rows, 50 marked main). Quotes found: 170/170.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Task efficiency (completion time) | full sample |  | reference | ✓ |  | 28.8 |  |  |  |  | text |
| T1 | T1 | C | Task efficiency (completion time) | full sample |  | main | ✓ |  | 26.9 |  | 1.9 |  | < .001 | text |
| T1 | T1 | C | Task efficiency (completion time) | full sample |  | supporting |  |  |  |  | 6.6% |  |  | text |
| T1 | C |  | Task quality (Hybrid score) | full sample |  | reference | ✓ |  | 3.74 |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | full sample |  | main | ✓ |  | 4.92 |  | 1.18 |  | < .001 | text |
| T1 | T1 | C | Task quality (Hybrid score) | full sample |  | supporting |  |  |  |  | 31.7% |  |  | text |
| T1 | T2 | C | Task efficiency (completion time) | full sample |  | main | ✓ |  | 26.8 |  | 1.87 |  | < .001 | text |
| T1 | T2 | C | Task quality (Hybrid score) | full sample |  | main | ✓ |  | 4.82 |  | 0.97 |  | < .001 | text |
| T1 | T1 |  | Task efficiency (completion time) | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | text |
| T1 | T2 | T1 | Task efficiency (completion time) | full sample |  | main | ✓ |  |  |  | 0.59 |  | 0.127 | text |
| T1 | T2 | T1 | Task efficiency (completion time) | full sample |  | supporting |  |  |  |  | -2.2% |  | 0.127 | text |
| T1 | T1 |  | Task quality (Hybrid score) | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | T1 | Task quality (Hybrid score) | full sample |  | main | ✓ |  |  |  | -0.09 |  | 0.236 | text |
| T1 | T2 | T1 | Task quality (Hybrid score) | full sample |  | supporting |  |  |  |  | -1.8% |  | 0.236 | text |
| T1 | C |  | Task quality (Human score) | by Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Human score) | by Internal Locus of Control |  | main | ✓ |  |  |  | -.216 |  | 0.001 | text |
| T1 | C |  | Task quality (AI score) | by Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (AI score) | by Internal Locus of Control |  | main | ✓ |  |  |  | -.119 |  | 0.078 | text |
| T1 | C |  | Task quality (Hybrid score) | by Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | by Internal Locus of Control |  | main | ✓ |  |  |  | -.181 |  | 0.007 | text |
| T1 | C |  | Task quality (Human score) | by Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Human score) | by Linguistic Comprehension |  | main | ✓ |  |  |  | .177 |  | 0.009 | text |
| T1 | C |  | Task quality (AI score) | by Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (AI score) | by Linguistic Comprehension |  | main | ✓ |  |  |  | .133 |  | 0.049 | text |
| T1 | C |  | Task quality (Hybrid score) | by Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | by Linguistic Comprehension |  | main | ✓ |  |  |  | .168 |  | 0.013 | text |
| T1 | C |  | Task quality (Human score) | by Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Human score) | by Linguistic Reasoning |  | main | ✓ |  |  |  | .144 |  | 0.033 | text |
| T1 | C |  | Task quality (AI score) | by Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (AI score) | by Linguistic Reasoning |  | main | ✓ |  |  |  | .130 |  | 0.054 | text |
| T1 | C |  | Task quality (Hybrid score) | by Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | by Linguistic Reasoning |  | main | ✓ |  |  |  | .148 |  | 0.029 | text |
| T1 | C |  | Task quality (Human score) | by Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Human score) | by Data Interpretation |  | main | ✓ |  |  |  | .186 |  | 0.006 | text |
| T1 | C |  | Task quality (AI score) | by Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (AI score) | by Data Interpretation |  | main | ✓ |  |  |  | .107 |  | 0.115 | text |
| T1 | C |  | Task quality (Hybrid score) | by Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | by Data Interpretation |  | main | ✓ |  |  |  | .158 |  | 0.019 | text |
| T1 | C |  | Task quality (Human score) | by Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Human score) | by Mathematical Creativity |  | main | ✓ |  |  |  | .138 |  | 0.042 | text |
| T1 | C |  | Task quality (AI score) | by Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (AI score) | by Mathematical Creativity |  | main | ✓ |  |  |  | .072 |  | 0.287 | text |
| T1 | C |  | Task quality (Hybrid score) | by Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Task quality (Hybrid score) | by Mathematical Creativity |  | main | ✓ |  |  |  | .114 |  | 0.094 | text |
| T2 | C |  | Task efficiency (completion time) | full sample |  | reference | ✓ |  | 19.2 |  |  |  |  | text |
| T2 | T1 | C | Task efficiency (completion time) | full sample |  | main | ✓ |  | 18.5 |  | -0.72 |  | < .001 | text |
| T2 | T1 | C | Task efficiency (completion time) | full sample |  | supporting |  |  |  |  | 3.7% |  |  | text |
| T2 | C |  | Task quality (Hybrid score) | full sample |  | reference | ✓ |  | 2.95 |  |  |  |  | text |
| T2 | T1 | C | Task quality (Hybrid score) | full sample |  | main | ✓ |  | 4.5 |  | 1.55 |  | < .001 | text |
| T2 | T1 | C | Task quality (Hybrid score) | full sample |  | supporting |  |  |  |  | 52.4% |  |  | text |
| T2 | C |  | Task quality (Human score) | by Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Task quality (Human score) | by Trustingness |  | main | ✓ |  |  |  | -.198 |  | 0.003 | text |
| T2 | C |  | Task quality (AI score) | by Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Task quality (AI score) | by Trustingness |  | main | ✓ |  |  |  | -.056 |  | 0.408 | text |
| T2 | C |  | Task quality (Hybrid score) | by Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Task quality (Hybrid score) | by Trustingness |  | main | ✓ |  |  |  | -.147 |  | 0.029 | text |

### Checks: 3 failing, 31 warnings

- **fail** `tasks[0].arms[2].n_arm` number_not_in_quote: n_arm = 162 does not appear in its quote
- **fail** `tasks[0].results[1]` sign_disagrees: effect_value 1.9 has the opposite sign of mean difference -1.9
- **fail** `tasks[0].results[6]` sign_disagrees: effect_value 1.87 has the opposite sign of mean difference -2
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[6].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[10].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[12].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[33].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[35].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[39].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[41].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[43].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[4].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[9].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[11].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect_value` effect_vs_means: a raw difference of 0.97 but the means 4.82 vs 3.74 differ by 1.08
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 3 of 3; outcomes 4 of 4
- estimands: 53 in both runs, 0 only here, 0 only in r2
- estimates: 32 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 8/8, arms 40/40
- design cells over 0 runs and the primary: 62 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
