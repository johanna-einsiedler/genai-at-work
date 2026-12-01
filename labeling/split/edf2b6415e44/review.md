# Split extraction, a trial — When Advanced AI Isn't Enough: Human Factors as Drivers of Success in Generative AI-Human Collaborations (edf2b6415e44)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 209,539 input and 125,942 output tokens, about $1.93. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Cover letter (Experiment I) | writing a job search cover letter to evaluate persuasive writing skills | 130 working professionals from various industries and college students | p. 8 ✓ “These tasks included writing a job search cover letter to evaluate persuasive writing skills” |
| T2 | New product name (Experiment I) | creating and rationalizing new product names to test creative thinking and marketing insight | 130 working professionals from various industries and college students | p. 9 ✓ “creating and rationalizing new product names to test creative thinking and marketing insight” |
| T3 | Team conflict resolution (Experiment I) | formulating resolutions for team conflict scenarios to assess interpersonal and conflict resolution abilities | 130 working professionals from various industries and college students | p. 9 ✓ “formulating resolutions for team conflict scenarios to assess interpersonal and conflict resolution abilities” |
| T4 | Course curriculum (Experiment I) | designing an AI-integrated college course curriculum, measuring innovative thinking in education | 130 working professionals from various industries and college students | p. 9 ✓ “designing an AI-integrated college course curriculum, measuring innovative thinking in education” |
| T5 | Pooled tasks (Experiment I) | pooled over T1, T2, T3, T4 | 130 working professionals from various industries and college students | p. 8 ✓ “observing participants engaged in a series of professional tasks” |
| T6 | Public crisis management (Experiment II) | a scenario involving a public crisis faced by a chain restaurant where participants devised innovative solutions | a diverse group of 326 participants to our behavior lab | p. 14 ✓ “a scenario involving a public crisis faced by a chain restaurant. They were challenged to devise innovative solutions” |
| T7 | Marketing campaign (Experiment II) | development of a novel marketing campaign for a product | a diverse group of 326 participants to our behavior lab | p. 14 ✓ “development of a novel marketing campaign for a product” |
| T8 | Pooled tasks (Experiment II) | pooled over T6, T7 | a diverse group of 326 participants to our behavior lab | p. 14 ✓ “These tasks were chosen to transcend the realm of basic writing exercises” |
| T9 | Post-experiment survey (Experiment II) | a post-experiment survey to capture perceptions towards AI | a diverse group of 326 participants to our behavior lab | p. 15 ✓ “participants filled out a post-experiment survey to capture their perceptions towards AI” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5 | yes | no_ai_concurrent | Human (Experiment I) | completing tasks independently without AI | working professionals and college students | 152 | p. 45 ✓ “Human (N=152)” | p. 10 ✓ “completing tasks independently” |
| C2 | T1, T2, T3, T4, T5 | yes | other_ai | ChatGPT 3.5 (Experiment I) | collaborating with a less advanced AI (ChatGPT 3.5) | working professionals and college students | 177 | p. 45 ✓ “ChatGPT3.5 (N=177)” | p. 10 ✓ “collaborating with a less advanced AI (ChatGPT 3.5)” |
| T1 | T1, T2, T3, T4, T5 |  |  | ChatGPT 4.0 (Experiment I) | working with a more advanced AI (ChatGPT 4.0) | working professionals and college students | 191 | p. 45 ✓ “ChatGPT4.0 (N=191)” | p. 10 ✓ “working with a more advanced AI (ChatGPT 4.0)” |
| T2 | T5 |  |  | ChatGPT Pooled (Experiment I) | working with AI (ChatGPT 3.5 or 4.0) to perform tasks | working professionals and college students |  |  | p. 2 ✓ “access to generative AI significantly enhances performance outcomes” |
| C3 | T6, T7, T8, T9 | yes | no_ai_concurrent | Human (Experiment II) | completing tasks independently without AI assistance | diverse participants in behavior lab | 212 | p. 46 ✓ “Human (N=212)” | p. 14 ✓ “did not include any AI assistance, where participants completed the same tasks independently” |
| C4 | T6, T7, T8, T9 | yes | other_ai | ChatGPT Only (Experiment II) | using AI for task completion without any prior training | diverse participants in behavior lab | 205 | p. 46 ✓ “ChatGPT Only (N=205)” | p. 14 ✓ “use AI for task completion without any prior training” |
| T3 | T6, T7, T8, T9 |  |  | ChatGPT+Training (Experiment II) | receiving an hour of focused AI training before working with AI | diverse participants in behavior lab | 221 | p. 46 ✓ “ChatGPT+Training (N=221)” | p. 14 ✓ “receiving an hour of focused AI training before working with AI” |
| T4 | T8, T9 |  |  | ChatGPT Pooled (Experiment II) | using AI for task completion | diverse participants in behavior lab |  |  | p. 31 ✓ “use of AI, when compared to completing tasks independently” |
| C5 | T8, T9 | yes | other_ai | ChatGPT 3.5 (Experiment II) | working with the less advanced AI model (GPT-3.5) | diverse participants in behavior lab |  |  | p. 16 ✓ “work with either the advanced model (GPT-4.0) or the less advanced model (GPT-3.5).” |
| T5 | T8, T9 |  |  | ChatGPT 4.0 (Experiment II) | working with the advanced AI model (GPT-4.0) | diverse participants in behavior lab |  |  | p. 16 ✓ “work with either the advanced model (GPT-4.0)” |
| C6 | T5 | yes | other | Type 3 (Experiment I) | novice experimentation pattern in human-AI interaction | participants in conditions using AI |  |  | p. 34 ✓ “Type 3, the novice experimenters, exhibiting weaker performance across all indicators” |
| T6 | T5 |  |  | Type 1 (Experiment I) | interaction pattern with longest prompt length and most rounds | participants in conditions using AI |  |  | p. 33 ✓ “Type 1, marked by the longest total prompt length and most interaction rounds” |
| T7 | T5 |  |  | Type 2 (Experiment I) | interaction pattern characterized by comprehensive and clarified prompts | participants in conditions using AI |  |  | p. 34 ✓ “Type 2, characterized by comprehensive and clarified prompts in the query” |
| C7 | T8 | yes | other | Type 3 (Experiment II) | novice experimentation pattern in human-AI interaction | participants in conditions using AI |  |  | p. 34 ✓ “Type 3 again included novice experimenters with the weakest performance” |
| T8 | T8 |  |  | Type 1 (Experiment II) | interaction pattern excelling in all interaction indicators | participants in conditions using AI |  |  | p. 34 ✓ “Type 1 represented top performers excelling in all interaction indicators” |
| T9 | T8 |  |  | Type 2 (Experiment II) | interaction pattern with moderate performance | participants in conditions using AI |  |  | p. 34 ✓ “Type 2 consisted of a middle group with moderate performance” |
| C8 | T5 | yes | no_ai_concurrent | Human-Human (Experiment I) | completing multiple tasks without AI assistance | HWHW and WHWH groups performing tasks independently | 74 | p. 51 ✓ “N 74” | p. 26 ✓ “provided a measure of performance consistency without AI assistance.” |
| T10 | T5 |  |  | AI-AI (Experiment I) | consistently engaging with AI for all tasks | participants using AI across tasks | 356 | p. 51 ✓ “N 356” | p. 26 ✓ “consistently engaged with AI for all tasks” |
| T11 | T5 |  |  | Cross-context (Experiment I) | alternating between AI-assisted and independent tasks | participants switching between AI and independent work | 296 | p. 51 ✓ “N 296” | p. 26 ✓ “alternated between AI-assisted and independent tasks.” |
| C9 | T5 | yes | other | Lower Utilization (Experiment I) | lower proportion of shared words from AI responses integrated into output | participants using AI |  |  | p. 35 ✓ “proportion of these shared words relative to the total word count” |
| T12 | T5 |  |  | Higher Utilization (Experiment I) | higher proportion of shared words from AI responses integrated into output | participants using AI |  |  | p. 36 ✓ “integrating AI responses is crucial for task success” |
| C10 | T8 | yes | other | Lower Utilization (Experiment II) | lower proportion of shared words from AI responses integrated into output | participants using AI |  |  | p. 35 ✓ “evaluate the degree to which participants integrate ChatGPT’s responses” |
| T13 | T8 |  |  | Higher Utilization (Experiment II) | higher proportion of shared words from AI responses integrated into output | participants using AI |  |  | p. 36 ✓ “optimal balance between AI-generated content and individual input” |
| C11 | T8 | yes | other_ai | One-Shot Collaboration (Experiment II) | one-shot training followed by collaboration with AI | ChatGPT+Training condition |  |  | p. 14 ✓ “One-Shot Training and Collaboration” |
| T14 | T8 |  |  | Human-first refinement (Experiment II) | independent completion followed by AI training and AI refinement | participants from human condition given subsequent AI access |  |  | p. 15 ✓ “initially completed tasks independently and then were received AI training and introduced to AI tools” |
| T15 | T8 |  |  | AI-first refinement (Experiment II) | initial AI collaboration followed by AI training and further refinement | participants from ChatGPT Only condition given subsequent training |  |  | p. 16 ✓ “first collaborate with AI to complete tasks. Following this, they received training” |
| C12 | T5, T8 | yes | other | Lower Interaction Indicators | lower values on human-AI interaction indicators | participants using AI |  |  | p. 33 ✓ “the number of interaction rounds, total prompt length... all significantly and positively predicted task performance” |
| T16 | T5, T8 |  |  | Higher Interaction Indicators | higher values on human-AI interaction indicators | participants using AI |  |  | p. 34 ✓ “lower performance of novice groups in both experiments emphasizes the need” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O_Qual | overall quality | 1 to 10 scale | up | performance | rating | productivity_quality | output | rated by human judges | p. 6 ✓ “overall quality... complemented by two specific dimensions” |
| O_Nov | novelty | 1 to 10 scale | up | performance | rating | productivity_quality | output | rated by human judges | p. 6 ✓ “novelty, focusing on the generation of innovative ideas” |
| O_Use | usefulness | 1 to 10 scale | up | performance | rating | productivity_quality | output | rated by human judges | p. 6 ✓ “usefulness, assessing the practicality and applicability of the solutions” |
| O_Motiv | motivation to continue using AI | survey scale | up | subjective |  | secondary_outcome | worker | post-experiment survey | p. 12 ✓ “measured participants’ motivations to continue using AI” |
| O_SelfEff | creative self-efficacy | survey scale | up | subjective |  | secondary_outcome | worker | post-experiment survey | p. 12 ✓ “creative self-efficacy in an AI-assisted environment” |
| O_Emp | perceived employability | survey scale | up | subjective |  | secondary_outcome | worker | post-experiment survey | p. 12 ✓ “perceived employability in a job market increasingly influenced by AI technology” |
| O_Anx | career anxiety | survey scale | down | subjective |  | secondary_outcome | worker | post-experiment survey | p. 12 ✓ “perceived career threat of AI potentially replacing human roles.” |
| O_Fatigue | fatigue | survey scale | down | subjective |  | secondary_outcome | worker | post-experiment survey | p. 18 ✓ “level of fatigue experienced while performing tasks.” |
| O_IntRnd | interactive rounds | count | neutral | behaviour |  | adoption_usage | worker | interaction logs | p. 33 ✓ “the number of interactive rounds” |
| O_TotPrLen | total prompt length | characters or words | neutral | behaviour |  | adoption_usage | worker | interaction logs | p. 33 ✓ “total prompt length” |
| O_FstPrLen | first prompt length | characters or words | neutral | behaviour |  | adoption_usage | worker | interaction logs | p. 33 ✓ “the first prompt length” |
| O_JSDiv | JS divergence | divergence index | neutral | behaviour |  | adoption_usage | worker | text analysis of logs | p. 33 ✓ “question diversity (noted as JS divergence)” |
| O_QDivGPT | Question Diversity | score | up | behaviour |  | adoption_usage | worker | GPT-4.0 API rating | p. 33 ✓ “utilizing the GPT4.0 API to re-assess and score the question diversity” |
| O_QDep | Question Depth | score | up | behaviour |  | adoption_usage | worker | GPT-4.0 API rating | p. 33 ✓ “GPT4.0 API also scored the question depth” |
| O_QCla | Question Clarity | score | up | behaviour |  | adoption_usage | worker | GPT-4.0 API rating | p. 33 ✓ “question clarity posed by individuals.” |
| O_Fdbk | Feedback | score | up | behaviour |  | adoption_usage | worker | interaction log rating | p. 33 ✓ “extent to which individuals sought feedback from AI” |
| O_Corr | task performance consistency | correlation coefficient | up | performance | dispersion | performance_dispersion | output | correlation across tasks | p. 26 ✓ “consistency of task performance outcomes within HH, Cross, and AA contexts.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T5 | C2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1 | In Pooled tasks (Experiment I), ChatGPT 3.5 (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 19 ✓ “The participants working with ChatGPT4.0 and ChatGPT3.5 demonstrated superior performance in overall quality, novelty, and usefulness compared to those who completed tasks independently.” |
| E2 | T5 | T1 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1, Figure 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 19 ✓ “The participants working with ChatGPT4.0 and ChatGPT3.5 demonstrated superior performance in overall quality, novelty, and usefulness compared to those who completed tasks independently.” |
| E3 | T5 | T1 vs C2 | O_Qual | full sample |  | ai_vs_ai |  | Table 1-1, Figure 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for full sample. | p. 19 ✓ “While ChatGPT4.0 showed a slight advantage over ChatGPT3.5, the difference in their impact on task performance was not as pronounced as expected” |
| E4 | T5 | T1 vs C | O_Nov | full sample |  | ai_vs_no_ai |  | Table 1-1, Figure 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on novelty, for full sample. | p. 19 ✓ “The participants working with ChatGPT4.0 and ChatGPT3.5 demonstrated superior performance in overall quality, novelty, and usefulness” |
| E5 | T5 | T1 vs C | O_Use | full sample |  | ai_vs_no_ai |  | Table 1-1, Figure 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on usefulness, for full sample. | p. 19 ✓ “The participants working with ChatGPT4.0 and ChatGPT3.5 demonstrated superior performance in overall quality, novelty, and usefulness” |
| E6 | T1 | T2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1 | In Cover letter (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 21 ✓ “The results of these task-specific regressions indicate that AI’s influence on task performance is robust.” |
| E7 | T2 | T2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1 | In New product name (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 21 ✓ “The results of these task-specific regressions indicate that AI’s influence on task performance is robust.” |
| E8 | T3 | T2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1 | In Team conflict resolution (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 21 ✓ “The results of these task-specific regressions indicate that AI’s influence on task performance is robust.” |
| E9 | T4 | T2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-1 | In Course curriculum (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 21 ✓ “The results of these task-specific regressions indicate that AI’s influence on task performance is robust.” |
| E10 | T8 | C4 vs C3 | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-2, Figure 4 | In Pooled tasks (Experiment II), ChatGPT Only (Experiment II) versus Human (Experiment II) on overall quality, for full sample. | p. 20 ✓ “participants in the ChatGPT Only and ChatGPT+Training conditions outperformed those completing tasks independently” |
| E11 | T8 | T3 vs C3 | O_Qual | full sample |  | ai_vs_no_ai |  | Table 1-2, Figure 4 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus Human (Experiment II) on overall quality, for full sample. | p. 20 ✓ “participants in the ChatGPT Only and ChatGPT+Training conditions outperformed those completing tasks independently” |
| E12 | T8 | T3 vs C4 | O_Qual | full sample |  | ai_variant |  | Table 1-2, Figure 4 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample. | p. 20 ✓ “Notably, the ChatGPT+Training condition achieved the highest scores among the three conditions.” |
| E13 | T5 | T2 vs C | O_Qual | 25th percentile |  | ai_vs_no_ai |  |  | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 25th percentile. | p. 19 ✓ “positive influence of AI on individual task performance is more pronounced at the 25th percentile.” |
| E14 | T5 | T2 vs C | O_Qual | 50th percentile |  | ai_vs_no_ai |  |  | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 50th percentile. | p. 19 ✓ “As we move to higher percentiles, the degree of performance enhancement attributed to AI gradually tend to diminish.” |
| E15 | T5 | T2 vs C | O_Qual | 75th percentile |  | ai_vs_no_ai |  |  | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 75th percentile. | p. 19 ✓ “As we move to higher percentiles, the degree of performance enhancement attributed to AI gradually tend to diminish.” |
| E16 | T5 | T2 vs C | O_Qual | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample. | p. 21 ✓ “Model 2 indicates a significant enhancement in overall quality when AI is utilized” |
| E17 | T5 | T2 vs C | O_Nov | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on novelty, for full sample. | p. 21 ✓ “Additionally, AI tools positively influence both the novelty and usefulness aspects of task performance.” |
| E18 | T5 | T2 vs C | O_Use | full sample |  | ai_vs_no_ai |  | Table 2 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on usefulness, for full sample. | p. 21 ✓ “Additionally, AI tools positively influence both the novelty and usefulness aspects of task performance.” |
| E19 | T5 | T1 vs C2 | O_Qual | full sample |  | ai_vs_ai |  | Table 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for full sample. | p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall” |
| E20 | T5 | T1 vs C2 | O_Nov | full sample |  | ai_vs_ai |  | Table 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on novelty, for full sample. | p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05), Novelty” |
| E21 | T5 | T1 vs C2 | O_Use | full sample |  | ai_vs_ai |  | Table 3 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on usefulness, for full sample. | p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05), Novelty (β = 0.355, p < .01), and Usefulness” |
| E22 | T8 | T4 vs C3 | O_Qual | full sample |  | ai_vs_no_ai |  | Table 4 | In Pooled tasks (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on overall quality, for full sample. | p. 23 ✓ “In line with the findings of Experiment I, AI demonstrates a positive influence on task performance” |
| E23 | T8 | T3 vs C4 | O_Qual | full sample |  | ai_variant |  | Table 4 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample. | p. 23 ✓ “The introduction of Training into the analysis reveals a positive and significant effect on task performance.” |
| E24 | T8 | T3 vs C4 | O_Nov | full sample |  | ai_variant |  | Table 4 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on novelty, for full sample. | p. 23 ✓ “Similar patterns of impact are observed in the performance dimensions of Novelty” |
| E25 | T8 | T3 vs C4 | O_Use | full sample |  | ai_variant |  | Table 4 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on usefulness, for full sample. | p. 23 ✓ “Similar patterns of impact are observed in the performance dimensions of Novelty and Usefulness.” |
| E26 | T8 | T3 vs C4 | O_Qual | full sample |  | ai_variant |  | Table 5 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample. | p. 24 ✓ “The results reveal a positive impact of training on task performance while using AI.” |
| E27 | T8 | T5 vs C5 | O_Qual | full sample |  | ai_vs_ai |  | Table 5 | In Pooled tasks (Experiment II), ChatGPT 4.0 (Experiment II) versus ChatGPT 3.5 (Experiment II) on overall quality, for full sample. | p. 24 ✓ “These findings are complemented by other significant predictors such as ChatGPT4.0” |
| E28 | T5 | T10 vs C8 | O_Corr | full sample |  | ai_vs_no_ai |  | Table 6 | In Pooled tasks (Experiment I), AI-AI (Experiment I) versus Human-Human (Experiment I) on task performance consistency, for full sample. | p. 27 ✓ “The AA condition showed a ρ of 0.299, indicating meaningful consistency shaped by AI” |
| E29 | T5 | T11 vs C8 | O_Corr | full sample |  | ai_vs_no_ai |  | Table 6 | In Pooled tasks (Experiment I), Cross-context (Experiment I) versus Human-Human (Experiment I) on task performance consistency, for full sample. | p. 27 ✓ “Contrastingly, the Cross condition ρ of 0.073 points to a significant decline in consistency when alternating between AI-assisted and independent tasks” |
| E30 | T5 | T2 vs C | O_Qual | 1-unit increase in Education scale |  | interaction |  | Table 7 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in Education scale. | p. 28 ✓ “observed limited evidence for significant contingent effects associated with human capital variables like cognitive ability (IQ), education level, and work experience in their interaction with ChatGPT.” |
| E31 | T5 | T2 vs C | O_Qual | working professional vs student |  | interaction |  | Table 7 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for working professional vs student. | p. 28 ✓ “observed limited evidence for significant contingent effects associated with human capital variables like cognitive ability (IQ), education level, and work experience in their interaction with ChatGPT.” |
| E32 | T5 | T2 vs C | O_Qual | 1-unit increase in IQ score |  | interaction |  | Table 7 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in IQ score. | p. 28 ✓ “observed limited evidence for significant contingent effects associated with human capital variables like cognitive ability (IQ), education level, and work experience in their interaction with ChatGPT.” |
| E33 | T5 | T2 vs C | O_Qual | 1-unit increase in AI Use Frequency scale |  | interaction |  | Table 7 | In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in AI Use Frequency scale. | p. 28 ✓ “The interaction between ChatGPT and AI Use Frequency demonstrated a marginally significant impact” |
| E34 | T5 | T1 vs C2 | O_Qual | 1-unit increase in AI Use Frequency scale |  | interaction |  | Table 8 | In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for 1-unit increase in AI Use Frequency scale. | p. 29 ✓ “The interaction between these two showed negative coefficients across various dimensions” |
| E35 | T8 | T3 vs C4 | O_Qual | 1-unit increase in Education scale |  | interaction |  | Table 9, Table 10 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for 1-unit increase in Education scale. | p. 29 ✓ “effects of training, when combined with education, work experience, and prior AI exposure, were not statistically significant.” |
| E36 | T8 | T3 vs C4 | O_Nov | 1-unit increase in IQ score |  | interaction |  | Table 9, Table 10 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on novelty, for 1-unit increase in IQ score. | p. 29 ✓ “A significant interaction emerged with IQ. Specifically, the interaction between Training and IQ significantly affected task performance” |
| E37 | T9 | T4 vs C3 | O_Motiv | full sample |  | ai_vs_no_ai |  | Table 11 | In Post-experiment survey (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on motivation to continue using AI, for full sample. | p. 31 ✓ “did not significantly affect the motivation to continue using AI, self-efficacy in creative performance, or perceived employability” |
| E38 | T9 | T4 vs C3 | O_Fatigue | full sample |  | ai_vs_no_ai |  | Table 11 | In Post-experiment survey (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on fatigue, for full sample. | p. 31 ✓ “employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks” |
| E39 | T9 | T3 vs C4 | O_Motiv | full sample |  | ai_variant |  | Table 11, Table 12 | In Post-experiment survey (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on motivation to continue using AI, for full sample. | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI” |
| E40 | T9 | T5 vs C5 | O_Motiv | full sample |  | ai_vs_ai |  | Table 12 | In Post-experiment survey (Experiment II), ChatGPT 4.0 (Experiment II) versus ChatGPT 3.5 (Experiment II) on motivation to continue using AI, for full sample. | p. 32 ✓ “The results highlighted that the use of a more advanced AI model positively influenced participants’ motivation to continue using AI” |
| E41 | T5 | T6 vs C6 | O_Qual | full sample |  | association |  | Table 13-1 | In Pooled tasks (Experiment I), Type 1 (Experiment I) versus Type 3 (Experiment I) on overall quality, for full sample. | p. 34 ✓ “regression analysis with Type 3 as the reference group (Tables 13-1 and Table 13-2) showed that Types 1 and 2 significantly outperformed Type 3 in task performance.” |
| E42 | T5 | T7 vs C6 | O_Qual | full sample |  | association |  | Table 13-1 | In Pooled tasks (Experiment I), Type 2 (Experiment I) versus Type 3 (Experiment I) on overall quality, for full sample. | p. 34 ✓ “regression analysis with Type 3 as the reference group (Tables 13-1 and Table 13-2) showed that Types 1 and 2 significantly outperformed Type 3 in task performance.” |
| E43 | T8 | T8 vs C7 | O_Qual | full sample |  | association |  | Table 13-2 | In Pooled tasks (Experiment II), Type 1 (Experiment II) versus Type 3 (Experiment II) on overall quality, for full sample. | p. 34 ✓ “regression analysis with Type 3 as the reference group (Tables 13-1 and Table 13-2) showed that Types 1 and 2 significantly outperformed Type 3 in task performance.” |
| E44 | T8 | T3 vs C4 | O_IntRnd | full sample |  | ai_variant |  | Table 14 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on interactive rounds, for full sample. | p. 35 ✓ “participants in the ChatGPT+Training condition outperformed those in the ChatGPT Only condition across almost all interaction indicators” |
| E45 | T8 | T3 vs C4 | O_TotPrLen | full sample |  | ai_variant |  | Table 14 | In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on total prompt length, for full sample. | p. 35 ✓ “participants in the ChatGPT+Training condition outperformed those in the ChatGPT Only condition across almost all interaction indicators” |
| E46 | T5 | T12 vs C9 | O_Qual | full sample |  | dose |  | Table 15-1 | In Pooled tasks (Experiment I), Higher Utilization (Experiment I) versus Lower Utilization (Experiment I) on overall quality, for full sample. | p. 35 ✓ “results suggest that the optimal utilization rate for maximizing task performance lies approximately within the 70-80% range.” |
| E47 | T8 | T13 vs C10 | O_Qual | full sample |  | dose |  | Table 15-2 | In Pooled tasks (Experiment II), Higher Utilization (Experiment II) versus Lower Utilization (Experiment II) on overall quality, for full sample. | p. 35 ✓ “results suggest that the optimal utilization rate for maximizing task performance lies approximately within the 70-80% range.” |
| E48 | T8 | T14 vs C11 | O_Qual | full sample |  | ai_variant |  | Figure 6 | In Pooled tasks (Experiment II), Human-first refinement (Experiment II) versus One-Shot Collaboration (Experiment II) on overall quality, for full sample. | p. 30 ✓ “did not yield statistically significant disparities in task outcomes.” |
| E49 | T8 | T15 vs C11 | O_Qual | full sample |  | ai_variant |  | Figure 6 | In Pooled tasks (Experiment II), AI-first refinement (Experiment II) versus One-Shot Collaboration (Experiment II) on overall quality, for full sample. | p. 30 ✓ “did not yield statistically significant disparities in task outcomes.” |
| E50 | T8 | T16 vs C12 | O_Qual | full sample |  | association |  | Figure 7 | In Pooled tasks (Experiment II), Higher Interaction Indicators versus Lower Interaction Indicators on overall quality, for full sample. | p. 33 ✓ “all significantly and positively predicted task performance” |

## b. The exhibits as printed

### Table 1-1 (p. 45) — Descriptive Statistics (Experiment I)

Cells found on the page: 60/60 (table_cells).

**Panel Demographic Characteristics**

**Demographic Characteristics**
| Variable | SSSS (N=46) Mean (SD) | HWHW (N=36) Mean (SD) | WHWH (N=42) Mean (SD) |
|---|---|---|---|
| Age | 27.174 (6.567) | 26.528 (7.109) | 26.595 (6.674) |
| Male | 0.413 (0.498) | 0.472 (0.506) | 0.357 (0.485) |
| Education | 3.652 (0.9) | 3.5 (0.737) | 3.405 (0.734) |
| Work Experience | 0.543 (0.504) | 0.444 (0.504) | 0.524 (0.505) |
| IQ | 15.848 (2.582) | 15.556 (3.102) | 15.524 (2.559) |
| Extraversion | 3.402 (0.705) | 3.278 (0.853) | 3.414 (0.661) |
| Agreeableness | 4.011 (0.551) | 4.09 (0.552) | 4.051 (0.564) |
| Conscientiousness | 3.788 (0.606) | 3.701 (0.618) | 3.744 (0.551) |
| Neuroticism | 2.285 (0.608) | 2.194 (0.686) | 2.354 (0.657) |
| Openness | 3.815 (0.623) | 3.83 (0.499) | 3.792 (0.518) |
| AI Use Frequency | 2.435 (1.655) | 2.778 (1.57) | 2.524 (1.811) |

**Panel Task Outcomes**

**Task Outcomes**
|  | ChatGPT4.0 (N=191) Mean (SD) | ChatGPT3.5 (N=177) Mean (SD) | Human (N=152) Mean (SD) |
|---|---|---|---|
| Total Overall | 7.179 (0.87) | 6.938 (1.177) | 5.753 (1.21) |
| Novelty | 6.586 (1.188) | 6.247 (1.389) | 5.128 (1.459) |
| Usefulness | 7.164 (0.904) | 6.896 (1.293) | 5.708 (1.338) |
| Task 1 Overall | 7.122 (1.015) | 6.798 (1.271) | 5.585 (1.323) |
| Novelty | 6.097 (1.344) | 6.054 (1.352) | 4.517 (1.44) |
| Usefulness | 7.128 (1.058) | 6.721 (1.420) | 5.393 (1.513) |
| Task 2 Overall | 7.014 (0.895) | 6.572 (1.05) | 6.095 (1.018) |
| Novelty | 6.681 (1.23) | 5.996 (1.314) | 6.081 (0.975) |
| Usefulness | 6.901 (0.828) | 6.475 (1.114) | 5.833 (1.061) |
| Task 3 Overall | 7.295 (0.788) | 7.213 (1.139) | 5.684 (0.995) |
| Novelty | 6.667 (1.109) | 6.295 (1.332) | 4.85 (1.182) |
| Usefulness | 7.33 (0.859) | 7.14 (1.331) | 5.769 (1.030) |
| Task 4 Overall | 7.281 (0.756) | 7.181 (1.158) | 5.662 (1.429) |
| Novelty | 6.903 (0.911) | 6.641 (1.498) | 5.113 (1.701) |
| Usefulness | 7.292 (0.812) | 7.263 (1.178) | 5.851 (1.64) |

*Notes:* Note: Age is recorded in years. Male is categorized with a binary variable, with males assigned a value of 1. Education is ranged on a scale from 1 to 5, representing high school or below, associate degree, bachelor’s degree, master’s degree, and doctoral degree, respectively. Work Experience, is a dummy variable, which is set to 1 if a participant is working professional and 0 for students. IQ, derived from 18 IQ test items (Sefcek, et al., 2016), were scaled from 0 to 18. The Big Five personality traits (i.e., Extraversion, Agreeableness, Conscientiousness, Neuroticism and Openness) were measured on a 5-point Likert scale (Saucier, 1994), while AI Use Frequency is categorized on a scale from 0 to 5, indicating levels from never used AI to daily usage.

### Table 1-2 (p. 46) — Descriptive Statistics (Experiment II)

Cells found on the page: 60/60 (table_cells).

**Panel Demographic Characteristics**

**Demographic Characteristics**
| Variable | Human (N=107) Mean (SD) | ChatGPT Only (N=104) Mean (SD) | ChatGPT+Training (N=115) Mean (SD) |
|---|---|---|---|
| Age | 25.673 (6.103) | 26.192 (7.351) | 26.713 (7.241) |
| Male | 0.318 (0.468) | 0.365 (0.484) | 0.383 (0.488) |
| Education | 3.766 (0.875) | 3.865 (0.882) | 3.861 (0.877) |
| Work Experience | 0.346 (0.478) | 0.337 (0.475) | 0.409 (0.494) |
| IQ | 15.383 (2.804) | 15.683 (2.278) | 15.626 (2.542) |
| Extraversion | 3.338 (0.653) | 3.412 (0.697) | 3.440 (0.697) |
| Agreeableness | 4.041 (0.539) | 4.099 (0.535) | 4.066 (0.577) |
| Conscientiousness | 3.777 (0.582) | 3.768 (0.622) | 3.824 (0.609) |
| Neuroticism | 2.187 (0.663) | 2.165 (0.608) | 2.138 (0.714) |
| Openness | 3.828 (0.616) | 3.860 (0.579) | 3.914 (0.635) |
| AI Use Frequency | 2.449 (1.711) | 2.115 (1.850) | 2.6 (1.756) |

**Panel Task Outcomes**

**Task Outcomes**
|  | Human (N=212) Mean (SD) | ChatGPT Only (N=205) Mean (SD) | ChatGPT+Training (N=221) Mean (SD) |
|---|---|---|---|
| Total Overall | 5.273 (0.877) | 6.059 (0.817) | 6.273 (0.844) |
| Novelty | 4.827 (0.97) | 5.627 (0.92) | 5.913 (0.952) |
| Usefulness | 5.401 (0.933) | 6.131 (0.817) | 6.332 (0.843) |
| Task1 Overall | 5.4212 (0.855) | 6.182 (0.926) | 6.351 (0.896) |
| Novelty | 4.804 (0.926) | 5.728 (1.039) | 5.970 (1.031) |
| Usefulness | 5.654 (0.902) | 6.248 (0.926) | 6.393 (0.891) |
| Task2 Overall | 5.125 (0.877) | 5.936 (0.673) | 6.195 (0.787) |
| Novelty | 4.850 (1.015) | 5.524 (0.772) | 5.856 (0.868) |
| Usefulness | 5.148 (0.898) | 6.013 (0.675) | 6.272 (0.791) |

### Table 2 (p. 47) — Generative AI and Task Performance (Experiment I, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| ChatGPT |  | 1.232*** |  | 1.206*** |  | 1.251*** |
| ChatGPT (SE) |  | (0.116) |  | (0.136) |  | (0.128) |
| Age | -0.020 | -0.011 | -0.009 | 0.000 | -0.020 | -0.011 |
| Age (SE) | (0.012) | (0.011) | (0.014) | (0.013) | (0.013) | (0.012) |
| Male | 0.165 | 0.129 | 0.091 | 0.056 | 0.212 | 0.175 |
| Male (SE) | (0.130) | (0.113) | (0.149) | (0.136) | (0.143) | (0.126) |
| Education | 0.078 | 0.020 | 0.116 | 0.059 | 0.060 | 0.001 |
| Education (SE) | (0.084) | (0.073) | (0.097) | (0.088) | (0.089) | (0.079) |
| Work Experience | 0.170 | 0.058 | 0.099 | -0.010 | 0.115 | 0.002 |
| Work Experience (SE) | (0.146) | (0.133) | (0.170) | (0.158) | (0.155) | (0.143) |
| IQ | 0.059* | 0.056** | 0.063* | 0.060* | 0.044† | 0.040† |
| IQ (SE) | (0.023) | (0.021) | (0.025) | (0.024) | (0.025) | (0.023) |
| Extraversion | 0.023 | 0.001 | 0.026 | 0.005 | 0.044 | 0.021 |
| Extraversion (SE) | (0.087) | (0.081) | (0.104) | (0.098) | (0.095) | (0.088) |
| Agreeableness | -0.093 | -0.071 | -0.164 | -0.142 | -0.188 | -0.166 |
| Agreeableness (SE) | (0.116) | (0.106) | (0.131) | (0.121) | (0.127) | (0.115) |
| Conscientiousness | 0.059 | 0.010 | 0.100 | 0.052 | 0.052 | 0.002 |
| Conscientiousness (SE) | (0.115) | (0.103) | (0.130) | (0.119) | (0.125) | (0.116) |
| Neuroticism | 0.192* | 0.122 | 0.140 | 0.072 | 0.140 | 0.070 |
| Neuroticism (SE) | (0.088) | (0.079) | (0.109) | (0.101) | (0.094) | (0.086) |
| Openness | 0.117 | 0.080 | 0.249† | 0.213 | 0.130 | 0.093 |
| Openness (SE) | (0.123) | (0.108) | (0.145) | (0.132) | (0.128) | (0.114) |
| AI Use Frequency | 0.031 | 0.055 | 0.028 | 0.052 | 0.029 | 0.054 |
| AI Use Frequency (SE) | (0.037) | (0.034) | (0.043) | (0.040) | (0.039) | (0.037) |
| Intercept | 4.880*** | 4.499*** | 3.269*** | 2.897*** | 5.538*** | 5.152*** |
| Intercept (SE) | (0.854) | (0.774) | (0.937) | (0.847) | (0.933) | (0.850) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 496 | 496 | 496 | 496 | 496 | 496 |
| BIC | 1673.534 | 1559.291 | 1828.725 | 1753.706 | 1738.674 | 1637.335 |
| Log Pseudolikelihood | -790.218 | -729.993 | -867.813 | -827.201 | -822.788 | -769.015 |
| Adj_R2 | 0.028 | 0.236 | 0.050 | 0.192 | 0.031 | 0.218 |
| △R2 |  | 0.208*** |  | 0.142*** |  | 0.187*** |

*Notes:* Note: BIC (Bayesian Information Criterion) is a criterion for model selection among a finite set of models; the model with the lowest BIC is preferred. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 3 (p. 48) — Generative AI and Task Performance (Experiment I, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| ChatGPT4.0 |  | 0.246* |  | 0.355** |  | 0.265* |
| ChatGPT4.0 (SE) |  | (0.109) |  | (0.136) |  | (0.116) |
| Age | -0.002 | -0.003 | 0.007 | 0.005 | -0.007 | -0.008 |
| Age (SE) | (0.012) | (0.012) | (0.015) | (0.014) | (0.013) | (0.013) |
| Male | 0.097 | 0.101 | 0.051 | 0.057 | 0.141 | 0.146 |
| Male (SE) | (0.130) | (0.128) | (0.158) | (0.157) | (0.143) | (0.142) |
| Education | -0.062 | -0.078 | 0.012 | -0.012 | -0.077 | -0.095 |
| Education (SE) | (0.078) | (0.078) | (0.099) | (0.099) | (0.086) | (0.086) |
| Work Experience | 0.058 | 0.054 | -0.008 | -0.014 | -0.001 | -0.005 |
| Work Experience (SE) | (0.141) | (0.140) | (0.177) | (0.176) | (0.152) | (0.151) |
| IQ | 0.087*** | 0.085*** | 0.086** | 0.082** | 0.070* | 0.068* |
| IQ (SE) | (0.025) | (0.025) | (0.028) | (0.028) | (0.028) | (0.028) |
| Extraversion | 0.021 | 0.016 | 0.007 | 0.001 | 0.039 | 0.034 |
| Extraversion (SE) | (0.089) | (0.089) | (0.111) | (0.111) | (0.096) | (0.096) |
| Agreeableness | -0.140 | -0.128 | -0.191 | -0.175 | -0.286* | -0.274* |
| Agreeableness (SE) | (0.109) | (0.109) | (0.129) | (0.128) | (0.118) | (0.118) |
| Conscientiousness | 0.044 | 0.030 | 0.099 | 0.080 | 0.079 | 0.065 |
| Conscientiousness (SE) | (0.121) | (0.119) | (0.141) | (0.139) | (0.131) | (0.130) |
| Neuroticism | -0.001 | 0.001 | -0.036 | -0.033 | -0.041 | -0.039 |
| Neuroticism (SE) | (0.085) | (0.086) | (0.113) | (0.114) | (0.094) | (0.094) |
| Openness | 0.152 | 0.164 | 0.295* | 0.312* | 0.134 | 0.147 |
| Openness (SE) | (0.114) | (0.113) | (0.142) | (0.140) | (0.118) | (0.117) |
| AI Use Frequency | 0.083* | 0.086* | 0.081† | 0.084† | 0.094* | 0.096* |
| AI Use Frequency (SE) | (0.039) | (0.039) | (0.046) | (0.046) | (0.041) | (0.041) |
| Intercept | 5.346*** | 5.300*** | 3.656*** | 3.590*** | 6.307*** | 6.258*** |
| Intercept (SE) | (0.810) | (0.801) | (0.927) | (0.913) | (0.899) | (0.889) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 352 | 352 | 352 | 352 | 352 | 352 |
| BIC | 1069.843 | 1070.257 | 1228.733 | 1227.343 | 1116.867 | 1117.169 |
| Log Pseudolikelihood | -490.944 | -488.220 | -570.389 | -566.762 | -514.456 | -511.675 |
| Adj_R2 | 0.079 | 0.091 | 0.076 | 0.092 | 0.085 | 0.097 |
| △R2 |  | 0.012* |  | 0.016** |  | 0.012* |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 4 (p. 49) — Training and Task Performance (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Overall | (4) Novelty | (5) Novelty | (6) Novelty | (7) Usefulness | (8) Usefulness | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Training |  |  | 0.216** |  |  | 0.282** |  |  | 0.209* |
| Training (SE) |  |  | (0.082) |  |  | (0.091) |  |  | (0.083) |
| ChatGPT |  | 0.888*** | 0.776*** |  | 0.930*** | 0.784*** |  | 0.831*** | 0.722*** |
| ChatGPT (SE) |  | (0.071) | (0.081) |  | (0.081) | (0.091) |  | (0.074) | (0.083) |
| Age | -0.005 | -0.008 | -0.009 | -0.007 | -0.010 | -0.011 | -0.008 | -0.011 | -0.011 |
| Age (SE) | (0.008) | (0.008) | (0.008) | (0.010) | (0.009) | (0.009) | (0.009) | (0.009) | (0.008) |
| Male | 0.053 | -0.005 | -0.002 | 0.085 | 0.024 | 0.029 | 0.008 | -0.046 | -0.043 |
| Male (SE) | (0.080) | (0.070) | (0.070) | (0.090) | (0.081) | (0.081) | (0.080) | (0.070) | (0.070) |
| Education | 0.036 | 0.024 | 0.025 | 0.086 | 0.074 | 0.076 | 0.046 | 0.035 | 0.037 |
| Education (SE) | (0.051) | (0.044) | (0.045) | (0.060) | (0.053) | (0.052) | (0.050) | (0.045) | (0.045) |
| Work Experience | -0.051 | -0.030 | -0.042 | -0.009 | 0.013 | -0.003 | -0.001 | 0.018 | 0.007 |
| Work Experience (SE) | (0.106) | (0.095) | (0.094) | (0.124) | (0.112) | (0.112) | (0.115) | (0.107) | (0.106) |
| IQ | 0.060*** | 0.049*** | 0.049*** | 0.072*** | 0.060*** | 0.060*** | 0.051** | 0.040** | 0.040** |
| IQ (SE) | (0.016) | (0.014) | (0.014) | (0.016) | (0.014) | (0.014) | (0.016) | (0.014) | (0.014) |
| Extraversion | 0.104 | 0.063 | 0.064 | 0.098 | 0.054 | 0.055 | 0.108 | 0.069 | 0.070 |
| Extraversion (SE) | (0.066) | (0.062) | (0.062) | (0.072) | (0.067) | (0.067) | (0.067) | (0.063) | (0.063) |
| Agreeableness | 0.047 | 0.070 | 0.082 | 0.044 | 0.068 | 0.084 | 0.066 | 0.087 | 0.099 |
| Agreeableness (SE) | (0.098) | (0.091) | (0.092) | (0.109) | (0.104) | (0.105) | (0.101) | (0.094) | (0.096) |
| Conscientiousness | -0.053 | -0.024 | -0.035 | -0.109 | -0.080 | -0.093 | -0.010 | 0.016 | 0.006 |
| Conscientiousness (SE) | (0.083) | (0.073) | (0.074) | (0.093) | (0.085) | (0.085) | (0.081) | (0.073) | (0.073) |
| Neuroticism | 0.058 | 0.073 | 0.077 | 0.086 | 0.102 | 0.107 | 0.050 | 0.065 | 0.068 |
| Neuroticism (SE) | (0.084) | (0.080) | (0.079) | (0.094) | (0.090) | (0.090) | (0.086) | (0.082) | (0.082) |
| Openness | 0.034 | 0.017 | 0.013 | 0.090 | 0.072 | 0.067 | -0.031 | -0.047 | -0.051 |
| Openness (SE) | (0.075) | (0.066) | (0.066) | (0.084) | (0.076) | (0.075) | (0.082) | (0.074) | (0.074) |
| AI Use Frequency | 0.037† | 0.048* | 0.043* | 0.052* | 0.063** | 0.057** | 0.024 | 0.034† | 0.029 |
| AI Use Frequency (SE) | (0.021) | (0.019) | (0.019) | (0.023) | (0.021) | (0.021) | (0.021) | (0.019) | (0.019) |
| Intercept | 4.352*** | 4.035*** | 4.047*** | 3.439*** | 3.107*** | 3.122*** | 4.691*** | 4.394*** | 4.406*** |
| Intercept (SE) | (0.708) | (0.654) | (0.650) | (0.789) | (0.738) | (0.733) | (0.692) | (0.644) | (0.641) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 |
| BIC | 1785.059 | 1645.963 | 1645.174 | 1918.366 | 1796.822 | 1793.457 | 1795.871 | 1679.062 | 1679.037 |
| Log Pseudolikelihood | -850.550 | -777.773 | -774.149 | -917.204 | -853.203 | -848.291 | -855.956 | -794.323 | -791.081 |
| Adj_R2 | 0.046 | 0.239 | 0.247 | 0.044 | 0.217 | 0.227 | 0.038 | 0.206 | 0.213 |
| △R2 |  | 0.193*** | 0.008** |  | 0.173*** | 0.010** |  | 0.168*** | 0.007* |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 5 (p. 50) — Training and Task Performance (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Overall | (4) Novelty | (5) Novelty | (6) Novelty | (7) Usefulness | (8) Usefulness | (9) Usefulness |
|---|---|---|---|---|---|---|---|---|---|
| Training |  |  | 0.215** |  |  | 0.280** |  |  | 0.210* |
| Training (SE) |  |  | (0.082) |  |  | (0.091) |  |  | (0.084) |
| ChatGPT4.0 |  | 0.185* | 0.174* |  | 0.228* | 0.213* |  | 0.156† | 0.145† |
| ChatGPT4.0 (SE) |  | (0.079) | (0.077) |  | (0.090) | (0.088) |  | (0.080) | (0.078) |
| Age | -0.003 | -0.001 | -0.001 | -0.003 | -0.001 | -0.001 | -0.008 | -0.007 | -0.007 |
| Age (SE) | (0.010) | (0.010) | (0.010) | (0.011) | (0.011) | (0.011) | (0.011) | (0.011) | (0.011) |
| Male | 0.054 | 0.062 | 0.065 | 0.062 | 0.071 | 0.076 | 0.034 | 0.040 | 0.043 |
| Male (SE) | (0.084) | (0.083) | (0.083) | (0.096) | (0.096) | (0.095) | (0.083) | (0.083) | (0.082) |
| Education | 0.053 | 0.059 | 0.060 | 0.075 | 0.082 | 0.083 | 0.091 | 0.096† | 0.096† |
| Education (SE) | (0.058) | (0.059) | (0.059) | (0.065) | (0.065) | (0.064) | (0.058) | (0.058) | (0.058) |
| Work Experience | -0.199† | -0.222† | -0.242* | -0.172 | -0.201 | -0.226 | -0.149 | -0.168 | -0.188 |
| Work Experience (SE) | (0.115) | (0.118) | (0.117) | (0.143) | (0.145) | (0.144) | (0.130) | (0.133) | (0.130) |
| IQ | 0.046* | 0.051** | 0.050** | 0.057** | 0.064** | 0.062** | 0.032† | 0.037* | 0.036* |
| IQ (SE) | (0.018) | (0.019) | (0.018) | (0.020) | (0.020) | (0.019) | (0.018) | (0.018) | (0.018) |
| Extraversion | 0.057 | 0.065 | 0.064 | 0.026 | 0.036 | 0.036 | 0.065 | 0.072 | 0.071 |
| Extraversion (SE) | (0.070) | (0.071) | (0.071) | (0.076) | (0.076) | (0.076) | (0.071) | (0.072) | (0.072) |
| Agreeableness | -0.025 | -0.049 | -0.027 | -0.019 | -0.048 | -0.019 | -0.028 | -0.048 | -0.026 |
| Agreeableness (SE) | (0.113) | (0.110) | (0.114) | (0.127) | (0.124) | (0.126) | (0.115) | (0.113) | (0.118) |
| Conscientiousness | -0.072 | -0.054 | -0.068 | -0.141 | -0.119 | -0.138 | -0.012 | 0.003 | -0.011 |
| Conscientiousness (SE) | (0.081) | (0.080) | (0.080) | (0.095) | (0.095) | (0.094) | (0.079) | (0.078) | (0.079) |
| Neuroticism | -0.106 | -0.116 | -0.110 | -0.097 | -0.108 | -0.101 | -0.116 | -0.123 | -0.118 |
| Neuroticism (SE) | (0.098) | (0.095) | (0.094) | (0.115) | (0.113) | (0.112) | (0.099) | (0.097) | (0.097) |
| Openness | -0.070 | -0.064 | -0.072 | 0.002 | 0.009 | -0.002 | -0.131 | -0.126 | -0.134 |
| Openness (SE) | (0.080) | (0.082) | (0.081) | (0.095) | (0.096) | (0.095) | (0.088) | (0.089) | (0.089) |
| AI Use Frequency | 0.049* | 0.048* | 0.041† | 0.068** | 0.066** | 0.057* | 0.032 | 0.031 | 0.023 |
| AI Use Frequency (SE) | (0.022) | (0.022) | (0.022) | (0.025) | (0.025) | (0.025) | (0.021) | (0.021) | (0.021) |
| Intercept | 6.041*** | 5.812*** | 5.735*** | 5.337*** | 5.055*** | 4.954*** | 6.344*** | 6.151*** | 6.076*** |
| Intercept (SE) | (0.850) | (0.857) | (0.855) | (0.974) | (0.982) | (0.974) | (0.825) | (0.837) | (0.837) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 |
| BIC | 1100.850 | 1101.514 | 1100.061 | 1206.671 | 1206.337 | 1202.395 | 1108.027 | 1110.342 | 1109.397 |
| Log Pseudolikelihood | -511.071 | -508.376 | -504.622 | -563.982 | -560.788 | -555.789 | -514.660 | -512.790 | -509.290 |
| Adj_R2 | 0.051 | 0.060 | 0.074 | 0.048 | 0.059 | 0.079 | 0.031 | 0.037 | 0.051 |
| △R2 |  | 0.009* | 0.014** |  | 0.011* | 0.020** |  | 0.006† | 0.014* |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 6 (p. 51) — Meta Analysis for Inequality (Experiment I)

Cells found on the page: 33/33 (table_cells).

| Group | Mean r | SD r | ρ | SD ρ | K | N | %Var | 80% CV LL | 80% CV UL | 95% CI LL | 95% CI UL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Human-Human | 0.274 | 0.046 | 0.387 | 0.051 | 2 | 74 | 1102 | 0.387 | 0.387 | 0.173 | 0.600 |
| AI-AI | 0.214 | 0.141 | 0.299 | 0.194 | 8 | 356 | 105 | 0.299 | 0.299 | 0.199 | 0.399 |
| Cross | 0.058 | 0.192 | 0.073 | 0.281 | 8 | 296 | 74.9 | -0.119 | 0.264 | -0.082 | 0.228 |

*Notes:* N = total sample size; Mean r= sample-size-weighted mean observed (uncorrected) correlation; SDr = sample-size-weighted observed standard deviation of correlations; ρ =mean true-score correlation corrected for unreliability (using local coefficients alpha for both variables); SDρ = standard deviation of corrected correlations; %Var = percentage of variance attributable to statistical artifacts; CVLL and CVUL = lower and upper bounds, respectively, of the 80% credibility interval; CILL and CIUL = lower and upper bounds, respectively, of the 95% confidence interval around the corrected mean correlation. The percentage of variance attributable to statistical artifacts can exceed 100% in a meta-analysis. This typically occurs when the observed variance across studies is smaller than the expected variance due to sampling error. Such an instance may suggest an overestimation of the true effect size variance or an underestimation of sampling error. It could also indicate an unusual level of homogeneity among study effects. In this analysis, percentages over 100% highlight the exceptionally low observed variance relative to the sampling error, which underscores the precision of the effect size estimates derived from our sample.

### Table 7 (p. 52) — Heterogeneity effects (Experiment I, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT*Education | 0.029 | 0.108 | -0.008 |  |  |  |  |  |  |  |  |  |
| ChatGPT*Education (SE) | (0.162) | (0.168) | (0.169) |  |  |  |  |  |  |  |  |  |
| ChatGPT*Work Experience |  |  |  | 0.150 | 0.098 | -0.030 |  |  |  |  |  |  |
| ChatGPT*Work Experience (SE) |  |  |  | (0.237) | (0.275) | (0.261) |  |  |  |  |  |  |
| ChatGPT*IQ |  |  |  |  |  |  | 0.073 | 0.068 | 0.075 |  |  |  |
| ChatGPT*IQ (SE) |  |  |  |  |  |  | (0.046) | (0.047) | (0.049) |  |  |  |
| ChatGPT*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.120† | 0.131 | 0.140† |
| ChatGPT*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.071) | (0.080) | (0.078) |
| ChatGPT | 1.131† | 0.830 | 1.281* | 1.159*** | 1.158*** | 1.266*** | 0.092 | 0.144 | 0.090 | 0.912*** | 0.859** | 0.878*** |
| ChatGPT (SE) | (0.580) | (0.605) | (0.612) | (0.153) | (0.193) | (0.170) | (0.734) | (0.749) | (0.782) | (0.229) | (0.260) | (0.253) |
| Education | -0.002 | -0.024 | 0.008 | 0.021 | 0.059 | 0.001 | 0.009 | 0.048 | -0.011 | 0.025 | 0.064 | 0.006 |
| Education (SE) | (0.155) | (0.162) | (0.163) | (0.073) | (0.089) | (0.079) | (0.074) | (0.088) | (0.079) | (0.073) | (0.088) | (0.079) |
| Work Experience | 0.057 | -0.013 | 0.002 | -0.055 | -0.084 | 0.024 | 0.016 | -0.049 | -0.041 | 0.060 | -0.007 | 0.004 |
| Work Experience (SE) | (0.133) | (0.159) | (0.143) | (0.239) | (0.266) | (0.261) | (0.135) | (0.161) | (0.146) | (0.133) | (0.159) | (0.143) |
| IQ | 0.056** | 0.060* | 0.040† | 0.054* | 0.058* | 0.041† | 0.008 | 0.015 | -0.009 | 0.055** | 0.058* | 0.039† |
| IQ (SE) | (0.021) | (0.024) | (0.023) | (0.021) | (0.024) | (0.023) | (0.040) | (0.042) | (0.041) | (0.021) | (0.023) | (0.022) |
| AI Use Frequency | 0.055 | 0.051 | 0.054 | 0.053 | 0.050 | 0.055 | 0.054 | 0.051 | 0.053 | -0.032 | -0.042 | -0.047 |
| AI Use Frequency (SE) | (0.035) | (0.040) | (0.037) | (0.035) | (0.040) | (0.037) | (0.034) | (0.040) | (0.037) | (0.063) | (0.070) | (0.070) |
| Intercept | 4.577*** | 3.185** | 5.130*** | 4.549*** | 2.930*** | 5.142*** | 5.178*** | 3.529*** | 5.843*** | 4.752*** | 3.171*** | 5.447*** |
| Intercept (SE) | (0.947) | (0.969) | (1.016) | (0.775) | (0.848) | (0.857) | (0.937) | (0.985) | (1.017) | (0.807) | (0.872) | (0.889) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 | 496 |
| BIC | 1565.453 | 1759.496 | 1643.539 | 1565.005 | 1759.770 | 1643.525 | 1561.816 | 1757.756 | 1640.283 | 1561.895 | 1757.056 | 1639.365 |
| Log pseudolikelihood | -729.971 | -826.992 | -769.013 | -729.747 | -827.129 | -769.007 | -728.152 | -826.122 | -767.386 | -728.192 | -825.772 | -766.926 |
| Adj_R2 | 0.234 | 0.191 | 0.216 | 0.235 | 0.190 | 0.216 | 0.240 | 0.194 | 0.222 | 0.240 | 0.195 | 0.223 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 8 (p. 53) — Heterogeneity effects (Experiment I, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ChatGPT4.0*Education | 0.261† | 0.322† | 0.304† |  |  |  |  |  |  |  |  |  |
| ChatGPT4.0*Education (SE) | (0.155) | (0.186) | (0.167) |  |  |  |  |  |  |  |  |  |
| ChatGPT4.0*Work Experience |  |  |  | 0.165 | 0.048 | 0.146 |  |  |  |  |  |  |
| ChatGPT4.0*Work Experience (SE) |  |  |  | (0.236) | (0.305) | (0.258) |  |  |  |  |  |  |
| ChatGPT4.0*IQ |  |  |  |  |  |  | -0.051 | -0.067 | -0.052 |  |  |  |
| ChatGPT4.0*IQ (SE) |  |  |  |  |  |  | (0.050) | (0.055) | (0.055) |  |  |  |
| ChatGPT4.0*AI Use Frequency |  |  |  |  |  |  |  |  |  | -0.146† | -0.173* | -0.136† |
| ChatGPT4.0*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.076) | (0.088) | (0.082) |
| ChatGPT4.0 | -0.680 | -0.785 | -0.812 | 0.158 | 0.329 | 0.188 | 1.051 | 1.399 | 1.088 | 0.602* | 0.778** | 0.598* |
| ChatGPT4.0 (SE) | (0.547) | (0.660) | (0.596) | (0.164) | (0.217) | (0.174) | (0.799) | (0.864) | (0.891) | (0.241) | (0.281) | (0.254) |
| Education | -0.251† | -0.224 | -0.296† | -0.074 | -0.010 | -0.091 | -0.059 | 0.012 | -0.076 | -0.069 | -0.001 | -0.086 |
| Education (SE) | (0.142) | (0.176) | (0.155) | (0.079) | (0.100) | (0.087) | (0.080) | (0.102) | (0.089) | (0.077) | (0.097) | (0.086) |
| Work Experience | 0.040 | -0.031 | -0.021 | -0.038 | -0.040 | -0.086 | 0.113 | 0.062 | 0.055 | 0.073 | 0.009 | 0.013 |
| Work Experience (SE) | (0.138) | (0.174) | (0.150) | (0.202) | (0.254) | (0.222) | (0.152) | (0.196) | (0.164) | (0.138) | (0.175) | (0.149) |
| IQ | 0.087*** | 0.085** | 0.070* | 0.081** | 0.081** | 0.064* | 0.106** | 0.109** | 0.089* | 0.088*** | 0.085** | 0.070* |
| IQ (SE) | (0.025) | (0.028) | (0.028) | (0.026) | (0.029) | (0.029) | (0.039) | (0.040) | (0.044) | (0.024) | (0.027) | (0.028) |
| AI Use Frequency | 0.079* | 0.076 | 0.089* | 0.080* | 0.082† | 0.091* | 0.088* | 0.087† | 0.099* | 0.157* | 0.169* | 0.163* |
| AI Use Frequency (SE) | (0.039) | (0.046) | (0.041) | (0.039) | (0.047) | (0.042) | (0.039) | (0.046) | (0.041) | (0.061) | (0.069) | (0.066) |
| Intercept | 5.924*** | 4.358*** | 6.984*** | 5.364*** | 3.609*** | 6.314*** | 5.114*** | 3.349*** | 6.068*** | 4.937*** | 3.158*** | 5.919*** |
| Intercept (SE) | (0.989) | (1.066) | (1.114) | (0.807) | (0.923) | (0.895) | (0.879) | (0.975) | (0.981) | (0.816) | (0.939) | (0.914) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 | 352 |
| BIC | 1072.419 | 1229.617 | 1118.638 | 1075.603 | 1233.179 | 1122.678 | 1074.782 | 1231.766 | 1121.811 | 1071.191 | 1228.757 | 1119.277 |
| Log pseudolikelihood | -486.369 | -564.968 | -509.478 | -487.960 | -566.748 | -511.498 | -487.550 | -566.042 | -511.065 | -485.755 | -564.538 | -509.798 |
| Adj_R2 | 0.098 | 0.098 | 0.105 | 0.089 | 0.089 | 0.095 | 0.091 | 0.093 | 0.097 | 0.101 | 0.100 | 0.103 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 9 (p. 54) — Heterogeneity effects (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Training*Education | 0.032 | -0.063 | 0.062 |  |  |  |  |  |  |  |  |  |
| Training*Education (SE) | (0.077) | (0.086) | (0.079) |  |  |  |  |  |  |  |  |  |
| Training*Work Experience |  |  |  | 0.005 | -0.148 | 0.032 |  |  |  |  |  |  |
| Training*Work Experience (SE) |  |  |  | (0.144) | (0.163) | (0.147) |  |  |  |  |  |  |
| Training*IQ |  |  |  |  |  |  | -0.057† | -0.039 | -0.064* |  |  |  |
| Training*IQ (SE) |  |  |  |  |  |  | (0.031) | (0.034) | (0.029) |  |  |  |
| Training*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.042 | 0.008 | 0.019 |
| Training*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.039) | (0.045) | (0.038) |
| Training | 0.091 | 0.527 | -0.032 | 0.214* | 0.340** | 0.197† | 1.104* | 0.901† | 1.208** | 0.115 | 0.263† | 0.165 |
| Training (SE) | (0.315) | (0.352) | (0.318) | (0.099) | (0.111) | (0.103) | (0.491) | (0.547) | (0.459) | (0.131) | (0.144) | (0.133) |
| ChatGPT | 0.776*** | 0.782*** | 0.723*** | 0.776*** | 0.785*** | 0.722*** | 0.768*** | 0.779*** | 0.714*** | 0.770*** | 0.782*** | 0.720*** |
| ChatGPT (SE) | (0.081) | (0.091) | (0.083) | (0.081) | (0.091) | (0.083) | (0.081) | (0.092) | (0.083) | (0.081) | (0.091) | (0.083) |
| Education | 0.015 | 0.097† | 0.017 | 0.025 | 0.076 | 0.037 | 0.018 | 0.071 | 0.028 | 0.028 | 0.077 | 0.038 |
| Education (SE) | (0.050) | (0.059) | (0.050) | (0.045) | (0.052) | (0.045) | (0.045) | (0.053) | (0.045) | (0.045) | (0.053) | (0.046) |
| Work Experience | -0.040 | -0.008 | 0.012 | -0.044 | 0.049 | -0.005 | -0.063 | -0.017 | -0.017 | -0.043 | -0.003 | 0.006 |
| Work Experience (SE) | (0.094) | (0.112) | (0.106) | (0.106) | (0.124) | (0.118) | (0.094) | (0.113) | (0.105) | (0.094) | (0.112) | (0.106) |
| IQ | 0.049*** | 0.059*** | 0.041** | 0.049*** | 0.059*** | 0.041** | 0.068*** | 0.073*** | 0.062*** | 0.049*** | 0.060*** | 0.041** |
| IQ (SE) | (0.014) | (0.014) | (0.014) | (0.014) | (0.014) | (0.014) | (0.017) | (0.017) | (0.017) | (0.014) | (0.014) | (0.014) |
| AI Use Frequency | 0.043* | 0.057** | 0.029 | 0.043* | 0.057** | 0.029 | 0.042* | 0.056** | 0.028 | 0.028 | 0.054* | 0.022 |
| AI Use Frequency (SE) | (0.019) | (0.021) | (0.019) | (0.019) | (0.021) | (0.019) | (0.019) | (0.021) | (0.019) | (0.024) | (0.026) | (0.024) |
| Intercept | 4.094*** | 3.029*** | 4.498*** | 4.047*** | 3.123*** | 4.405*** | 3.697*** | 2.879*** | 4.013*** | 4.010*** | 3.115*** | 4.389*** |
| Intercept (SE) | (0.656) | (0.728) | (0.656) | (0.651) | (0.731) | (0.642) | (0.646) | (0.735) | (0.639) | (0.656) | (0.738) | (0.644) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 | 638 |
| BIC | 1651.464 | 1799.403 | 1684.900 | 1651.631 | 1799.039 | 1685.446 | 1647.368 | 1798.281 | 1680.384 | 1650.476 | 1799.882 | 1685.278 |
| Log pseudolikelihood | -774.065 | -848.035 | -790.783 | -774.149 | -847.853 | -791.056 | -772.017 | -847.474 | -788.525 | -773.571 | -848.274 | -790.973 |
| Adj_R2 | 0.246 | 0.227 | 0.212 | 0.245 | 0.227 | 0.211 | 0.250 | 0.228 | 0.218 | 0.247 | 0.226 | 0.212 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 10 (p. 55) — Heterogeneity effects (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness | (4) Overall | (5) Novelty | (6) Usefulness | (7) Overall | (8) Novelty | (9) Usefulness | (10) Overall | (11) Novelty | (12) Usefulness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Training*Education | 0.022 | -0.059 | 0.034 |  |  |  |  |  |  |  |  |  |
| Training*Education (SE) | (0.093) | (0.101) | (0.092) |  |  |  |  |  |  |  |  |  |
| Training*Work Experience |  |  |  | 0.178 | 0.004 | 0.217 |  |  |  |  |  |  |
| Training*Work Experience (SE) |  |  |  | (0.170) | (0.192) | (0.173) |  |  |  |  |  |  |
| Training*IQ |  |  |  |  |  |  | -0.092* | -0.071 | -0.085* |  |  |  |
| Training*IQ (SE) |  |  |  |  |  |  | (0.040) | (0.043) | (0.039) |  |  |  |
| Training*AI Use Frequency |  |  |  |  |  |  |  |  |  | 0.037 | -0.015 | 0.015 |
| Training*AI Use Frequency (SE) |  |  |  |  |  |  |  |  |  | (0.043) | (0.049) | (0.042) |
| Training | 0.129 | 0.510 | 0.080 | 0.149 | 0.279* | 0.129 | 1.656* | 1.386* | 1.548* | 0.128 | 0.316* | 0.174 |
| Training (SE) | (0.373) | (0.405) | (0.366) | (0.103) | (0.115) | (0.106) | (0.648) | (0.696) | (0.621) | (0.137) | (0.150) | (0.141) |
| ChatGPT4.0 | 0.173* | 0.215* | 0.144† | 0.162* | 0.213* | 0.130 | 0.178* | 0.217* | 0.149† | 0.174* | 0.213* | 0.145† |
| ChatGPT4.0 (SE) | (0.077) | (0.088) | (0.078) | (0.078) | (0.088) | (0.079) | (0.077) | (0.087) | (0.078) | (0.077) | (0.088) | (0.078) |
| Education | 0.049 | 0.112 | 0.080 | 0.058 | 0.083 | 0.094 | 0.034 | 0.063 | 0.073 | 0.061 | 0.082 | 0.097† |
| Education (SE) | (0.075) | (0.081) | (0.071) | (0.058) | (0.065) | (0.058) | (0.059) | (0.066) | (0.057) | (0.059) | (0.065) | (0.058) |
| Work Experience | -0.240* | -0.233 | -0.184 | -0.340* | -0.228 | -0.307* | -0.298** | -0.270† | -0.240† | -0.245* | -0.225 | -0.189 |
| Work Experience (SE) | (0.117) | (0.144) | (0.131) | (0.140) | (0.174) | (0.151) | (0.113) | (0.145) | (0.126) | (0.118) | (0.144) | (0.131) |
| IQ | 0.050** | 0.061** | 0.036* | 0.051** | 0.063** | 0.037* | 0.104*** | 0.104*** | 0.086** | 0.050** | 0.063** | 0.036* |
| IQ (SE) | (0.019) | (0.020) | (0.018) | (0.018) | (0.019) | (0.018) | (0.030) | (0.030) | (0.031) | (0.018) | (0.019) | (0.018) |
| AI Use Frequency | 0.040† | 0.057* | 0.023 | 0.039† | 0.056* | 0.022 | 0.039† | 0.056* | 0.022 | 0.022 | 0.064† | 0.016 |
| AI Use Frequency (SE) | (0.022) | (0.025) | (0.021) | (0.022) | (0.025) | (0.021) | (0.022) | (0.025) | (0.021) | (0.029) | (0.033) | (0.030) |
| Intercept | 5.789*** | 4.811*** | 6.157*** | 5.764*** | 4.955*** | 6.111*** | 4.771*** | 4.215*** | 5.181*** | 5.684*** | 4.975*** | 6.055*** |
| Intercept (SE) | (0.881) | (0.982) | (0.882) | (0.857) | (0.976) | (0.838) | (0.914) | (1.042) | (0.919) | (0.862) | (0.977) | (0.839) |
| Control | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| Task | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| N | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 | 426 |
| BIC | 1106.054 | 1208.101 | 1115.312 | 1104.945 | 1208.450 | 1113.739 | 1098.931 | 1205.140 | 1109.397 | 1105.376 | 1208.354 | 1115.332 |
| Log pseudolikelihood | -504.591 | -555.615 | -509.220 | -504.037 | -555.789 | -508.434 | -501.030 | -554.135 | -506.263 | -504.252 | -555.742 | -509.231 |
| Adj_R2 | 0.072 | 0.078 | 0.049 | 0.075 | 0.077 | 0.052 | 0.088 | 0.084 | 0.062 | 0.074 | 0.077 | 0.048 |

*Notes:* Note. Robust standard errors in parentheses. Control variables include Age, Male, Extraversion, Agreeableness, Conscientiousness, Neuroticism, Openness. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 11 (p. 56) — Perception of Human-AI Collaboration (Experiment II, including Human condition)

Cells found on the page: 60/60 (table_cells).

|  | (1) Continue Using AI | (2) Continue Using AI | (3) Creative Self-efficacy | (4) Creative Self-efficacy | (5) Employability | (6) Employability | (7) Career Anxiety | (8) Career Anxiety | (9) Fatigue | (10) Fatigue |
|---|---|---|---|---|---|---|---|---|---|---|
| Training |  | 0.265* |  | 0.234* |  | 0.320** |  | -0.044 |  | 0.027 |
| Training (SE) |  | (0.111) |  | (0.109) |  | (0.112) |  | (0.194) |  | (0.128) |
| ChatGPT | 0.113 | -0.027 | 0.244* | 0.121 | 0.083 | -0.086 | -0.043 | -0.020 | -0.511*** | -0.525*** |
| ChatGPT (SE) | (0.095) | (0.117) | (0.110) | (0.126) | (0.104) | (0.122) | (0.170) | (0.196) | (0.119) | (0.139) |
| Age | 0.004 | 0.004 | 0.010 | 0.009 | 0.009 | 0.009 | -0.002 | -0.002 | -0.004 | -0.004 |
| Age (SE) | (0.010) | (0.010) | (0.011) | (0.011) | (0.010) | (0.009) | (0.016) | (0.016) | (0.012) | (0.012) |
| Male | 0.084 | 0.089 | -0.015 | -0.011 | 0.102 | 0.108 | -0.227 | -0.228 | 0.198 | 0.198 |
| Male (SE) | (0.097) | (0.097) | (0.102) | (0.102) | (0.105) | (0.104) | (0.178) | (0.178) | (0.123) | (0.123) |
| Education | 0.031 | 0.034 | -0.046 | -0.043 | 0.066 | 0.070 | 0.089 | 0.089 | 0.115 | 0.115 |
| Education (SE) | (0.062) | (0.060) | (0.060) | (0.059) | (0.063) | (0.062) | (0.105) | (0.105) | (0.075) | (0.075) |
| Work Experience | -0.057 | -0.076 | 0.315* | 0.298† | 0.234† | 0.211 | -0.411† | -0.408† | -0.140 | -0.142 |
| Work Experience (SE) | (0.145) | (0.143) | (0.159) | (0.159) | (0.133) | (0.134) | (0.219) | (0.219) | (0.156) | (0.156) |
| IQ | -0.016 | -0.016 | -0.047* | -0.047* | -0.019 | -0.018 | -0.037 | -0.037 | 0.018 | 0.019 |
| IQ (SE) | (0.020) | (0.020) | (0.020) | (0.021) | (0.018) | (0.019) | (0.029) | (0.029) | (0.027) | (0.027) |
| Extraversion | 0.058 | 0.057 | 0.185* | 0.185* | 0.193* | 0.192* | -0.061 | -0.061 | -0.032 | -0.032 |
| Extraversion (SE) | (0.082) | (0.081) | (0.092) | (0.092) | (0.097) | (0.096) | (0.147) | (0.148) | (0.116) | (0.116) |
| Agreeableness | 0.090 | 0.102 | -0.337* | -0.326* | 0.020 | 0.035 | -0.028 | -0.030 | -0.126 | -0.125 |
| Agreeableness (SE) | (0.128) | (0.125) | (0.132) | (0.131) | (0.154) | (0.151) | (0.217) | (0.217) | (0.151) | (0.151) |
| Conscientiousness | 0.242* | 0.233* | -0.075 | -0.082 | 0.277* | 0.267* | 0.139 | 0.141 | 0.009 | 0.008 |
| Conscientiousness (SE) | (0.112) | (0.109) | (0.103) | (0.101) | (0.116) | (0.115) | (0.177) | (0.176) | (0.146) | (0.146) |
| Neuroticism | 0.056 | 0.059 | -0.188† | -0.185† | 0.008 | 0.013 | 0.262 | 0.261 | 0.164 | 0.164 |
| Neuroticism (SE) | (0.101) | (0.100) | (0.112) | (0.111) | (0.118) | (0.118) | (0.181) | (0.181) | (0.126) | (0.126) |
| Openness | 0.150 | 0.148 | 1.043*** | 1.041*** | 0.423*** | 0.421*** | -0.051 | -0.051 | -0.020 | -0.020 |
| Openness (SE) | (0.094) | (0.093) | (0.109) | (0.109) | (0.105) | (0.106) | (0.165) | (0.166) | (0.116) | (0.116) |
| AI Use Frequency | 0.074** | 0.067* | 0.068* | 0.061* | 0.011 | 0.002 | 0.008 | 0.010 | -0.041 | -0.042 |
| AI Use Frequency (SE) | (0.027) | (0.027) | (0.027) | (0.028) | (0.027) | (0.027) | (0.047) | (0.048) | (0.032) | (0.032) |
| Intercept | 3.822*** | 3.818*** | 2.789** | 2.785** | 1.476† | 1.471† | 4.059** | 4.060** | 3.898*** | 3.897*** |
| Intercept (SE) | (0.828) | (0.824) | (0.893) | (0.884) | (0.830) | (0.833) | (1.370) | (1.370) | (0.985) | (0.987) |
| Obs. | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 | 322 |
| BIC | 836.506 | 836.287 | 876.306 | 877.949 | 868.126 | 865.910 | 1191.870 | 1197.591 | 941.997 | 947.728 |
| Log Pseudolikelihood | -380.719 | -377.722 | -400.619 | -398.553 | -396.528 | -392.533 | -558.400 | -558.374 | -433.464 | -433.442 |
| Adj_R2 | 0.085 | 0.099 | 0.426 | 0.432 | 0.262 | 0.278 | 0.008 | 0.005 | 0.073 | 0.070 |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 12 (p. 57) — Perception of Human-AI Collaboration (Experiment II, only conditions using AI)

Cells found on the page: 60/60 (table_cells).

|  | (1) Continue Using AI | (2) Continue Using AI | (3) Creative Self-efficacy | (4) Creative Self-efficacy | (5) Employability | (6) Employability | (7) Career Anxiety | (8) Career Anxiety | (9) Fatigue | (10) Fatigue |
|---|---|---|---|---|---|---|---|---|---|---|
| Training |  | 0.260* |  | 0.194† |  | 0.293** |  | -0.080 |  | -0.014 |
| Training (SE) |  | (0.110) |  | (0.109) |  | (0.112) |  | (0.198) |  | (0.127) |
| ChatGPT4.0 | 0.228* | 0.214† | 0.264* | 0.253* | 0.360** | 0.345** | 0.077 | 0.081 | -0.082 | -0.081 |
| ChatGPT4.0 (SE) | (0.114) | (0.112) | (0.109) | (0.108) | (0.113) | (0.111) | (0.199) | (0.200) | (0.124) | (0.125) |
| Age | 0.002 | 0.002 | 0.007 | 0.007 | 0.009 | 0.009 | 0.009 | 0.009 | -0.015 | -0.015 |
| Age (SE) | (0.013) | (0.013) | (0.013) | (0.013) | (0.011) | (0.011) | (0.019) | (0.019) | (0.014) | (0.014) |
| Male | 0.033 | 0.036 | -0.082 | -0.079 | 0.133 | 0.136 | -0.173 | -0.174 | 0.072 | 0.071 |
| Male (SE) | (0.122) | (0.120) | (0.116) | (0.116) | (0.123) | (0.122) | (0.207) | (0.208) | (0.140) | (0.140) |
| Education | 0.096 | 0.098 | -0.007 | -0.005 | 0.066 | 0.069 | 0.075 | 0.074 | 0.098 | 0.098 |
| Education (SE) | (0.087) | (0.083) | (0.069) | (0.067) | (0.081) | (0.079) | (0.127) | (0.127) | (0.101) | (0.101) |
| Work Experience | -0.005 | -0.036 | 0.282 | 0.259 | 0.253† | 0.219 | -0.426 | -0.417 | -0.063 | -0.061 |
| Work Experience (SE) | (0.183) | (0.180) | (0.175) | (0.177) | (0.147) | (0.149) | (0.275) | (0.275) | (0.175) | (0.174) |
| IQ | 0.012 | 0.011 | -0.030 | -0.031 | 0.006 | 0.004 | 0.003 | 0.003 | -0.018 | -0.018 |
| IQ (SE) | (0.027) | (0.028) | (0.024) | (0.025) | (0.024) | (0.025) | (0.039) | (0.040) | (0.037) | (0.037) |
| Extraversion | 0.070 | 0.066 | 0.339*** | 0.336*** | 0.265* | 0.261* | -0.000 | 0.001 | -0.157 | -0.157 |
| Extraversion (SE) | (0.102) | (0.101) | (0.096) | (0.097) | (0.113) | (0.110) | (0.178) | (0.179) | (0.141) | (0.141) |
| Agreeableness | 0.103 | 0.124 | -0.396** | -0.380** | -0.114 | -0.090 | -0.096 | -0.103 | -0.197 | -0.198 |
| Agreeableness (SE) | (0.146) | (0.140) | (0.132) | (0.131) | (0.180) | (0.177) | (0.263) | (0.264) | (0.176) | (0.176) |
| Conscientiousness | 0.267† | 0.252† | 0.067 | 0.055 | 0.326* | 0.308* | 0.152 | 0.157 | 0.057 | 0.058 |
| Conscientiousness (SE) | (0.153) | (0.149) | (0.105) | (0.104) | (0.145) | (0.145) | (0.228) | (0.227) | (0.184) | (0.185) |
| Neuroticism | -0.024 | -0.022 | -0.233† | -0.232† | -0.001 | 0.001 | 0.263 | 0.263 | 0.263† | 0.263† |
| Neuroticism (SE) | (0.129) | (0.126) | (0.122) | (0.121) | (0.150) | (0.149) | (0.236) | (0.236) | (0.158) | (0.159) |
| Openness | 0.117 | 0.112 | 0.860*** | 0.855*** | 0.467*** | 0.461*** | 0.010 | 0.012 | 0.051 | 0.052 |
| Openness (SE) | (0.114) | (0.113) | (0.120) | (0.120) | (0.123) | (0.124) | (0.195) | (0.195) | (0.134) | (0.134) |
| AI Use Frequency | 0.063† | 0.054† | 0.067* | 0.060* | 0.003 | -0.007 | 0.012 | 0.015 | -0.028 | -0.028 |
| AI Use Frequency (SE) | (0.032) | (0.032) | (0.030) | (0.030) | (0.031) | (0.031) | (0.057) | (0.058) | (0.035) | (0.035) |
| Intercept | 3.328** | 3.241** | 2.565** | 2.501* | 0.972 | 0.875 | 2.885 | 2.911 | 4.393*** | 4.397*** |
| Intercept (SE) | (1.097) | (1.093) | (0.985) | (0.977) | (1.088) | (1.113) | (1.870) | (1.872) | (1.106) | (1.114) |
| Obs. | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 | 214 |
| BIC | 581.126 | 580.963 | 558.073 | 560.040 | 578.675 | 576.897 | 814.315 | 819.508 | 627.942 | 633.295 |
| Log Pseudolikelihood | -255.684 | -252.920 | -244.158 | -242.458 | -254.458 | -250.887 | -372.279 | -372.192 | -279.092 | -279.086 |
| Adj_R2 | 0.092 | 0.111 | 0.464 | 0.470 | 0.306 | 0.326 | -0.024 | -0.028 | 0.065 | 0.060 |

*Notes:* Note: Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 13-1 (p. 58) — Pattern Analysis (Experiment I)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness |
|---|---|---|---|
| Type1 | 0.667** | 0.669** | 0.708*** |
| Type1 (SE) | (0.205) | (0.247) | (0.213) |
| Type2 | 0.492* | 0.349 | 0.554** |
| Type2 (SE) | (0.198) | (0.228) | (0.205) |
| ChatGPT4.0 | 0.236* | 0.380** | 0.247* |
| ChatGPT4.0 (SE) | (0.110) | (0.138) | (0.116) |
| Age | -0.002 | 0.004 | -0.007 |
| Age (SE) | (0.012) | (0.015) | (0.013) |
| Male | 0.074 | 0.034 | 0.112 |
| Male (SE) | (0.125) | (0.155) | (0.138) |
| Education | -0.059 | -0.007 | -0.070 |
| Education (SE) | (0.077) | (0.099) | (0.085) |
| Work Experience | 0.146 | 0.096 | 0.095 |
| Work Experience (SE) | (0.141) | (0.181) | (0.153) |
| IQ | 0.066** | 0.064* | 0.047† |
| IQ (SE) | (0.023) | (0.026) | (0.026) |
| Extraversion | 0.003 | 0.004 | 0.012 |
| Extraversion (SE) | (0.092) | (0.115) | (0.099) |
| Agreeableness | -0.111 | -0.180 | -0.252* |
| Agreeableness (SE) | (0.111) | (0.132) | (0.119) |
| Conscientiousness | 0.025 | 0.054 | 0.067 |
| Conscientiousness (SE) | (0.117) | (0.139) | (0.128) |
| Neuroticism | -0.022 | -0.061 | -0.065 |
| Neuroticism (SE) | (0.087) | (0.114) | (0.094) |
| Openness | 0.107 | 0.268† | 0.079 |
| Openness (SE) | (0.121) | (0.144) | (0.127) |
| AI Use Frequency | 0.053 | 0.052 | 0.062 |
| AI Use Frequency (SE) | (0.038) | (0.047) | (0.039) |
| Intercept | 5.355*** | 3.857*** | 6.309*** |
| Intercept (SE) | (0.809) | (0.918) | (0.884) |
| Task | Yes | Yes | Yes |
| Obs. | 350 | 350 | 350 |
| BIC | 1064.108 | 1224.509 | 1110.065 |
| Log Pseudolikelihood | -479.333 | -559.533 | -502.311 |
| Adj_R2 | 0.120 | 0.109 | 0.126 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 13-2 (p. 59) — Pattern Analysis (Experiment II)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Novelty | (3) Usefulness |
|---|---|---|---|
| Type1 | 1.011*** | 1.029*** | 0.823*** |
| Type1 (SE) | (0.209) | (0.233) | (0.198) |
| Type2 | 0.768*** | 0.776*** | 0.581** |
| Type2 (SE) | (0.206) | (0.229) | (0.194) |
| Training | 0.082 | 0.165† | 0.083 |
| Training (SE) | (0.089) | (0.097) | (0.092) |
| ChatGPT4.0 | 0.146† | 0.187* | 0.118 |
| ChatGPT4.0 (SE) | (0.075) | (0.085) | (0.077) |
| Age | 0.002 | 0.004 | -0.006 |
| Age (SE) | (0.008) | (0.010) | (0.010) |
| Male | 0.067 | 0.094 | 0.042 |
| Male (SE) | (0.080) | (0.094) | (0.081) |
| Education | 0.058 | 0.083 | 0.095 |
| Education (SE) | (0.058) | (0.064) | (0.058) |
| Work Experience | -0.240* | -0.237† | -0.175 |
| Work Experience (SE) | (0.109) | (0.139) | (0.126) |
| IQ | 0.033† | 0.045* | 0.021 |
| IQ (SE) | (0.017) | (0.019) | (0.017) |
| Extraversion | 0.098 | 0.092 | 0.085 |
| Extraversion (SE) | (0.072) | (0.076) | (0.074) |
| Agreeableness | 0.002 | 0.013 | -0.003 |
| Agreeableness (SE) | (0.110) | (0.122) | (0.116) |
| Conscientiousness | -0.055 | -0.134 | 0.006 |
| Conscientiousness (SE) | (0.079) | (0.094) | (0.078) |
| Neuroticism | -0.061 | -0.051 | -0.079 |
| Neuroticism (SE) | (0.092) | (0.108) | (0.096) |
| Openness | -0.085 | -0.027 | -0.139 |
| Openness (SE) | (0.079) | (0.093) | (0.087) |
| AI Use Frequency | 0.032 | 0.056* | 0.010 |
| AI Use Frequency (SE) | (0.021) | (0.025) | (0.021) |
| Intercept | 4.847*** | 3.967*** | 5.457*** |
| Intercept (SE) | (0.867) | (0.980) | (0.847) |
| Task | Yes | Yes | Yes |
| Obs. | 416 | 416 | 416 |
| BIC | 1055.545 | 1158.693 | 1074.296 |
| Log Pseudolikelihood | -476.512 | -528.086 | -485.887 |
| Adj_R2 | 0.134 | 0.139 | 0.087 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 14 (p. 60) — Two-sample T Test with Equal Variances (Experiment II)

Cells found on the page: 40/40 (table_cells).

| Variables | ChatGPT Only N | ChatGPT Only Mean | ChatGPT+Training N | ChatGPT+Training Mean | MeanDiff |
|---|---|---|---|---|---|
| Interactive Round | 201 | 6.174 | 215 | 7.837 | -1.663*** |
| Total Prompt Length | 201 | 347.403 | 215 | 451.214 | -103.811*** |
| First Prompt Length | 201 | 95.209 | 215 | 120.912 | -25.703*** |
| JS divergence | 201 | 0.513 | 215 | 0.491 | 0.022*** |
| Question Diversity | 201 | 5.259 | 215 | 5.735 | -0.476** |
| Question Depth | 201 | 5.861 | 215 | 6.474 | -0.614*** |
| Question Clarity | 201 | 6.592 | 215 | 7.126 | -0.534*** |
| Feedback | 201 | 3.388 | 215 | 4.898 | -1.510*** |

### Table 15-1 (p. 61) — Utilization Rate (Experiment I)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Utilization Rate sq |  | -4.139*** |  | -4.301*** |  | -3.984*** |
| Utilization Rate sq (SE) |  | (0.839) |  | (0.981) |  | (0.911) |
| Utilization Rate | 1.666*** | 6.561*** | 1.604*** | 6.690*** | 1.740*** | 6.452*** |
| Utilization Rate (SE) | (0.266) | (1.083) | (0.323) | (1.250) | (0.275) | (1.175) |
| ChatGPT4.0 | 0.143 | 0.058 | 0.257* | 0.168 | 0.157 | 0.075 |
| ChatGPT4.0 (SE) | (0.098) | (0.095) | (0.128) | (0.128) | (0.106) | (0.103) |
| Age | -0.005 | -0.005 | 0.003 | 0.003 | -0.010 | -0.010 |
| Age (SE) | (0.011) | (0.010) | (0.013) | (0.013) | (0.013) | (0.011) |
| Male | 0.026 | -0.010 | -0.017 | -0.055 | 0.064 | 0.029 |
| Male (SE) | (0.122) | (0.115) | (0.154) | (0.147) | (0.135) | (0.129) |
| Education | 0.031 | 0.005 | 0.095 | 0.068 | 0.021 | -0.004 |
| Education (SE) | (0.070) | (0.065) | (0.091) | (0.088) | (0.080) | (0.075) |
| Work Experience | 0.125 | 0.189 | 0.057 | 0.124 | 0.075 | 0.137 |
| Work Experience (SE) | (0.130) | (0.120) | (0.169) | (0.160) | (0.138) | (0.129) |
| IQ | 0.050* | 0.032† | 0.048* | 0.030 | 0.031 | 0.014 |
| IQ (SE) | (0.020) | (0.019) | (0.024) | (0.024) | (0.022) | (0.021) |
| Extraversion | -0.090 | -0.083 | -0.104 | -0.097 | -0.081 | -0.074 |
| Extraversion (SE) | (0.087) | (0.084) | (0.112) | (0.111) | (0.093) | (0.090) |
| Agreeableness | -0.092 | -0.096 | -0.140 | -0.144 | -0.237* | -0.240* |
| Agreeableness (SE) | (0.099) | (0.094) | (0.120) | (0.119) | (0.108) | (0.105) |
| Conscientiousness | 0.050 | 0.083 | 0.100 | 0.134 | 0.088 | 0.120 |
| Conscientiousness (SE) | (0.107) | (0.101) | (0.131) | (0.129) | (0.117) | (0.111) |
| Neuroticism | -0.028 | -0.024 | -0.062 | -0.059 | -0.071 | -0.068 |
| Neuroticism (SE) | (0.086) | (0.081) | (0.115) | (0.109) | (0.094) | (0.090) |
| Openness | 0.175 | 0.203† | 0.321* | 0.350* | 0.155 | 0.181† |
| Openness (SE) | (0.113) | (0.108) | (0.143) | (0.140) | (0.115) | (0.109) |
| AI Use Frequency | 0.076* | 0.040 | 0.075† | 0.038 | 0.086* | 0.052 |
| AI Use Frequency (SE) | (0.035) | (0.033) | (0.044) | (0.043) | (0.037) | (0.036) |
| Intercept | 4.587*** | 3.644*** | 2.923** | 1.943* | 5.550*** | 4.642*** |
| Intercept (SE) | (0.724) | (0.728) | (0.896) | (0.973) | (0.796) | (0.791) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 350 | 350 | 350 | 350 | 350 | 350 |
| BIC | 1016.490 | 984.747 | 1196.242 | 1178.272 | 1065.051 | 1040.899 |
| Log Pseudolikelihood | -458.452 | -439.652 | -548.328 | -536.415 | -482.733 | -467.728 |
| Adj_R2 | 0.221 | 0.299 | 0.167 | 0.219 | 0.221 | 0.283 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Table 15-2 (p. 62) — Utilization Rate (Experiment II)

Cells found on the page: 60/60 (table_cells).

|  | (1) Overall | (2) Overall | (3) Novelty | (4) Novelty | (5) Usefulness | (6) Usefulness |
|---|---|---|---|---|---|---|
| Utilization Rate sq |  | -2.190** |  | -2.880** |  | -1.921* |
| Utilization Rate sq (SE) |  | (0.834) |  | (0.915) |  | (0.880) |
| Utilization Rate | 0.635** | 3.217** | 0.481† | 3.876** | 0.710** | 2.974** |
| Utilization Rate (SE) | (0.233) | (1.074) | (0.254) | (1.182) | (0.235) | (1.138) |
| Training | 0.182* | 0.109 | 0.277** | 0.182† | 0.161† | 0.098 |
| Training (SE) | (0.085) | (0.092) | (0.095) | (0.099) | (0.087) | (0.097) |
| ChatGPT4.0 | 0.166* | 0.128 | 0.209* | 0.159† | 0.130† | 0.097 |
| ChatGPT4.0 (SE) | (0.078) | (0.078) | (0.089) | (0.088) | (0.078) | (0.079) |
| Age | 0.002 | 0.002 | 0.003 | 0.004 | -0.005 | -0.004 |
| Age (SE) | (0.010) | (0.010) | (0.011) | (0.011) | (0.012) | (0.012) |
| Male | 0.068 | 0.046 | 0.093 | 0.064 | 0.042 | 0.022 |
| Male (SE) | (0.084) | (0.083) | (0.097) | (0.097) | (0.083) | (0.082) |
| Education | 0.047 | 0.029 | 0.075 | 0.051 | 0.080 | 0.065 |
| Education (SE) | (0.058) | (0.057) | (0.064) | (0.063) | (0.057) | (0.057) |
| Work Experience | -0.259* | -0.248* | -0.247† | -0.232 | -0.211 | -0.201 |
| Work Experience (SE) | (0.117) | (0.117) | (0.144) | (0.144) | (0.133) | (0.134) |
| IQ | 0.057** | 0.052** | 0.069*** | 0.062** | 0.042* | 0.037* |
| IQ (SE) | (0.018) | (0.019) | (0.019) | (0.019) | (0.018) | (0.018) |
| Extraversion | 0.046 | 0.028 | 0.043 | 0.020 | 0.036 | 0.021 |
| Extraversion (SE) | (0.070) | (0.069) | (0.075) | (0.073) | (0.070) | (0.068) |
| Agreeableness | -0.019 | -0.014 | -0.010 | -0.003 | -0.017 | -0.013 |
| Agreeableness (SE) | (0.113) | (0.111) | (0.126) | (0.122) | (0.115) | (0.113) |
| Conscientiousness | -0.082 | -0.057 | -0.160† | -0.127 | -0.022 | -0.000 |
| Conscientiousness (SE) | (0.080) | (0.080) | (0.094) | (0.095) | (0.079) | (0.081) |
| Neuroticism | -0.075 | -0.095 | -0.070 | -0.097 | -0.084 | -0.101 |
| Neuroticism (SE) | (0.091) | (0.090) | (0.109) | (0.108) | (0.093) | (0.092) |
| Openness | -0.042 | -0.046 | 0.012 | 0.006 | -0.094 | -0.098 |
| Openness (SE) | (0.081) | (0.081) | (0.095) | (0.094) | (0.089) | (0.088) |
| AI Use Frequency | 0.042† | 0.040† | 0.066** | 0.064** | 0.020 | 0.019 |
| AI Use Frequency (SE) | (0.022) | (0.021) | (0.025) | (0.025) | (0.021) | (0.021) |
| Intercept | 5.092*** | 4.657*** | 4.340*** | 3.768*** | 5.458*** | 5.076*** |
| Intercept (SE) | (0.831) | (0.838) | (0.954) | (0.952) | (0.813) | (0.823) |
| Task | Yes | Yes | Yes | Yes | Yes | Yes |
| Obs. | 416 | 416 | 416 | 416 | 416 | 416 |
| BIC | 1068.264 | 1063.846 | 1172.370 | 1164.273 | 1074.718 | 1072.860 |
| Log Pseudolikelihood | -485.886 | -480.662 | -537.940 | -530.876 | -489.113 | -485.169 |
| Adj_R2 | 0.097 | 0.117 | 0.100 | 0.127 | 0.075 | 0.090 |

*Notes:* Note. Robust standard errors in parentheses. † p < 0.1, * p < 0.05, ** p < 0.01, *** p < 0.001.

### Figure 1 (p. 63) — Experimental Design for Experiment I

A figure demonstrating the experimental design of the first experiment.

### Figure 2 (p. 63) — Experimental Design for Experiment II

A figure demonstrating the experimental design of the second experiment.

### Figure 3 (p. 64) — Performance Distribution for Experiment I

A chart showing performance distributions across different conditions for Experiment I.

### Figure 4 (p. 65) — Performance Distribution for Experiment II

A chart showing performance distributions across different conditions for Experiment II.

### Figure 5-1 (p. 66) — Domin analysis for Table 2

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-2 (p. 66) — Domin analysis for Table 3

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-3 (p. 67) — Domin analysis for Table 4

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 5-4 (p. 67) — Domin analysis for Table 5

Charts presenting dominance analysis for variables without explicit numbers in annotations.

### Figure 6 (p. 68) — ANOVA Analysis of Performance across Task Structures (Experiment II)

Analysis of variances showing no significant differences without explicit numbers.

### Figure 7 (p. 69) — Coefficient Plot for Interaction Indicators (Experiment I & Experiment II)

Plot of coefficients for standardizing variables without explicitly printed numeric values.

### Numbers stated in the text

- p. 18 ✓ “The participants have an average age of 26.79, with males constituting 41.1% of the sample.” — Age and gender of participants in Experiment I
- p. 18 ✓ “Education is high, 96% possessing at least an undergraduate degree.” — Education level of participants in Experiment I
- p. 18 ✓ “AI Use Frequency shows an average of 2.57, with 16.1% never having used AI and a mere 14.5% using it daily.” — AI usage frequency among participants in Experiment I
- p. 20 ✓ “The sample exhibited an average age of 26.2 years and a male representation of 35.58%.” — Age and gender of participants in Experiment II
- p. 20 ✓ “The educational level was high, with an average score of 3.83, suggesting advanced academic qualifications among participants.” — Education level score in Experiment II
- p. 20 ✓ “AI Use Frequency shows an average of 2.40, with 23% never having used AI and a mere 13.2% using it daily.” — AI usage frequency among participants in Experiment II
- p. 21 ✓ “Specifically, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 1.232, p < .001).” — Effect of AI utilization on overall quality in Experiment I
- p. 21 ✓ “Crucially, the contribution of AI to the models is substantial, as denoted by the change in R-squared values: 0.208 for overall quality, 0.142 for novelty, and 0.187 for usefulness.” — Change in R-squared values for performance dimensions by AI
- p. 21 ✓ “In contrast, human factors such as IQ, education show a relatively small contribution to these models, with R-squared values of 0.028, 0.050, and 0.031, respectively.” — Change in R-squared values by human factors
- p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05), Novelty (β = 0.355, p < .01), and Usefulness (β = 0.265, p < .05).” — Effect size of ChatGPT4.0 on performance dimensions
- p. 22 ✓ “These changes are 0.012 for overall, 0.016 for novelty, and 0.012 for usefulness, indicating a limited contribution to the explained variance in task performance.” — R-squared changes for advanced AI model
- p. 24 ✓ “Notably, Training shows statistically significant positive effects on Overall (β = 0.215, p < .01), Novelty (β = 0.280, p < .01), and Usefulness (β = 0.210, p < .05).” — Effect size of training on task performance using AI
- p. 25 ✓ “Taking the Overall dimension as an example in Figure 5-1, in scenarios comparing tasks with and without AI assistance, technological factors (i.e., use of ChatGPT) contributed 81% to the model’s explanatory power (as detailed in Table 7-1 in Appendix F).” — Technological factors' contribution to explanatory power in overall model
- p. 25 ✓ “In contrast, human factors (e.g., Edu, IQ, Personality, etc) accounted for less than 20% under in these scenarios.” — Human factors' contribution to explanatory power
- p. 25 ✓ “However, when training was considered in Figure 5-3, the contribution of technological factors slightly decreased but remained substantial at 58% (see Table 7-3 in Appendix F).” — Technological factors' contribution to explanatory power including training
- p. 25 ✓ “In scenarios where AI is consistently used across tasks in Figure 5-2, the contribution of technological factors (such as the advancement of AI models) to the model’s explanatory power was only 10.9% (see Table 7-2 in Appendix F).” — Technological factors' contribution when AI consistently used
- p. 25 ✓ “Here, human elements like IQ took a central role, with IQ contributing 33% and AI Use Frequency 15.9%.” — Human factors' contribution when AI consistently used
- p. 25 ✓ “Further, after incorporating training in Figure 5-4, the contribution of technological factors further declined to 8.5%.” — Technological factors' contribution declining with training
- p. 25 ✓ “Human factors still held a central position, with IQ contributing 20.5% and Training 15.8% (as detailed in Table 7-4 in Appendix F).” — Human factors' contribution including training
- p. 27 ✓ “In the HH condition, the estimated population correlation (ρ) is 0.387, suggesting high task performance consistency, with a narrow 80% CV [0.387, 0.387], reflecting a robust true correlation estimate.” — Correlation representing performance consistency without AI
- p. 27 ✓ “The AA condition showed a ρ of 0.299, indicating meaningful consistency shaped by AI, with a narrow 80% CV [0.299, 0.299].” — Correlation representing performance consistency with AI
- p. 27 ✓ “Contrastingly, the Cross condition ρ of 0.073 points to a significant decline in consistency when alternating between AI-assisted and independent tasks, with a wider 80% CV [-0.119, 0.264] including zero, signifying the lack of consistency in the true correlation estimate.” — Correlation representing performance consistency crossing conditions
- p. 28 ✓ “The interaction between ChatGPT and AI Use Frequency demonstrated a marginally significant impact, particularly at the 10% level (β = 0.120, p < .10 for Overall; β = 0.131, p < .10 for Novelty; β = 0.140, p < .10 for Usefulness).” — Effect of ChatGPT and AI frequency interaction on performance
- p. 29 ✓ “The interaction between these two showed negative coefficients across various dimensions (β = -0.146, p < .10 for Overall; β = -0.173, p < .05 for Novelty; β = -0.136, p < .10 for Usefulness).” — Effect of ChatGPT4.0 and AI frequency interaction on performance
- p. 29 ✓ “Specifically, the interaction between Training and IQ significantly affected task performance in the Novelty (β = -0.057, p < .1) and Usefulness (β = -0.064, p < .05) dimensions.” — Effect of training and IQ interaction on novelty and usefulness
- p. 30 ✓ “In tasks involving AI, the interaction of Training and IQ again showed a negative impact, particularly in enhancing task performance for Novelty (β = -0.092, p < .05) and Usefulness (β = -0.085, p < .05).” — Effect of training and IQ interaction on AI-enhanced performance
- p. 31 ✓ “However, employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks (β = -0.525, p < .001), suggesting that AI’s presence may alleviate the cognitive load associated with task execution.” — Effect of AI on participant fatigue
- p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI (β = 0.265, p < .05), their self-efficacy in performing creative tasks (β = 0.234, p < .05) and their perceived employability (β = 0.320, p < .01).” — Effect of training on perceptions of AI collaboration
- p. 32 ✓ “The results highlighted that the use of a more advanced AI model positively influenced participants’ motivation to continue using AI (β = 0.214, p < .1), their creative self-efficacy (β = 0.253, p < .05), and their perceived employability (β = 0.345, p < .01).” — Effect of advanced AI on perceptions of collaboration
- p. 35 ✓ “In Experiment I, the inflection points of the utilization rate were identified as 79.3% for Overall, 77.8% for Novelty, and 81.8% for Usefulness (see Table 15-1).” — Optimal utilization rates in Experiment I
- p. 35 ✓ “In Experiment II, the inflection points were observed at 73.4% for Overall, 67.3% for Novelty, and 77.4% for Usefulness (see Table 15-2).” — Optimal utilization rates in Experiment II

## c. The estimates mapped to the estimands

### E1 — In Pooled tasks (Experiment I), ChatGPT 3.5 (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | Table 1-1, panel Task Outcomes, col ChatGPT3.5, row Total Overall | Descriptive statistics | 152 | 5.753 | 1.21 | 177 | 6.938 | 1.177 |  |  |  |  |  |  |  |  |  |  |  | p. 45 ✓ “Total Overall \| 7.179 (0.87) \| 6.938 (1.177) \| 5.753 (1.21)” |  |

*Why est_E1_1 is the main estimate:* Primary descriptive results printed in the main table.

### E2 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_1 | main | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Total Overall | Descriptive statistics | 152 | 5.753 | 1.21 | 191 | 7.179 | 0.87 |  |  |  |  |  |  |  |  |  |  |  | p. 45 ✓ “Total Overall \| 7.179 (0.87) \| 6.938 (1.177) \| 5.753 (1.21)” |  |

*Why est_E2_1 is the main estimate:* Primary descriptive results printed in the main table.

### E3 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_1 | main | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Total Overall | Descriptive statistics | 177 | 6.938 | 1.177 | 191 | 7.179 | 0.87 |  |  |  |  |  |  |  |  |  |  |  | p. 45 ✓ “Total Overall \| 7.179 (0.87) \| 6.938 (1.177) \| 5.753 (1.21)” |  |

*Why est_E3_1 is the main estimate:* Primary descriptive results printed in the main table.

### E4 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_1 | main | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Novelty | Descriptive statistics | 152 | 5.128 | 1.459 | 191 | 6.586 | 1.188 |  |  |  |  |  |  |  |  |  |  |  | p. 45 ✓ “Novelty \| 6.586 (1.188) \| 6.247 (1.389) \| 5.128 (1.459)” |  |

*Why est_E4_1 is the main estimate:* Primary descriptive results printed in the main table.

### E5 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus Human (Experiment I) on usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_1 | main | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Usefulness | Descriptive statistics | 152 | 5.708 | 1.338 | 191 | 7.164 | 0.904 |  |  |  |  |  |  |  |  |  |  |  | p. 45 ✓ “Usefulness \| 7.164 (0.904) \| 6.896 (1.293) \| 5.708 (1.338)” |  |

*Why est_E5_1 is the main estimate:* Primary descriptive results printed in the main table.

### E6 — In Cover letter (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

*No estimate mapped.*

### E7 — In New product name (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

*No estimate mapped.*

### E8 — In Team conflict resolution (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

*No estimate mapped.*

### E9 — In Course curriculum (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

*No estimate mapped.*

### E10 — In Pooled tasks (Experiment II), ChatGPT Only (Experiment II) versus Human (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_1 | main | Table 1-2, panel Task Outcomes, col ChatGPT Only, row Total Overall | Descriptive statistics | 212 | 5.273 | 0.877 | 205 | 6.059 | 0.817 |  |  |  |  |  |  |  |  |  |  |  | p. 46 ✓ “Total Overall \| 5.273 (0.877) \| 6.059 (0.817) \| 6.273 (0.844)” |  |

*Why est_E10_1 is the main estimate:* Primary descriptive results printed in the main table.

### E11 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus Human (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_1 | main | Table 1-2, panel Task Outcomes, col ChatGPT+Training, row Total Overall | Descriptive statistics | 212 | 5.273 | 0.877 | 221 | 6.273 | 0.844 |  |  |  |  |  |  |  |  |  |  |  | p. 46 ✓ “Total Overall 5.273 (0.877) 6.059 (0.817) 6.273 (0.844” |  |

*Why est_E11_1 is the main estimate:* Primary descriptive results printed in the main table.

### E12 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_1 | main | Table 1-2, panel Task Outcomes, col ChatGPT+Training, row Total Overall | Descriptive statistics | 205 | 6.059 | 0.817 | 221 | 6.273 | 0.844 |  |  |  |  |  |  |  |  |  |  |  | p. 46 ✓ “Total Overall \| 5.273 (0.877) \| 6.059 (0.817) \| 6.273 (0.844)” |  |

*Why est_E12_1 is the main estimate:* Primary descriptive results printed in the main table.

### E13 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 25th percentile.

*No estimate mapped.*

### E14 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 50th percentile.

*No estimate mapped.*

### E15 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 75th percentile.

*No estimate mapped.*

### E16 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_1 | main | Table 2, col (2) Overall, row ChatGPT | OLS regression with controls |  | 5.753 |  |  |  |  | 496 | 1.232*** | 1.232 | regression_coefficient | points | 0.116 |  |  |  |  |  | p. 47 ✓ “ChatGPT \| \| 1.232*** \|” | p. 21 ✓ “Specifically, Model 2 indicates a significant enhancement in overall quality when AI is utilized (β = 1.232, p < .001).” |

*Why est_E16_1 is the main estimate:* Primary finding directly quoted in text for the effect of AI on overall quality.

### E17 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | Table 2, col (4) Novelty, row ChatGPT | OLS regression with controls |  | 5.128 |  |  |  |  | 496 | 1.206*** | 1.206 | regression_coefficient | points | 0.136 |  |  |  |  |  | p. 47 ✓ “ChatGPT \| \| \| \| 1.206*** \|” |  |

*Why est_E17_1 is the main estimate:* Primary finding presented in the main table for novelty.

### E18 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | Table 2, col (6) Usefulness, row ChatGPT | OLS regression with controls |  | 5.708 |  |  |  |  | 496 | 1.251*** | 1.251 | regression_coefficient | points | 0.128 |  |  |  |  |  | p. 47 ✓ “ChatGPT \| \| \| \| \| \| 1.251*** \|” |  |

*Why est_E18_1 is the main estimate:* Primary finding presented in the main table for usefulness.

### E19 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | Table 3, col (2) Overall, row ChatGPT4.0 | OLS regression with controls among AI users |  | 6.938 |  |  |  |  | 352 | 0.246* | 0.246 | regression_coefficient | points | 0.109 |  |  |  |  |  | p. 48 ✓ “ChatGPT4.0 \| \| 0.246* \|” | p. 22 ✓ “Notably, ChatGPT4.0 exhibits a statistically significant positive effect on Overall (β = 0.246, p < .05)” |

*Why est_E19_1 is the main estimate:* Quoted in the text as the primary finding for comparing different AI models.

### E20 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20_1 | main | Table 3, col (4) Novelty, row ChatGPT4.0 | OLS regression with controls among AI users |  | 6.247 |  |  |  |  | 352 | 0.355** | 0.355 | regression_coefficient | points | 0.136 |  |  |  |  |  | p. 48 ✓ “ChatGPT4.0 \| \| \| \| 0.355** \|” | p. 22 ✓ “Novelty (β = 0.355, p < .01)” |

*Why est_E20_1 is the main estimate:* Quoted in the text as the primary finding for novelty.

### E21 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | Table 3, col (6) Usefulness, row ChatGPT4.0 | OLS regression with controls among AI users |  | 6.896 |  |  |  |  | 352 | 0.265* | 0.265 | regression_coefficient | points | 0.116 |  |  |  |  |  | p. 48 ✓ “ChatGPT4.0 \| \| \| \| \| \| 0.265* \|” | p. 22 ✓ “Usefulness (β = 0.265, p < .05)” |

*Why est_E21_1 is the main estimate:* Quoted in the text as the primary finding for usefulness.

### E22 — In Pooled tasks (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_1 | main | Table 4, col (2) Overall, row ChatGPT | OLS regression with controls |  | 5.273 |  |  |  |  | 638 | 0.888*** | 0.888 | regression_coefficient | points | 0.071 |  |  |  |  |  | p. 49 ✓ “ChatGPT \| \| 0.888*** \|” |  |

*Why est_E22_1 is the main estimate:* Primary estimate of the AI effect in Experiment II.

### E23 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_1 | main | Table 4, col (3) Overall, row Training | OLS regression with controls |  | 6.059 |  |  |  |  | 638 | 0.216** | 0.216 | regression_coefficient | points | 0.082 |  |  |  |  |  | p. 49 ✓ “Training \| \| \| 0.216** \|” |  |

*Why est_E23_1 is the main estimate:* Presented alongside the main specification in Table 5.

### E24 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on novelty, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | Table 4, col (6) Novelty, row Training | OLS regression with controls |  | 5.627 |  |  |  |  | 638 | 0.282** | 0.282 | regression_coefficient | points | 0.091 |  |  |  |  |  | p. 49 ✓ “Training \| \| \| \| \| \| 0.282** \|” |  |

*Why est_E24_1 is the main estimate:* Presented alongside the main specification in Table 5.

### E25 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on usefulness, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_1 | main | Table 4, col (9) Usefulness, row Training | OLS regression with controls |  | 6.131 |  |  |  |  | 638 | 0.209* | 0.209 | regression_coefficient | points | 0.083 |  |  |  |  |  | p. 49 ✓ “Training \| \| \| \| \| \| \| \| \| 0.209* \|” |  |

*Why est_E25_1 is the main estimate:* Presented alongside the main specification in Table 5.

### E26 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_1 | main | Table 5, col (3) Overall, row Training | OLS regression with controls among AI users |  | 6.059 |  |  |  |  | 426 | 0.215** | 0.215 | regression_coefficient | points | 0.082 |  |  |  |  |  | p. 50 ✓ “Training \| \| \| 0.215** \|” | p. 24 ✓ “Notably, Training shows statistically significant positive effects on Overall (β = 0.215, p < .01)” |

*Why est_E26_1 is the main estimate:* Quoted in text as the main effect of Training.

### E27 — In Pooled tasks (Experiment II), ChatGPT 4.0 (Experiment II) versus ChatGPT 3.5 (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_1 | main | Table 5, col (2) Overall, row ChatGPT4.0 | OLS regression with controls among AI users |  |  |  |  |  |  | 426 | 0.185* | 0.185 | regression_coefficient | points | 0.079 |  |  |  |  |  | p. 50 ✓ “ChatGPT4.0 \| \| 0.185* \|” |  |

*Why est_E27_1 is the main estimate:* Primary estimate comparing ChatGPT versions in Experiment II among AI users.

### E28 — In Pooled tasks (Experiment I), AI-AI (Experiment I) versus Human-Human (Experiment I) on task performance consistency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_1 | main | Table 6, col ρ, row AI-AI | Meta analysis for correlation (ρ) | 74 | 0.387 |  | 356 | 0.299 |  |  |  |  |  |  |  |  |  |  |  |  | p. 51 ✓ “AI-AI \| 0.214 \| 0.141 \| 0.299 \| 0.194 \| 8 \| 356 \| 105 \| 0.299 \| 0.299 \| 0.199 \| 0.399” | p. 27 ✓ “The AA condition showed a ρ of 0.299...” |

*Why est_E28_1 is the main estimate:* Quoted in text as the main descriptive correlations for both groups.

### E29 — In Pooled tasks (Experiment I), Cross-context (Experiment I) versus Human-Human (Experiment I) on task performance consistency, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_1 | main | Table 6, col ρ, row Cross | Meta analysis for correlation (ρ) | 74 | 0.387 |  | 296 | 0.073 |  |  |  |  |  |  |  |  |  |  |  |  | p. 51 ✓ “Cross \| 0.058 \| 0.192 \| 0.073 \| 0.281 \| 8 \| 296 \| 74.9 \| -0.119 \| 0.264 \| -0.082 \| 0.228” | p. 27 ✓ “Contrastingly, the Cross condition ρ of 0.073 points to a significant decline in consistency” |

*Why est_E29_1 is the main estimate:* Quoted in text as the main finding for the cross condition.

### E30 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in Education scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_1 | main | Table 7, col (1) Overall, row ChatGPT*Education | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.029 | 0.029 | interaction | points | 0.162 |  |  |  |  |  | p. 52 ✓ “ChatGPT*Education \| 0.029 \|” |  |

*Why est_E30_1 is the main estimate:* Primary estimate for the interaction in the main table.

### E31 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for working professional vs student.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_1 | main | Table 7, col (4) Overall, row ChatGPT*Work Experience | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.150 | 0.15 | interaction | points | 0.237 |  |  |  |  |  | p. 52 ✓ “ChatGPT*Work Experience \| \| \| \| 0.150 \|” |  |

*Why est_E31_1 is the main estimate:* Primary estimate for the interaction in the main table.

### E32 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in IQ score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_1 | main | Table 7, col (7) Overall, row ChatGPT*IQ | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.073 | 0.073 | interaction | points | 0.046 |  |  |  |  |  | p. 52 ✓ “ChatGPT*IQ \| \| \| \| \| \| \| 0.073 \|” |  |

*Why est_E32_1 is the main estimate:* Primary estimate for the interaction in the main table.

### E33 — In Pooled tasks (Experiment I), ChatGPT Pooled (Experiment I) versus Human (Experiment I) on overall quality, for 1-unit increase in AI Use Frequency scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_1 | main | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency | OLS regression with interaction term |  |  |  |  |  |  | 496 | 0.120† | 0.12 | interaction | points | 0.071 |  |  |  |  |  | p. 52 ✓ “ChatGPT*AI Use Frequency \| \| \| \| \| \| \| \| \| \| 0.120† \|” | p. 28 ✓ “The interaction between ChatGPT and AI Use Frequency demonstrated a marginally significant impact, particularly at the 10% level (β = 0.120, p < .10 for Overall...)” |

*Why est_E33_1 is the main estimate:* Quoted in text as the main interaction effect.

### E34 — In Pooled tasks (Experiment I), ChatGPT 4.0 (Experiment I) versus ChatGPT 3.5 (Experiment I) on overall quality, for 1-unit increase in AI Use Frequency scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_1 | main | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency | OLS regression with interaction term among AI users |  |  |  |  |  |  | 352 | -0.146† | -0.146 | interaction | points | 0.076 |  |  |  |  |  | p. 53 ✓ “ChatGPT4.0*AI Use Frequency \| \| \| \| \| \| \| \| \| \| -0.146† \|” | p. 29 ✓ “The interaction between these two showed negative coefficients across various dimensions (β = -0.146, p < .10 for Overall...)” |

*Why est_E34_1 is the main estimate:* Quoted in text as the main interaction effect.

### E35 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on overall quality, for 1-unit increase in Education scale.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_1 | main | Table 9, col (1) Overall, row Training*Education | OLS regression with interaction term |  |  |  |  |  |  | 638 | 0.032 | 0.032 | interaction | points | 0.077 |  |  |  |  |  | p. 54 ✓ “Training*Education \| 0.032 \|” |  |
| est_E35_2 | robustness | Table 10, col (1) Overall, row Training*Education | OLS regression with interaction term among AI users |  |  |  |  |  |  | 426 | 0.022 | 0.022 | interaction | points | 0.093 |  |  |  |  |  | p. 55 ✓ “Training*Education \| 0.022 \|” |  |

*Why est_E35_1 is the main estimate:* Primary estimate in the full sample.

### E36 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on novelty, for 1-unit increase in IQ score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_1 | main | Table 9, col (8) Novelty, row Training*IQ | OLS regression with interaction term |  |  |  |  |  |  | 638 | -0.039 | -0.039 | interaction | points | 0.034 |  |  |  |  |  | p. 54 ✓ “Training*IQ \| \| \| \| \| \| \| -0.057† \| -0.039 \|” |  |
| est_E36_2 | robustness | Table 10, col (8) Novelty, row Training*IQ | OLS regression with interaction term among AI users |  |  |  |  |  |  | 426 | -0.071 | -0.071 | interaction | points | 0.043 |  |  |  |  |  | p. 55 ✓ “Training*IQ \| \| \| \| \| \| \| -0.092* \| -0.071 \|” |  |

*Why est_E36_1 is the main estimate:* Primary estimate in the full sample.

### E37 — In Post-experiment survey (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on motivation to continue using AI, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_1 | main | Table 11, col (1) Continue Using AI, row ChatGPT | OLS regression |  |  |  |  |  |  | 322 | 0.113 | 0.113 | regression_coefficient | points | 0.095 |  |  |  |  |  | p. 56 ✓ “ChatGPT \| 0.113 \|” |  |

*Why est_E37_1 is the main estimate:* Primary estimate of the effect of AI on motivation.

### E38 — In Post-experiment survey (Experiment II), ChatGPT Pooled (Experiment II) versus Human (Experiment II) on fatigue, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_1 | main | Table 11, col (10) Fatigue, row ChatGPT | OLS regression with controls |  |  |  |  |  |  | 322 | -0.525*** | -0.525 | regression_coefficient | points | 0.139 |  |  |  |  |  | p. 56 ✓ “ChatGPT \| 0.113 \| -0.027 \| 0.244* \| 0.121 \| 0.083 \| -0.086 \| -0.043 \| -0.020 \| -0.511*** \| -0.525*** \|” | p. 31 ✓ “employing AI was found to significantly reduce the level of fatigue experienced by participants while performing tasks (β = -0.525, p < .001)” |

*Why est_E38_1 is the main estimate:* Quoted in text as the main effect of AI on fatigue.

### E39 — In Post-experiment survey (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on motivation to continue using AI, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_1 | main | Table 11, col (2) Continue Using AI, row Training | OLS regression with controls |  |  |  |  |  |  | 322 | 0.265* | 0.265 | regression_coefficient | points | 0.111 |  |  |  |  |  | p. 56 ✓ “Training \| \| 0.265* \|” | p. 31 ✓ “Training, on the other hand, exhibited a positive influence on participants’ motivation to continue using AI (β = 0.265, p < .05)” |
| est_E39_2 | robustness | Table 12, col (2) Continue Using AI, row Training | OLS regression with controls among AI users |  |  |  |  |  |  | 214 | 0.260* | 0.26 | regression_coefficient | points | 0.11 |  |  |  |  |  | p. 57 ✓ “Training \| \| 0.260* \|” |  |

*Why est_E39_1 is the main estimate:* Quoted in text as the main effect of Training.

### E40 — In Post-experiment survey (Experiment II), ChatGPT 4.0 (Experiment II) versus ChatGPT 3.5 (Experiment II) on motivation to continue using AI, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_1 | main | Table 12, col (2) Continue Using AI, row ChatGPT4.0 | OLS regression with controls among AI users |  |  |  |  |  |  | 214 | 0.214† | 0.214 | regression_coefficient | points | 0.112 |  |  |  |  |  | p. 57 ✓ “ChatGPT4.0 \| 0.228* \| 0.214† \|” | p. 32 ✓ “use of a more advanced AI model positively influenced participants’ motivation to continue using AI (β = 0.214, p < .1)” |

*Why est_E40_1 is the main estimate:* Quoted in text as the main effect of advanced AI.

### E41 — In Pooled tasks (Experiment I), Type 1 (Experiment I) versus Type 3 (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_1 | main | Table 13-1, col (1) Overall, row Type1 | OLS regression comparing clusters |  |  |  |  |  |  | 350 | 0.667** | 0.667 | regression_coefficient | points | 0.205 |  |  |  |  |  | p. 58 ✓ “Type1 \| 0.667** \|” |  |

*Why est_E41_1 is the main estimate:* Primary estimate of the interaction pattern.

### E42 — In Pooled tasks (Experiment I), Type 2 (Experiment I) versus Type 3 (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_1 | main | Table 13-1, col (1) Overall, row Type2 | OLS regression comparing clusters |  |  |  |  |  |  | 350 | 0.492* | 0.492 | regression_coefficient | points | 0.198 |  |  |  |  |  | p. 58 ✓ “Type2 \| 0.492* \|” |  |

*Why est_E42_1 is the main estimate:* Primary estimate of the interaction pattern.

### E43 — In Pooled tasks (Experiment II), Type 1 (Experiment II) versus Type 3 (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_1 | main | Table 13-2, col (1) Overall, row Type1 | OLS regression comparing clusters |  |  |  |  |  |  | 416 | 1.011*** | 1.011 | regression_coefficient | points | 0.209 |  |  |  |  |  | p. 59 ✓ “Type1 \| 1.011*** \|” |  |

*Why est_E43_1 is the main estimate:* Primary estimate of the interaction pattern.

### E44 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on interactive rounds, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_1 | main | Table 14, col MeanDiff, row Interactive Round | Two-sample T Test | 201 | 6.174 |  | 215 | 7.837 |  |  | -1.663*** | -1.663 | mean_difference | rounds |  |  |  |  |  |  | p. 60 ✓ “Interactive Round \| 201 \| 6.174 \| 215 \| 7.837 \| -1.663***” |  |

*Why est_E44_1 is the main estimate:* Primary estimate for the interaction indicators.

### E45 — In Pooled tasks (Experiment II), ChatGPT+Training (Experiment II) versus ChatGPT Only (Experiment II) on total prompt length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_1 | main | Table 14, col MeanDiff, row Total Prompt Length | Two-sample T Test | 201 | 347.403 |  | 215 | 451.214 |  |  | -103.811*** | -103.811 | mean_difference | characters |  |  |  |  |  |  | p. 60 ✓ “Total Prompt Length \| 201 \| 347.403 \| 215 \| 451.214 \| -103.811***” |  |

*Why est_E45_1 is the main estimate:* Primary estimate for the interaction indicators.

### E46 — In Pooled tasks (Experiment I), Higher Utilization (Experiment I) versus Lower Utilization (Experiment I) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_1 | main | Table 15-1, col (1) Overall, row Utilization Rate | OLS regression with continuous use intensity |  |  |  |  |  |  | 350 | 1.666*** | 1.666 | regression_coefficient | points | 0.266 |  |  |  |  |  | p. 61 ✓ “Utilization Rate \| 1.666*** \|” |  |

*Why est_E46_1 is the main estimate:* Primary estimate of the effect of utilization rate.

### E47 — In Pooled tasks (Experiment II), Higher Utilization (Experiment II) versus Lower Utilization (Experiment II) on overall quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_1 | main | Table 15-2, col (1) Overall, row Utilization Rate | OLS regression with continuous use intensity |  |  |  |  |  |  | 416 | 0.635** | 0.635 | regression_coefficient | points | 0.233 |  |  |  |  |  | p. 62 ✓ “Utilization Rate \| 0.635** \|” |  |

*Why est_E47_1 is the main estimate:* Primary estimate of the effect of utilization rate.

### E48 — In Pooled tasks (Experiment II), Human-first refinement (Experiment II) versus One-Shot Collaboration (Experiment II) on overall quality, for full sample.

*No estimate mapped.*

### E49 — In Pooled tasks (Experiment II), AI-first refinement (Experiment II) versus One-Shot Collaboration (Experiment II) on overall quality, for full sample.

*No estimate mapped.*

### E50 — In Pooled tasks (Experiment II), Higher Interaction Indicators versus Lower Interaction Indicators on overall quality, for full sample.

*No estimate mapped.*

### Estimands without a number

- E6: Table 1-1 contains estimates for ChatGPT 4.0 and ChatGPT 3.5 separately, but does not provide pooled GPT estimates for Task 1, nor does the text.
- E7: No pooled GPT estimate is provided for Task 2.
- E8: No pooled GPT estimate is provided for Task 3.
- E9: No pooled GPT estimate is provided for Task 4.
- E13: The percentile analyses are stated to be in Appendix F (Table 2-1 and Figure 2).
- E14: The percentile analyses are stated to be in Appendix F (Table 2-1 and Figure 2).
- E15: The percentile analyses are stated to be in Appendix F (Table 2-1 and Figure 2).
- E48: Figure 6 displays the ANOVA analysis across task structures but prints no numeric estimates.
- E49: Figure 6 displays the ANOVA analysis across task structures but prints no numeric estimates.
- E50: Figure 7 displays a coefficient plot without printed numbers.

### Effect estimates in the exhibits that belong to no estimand

- Table 5, Column (6) Novelty, Row Training: Effect of Training on Novelty among AI users
- Table 5, Column (9) Usefulness, Row Training: Effect of Training on Usefulness among AI users
- Table 5, Column (5) Novelty, Row ChatGPT4.0: Effect of ChatGPT4.0 on Novelty among AI users

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "lab_rct" (p. 8 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 8 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 326 (p. 14 ✓) |
| preregistered | "yes" (p. 5 ✓) |
| preregistration_id | "10.17605/OSF.IO/3BQNP" (p. 5 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["inequality"] (p. 6 ✓) |
| focus_dimension | ["supply"] (p. 8 ✓) |
| study_notes | "Two randomized controlled lab experiments exploring the dynamics of human-AI collaboration, measuring performance and analyzing interaction logs." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Cover letter (Experiment I)" |
| task_label | "writing_editing" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently without AI" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 31 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5 (Experiment I)" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT 4.0 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "working with a more advanced AI (ChatGPT 4.0)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "New product name (Experiment I)" |
| task_label | "thinking_creatively" (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently without AI" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 31 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5 (Experiment I)" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT 4.0 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "working with a more advanced AI (ChatGPT 4.0)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Team conflict resolution (Experiment I)" |
| task_label | "analytical_problem_solving" (p. 9 ✓) |
| soc_major_group | "11" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently without AI" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 31 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5 (Experiment I)" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT 4.0 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "working with a more advanced AI (ChatGPT 4.0)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Course curriculum (Experiment I)" |
| task_label | "planning" (p. 9 ✓) |
| soc_major_group | "25" (p. 9 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently without AI" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 31 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5 (Experiment I)" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT 4.0 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "working with a more advanced AI (ChatGPT 4.0)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Pooled tasks (Experiment I)" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 12 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 152 (p. 45 ✓) |
| arm_description | "completing tasks independently without AI" (p. 10 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 31 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "ChatGPT 3.5 (Experiment I)" |
| is_baseline | true |
| control_type | "other_ai" (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 177 (p. 45 ✓) |
| arm_description | "collaborating with a less advanced AI (ChatGPT 3.5)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 3.5" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "ChatGPT 4.0 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 10 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 191 (p. 45 ✓) |
| arm_description | "working with a more advanced AI (ChatGPT 4.0)" (p. 10 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT 4.0" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "ChatGPT Pooled (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "working professionals from various industries... and college students" (p. 8 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 2 ✓) |
| arm_description | "working with AI (ChatGPT 3.5 or 4.0) to perform tasks" (p. 2 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

**Arm C6**

| field | value |
|---|---|
| arm_id | "C6" |
| arm_label | "Type 3 (Experiment I)" |
| is_baseline | true |
| control_type | "other" (p. 34 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "novice experimentation pattern in human-AI interaction" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Type 1 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 33 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 33 ✓) |
| arm_description | "interaction pattern with longest prompt length and most rounds" (p. 33 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "Type 2 (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "interaction pattern characterized by comprehensive and clarified prompts" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 10 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm C8**

| field | value |
|---|---|
| arm_id | "C8" |
| arm_label | "Human-Human (Experiment I)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 26 ✓) |
| sample_population | "HWHW and WHWH groups performing tasks independently" (p. 26 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 74 (p. 51 ✓) |
| arm_description | "completing multiple tasks without AI assistance" (p. 26 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 26 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T10**

| field | value |
|---|---|
| arm_id | "T10" |
| arm_label | "AI-AI (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 26 ✓) |
| sample_population | "participants using AI across tasks" (p. 26 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 356 (p. 51 ✓) |
| arm_description | "consistently engaging with AI for all tasks" (p. 26 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 26 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 26 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 26 ✓) |

**Arm T11**

| field | value |
|---|---|
| arm_id | "T11" |
| arm_label | "Cross-context (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 26 ✓) |
| sample_population | "participants switching between AI and independent work" (p. 26 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | 296 (p. 51 ✓) |
| arm_description | "alternating between AI-assisted and independent tasks" (p. 26 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 26 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 26 ✓) |
| is_agentic | false (p. 10 ✓) |
| ai_measure | "experimental_access" (p. 26 ✓) |

**Arm C9**

| field | value |
|---|---|
| arm_id | "C9" |
| arm_label | "Lower Utilization (Experiment I)" |
| is_baseline | true |
| control_type | "other" (p. 35 ✓) |
| sample_population | "participants using AI" (p. 35 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "lower proportion of shared words from AI responses integrated into output" (p. 35 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| ai_use_required | "required" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "observed_usage" (p. 35 ✓) |

**Arm T12**

| field | value |
|---|---|
| arm_id | "T12" |
| arm_label | "Higher Utilization (Experiment I)" |
| is_baseline | false |
| control_type | null (p. 36 ✓) |
| sample_population | "participants using AI" (p. 35 ✓) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 36 ✓) |
| arm_description | "higher proportion of shared words from AI responses integrated into output" (p. 36 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| ai_use_required | "required" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "observed_usage" (p. 35 ✓) |

**Arm C12**

| field | value |
|---|---|
| arm_id | "C12" |
| arm_label | "Lower Interaction Indicators" |
| is_baseline | true |
| control_type | "other" (p. 33 ✓) |
| sample_population | "participants using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 33 ✓) |
| arm_description | "lower values on human-AI interaction indicators" (p. 33 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "observed_usage" (p. 32 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Higher Interaction Indicators" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 8 ✓) |
| sample_expertise | "novice" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["online, unspecified"] (p. 9 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "higher values on human-AI interaction indicators" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 10 ✓) |
| ai_use_required | "required" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "observed_usage" (p. 32 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Public crisis management (Experiment II)" |
| task_label | "analytical_problem_solving" (p. 14 ✓) |
| soc_major_group | "11" (p. 14 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (Experiment II)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 212 (p. 46 ✓) |
| arm_description | "completing tasks independently without AI assistance" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT Only (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 205 (p. 46 ✓) |
| arm_description | "using AI for task completion without any prior training" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT+Training (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 221 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Marketing campaign (Experiment II)" |
| task_label | "thinking_creatively" (p. 14 ✓) |
| soc_major_group | "11" (p. 14 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 14 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (Experiment II)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 212 (p. 46 ✓) |
| arm_description | "completing tasks independently without AI assistance" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT Only (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 205 (p. 46 ✓) |
| arm_description | "using AI for task completion without any prior training" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT+Training (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 221 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

### Task T8

| field | value |
|---|---|
| task_id | "T8" |
| task_name | "Pooled tasks (Experiment II)" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 17 ✓) |
| task_structure | "open_ended" (p. 17 ✓) |
| task_embodiment | "remote" (p. 17 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (Experiment II)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 212 (p. 46 ✓) |
| arm_description | "completing tasks independently without AI assistance" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT Only (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 205 (p. 46 ✓) |
| arm_description | "using AI for task completion without any prior training" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT+Training (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 221 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT Pooled (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 31 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 31 ✓) |
| arm_description | "using AI for task completion" (p. 31 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "ChatGPT 3.5 (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "working with the less advanced AI model (GPT-3.5)" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ChatGPT 4.0 (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "working with the advanced AI model (GPT-4.0)" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C7**

| field | value |
|---|---|
| arm_id | "C7" |
| arm_label | "Type 3 (Experiment II)" |
| is_baseline | true |
| control_type | "other" (p. 34 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "novice experimentation pattern in human-AI interaction" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 34 ✓) |
| ai_use_required | "required" (p. 34 ✓) |
| is_agentic | false (p. 34 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm T8**

| field | value |
|---|---|
| arm_id | "T8" |
| arm_label | "Type 1 (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "interaction pattern excelling in all interaction indicators" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 34 ✓) |
| ai_use_required | "required" (p. 34 ✓) |
| is_agentic | false (p. 34 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm T9**

| field | value |
|---|---|
| arm_id | "T9" |
| arm_label | "Type 2 (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants in conditions using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "interaction pattern with moderate performance" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 34 ✓) |
| ai_role | "open_ended_assistance" (p. 34 ✓) |
| ai_use_required | "required" (p. 34 ✓) |
| is_agentic | false (p. 34 ✓) |
| ai_measure | "observed_usage" (p. 34 ✓) |

**Arm C10**

| field | value |
|---|---|
| arm_id | "C10" |
| arm_label | "Lower Utilization (Experiment II)" |
| is_baseline | true |
| control_type | "other" (p. 35 ✓) |
| sample_population | "participants using AI" (p. 35 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 35 ✓) |
| arm_description | "lower proportion of shared words from AI responses integrated into output" (p. 35 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| ai_use_required | "required" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "observed_usage" (p. 35 ✓) |

**Arm T13**

| field | value |
|---|---|
| arm_id | "T13" |
| arm_label | "Higher Utilization (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 36 ✓) |
| sample_population | "participants using AI" (p. 35 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 36 ✓) |
| arm_description | "higher proportion of shared words from AI responses integrated into output" (p. 36 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 35 ✓) |
| ai_role | "open_ended_assistance" (p. 35 ✓) |
| ai_use_required | "required" (p. 35 ✓) |
| is_agentic | false (p. 35 ✓) |
| ai_measure | "observed_usage" (p. 35 ✓) |

**Arm C11**

| field | value |
|---|---|
| arm_id | "C11" |
| arm_label | "One-Shot Collaboration (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "ChatGPT+Training condition" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 14 ✓) |
| arm_description | "one-shot training followed by collaboration with AI" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T14**

| field | value |
|---|---|
| arm_id | "T14" |
| arm_label | "Human-first refinement (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 15 ✓) |
| sample_population | "participants from human condition given subsequent AI access" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 15 ✓) |
| arm_description | "independent completion followed by AI training and AI refinement" (p. 15 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T15**

| field | value |
|---|---|
| arm_id | "T15" |
| arm_label | "AI-first refinement (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "participants from ChatGPT Only condition given subsequent training" (p. 16 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "initial AI collaboration followed by AI training and further refinement" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm C12**

| field | value |
|---|---|
| arm_id | "C12" |
| arm_label | "Lower Interaction Indicators" |
| is_baseline | true |
| control_type | "other" (p. 33 ✓) |
| sample_population | "participants using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 33 ✓) |
| arm_description | "lower values on human-AI interaction indicators" (p. 33 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 32 ✓) |
| ai_use_required | "required" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "observed_usage" (p. 32 ✓) |

**Arm T16**

| field | value |
|---|---|
| arm_id | "T16" |
| arm_label | "Higher Interaction Indicators" |
| is_baseline | false |
| control_type | null (p. 34 ✓) |
| sample_population | "participants using AI" (p. 34 ✗) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 34 ✓) |
| arm_description | "higher values on human-AI interaction indicators" (p. 34 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 32 ✓) |
| ai_role | "open_ended_assistance" (p. 32 ✓) |
| ai_use_required | "required" (p. 32 ✓) |
| is_agentic | false (p. 32 ✓) |
| ai_measure | "observed_usage" (p. 32 ✓) |

### Task T9

| field | value |
|---|---|
| task_id | "T9" |
| task_name | "Post-experiment survey (Experiment II)" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 12 ✓) |
| task_structure | null |
| task_embodiment | "remote" (p. 15 ✓) |
| task_notes | null |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Human (Experiment II)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 212 (p. 46 ✓) |
| arm_description | "completing tasks independently without AI assistance" (p. 14 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 20 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "ChatGPT Only (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 205 (p. 46 ✓) |
| arm_description | "using AI for task completion without any prior training" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "ChatGPT+Training (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 14 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | 221 (p. 46 ✓) |
| arm_description | "receiving an hour of focused AI training before working with AI" (p. 14 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "ChatGPT Pooled (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 31 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 31 ✓) |
| arm_description | "using AI for task completion" (p. 31 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT" (p. 14 ✓) |
| ai_role | "open_ended_assistance" (p. 14 ✓) |
| ai_use_required | "required" (p. 14 ✓) |
| is_agentic | false (p. 14 ✓) |
| ai_measure | "experimental_access" (p. 14 ✓) |

**Arm C5**

| field | value |
|---|---|
| arm_id | "C5" |
| arm_label | "ChatGPT 3.5 (Experiment II)" |
| is_baseline | true |
| control_type | "other_ai" (p. 16 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "working with the less advanced AI model (GPT-3.5)" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "ChatGPT 4.0 (Experiment II)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "a diverse group of 326 participants to our behavior lab" (p. 14 ✓) |
| sample_population_type | "general_population" (p. 14 ✓) |
| sample_expertise | "novice" (p. 14 ✓) |
| sample_representativeness | "non_representative_sample" (p. 14 ✓) |
| countries | ["online, unspecified"] (p. 14 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "working with the advanced AI model (GPT-4.0)" (p. 16 ✓) |
| arm_notes | null |
| ai_model | "GPT-4.0" (p. 16 ✓) |
| ai_role | "open_ended_assistance" (p. 16 ✓) |
| ai_use_required | "required" (p. 16 ✓) |
| is_agentic | false (p. 16 ✓) |
| ai_measure | "experimental_access" (p. 16 ✓) |

## The assembled record and its checks

9 task(s), 54 arm(s), 72 result row(s) (29 reference-arm rows, 69 marked main). Quotes found: 848/858.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T5 | C |  | overall quality | full sample |  | reference | ✓ | 152 | 5.753 | 1.21 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT3.5, row Total Overall |
| T5 | C2 | C | overall quality | full sample |  | main | ✓ | 177 | 6.938 | 1.177 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT3.5, row Total Overall |
| T5 | T1 | C | overall quality | full sample |  | main | ✓ | 191 | 7.179 | 0.87 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Total Overall |
| T5 | C2 |  | overall quality | full sample |  | reference | ✓ | 177 | 6.938 | 1.177 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Total Overall |
| T5 | T1 | C2 | overall quality | full sample |  | main | ✓ | 191 | 7.179 | 0.87 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Total Overall |
| T5 | C |  | novelty | full sample |  | reference | ✓ | 152 | 5.128 | 1.459 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Novelty |
| T5 | T1 | C | novelty | full sample |  | main | ✓ | 191 | 6.586 | 1.188 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Novelty |
| T5 | C |  | usefulness | full sample |  | reference | ✓ | 152 | 5.708 | 1.338 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Usefulness |
| T5 | T1 | C | usefulness | full sample |  | main | ✓ | 191 | 7.164 | 0.904 |  |  |  | Table 1-1, panel Task Outcomes, col ChatGPT4.0, row Usefulness |
| T5 | T2 | C | overall quality | full sample |  | main | ✓ |  |  |  | 1.232*** | 0.116 |  | Table 2, col (2) Overall, row ChatGPT |
| T5 | T2 | C | novelty | full sample |  | main | ✓ |  |  |  | 1.206*** | 0.136 |  | Table 2, col (4) Novelty, row ChatGPT |
| T5 | T2 | C | usefulness | full sample |  | main | ✓ |  |  |  | 1.251*** | 0.128 |  | Table 2, col (6) Usefulness, row ChatGPT |
| T5 | T1 | C2 | overall quality | full sample |  | main | ✓ |  |  |  | 0.246* | 0.109 |  | Table 3, col (2) Overall, row ChatGPT4.0 |
| T5 | C2 |  | novelty | full sample |  | reference | ✓ |  | 6.247 |  |  |  |  | Table 3, col (4) Novelty, row ChatGPT4.0 |
| T5 | T1 | C2 | novelty | full sample |  | main | ✓ |  |  |  | 0.355** | 0.136 |  | Table 3, col (4) Novelty, row ChatGPT4.0 |
| T5 | C2 |  | usefulness | full sample |  | reference | ✓ |  | 6.896 |  |  |  |  | Table 3, col (6) Usefulness, row ChatGPT4.0 |
| T5 | T1 | C2 | usefulness | full sample |  | main | ✓ |  |  |  | 0.265* | 0.116 |  | Table 3, col (6) Usefulness, row ChatGPT4.0 |
| T5 | C8 |  | task performance consistency | full sample |  | reference | ✓ | 74 | 0.387 |  |  |  |  | Table 6, col ρ, row AI-AI |
| T5 | T10 | C8 | task performance consistency | full sample |  | main | ✓ | 356 | 0.299 |  |  |  |  | Table 6, col ρ, row AI-AI |
| T5 | T11 | C8 | task performance consistency | full sample |  | main | ✓ | 296 | 0.073 |  |  |  |  | Table 6, col ρ, row Cross |
| T5 | C |  | overall quality | 1-unit increase in Education scale |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Overall, row ChatGPT*Education |
| T5 | T2 | C | overall quality | 1-unit increase in Education scale |  | main | ✓ |  |  |  | 0.029 | 0.162 |  | Table 7, col (1) Overall, row ChatGPT*Education |
| T5 | C |  | overall quality | working professional vs student |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Overall, row ChatGPT*Work Experience |
| T5 | T2 | C | overall quality | working professional vs student |  | main | ✓ |  |  |  | 0.150 | 0.237 |  | Table 7, col (4) Overall, row ChatGPT*Work Experience |
| T5 | C |  | overall quality | 1-unit increase in IQ score |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Overall, row ChatGPT*IQ |
| T5 | T2 | C | overall quality | 1-unit increase in IQ score |  | main | ✓ |  |  |  | 0.073 | 0.046 |  | Table 7, col (7) Overall, row ChatGPT*IQ |
| T5 | C |  | overall quality | 1-unit increase in AI Use Frequency scale |  | reference | ✓ |  |  |  |  |  |  | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency |
| T5 | T2 | C | overall quality | 1-unit increase in AI Use Frequency scale |  | main | ✓ |  |  |  | 0.120† | 0.071 |  | Table 7, col (10) Overall, row ChatGPT*AI Use Frequency |
| T5 | C2 |  | overall quality | 1-unit increase in AI Use Frequency scale |  | reference | ✓ |  |  |  |  |  |  | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency |
| T5 | T1 | C2 | overall quality | 1-unit increase in AI Use Frequency scale |  | main | ✓ |  |  |  | -0.146† | 0.076 |  | Table 8, col (10) Overall, row ChatGPT4.0*AI Use Frequency |
| T5 | C6 |  | overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13-1, col (1) Overall, row Type1 |
| T5 | T6 | C6 | overall quality | full sample |  | main | ✓ |  |  |  | 0.667** | 0.205 |  | Table 13-1, col (1) Overall, row Type1 |
| T5 | T7 | C6 | overall quality | full sample |  | main | ✓ |  |  |  | 0.492* | 0.198 |  | Table 13-1, col (1) Overall, row Type2 |
| T5 | C9 |  | overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15-1, col (1) Overall, row Utilization Rate |
| T5 | T12 | C9 | overall quality | full sample |  | main | ✓ |  |  |  | 1.666*** | 0.266 |  | Table 15-1, col (1) Overall, row Utilization Rate |
| T8 | C3 |  | overall quality | full sample |  | reference | ✓ | 212 | 5.273 | 0.877 |  |  |  | Table 1-2, panel Task Outcomes, col ChatGPT Only, row Total Overall |
| T8 | C4 | C3 | overall quality | full sample |  | main | ✓ | 205 | 6.059 | 0.817 |  |  |  | Table 1-2, panel Task Outcomes, col ChatGPT Only, row Total Overall |
| T8 | T3 | C3 | overall quality | full sample |  | main | ✓ | 221 | 6.273 | 0.844 |  |  |  | Table 1-2, panel Task Outcomes, col ChatGPT+Training, row Total Overall |
| T8 | C4 |  | overall quality | full sample |  | reference | ✓ | 205 | 6.059 | 0.817 |  |  |  | Table 1-2, panel Task Outcomes, col ChatGPT+Training, row Total Overall |
| T8 | T3 | C4 | overall quality | full sample |  | main | ✓ | 221 | 6.273 | 0.844 |  |  |  | Table 1-2, panel Task Outcomes, col ChatGPT+Training, row Total Overall |
| T8 | T4 | C3 | overall quality | full sample |  | main | ✓ |  |  |  | 0.888*** | 0.071 |  | Table 4, col (2) Overall, row ChatGPT |
| T8 | T3 | C4 | overall quality | full sample |  | main | ✓ |  |  |  | 0.216** | 0.082 |  | Table 4, col (3) Overall, row Training |
| T8 | C4 |  | novelty | full sample |  | reference | ✓ |  | 5.627 |  |  |  |  | Table 4, col (6) Novelty, row Training |
| T8 | T3 | C4 | novelty | full sample |  | main | ✓ |  |  |  | 0.282** | 0.091 |  | Table 4, col (6) Novelty, row Training |
| T8 | C4 |  | usefulness | full sample |  | reference | ✓ |  | 6.131 |  |  |  |  | Table 4, col (9) Usefulness, row Training |
| T8 | T3 | C4 | usefulness | full sample |  | main | ✓ |  |  |  | 0.209* | 0.083 |  | Table 4, col (9) Usefulness, row Training |
| T8 | T3 | C4 | overall quality | full sample |  | main | ✓ |  |  |  | 0.215** | 0.082 |  | Table 5, col (3) Overall, row Training |
| T8 | C5 |  | overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Overall, row ChatGPT4.0 |
| T8 | T5 | C5 | overall quality | full sample |  | main | ✓ |  |  |  | 0.185* | 0.079 |  | Table 5, col (2) Overall, row ChatGPT4.0 |
| T8 | C4 |  | overall quality | 1-unit increase in Education scale |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) Overall, row Training*Education |
| T8 | T3 | C4 | overall quality | 1-unit increase in Education scale |  | main | ✓ |  |  |  | 0.032 | 0.077 |  | Table 9, col (1) Overall, row Training*Education |
| T8 | T3 | C4 | overall quality | 1-unit increase in Education scale |  | robustness |  |  |  |  | 0.022 | 0.093 |  | Table 10, col (1) Overall, row Training*Education |
| T8 | C4 |  | novelty | 1-unit increase in IQ score |  | reference | ✓ |  |  |  |  |  |  | Table 9, col (8) Novelty, row Training*IQ |
| T8 | T3 | C4 | novelty | 1-unit increase in IQ score |  | main | ✓ |  |  |  | -0.039 | 0.034 |  | Table 9, col (8) Novelty, row Training*IQ |
| T8 | T3 | C4 | novelty | 1-unit increase in IQ score |  | robustness |  |  |  |  | -0.071 | 0.043 |  | Table 10, col (8) Novelty, row Training*IQ |
| T8 | C7 |  | overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 13-2, col (1) Overall, row Type1 |
| T8 | T8 | C7 | overall quality | full sample |  | main | ✓ |  |  |  | 1.011*** | 0.209 |  | Table 13-2, col (1) Overall, row Type1 |
| T8 | C4 |  | interactive rounds | full sample |  | reference | ✓ | 201 | 6.174 |  |  |  |  | Table 14, col MeanDiff, row Interactive Round |
| T8 | T3 | C4 | interactive rounds | full sample |  | main | ✓ | 215 | 7.837 |  | -1.663*** |  |  | Table 14, col MeanDiff, row Interactive Round |
| T8 | C4 |  | total prompt length | full sample |  | reference | ✓ | 201 | 347.403 |  |  |  |  | Table 14, col MeanDiff, row Total Prompt Length |
| T8 | T3 | C4 | total prompt length | full sample |  | main | ✓ | 215 | 451.214 |  | -103.811*** |  |  | Table 14, col MeanDiff, row Total Prompt Length |
| T8 | C10 |  | overall quality | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 15-2, col (1) Overall, row Utilization Rate |
| T8 | T13 | C10 | overall quality | full sample |  | main | ✓ |  |  |  | 0.635** | 0.233 |  | Table 15-2, col (1) Overall, row Utilization Rate |
| T9 | C3 |  | motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (1) Continue Using AI, row ChatGPT |
| T9 | T4 | C3 | motivation to continue using AI | full sample |  | main | ✓ |  |  |  | 0.113 | 0.095 |  | Table 11, col (1) Continue Using AI, row ChatGPT |
| T9 | C3 |  | fatigue | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (10) Fatigue, row ChatGPT |
| T9 | T4 | C3 | fatigue | full sample |  | main | ✓ |  |  |  | -0.525*** | 0.139 |  | Table 11, col (10) Fatigue, row ChatGPT |
| T9 | C4 |  | motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 11, col (2) Continue Using AI, row Training |
| T9 | T3 | C4 | motivation to continue using AI | full sample |  | main | ✓ |  |  |  | 0.265* | 0.111 |  | Table 11, col (2) Continue Using AI, row Training |
| T9 | T3 | C4 | motivation to continue using AI | full sample |  | robustness |  |  |  |  | 0.260* | 0.11 |  | Table 12, col (2) Continue Using AI, row Training |
| T9 | C5 |  | motivation to continue using AI | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 12, col (2) Continue Using AI, row ChatGPT4.0 |
| T9 | T5 | C5 | motivation to continue using AI | full sample |  | main | ✓ |  |  |  | 0.214† | 0.112 |  | Table 12, col (2) Continue Using AI, row ChatGPT4.0 |

### Checks: 27 failing, 906 warnings

- **fail** `tasks[4].arms[4].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[4].arms[5].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[4].arms[6].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[4].arms[12].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants using AI"
- **fail** `tasks[4].arms[13].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants using AI"
- **fail** `tasks[7].arms[6].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[7].arms[7].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[7].arms[8].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants in conditions using AI"
- **fail** `tasks[7].arms[14].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants using AI"
- **fail** `tasks[7].arms[15].sample_population` quote_not_found: quote not found in the PDF text (p. 34): "participants using AI"
- **fail** `tasks[4].results[9].effect:se` number_not_in_quote: se = 0.116 does not appear in its quote
- **fail** `tasks[4].results[17].stats:mean` number_not_in_quote: mean = 0.387 does not appear in its quote
- **fail** `tasks[7].results[11].effect:se` number_not_in_quote: se = 0.082 does not appear in its quote
- **fail** `tasks[8].results[5].effect:se` number_not_in_quote: se = 0.111 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 520 exceeds sample_size 326
- **fail** `tasks[1].arms` n_arm_exceeds_sample: sum of n_arm 520 exceeds sample_size 326
- **fail** `tasks[2].arms` n_arm_exceeds_sample: sum of n_arm 520 exceeds sample_size 326
- **fail** `tasks[3].arms` n_arm_exceeds_sample: sum of n_arm 520 exceeds sample_size 326
- **fail** `tasks[4].results[12]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[5].arms` n_arm_exceeds_sample: sum of n_arm 638 exceeds sample_size 326
- **fail** `tasks[6].arms` n_arm_exceeds_sample: sum of n_arm 638 exceeds sample_size 326
- **fail** `tasks[7].results[6]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[11]` duplicate_main: a second main row for the same estimand
- **fail** `tasks[7].results[23]` sign_disagrees: effect_value -1.663 has the opposite sign of mean difference 1.663
- **fail** `tasks[7].results[25]` sign_disagrees: effect_value -103.811 has the opposite sign of mean difference 103.811
- **fail** `estimates[est_E2_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1-1, row 0, column 1): est_E2_1, est_E3_1
- **fail** `estimates[est_E11_1]` duplicate_source_cell: 2 estimates cite the same cell (Table 1-2, row 0, column 3): est_E11_1, est_E12_1
- **warn** `tasks[4].results[0].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].stats:n` number_on_page_not_in_quote: n = 177 is on the cited page but not in the quote
- **warn** `tasks[4].results[2].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[4].results[3].stats:n` number_on_page_not_in_quote: n = 177 is on the cited page but not in the quote
- **warn** `tasks[4].results[4].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[4].results[5].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[4].results[6].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[4].results[7].stats:n` number_on_page_not_in_quote: n = 152 is on the cited page but not in the quote
- **warn** `tasks[4].results[8].stats:n` number_on_page_not_in_quote: n = 191 is on the cited page but not in the quote
- **warn** `tasks[4].results[9].effect:n_obs` n_not_in_quote: n_obs = 496 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[4].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[10].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[4].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[11].effect:se` number_on_page_not_in_quote: se = 0.128 is on the cited page but not in the quote
- **warn** `tasks[4].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[4].results[12].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[4].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[4].results[14].effect:se` number_on_page_not_in_quote: se = 0.136 is on the cited page but not in the quote
- **warn** `tasks[4].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[4].results[16].effect:se` number_on_page_not_in_quote: se = 0.116 is on the cited page but not in the quote
- **warn** `tasks[4].results[17].stats:n` number_on_page_not_in_quote: n = 74 is on the cited page but not in the quote
- **warn** `tasks[4].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[21].effect:se` number_on_page_not_in_quote: se = 0.162 is on the cited page but not in the quote
- **warn** `tasks[4].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[23].effect:se` number_on_page_not_in_quote: se = 0.237 is on the cited page but not in the quote
- **warn** `tasks[4].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[25].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[4].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 496 is on the cited page but not in the quote
- **warn** `tasks[4].results[27].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[4].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 352 is on the cited page but not in the quote
- **warn** `tasks[4].results[29].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[4].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[4].results[31].effect:se` number_on_page_not_in_quote: se = 0.205 is on the cited page but not in the quote
- **warn** `tasks[4].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[4].results[32].effect:se` number_on_page_not_in_quote: se = 0.198 is on the cited page but not in the quote
- **warn** `tasks[4].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 350 is on the cited page but not in the quote
- **warn** `tasks[4].results[34].effect:se` number_on_page_not_in_quote: se = 0.266 is on the cited page but not in the quote
- **warn** `tasks[7].results[0].stats:n` number_on_page_not_in_quote: n = 212 is on the cited page but not in the quote
- **warn** `tasks[7].results[1].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[7].results[2].stats:n` number_on_page_not_in_quote: n = 221 is on the cited page but not in the quote
- **warn** `tasks[7].results[3].stats:n` number_on_page_not_in_quote: n = 205 is on the cited page but not in the quote
- **warn** `tasks[7].results[4].stats:n` number_on_page_not_in_quote: n = 221 is on the cited page but not in the quote
- **warn** `tasks[7].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[5].effect:se` number_on_page_not_in_quote: se = 0.071 is on the cited page but not in the quote
- **warn** `tasks[7].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[6].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[7].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[8].effect:se` number_on_page_not_in_quote: se = 0.091 is on the cited page but not in the quote
- **warn** `tasks[7].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[10].effect:se` number_on_page_not_in_quote: se = 0.083 is on the cited page but not in the quote
- **warn** `tasks[7].results[11].effect:n_obs` n_not_in_quote: n_obs = 426 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[7].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[7].results[13].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[7].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[15].effect:se` number_on_page_not_in_quote: se = 0.077 is on the cited page but not in the quote
- **warn** `tasks[7].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- **warn** `tasks[7].results[16].effect:se` number_on_page_not_in_quote: se = 0.093 is on the cited page but not in the quote
- **warn** `tasks[7].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 638 is on the cited page but not in the quote
- **warn** `tasks[7].results[18].effect:se` number_on_page_not_in_quote: se = 0.034 is on the cited page but not in the quote
- **warn** `tasks[7].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 426 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 9 of 9 aligned (9 in r2); arms 28 of 28; outcomes 17 of 17
- estimands: 50 in both runs, 0 only here, 0 only in r2
- estimates: 43 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 27/36, arms 395/432
- design cells over 0 runs and the primary: 385 agree, 77 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[0].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[1].soc_major_group`: '11' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[1].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[2].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[2].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[3].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[4].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[4].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[4].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[2].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[3].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[4].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[4].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[5].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[5].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[6].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[6].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[7].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[8].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[9].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[10].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[10].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[11].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[11].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[12].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[12].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[4].arms[13].sample_expertise`: 'mixed' by 2 of 3 readings; also novice (1)
- `tasks[4].arms[13].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[5].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[5].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[5].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[6].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[6].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[6].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[7].task_structure`: 'open_ended' by 2 of 3 readings; also None (1)
- `tasks[7].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[7].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[6].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[6].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[7].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[7].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[8].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[8].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[9].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[9].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[10].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[10].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[11].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[12].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[13].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[14].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[14].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[7].arms[15].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[7].arms[15].ai_measure`: 'observed_usage' by 2 of 3 readings; also experimental_access (1)
- `tasks[8].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[8].task_embodiment`: 'remote' by 2 of 3 readings; also None (1)
- `tasks[8].arms[0].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[8].arms[1].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[8].arms[2].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[8].arms[3].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[8].arms[4].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
- `tasks[8].arms[5].sample_expertise`: 'novice' by 2 of 3 readings; also mixed (1)
