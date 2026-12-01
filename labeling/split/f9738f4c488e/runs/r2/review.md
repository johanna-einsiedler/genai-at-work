# Split extraction, a trial — The Role of Generative AI in Human Creative Processes: Experimental Evidence (f9738f4c488e)

Four passes run 2026-11-30 23:43 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 51,691 input and 32,858 output tokens, about $0.50. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Creative picture generation idea (Tasks 2 and 3) | Participants generated ideas for creative picture generation with a specific theme in under 100 Chinese characters. | university students | p. 4 ✓ “In each task, participants were asked to generate and describe their ideas in less than 100 Chinese characters within 12 minutes for creative picture generation with a specific theme.” |
| T2 | Willingness-to-pay for access to ChatGPT | Elicited participants' willingness-to-pay (WTP) to complete a creative task with ChatGPT rather than working individually. | university students | p. 5 ✓ “The fourth task was introduced to elicit the participants’ willingness-to-pay (WTP) for the manner in which they preferred to complete a creative task.” |
| T3 | Subjective experiences questionnaire | Questionnaire measuring satisfaction, self-efficacy, and perceived meaningfulness of the tasks. | university students | p. 28 ✓ “we collected participants’ perceived levels of satisfaction and self-efficacy when conducting the task, and the perceived meaningfulness of the task” |
| T4 | Post-treatment opinions on AI | Questionnaire measuring opinions on AI creativity and potential impacts. | university students | p. 26 ✓ “opinions regarding whether AI systems were creative, how likely AI systems would replace human workers in creative sectors, how optimistic it was for AI systems to enhance human work” |
| T5 | Post-treatment self-perceived skills | Self-rated skills in creativity, problem-solving, collaboration, and communication. | university students | p. 26 ✓ “their self-reported abilities in communication, collaboration, problem-solving, and creativity, all measured as top percentile rankings among all undergraduate and graduate students” |
| T6 | Divergent Association Task (DAT) | Objective creativity task measuring semantic distance between generated words. | university students | p. 26 ✓ “participants were asked to generate 10 nouns that were as different from each other as possible in all meanings and uses of the words.” |
| T7 | Time spent on creative task | Time taken to submit the creative idea. | university students | p. 32 ✓ “we recorded the time participants spent on each task.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6 | yes | no_ai_concurrent | Control | Completed the second and third tasks individually without AI. | university students | 63 | p. 7 ✓ “No. subjects 63” | p. 5 ✓ “A quarter of the participants were then randomly assigned to the control group, and continued to complete the second and third tasks individually.” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | Treatment | Completed the second and third tasks individually while having access to ChatGPT. | university students | 61 | p. 7 ✓ “No. subjects 61” | p. 5 ✓ “Another quarter of the participants were assigned to the treatment group, and completed the second and third tasks individually while having access to ChatGPT.” |
| T2 | T1, T2, T3, T4, T5, T6 |  |  | Team | Randomly matched into anonymous pairs to work as teams. | university students | 122 | p. 7 ✓ “No. subjects 122” | p. 5 ✓ “The remaining half of the participants were assigned to the team group, and were randomly matched into anonymous pairs to work as teams in the second and third tasks.” |
| C2 | T7 | yes | no_ai_prior | First Task | Completed the first task individually, without access to ChatGPT. | university students in the treatment group | 61 | p. 7 ✓ “No. subjects 61” | p. 5 ✓ “across groups, they all completed the first task individually, without access to ChatGPT or other generative AI technologies.” |
| T3 | T1 |  |  | OpenAI Version 3.5 | Generated ideas using ChatGPT 3.5 on the OpenAI website. | pure ChatGPT outputs |  |  | p. 73 ✓ “we generated 10 ideas using ChatGPT 3.5 on the OpenAI website.” |
| T4 | T1 |  |  | OpenAIx2 Version 3.5 | Generated ideas by having ChatGPT 3.5 converse with itself in a brainstorming process. | pure ChatGPT outputs |  |  | p. 74 ✓ “We generated another 10 ideas by having ChatGPT 3.5 converse with itself in a brainstorming process.” |
| T5 | T1 |  |  | Poe.com Version 3.5 | Asked ChatGPT 3.5 on Poe.com to generate ideas and extend them. | pure ChatGPT outputs |  |  | p. 74 ✓ “asked ChatGPT 3.5 to generate 10 ideas, before asking it to extend each idea.” |
| T6 | T1 |  |  | Poe.com Version 4.0 | Used ChatGPT 4 on Poe.com via subscription. | pure ChatGPT outputs |  |  | p. 74 ✓ “used ChatGPT 4 on Poe.com via subscription, and in the prompt we required a generation of 30 ideas.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| Out_1 | Grade | points | up | performance | rating | productivity_quality | output | average of the grades given by three evaluators | p. 5 ✓ “The participants were informed that the creativity of all ideas in all the four tasks would be evaluated on a 1-10 scale” |
| Out_1a | Grade (two evaluators) | points | up | performance | rating | productivity_quality | output | Grade calculated based on two evaluators | p. 76 ✓ “calculate grades by averaging over the pair of evaluators whose grades are most correlated” |
| Out_1b | Grade difference from the first task | points | up | performance | rating | productivity_quality | output | difference from grades in the first task | p. 79 ✓ “difference from grades in the first task as the outcome variable” |
| Out_2 | Willingness-to-pay (WTP) for ChatGPT access | Yuan | neutral | behaviour |  | secondary_outcome | worker | Becker-DeGroot-Marschak (BDM) method | p. 6 ✓ “We then separately elicited the WTP for the following scenarios: choosing (b) over (a) (with a negative value if (a) was preferred)” |
| Out_3 | Satisfaction | points | up | subjective |  | secondary_outcome | worker | self-reported levels of satisfaction on a scale of 1 to 10 | p. 13 ✓ “Self-reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group” |
| Out_4 | Self-efficacy | points | up | subjective |  | secondary_outcome | worker | self-reported levels of self-efficacy on a scale of 1 to 10 | p. 13 ✓ “self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group” |
| Out_5 | Meaningfulness | points | up | subjective |  | secondary_outcome | worker | perceived levels regarding how meaningful the task is on a scale of 1 to 10 | p. 13 ✓ “perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points” |
| Out_6 | Opinion: AI is creative | points | neutral | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 13 ✓ “less likely to believe that AI systems are creative (a decrease from 6.03 points out of the 1-10 scale in the control group” |
| Out_7 | Opinion: AI replaces human in creativity | points | neutral | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 13 ✓ “less likely to believe that AI might replace human in creative sectors (a decrease from 5.22 points out of the 1-10 scale” |
| Out_8 | Opinion: optimistic about AI in creativity enhancement | points | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 13 ✓ “the extent of optimism for AI to enhance human creativity (the average values for the control and treatment groups equals 6.79 points” |
| Out_9 | Opinion: optimistic about AI in general | points | up | subjective |  | secondary_outcome | worker | self-reported on a scale of 1 to 10 | p. 13 ✓ “the extent of optimism regarding that AI systems can have an overall positive influence on human society” |
| Out_10 | Skill: creative | percentile | up | subjective |  | secondary_outcome | worker | self-rated skills in creativity as top percentile rankings | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity” |
| Out_11 | Skill: problem-solving | percentile | up | subjective |  | secondary_outcome | worker | self-rated skills in problem-solving as top percentile rankings | p. 7 ✓ “Skill: Problem-solving (better than %)” |
| Out_12 | Skill: collaboration | percentile | up | subjective |  | secondary_outcome | worker | self-rated skills in collaboration as top percentile rankings | p. 7 ✓ “Skill: Collaboration (better than %)” |
| Out_13 | Skill: communication | percentile | up | subjective |  | secondary_outcome | worker | self-rated skills in communication as top percentile rankings | p. 14 ✓ “the self-rated communication skill decreased by 0.10 SDs” |
| Out_14 | Creativity: DAT score | points | up | performance | rating | productivity_quality | worker | semantic distance between the generated words | p. 27 ✓ “The semantic distance between the words is positively correlated to two widely used creative measures” |
| Out_15 | Creativity: modified-DAT score | points | up | performance | rating | productivity_quality | worker | semantic distance between the word pairs | p. 27 ✓ “the semantic distances between the word pairs were also subsequently calculated to generate the modified-DAT score.” |
| Out_16 | Time spent on the task | minutes | down | performance | duration | productivity_time | worker | The time spent on the task | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1 | T1 | T1 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Table 2, Table S4, Figure 1 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade | p. 9 ✓ “Table 2: Average and Heterogeneous Treatment Effects on Creative Performance” |
| E_G_T2 | T1 | T2 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Figure 1 | In Creative picture generation idea (Tasks 2 and 3), Team versus Control on Grade | p. 8 ✓ “Figure 1: Treatment effects on creative performances — Treatment effects on creative performances (Grade and Grade Distribution)” |
| E_G_T1_Bel | T1 | T1 vs C | Out_1 | Below Median |  | ai_vs_no_ai |  | Table 2, Table S4 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median | p. 8 ✓ “having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half” |
| E_G_T1_Abv | T1 | T1 vs C | Out_1 | Above Median |  | ai_vs_no_ai |  | Table 2, Table S4, Table S11 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median | p. 8 ✓ “the performance of the top half significantly dropped by about 0.25 points” |
| E_G_T1_Int | T1 | T1 vs C | Out_1 | Above Median vs Below Median |  | interaction |  | Table S8 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median vs Below Median | p. 80 ✓ “Table S8: Heterogeneous Treatment Effects on Creative Performance: Pooling the Sample while Adding Interaction Term” |
| E_G_T1_A | T1 | T1 vs C | Out_1 | full sample | Theme A | ai_vs_no_ai |  | Table S9 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, at Theme A | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_G_T1_Bel_A | T1 | T1 vs C | Out_1 | Below Median | Theme A | ai_vs_no_ai |  | Table S9 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median, at Theme A | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_G_T1_Abv_A | T1 | T1 vs C | Out_1 | Above Median | Theme A | ai_vs_no_ai |  | Table S9 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median, at Theme A | p. 81 ✓ “Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A” |
| E_G_T1_B | T1 | T1 vs C | Out_1 | full sample | Theme B | ai_vs_no_ai |  | Table S10 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, at Theme B | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_G_T1_Bel_B | T1 | T1 vs C | Out_1 | Below Median | Theme B | ai_vs_no_ai |  | Table S10 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median, at Theme B | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_G_T1_Abv_B | T1 | T1 vs C | Out_1 | Above Median | Theme B | ai_vs_no_ai |  | Table S10 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median, at Theme B | p. 81 ✓ “Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B” |
| E_G_T1_Bel2 | T1 | T1 vs C | Out_1 | Below Median (First Task Grade) |  | ai_vs_no_ai |  | Table S5 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median (First Task Grade) | p. 78 ✓ “Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task” |
| E_G_T1_Abv2 | T1 | T1 vs C | Out_1 | Above Median (First Task Grade) |  | ai_vs_no_ai |  | Table S5 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median (First Task Grade) | p. 78 ✓ “Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task” |
| E_G2_T1 | T1 | T1 vs C | Out_1a | full sample |  | ai_vs_no_ai |  | Table S6 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators) | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_G2_T1_Bel | T1 | T1 vs C | Out_1a | Below Median |  | ai_vs_no_ai |  | Table S6 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators), for Below Median | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_G2_T1_Abv | T1 | T1 vs C | Out_1a | Above Median |  | ai_vs_no_ai |  | Table S6 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators), for Above Median | p. 79 ✓ “Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators” |
| E_Gd_T1 | T1 | T1 vs C | Out_1b | full sample |  | ai_vs_no_ai |  | Table S7 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_Gd_T1_Bel | T1 | T1 vs C | Out_1b | Below Median |  | ai_vs_no_ai |  | Table S7 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task, for Below Median | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_Gd_T1_Abv | T1 | T1 vs C | Out_1b | Above Median |  | ai_vs_no_ai |  | Table S7 | In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task, for Above Median | p. 79 ✓ “Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable” |
| E_W_T1 | T2 | T1 vs C | Out_2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_W_T2 | T2 | T2 vs C | Out_2 | full sample |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_W_T1_Abv | T2 | T1 vs C | Out_2 | Above Median |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Above Median | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_W_T2_Abv | T2 | T2 vs C | Out_2 | Above Median |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Above Median | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_W_T1_Bel | T2 | T1 vs C | Out_2 | Below Median |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Below Median | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_W_T2_Bel | T2 | T2 vs C | Out_2 | Below Median |  | ai_vs_no_ai |  | Table 3 | In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Below Median | p. 12 ✓ “Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access” |
| E_Sat_T1 | T3 | T1 vs C | Out_3 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Treatment versus Control on Satisfaction | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sat_T2 | T3 | T2 vs C | Out_3 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Team versus Control on Satisfaction | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_SE_T1 | T3 | T1 vs C | Out_4 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Treatment versus Control on Self-efficacy | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_SE_T2 | T3 | T2 vs C | Out_4 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Team versus Control on Self-efficacy | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Mean_T1 | T3 | T1 vs C | Out_5 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Treatment versus Control on Meaningfulness | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Mean_T2 | T3 | T2 vs C | Out_5 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Subjective experiences questionnaire, Team versus Control on Meaningfulness | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op1_T1 | T4 | T1 vs C | Out_6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Treatment versus Control on Opinion: AI is creative | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op1_T2 | T4 | T2 vs C | Out_6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Team versus Control on Opinion: AI is creative | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op2_T1 | T4 | T1 vs C | Out_7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Treatment versus Control on Opinion: AI replaces human in creativity | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op2_T2 | T4 | T2 vs C | Out_7 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Team versus Control on Opinion: AI replaces human in creativity | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op3_T1 | T4 | T1 vs C | Out_8 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Treatment versus Control on Opinion: optimistic about AI in creativity enhancement | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op3_T2 | T4 | T2 vs C | Out_8 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Team versus Control on Opinion: optimistic about AI in creativity enhancement | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op4_T1 | T4 | T1 vs C | Out_9 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Treatment versus Control on Opinion: optimistic about AI in general | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Op4_T2 | T4 | T2 vs C | Out_9 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment opinions on AI, Team versus Control on Opinion: optimistic about AI in general | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk1_T1 | T5 | T1 vs C | Out_10 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Treatment versus Control on Skill: creative | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk1_T2 | T5 | T2 vs C | Out_10 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Team versus Control on Skill: creative | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk2_T1 | T5 | T1 vs C | Out_11 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Treatment versus Control on Skill: problem-solving | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk2_T2 | T5 | T2 vs C | Out_11 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Team versus Control on Skill: problem-solving | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk3_T1 | T5 | T1 vs C | Out_12 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Treatment versus Control on Skill: collaboration | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk3_T2 | T5 | T2 vs C | Out_12 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Team versus Control on Skill: collaboration | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk4_T1 | T5 | T1 vs C | Out_13 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Treatment versus Control on Skill: communication | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_Sk4_T2 | T5 | T2 vs C | Out_13 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Post-treatment self-perceived skills, Team versus Control on Skill: communication | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_DAT_T1 | T6 | T1 vs C | Out_14 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Divergent Association Task (DAT), Treatment versus Control on Creativity: DAT score | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_DAT_T2 | T6 | T2 vs C | Out_14 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Divergent Association Task (DAT), Team versus Control on Creativity: DAT score | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_mDAT_T1 | T6 | T1 vs C | Out_15 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Divergent Association Task (DAT), Treatment versus Control on Creativity: modified-DAT score | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_mDAT_T2 | T6 | T2 vs C | Out_15 | full sample |  | ai_vs_no_ai |  | Figure 3 | In Divergent Association Task (DAT), Team versus Control on Creativity: modified-DAT score | p. 14 ✓ “Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI” |
| E_T_T2 | T7 | T1 vs C2 | Out_16 | full sample | Task 2 | pre_vs_post |  |  | In Time spent on creative task, Treatment versus First Task on Time spent on the task, at Task 2 | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available” |
| E_T_T3 | T7 | T1 vs C2 | Out_16 | full sample | Task 3 | pre_vs_post |  |  | In Time spent on creative task, Treatment versus First Task on Time spent on the task, at Task 3 | p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task (the decrease equaled to 0.65 SDs, p < 0.001)” |
| E_AI1 | T1 | T3 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Table S3 | In Creative picture generation idea (Tasks 2 and 3), OpenAI Version 3.5 versus Control on Grade | p. 75 ✓ “Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects” |
| E_AI2 | T1 | T4 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Table S3 | In Creative picture generation idea (Tasks 2 and 3), OpenAIx2 Version 3.5 versus Control on Grade | p. 75 ✓ “Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects” |
| E_AI3 | T1 | T5 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Table S3 | In Creative picture generation idea (Tasks 2 and 3), Poe.com Version 3.5 versus Control on Grade | p. 75 ✓ “Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects” |
| E_AI4 | T1 | T6 vs C | Out_1 | full sample |  | ai_vs_no_ai |  | Table S3 | In Creative picture generation idea (Tasks 2 and 3), Poe.com Version 4.0 versus Control on Grade | p. 75 ✓ “Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1: Descpritive Statistics

Cells found on the page: 60/60 (table_cells).

| Variable | Mean Treatment | Mean Control | Mean Team | Difference Treat.-Control | Difference Team-Control | Difference Treat.-Team |
|---|---|---|---|---|---|---|
| Age | 21.3 | 21.5 | 21.4 | -0.13 | -0.10 | -0.03 |
| Female (%) | 75 | 68 | 69 | 7.2 | 0.6 | 6.6 |
| AI past experience (scale of 1 to 3) | 1.89 | 1.86 | 1.84 | 0.03 | -0.01 | 0.04 |
| Opinion: AI is creative (scale of 1 to 10) | 5.92 | 6.25 | 5.98 | -0.34 | -0.28 | -0.06 |
| Opinion: AI replaces human in creativity (scale of 1 to 10) | 4.64 | 5.10 | 4.46 | -0.46 | -0.64** | 0.18 |
| Opinion: Optimistic about AI in creativity enhancement (scale of 1 to 10) | 6.34 | 6.65 | 6.32 | -0.31 | -0.33 | 0.02 |
| Opinion: Optimistic about AI in general (scale of 1 to 10) | 7.49 | 7.30 | 7.07 | 0.19 | -0.23 | 0.42 |
| Skill: Creativity (better than %) | 55.8 | 55.2 | 54.3 | 0.52 | -0.95 | 1.47 |
| Skill: Problem-solving (better than %) | 57.5 | 58.9 | 58.7 | -1.40 | -0.21 | -1.19 |
| Skill: Communication (better than %) | 56.7 | 60.2 | 57.0 | -3.49 | -3.20 | -0.29 |
| Skill: Collaboration (better than %) | 57.2 | 59.0 | 59.4 | -1.75 | 0.43 | -2.18 |
| Major: STEM (%) | 29.5 | 41.3 | 24.6 | -11.8 | -16.7** | 4.9 |
| Major: Social Sciences (%) | 39.3 | 44.4 | 63.1 | -5.1 | 18.7** | -23.8*** |
| Major: Arts (%) | 14.8 | 1.6 | 3.3 | 13.2*** | 1.7 | 11.5** |
| Major: Other (%) | 16.4 | 12.7 | 9.0 | 3.7 | -3.7 | 7.4 |
| Average grade (First Task) | 7.2 | 7.1 | 7.0 | 0.15 | -0.02 | 0.17 |
| Creativity: DAT score | 83.0 | 82.9 | 82.6 | 0.10 | -0.33 | 0.43 |
| Creativity: modified-DAT score | 82.3 | 81.6 | 83.1 | 0.67 | 1.44 | -0.77 |
| No. subjects | 61 | 63 | 122 |  |  |  |
| No. sessions | 2 | 2 | 5 |  |  |  |

*Notes:* “AI past experience” takes three values: 1 (never use before), 2 (recently use less than once a week), and 3 (recently use more than once a week). The value of the fouropinion variables indicates the extent to which the participant agrees with the corresponding statements. The value of the four skill variables indicates better than whatpercentage of all students at the university the participant considers herself to be, in terms of the corresponding skill. The DAT score and the modified-DAT score both havea theoretical minimum value of zero and a theoretical maximum value of 200.∗∗p<0.05;∗∗∗p<0.01

### Table 2 (p. 9) — Table 2: Average and Heterogeneous Treatment Effects on Creative Performance

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.131 | 0.011 | -0.245*** | -0.225 | -0.112 | -0.004 | -0.123 |
| Treated (SE) | (0.176) | (0.264) | (0.092) | (0.379) | (0.244) | (0.132) | (0.411) |
| Overlapping Percentage |  |  |  | -0.034 |  |  | 0.474 |
| Overlapping Percentage (SE) |  |  |  | (0.823) |  |  | (0.889) |
| Prompt Count |  |  |  |  | -0.018 |  | -0.002 |
| Prompt Count (SE) |  |  |  |  | (0.044) |  | (0.023) |
| Character Count in Prompts |  |  |  |  |  | -0.001 | -0.002** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.001) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.151*** | -1.134*** | -1.135*** | -1.132*** |
| Theme A (SE) | (0.093) | (0.164) | (0.258) | (0.271) | (0.288) | (0.260) | (0.270) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.124 | 0.131 | 0.143 | 0.148 |
| Second Task (SE) | (0.093) | (0.164) | (0.258) | (0.260) | (0.257) | (0.250) | (0.249) |
| Constant | 7.484*** | 7.423*** | 7.637*** | 7.635*** | 7.632*** | 7.635*** | 7.656*** |
| Constant (SE) | (0.228) | (0.508) | (0.213) | (0.203) | (0.212) | (0.204) | (0.184) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicatesone of the two themes used in the second and third tasks. Control variables include the unbalanced variables of major and one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table 3 (p. 12) — Table 3: Average and Heterogeneous Treatment Effects on WTP for ChatGPT Access

Cells found on the page: 29/29 (table_cells).

| WTP for access to ChatGPT | (1) Full Sample | (2) Above Median | (3) Below Median |
|---|---|---|---|
| Treated | −0.6058 ∗ | −0.5274 | −0.7544 |
| Treated (SE) | (0.3307) | (0.6570) | (0.6657) |
| Team | −0.9243 ∗∗ | −1.3176 ∗∗ | −0.6095 |
| Team (SE) | (0.4118) | (0.5584) | (0.4197) |
| Constant | 1.8812 ∗∗∗ | 2.3781 ∗∗∗ | 1.5194 ∗∗ |
| Constant (SE) | (0.5016) | (0.8839) | (0.6613) |
| Observations | 246 | 123 | 123 |
| R 2 | 0.0253 | 0.0760 | 0.0343 |
| Adjusted R 2 | 0.0008 | 0.0282 | −0.0157 |

*Notes:* Observations are at the participant level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of major and one of the opinion scales. ∗p<0.1; ∗∗ p<0.05; ∗∗∗ p<0.01

### Table S1 (p. 27) — Table S1: Overall structure of the experiment

Cells found on the page: 2/2 (table_cells).

|  | Control | Team | Treatment |
|---|---|---|---|
| • Task 1 | Alone | Alone | Alone |
| • Tasks 2-3 | Alone | Paired | ChatGPT |

### Table S2 (p. 31) — Table S2: Themes of the creative tasks

Cells found on the page: 3/3 (table_cells).

| Task No. | Theme |
|---|---|
| 1 | How come he/she/it looks like this? |
| 2-3 | How come he/she/it is here? |
| (in randomized order) | How come he/she/it is learning this new skill? |
| 4 | He/She/It had such a dream. |

### Table S3 (p. 75) — Table S3: Mean Grades of Outputs generated by ChatGPT and human subjects

Cells found on the page: 16/16 (table_cells).

| Theme | OpenAI Version 3.5 | OpenAI×2 Version 3.5 | Poe.com Version 3.5 | Poe.com Version 4.0 | Without ChatGPT Access Above Median | Without ChatGPT Access Below Median | With ChatGPT Access Above Median | With ChatGPT Access Below Median |
|---|---|---|---|---|---|---|---|---|
| Theme “here” | 5.62 | 6.08 | 2.85 | 4.22 | 5.90 | 5.67 | 5.71 | 5.55 |
| Theme “skill” | 7.58 | 7.57 | 7.24 | 7.16 | 6.97 | 6.82 | 6.90 | 7.10 |

*Notes:* We generated 10 ideas for each theme using ChatGPT 3.5 on the corresponding website. OpenAI×2indicates that these ideas were generated by ChatGPT conversing with itself in a brainstorming process. For ChatGPT 4, we asked the AI to generate 30 idea for the theme all at once in a single prompt. Human outputs are reported in divided samples based on participants’ performance in the Divergent Association Task (DAT) score.

### Table S4 (p. 78) — Table S4: Average and Heterogeneous Treatment Effects on Creative Performance: without control variables

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.023 | 0.076 | -0.129*** | -0.027 | -0.008 | 0.004 | 0.025 |
| Treated (SE) | (0.092) | (0.181) | (0.016) | (0.474) | (0.302) | (0.128) | (0.461) |
| Overlapping Percentage |  |  |  | -0.183 |  |  | 0.005 |
| Overlapping Percentage (SE) |  |  |  | (0.873) |  |  | (1.020) |
| Prompt Count |  |  |  |  | -0.017 |  | -0.008 |
| Prompt Count (SE) |  |  |  |  | (0.042) |  | (0.029) |
| Character Count in Prompts |  |  |  |  |  | -0.001 | -0.001 |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.002) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.148*** | -1.135*** | -1.142*** | -1.137*** |
| Theme A (SE) | (0.092) | (0.162) | (0.254) | (0.266) | (0.284) | (0.256) | (0.274) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.126 | 0.131 | 0.134 | 0.135 |
| Second Task (SE) | (0.092) | (0.162) | (0.254) | (0.254) | (0.253) | (0.252) | (0.254) |
| Constant | 6.970*** | 7.026*** | 6.948*** | 6.945*** | 6.937*** | 6.939*** | 6.936*** |
| Constant (SE) | (0.085) | (0.028) | (0.187) | (0.193) | (0.198) | (0.187) | (0.191) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicates oneof the two themes used in the second and third tasks. No other control variables are included.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S5 (p. 78) — Table S5: Average and Heterogeneous Treatment Effects on Creative Performance: below and above the median of grades in the first task

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.131 | 0.194 | -0.436** | -0.204 | -0.193 | -0.015 | -0.058 |
| Treated (SE) | (0.176) | (0.192) | (0.197) | (0.135) | (0.138) | (0.171) | (0.189) |
| Overlapping Percentage |  |  |  | -0.390 |  |  | -0.005 |
| Overlapping Percentage (SE) |  |  |  | (0.439) |  |  | (0.576) |
| Prompt Count |  |  |  |  | -0.031 |  | 0.012 |
| Prompt Count (SE) |  |  |  |  | (0.027) |  | (0.026) |
| Character Count in Prompts |  |  |  |  |  | -0.002*** | -0.002* |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.000) | (0.001) |
| Theme A | -1.236*** | -1.248*** | -1.206*** | -1.205*** | -1.184*** | -1.181*** | -1.186*** |
| Theme A (SE) | (0.093) | (0.073) | (0.143) | (0.143) | (0.136) | (0.129) | (0.136) |
| Second Task | -0.031 | 0.032 | -0.101 | -0.093 | -0.090 | -0.056 | -0.054 |
| Second Task (SE) | (0.093) | (0.073) | (0.143) | (0.149) | (0.137) | (0.130) | (0.131) |
| Constant | 7.484*** | 7.320*** | 7.670*** | 7.642*** | 7.650*** | 7.631*** | 7.634*** |
| Constant (SE) | (0.228) | (0.347) | (0.349) | (0.354) | (0.350) | (0.341) | (0.331) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S6 (p. 79) — Table S6: Average and Heterogeneous Treatment Effects on Creative Performance: Grade calculated based on two evaluators

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.032 | 0.106 | -0.088*** | -0.275 | -0.269 | 0.001 | -0.266 |
| Treated (SE) | (0.136) | (0.250) | (0.021) | (0.629) | (0.430) | (0.297) | (0.656) |
| Overlapping Percentage |  |  |  | 0.327 |  |  | 0.551 |
| Overlapping Percentage (SE) |  |  |  | (1.115) |  |  | (1.170) |
| Prompt Count |  |  |  |  | 0.025 |  | 0.045 |
| Prompt Count (SE) |  |  |  |  | (0.063) |  | (0.029) |
| Character Count in Prompts |  |  |  |  |  | -0.000 | -0.003*** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.002) | (0.001) |
| Theme A | -1.281*** | -1.317*** | -1.284*** | -1.290*** | -1.308*** | -1.278*** | -1.306*** |
| Theme A (SE) | (0.091) | (0.220) | (0.296) | (0.314) | (0.346) | (0.310) | (0.319) |
| Second Task | -0.055 | -0.257 | 0.146 | 0.141 | 0.135 | 0.153 | 0.156 |
| Second Task (SE) | (0.091) | (0.220) | (0.296) | (0.297) | (0.298) | (0.292) | (0.290) |
| Constant | 7.756*** | 7.682*** | 7.806*** | 7.821*** | 7.813*** | 7.805*** | 7.841*** |
| Constant (SE) | (0.296) | (0.584) | (0.216) | (0.193) | (0.202) | (0.213) | (0.168) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S7 (p. 79) — Table S7: Average and Heterogeneous Treatment Effects on Creative Performance: difference from grades in the first task as the outcome variable

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.293** | -0.041 | -0.448*** | -0.295 | -0.203 | 0.022 | -0.123 |
| Treated (SE) | (0.132) | (0.336) | (0.076) | (0.484) | (0.347) | (0.291) | (0.411) |
| Overlapping Percentage |  |  |  | -0.268 |  |  | 0.474 |
| Overlapping Percentage (SE) |  |  |  | (0.722) |  |  | (0.889) |
| Prompt Count |  |  |  |  | -0.034 |  | -0.002 |
| Prompt Count (SE) |  |  |  |  | (0.034) |  | (0.023) |
| Character Count in Prompts |  |  |  |  |  | -0.003** | -0.002** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.001) | (0.001) |
| Theme A | -1.236*** | -1.351*** | -1.151*** | -1.146*** | -1.119*** | -1.119*** | -1.132*** |
| Theme A (SE) | (0.093) | (0.164) | (0.258) | (0.268) | (0.277) | (0.250) | (0.270) |
| Second Task | -0.031 | -0.204 | 0.124 | 0.128 | 0.138 | 0.161 | 0.148 |
| Second Task (SE) | (0.093) | (0.164) | (0.258) | (0.257) | (0.254) | (0.239) | (0.249) |
| Constant | 0.316 | 0.469 | -0.001 | -0.014 | -0.010 | -0.004 | 7.656*** |
| Constant (SE) | (0.388) | (0.467) | (0.540) | (0.541) | (0.542) | (0.523) | (0.184) |
| N | 248 | 124 | 124 | 124 | 124 | 124 | 124 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S8 (p. 80) — Table S8: Heterogeneous Treatment Effects on Creative Performance: Pooling the Sample while Adding Interaction Term

Cells found on the page: 54/54 (table_cells).

| Grade | (1) | (2) | (3) | (4) |
|---|---|---|---|---|
| Treated | -0.131 | -0.042 | 0.253 | 0.363 |
| Treated (SE) | (0.176) | (0.278) | (0.286) | (0.499) |
| Above Median |  | 0.206* | 0.197* | 0.194* |
| Above Median (SE) |  | (0.118) | (0.116) | (0.113) |
| Treated×Above Median |  | -0.181 | -0.189 | -0.415 |
| Treated×Above Median (SE) |  | (0.201) | (0.191) | (0.625) |
| Character Count in Prompts |  |  | -0.002*** | -0.002* |
| Character Count in Prompts (SE) |  |  | (0.000) | (0.001) |
| Character Count in Prompts×Above Median |  |  |  | 0.001 |
| Character Count in Prompts×Above Median (SE) |  |  |  | (0.002) |
| Theme A | -1.236*** | -1.236*** | -1.214*** | -1.214*** |
| Theme A (SE) | (0.093) | (0.093) | (0.079) | (0.081) |
| Second Task | -0.031 | -0.031 | -0.017 | -0.022 |
| Second Task (SE) | (0.093) | (0.093) | (0.078) | (0.085) |
| Constant | 7.484*** | 7.404*** | 7.390*** | 7.389*** |
| Constant (SE) | (0.228) | (0.227) | (0.214) | (0.216) |
| N | 248 | 248 | 248 | 248 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of major and one of the opinion scales. ∗p<0.1; ∗∗p<0.05; ∗∗∗p<0.01

### Table S9 (p. 81) — Table S9: Average and Heterogeneous Treatment Effects on Creative Performance: Theme A

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.175* | -0.109 | -0.259 | -0.103 | 0.033 | -0.075 | -0.020 |
| Treated (SE) | (0.058) | (0.365) | (0.234) | (0.282) | (0.464) | (0.223) | (0.361) |
| Overlapping Percentage |  |  |  | -0.260* |  |  | 0.380 |
| Overlapping Percentage (SE) |  |  |  | (0.103) |  |  | (0.256) |
| Prompt Count |  |  |  |  | -0.034 |  | -0.043 |
| Prompt Count (SE) |  |  |  |  | (0.029) |  | (0.062) |
| Character Count in Prompts |  |  |  |  |  | -0.001** | -0.000 |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.000) | (0.002) |
| Second Task | 0.088 | -0.049 | 0.160 | 0.159 | 0.132 | 0.160 | 0.126 |
| Second Task (SE) | (0.047) | (0.293) | (0.260) | (0.262) | (0.275) | (0.262) | (0.286) |
| Constant | 5.832*** | 5.482*** | 6.389*** | 6.379*** | 6.390*** | 6.382*** | 6.401*** |
| Constant (SE) | (0.120) | (0.360) | (0.276) | (0.263) | (0.285) | (0.277) | (0.326) |
| N | 124 | 62 | 62 | 62 | 62 | 62 | 62 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S10 (p. 81) — Table S10: Average and Heterogeneous Treatment Effects on Creative Performance: Theme B

Cells found on the page: 60/60 (table_cells).

| Grade | (1) Treated and Control | (2) Below Median | (3) Above Median | (4) Above Median | (5) Above Median | (6) Above Median | (7) Above Median |
|---|---|---|---|---|---|---|---|
| Treated | -0.114 | 0.087 | -0.239 | -0.362 | -0.381 | 0.333 | -0.211 |
| Treated (SE) | (0.153) | (0.046) | (0.337) | (0.476) | (0.564) | (0.550) | (0.795) |
| Overlapping Percentage |  |  |  | 0.228 |  |  | 0.919 |
| Overlapping Percentage (SE) |  |  |  | (1.212) |  |  | (0.882) |
| Prompt Count |  |  |  |  | 0.023 |  | 0.117* |
| Prompt Count (SE) |  |  |  |  | (0.123) |  | (0.047) |
| Character Count in Prompts |  |  |  |  |  | -0.004 | -0.008** |
| Character Count in Prompts (SE) |  |  |  |  |  | (0.004) | (0.002) |
| Second Task | -0.380* | -0.638* | -0.115 | -0.119 | -0.140 | -0.075 | -0.176 |
| Second Task (SE) | (0.150) | (0.205) | (0.327) | (0.329) | (0.361) | (0.299) | (0.383) |
| Constant | 8.152*** | 8.406*** | 7.865*** | 7.872*** | 7.854*** | 7.956*** | 8.041*** |
| Constant (SE) | (0.493) | (0.908) | (0.231) | (0.213) | (0.281) | (0.310) | (0.299) |
| N | 124 | 62 | 62 | 62 | 62 | 62 | 62 |

*Notes:* Observations are at the output level. Standard errors clustered at the session level are reported in parentheses. Control variables include the unbalanced variables of majorand one of the opinion scales.∗p<0.1;∗∗p<0.05;∗∗∗p<0.01

### Table S11 (p. 82) — Table S11: Treatment Effect on Creative Performance: adding character count in responses as a mediating variable

Cells found on the page: 37/37 (table_cells).

| Grade | (1) | (2) | (3) |
|---|---|---|---|
| Treated | -0.245*** | -0.386*** | -0.253 |
| Treated (SE) | (0.092) | (0.045) | (0.288) |
| Character Count in Responses |  | 0.000 | 0.000 |
| Character Count in Responses (SE) |  | (0.000) | (0.000) |
| Overlapping Percentage |  |  | 0.387 |
| Overlapping Percentage (SE) |  |  | (0.804) |
| Prompt Count |  |  | -0.055 |
| Prompt Count (SE) |  |  | (0.062) |
| Character Count in Prompts |  |  | -0.002*** |
| Character Count in Prompts (SE) |  |  | (0.001) |
| Theme A | -1.151*** | -1.170*** | -1.157*** |
| Theme A (SE) | (0.258) | (0.273) | (0.237) |
| Second Task | 0.124 | 0.127 | 0.185 |
| Second Task (SE) | (0.258) | (0.257) | (0.235) |
| Constant | 7.637*** | 7.624*** | 7.583*** |
| Constant (SE) | (0.213) | (0.220) | (0.205) |
| N | 124 | 124 | 124 |

*Notes:* Observations are at the output level, pooling the second and third tasks. Standard errors clustered at the session level are reported in parentheses. “Theme A” indicates one of the two themes used in the second and third tasks. Control variables include the unbalanced variables of major and one of the opinion scales. ∗ p < 0.1; ∗∗ p < 0.05; ∗∗∗ p < 0.01

### Figure 1 (p. 8) — Figure 1: Treatment effects on creative performances

Treatment effects on creative performances (Grade and Grade Distribution)

| label | value |
|---|---|
| Team: Mean | 6.67 |
| Control: Mean | 6.32 |
| Treated: Mean | 6.31 |

Numbers found on the page: 3/3.

### Figure 2 (p. 10) — Figure 2: Willingness to pay

Willingness to pay (WTP Distribution and Transitivity)

| label | value |
|---|---|
| WTP ChatGPT minus Individual: Mean | 1.44 |
| WTP ChatGPT minus Team: Mean | 1.09 |
| WTP Team minus Individual: Mean | 0.26 |
| WTP ChatGPT minus Team (direct): Mean | 1.09 |
| WTP ChatGPT minus Team (indirect): Mean | 1.18 |

Numbers found on the page: 5/5.

### Figure 3 (p. 14) — Figure 3: Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI

Treatment effects on self-perception, creativity, job satisfaction and attitudes towards AI

### Numbers stated in the text

- p. 6 ✓ “On average, participants in the treatment group prompted a total of 15 times (1.92 SDs) with ChatGPT when completing the second and third tasks.” — ChatGPT prompt count
- p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available (p < 0.05).” — Time spent on tasks
- p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task (the decrease equaled to 0.65 SDs, p < 0.001), possibly reflecting a learning effect.” — Time spent on the third task
- p. 7 ✓ “The percentage of words in the submitted output found in ChatGPT’s responses equaled to 59.27% (2.06 SDs).” — Output overlap with ChatGPT responses
- p. 7 ✓ “In the treatment group, participants assessed ChatGPT’s contribution to be 39.10% (2.16 SDs).” — Participant assessment of ChatGPT contribution
- p. 8 ✓ “In contrast, the mean grade in the team group increases by 0.31 points (0.22 SDs, p < 0.05) relative to the control group, whose mean grade is 6.34 points.” — Mean grade difference
- p. 8 ✓ “As shown in Table 2, having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half (column 2), whose mean grade in the control group equaled to 6.25 points.” — Effect of ChatGPT on the bottom half performance
- p. 10 ✓ “They were willing to offer a mean payment of 0.26 Yuan (0.08 SDs) for working in two-person teams relative to working individually.” — WTP for teamwork relative to working individually
- p. 10 ✓ “Their average WTP equaled to 1.09 Yuan (0.36 SDs) for working individually but with access to ChatGPT relative to working in two-person teams.” — WTP for ChatGPT access relative to teamwork
- p. 13 ✓ “Self-reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs) and 0.48 points (0.22 SDs) in the treatment group and team group, respectively.” — Self-reported satisfaction levels
- p. 13 ✓ “Similarly, self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points (0.15 SDs) and 0.53 points (0.25 SDs) in the treatment group and team group, respectively.” — Self-reported self-efficacy levels
- p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points (0.22 SDs) compared to the control group, whose average level equals to 6.60 points.” — Perceived meaningfulness of the task
- p. 13 ✓ “Yet, no significant treatment effect is found on the extent of optimism for AI to enhance human creativity (the average values for the control and treatment groups equals 6.79 points and 6.44 points out of the 1-10 scale, respectively), or the extent of optimism regarding that AI systems can have an overall positive influence on human society (the mean value for the control and treatment groups equals 7.24 points and 7.38 points out of the 1-10 scale, respectively).” — Optimism towards AI enhancement
- p. 14 ✓ “As reported in Figure 3b, human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively, while having no significant impact on communication skill.” — Self-rated skills after human-human collaboration
- p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs, the self-rated communication skill decreased by 0.10 SDs, and there were no significant changes in the self-rated levels of the two other skills.” — Self-rated skills after interacting with ChatGPT
- p. 14 ✓ “Last, as shown in Figure 3b, experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score; their effect on the DAT score are statistically insignificant.” — Modified-DAT score treatment effects
- p. 15 ✓ “WTP for access to ChatGPT relative to working alone in a future creative task on average equaled to 1.44 Yuan out of their 10-Yuan budget.” — WTP for access to ChatGPT
- p. 28 ✓ “Across the four tasks, 19.8% of the submission times exceeded 12 minutes.” — Submission times exceeding the limit
- p. 30 ✓ “We calculated the pairwise Cronbach’s alpha among the evaluations of the three evaluators for the two main tasks, which equaled to 0.67, 0.66 and 0.68 for one task, and 0.58, 0.7 and 0.52 for the other task.” — Evaluator Cronbach's alpha
- p. 31 ✓ “On average, each evaluator ended up earning 185.61 Yuan (26.20 USD).” — Evaluator earnings
- p. 32 ✓ “On average, participants received a total payment of 64.40 Chinese Yuan including a 5-Yuan show-up fee, which equaled to about 9.09 USD based on the exchange rate at the time of the experiment.” — Average participant payment
- p. 32 ✓ “The maximum and minimum values of the payment equaled to 17.5 Yuan (2.47 USD) and 323.3 Yuan (45.64 USD), respectively.” — Maximum and minimum participant payments
- p. 33 ✓ “At the time, 33.7% of the participants in our sample reported never having interacted with ChatGPT before, 47.6% of them reported recently interacting with ChatGPT less than once in a week, and the remaining 17.9% reported recently interacting with ChatGPT more than once in a week.” — Participant ChatGPT usage history
- p. 73 ✓ “Participants in the team group on average sent text chats to the other team member 24 times (2.60 SDs), and the average total character count of all texts exchanged by the two team members during the two tasks equaled to 502 characters (2.49 SDs).” — Team communication intensity
- p. 73 ✓ “The percentage of words in the submitted output found in the conversation between the team members equaled to 61.44% (1.79 SDs).” — Output overlap with team conversation
- p. 73 ✓ “in the team group, participants assessed that the other team member’s contribution was about 51.52% (2.85 SDs).” — Participant assessment of team member contribution
- p. 73 ✓ “Participants on average submitted their answers in 10.1 minutes; the median submission time equaled to 10.8 minutes; 20.5% of the submission time reached the 12-minute limit.” — Submission time statistics
- p. 77 ✓ “The coefficient of variation (CV) of the grades equals to 0.213 (0.217) and 0.218 (0.218) in the control and treatment groups, respectively, in one (the other one) of the two tasks.” — Coefficient of variation of the grades
- p. 77 ✓ “The Gini coefficient of potential payments equals to 0.66 (0.64) and 0.67 (0.66) in the control and treatment group, respectively, in one (the other one) of the two tasks.” — Gini coefficient of potential payments

## c. The estimates mapped to the estimands

### E_G_T1 — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_est1 | main | Table 2, col (1) Treated and Control, row Treated | Regression with controls for unbalanced variables |  | 6.34 |  |  |  |  | 248 | -0.131 | -0.131 | regression_coefficient | points | 0.176 |  |  |  |  | session | p. 9 ✓ “Treated \| -0.131 \| 0.011 \| -0.245*** \| -0.225 \| -0.112 \| -0.004 \| -0.123 \|” | p. 7 ✓ “there is no difference in the mean grade between the treatment and control groups (also see column 1 of Table 2).” |
| E_G_T1_est2 | robustness | Table S4, col (1) Treated and Control, row Treated | Regression without control variables |  | 6.34 |  |  |  |  | 248 | -0.023 | -0.023 | regression_coefficient | points | 0.092 |  |  |  |  | session | p. 78 ✓ “Treated \| -0.023 \| 0.076 \| -0.129*** \| -0.027 \| -0.008 \| 0.004 \| 0.025 \|” |  |
| E_G_T1_est3 | robustness | Table S5, col (1) Treated and Control, row Treated | Alternative sample split based on first task grade |  | 6.34 |  |  |  |  | 248 | -0.131 | -0.131 | regression_coefficient | points | 0.176 |  |  |  |  | session | p. 78 ✓ “Treated \| -0.131 \| 0.194 \| -0.436** \| -0.204 \| -0.193 \| -0.015 \| -0.058 \|” |  |
| E_G_T1_est4 | supporting | Table S8, col (1), row Treated | Regression pooling the sample while adding interaction term |  | 6.34 |  |  |  |  | 248 | -0.131 | -0.131 | regression_coefficient | points | 0.176 |  |  |  |  | session | p. 80 ✓ “Treated \| -0.131 \| -0.042 \| 0.253 \| 0.363 \|” |  |
| E_G_T1_est5 | supporting | Figure 1, panel b | Reported means in Figure 1 |  | 6.32 |  |  | 6.31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Control: Mean: 6.32” |  |

*Why E_G_T1_est1 is the main estimate:* Main text table with preferred controls

### E_G_T2 — In Creative picture generation idea (Tasks 2 and 3), Team versus Control on Grade

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T2_est1 | main | text | Difference of means |  | 6.34 |  |  |  |  |  | 0.31 | 0.31 | mean_difference | points |  |  |  | <0.05 |  |  | p. 8 ✓ “the mean grade in the team group increases by 0.31 points (0.22 SDs, p < 0.05) relative to the control group, whose mean grade is 6.34 points.” |  |
| E_G_T2_est2 | supporting | text | Standardized difference of means |  | 6.34 |  |  |  |  |  | 0.22 | 0.22 | standardized_difference | SDs |  |  |  | <0.05 |  |  | p. 8 ✓ “the mean grade in the team group increases by 0.31 points (0.22 SDs, p < 0.05) relative to the control group, whose mean grade is 6.34 points.” |  |

*Why E_G_T2_est1 is the main estimate:* Reported in text as main effect for Team vs Control

### E_G_T1_Bel — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Bel_est1 | main | Table 2, col (2) Below Median, row Treated | Regression with controls for unbalanced variables |  | 6.25 |  |  |  |  | 124 | 0.011 | 0.011 | regression_coefficient | points | 0.264 |  |  |  |  | session | p. 9 ✓ “Treated \| -0.131 \| 0.011 \| -0.245*** \| -0.225 \| -0.112 \| -0.004 \| -0.123 \|” | p. 8 ✓ “having access to ChatGPT has a positive but statistically insignificant effect on the performance of the bottom half (column 2), whose mean grade in the control group equaled to 6.25 points.” |

*Why E_G_T1_Bel_est1 is the main estimate:* Main text table for this subgroup

### E_G_T1_Abv — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Abv_est1 | main | Table 2, col (3) Above Median, row Treated | Regression with controls for unbalanced variables |  | 6.43 |  |  |  |  | 124 | -0.245*** | -0.245 | regression_coefficient | points | 0.092 |  |  | *** |  | session | p. 9 ✓ “Treated \| -0.131 \| 0.011 \| -0.245*** \| -0.225 \| -0.112 \| -0.004 \| -0.123 \|” | p. 8 ✗ “the performance of the top half significantly dropped by about 0.25 points (0.16 SDs, p < 0.01) relative to the control group (column 3), whose mean grade equaled to 6.43 points.” |
| E_G_T1_Abv_est2 | robustness | Table 2, col (4) Above Median, row Treated | Regression with controls including overlapping percentage |  | 6.43 |  |  |  |  | 124 | -0.225 | -0.225 | regression_coefficient | points | 0.379 |  |  |  |  | session | p. 9 ✓ “Treated \| -0.131 \| 0.011 \| -0.245*** \| -0.225 \| -0.112 \| -0.004 \| -0.123 \|” |  |

*Why E_G_T1_Abv_est1 is the main estimate:* Main text table for this subgroup

### E_G_T1_Int — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median vs Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Int_est1 | main | Table S8, col (2), row Treated×Above Median | Regression pooling the sample while adding interaction term |  | 6.34 |  |  |  |  | 248 | -0.181 | -0.181 | regression_coefficient | points | 0.201 |  |  |  |  | session | p. 80 ✓ “Treated×Above Median \|  \| -0.181 \| -0.189 \| -0.415 \|” |  |

*Why E_G_T1_Int_est1 is the main estimate:* Main interaction coefficient

### E_G_T1_A — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, at Theme A

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_A_main | main | Table S9, col (1) Treated and Control, row Treated | OLS with major and opinion controls |  | 5.832 |  |  |  |  | 124 | -0.175* | -0.175 | regression_coefficient | points | 0.058 |  |  | * |  | session level | p. 23 ✓ “-0.175*” |  |

*Why E_G_T1_A_main is the main estimate:* Main table column

### E_G_T1_Bel_A — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median, at Theme A

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Bel_A_main | main | Table S9, col (2) Below Median, row Treated | OLS with major and opinion controls |  | 5.482 |  |  |  |  | 62 | -0.109 | -0.109 | regression_coefficient | points | 0.365 |  |  |  |  | session level | p. 105 ✓ “-0.109” |  |

*Why E_G_T1_Bel_A_main is the main estimate:* Main table column

### E_G_T1_Abv_A — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median, at Theme A

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Abv_A_main | main | Table S9, col (3) Above Median, row Treated | OLS with major and opinion controls |  | 6.389 |  |  |  |  | 62 | -0.259 | -0.259 | regression_coefficient | points | 0.234 |  |  |  |  | session level | p. 105 ✓ “-0.259” |  |

*Why E_G_T1_Abv_A_main is the main estimate:* Main table column

### E_G_T1_B — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, at Theme B

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_B_main | main | Table S10, col (1) Treated and Control, row Treated | OLS with major and opinion controls |  | 8.152 |  |  |  |  | 124 | -0.114 | -0.114 | regression_coefficient | points | 0.153 |  |  |  |  | session level | p. 105 ✓ “-0.114” |  |

*Why E_G_T1_B_main is the main estimate:* Main table column

### E_G_T1_Bel_B — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median, at Theme B

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Bel_B_main | main | Table S10, col (2) Below Median, row Treated | OLS with major and opinion controls |  | 8.406 |  |  |  |  | 62 | 0.087 | 0.087 | regression_coefficient | points | 0.046 |  |  |  |  | session level | p. 105 ✓ “0.087” |  |

*Why E_G_T1_Bel_B_main is the main estimate:* Main table column

### E_G_T1_Abv_B — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median, at Theme B

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Abv_B_main | main | Table S10, col (3) Above Median, row Treated | OLS with major and opinion controls |  | 7.865 |  |  |  |  | 62 | -0.239 | -0.239 | regression_coefficient | points | 0.337 |  |  |  |  | session level | p. 19 ✓ “-0.239” |  |

*Why E_G_T1_Abv_B_main is the main estimate:* Main table column

### E_G_T1_Bel2 — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Below Median (First Task Grade)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Bel2_main | main | Table S5, col (2) Below Median, row Treated | OLS with major and opinion controls |  | 7.32 |  |  |  |  | 124 | 0.194 | 0.194 | regression_coefficient | points | 0.192 |  |  |  |  | session level | p. 22 ✓ “0.194” |  |

*Why E_G_T1_Bel2_main is the main estimate:* Main table column

### E_G_T1_Abv2 — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade, for Above Median (First Task Grade)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G_T1_Abv2_main | main | Table S5, col (3) Above Median, row Treated | OLS with major and opinion controls |  | 7.67 |  |  |  |  | 124 | -0.436** | -0.436 | regression_coefficient | points | 0.197 |  |  | ** |  | session level | p. 102 ✓ “-0.436**” |  |

*Why E_G_T1_Abv2_main is the main estimate:* Main table column

### E_G2_T1 — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G2_T1_main | main | Table S6, col (1) Treated and Control, row Treated | OLS with major and opinion controls |  | 7.756 |  |  |  |  | 248 | -0.032 | -0.032 | regression_coefficient | points | 0.136 |  |  |  |  | session level | p. 19 ✓ “-0.032” |  |

*Why E_G2_T1_main is the main estimate:* Main table column

### E_G2_T1_Bel — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators), for Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G2_T1_Bel_main | main | Table S6, col (2) Below Median, row Treated | OLS with major and opinion controls |  | 7.682 |  |  |  |  | 124 | 0.106 | 0.106 | regression_coefficient | points | 0.25 |  |  |  |  | session level | p. 103 ✓ “0.106” |  |

*Why E_G2_T1_Bel_main is the main estimate:* Main table column

### E_G2_T1_Abv — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade (two evaluators), for Above Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_G2_T1_Abv_main | main | Table S6, col (3) Above Median, row Treated | OLS with major and opinion controls |  | 7.806 |  |  |  |  | 124 | -0.088*** | -0.088 | regression_coefficient | points | 0.021 |  |  | *** |  | session level | p. 103 ✓ “-0.088***” |  |

*Why E_G2_T1_Abv_main is the main estimate:* Main table column

### E_Gd_T1 — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gd_T1_main | main | Table S7, col (1) Treated and Control, row Treated | OLS with major and opinion controls |  | 0.316 |  |  |  |  | 248 | -0.293** | -0.293 | regression_coefficient | points | 0.132 |  |  | ** |  | session level | p. 103 ✓ “-0.293**” |  |

*Why E_Gd_T1_main is the main estimate:* Main table column

### E_Gd_T1_Bel — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task, for Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gd_T1_Bel_main | main | Table S7, col (2) Below Median, row Treated | OLS with major and opinion controls |  | 0.469 |  |  |  |  | 124 | -0.041 | -0.041 | regression_coefficient | points | 0.336 |  |  |  |  | session level | p. 103 ✓ “-0.041” |  |

*Why E_Gd_T1_Bel_main is the main estimate:* Main table column

### E_Gd_T1_Abv — In Creative picture generation idea (Tasks 2 and 3), Treatment versus Control on Grade difference from the first task, for Above Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Gd_T1_Abv_main | main | Table S7, col (3) Above Median, row Treated | OLS with major and opinion controls |  | -0.001 |  |  |  |  | 124 | -0.448*** | -0.448 | regression_coefficient | points | 0.076 |  |  | *** |  | session level | p. 103 ✓ “-0.448***” |  |

*Why E_Gd_T1_Abv_main is the main estimate:* Main table column

### E_W_T1 — In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T1_est1 | main | Table 3, col (1) Full Sample, row Treated | Regression with controls for unbalanced variables |  | 1.8812 |  |  |  |  | 246 | −0.6058 ∗ | -0.6058 | regression_coefficient | Yuan | 0.3307 |  |  | * |  | session | p. 12 ✓ “Treated \| −0.6058 ∗ \| −0.5274 \| −0.7544 \|” | p. 9 ✓ “the WTP of those in the treatment group reduces by 0.22 SDs (p < 0.1)” |
| E_W_T1_est2 | supporting | text | Standardized regression coefficient |  | 1.8812 |  |  |  |  |  | -0.22 | -0.22 | standardized_difference | SDs |  |  |  | <0.1 |  |  | p. 9 ✓ “the WTP of those in the treatment group reduces by 0.22 SDs (p < 0.1)” |  |

*Why E_W_T1_est1 is the main estimate:* Main text table for WTP

### E_W_T2 — In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T2_main | main | Table 3, col (1) Full Sample, row Team | OLS with major and opinion controls |  | 1.8812 |  |  |  |  | 246 | −0.9243 ∗∗ | -0.9243 | regression_coefficient | Yuan | 0.4118 |  |  | ** |  | session level | p. 12 ✓ “−0.9243 ∗∗” |  |

*Why E_W_T2_main is the main estimate:* Main table column

### E_W_T1_Abv — In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Above Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T1_Abv_main | main | Table 3, col (2) Above Median, row Treated | OLS with major and opinion controls |  | 2.3781 |  |  |  |  | 123 | −0.5274 | -0.5274 | regression_coefficient | Yuan | 0.657 |  |  |  |  | session level | p. 12 ✓ “−0.5274” |  |

*Why E_W_T1_Abv_main is the main estimate:* Main table column

### E_W_T2_Abv — In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Above Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T2_Abv_main | main | Table 3, col (2) Above Median, row Team | OLS with major and opinion controls |  | 2.3781 |  |  |  |  | 123 | −1.3176 ∗∗ | -1.3176 | regression_coefficient | Yuan | 0.5584 |  |  | ** |  | session level | p. 12 ✓ “−1.3176 ∗∗” |  |

*Why E_W_T2_Abv_main is the main estimate:* Main table column

### E_W_T1_Bel — In Willingness-to-pay for access to ChatGPT, Treatment versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T1_Bel_main | main | Table 3, col (3) Below Median, row Treated | OLS with major and opinion controls |  | 1.5194 |  |  |  |  | 123 | −0.7544 | -0.7544 | regression_coefficient | Yuan | 0.6657 |  |  |  |  | session level | p. 12 ✓ “−0.7544” |  |

*Why E_W_T1_Bel_main is the main estimate:* Main table column

### E_W_T2_Bel — In Willingness-to-pay for access to ChatGPT, Team versus Control on Willingness-to-pay (WTP) for ChatGPT access, for Below Median

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_W_T2_Bel_main | main | Table 3, col (3) Below Median, row Team | OLS with major and opinion controls |  | 1.5194 |  |  |  |  | 123 | −0.6095 | -0.6095 | regression_coefficient | Yuan | 0.4197 |  |  |  |  | session level | p. 12 ✓ “−0.6095” |  |

*Why E_W_T2_Bel_main is the main estimate:* Main table column

### E_Sat_T1 — In Subjective experiences questionnaire, Treatment versus Control on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sat_T1_est1 | main | text | Difference of means |  | 6.73 |  |  |  |  |  | 0.39 | 0.39 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Self-reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs) and 0.48 points (0.22 SDs) in the treatment group and team group, respectively.” |  |
| E_Sat_T1_est2 | supporting | text | Standardized difference of means |  | 6.73 |  |  |  |  |  | 0.18 | 0.18 | standardized_difference | SDs |  |  |  |  |  |  | p. 13 ✓ “Self-reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs) and 0.48 points (0.22 SDs) in the treatment group and team group, respectively.” |  |

*Why E_Sat_T1_est1 is the main estimate:* Main effect reported in text

### E_Sat_T2 — In Subjective experiences questionnaire, Team versus Control on Satisfaction

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sat_T2_est1 | main | text | Difference of means |  | 6.73 |  |  |  |  |  | 0.48 | 0.48 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Self-reported levels of satisfaction (scale of 1 to 10) increased from 6.73 points in the control group by 0.39 points (0.18 SDs) and 0.48 points (0.22 SDs) in the treatment group and team group, respectively.” |  |

*Why E_Sat_T2_est1 is the main estimate:* Main effect reported in text

### E_SE_T1 — In Subjective experiences questionnaire, Treatment versus Control on Self-efficacy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SE_T1_main | main | text | Difference in means |  | 6.89 |  |  |  |  |  | 0.32 | 0.32 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Similarly, self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points (0.15 SDs) and 0.53 points (0.25 SDs) in the treatment group and team group, respectively.” |  |

*Why E_SE_T1_main is the main estimate:* Only estimate of this estimand

### E_SE_T2 — In Subjective experiences questionnaire, Team versus Control on Self-efficacy

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_SE_T2_main | main | text | Difference in means |  | 6.89 |  |  |  |  |  | 0.53 | 0.53 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Similarly, self-reported levels of self-efficacy (scale of 1 to 10) increased from 6.89 points in the control group by 0.32 points (0.15 SDs) and 0.53 points (0.25 SDs) in the treatment group and team group, respectively.” |  |

*Why E_SE_T2_main is the main estimate:* Only estimate of this estimand

### E_Mean_T1 — In Subjective experiences questionnaire, Treatment versus Control on Meaningfulness

*No estimate mapped.*

### E_Mean_T2 — In Subjective experiences questionnaire, Team versus Control on Meaningfulness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Mean_T2_main | main | text | Difference in means |  | 6.6 |  |  |  |  |  | 0.46 | 0.46 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “Teamwork increased the participants’ perceived levels regarding how meaningful the task is (scale of 1 to 10) by 0.46 points (0.22 SDs) compared to the control group, whose average level equals to 6.60 points.” |  |

*Why E_Mean_T2_main is the main estimate:* Only estimate of this estimand

### E_Op1_T1 — In Post-treatment opinions on AI, Treatment versus Control on Opinion: AI is creative

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Op1_T1_main | main | text | Difference in means |  | 6.03 |  |  |  |  |  | -0.64 | -0.64 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “interacting with ChatGPT in creative tasks made people less likely to believe that AI systems are creative (a decrease from 6.03 points out of the 1-10 scale in the control group by 0.64 points, 0.31 SDs)” |  |

*Why E_Op1_T1_main is the main estimate:* Only estimate of this estimand

### E_Op1_T2 — In Post-treatment opinions on AI, Team versus Control on Opinion: AI is creative

*No estimate mapped.*

### E_Op2_T1 — In Post-treatment opinions on AI, Treatment versus Control on Opinion: AI replaces human in creativity

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Op2_T1_main | main | text | Difference in means |  | 5.22 |  |  |  |  |  | -0.53 | -0.53 | mean_difference | points |  |  |  |  |  |  | p. 13 ✓ “less likely to believe that AI might replace human in creative sectors (a decrease from 5.22 points out of the 1-10 scale in the control group by 0.53 points, 0.28 SDs).” |  |

*Why E_Op2_T1_main is the main estimate:* Only estimate of this estimand

### E_Op2_T2 — In Post-treatment opinions on AI, Team versus Control on Opinion: AI replaces human in creativity

*No estimate mapped.*

### E_Op3_T1 — In Post-treatment opinions on AI, Treatment versus Control on Opinion: optimistic about AI in creativity enhancement

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Op3_T1_est1 | main | text | Means reported in text |  | 6.79 |  |  | 6.44 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “the average values for the control and treatment groups equals 6.79 points and 6.44 points out of the 1-10 scale, respectively” |  |

*Why E_Op3_T1_est1 is the main estimate:* Reported as null effect in text but means provided

### E_Op3_T2 — In Post-treatment opinions on AI, Team versus Control on Opinion: optimistic about AI in creativity enhancement

*No estimate mapped.*

### E_Op4_T1 — In Post-treatment opinions on AI, Treatment versus Control on Opinion: optimistic about AI in general

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Op4_T1_main | main | text | Difference in means |  | 7.24 |  |  | 7.38 |  |  |  |  |  |  |  |  |  |  |  |  | p. 13 ✓ “or the extent of optimism regarding that AI systems can have an overall positive influence on human society (the mean value for the control and treatment groups equals 7.24 points and 7.38 points out of the 1-10 scale, respectively).” |  |

*Why E_Op4_T1_main is the main estimate:* Only estimate of this estimand

### E_Op4_T2 — In Post-treatment opinions on AI, Team versus Control on Opinion: optimistic about AI in general

*No estimate mapped.*

### E_Sk1_T1 — In Post-treatment self-perceived skills, Treatment versus Control on Skill: creative

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sk1_T1_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.13 | 0.13 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “After interacting with ChatGPT in creative tasks, the self-rated creativity increased by 0.13 SDs” |  |

*Why E_Sk1_T1_main is the main estimate:* Only estimate of this estimand

### E_Sk1_T2 — In Post-treatment self-perceived skills, Team versus Control on Skill: creative

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sk1_T2_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.23 | 0.23 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |  |

*Why E_Sk1_T2_main is the main estimate:* Only estimate of this estimand

### E_Sk2_T1 — In Post-treatment self-perceived skills, Treatment versus Control on Skill: problem-solving

*No estimate mapped.*

### E_Sk2_T2 — In Post-treatment self-perceived skills, Team versus Control on Skill: problem-solving

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sk2_T2_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.15 | 0.15 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |  |

*Why E_Sk2_T2_main is the main estimate:* Only estimate of this estimand

### E_Sk3_T1 — In Post-treatment self-perceived skills, Treatment versus Control on Skill: collaboration

*No estimate mapped.*

### E_Sk3_T2 — In Post-treatment self-perceived skills, Team versus Control on Skill: collaboration

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sk3_T2_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.10 | 0.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “human-human collaboration boosted self-rated skills in creativity, problem-solving, and collaboration by 0.23 SDs, 0.15 SDs, and 0.10 SDs, respectively” |  |

*Why E_Sk3_T2_main is the main estimate:* Only estimate of this estimand

### E_Sk4_T1 — In Post-treatment self-perceived skills, Treatment versus Control on Skill: communication

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_Sk4_T1_main | main | text | Difference in means |  |  |  |  |  |  |  | -0.10 | -0.1 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “the self-rated communication skill decreased by 0.10 SDs” |  |

*Why E_Sk4_T1_main is the main estimate:* Only estimate of this estimand

### E_Sk4_T2 — In Post-treatment self-perceived skills, Team versus Control on Skill: communication

*No estimate mapped.*

### E_DAT_T1 — In Divergent Association Task (DAT), Treatment versus Control on Creativity: DAT score

*No estimate mapped.*

### E_DAT_T2 — In Divergent Association Task (DAT), Team versus Control on Creativity: DAT score

*No estimate mapped.*

### E_mDAT_T1 — In Divergent Association Task (DAT), Treatment versus Control on Creativity: modified-DAT score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_mDAT_T1_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.15 | 0.15 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |  |

*Why E_mDAT_T1_main is the main estimate:* Only estimate of this estimand

### E_mDAT_T2 — In Divergent Association Task (DAT), Team versus Control on Creativity: modified-DAT score

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_mDAT_T2_main | main | text | Difference in means |  |  |  |  |  |  |  | 0.19 | 0.19 | standardized_difference | SDs |  |  |  |  |  |  | p. 14 ✓ “experiencing ChatGPT access and teamwork led to an increase of 0.15 SDs and 0.19 SDs in the modified-DAT score” |  |

*Why E_mDAT_T2_main is the main estimate:* Only estimate of this estimand

### E_T_T2 — In Time spent on creative task, Treatment versus First Task on Time spent on the task, at Task 2

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_T2_est1 | main | text | Change over time in means |  | 10.33 |  |  | 11.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “The time spent on the task rose from an average of 10.33 minutes in the first task to 11.23 minutes in the second task when ChatGPT became available (p < 0.05).” |  |

*Why E_T_T2_est1 is the main estimate:* Means reported for tasks

### E_T_T3 — In Time spent on creative task, Treatment versus First Task on Time spent on the task, at Task 3

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E_T_T3_main | main | text | Difference in means |  | 10.33 |  |  | 9.79 |  |  |  |  |  |  |  |  |  | < 0.001 |  |  | p. 7 ✓ “Then, time spent fell back to 9.79 minutes in the third task” |  |

*Why E_T_T3_main is the main estimate:* Only estimate of this estimand

### E_AI1 — In Creative picture generation idea (Tasks 2 and 3), OpenAI Version 3.5 versus Control on Grade

*No estimate mapped.*

### E_AI2 — In Creative picture generation idea (Tasks 2 and 3), OpenAIx2 Version 3.5 versus Control on Grade

*No estimate mapped.*

### E_AI3 — In Creative picture generation idea (Tasks 2 and 3), Poe.com Version 3.5 versus Control on Grade

*No estimate mapped.*

### E_AI4 — In Creative picture generation idea (Tasks 2 and 3), Poe.com Version 4.0 versus Control on Grade

*No estimate mapped.*

### Estimands without a number

- E_Mean_T1: Text reports the effect is not statistically significant but provides no explicit numbers.
- E_Op1_T2: Text states the team experience showed no significant effects on these opinions but prints no numbers.
- E_Op2_T2: Text states the team experience showed no significant effects on these opinions but prints no numbers.
- E_Op3_T2: Text does not report a number for team effect on optimism.
- E_Op4_T2: Text does not report a number for team effect on optimism.
- E_Sk2_T1: Text states there were no significant changes in problem-solving and collaboration skills but prints no numbers.
- E_Sk3_T1: Text states there were no significant changes in problem-solving and collaboration skills but prints no numbers.
- E_Sk4_T2: Text states having no significant impact on communication skill but prints no number.
- E_DAT_T1: Text states the effect on DAT score is statistically insignificant but prints no numbers.
- E_DAT_T2: Text states the effect on DAT score is statistically insignificant but prints no numbers.
- E_AI1: Table S3 provides means for ChatGPT and separated means for human subgroups, but no direct estimate of the comparison.
- E_AI2: Table S3 provides means for ChatGPT and separated means for human subgroups, but no direct estimate of the comparison.
- E_AI3: Table S3 provides means for ChatGPT and separated means for human subgroups, but no direct estimate of the comparison.
- E_AI4: Table S3 provides means for ChatGPT and separated means for human subgroups, but no direct estimate of the comparison.

### Effect estimates in the exhibits that belong to no estimand

- Table 2, Row Overlapping Percentage, Column (4) Above Median: Effect of overlapping percentage on Grade
- Table 2, Row Prompt Count, Column (5) Above Median: Effect of prompt count on Grade
- Table 2, Row Character Count in Prompts, Column (6) Above Median: Effect of character count in prompts on Grade
- Table S8, Row Character Count in Prompts, Column (3): Effect of character count in prompts on Grade
- Table S11, Row Character Count in Responses, Column (2): Effect of character count in ChatGPT responses on Grade

*Pass c was asked in 2 request(s) of 57, 33 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 12 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 5 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 6 |
| sample_size | 246 (p. 4 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "yes" (p. 4 ✓) |
| focus_topic | "other" [proposed: creative performance] (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | "The study randomized 246 participants into control, treated (ChatGPT), and team groups. Data were analyzed at both individual and task levels." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Creative picture generation idea (Tasks 2 and 3)" |
| task_label | "thinking_creatively" (p. 4 ✓) |
| soc_major_group | "27" (p. 4 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Main creative task comparing unassisted individuals, AI-assisted individuals, and two-person teams." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Control arm performing the task solo without AI." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Treatment arm with AI access." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 55 ✓) |
| ai_use_required | "optional" (p. 55 ✓) |
| is_agentic | false (p. 55 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Team arm without AI." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "OpenAI Version 3.5" |
| is_baseline | false |
| control_type | null (p. 73 ✓) |
| sample_population | "pure ChatGPT outputs" (p. 73 ✓) |
| sample_population_type | "ai_alone" (p. 73 ✓) |
| sample_expertise | "not_applicable" (p. 73 ✓) |
| sample_representativeness | "non_representative_sample" (p. 73 ✓) |
| countries | ["online, unspecified"] (p. 73 ✓) |
| n_arm | null (p. 73 ✓) |
| arm_description | "Generated ideas using ChatGPT 3.5 on the OpenAI website." (p. 73 ✓) |
| arm_notes | "AI-only baseline." |
| ai_model | "ChatGPT 3.5" (p. 73 ✓) |
| ai_role | "ai_only" (p. 73 ✓) |
| ai_use_required | "not_stated" (p. 73 ✓) |
| is_agentic | false (p. 73 ✓) |
| ai_measure | "experimental_access" (p. 73 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "OpenAIx2 Version 3.5" |
| is_baseline | false |
| control_type | null (p. 74 ✓) |
| sample_population | "pure ChatGPT outputs" (p. 74 ✓) |
| sample_population_type | "ai_alone" (p. 74 ✓) |
| sample_expertise | "not_applicable" (p. 74 ✓) |
| sample_representativeness | "non_representative_sample" (p. 74 ✓) |
| countries | ["online, unspecified"] (p. 74 ✓) |
| n_arm | null (p. 74 ✓) |
| arm_description | "Generated ideas by having ChatGPT 3.5 converse with itself in a brainstorming process." (p. 74 ✓) |
| arm_notes | "AI-only self-collaboration condition." |
| ai_model | "ChatGPT 3.5" (p. 74 ✓) |
| ai_role | "ai_only" (p. 74 ✓) |
| ai_use_required | "not_stated" (p. 74 ✓) |
| is_agentic | false (p. 74 ✓) |
| ai_measure | "experimental_access" (p. 74 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Poe.com Version 3.5" |
| is_baseline | false |
| control_type | null (p. 74 ✓) |
| sample_population | "pure ChatGPT outputs" (p. 74 ✓) |
| sample_population_type | "ai_alone" (p. 74 ✓) |
| sample_expertise | "not_applicable" (p. 74 ✓) |
| sample_representativeness | "non_representative_sample" (p. 74 ✓) |
| countries | ["online, unspecified"] (p. 74 ✓) |
| n_arm | null (p. 74 ✓) |
| arm_description | "Asked ChatGPT 3.5 on Poe.com to generate ideas and extend them." (p. 74 ✓) |
| arm_notes | "AI-only condition using Poe.com." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 74 ✓) |
| ai_role | "ai_only" (p. 74 ✓) |
| ai_use_required | "not_stated" (p. 74 ✓) |
| is_agentic | false (p. 74 ✓) |
| ai_measure | "experimental_access" (p. 74 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "Poe.com Version 4.0" |
| is_baseline | false |
| control_type | null (p. 74 ✓) |
| sample_population | "pure ChatGPT outputs" (p. 74 ✓) |
| sample_population_type | "ai_alone" (p. 74 ✓) |
| sample_expertise | "not_applicable" (p. 74 ✓) |
| sample_representativeness | "non_representative_sample" (p. 74 ✓) |
| countries | ["online, unspecified"] (p. 74 ✓) |
| n_arm | null (p. 74 ✓) |
| arm_description | "Used ChatGPT 4 on Poe.com via subscription." (p. 74 ✓) |
| arm_notes | "AI-only using GPT-4." |
| ai_model | "ChatGPT 4 on Poe.com" (p. 74 ✓) |
| ai_role | "ai_only" (p. 74 ✓) |
| ai_use_required | "not_stated" (p. 74 ✓) |
| is_agentic | false (p. 74 ✓) |
| ai_measure | "experimental_access" (p. 74 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Willingness-to-pay for access to ChatGPT" |
| task_label | null (p. 5 ✓) |
| soc_major_group | null (p. 5 ✓) |
| task_structure | null (p. 5 ✓) |
| task_embodiment | null (p. 5 ✓) |
| task_notes | "A willingness-to-pay elicitation." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Prior control experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Prior treatment experience." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Prior team experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Subjective experiences questionnaire" |
| task_label | null (p. 13 ✓) |
| soc_major_group | null (p. 13 ✓) |
| task_structure | null (p. 13 ✓) |
| task_embodiment | null (p. 13 ✓) |
| task_notes | "Survey eliciting job satisfaction variables." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Prior control experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Prior treatment experience." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Prior team experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Post-treatment opinions on AI" |
| task_label | null (p. 13 ✓) |
| soc_major_group | null (p. 13 ✓) |
| task_structure | null (p. 13 ✓) |
| task_embodiment | null (p. 13 ✓) |
| task_notes | "Survey on opinions on AI." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Prior control experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Prior treatment experience." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Prior team experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Post-treatment self-perceived skills" |
| task_label | null (p. 13 ✗) |
| soc_major_group | null (p. 13 ✗) |
| task_structure | null (p. 13 ✗) |
| task_embodiment | null (p. 13 ✗) |
| task_notes | "Survey on self-rated skills." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Prior control experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Prior treatment experience." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Prior team experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Divergent Association Task (DAT)" |
| task_label | null (p. 27 ✓) |
| soc_major_group | null (p. 27 ✓) |
| task_structure | null (p. 27 ✓) |
| task_embodiment | null (p. 27 ✓) |
| task_notes | "A test measuring semantic distance between generated words." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 4 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 63 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually without AI." (p. 5 ✓) |
| arm_notes | "Prior control experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Prior treatment experience." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 122 (p. 7 ✓) |
| arm_description | "Randomly matched into anonymous pairs to work as teams." (p. 5 ✓) |
| arm_notes | "Prior team experience." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Time spent on creative task" |
| task_label | "thinking_creatively" (p. 7 ✓) |
| soc_major_group | "27" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Time spent on the main creative task." |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the second and third tasks individually while having access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Treatment arm." |
| ai_model | "ChatGPT 3.5 on Poe.com" (p. 10 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 31 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "First Task" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 5 ✓) |
| sample_population | "students from one Chinese university" (p. 5 ✓) |
| sample_population_type | "students" (p. 4 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["China"] (p. 4 ✓) |
| n_arm | 61 (p. 7 ✓) |
| arm_description | "Completed the first task individually, without access to ChatGPT." (p. 5 ✓) |
| arm_notes | "Pre-treatment period for the treatment group." |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

7 task(s), 24 arm(s), 86 result row(s) (35 reference-arm rows, 78 marked main). Quotes found: 459/467.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Grade | full sample |  | reference | ✓ |  | 6.34 |  |  |  |  | Table 2, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample |  | main | ✓ |  |  |  | -0.131 | 0.176 |  | Table 2, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample |  | robustness |  |  |  |  | -0.023 | 0.092 |  | Table S4, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample |  | robustness |  |  |  |  | -0.131 | 0.176 |  | Table S5, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample |  | supporting |  |  |  |  | -0.131 | 0.176 |  | Table S8, col (1), row Treated |
| T1 | T1 | C | Grade | full sample |  | supporting |  |  | 6.31 |  |  |  |  | Figure 1, panel b |
| T1 | T2 | C | Grade | full sample |  | main | ✓ |  |  |  | 0.31 |  | <0.05 | text |
| T1 | T2 | C | Grade | full sample |  | supporting |  |  |  |  | 0.22 |  | <0.05 | text |
| T1 | C |  | Grade | Below Median |  | reference | ✓ |  | 6.25 |  |  |  |  | Table 2, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade | Below Median |  | main | ✓ |  |  |  | 0.011 | 0.264 |  | Table 2, col (2) Below Median, row Treated |
| T1 | C |  | Grade | Above Median |  | reference | ✓ |  | 6.43 |  |  |  |  | Table 2, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade | Above Median |  | main | ✓ |  |  |  | -0.245*** | 0.092 | *** | Table 2, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade | Above Median |  | robustness |  |  |  |  | -0.225 | 0.379 |  | Table 2, col (4) Above Median, row Treated |
| T1 | C |  | Grade | Above Median vs Below Median |  | reference | ✓ |  | 6.34 |  |  |  |  | Table S8, col (2), row Treated×Above Median |
| T1 | T1 | C | Grade | Above Median vs Below Median |  | main | ✓ |  |  |  | -0.181 | 0.201 |  | Table S8, col (2), row Treated×Above Median |
| T1 | C |  | Grade | full sample | Theme A | reference | ✓ |  | 5.832 |  |  |  |  | Table S9, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample | Theme A | main | ✓ |  |  |  | -0.175* | 0.058 | * | Table S9, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade | Below Median | Theme A | reference | ✓ |  | 5.482 |  |  |  |  | Table S9, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade | Below Median | Theme A | main | ✓ |  |  |  | -0.109 | 0.365 |  | Table S9, col (2) Below Median, row Treated |
| T1 | C |  | Grade | Above Median | Theme A | reference | ✓ |  | 6.389 |  |  |  |  | Table S9, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade | Above Median | Theme A | main | ✓ |  |  |  | -0.259 | 0.234 |  | Table S9, col (3) Above Median, row Treated |
| T1 | C |  | Grade | full sample | Theme B | reference | ✓ |  | 8.152 |  |  |  |  | Table S10, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade | full sample | Theme B | main | ✓ |  |  |  | -0.114 | 0.153 |  | Table S10, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade | Below Median | Theme B | reference | ✓ |  | 8.406 |  |  |  |  | Table S10, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade | Below Median | Theme B | main | ✓ |  |  |  | 0.087 | 0.046 |  | Table S10, col (2) Below Median, row Treated |
| T1 | C |  | Grade | Above Median | Theme B | reference | ✓ |  | 7.865 |  |  |  |  | Table S10, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade | Above Median | Theme B | main | ✓ |  |  |  | -0.239 | 0.337 |  | Table S10, col (3) Above Median, row Treated |
| T1 | C |  | Grade | Below Median (First Task Grade) |  | reference | ✓ |  | 7.32 |  |  |  |  | Table S5, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade | Below Median (First Task Grade) |  | main | ✓ |  |  |  | 0.194 | 0.192 |  | Table S5, col (2) Below Median, row Treated |
| T1 | C |  | Grade | Above Median (First Task Grade) |  | reference | ✓ |  | 7.67 |  |  |  |  | Table S5, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade | Above Median (First Task Grade) |  | main | ✓ |  |  |  | -0.436** | 0.197 | ** | Table S5, col (3) Above Median, row Treated |
| T1 | C |  | Grade (two evaluators) | full sample |  | reference | ✓ |  | 7.756 |  |  |  |  | Table S6, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade (two evaluators) | full sample |  | main | ✓ |  |  |  | -0.032 | 0.136 |  | Table S6, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade (two evaluators) | Below Median |  | reference | ✓ |  | 7.682 |  |  |  |  | Table S6, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade (two evaluators) | Below Median |  | main | ✓ |  |  |  | 0.106 | 0.25 |  | Table S6, col (2) Below Median, row Treated |
| T1 | C |  | Grade (two evaluators) | Above Median |  | reference | ✓ |  | 7.806 |  |  |  |  | Table S6, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade (two evaluators) | Above Median |  | main | ✓ |  |  |  | -0.088*** | 0.021 | *** | Table S6, col (3) Above Median, row Treated |
| T1 | C |  | Grade difference from the first task | full sample |  | reference | ✓ |  | 0.316 |  |  |  |  | Table S7, col (1) Treated and Control, row Treated |
| T1 | T1 | C | Grade difference from the first task | full sample |  | main | ✓ |  |  |  | -0.293** | 0.132 | ** | Table S7, col (1) Treated and Control, row Treated |
| T1 | C |  | Grade difference from the first task | Below Median |  | reference | ✓ |  | 0.469 |  |  |  |  | Table S7, col (2) Below Median, row Treated |
| T1 | T1 | C | Grade difference from the first task | Below Median |  | main | ✓ |  |  |  | -0.041 | 0.336 |  | Table S7, col (2) Below Median, row Treated |
| T1 | C |  | Grade difference from the first task | Above Median |  | reference | ✓ |  | -0.001 |  |  |  |  | Table S7, col (3) Above Median, row Treated |
| T1 | T1 | C | Grade difference from the first task | Above Median |  | main | ✓ |  |  |  | -0.448*** | 0.076 | *** | Table S7, col (3) Above Median, row Treated |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | full sample |  | reference | ✓ |  | 1.8812 |  |  |  |  | Table 3, col (1) Full Sample, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | full sample |  | main | ✓ |  |  |  | −0.6058 ∗ | 0.3307 | * | Table 3, col (1) Full Sample, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | full sample |  | supporting |  |  |  |  | -0.22 |  | <0.1 | text |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | full sample |  | main | ✓ |  |  |  | −0.9243 ∗∗ | 0.4118 | ** | Table 3, col (1) Full Sample, row Team |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | Above Median |  | reference | ✓ |  | 2.3781 |  |  |  |  | Table 3, col (2) Above Median, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | Above Median |  | main | ✓ |  |  |  | −0.5274 | 0.657 |  | Table 3, col (2) Above Median, row Treated |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | Above Median |  | main | ✓ |  |  |  | −1.3176 ∗∗ | 0.5584 | ** | Table 3, col (2) Above Median, row Team |
| T2 | C |  | Willingness-to-pay (WTP) for ChatGPT access | Below Median |  | reference | ✓ |  | 1.5194 |  |  |  |  | Table 3, col (3) Below Median, row Treated |
| T2 | T1 | C | Willingness-to-pay (WTP) for ChatGPT access | Below Median |  | main | ✓ |  |  |  | −0.7544 | 0.6657 |  | Table 3, col (3) Below Median, row Treated |
| T2 | T2 | C | Willingness-to-pay (WTP) for ChatGPT access | Below Median |  | main | ✓ |  |  |  | −0.6095 | 0.4197 |  | Table 3, col (3) Below Median, row Team |
| T3 | C |  | Satisfaction | full sample |  | reference | ✓ |  | 6.73 |  |  |  |  | text |
| T3 | T1 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | 0.39 |  |  | text |
| T3 | T1 | C | Satisfaction | full sample |  | supporting |  |  |  |  | 0.18 |  |  | text |
| T3 | T2 | C | Satisfaction | full sample |  | main | ✓ |  |  |  | 0.48 |  |  | text |
| T3 | C |  | Self-efficacy | full sample |  | reference | ✓ |  | 6.89 |  |  |  |  | text |
| T3 | T1 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | 0.32 |  |  | text |
| T3 | T2 | C | Self-efficacy | full sample |  | main | ✓ |  |  |  | 0.53 |  |  | text |
| T3 | C |  | Meaningfulness | full sample |  | reference | ✓ |  | 6.6 |  |  |  |  | text |
| T3 | T2 | C | Meaningfulness | full sample |  | main | ✓ |  |  |  | 0.46 |  |  | text |
| T4 | C |  | Opinion: optimistic about AI in creativity enhancement | full sample |  | reference | ✓ |  | 6.79 |  |  |  |  | text |
| T4 | T1 | C | Opinion: optimistic about AI in creativity enhancement | full sample |  | main | ✓ |  | 6.44 |  |  |  |  | text |
| T4 | C |  | Opinion: AI is creative | full sample |  | reference | ✓ |  | 6.03 |  |  |  |  | text |
| T4 | T1 | C | Opinion: AI is creative | full sample |  | main | ✓ |  |  |  | -0.64 |  |  | text |
| T4 | C |  | Opinion: AI replaces human in creativity | full sample |  | reference | ✓ |  | 5.22 |  |  |  |  | text |
| T4 | T1 | C | Opinion: AI replaces human in creativity | full sample |  | main | ✓ |  |  |  | -0.53 |  |  | text |
| T4 | C |  | Opinion: optimistic about AI in general | full sample |  | reference | ✓ |  | 7.24 |  |  |  |  | text |
| T4 | T1 | C | Opinion: optimistic about AI in general | full sample |  | main | ✓ |  | 7.38 |  |  |  |  | text |
| T5 | C |  | Skill: creative | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C | Skill: creative | full sample |  | main | ✓ |  |  |  | 0.13 |  |  | text |
| T5 | T2 | C | Skill: creative | full sample |  | main | ✓ |  |  |  | 0.23 |  |  | text |
| T5 | C |  | Skill: problem-solving | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T2 | C | Skill: problem-solving | full sample |  | main | ✓ |  |  |  | 0.15 |  |  | text |
| T5 | C |  | Skill: collaboration | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T2 | C | Skill: collaboration | full sample |  | main | ✓ |  |  |  | 0.10 |  |  | text |
| T5 | C |  | Skill: communication | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C | Skill: communication | full sample |  | main | ✓ |  |  |  | -0.10 |  |  | text |
| T6 | C |  | Creativity: modified-DAT score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T6 | T1 | C | Creativity: modified-DAT score | full sample |  | main | ✓ |  |  |  | 0.15 |  |  | text |
| T6 | T2 | C | Creativity: modified-DAT score | full sample |  | main | ✓ |  |  |  | 0.19 |  |  | text |
| T7 | C2 |  | Time spent on the task | full sample | Task 2 | reference | ✓ |  | 10.33 |  |  |  |  | text |
| T7 | T1 | C2 | Time spent on the task | full sample | Task 2 | main | ✓ |  | 11.23 |  |  |  |  | text |
| T7 | C2 |  | Time spent on the task | full sample | Task 3 | reference | ✓ |  | 10.33 |  |  |  |  | text |
| T7 | T1 | C2 | Time spent on the task | full sample | Task 3 | main | ✓ |  | 9.79 |  |  |  | < 0.001 | text |

### Checks: 33 failing, 176 warnings

- **fail** `tasks[4].task_label` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].soc_major_group` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].task_structure` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].task_embodiment` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].knowledge_education` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].interdependence` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[4].resources_context` quote_not_found: quote not found in the PDF text (p. 13): "collaboration experiences in creative tasks, either human-AI or human-human, not only shifted how participants viewed AI"
- **fail** `tasks[0].results[2].effect:se` number_not_in_quote: se = 0.092 does not appear in its quote
- **fail** `tasks[0].results[3].effect:se` number_not_in_quote: se = 0.176 does not appear in its quote
- **fail** `tasks[0].results[4].effect:se` number_not_in_quote: se = 0.176 does not appear in its quote
- **fail** `tasks[0].results[14].effect:se` number_not_in_quote: se = 0.201 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 5.832 does not appear in its quote
- **fail** `tasks[0].results[16].effect:se` number_not_in_quote: se = 0.058 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 5.482 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 6.389 does not appear in its quote
- **fail** `tasks[0].results[21].stats:mean` number_not_in_quote: mean = 8.152 does not appear in its quote
- **fail** `tasks[0].results[23].stats:mean` number_not_in_quote: mean = 8.406 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 7.865 does not appear in its quote
- **fail** `tasks[0].results[26].effect:se` number_not_in_quote: se = 0.337 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 7.32 does not appear in its quote
- **fail** `tasks[0].results[28].effect:se` number_not_in_quote: se = 0.192 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 7.67 does not appear in its quote
- **fail** `tasks[0].results[31].stats:mean` number_not_in_quote: mean = 7.756 does not appear in its quote
- **fail** `tasks[0].results[32].effect:se` number_not_in_quote: se = 0.136 does not appear in its quote
- **fail** `tasks[0].results[33].stats:mean` number_not_in_quote: mean = 7.682 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 7.806 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 0.316 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 0.469 does not appear in its quote
- **fail** `tasks[0].results[41].stats:mean` number_not_in_quote: mean = -0.001 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 1.8812 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 2.3781 does not appear in its quote
- **fail** `tasks[1].results[7].stats:mean` number_not_in_quote: mean = 1.5194 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 248 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.176 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[4].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.264 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.092 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.379 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[16].effect:n_obs` n_not_in_quote: n_obs = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.365 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 0.234 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 62 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` n_not_in_quote: n_obs = 62 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].effect:n_obs` n_not_in_quote: n_obs = 124 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.197 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` n_not_in_quote: n_obs = 248 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.25 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:n_obs` number_on_page_not_in_quote: n_obs = 248 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].effect:se` number_on_page_not_in_quote: se = 0.132 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:se` number_on_page_not_in_quote: se = 0.336 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 124 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.076 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].effect:se` number_on_page_not_in_quote: se = 0.3307 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 246 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].effect:se` number_on_page_not_in_quote: se = 0.4118 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].effect:se` number_on_page_not_in_quote: se = 0.657 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].effect:se` number_on_page_not_in_quote: se = 0.5584 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].effect:se` number_on_page_not_in_quote: se = 0.6657 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 123 is on the cited page but not in the quote
- **warn** `tasks[1].results[9].effect:se` number_on_page_not_in_quote: se = 0.4197 is on the cited page but not in the quote
- **warn** `estimates[E_G_T1_est1]` number_not_in_source_row: mean_ref = 6.34 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_est2]` number_not_in_source_row: mean_ref = 6.34 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_est3]` number_not_in_source_row: mean_ref = 6.34 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_est4]` number_not_in_source_row: mean_ref = 6.34 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Bel_est1]` number_not_in_source_row: mean_ref = 6.25 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Abv_est1]` number_not_in_source_row: mean_ref = 6.43 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Abv_est2]` number_not_in_source_row: mean_ref = 6.43 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Int_est1]` number_not_in_source_row: mean_ref = 6.34 is not in the cited row “Treated×Above Median” nor its SE row
- **warn** `estimates[E_W_T1_est1]` number_not_in_source_row: mean_ref = 1.8812 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_A_main]` number_not_in_source_row: mean_ref = 5.832 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Bel_A_main]` number_not_in_source_row: mean_ref = 5.482 is not in the cited row “Treated” nor its SE row
- **warn** `estimates[E_G_T1_Abv_A_main]` number_not_in_source_row: mean_ref = 6.389 is not in the cited row “Treated” nor its SE row
- …
