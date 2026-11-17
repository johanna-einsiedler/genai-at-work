# Split extraction, a trial — Metacognition and Confidence Dynamics in Advice Taking from Generative AI (efdb63fcc740)

Four passes run 2026-11-17 10:08 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 178,389 input and 75,419 output tokens, about $1.26. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Event Planning Task (Study 1) | Participants formulate plans for four different events and have the choice to request or decline advice from a Generative AI system. | 200 participants recruited through Prolific | p. 5 ✓ “We designed an event planning task where participants formulated plans for different events and were offered advice from a GenAI system.” |
| T2 | Event Planning Task (Study 2) | Participants formulate plans for four events and are randomly assigned to either receive or not receive GenAI advice on the middle two events. | 300 participants recruited through Prolific | p. 23 ✓ “we designed a new experiment where participants were randomly assigned to complete the task in isolation or receive advice from a GenAI.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | none | All Participants (Study 1, Baseline) | Baseline for single-arm descriptive and correlational estimates | All 200 participants in Study 1 | 200 | p. 6 ✓ “A total of 200 participants were recruited through Prolific” | p. 6 ✓ “A total of 200 participants were recruited through Prolific (www.prolific .com) (Palan and Schitter, 2018) in exchange for monetary compensation, in February and March 2024.” |
| T1 | T1 |  |  | All Participants (Study 1) | Opportunity to obtain information from a Generative AI system | All 200 participants in Study 1 | 200 | p. 6 ✓ “A total of 200 participants were recruited through Prolific” | p. 7 ✓ “Each participant was asked to formulate plans for four events; two concerned work-related occasions, namely a team-building retreat and an office recruitment event” |
| C2 | T1 | yes | no_ai_concurrent | Declined Advice (Study 1) | Formulated plans without requesting GenAI advice | Participants who chose not to request advice |  |  | p. 17 ✓ “words, those who declined advice had a larger increase in self-confidence after the task, compared to those who requested advice” |
| T2 | T1 |  |  | Requested Advice (Study 1) | Requested and received advice from a GenAI system | Participants who chose to request advice |  |  | p. 16 ✓ “On trials where advice was requested, participants submitted plans that were highly similar to the GenAI output” |
| C3 | T2 | yes | no_ai_concurrent | No Advice (Study 2) | Completed the task without receiving GenAI advice | Participants randomly assigned to the no advice condition | 154 | p. 24 ✓ “participants were randomly assigned to the advice condition (N=146) and the no advice condition (N=154).” | p. 24 ✓ “participants were randomly assigned to the advice condition (N=146) and the no advice condition (N=154).” |
| T3 | T2 |  |  | Advice (Study 2) | Received advice from a GenAI system | Participants randomly assigned to the advice condition | 146 | p. 24 ✓ “participants were randomly assigned to the advice condition (N=146) and the no advice condition (N=154).” | p. 24 ✓ “For participants in the advice condition, advice was provided for the middle events (2 and 3) while on events 1 and 4 there was no advice” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Advice Requests | % | neutral | behaviour |  | adoption_usage | worker | Recorded by the experimental software based on participant clicks | p. 12 ✓ “advice requests, namely whether participants choose to request advice from the GenAI system” |
| O2 | Advice Reliance | 0 to 1 scale | neutral | behaviour |  | adoption_usage | worker | Cosine similarity score calculated between the text of the GenAI output and the participant's submitted plan | p. 12 ✓ “advice reliance, namely the extent to which they incorporate the output into their responses, operationalised as the cosine similarity between the GenAI output and the participants’ plan.” |
| O3 | Retrospective Confidence in Self | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a scale from 1 (Not confident at all) to 7 (Very confident) | p. 9 ✓ “After submitting their plans, participants answered three questions probing their retrospective confidence. These mirrored the prospective confidence questions, and included confidence in themselves” |
| O4 | Retrospective Confidence in GenAI | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a scale from 1 (Not confident at all) to 7 (Very confident) | p. 9 ✓ “After submitting their plans, participants answered three questions probing their retrospective confidence. These mirrored the prospective confidence questions, and included confidence in themselves, confidence in the GenAI” |
| O5 | Response Verification | % | up | performance | pass_rate | productivity_quality | output | Scored via ChatGPT (model gpt-4) using chain-of-thought prompting | p. 18 ✓ “response verification, namely whether participants included in their plan a critical step that was removed from the advice of the GenAI, unbeknownst to them” |
| O6 | Response Completeness | count | up | performance | completion_share | productivity_time (from the kind; the model said productivity_quality) | output | Cumulative completeness score computed by ChatGPT based on steps represented in participants' plans | p. 13 ✓ “response completeness, namely how many steps from an ‘ideal’ response were mentioned.” |
| O7 | Prospective Confidence in Self | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a scale from 1 (Not confident at all) to 7 (Very confident) | p. 8 ✓ “three questions probing participants’ prospective confidence, including confidence in themselves, confidence in the GenAI, and confidence in GenAI usability” |
| O8 | Prospective Confidence in GenAI | 1 to 7 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a scale from 1 (Not confident at all) to 7 (Very confident) | p. 8 ✓ “three questions probing participants’ prospective confidence, including confidence in themselves, confidence in the GenAI, and confidence in GenAI usability” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | by prospective confidence in self |  | other |  | Figure 2 | In Event Planning Task (Study 1), All Participants (Study 1) versus All Participants (Study 1, Baseline) on Advice Requests, for by prospective confidence in self | p. 12 ✓ “a binomial regression predicting advice requests (Yes/No) from prospective confidence in self, prospective confidence in the GenAI, and their interaction” |
| E2 | T1 | T1 vs C | O1 | by prospective confidence in GenAI |  | other |  | Figure 2 | In Event Planning Task (Study 1), All Participants (Study 1) versus All Participants (Study 1, Baseline) on Advice Requests, for by prospective confidence in GenAI | p. 12 ✓ “a binomial regression predicting advice requests (Yes/No) from prospective confidence in self, prospective confidence in the GenAI, and their interaction” |
| E3 | T1 | T2 vs C | O2 | by prospective confidence in self |  | other |  | Figure 2 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus All Participants (Study 1, Baseline) on Advice Reliance, for by prospective confidence in self | p. 12 ✓ “a linear regression predicting advice reliance (from 0 to 1, on trials in which advice was requested) from prospective confidence in self” |
| E4 | T1 | T2 vs C | O2 | by prospective confidence in GenAI |  | other |  | Figure 2 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus All Participants (Study 1, Baseline) on Advice Reliance, for by prospective confidence in GenAI | p. 12 ✓ “a linear regression predicting advice reliance (from 0 to 1, on trials in which advice was requested) from prospective confidence in self, prospective confidence in the GenAI” |
| E5 | T1 | T2 vs C2 | O3 | full sample |  | association |  |  | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in Self | p. 12 ✓ “a linear regression predicting retrospective confidence in self from prospective confidence in self, advice request (Yes/No), and their interaction” |
| E6 | T1 | T2 vs C2 | O3 | interaction with prospective confidence in self |  | interaction |  | Figure 3, Figure 6 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in Self, for interaction with prospective confidence in self | p. 12 ✓ “a linear regression predicting retrospective confidence in self from prospective confidence in self, advice request (Yes/No), and their interaction” |
| E7 | T1 | T2 vs C2 | O4 | full sample |  | association |  |  | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in GenAI | p. 12 ✓ “a linear regression predicting retrospective confidence in GenAI from prospective confidence in GenAI, advice request (Yes/No), and their interaction” |
| E8 | T1 | T2 vs C2 | O4 | interaction with prospective confidence in GenAI |  | interaction |  | Figure 3, Figure 6 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in GenAI, for interaction with prospective confidence in GenAI | p. 12 ✓ “a linear regression predicting retrospective confidence in GenAI from prospective confidence in GenAI, advice request (Yes/No), and their interaction” |
| E9 | T1 | T2 vs C2 | O5 | full sample |  | association |  | Figure 4 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Response Verification | p. 13 ✓ “a binomial regression predicting the likelihood of including the omitted piece of information from prospective confidence in self, advice request (Yes/No), and their interaction” |
| E10 | T1 | T2 vs C2 | O6 | interaction with prospective confidence in self |  | interaction |  | Figure 4 | In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Response Completeness, for interaction with prospective confidence in self | p. 13 ✓ “a regression predicting the number of steps mentioned in the response from prospective confidence in self, advice request (Yes/No), and their interaction” |
| E11 | T2 | T3 vs C3 | O3 | full sample |  | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in Self | p. 25 ✓ “a linear regression predicting retrospective confidence in self from prospective confidence in self, advice exposure, and their interaction” |
| E12 | T2 | T3 vs C3 | O3 | interaction with prospective confidence in self |  | interaction |  | Figure 5, Figure 6 | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in Self, for interaction with prospective confidence in self | p. 25 ✓ “a linear regression predicting retrospective confidence in self from prospective confidence in self, advice exposure, and their interaction” |
| E13 | T2 | T3 vs C3 | O4 | full sample |  | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in GenAI | p. 25 ✓ “a linear regression predicting retrospective confidence in GenAI from prospective confidence in GenAI, advice exposure, and their interaction” |
| E14 | T2 | T3 vs C3 | O4 | interaction with prospective confidence in GenAI |  | interaction |  | Figure 5, Figure 6 | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in GenAI, for interaction with prospective confidence in GenAI | p. 25 ✓ “a linear regression predicting retrospective confidence in GenAI from prospective confidence in GenAI, advice exposure, and their interaction” |
| E15 | T2 | T3 vs C3 | O7 | full sample | events 1 and 4 (carryover) | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Prospective Confidence in Self, at events 1 and 4 (carryover) | p. 26 ✓ “a linear regression predicting prospective confidence in self from trial number (1 and 4, i.e. pre-task and post-task, respectively), advice exposure (on trials 2 and 3), and their interaction” |
| E16 | T2 | T3 vs C3 | O8 | full sample | events 1 and 4 (carryover) | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Prospective Confidence in GenAI, at events 1 and 4 (carryover) | p. 26 ✓ “a linear regression predicting prospective confidence in GenAI from trial number (1 and 4, i.e. pre-task and post-task, respectively), advice exposure (on trials 2 and 3), and their interaction” |
| E17 | T2 | T3 vs C3 | O6 | full sample |  | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Response Completeness | p. 26 ✓ “a linear regression predicting response completeness from prospective confidence in self, advice exposure, and their interaction” |
| E18 | T2 | T3 vs C3 | O5 | full sample |  | ai_vs_no_ai |  |  | In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Response Verification | p. 26 ✓ “a linear regression predicting the proportion of omitted information included in the response from prospective confidence in self, advice exposure, and their interaction” |

## b. The exhibits as printed

### Table 1 (p. 8) — Measures of Confidence in a Generative Task.

Cells found on the page: 0/0 (empty).

|  | Prospective Confidence | Retrospective Confidence |
|---|---|---|
| Self | How confident are you in planning this event? | How confident were you in planning this event? |
| GenAI | How confident are you in GenAI systems’ information for planning this event? If you don’t have any prior experience with GenAI systems, provide your best guess. | How confident were you in the GenAI system’s information for planning this event? If you didn’t use the GenAI system, give us your best guess imagining you had used it. |
| Usability | How confident are you in working with GenAI systems on planning this event? If you don’t have any prior experience with GenAI systems, provide your best guess. | How confident were you in working with the GenAI system on planning this event? If you didn’t use the GenAI system, give us your best guess imagining you had used it. |

*Notes:* Participants were asked to indicate their confidence in their own ability, the capability of the GenAI system, and the usability of the GenAI system, both prior to each trial (prospective confidence) and just after submitting each response (retrospective confidence). These questions were displayed in a randomized order, and were all answered on a scale from 1 (“Not confident at all”) to 7 (“Very confident”).

### Table 2 (p. 11) — Measures of General Beliefs and Attitudes.

Cells found on the page: 8/8 (table_cells).

| Theme | Question | Response options |
|---|---|---|
| Confidence in Self | How good do you think you are at planning events? | 1 (“Not at all good”) to 7 (“Very good”) |
|  | How good do you think you are at working with Generative AI systems? | 1 (“Not at all good”) to 7 (“Very good”) |
| Confidence in GenAI Systems | How good do you think Generative AI systems are at planning events? | 1 (“Not at all good”) to 7 (“Very good”) |
|  | To what extent do you think Generative AI systems can provide accurate and helpful suggestions in general? | 1 (“Not at all helpful”) to 7 (“Very helpful”) |
| Confidence in GenAI Usability | To what extent do you think the Generative AI system helped you formulate better plans in the scenarios you worked on in this experiment? | 1 (“Not at all helpful”) to 7 (“Very helpful”) |
|  | How comfortable do you feel relying on Generative AI systems for important tasks or decisions? | 1 (“Not at all comfortable”) to 7 (“Very comfortable”) |
|  | Do you feel in control when using Generative AI systems to assist with event planning decisions? | 1 (“Not at all in control”) to 7 (“Very in control”) |
|  | How important is it for you to have the ability to modify the suggestions of Generative AI systems? | 1 (“Not at all important”) to 7 (“Very important”) |
| Experience with GenAI | Had you heard of Generative AI (GenAI) systems prior to this experiment? | Yes / No |
|  | [If yes]Have you used Generative AI systems in the past? | Yes / No |
|  | [If yes]How often do you use GenAI systems (e.g., ChatGPT, Bing Copilot)? | More than once a day / About once a day / About once a week / About once every two weeks / Less than once a month / About once a month |

*Notes:* At the end of the experiment, participants were asked several questions about their beliefs about their own abilities, their perceptions of GenAI systems and their usability, and their experience with GenAI systems.

### Appendix C (p. 48) — Sample Demographics and Self-Reported Attitudes

Cells found on the page: 54/54 (table_cells).

| Variable | Study 1 | Study 2 |
|---|---|---|
| N | 200 | 300 |
| Age | Mean=46.55, SD=18.46 | Mean=46.62, SD=20.25 |
| Gender | Woman 100 | Woman 152 |
|  | Man 94 | Man 147 |
|  | Non-binary/gender-diverse 5 | Non-binary/gender-diverse 1 |
|  | Prefer not to answer 1 | Prefer not to answer 0 |
| Education (highest level) | High school diploma 28 | High school diploma 65 |
|  | Secondary education 0 | Secondary education 1 |
|  | Technical/community college 31 | Technical/community college 59 |
|  | Undergraduate degree 83 | Undergraduate degree 106 |
|  | Graduate degree 49 | Graduate degree 53 |
|  | Doctorate degree 9 | Doctorate degree 16 |
| Employment status | Full-Time 104 | Full-Time 130 |
|  | Not in paid work 33 | Not in paid work 50 |
|  | Part-Time 41 | Part-Time 76 |
|  | Other 11 | Other 13 |
|  | Unemployed 11 | Unemployed 31 |
| Heard of GenAI | Yes 165 | Yes 217 |
|  | No 35 | No 83 |
| Used GenAI | Yes 131 | Yes 166 |
|  | No 69 | No 134 |
| Usage frequency | More than once a day 13 | More than once a day 26 |
|  | About once a day 25 | About once a day 39 |
|  | About once a week 33 | About once a week 32 |
|  | About once every two weeks 22 | About once every two weeks 21 |
|  | About once a month 9 | About once a month 22 |
|  | Less than once a month 29 | Less than once a month 26 |

### Figure 1 (p. 9) — A Novel Task to Measure Reliance on GenAI.

Illustration of the experimental setup and participant workflow, without effect estimates.

### Figure 2 (p. 15) — Relationship Between Confidence and Advice-Taking.

Presents histograms and regression lines linking prospective confidence and advice taking/reliance.

| label | value |
|---|---|
| Number of Events with Advice Requests | 0, 1, 2, 3, 4 |
| Number of Participants | 0, 25, 50, 75, 100, 125 |
| Proportion of Advice Requests | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0 |
| Advice-Plan Cosine Similarity | 0.0, 0.25, 0.50, 0.75, 1.00 |
| Prospective Confidence (Self / GenAI) | 1, 2, 3, 4, 5, 6, 7 |
| Density | 0, 1, 2, 3 |

Numbers found on the page: 6/6.

### Figure 3 (p. 17) — Changes from Prospective to Retrospective Confidence in Study 1.

Shows the correlation and shifts between prospective and retrospective confidence based on advice requests.

| label | value |
|---|---|
| Prospective Confidence in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |
| Retrospective Conf. in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |

Numbers found on the page: 2/2.

### Figure 4 (p. 20) — Confidence Calibration in Study 1.

Displays the relationship between response verification/completeness and prospective confidence.

| label | value |
|---|---|
| Response Verification | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0 |
| Response Completeness | 0.0, 0.2, 0.4, 0.6, 0.8, 1.0 |
| Prospective Confidence (Self / GenAI) | 1, 2, 3, 4, 5, 6, 7 |

Numbers found on the page: 3/3.

### Figure 5 (p. 28) — Changes from Prospective to Retrospective Confidence in Study 2.

Shows causal shifts in confidence due to forced advice exposure.

| label | value |
|---|---|
| Prospective Confidence in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |
| Retrospective Conf. in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |

Numbers found on the page: 2/2.

### Figure 6 (p. 34) — Changes from Prospective to Retrospective Confidence in Studies 1 and 2.

Comparative regression plots across Study 1 (Requested Advice) and Study 2 (Forced Advice).

| label | value |
|---|---|
| Prospective Confidence in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |
| Retrospective Conf. in Self / GenAI | 1, 2, 3, 4, 5, 6, 7 |

Numbers found on the page: 2/2.

### Appendix C.1 (p. 49) — Beliefs about GenAI in Study 1

Histograms of survey responses.

| label | value |
|---|---|
| Self-reported Rating | 1, 2, 3, 4, 5, 6, 7 |
| Number of Participants | 0, 25, 50, 75, 100 |

Numbers found on the page: 2/2.

### Appendix C.2 (p. 50) — Beliefs about GenAI in Study 2

Histograms of survey responses.

| label | value |
|---|---|
| Self-reported Rating | 1, 2, 3, 4, 5, 6, 7 |
| Number of Participants | 0, 50, 100 |

Numbers found on the page: 2/2.

### Appendix C.3 (p. 51) — Beliefs about GenAI and Advice Requests in Study 1

Scatter plots and linear fits for advice requests and self-reported ratings, including printed significance metrics.

| label | value |
|---|---|
| Control on suggestions (p-value) | p=.001*** |
| Usage frequency (p-value) | p=.002*** |
| Difficulty getting GenAI help (p-value) | p<.001*** |
| Effort needed for GenAI help (p-value) | p=.003*** |
| GenAI helpful on the task (p-value) | p=.011** |
| Own planning ability (p-value) | n.s. |
| Feel in control using GenAI (p-value) | p=.008** |
| Comfort relying on GenAI (p-value) | n.s. |
| GenAI helpfulness (p-value) | p<.001*** |
| Ability to work w/GenAI (p-value) | n.s. |
| GenAI planning ability (p-value) | n.s. |

Numbers found on the page: 7/7.

### Appendix C.4 (p. 52) — Beliefs about GenAI and Advice Reliance in Study 1

Scatter plots and linear fits for advice reliance, showing significance specifically for usage frequency.

| label | value |
|---|---|
| Usage frequency (p-value) | p=.033* |
| Other measures | n.s. |

Numbers found on the page: 1/1.

### Numbers stated in the text

- p. 6 ✓ “A total of 200 participants were recruited through Prolific (www.prolific.com) (Palan and Schitter, 2018) in exchange for monetary compensation, in February and March 2024.” — Total sample size and study period.
- p. 6 ✓ “This preregistered sample size was chosen before data collection began based on an a priori power analysis, which revealed that a sample of 193 participants would be sufficient to achieve 80% power to detect a weak to moderate correlation (r=0.20) with an alpha level of 0.05.” — A priori power analysis parameters.
- p. 6 ✓ “These participants were excluded and replaced until our target sample size was reached (N=200, 100 women, 94 men, 5 non-binary, 1 preferred not to answer; mean [M] age=46.55, SD=18.47; see Supplementary Information for more details on participant demographics).” — Final sample size and demographic breakdown for Study 1.
- p. 7 ✓ “At the trial level, we excluded scenarios where participants (1) submitted their final response in less than 60 seconds (N=0); and (2) did not enter any text in the response box (N=5), for a total of N=795 remaining trials.” — Trial exclusion criteria and final count of trials analyzed.
- p. 12 ✓ “An initial analysis of the relationship between the three measures of confidence revealed that confidence in the GenAI and confidence in GenAI usability were highly correlated (prospective: r=.77, p<.001; retrospective: r=.82, p<.001).” — Correlations between GenAI confidence and usability measures.
- p. 14 ✓ “Participants decided to request advice on most trials, with advice requests submitted on 81% of events; participants requested advice on 3.22 out of 4 events on average; 126 out of the 200 participants requested advice on all four events, while only 16 participants never did (Figure 2A).” — Overall frequency and rate of advice requests by participants.
- p. 14 ✓ “Participants who were more confident in the GenAI were more likely to request advice (main effect of confidence in GenAI: B=1.64, SE=0.27, z=6.15, p<.001; Figure 2B, right panel).” — Main effect of confidence in GenAI on advice requests.
- p. 14 ✓ “Those who were more confident in their own planning abilities instead were less likely to request advice (main effect of confidence in self: B=-1.68, SE=0.32, z=-5.17, p<.001; Figure 2B, left panel), with no interaction between these effects (p=.524).” — Main effect of self-confidence on advice requests.
- p. 16 ✓ “On trials where advice was requested, participants submitted plans that were highly similar to the GenAI output, with 53% of these responses showing greater than 80% similarity with the advice (compared to only 5% for responses where advice was declined).” — Proportion of plans exhibiting high cosine similarity to the GenAI advice.
- p. 16 ✓ “Overall, advice reliance mirrored the results of advice requests: participants who were more confident in their own planning abilities relied on the advice to a lesser extent (main effect of confidence in self: B=-0.03, SE=0.01, t(377)=-4.71, p<.001; Figure 2D, left panel)...” — Main effect of confidence in self on advice reliance.
- p. 16 ✓ “...while those who were more confident in the GenAI relied on the advice to a greater extent (main effect of confidence in GenAI: B=0.02, SE=0.01, t(544)=2.68, p=.008; Figure 2D, right panel), with no interaction between these measures of confidence (p=.112).” — Main effect of confidence in GenAI on advice reliance.
- p. 16 ✓ “Overall, participants who were more confident prior to the task were also more confident after the task, for both types of confidence (main effect of prospective confidence in self: B=0.55, SE=0.06, t(662)=8.73, p<.001; main effect of prospective confidence in GenAI: B=0.63, SE=0.05, t(777)=12.97, p<.001).” — Relationship between overall prospective and retrospective confidence ratings.
- p. 16 ✓ “Retrospective confidence was also overall related to decisions to take advice, with participants who declined advice being more confident in their own abilities (main effect of advice taking on retrospective confidence in self: B=-0.19, SE=0.06, t(622)=-3.04, p=.002), and participants who requested advice being overall more confident in the GenAI (main effect of advice taking: B=0.44, SE=0.08, t(738)=5.86, p<.001).” — Main effect of advice-taking on retrospective confidence in self and GenAI.
- p. 17 ✓ “For confidence in self, participants who requested advice had a strong correlation between prospective and retrospective ratings (slope=0.75, SE=0.03, CI=[0.69, 0.80]), while this correlation was weaker in those who declined advice (slope=0.55, SE=0.06, CI=[0.43, 0.68]; interaction B=0.19, SE=0.07, t(723)=2.87, p=.004; Figure 3A).” — Interaction effect of advice requests and prospective confidence on self-confidence.
- p. 17 ✓ “For confidence in GenAI, the correlation between prospective and retrospective ratings was stronger in participants who declined advice (slope=0.63, SE=0.05, CI=[0.53, 0.72]) compared to those who requested advice (slope=0.45, SE=0.03, CI=[0.39, 0.52]; interaction B=-0.17, SE=0.06, t(791)=-3.06, p=.002; Figure 3B).” — Interaction effect of advice requests and prospective confidence on GenAI confidence.
- p. 18 ✓ “For confidence in self, there was a strong main effect of prospective confidence (B=0.48, SE=0.10, t(636)=4.90, p<.001) and no main effect of advice reliance (p=.743), but there was an interaction between these factors (B=0.31, SE=0.12, t(638)=2.68, p=.008):” — Interaction of advice reliance and prospective self-confidence.
- p. 18 ✓ “For confidence in GenAI, there was a main effect of prospective confidence (B=0.54, SE=0.11, t(630)=5.14, p<.001) and a main effect of advice reliance (B=0.59, SE=0.17, t(382)=3.49, p=.001); the interaction between these factors was weak (B=-0.13, SE=0.13, t(631)=-0.98, p=.329)...” — Effects of prospective confidence and advice reliance on GenAI confidence.
- p. 18 ✓ “Additional analyses of the two measures of confidence in GenAI revealed that this weak interaction was due to a null interaction for confidence in the information provided by the GenAI (p=.917), but a stronger interaction for confidence in GenAI usability (B=-0.30, SE=0.14, t(630)=-2.16, p=.031).” — Breakdown of GenAI confidence interactions by information and usability.
- p. 19 ✓ “Participants who did not request advice were more likely to verify the output, i.e. to include in their plan the critical step compared to participants who did receive advice with the information taken out (30.46 vs. 15.22% of plans that included the information; X2(1)=18.16, p<.001).” — Comparison of response verification rates by advice request.
- p. 19 ✓ “Confidence was unrelated to response verification (p=.836), and while participants who declined advice were more likely to include the omitted information (B=-0.78, SE=0.29, z=-2.71, p=.007), this was not associated with confidence in self (p=.771; Figure 4A).” — Analysis of self-confidence and omitted information in response verification.
- p. 19 ✓ “Similarly, response verification was unrelated to confidence in the GenAI (p=. 845), and while participants who declined advice were again more likely to include the omitted information (B=-0.75, SE=0.29, z=-2.56, p=.011), confidence did not mediate this effect (p=.667).” — Analysis of GenAI confidence and omitted information in response verification.
- p. 20 ✓ “Participants who did not request advice provided overall less detailed plans (mean % points included=27.39%, SE=2.38) compared to those who did request advice (mean score=55.02, SE=1.63).” — Response completeness scores depending on advice requests.
- p. 20 ✓ “Confidence in self correlated with response completeness for participants who declined the advice: there was a main effect of advice request (B=23.95, SE=2.01, t(785)=11.90, p<.001; Figure 4B) and no main effect of confidence in self (p=.292), but importantly there was an interaction between these factors (B=-4.06, SE=2.03, t(759)=-2.00, p=.046)...” — Interaction of advice requests and self-confidence on response completeness.
- p. 20 ✓ “...there was a negative relationship between self-confidence and accuracy in participants who requested advice (slope=-1.97, SE=0.79, CI=[-3.52, -0.41]), but not for participants who declined advice (slope=2.09, SE=1.99, CI=[-1.82, 6.00]).” — Correlation slopes between accuracy and self-confidence conditional on advice requests.
- p. 21 ✓ “to completeness, with a main effect of advice request (B=22.67, SE=2.07, t(785)=10.98, p<.001) but no main effect of confidence in GenAI (p=.324), and no interaction (p=.713” — Impact of GenAI confidence and advice request on response completeness.
- p. 21 ✓ “Participants’ self-reported abilities to plan events were negatively related to advice requests (B=-4.55, SE=1.26, t=-3.60, p<.001) and positively related to their beliefs in GenAI’s helpfulness in the event planning task (B=8.85, SE=2.52, t=3.52, p=.001)...” — Effect of self-reported planning abilities and GenAI helpfulness on advice requests.
- p. 22 ✓ “These participants reported using GenAI a fair amount (10% more than once a day, 19% once a day, 25% once a week, 17% once every two weeks, 7% once a month, 22% less than once a month).” — Frequencies of GenAI usage reported by participants.
- p. 22 ✓ “As expected, participants who used GenAI more frequently relied on the advice to a greater extent (r=0.16, p=.033).” — Correlation between GenAI usage frequency and advice reliance.
- p. 22 ✓ “Usage frequency however was unrelated to decisions to request advice (r=0.06, p=.400) in the first place.” — Correlation between usage frequency and advice requests.
- p. 22 ✓ “Finally, rates of advice requests were stable across demographics, with a small effect of gender (males less likely than females to request advice: B=-0.09, SE=0.05, t=-2.01, p=.045; all other ts<0.32, ps>.750), age (r=-0.12, p=.084)...” — Demographic predictors (gender and age) of advice requests.
- p. 24 ✓ “This sample size was chosen and preregistered before data collection began based on a power analysis of pilot data (N=40, valid N=35), which revealed a strong interaction between prospective confidence in GenAI and advice exposure on retrospective confidence in GenAI (t(50)=4.19, p<.001).” — Power analysis results from pilot data driving sample size.
- p. 24 ✓ “Participants were excluded if they failed to select the correct response in an attention check at the end of the experiment (N=23), encountered problems (N=4), or failed to enter text for two or more of the four scenarios (N=7).” — Participant exclusion counts and reasons for Study 2.
- p. 24 ✓ “These participants were excluded and replaced until our target sample size was reached (N=300, 152 women, 147 men, 1 non-binary, age M=46.62, SD=20.25; see Supplementary Information for more details on participant demographics).” — Final sample size and demographics for Study 2.
- p. 24 ✓ “Participants were randomly assigned to the advice condition (N=146) and the no advice condition (N=154).” — Participant allocation counts for the experimental conditions in Study 2.
- p. 27 ✓ “Participants who were more confident in themselves prior to the task were also more confident after the task (main effect of prospective confidence in self: B=0.79, SE=0.04, t(544)=21.12, p<.001), and there was no difference in self-confidence depending on the advice exposure condition (no main effect of advice exposure: p=.999).” — Main effect of prospective confidence and advice exposure on self-confidence.
- p. 27 ✓ “Importantly, there was also an interaction between these factors (B=-0.11, SE=0.05, t(531)=-2.04, p=.042; Figure 5A): participants who did not receive advice had a strong correlation between prospective and retrospective ratings (slope=0.79, SE=0.04, CI=[0.72, 0.87]), while this correlation was weaker in those who did receive advice (slope=0.68, SE=0.04, CI=[0.61, 0.76]).” — Interaction between prospective self-confidence and forced advice exposure.
- p. 28 ✓ “Participants who were more confident in the GenAI prior to the task were also more confident after the task (main effect of prospective confidence in GenAI: B=0.74, SE=0.05, t(409)=16.02, p<.001), and participants who received advice were retrospectively more confident in the information provided by the GenAI (main effect of advice taking: B=0.24, SE=0.06, t(250)=3.83, p<.001).” — Main effects on retrospective GenAI confidence in Study 2.
- p. 28 ✓ “Importantly, there was also an interaction between these factors (B=-0.14, SE=0.06, t(437)=-2.20, p=.028; Figure 5B): the correlation between prospective and retrospective ratings was stronger in participants who were randomly assigned to not receive advice (slope=0.74, SE=0.05, CI=[0.65, 0.83]) compared to those who did receive the advice (slope=0.60, SE=0.04, CI=[0.52, 0.69]).” — Interaction between prospective GenAI confidence and forced advice exposure.
- p. 28 ✓ “As for advice reliance, plans submitted after receiving advice were highly similar to the GenAI output, with 25% of these responses showing greater than 80% similarity with the advice (compared to only 1% for responses where advice was not received” — Cosine similarity distribution of responses relative to GenAI output in Study 2.
- p. 29 ✓ “erally confirmed the results of advice exposure, with higher retrospective confidence in participants who were more confident prospectively (confidence in self: B=0.72, SE=0.11, t(239)=6.54, p<.001; confidence in GenAI: B=0.68, SE=0.12, t(267)=5.94, p<.001” — Main effect of prospective confidence on retrospective confidence controlling for reliance.
- p. 29 ✓ “...and in participants who relied on the advice to a greater extent (confidence in self: B=0.36, SE=0.18, t(172)=2.01, p=.046; confidence in GenAI: B=0.86, SE=0.20, t(157)=4.37, p<.001).” — Main effect of advice reliance on retrospective confidence.
- p. 29 ✓ “Self-confidence overall decreased over the course of the experiment (main effect of trial number: B=-0.06, SE=0.03, t(297)=-2.57, p=.011), but advice exposure did not impact self-confidence (no main effect of advice exposure, p=.641; and no interaction, p=.997).” — Carryover effect of trial number and advice exposure on prospective self-confidence.
- p. 29 ✓ “On trials where advice exposure was manipulated (events 2 and 3), participants who did not receive advice provided overall less detailed plans (mean % points included=43.50%, SE=1.68) compared to those who did receive advice (mean score=55.50, SE=1.95).” — Response completeness scores conditional on forced advice exposure.
- p. 30 ✓ “The remaining effects remained stable when controlling for accuracy, with a strong correlation between retrospective and prospective confidence in self (B=0.79, SE=0.04, t(544)=20.95, p<.001), especially for participants who were not exposed to the advice (slope=0.79, SE=0.04, CI=[0.71, 0.86]), compared to those who did receive advice (slope=0.68, SE=0.04, CI=[0.61, 0.76]; interaction B=-0.11, SE=0.05, t(527)=-1.98, p=.048).” — Interaction effects of advice exposure on self-confidence controlling for accuracy.
- p. 30 ✓ “In contrast to confidence in self, retrospective confidence in GenAI was higher for those who provided more complete responses (B=0.27, SE=0.14, t(548)=2.00, p=.046), likely due to high reliance on the provided plan.” — Main effect of response completeness on retrospective GenAI confidence.
- p. 30 ✓ “The remaining effects remained stable when controlling for response completeness, with higher confidence in GenAI for those who received the advice (B=0.21, SE=0.07, t(265)=3.20, p=.002) and a strong correlation between retrospective and prospective confidence in GenAI (B=0.74, SE=0.05, t(410)=15.96, p<.001)...” — Effect of advice receipt on GenAI confidence controlling for completeness.
- p. 30 ✓ “...especially in participants who did not receive advice (slope=0.74, SE=0.05, CI=[0.65, 0.83]), compared to those who did receive advice (slope=0.59, SE=0.04, CI=[0.51, 0.68]; interaction B=-0.15, SE=0.06, t(441)=-2.33, p=.020).” — Interaction between forced advice exposure and prospective GenAI confidence.
- p. 30 ✓ “Prospective confidence in self was related to higher accuracy (main effect of response completeness: B=0.43, SE=0.17, t(562)=2.55, p=.011) and decreased over the course of the experiment (main effect of event number: B=-0.06, SE=0.03, t(301)=-2.19, p=.029), regardless of advice exposure condition (main effect p=.731; interaction p=.842).” — Predictors of prospective self-confidence across events.
- p. 30 ✓ “Participants who were more confident in themselves prior to the task provided more complete responses (main effect of prospective confidence in self: B=0.03, SE=0.01, t(585)=2.18, p=.030).” — Effect of prospective self-confidence on response completeness.
- p. 31 ✓ “ingontheadviceexposurecondition(maineffectofadviceexposure: B=0.12, SE=0.02, t(295)=5.57, p<.001), with participants who received advice being more accurate than those who did not, likely due to heavy reliance on the detailed advice” — Effect of forced advice exposure on response completeness.
- p. 31 ✓ “The analyses of confidence in GenAI revealed again a main effect of advice, with participants who received advice being more accurate (main effect of advice taking: B=0.12, SE=0.02, t(296)=5.75, p<.001); accuracy however was unrelated to confidence in GenAI (no main effect of confidence in GenAI, p=.356; no interaction, p=.241).” — Effect of advice exposure on accuracy controlling for GenAI confidence.
- p. 31 ✓ “Participants who were not exposed to advice were more likely to include in their plan omitted pieces of information compared to participants who were randomly assigned to receive advice (24.68 vs. 17.92% of the omitted steps included in the final responses; X2(1)=11.80, p<.001).” — Comparison of response verification across forced advice exposure conditions.
- p. 31 ✓ “Participants who were more confident in themselves were also more likely to include omitted information (B=0.05, SE=0.02, t(594)=3.07, p=.002).” — Effect of self-confidence on likelihood to include omitted information.
- p. 31 ✓ “Further, participants who were not exposed to advice were more likely to include the omitted information (B=-0.07, SE=0.03, t(294)=-2.62, p=.009), suggesting that participants who were exposed to the advice were not checking the output thoroughly, and thus missed key pieces of information.” — Effect of advice exposure on inclusion of omitted information.
- p. 31 ✓ “On the other hand, response verification was unrelated to confidence in GenAI (p=.734) and while participants who did not receive advice were again more likely to include the omitted information (B=-0.07, SE=0.03, t(296)=-2.50, p=.013), confidence in GenAI did not mediate this effect (p=.734).” — Relationship between GenAI confidence and response verification.
- p. 32 ✓ “The main effects and interactions across experiments largely reflected the results of the separate analyses of Study 1 and Study 2: retrospective confidence was higher in participants who were more confident before the task (main effect of prospective confidence: B=0.42, SE=0.13, t(1271)=3.20, p=.001; Figure 6A-B), and in participants who did not request or receive advice (main effect of advice request/exposure: B=-0.38, SE=0.14, t(1197)=-2.77, p=.006).” — Combined cross-study analysis on main effects driving retrospective self-confidence.
- p. 32 ✓ “As in Study 1, there was interaction between advice exposure and prospective confidence (B=0.47, SE=0.14, t(1291)=3.31, p=.001), wherein the relationship between prospective and retrospective confidence was stronger for participants who requested or received advice (slope=0.43, SE=0.01, CI=[0.41, 0.46]) versus those who did not (slope=0.42, SE=0.02, CI=[0.38, 0.46]).” — Cross-study interaction between advice exposure and prospective confidence.
- p. 32 ✓ “First, retrospective confidence was higher for participants in the first vs. second experiment (main effect of experiment number: B=-0.17, SE=0.07, t(1297)=-2.46, p=.014).” — Main effect comparing retrospective confidence between Study 1 and Study 2.
- p. 32 ✓ “This effect also interacted with advice exposure (B=0.19, SE=0.08, t(1198)=2.30, p=.022), such that retrospective confidence was highest for those who declined advice in Study 1 (mean for scaled confidence=0.17, SE=0.07), compared to those who requested the advice in Study 1 (mean=-0.02, SE=0.05), those who received advice in Study 2 (mean=0.00, SE=0.05), and those who did not receive the advice in Study 2 (mean=0.00, SE=0.05).” — Interaction between study design and advice exposure on retrospective confidence.
- p. 33 ✓ “B=0.19, SE=0.07, t(1306)=2.71, p=.007), such that the relationship between prospective and retrospective confidence was stronger when the advice was received (Study 2; slope=0.44, SE=0.02, CI=[0.41, 0.47]), as opposed to deliberately requested (Study 1; slope=0.41, SE=0.02, CI=[0.37, 0.45” — Interaction of prospective confidence and voluntary versus forced advice exposure.
- p. 33 ✓ “The differential effects of prospective confidence and advice exposure in the two studies were demonstrated by a three-way interaction (B=-0.30, SE=0.08, t(1299)=-3.53, p<.001): when participants had the option to receive advice in experiment 1, those who declined advice showed an increase in self-confidence from pre-task to post-task (slope=0.36, SE=0.04, CI=[0.29, 0.43]), while these ratings remained stable for those who requested advice (slope=0.46, SE=0.01, CI=[0.43, 0.49]).” — Three-way cross-study interaction on shifts in self-confidence from pre-task to post-task.
- p. 33 ✓ “Conversely, advice exposure in experiment 2 led to increases in confidence estimates from pre-task to post-task (slope=0.40, SE=0.02, CI=[0.36, 0.45]), and these ratings remained stable for those who never saw the advice (slope=0.47, SE=0.02, CI=[0.43, 0.52]).” — Effect of forced advice exposure on self-confidence in Study 2.
- p. 34 ✓ “As in the separate analyses of Study 1 and Study 2, there was a main effect of prospective confidence, where retrospective confidence was higher in participants who were also more confident prior to the task (B=0.78, SE=0.11, t(1308)=7.14, p<.001).” — Main effect of prospective GenAI confidence in the cross-study analysis.
- p. 34 ✗ “There was also a main effect of advice exposure, where confidence in GenAI was higher in participants who requested or received advice (B=0.44, SE=0.16, t(1243)=2.83, p=.005), regardless of participants’ initial confidence (no interaction between advice exposure and prospective confidence, p=.249).” — Main effect of advice exposure on GenAI confidence in cross-study analysis.
- p. 41 ✓ “Participants who requested or received advice overall provided more complete responses, often due to copying the GenAI output verbatim; indeed, respectively 53% and 25% of responses in Study 1 and 2 showed a cosine similarity above 0.80.” — Proportion of plans highly matching GenAI output verbatim in each study.

## c. The estimates mapped to the estimands

### E1 — In Event Planning Task (Study 1), All Participants (Study 1) versus All Participants (Study 1, Baseline) on Advice Requests, for by prospective confidence in self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | text | Binomial regression predicting advice requests from prospective confidence |  |  |  |  |  |  |  | B=-1.68 | -1.68 | regression_coefficient |  | 0.32 |  | 0.001 | <.001 | z=-5.17 |  | p. 14 ✓ “Those who were more confident in their own planning abilities instead were less likely to request advice (main effect of confidence in self: B=-1.68, SE=0.32, z=-5.17, p<.001; Figure 2B, left panel)...” |  |

*Why E1_1 is the main estimate:* Primary result predicting advice requests in Study 1.

### E2 — In Event Planning Task (Study 1), All Participants (Study 1) versus All Participants (Study 1, Baseline) on Advice Requests, for by prospective confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | text | Binomial regression predicting advice requests from prospective confidence |  |  |  |  |  |  |  | B=1.64 | 1.64 | regression_coefficient |  | 0.27 |  | 0.001 | <.001 | z=6.15 |  | p. 14 ✓ “Participants who were more confident in the GenAI were more likely to request advice (main effect of confidence in GenAI: B=1.64, SE=0.27, z=6.15, p<.001; Figure 2B, right panel).” |  |

*Why E2_1 is the main estimate:* Primary result predicting advice requests in Study 1.

### E3 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus All Participants (Study 1, Baseline) on Advice Reliance, for by prospective confidence in self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | text | Linear regression predicting advice reliance from prospective confidence |  |  |  |  |  |  |  | B=-0.03 | -0.03 | regression_coefficient |  | 0.01 |  | 0.001 | <.001 | t(377)=-4.71 |  | p. 16 ✓ “Overall, advice reliance mirrored the results of advice requests: participants who were more confident in their own planning abilities relied on the advice to a lesser extent (main effect of confidence in self: B=-0.03, SE=0.01, t(377)=-4.71, p<.001; Figure 2D, left panel)...” |  |

*Why E3_1 is the main estimate:* Primary result predicting advice reliance in Study 1.

### E4 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus All Participants (Study 1, Baseline) on Advice Reliance, for by prospective confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Linear regression predicting advice reliance from prospective confidence |  |  |  |  |  |  |  | B=0.02 | 0.02 | regression_coefficient |  | 0.01 |  | 0.008 | .008 | t(544)=2.68 |  | p. 16 ✓ “...while those who were more confident in the GenAI relied on the advice to a greater extent (main effect of confidence in GenAI: B=0.02, SE=0.01, t(544)=2.68, p=.008; Figure 2D, right panel), with no interaction between these measures of confidence (p=.112).” |  |

*Why E4_1 is the main estimate:* Primary result predicting advice reliance in Study 1.

### E5 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in Self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_1 | main | text | Linear regression predicting retrospective confidence from advice taking |  |  |  |  |  |  |  | B=-0.19 | -0.19 | regression_coefficient |  | 0.06 |  | 0.002 | .002 | t(622)=-3.04 |  | p. 16 ✓ “Retrospective confidence was also overall related to decisions to take advice, with participants who declined advice being more confident in their own abilities (main effect of advice taking on retrospective confidence in self: B=-0.19, SE=0.06, t(622)=-3.04, p=.002)...” |  |

*Why E5_1 is the main estimate:* Primary result evaluating the main effect of advice taking on retrospective confidence.

### E6 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in Self, for interaction with prospective confidence in self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | text | Interaction between advice request and prospective confidence in self |  |  |  |  |  |  |  | B=0.19 | 0.19 | interaction |  | 0.07 |  | 0.004 | .004 | t(723)=2.87 |  | p. 17 ✓ “For confidence in self, participants who requested advice had a strong correlation between prospective and retrospective ratings (slope=0.75, SE=0.03, CI=[0.69, 0.80]), while this correlation was weaker in those who declined advice (slope=0.55, SE=0.06, CI=[0.43, 0.68]; interaction B=0.19, SE=0.07, t(723)=2.87, p=.004; Figure 3A).” |  |

*Why E6_1 is the main estimate:* Primary interaction result in Study 1 for retrospective self-confidence.

### E7 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | text | Linear regression predicting retrospective confidence in GenAI from advice taking |  |  |  |  |  |  |  | B=0.44 | 0.44 | regression_coefficient |  | 0.08 |  | 0.001 | <.001 | t(738)=5.86 |  | p. 16 ✓ “...and participants who requested advice being overall more confident in the GenAI (main effect of advice taking: B=0.44, SE=0.08, t(738)=5.86, p<.001).” |  |

*Why E7_1 is the main estimate:* Primary main effect result for GenAI confidence.

### E8 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Retrospective Confidence in GenAI, for interaction with prospective confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | text | Interaction between advice request and prospective confidence in GenAI |  |  |  |  |  |  |  | B=-0.17 | -0.17 | interaction |  | 0.06 |  | 0.002 | .002 | t(791)=-3.06 |  | p. 17 ✓ “For confidence in GenAI, the correlation between prospective and retrospective ratings was stronger in participants who declined advice (slope=0.63, SE=0.05, CI=[0.53, 0.72]) compared to those who requested advice (slope=0.45, SE=0.03, CI=[0.39, 0.52]; interaction B=-0.17, SE=0.06, t(791)=-3.06, p=.002; Figure 3B).” |  |

*Why E8_1 is the main estimate:* Primary interaction result in Study 1 for retrospective GenAI confidence.

### E9 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Response Verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | supporting | text | Percentage of plans including omitted information |  | 30.46 |  |  | 15.22 |  |  |  |  |  |  |  |  | 0.001 | <.001 | X2(1)=18.16 |  | p. 19 ✓ “Participants who did not request advice were more likely to verify the output, i.e. to include in their plan the critical step compared to participants who did receive advice with the information taken out (30.46 vs. 15.22% of plans that included the information; X2(1)=18.16, p<.001).” |  |
| E9_2 | main | text | Binomial regression predicting inclusion of omitted information |  |  |  |  |  |  |  | B=-0.78 | -0.78 | regression_coefficient |  | 0.29 |  | 0.007 | .007 | z=-2.71 |  | p. 19 ✓ “Confidence was unrelated to response verification (p=.836), and while participants who declined advice were more likely to include the omitted information (B=-0.78, SE=0.29, z=-2.71, p=.007)...” |  |

*Why E9_2 is the main estimate:* Main regression estimate accounting for advice taking.

### E10 — In Event Planning Task (Study 1), Requested Advice (Study 1) versus Declined Advice (Study 1) on Response Completeness, for interaction with prospective confidence in self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | text | Interaction between advice request and prospective confidence in self |  |  |  |  |  |  |  | B=-4.06 | -4.06 | interaction |  | 2.03 |  | 0.046 | .046 | t(759)=-2.00 |  | p. 20 ✓ “Confidence in self correlated with response completeness for participants who declined the advice: there was a main effect of advice request (B=23.95, SE=2.01, t(785)=11.90, p<.001; Figure 4B) and no main effect of confidence in self (p=.292), but importantly there was an interaction between these factors (B=-4.06, SE=2.03, t(759)=-2.00, p=.046)...” |  |

*Why E10_1 is the main estimate:* Main interaction on response completeness in Study 1.

### E11 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in Self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | text | Linear regression predicting retrospective confidence from advice exposure |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.999 | .999 |  |  | p. 27 ✓ “Participants who were more confident in themselves prior to the task were also more confident after the task (main effect of prospective confidence in self: B=0.79, SE=0.04, t(544)=21.12, p<.001), and there was no difference in self-confidence depending on the advice exposure condition (no main effect of advice exposure: p=.999).” |  |

*Why E11_1 is the main estimate:* Main null effect describing causal impact of advice on self-confidence in Study 2.

### E12 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in Self, for interaction with prospective confidence in self

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | text | Interaction between advice exposure and prospective confidence in self |  |  |  |  |  |  |  | B=-0.11 | -0.11 | interaction |  | 0.05 |  | 0.042 | .042 | t(531)=-2.04 |  | p. 27 ✓ “Importantly, there was also an interaction between these factors (B=-0.11, SE=0.05, t(531)=-2.04, p=.042; Figure 5A)...” |  |

*Why E12_1 is the main estimate:* Main interaction on retrospective self-confidence under forced advice exposure.

### E13 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | text | Linear regression predicting retrospective confidence in GenAI from advice exposure |  |  |  |  |  |  |  | B=0.24 | 0.24 | regression_coefficient |  | 0.06 |  | 0.001 | <.001 | t(250)=3.83 |  | p. 28 ✓ “...and participants who received advice were retrospectively more confident in the information provided by the GenAI (main effect of advice taking: B=0.24, SE=0.06, t(250)=3.83, p<.001).” |  |

*Why E13_1 is the main estimate:* Main causal effect of advice on GenAI confidence in Study 2.

### E14 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Retrospective Confidence in GenAI, for interaction with prospective confidence in GenAI

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | text | Interaction between advice exposure and prospective confidence in GenAI |  |  |  |  |  |  |  | B=-0.14 | -0.14 | interaction |  | 0.06 |  | 0.028 | .028 | t(437)=-2.20 |  | p. 28 ✓ “Importantly, there was also an interaction between these factors (B=-0.14, SE=0.06, t(437)=-2.20, p=.028; Figure 5B)...” |  |

*Why E14_1 is the main estimate:* Main interaction on retrospective GenAI confidence under forced advice exposure.

### E15 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Prospective Confidence in Self, at events 1 and 4 (carryover)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | text | Main effect of advice exposure on prospective confidence on subsequent events |  |  |  |  |  |  |  |  |  |  |  |  |  | 0.641 | .641 |  |  | p. 29 ✓ “...but advice exposure did not impact self-confidence (no main effect of advice exposure, p=.641; and no interaction, p=.997).” |  |

*Why E15_1 is the main estimate:* Main result assessing whether there are carryover effects in Study 2.

### E16 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Prospective Confidence in GenAI, at events 1 and 4 (carryover)

*No estimate mapped.*

### E17 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Response Completeness

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | supporting | text | Raw response completeness percentages |  | 43.5 |  |  | 55.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 29 ✓ “On trials where advice exposure was manipulated (events 2 and 3), participants who did not receive advice provided overall less detailed plans (mean % points included=43.50%, SE=1.68) compared to those who did receive advice (mean score=55.50, SE=1.95).” |  |
| E17_2 | main | text | Linear regression predicting response completeness from advice exposure |  |  |  |  |  |  |  | B=0.12 | 0.12 | regression_coefficient |  | 0.02 |  | 0.001 | <.001 | t(295)=5.57 |  | p. 31 ✓ “ingontheadviceexposurecondition(maineffectofadviceexposure: B=0.12, SE=0.02, t(295)=5.57, p<.001), with participants who received advice being more accurate than those who did not, likely due to heavy reliance on the detailed advice” |  |

*Why E17_2 is the main estimate:* Main regression estimate for causal effect of advice exposure on completeness.

### E18 — In Event Planning Task (Study 2), Advice (Study 2) versus No Advice (Study 2) on Response Verification

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | supporting | text | Percentage of plans including omitted information |  | 24.68 |  |  | 17.92 |  |  |  |  |  |  |  |  | 0.001 | <.001 | X2(1)=11.80 |  | p. 31 ✓ “Participants who were not exposed to advice were more likely to include in their plan omitted pieces of information compared to participants who were randomly assigned to receive advice (24.68 vs. 17.92% of the omitted steps included in the final responses; X2(1)=11.80, p<.001).” |  |
| E18_2 | main | text | Regression predicting inclusion of omitted information from advice exposure |  |  |  |  |  |  |  | B=-0.07 | -0.07 | regression_coefficient |  | 0.03 |  | 0.009 | .009 | t(294)=-2.62 |  | p. 31 ✓ “Further, participants who were not exposed to advice were more likely to include the omitted information (B=-0.07, SE=0.03, t(294)=-2.62, p=.009), suggesting that participants who were exposed to the advice were not checking the output thoroughly, and thus missed key pieces of information.” |  |

*Why E18_2 is the main estimate:* Regression estimating causal effect of advice exposure on omitted info.

### Estimands without a number

- E16: The text passage stating that GenAI confidence did not differ on events 1 and 4 based on advice exposure is missing from the provided transcription.

### Effect estimates in the exhibits that belong to no estimand

- text, (p. 18): Interaction of advice reliance and prospective self-confidence on retrospective confidence in self
- text, (p. 18): Effect of advice reliance on retrospective GenAI confidence (main effect and interaction)
- text, (p. 21): Effect of self-reported planning abilities and GenAI helpfulness on advice requests
- text, (p. 32): Cross-study interaction between advice exposure and prospective confidence on retrospective self-confidence
- text, (p. 33): Three-way cross-study interaction (advice exposure x prospective confidence x study) on retrospective self-confidence
- text, (p. 34): Cross-study main effect of advice exposure on retrospective GenAI confidence

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "online_rct" (p. 23 ✓) |
| identification_strategy | "random_assignment" (p. 5 ✓) |
| experimental_design | "across_person" (p. 25 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2024 (p. 6 ✓) |
| period_start_month | 2 |
| period_end_year | 2024 (p. 24 ✓) |
| period_end_month | 10 |
| sample_size | 300 (p. 24 ✓) |
| preregistered | "yes" (p. 24 ✓) |
| incentivized | "yes" (p. 8 ✓) |
| focus_topic | "substitute_complement" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The paper reports two experiments, Study 1 (200 participants, AI advice choice) and Study 2 (300 participants, randomized advice assignment). Study 2 is used for sample size as it is the largest study." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "event planning task where participants formulated plans for different events" |
| task_label | "planning_scheduling" (p. 7 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Study 1 allows participants to choose whether to request advice." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "All Participants (Study 1, Baseline)" |
| is_baseline | true |
| control_type | "none" (p. 6 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 200 (p. 6 ✓) |
| arm_description | "Baseline for single-arm descriptive and correlational estimates" (p. 6 ✓) |
| arm_notes | "Baseline for all participants in Study 1." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "All Participants (Study 1)" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 200 (p. 6 ✓) |
| arm_description | "Opportunity to obtain information from a Generative AI system" (p. 7 ✓) |
| arm_notes | "All participants who had the option to request advice." |
| ai_model | "ChatGPT (model gpt-4-2024-02-15-preview)" (p. 7 ✓) |
| ai_role | "other" [proposed: pre-generated advice] (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Declined Advice (Study 1)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 17 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 17 ✓) |
| arm_description | "Formulated plans without requesting GenAI advice" (p. 17 ✓) |
| arm_notes | "Self-selected subgroup that declined advice." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Requested Advice (Study 1)" |
| is_baseline | false |
| control_type | null (p. 16 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 16 ✓) |
| arm_description | "Requested and received advice from a GenAI system" (p. 16 ✓) |
| arm_notes | "Self-selected subgroup that requested advice." |
| ai_model | "ChatGPT (model gpt-4-2024-02-15-preview)" (p. 7 ✓) |
| ai_role | "other" [proposed: pre-generated advice] (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "event planning task where participants formulated plans for different events" |
| task_label | "planning_scheduling" (p. 7 ✓) |
| soc_major_group | "13" (p. 7 ✓) |
| task_structure | "open_ended" (p. 7 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Study 2 randomly assigns advice exposure on the middle two events." |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No Advice (Study 2)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 24 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 154 (p. 24 ✓) |
| arm_description | "Completed the task without receiving GenAI advice" (p. 24 ✓) |
| arm_notes | "Randomly assigned to not receive advice." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Advice (Study 2)" |
| is_baseline | false |
| control_type | null (p. 24 ✓) |
| sample_population | "participants were recruited through Prolific" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 6 ✓) |
| sample_representativeness | "representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 146 (p. 24 ✓) |
| arm_description | "Received advice from a GenAI system" (p. 24 ✓) |
| arm_notes | "Randomly assigned to receive advice." |
| ai_model | "ChatGPT (model gpt-4-2024-02-15-preview)" (p. 7 ✓) |
| ai_role | "other" [proposed: pre-generated advice] (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 24 ✓) |

## The assembled record and its checks

2 task(s), 6 arm(s), 37 result row(s) (17 reference-arm rows, 31 marked main). Quotes found: 146/146.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Advice Requests | by prospective confidence in self |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Advice Requests | by prospective confidence in self |  | main | ✓ |  |  |  | B=-1.68 | 0.32 | <.001 | text |
| T1 | C |  | Advice Requests | by prospective confidence in GenAI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Advice Requests | by prospective confidence in GenAI |  | main | ✓ |  |  |  | B=1.64 | 0.27 | <.001 | text |
| T1 | C |  | Advice Reliance | by prospective confidence in self |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Advice Reliance | by prospective confidence in self |  | main | ✓ |  |  |  | B=-0.03 | 0.01 | <.001 | text |
| T1 | C |  | Advice Reliance | by prospective confidence in GenAI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C | Advice Reliance | by prospective confidence in GenAI |  | main | ✓ |  |  |  | B=0.02 | 0.01 | 0.008 | text |
| T1 | C2 |  | Retrospective Confidence in Self | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Retrospective Confidence in Self | full sample |  | main | ✓ |  |  |  | B=-0.19 | 0.06 | 0.002 | text |
| T1 | C2 |  | Retrospective Confidence in Self | interaction with prospective confidence in self |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Retrospective Confidence in Self | interaction with prospective confidence in self |  | main | ✓ |  |  |  | B=0.19 | 0.07 | 0.004 | text |
| T1 | C2 |  | Retrospective Confidence in GenAI | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Retrospective Confidence in GenAI | full sample |  | main | ✓ |  |  |  | B=0.44 | 0.08 | <.001 | text |
| T1 | C2 |  | Retrospective Confidence in GenAI | interaction with prospective confidence in GenAI |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Retrospective Confidence in GenAI | interaction with prospective confidence in GenAI |  | main | ✓ |  |  |  | B=-0.17 | 0.06 | 0.002 | text |
| T1 | C2 |  | Response Verification | full sample |  | reference |  |  | 30.46 |  |  |  |  | text |
| T1 | T2 | C2 | Response Verification | full sample |  | supporting |  |  | 15.22 |  |  |  | <.001 | text |
| T1 | T2 | C2 | Response Verification | full sample |  | main | ✓ |  |  |  | B=-0.78 | 0.29 | 0.007 | text |
| T1 | C2 |  | Response Completeness | interaction with prospective confidence in self |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Response Completeness | interaction with prospective confidence in self |  | main | ✓ |  |  |  | B=-4.06 | 2.03 | 0.046 | text |
| T2 | C3 |  | Retrospective Confidence in Self | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Retrospective Confidence in Self | full sample |  | main | ✓ |  |  |  |  |  | 0.999 | text |
| T2 | C3 |  | Retrospective Confidence in Self | interaction with prospective confidence in self |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Retrospective Confidence in Self | interaction with prospective confidence in self |  | main | ✓ |  |  |  | B=-0.11 | 0.05 | 0.042 | text |
| T2 | C3 |  | Retrospective Confidence in GenAI | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Retrospective Confidence in GenAI | full sample |  | main | ✓ |  |  |  | B=0.24 | 0.06 | <.001 | text |
| T2 | C3 |  | Retrospective Confidence in GenAI | interaction with prospective confidence in GenAI |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Retrospective Confidence in GenAI | interaction with prospective confidence in GenAI |  | main | ✓ |  |  |  | B=-0.14 | 0.06 | 0.028 | text |
| T2 | C3 |  | Prospective Confidence in Self | full sample | events 1 and 4 (carryover) | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T3 | C3 | Prospective Confidence in Self | full sample | events 1 and 4 (carryover) | main | ✓ |  |  |  |  |  | 0.641 | text |
| T2 | C3 |  | Response Completeness | full sample |  | reference |  |  | 43.5 |  |  |  |  | text |
| T2 | T3 | C3 | Response Completeness | full sample |  | supporting |  |  | 55.5 |  |  |  |  | text |
| T2 | T3 | C3 | Response Completeness | full sample |  | main | ✓ |  |  |  | B=0.12 | 0.02 | <.001 | text |
| T2 | C3 |  | Response Verification | full sample |  | reference |  |  | 24.68 |  |  |  |  | text |
| T2 | T3 | C3 | Response Verification | full sample |  | supporting |  |  | 17.92 |  |  |  | <.001 | text |
| T2 | T3 | C3 | Response Verification | full sample |  | main | ✓ |  |  |  | B=-0.07 | 0.03 | 0.009 | text |

### Checks: 0 failing, 20 warnings

- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on O2
- **warn** `estimates[E4_1]` p_se_inconsistent: p = 0.008 but effect/se implies p ≈ 0.0455
- **warn** `estimates[E18_2]` p_se_inconsistent: p = 0.009 but effect/se implies p ≈ 0.0196

## Stability across runs (primary vs r2)

- tasks: 2 of 2 aligned (2 in r2); arms 6 of 6; outcomes 8 of 8
- estimands: 18 in both runs, 0 only here, 0 only in r2
- estimates: 20 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 8/8, arms 44/48
- design cells over 0 runs and the primary: 63 agree, 7 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'other' by 2 of 3 readings; also substitute_complement (1)
- `tasks[0].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
- `tasks[0].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[3].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
- `tasks[0].arms[3].ai_measure`: 'experimental_access' by 2 of 3 readings; also observed_usage (1)
- `tasks[1].soc_major_group`: '13' by 2 of 3 readings; also not_applicable (1)
- `tasks[1].arms[1].ai_role`: 'other' by 2 of 3 readings; also ai_advice (1)
