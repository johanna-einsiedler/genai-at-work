# Split extraction, a trial — Who Thrives in Collaboration with AI? Dispositional and Cognitive Predictors of Human-AI Augmentation (0bac22a3ad1e)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 56,228 input and 104,066 output tokens, about $1.36. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Analytical task (original) | Writing a short report analyzing the causes of declining local traditional markets and proposing solutions to revitalize them | University students in South Korea | p. 4 ✓ “The analytical task required participants to write a short report analyzing the causes of declining local traditional markets and proposing solutions to revitalize them” |
| T2 | Creative task | Developing a brief promotional proposal and an advertising tagline for a local-market festival | University students in South Korea | p. 4 ✓ “The creative task asked participants to develop a brief promotional proposal and an advertising tagline for a local-market festival” |
| T3 | Analytical task (novel) | An additional novel analytical-reasoning task encountered only in the AI-assisted phase to test learning effects | University students in South Korea | p. 10 ✓ “we introduced a novel analytical-reasoning task (Task 3) that participants encountered only in the AI-assisted phase” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_prior | Phase 1 (No AI baseline) | completed two tasks independently (without access to gen AI tools) | University students in South Korea | 219 | p. 3 ✓ “A total of 219 university students (51% male; all Koreans) participated in this laboratory experiment” | p. 4 ✓ “In the first phase (Phase 1), participants completed two tasks independently (without access to gen AI tools)” |
| C2 | T1, T2, T3 | yes | other | Phase 2 (Gen AI on original tasks) | granted unrestricted access to chats with gen AI through the web browser | University students in South Korea | 219 | p. 4 ✓ “A total of 219 participants signed up and all of them showed up in laboratory sessions.” | p. 4 ✓ “In the second phase (Phase 2), participants performed the same tasks while granted unrestricted access to chats with gen AI through the web browser.” |
| T1 | T3 |  |  | Phase 2 (Gen AI on novel task) | tackled with AI assistance | University students in South Korea | 162 | p. 10 ✓ “One hundred and sixty-two participants completed this extended protocol.” | p. 10 ✓ “introduced a novel analytical-reasoning task (Task 3) that participants encountered only in the AI-assisted phase” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Time | total completion time | minutes | down | performance | duration | productivity_time | worker | automatically recorded by the online platform for each task instance | p. 5 ✓ “task efficiency was measured by the total completion time (in minutes) automatically recorded by the online platform for each task instance.” |
| O_Qual_Hybrid | hybrid task quality score | 7-point Likert scale | up | performance | rating | productivity_quality | output | average rubric score from three human assessors was utilized along with the score assessed by the AI agent | p. 6 ✓ “all outcome metrics were generated through a hybrid evaluation procedure: the average rubric score from three human assessors was utilized along with the score assessed by the AI agent” |
| O_Qual_Human | human-rated task quality score | 7-point Likert scale | up | performance | rating | productivity_quality | output | average rubric score from three human assessors | p. 5 ✓ “rated task quality on both analytical and creative tasks using a 7-point Likert scale” |
| O_Qual_AI | AI-rated task quality score | 7-point Likert scale | up | performance | rating | productivity_quality | output | score assessed by the AI agent | p. 6 ✓ “score assessed by the AI agent, which operated on Claude AI(Report) or ChatGPT(AI Communication)” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_T1_Time | T1 | C2 vs C | O_Time | full sample |  | pre_vs_post |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on total completion time, for full sample | p. 7 ✓ “Mean completion time fell from 28.8 minutes in the baseline phase to 26.9 minutes when participants were allowed to consult the agent, a reduction of 1.9 minutes (t(218)=-5.939, p < .001).” |
| E_T1_Qual | T1 | C2 vs C | O_Qual_Hybrid | full sample |  | pre_vs_post |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample | p. 7 ✓ “Concomitantly, analytic performance improved from an average rubric score of 3.74 to 4.92, yielding a mean increment of 1.18 points (t(218)=15.001, p < .001).” |
| E_T2_Time | T2 | C2 vs C | O_Time | full sample |  | pre_vs_post |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on total completion time, for full sample | p. 7 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes (-0.72 minutes, t(218)=-4.727, p < .001)” |
| E_T2_Qual | T2 | C2 vs C | O_Qual_Hybrid | full sample |  | pre_vs_post |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample | p. 7 ✓ “while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points (t(218)=22.063, p < .001).” |
| E_T3_Time_vs_NoAI | T3 | T1 vs C | O_Time | full sample |  | pre_vs_post |  |  | In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 1 (No AI baseline) on total completion time, for full sample | p. 10 ✓ “When Task 3 was tackled with AI assistance, mean completion time fell to 26.8 minutes, 1.87 minutes faster than the no-AI baseline of 28.7 minutes (t(161)=-5.265, p < .001).” |
| E_T3_Qual_vs_NoAI | T3 | T1 vs C | O_Qual_Hybrid | full sample |  | pre_vs_post |  |  | In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample | p. 10 ✓ “Quality scores rose from 3.85 to 4.82, a gain of 0.97 points (t(161)=9.649, p < .001).” |
| E_T3_Time_vs_AI | T3 | T1 vs C2 | O_Time | full sample |  | other |  |  | In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 2 (Gen AI on original tasks) on total completion time, for full sample | p. 11 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster” |
| E_T3_Qual_vs_AI | T3 | T1 vs C2 | O_Qual_Hybrid | full sample |  | other |  |  | In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 2 (Gen AI on original tasks) on hybrid task quality score, for full sample | p. 11 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” |
| E_T1_Act_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Action Orientation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Action Orientation | p. 8 ✓ “The positive correlates included Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |
| E_T1_Act_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Action Orientation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Action Orientation | p. 8 ✓ “The positive correlates included Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |
| E_T1_Act_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Action Orientation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Action Orientation | p. 8 ✓ “The positive correlates included Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |
| E_T1_Lead_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Leadership |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Leadership | p. 8 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |
| E_T1_Lead_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Leadership |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Leadership | p. 8 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |
| E_T1_Lead_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Leadership |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Leadership | p. 8 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |
| E_T1_Und_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Understanding Others' Behavior |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Understanding Others' Behavior | p. 8 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |
| E_T1_Und_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Understanding Others' Behavior |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Understanding Others' Behavior | p. 8 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |
| E_T1_Und_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Understanding Others' Behavior |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Understanding Others' Behavior | p. 8 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |
| E_T1_Pers_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Perseverance |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Perseverance | p. 8 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |
| E_T1_Pers_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Perseverance |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Perseverance | p. 8 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |
| E_T1_Pers_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Perseverance |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Perseverance | p. 8 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |
| E_T1_Hum_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Humility |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Humility | p. 8 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |
| E_T1_Hum_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Humility |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Humility | p. 8 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |
| E_T1_Hum_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Humility |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Humility | p. 8 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |
| E_T1_Soc_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Social Boldness |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Social Boldness | p. 8 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |
| E_T1_Soc_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Social Boldness |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Social Boldness | p. 8 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |
| E_T1_Soc_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Social Boldness |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Social Boldness | p. 8 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |
| E_T1_Int_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Internal Locus of Control |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Internal Locus of Control | p. 8 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E_T1_Int_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Internal Locus of Control |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Internal Locus of Control | p. 8 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E_T1_Int_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Internal Locus of Control |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Internal Locus of Control | p. 8 ✓ “One negative correlate was identified: Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007), which showed inverse associations across the metrics.” |
| E_T1_LingC_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Linguistic Comprehension |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Linguistic Comprehension | p. 9 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E_T1_LingC_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Linguistic Comprehension |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Linguistic Comprehension | p. 9 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E_T1_LingC_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Linguistic Comprehension |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Linguistic Comprehension | p. 9 ✓ “Linguistic Comprehension, defined as grasping explicit and latent meanings in written text and integrating cooperative communication cues, correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |
| E_T1_LingR_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Linguistic Reasoning |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Linguistic Reasoning | p. 9 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E_T1_LingR_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Linguistic Reasoning |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Linguistic Reasoning | p. 9 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E_T1_LingR_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Linguistic Reasoning |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Linguistic Reasoning | p. 9 ✓ “Linguistic Reasoning, the ability to integrate textual information and engage in deductive reasoning to make optimal choices, showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |
| E_T1_Data_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Data Interpretation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Data Interpretation | p. 9 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E_T1_Data_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Data Interpretation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Data Interpretation | p. 9 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E_T1_Data_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Data Interpretation |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Data Interpretation | p. 9 ✓ “Data Interpretation, involving the ability to comprehend and analyze the meaning of numerical reports or information based on statistical knowledge, produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |
| E_T1_Math_Human | T1 | C2 vs C | O_Qual_Human | higher vs lower Mathematical Creativity |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Mathematical Creativity | p. 9 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E_T1_Math_AI | T1 | C2 vs C | O_Qual_AI | higher vs lower Mathematical Creativity |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Mathematical Creativity | p. 9 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E_T1_Math_Hybrid | T1 | C2 vs C | O_Qual_Hybrid | higher vs lower Mathematical Creativity |  | interaction |  |  | In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Mathematical Creativity | p. 9 ✓ “Mathematical Creativity, the structure and solve creative problems by utilizing mathematical principals or formula, yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |
| E_T2_Act_Human | T2 | C2 vs C | O_Qual_Human | higher vs lower Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Action Orientation | p. 9 ✓ “Three positive correlates were identified: Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |
| E_T2_Act_AI | T2 | C2 vs C | O_Qual_AI | higher vs lower Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Action Orientation | p. 9 ✓ “Three positive correlates were identified: Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |
| E_T2_Act_Hybrid | T2 | C2 vs C | O_Qual_Hybrid | higher vs lower Action Orientation |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Action Orientation | p. 9 ✓ “Three positive correlates were identified: Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |
| E_T2_Coop_Human | T2 | C2 vs C | O_Qual_Human | higher vs lower Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Cooperativeness | p. 9 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |
| E_T2_Coop_AI | T2 | C2 vs C | O_Qual_AI | higher vs lower Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Cooperativeness | p. 9 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |
| E_T2_Coop_Hybrid | T2 | C2 vs C | O_Qual_Hybrid | higher vs lower Cooperativeness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Cooperativeness | p. 9 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |
| E_T2_Learn_Human | T2 | C2 vs C | O_Qual_Human | higher vs lower Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Learning Agility | p. 9 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |
| E_T2_Learn_AI | T2 | C2 vs C | O_Qual_AI | higher vs lower Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Learning Agility | p. 9 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |
| E_T2_Learn_Hybrid | T2 | C2 vs C | O_Qual_Hybrid | higher vs lower Learning Agility |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Learning Agility | p. 9 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |
| E_T2_Trust_Human | T2 | C2 vs C | O_Qual_Human | higher vs lower Trustingness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Trustingness | p. 9 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |
| E_T2_Trust_AI | T2 | C2 vs C | O_Qual_AI | higher vs lower Trustingness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Trustingness | p. 9 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |
| E_T2_Trust_Hybrid | T2 | C2 vs C | O_Qual_Hybrid | higher vs lower Trustingness |  | interaction |  |  | In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Trustingness | p. 9 ✓ “One negative correlate was identified: Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |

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

### E_T1_Time — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on total completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Time_raw | main | text | Difference in means |  | 28.8 |  |  | 26.9 |  | 219 | 1.9 | 1.9 | mean_difference | minutes |  |  |  | < .001 | -5.939 |  | p. 8 ✓ “Mean completion time fell from 28.8 minutes in the baseline phase to 26.9 minutes when participants were allowed to consult the agent, a reduction of 1.9 minutes (t(218)=-5.939, p < .001).” |  |
| est_T1_Time_pct | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 6.6 | 6.6 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why est_T1_Time_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T1_Qual — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Qual_raw | main | text | Difference in means |  | 3.74 |  |  | 4.92 |  | 219 | 1.18 | 1.18 | mean_difference | points |  |  |  | < .001 | 15.001 |  | p. 8 ✓ “Concomitantly, analytic performance improved from an average rubric score of 3.74 to 4.92, yielding a mean increment of 1.18 points (t(218)=15.001, p < .001).” |  |
| est_T1_Qual_pct | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 31.7 | 31.7 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why est_T1_Qual_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T2_Time — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on total completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Time_raw | main | text | Difference in means |  | 19.2 |  |  | 18.5 |  | 219 | -0.72 | -0.72 | mean_difference | minutes |  |  |  | < .001 | -4.727 |  | p. 8 ✓ “Average execution time declined from 19.2 minutes to 18.5 minutes (-0.72 minutes, t(218)=-4.727, p < .001)...” |  |
| est_T2_Time_pct | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 3.7 | 3.7 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why est_T2_Time_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T2_Qual — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Qual_raw | main | text | Difference in means |  | 2.95 |  |  | 4.5 |  | 219 | 1.55 | 1.55 | mean_difference | points |  |  |  | < .001 | 22.063 |  | p. 8 ✓ “...while the creativity score rose sharply from 2.95 to 4.50, a gain of 1.55 points (t(218)=22.063, p < .001).” |  |
| est_T2_Qual_pct | supporting | text | Percentage change |  |  |  |  |  |  | 219 | 52.4 | 52.4 | percent_change | percent |  |  |  |  |  |  | p. 12 ✓ “In our experiment with 219 university students, AI support resulted in 31.7% performance improvement in analytical thinking tasks and 52.4% improvement in creative thinking tasks, while reducing completion times by 6.6% and 3.7%, respectively.” |  |

*Why est_T2_Qual_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T3_Time_vs_NoAI — In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 1 (No AI baseline) on total completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_NoAI_raw | main | text | Difference in means |  | 28.7 |  |  | 26.8 |  | 162 | 1.87 | 1.87 | mean_difference | minutes |  |  |  | < .001 | -5.265 |  | p. 11 ✓ “When Task 3 was tackled with AI assistance, mean completion time fell to 26.8 minutes, 1.87 minutes faster than the no-AI baseline of 28.7 minutes (t(161)=-5.265, p < .001).” |  |

*Why est_T3_Time_NoAI_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T3_Qual_vs_NoAI — In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 1 (No AI baseline) on hybrid task quality score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Qual_NoAI_raw | main | text | Difference in means |  | 3.85 |  |  | 4.82 |  | 162 | 0.97 | 0.97 | mean_difference | points |  |  |  | < .001 | 9.649 |  | p. 11 ✓ “Quality scores rose from 3.85 to 4.82, a gain of 0.97 points (t(161)=9.649, p < .001).” |  |

*Why est_T3_Qual_NoAI_raw is the main estimate:* Primary result reported in the text for this estimand.

### E_T3_Time_vs_AI — In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 2 (Gen AI on original tasks) on total completion time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Time_AI_raw_p12 | main | text | Difference in means |  | 27.4 |  |  |  |  | 162 | 0.59 | 0.59 | mean_difference | minutes |  |  |  | .127 |  |  | p. 12 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster ( −2.2%, p = .127) but this difference was not statistically significant.” |  |
| est_T3_Time_AI_pct_p12 | supporting | text | Percentage change |  | 27.4 |  |  |  |  | 162 | −2.2 | -2.2 | percent_change | percent |  |  |  | .127 |  |  | p. 12 ✓ “Relative to the repeated AI-supported attempt on the original task (mean = 27.4 minutes; score = 4.91), the novel Task 2 was completed slightly 0.59 minutes faster ( −2.2%, p = .127) but this difference was not statistically significant.” |  |
| est_T3_Time_AI_raw_p11 | robustness | text | Difference in means |  | 26.8 |  |  |  |  | 162 | 0.59 | 0.59 | mean_difference | minutes |  |  |  | .01 |  |  | p. 11 ✓ “supported attempt on the original task (mean = 26.8 minutes; score = 4.82), the novel Task 2 was completed 0.59 minutes faster (-2.2 %, p = .01)” |  |
| est_T3_Time_AI_pct_p11 | robustness | text | Percentage change |  | 26.8 |  |  |  |  | 162 | -2.2 | -2.2 | percent_change | percent |  |  |  | .01 |  |  | p. 11 ✓ “supported attempt on the original task (mean = 26.8 minutes; score = 4.82), the novel Task 2 was completed 0.59 minutes faster (-2.2 %, p = .01)” |  |

*Why est_T3_Time_AI_raw_p12 is the main estimate:* Primary result reported in the final version of the paragraph on page 12.

### E_T3_Qual_vs_AI — In Analytical task (novel), Phase 2 (Gen AI on novel task) versus Phase 2 (Gen AI on original tasks) on hybrid task quality score, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_Qual_AI_raw_p12 | main | text | Difference in means |  | 4.91 |  |  |  |  | 162 | −0.09 | -0.09 | mean_difference | points |  |  |  | .236 |  |  | p. 12 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” |  |
| est_T3_Qual_AI_pct_p12 | supporting | text | Percentage change |  | 4.91 |  |  |  |  | 162 | −1.8 | -1.8 | percent_change | percent |  |  |  | .236 |  |  | p. 12 ✓ “Similarly, the quality difference was negligible (−0.09 points, −1.8%, p = .236).” |  |
| est_T3_Qual_AI_raw_p11 | robustness | text | Difference in means |  | 4.82 |  |  |  |  | 162 | -0.09 | -0.09 | mean_difference | points |  |  |  | .236 |  |  | p. 11 ✓ “yielded only a marginal, non-significant increase in quality (-0.09 points, -1.8 %, p = .236).” |  |
| est_T3_Qual_AI_pct_p11 | robustness | text | Percentage change |  | 4.82 |  |  |  |  | 162 | -1.8 | -1.8 | percent_change | percent |  |  |  | .236 |  |  | p. 11 ✓ “yielded only a marginal, non-significant increase in quality (-0.09 points, -1.8 %, p = .236).” |  |

*Why est_T3_Qual_AI_raw_p12 is the main estimate:* Primary result reported in the final version of the paragraph on page 12.

### E_T1_Act_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Act_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .194 | 0.194 | other | correlation |  |  |  | .004 |  |  | p. 9 ✓ “Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T1_Act_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Act_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Act_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .199 | 0.199 | other | correlation |  |  |  | .003 |  |  | p. 9 ✓ “Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T1_Act_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Act_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Act_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .212 | 0.212 | other | correlation |  |  |  | .002 |  |  | p. 9 ✓ “Action Orientation (r = .194, p = .004; r = .199, p = .003; r = .212, p = .002 for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T1_Act_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Lead_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Leadership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Lead_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .176 | 0.176 | other | correlation |  |  |  | .009 |  |  | p. 9 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |  |

*Why est_T1_Lead_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Lead_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Leadership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Lead_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .138 | 0.138 | other | correlation |  |  |  | .041 |  |  | p. 9 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |  |

*Why est_T1_Lead_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Lead_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Leadership

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Lead_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .169 | 0.169 | other | correlation |  |  |  | .012 |  |  | p. 9 ✓ “Leadership (r = .176, p = .009; r = .138, p = .041; r = .169, p = .012)” |  |

*Why est_T1_Lead_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Und_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Understanding Others' Behavior

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Und_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .161 | 0.161 | other | correlation |  |  |  | .017 |  |  | p. 9 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |  |

*Why est_T1_Und_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Und_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Understanding Others' Behavior

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Und_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .132 | 0.132 | other | correlation |  |  |  | .050 |  |  | p. 9 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |  |

*Why est_T1_Und_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Und_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Understanding Others' Behavior

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Und_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .158 | 0.158 | other | correlation |  |  |  | .019 |  |  | p. 9 ✓ “Understanding Others' Behavior (r = .161, p = .017; r = .132, p = .050; r = .158, p = .019)” |  |

*Why est_T1_Und_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Pers_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Perseverance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Pers_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .125 | 0.125 | other | correlation |  |  |  | .064 |  |  | p. 9 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |  |

*Why est_T1_Pers_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Pers_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Perseverance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Pers_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .162 | 0.162 | other | correlation |  |  |  | .017 |  |  | p. 9 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |  |

*Why est_T1_Pers_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Pers_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Perseverance

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Pers_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .154 | 0.154 | other | correlation |  |  |  | .022 |  |  | p. 9 ✓ “Perseverance (r = .125, p = .064; r = .162, p = .017; r = .154, p = .022)” |  |

*Why est_T1_Pers_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Hum_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Humility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Hum_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .152 | 0.152 | other | correlation |  |  |  | .024 |  |  | p. 9 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |  |

*Why est_T1_Hum_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Hum_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Humility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Hum_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .106 | 0.106 | other | correlation |  |  |  | .119 |  |  | p. 9 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |  |

*Why est_T1_Hum_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Hum_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Humility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Hum_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .139 | 0.139 | other | correlation |  |  |  | .040 |  |  | p. 9 ✓ “Humility (r = .152, p = .024; r = .106, p = .119; r = .139, p = .040)” |  |

*Why est_T1_Hum_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Soc_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Social Boldness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Soc_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .158 | 0.158 | other | correlation |  |  |  | .019 |  |  | p. 9 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |  |

*Why est_T1_Soc_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Soc_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Social Boldness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Soc_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .132 | 0.132 | other | correlation |  |  |  | .051 |  |  | p. 9 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |  |

*Why est_T1_Soc_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Soc_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Social Boldness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Soc_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .157 | 0.157 | other | correlation |  |  |  | .020 |  |  | p. 9 ✓ “Social Boldness (r = .158, p = .019; r = .132, p = .051; r = .157, p = .020)” |  |

*Why est_T1_Soc_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Int_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Int_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.216 | -0.216 | other | correlation |  |  |  | .001 |  |  | p. 9 ✓ “Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007)” |  |

*Why est_T1_Int_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Int_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Int_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.119 | -0.119 | other | correlation |  |  |  | .078 |  |  | p. 9 ✓ “Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007)” |  |

*Why est_T1_Int_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Int_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Internal Locus of Control

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Int_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.181 | -0.181 | other | correlation |  |  |  | .007 |  |  | p. 9 ✓ “Internal Locus of Control (r = -.216, p = .001; r = -.119, p = .078; r = -.181, p = .007)” |  |

*Why est_T1_Int_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_LingC_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingC_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .177 | 0.177 | other | correlation |  |  |  | .009 |  |  | p. 10 ✓ “Linguistic Comprehension... correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why est_T1_LingC_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_LingC_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingC_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .133 | 0.133 | other | correlation |  |  |  | .049 |  |  | p. 10 ✓ “Linguistic Comprehension... correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why est_T1_LingC_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_LingC_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Linguistic Comprehension

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingC_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .168 | 0.168 | other | correlation |  |  |  | .013 |  |  | p. 10 ✓ “Linguistic Comprehension... correlated r = .177 (p = .009) with the Human score, .133 (p = .049) with AI score, and .168 (p = .013) with the Human + AI score.” |  |

*Why est_T1_LingC_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_LingR_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingR_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .144 | 0.144 | other | correlation |  |  |  | .033 |  |  | p. 10 ✓ “Linguistic Reasoning... showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why est_T1_LingR_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_LingR_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingR_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .130 | 0.13 | other | correlation |  |  |  | .054 |  |  | p. 10 ✓ “Linguistic Reasoning... showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why est_T1_LingR_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_LingR_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Linguistic Reasoning

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_LingR_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .148 | 0.148 | other | correlation |  |  |  | .029 |  |  | p. 10 ✓ “Linguistic Reasoning... showed correlation of .144 (p = .033), .130 (p = .054), and .148 (p = .029), respectively.” |  |

*Why est_T1_LingR_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Data_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Data_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .186 | 0.186 | other | correlation |  |  |  | .006 |  |  | p. 10 ✓ “Data Interpretation... produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why est_T1_Data_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Data_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Data_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .107 | 0.107 | other | correlation |  |  |  | .115 |  |  | p. 10 ✓ “Data Interpretation... produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why est_T1_Data_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Data_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Data Interpretation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Data_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .158 | 0.158 | other | correlation |  |  |  | .019 |  |  | p. 10 ✓ “Data Interpretation... produced correlations of .186 (p = .006), .107 (p = .115), and .158 (p = .019).” |  |

*Why est_T1_Data_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T1_Math_Human — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Math_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .138 | 0.138 | other | correlation |  |  |  | .042 |  |  | p. 10 ✓ “Mathematical Creativity... yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why est_T1_Math_Human is the main estimate:* Primary correlation reported in the text.

### E_T1_Math_AI — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Math_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .072 | 0.072 | other | correlation |  |  |  | .287 |  |  | p. 10 ✓ “Mathematical Creativity... yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why est_T1_Math_AI is the main estimate:* Primary correlation reported in the text.

### E_T1_Math_Hybrid — In Analytical task (original), Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Mathematical Creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_Math_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .114 | 0.114 | other | correlation |  |  |  | .094 |  |  | p. 10 ✓ “Mathematical Creativity... yielded values of .138 (p = .042), .072 (p = .287), and .114 (p = .094).” |  |

*Why est_T1_Math_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T2_Act_Human — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Act_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .110 | 0.11 | other | correlation |  |  |  | .105 |  |  | p. 10 ✓ “Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T2_Act_Human is the main estimate:* Primary correlation reported in the text.

### E_T2_Act_AI — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Act_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .152 | 0.152 | other | correlation |  |  |  | .025 |  |  | p. 10 ✓ “Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T2_Act_AI is the main estimate:* Primary correlation reported in the text.

### E_T2_Act_Hybrid — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Action Orientation

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Act_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .146 | 0.146 | other | correlation |  |  |  | .030 |  |  | p. 10 ✓ “Action Orientation (r = .110, p = .105; r = .152, p = .025; r = .146, p = .030. for Human, AI, and Human + AI scores, respectively)” |  |

*Why est_T2_Act_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T2_Coop_Human — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Cooperativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Coop_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .169 | 0.169 | other | correlation |  |  |  | .012 |  |  | p. 10 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |  |

*Why est_T2_Coop_Human is the main estimate:* Primary correlation reported in the text.

### E_T2_Coop_AI — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Cooperativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Coop_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .113 | 0.113 | other | correlation |  |  |  | .096 |  |  | p. 10 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |  |

*Why est_T2_Coop_AI is the main estimate:* Primary correlation reported in the text.

### E_T2_Coop_Hybrid — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Cooperativeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Coop_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .161 | 0.161 | other | correlation |  |  |  | .017 |  |  | p. 10 ✓ “Cooperativeness r = .169, p = .012; r = .113, p = .096; r = .161, p = .017)” |  |

*Why est_T2_Coop_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T2_Learn_Human — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Learning Agility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Learn_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .172 | 0.172 | other | correlation |  |  |  | .011 |  |  | p. 10 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |  |

*Why est_T2_Learn_Human is the main estimate:* Primary correlation reported in the text.

### E_T2_Learn_AI — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Learning Agility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Learn_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .088 | 0.088 | other | correlation |  |  |  | .193 |  |  | p. 10 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |  |

*Why est_T2_Learn_AI is the main estimate:* Primary correlation reported in the text.

### E_T2_Learn_Hybrid — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Learning Agility

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Learn_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | .150 | 0.15 | other | correlation |  |  |  | .027 |  |  | p. 10 ✓ “Learning Agility (r = .172, p = .011; r = .088, p = .193; r = .150, p = .027)” |  |

*Why est_T2_Learn_Hybrid is the main estimate:* Primary correlation reported in the text.

### E_T2_Trust_Human — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on human-rated task quality score, for higher vs lower Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Trust_Human | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.198 | -0.198 | other | correlation |  |  |  | .003 |  |  | p. 10 ✓ “Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |  |

*Why est_T2_Trust_Human is the main estimate:* Primary correlation reported in the text.

### E_T2_Trust_AI — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on AI-rated task quality score, for higher vs lower Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Trust_AI | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.056 | -0.056 | other | correlation |  |  |  | .408 |  |  | p. 10 ✓ “Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |  |

*Why est_T2_Trust_AI is the main estimate:* Primary correlation reported in the text.

### E_T2_Trust_Hybrid — In Creative task, Phase 2 (Gen AI on original tasks) versus Phase 1 (No AI baseline) on hybrid task quality score, for higher vs lower Trustingness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_Trust_Hybrid | main | text | Pearson correlation |  |  |  |  |  |  | 219 | -.147 | -0.147 | other | correlation |  |  |  | .029 |  |  | p. 10 ✓ “Trustingness (r = -.198, p = .003; r = -.056, p = .408; r = -.147, p = .029)” |  |

*Why est_T2_Trust_Hybrid is the main estimate:* Primary correlation reported in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "quasi_experiment" (p. 3 ✓) |
| identification_strategy | "pre_post" (p. 3 ✓) |
| experimental_design | "within_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 3 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 219 (p. 3 ✓) |
| preregistered | "yes" (p. 9 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 4 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Within-subjects design where all participants did the tasks without AI first, then with AI." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Writing a short report analyzing the causes of declining local traditional markets" |
| task_label | "analytical_problem_solving" (p. 5 ✓) |
| soc_major_group | "13" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Phase 1 (No AI baseline)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "completed two tasks independently (without access to gen AI tools)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Phase 2 (Gen AI on original tasks)" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 4 ✓) |
| arm_description | "granted unrestricted access to chats with gen AI through the web browser" (p. 4 ✓) |
| arm_notes | "Treated as a reference arm per user instruction." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Developing a brief promotional proposal and an advertising tagline" |
| task_label | "thinking_creatively" (p. 5 ✓) |
| soc_major_group | "27" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Phase 1 (No AI baseline)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "completed two tasks independently (without access to gen AI tools)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Phase 2 (Gen AI on original tasks)" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 4 ✓) |
| arm_description | "granted unrestricted access to chats with gen AI through the web browser" (p. 4 ✓) |
| arm_notes | "Treated as a reference arm per user instruction." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Additional novel analytical-reasoning task" |
| task_label | "analytical_problem_solving" (p. 11 ✓) |
| soc_major_group | "13" (p. 11 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Phase 1 (No AI baseline)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 3 ✓) |
| arm_description | "completed two tasks independently (without access to gen AI tools)" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Phase 2 (Gen AI on original tasks)" |
| is_baseline | true |
| control_type | "other" (p. 4 ✓) |
| sample_population | "university students" (p. 3 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 219 (p. 4 ✓) |
| arm_description | "granted unrestricted access to chats with gen AI through the web browser" (p. 4 ✓) |
| arm_notes | "Treated as a reference arm per user instruction." |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Phase 2 (Gen AI on novel task)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "participants" (p. 11 ✓) |
| sample_population_type | "students" (p. 3 ✓) |
| sample_expertise | "novice" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["South Korea"] (p. 3 ✓) |
| n_arm | 162 (p. 10 ✓) |
| arm_description | "tackled with AI assistance" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

3 task(s), 7 arm(s), 116 result row(s) (53 reference-arm rows, 106 marked main). Quotes found: 294/294.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | total completion time | full sample |  | reference | ✓ |  | 28.8 |  |  |  |  | text |
| T1 | C2 | C | total completion time | full sample |  | main | ✓ |  | 26.9 |  | 1.9 |  | < .001 | text |
| T1 | C2 | C | total completion time | full sample |  | supporting |  |  |  |  | 6.6 |  |  | text |
| T1 | C |  | hybrid task quality score | full sample |  | reference | ✓ |  | 3.74 |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | full sample |  | main | ✓ |  | 4.92 |  | 1.18 |  | < .001 | text |
| T1 | C2 | C | hybrid task quality score | full sample |  | supporting |  |  |  |  | 31.7 |  |  | text |
| T1 | C |  | human-rated task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .194 |  | .004 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .199 |  | .003 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .212 |  | .002 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Leadership |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Leadership |  | main | ✓ |  |  |  | .176 |  | .009 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Leadership |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Leadership |  | main | ✓ |  |  |  | .138 |  | .041 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Leadership |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Leadership |  | main | ✓ |  |  |  | .169 |  | .012 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Understanding Others' Behavior |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Understanding Others' Behavior |  | main | ✓ |  |  |  | .161 |  | .017 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Understanding Others' Behavior |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Understanding Others' Behavior |  | main | ✓ |  |  |  | .132 |  | .050 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Understanding Others' Behavior |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Understanding Others' Behavior |  | main | ✓ |  |  |  | .158 |  | .019 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Perseverance |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Perseverance |  | main | ✓ |  |  |  | .125 |  | .064 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Perseverance |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Perseverance |  | main | ✓ |  |  |  | .162 |  | .017 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Perseverance |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Perseverance |  | main | ✓ |  |  |  | .154 |  | .022 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Humility |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Humility |  | main | ✓ |  |  |  | .152 |  | .024 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Humility |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Humility |  | main | ✓ |  |  |  | .106 |  | .119 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Humility |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Humility |  | main | ✓ |  |  |  | .139 |  | .040 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Social Boldness |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Social Boldness |  | main | ✓ |  |  |  | .158 |  | .019 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Social Boldness |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Social Boldness |  | main | ✓ |  |  |  | .132 |  | .051 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Social Boldness |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Social Boldness |  | main | ✓ |  |  |  | .157 |  | .020 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Internal Locus of Control |  | main | ✓ |  |  |  | -.216 |  | .001 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Internal Locus of Control |  | main | ✓ |  |  |  | -.119 |  | .078 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Internal Locus of Control |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Internal Locus of Control |  | main | ✓ |  |  |  | -.181 |  | .007 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Linguistic Comprehension |  | main | ✓ |  |  |  | .177 |  | .009 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Linguistic Comprehension |  | main | ✓ |  |  |  | .133 |  | .049 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Linguistic Comprehension |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Linguistic Comprehension |  | main | ✓ |  |  |  | .168 |  | .013 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Linguistic Reasoning |  | main | ✓ |  |  |  | .144 |  | .033 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Linguistic Reasoning |  | main | ✓ |  |  |  | .130 |  | .054 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Linguistic Reasoning |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Linguistic Reasoning |  | main | ✓ |  |  |  | .148 |  | .029 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Data Interpretation |  | main | ✓ |  |  |  | .186 |  | .006 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Data Interpretation |  | main | ✓ |  |  |  | .107 |  | .115 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Data Interpretation |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Data Interpretation |  | main | ✓ |  |  |  | .158 |  | .019 | text |
| T1 | C |  | human-rated task quality score | higher vs lower Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | human-rated task quality score | higher vs lower Mathematical Creativity |  | main | ✓ |  |  |  | .138 |  | .042 | text |
| T1 | C |  | AI-rated task quality score | higher vs lower Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | AI-rated task quality score | higher vs lower Mathematical Creativity |  | main | ✓ |  |  |  | .072 |  | .287 | text |
| T1 | C |  | hybrid task quality score | higher vs lower Mathematical Creativity |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C2 | C | hybrid task quality score | higher vs lower Mathematical Creativity |  | main | ✓ |  |  |  | .114 |  | .094 | text |
| T2 | C |  | total completion time | full sample |  | reference | ✓ |  | 19.2 |  |  |  |  | text |
| T2 | C2 | C | total completion time | full sample |  | main | ✓ |  | 18.5 |  | -0.72 |  | < .001 | text |
| T2 | C2 | C | total completion time | full sample |  | supporting |  |  |  |  | 3.7 |  |  | text |
| T2 | C |  | hybrid task quality score | full sample |  | reference | ✓ |  | 2.95 |  |  |  |  | text |
| T2 | C2 | C | hybrid task quality score | full sample |  | main | ✓ |  | 4.5 |  | 1.55 |  | < .001 | text |
| T2 | C2 | C | hybrid task quality score | full sample |  | supporting |  |  |  |  | 52.4 |  |  | text |
| T2 | C |  | human-rated task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | human-rated task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .110 |  | .105 | text |
| T2 | C |  | AI-rated task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | AI-rated task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .152 |  | .025 | text |
| T2 | C |  | hybrid task quality score | higher vs lower Action Orientation |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | hybrid task quality score | higher vs lower Action Orientation |  | main | ✓ |  |  |  | .146 |  | .030 | text |
| T2 | C |  | human-rated task quality score | higher vs lower Cooperativeness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | human-rated task quality score | higher vs lower Cooperativeness |  | main | ✓ |  |  |  | .169 |  | .012 | text |
| T2 | C |  | AI-rated task quality score | higher vs lower Cooperativeness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | AI-rated task quality score | higher vs lower Cooperativeness |  | main | ✓ |  |  |  | .113 |  | .096 | text |
| T2 | C |  | hybrid task quality score | higher vs lower Cooperativeness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | hybrid task quality score | higher vs lower Cooperativeness |  | main | ✓ |  |  |  | .161 |  | .017 | text |
| T2 | C |  | human-rated task quality score | higher vs lower Learning Agility |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | human-rated task quality score | higher vs lower Learning Agility |  | main | ✓ |  |  |  | .172 |  | .011 | text |
| T2 | C |  | AI-rated task quality score | higher vs lower Learning Agility |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | AI-rated task quality score | higher vs lower Learning Agility |  | main | ✓ |  |  |  | .088 |  | .193 | text |
| T2 | C |  | hybrid task quality score | higher vs lower Learning Agility |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | hybrid task quality score | higher vs lower Learning Agility |  | main | ✓ |  |  |  | .150 |  | .027 | text |
| T2 | C |  | human-rated task quality score | higher vs lower Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | human-rated task quality score | higher vs lower Trustingness |  | main | ✓ |  |  |  | -.198 |  | .003 | text |
| T2 | C |  | AI-rated task quality score | higher vs lower Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | AI-rated task quality score | higher vs lower Trustingness |  | main | ✓ |  |  |  | -.056 |  | .408 | text |
| T2 | C |  | hybrid task quality score | higher vs lower Trustingness |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | C2 | C | hybrid task quality score | higher vs lower Trustingness |  | main | ✓ |  |  |  | -.147 |  | .029 | text |
| T3 | C |  | total completion time | full sample |  | reference | ✓ |  | 28.7 |  |  |  |  | text |
| T3 | T1 | C | total completion time | full sample |  | main | ✓ |  | 26.8 |  | 1.87 |  | < .001 | text |
| T3 | C |  | hybrid task quality score | full sample |  | reference | ✓ |  | 3.85 |  |  |  |  | text |
| T3 | T1 | C | hybrid task quality score | full sample |  | main | ✓ |  | 4.82 |  | 0.97 |  | < .001 | text |
| T3 | C2 |  | total completion time | full sample |  | reference | ✓ |  | 27.4 |  |  |  |  | text |
| T3 | T1 | C2 | total completion time | full sample |  | main | ✓ |  |  |  | 0.59 |  | .127 | text |
| T3 | T1 | C2 | total completion time | full sample |  | supporting |  |  |  |  | −2.2 |  | .127 | text |
| T3 | T1 | C2 | total completion time | full sample |  | robustness |  |  |  |  | 0.59 |  | .01 | text |
| T3 | T1 | C2 | total completion time | full sample |  | robustness |  |  |  |  | -2.2 |  | .01 | text |
| T3 | C2 |  | hybrid task quality score | full sample |  | reference | ✓ |  | 4.91 |  |  |  |  | text |
| T3 | T1 | C2 | hybrid task quality score | full sample |  | main | ✓ |  |  |  | −0.09 |  | .236 | text |
| T3 | T1 | C2 | hybrid task quality score | full sample |  | supporting |  |  |  |  | −1.8 |  | .236 | text |
| T3 | T1 | C2 | hybrid task quality score | full sample |  | robustness |  |  |  |  | -0.09 |  | .236 | text |
| T3 | T1 | C2 | hybrid task quality score | full sample |  | robustness |  |  |  |  | -1.8 |  | .236 | text |

### Checks: 3 failing, 62 warnings

- **fail** `tasks[2].arms[2].n_arm` number_not_in_quote: n_arm = 162 does not appear in its quote
- **fail** `tasks[0].results[1]` sign_disagrees: effect_value 1.9 has the opposite sign of mean difference -1.9
- **fail** `tasks[2].results[1]` sign_disagrees: effect_value 1.87 has the opposite sign of mean difference -1.9
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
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
- **warn** `tasks[0].results[45].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[47].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[49].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[51].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[53].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[55].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[59].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[61].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[63].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[65].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[67].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[69].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[71].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[1].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[4].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[7].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[9].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[11].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[13].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[15].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[17].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[19].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[21].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[23].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[25].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[27].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[1].results[29].effect:n_obs` n_not_in_quote: n_obs = 219 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[1].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[3].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[5].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[6].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[7].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[8].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[10].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[11].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[12].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[2].results[13].effect:n_obs` n_not_in_quote: n_obs = 162 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].arms[1].control_type` other_without_term: control_type is other without a proposed term
- …

## Stability across runs (primary vs r2)

- tasks: 3 of 3 aligned (3 in r2); arms 3 of 3; outcomes 4 of 4
- estimands: 53 in both runs, 0 only here, 0 only in r2
- estimates: 63 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 11/12, arms 56/56
- design cells over 0 runs and the primary: 80 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('substitute_complement',) (1)
- `tasks[2].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
