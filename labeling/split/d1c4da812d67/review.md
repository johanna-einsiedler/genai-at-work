# Split extraction, a trial — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Four passes run 2026-11-04 01:00 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 199,762 input and 112,097 output tokens, about $1.74. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Information-seeking tasks | Answering factual medical questions with or without access to a fictional LLM-infused search engine. | MTurk workers | p. 18 ✓ “In this study, you will complete a set of information-seeking tasks with the help of an AI system prototype named A. Each task involves determining the correct answer to the presented question.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No-AI | Participants are not told about the AI system and do not see AI responses. | MTurk workers | 114 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “No-AI: Participants are not told about the AI system and do not see AI responses.” |
| T1 | T1 | yes | other_ai | Control | Participants see AI responses without any expression of uncertainty. | MTurk workers | 104 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Control: Participants see AI responses without any expression of uncertainty.” |
| T2 | T1 |  |  | Uncertain1st | Participants see AI responses and half of the time these responses include uncertainty expressed in the first person. | MTurk workers | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Uncertain1st: Participants see AI responses and half of the time these responses include uncertainty expressed in the first person, with personal pronouns (e.g., “I’m not sure, but it seems...”).” |
| T3 | T1 |  |  | UncertainGeneral | Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective. | MTurk workers | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “UncertainGeneral: Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective, without personal pronouns (e.g., “There is uncertainty, but it seems... ”).” |
| T4 | T1 | yes | other_ai | Uncertain1st - Not Uncertain | Instances within the Uncertain1st condition where the AI response does not express uncertainty. | MTurk workers assigned to Uncertain1st |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T5 | T1 |  |  | Uncertain1st - Uncertain | Instances within the Uncertain1st condition where the AI response expresses uncertainty in the first person. | MTurk workers assigned to Uncertain1st |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T6 | T1 | yes | other_ai | UncertainGeneral - Not Uncertain | Instances within the UncertainGeneral condition where the AI response does not express uncertainty. | MTurk workers assigned to UncertainGeneral |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T7 | T1 |  |  | UncertainGeneral - Uncertain | Instances within the UncertainGeneral condition where the AI response expresses uncertainty in a general perspective. | MTurk workers assigned to UncertainGeneral |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Agreement with AI system's answer | % | neutral | behaviour |  | adoption_usage | worker | TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise. | p. 5 ✓ “Agree: TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise.” |
| O2 | Correctness of final answer | % | up | performance | pass_rate | productivity_quality | output | TRUE if the participant’s final answer is correct; FALSE otherwise. | p. 5 ✓ “Correct: TRUE if the participant’s final answer is correct; FALSE otherwise.” |
| O3 | Time on task | min | down | performance | duration | productivity_time | worker | Number of minutes from when the participant saw the task to when they clicked next. | p. 5 ✓ “Time: Number of minutes from when the participant saw the task to when they clicked next.” |
| O4 | Clicking on linked sources | % | neutral | behaviour |  | other | worker | TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise. | p. 5 ✓ “LinkClick: TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise.” |
| O5 | Self-reported use of AI system's answer | % | neutral | subjective |  | adoption_usage | worker | TRUE if the participant selected 'AI system A’s answer' in the question 'What is your final answer based on?'; FALSE otherwise. | p. 5 ✓ “UseAI: TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise.” |
| O6 | Self-reported use of linked sources | % | neutral | subjective |  | other | worker | TRUE if they selected 'Your own reading of the linked sources in AI system A’s answer'; FALSE otherwise. | p. 5 ✓ “UseLink: TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise.” |
| O7 | Self-reported use of internet search | % | neutral | subjective |  | other | worker | TRUE if they selected 'Your own Internet search'; FALSE otherwise. | p. 5 ✓ “UseInternet: TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise.” |
| O8 | Confidence in AI system's answer | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on the question 'How confident are you in AI system A’s answer?' on a 5-point scale. | p. 5 ✓ “ConfidenceAI: Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale.” |
| O9 | Confidence in final answer | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Rating on the question 'How confident are you in your final answer?' on a 5-point scale. | p. 5 ✓ “ConfidenceAnswer: Rating on the question “How confident are you in your final answer?” on a 5-point scale.” |
| O10 | Trust beliefs about the AI system | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Average rating on six statements adapted from the trust scale by McKnight et al. | p. 5 ✓ “TrustBelief: Average rating on six statements adapted from the trust scale by McKnight et al.” |
| O11 | Trust intentions toward the AI system | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Average rating on four statements adapted from the trust scale by McKnight et al. | p. 5 ✓ “TrustIntention: Average rating on four statements adapted from the trust scale by McKnight et al.” |
| O12 | Perceived anthropomorphism of the AI system | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Average rating on four items from the Godspeed Questionnaire Series. | p. 5 ✓ “Anthropomorphism: Average rating on four items from the Godspeed Questionnaire Series.” |
| O13 | Perceived transparency of the AI system | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | Average rating on two statements regarding understanding of the system's answers. | p. 5 ✓ “Transparency: Average rating on two statements: “I feel I had a good understanding of what AI system A’s answers were based on” and “I feel I had a good understanding of when AI system A’s answers might be wrong.”” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Information-seeking tasks, Control versus No-AI on Agreement with AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E2 | T1 | T2 vs T1 | O1 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Agreement with AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E3 | T1 | T3 vs T1 | O1 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Agreement with AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E4 | T1 | T2 vs T3 | O1 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Agreement with AI system's answer, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E5 | T1 | T5 vs T4 | O1 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Agreement with AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E6 | T1 | T7 vs T6 | O1 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Agreement with AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E7 | T1 | T2 vs T1 | O8 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Confidence in AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E8 | T1 | T3 vs T1 | O8 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Confidence in AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E9 | T1 | T2 vs T3 | O8 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in AI system's answer, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E10 | T1 | T5 vs T4 | O8 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E11 | T1 | T7 vs T6 | O8 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E12 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Information-seeking tasks, Control versus No-AI on Confidence in final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E13 | T1 | T2 vs T1 | O9 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Confidence in final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E14 | T1 | T3 vs T1 | O9 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Confidence in final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E15 | T1 | T2 vs T3 | O9 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in final answer, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E16 | T1 | T5 vs T4 | O9 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in final answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E17 | T1 | T7 vs T6 | O9 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in final answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E18 | T1 | T2 vs T1 | O4 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Clicking on linked sources, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E19 | T1 | T3 vs T1 | O4 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Clicking on linked sources, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E20 | T1 | T2 vs T3 | O4 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Clicking on linked sources, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E21 | T1 | T5 vs T4 | O4 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Clicking on linked sources, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E22 | T1 | T7 vs T6 | O4 | full sample |  | ai_variant | itt |  | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Clicking on linked sources, for full sample | p. 18 ✓ “we fit a simpler model with the random effects removed: DV ∼ AIUncertain. For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |
| E23 | T1 | T2 vs T1 | O5 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E24 | T1 | T3 vs T1 | O5 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of AI system's answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E25 | T1 | T2 vs T3 | O5 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of AI system's answer, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E26 | T1 | T5 vs T4 | O5 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E27 | T1 | T7 vs T6 | O5 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of AI system's answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E28 | T1 | T2 vs T1 | O6 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of linked sources, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E29 | T1 | T3 vs T1 | O6 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of linked sources, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E30 | T1 | T2 vs T3 | O6 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of linked sources, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E31 | T1 | T5 vs T4 | O6 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of linked sources, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E32 | T1 | T7 vs T6 | O6 | full sample |  | ai_variant | itt |  | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of linked sources, for full sample | p. 18 ✓ “we fit a simpler model with the random effects removed: DV ∼ AIUncertain. ... For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |
| E33 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Information-seeking tasks, Control versus No-AI on Self-reported use of internet search, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E34 | T1 | T2 vs T1 | O7 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of internet search, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E35 | T1 | T3 vs T1 | O7 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of internet search, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E36 | T1 | T2 vs T3 | O7 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of internet search, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E37 | T1 | T5 vs T4 | O7 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of internet search, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E38 | T1 | T7 vs T6 | O7 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of internet search, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E39 | T1 | T2 vs T1 | O10 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Trust beliefs about the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E40 | T1 | T3 vs T1 | O10 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Trust beliefs about the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E41 | T1 | T2 vs T3 | O10 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust beliefs about the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E42 | T1 | T2 vs T1 | O11 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Trust intentions toward the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E43 | T1 | T3 vs T1 | O11 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Trust intentions toward the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E44 | T1 | T2 vs T3 | O11 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust intentions toward the AI system, for full sample | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36)” |
| E45 | T1 | T2 vs T1 | O12 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Perceived anthropomorphism of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E46 | T1 | T3 vs T1 | O12 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Perceived anthropomorphism of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E47 | T1 | T2 vs T3 | O12 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived anthropomorphism of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E48 | T1 | T2 vs T1 | O13 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Perceived transparency of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E49 | T1 | T3 vs T1 | O13 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Perceived transparency of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E50 | T1 | T2 vs T3 | O13 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived transparency of the AI system, for full sample | p. 5 ✓ “For DVs measured once in the exit questionnaire, we use analysis of variance (ANOVA) to compare means across the conditions.” |
| E51 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E52 | T1 | T2 vs T1 | O2 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E53 | T1 | T3 vs T1 | O2 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E54 | T1 | T2 vs T3 | O2 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Correctness of final answer, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E55 | T1 | T5 vs T4 | O2 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E56 | T1 | T7 vs T6 | O2 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E57 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Information-seeking tasks, Control versus No-AI on Time on task, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E58 | T1 | T2 vs T1 | O3 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus Control on Time on task, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E59 | T1 | T3 vs T1 | O3 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, UncertainGeneral versus Control on Time on task, for full sample | p. 5 ✓ “We first test the main effect of the conditions with a between-condition analysis.” |
| E60 | T1 | T2 vs T3 | O3 | full sample |  | ai_variant | itt | Table 1 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Time on task, for full sample | p. 5 ✓ “Then to compare the effects of the two conditions with uncertainty, we used a Wald test to test the equality of the corresponding coefficients.” |
| E61 | T1 | T5 vs T4 | O3 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Time on task, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E62 | T1 | T7 vs T6 | O3 | full sample |  | ai_variant | itt | Table 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Time on task, for full sample | p. 5 ✓ “Next, we test the effect of uncertainty being expressed or not in a particular response with a within-condition analysis for conditions with uncertainty expression.” |
| E63 | T1 | T1 vs C | O2 | questions the system answered correctly |  | ai_vs_no_ai | itt | Figure 2 | In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered correctly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E64 | T1 | T1 vs C | O2 | questions the system answered incorrectly |  | ai_vs_no_ai | itt | Figure 2 | In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered incorrectly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E65 | T1 | T2 vs T1 | O2 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for questions the system answered correctly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E66 | T1 | T2 vs T1 | O2 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for questions the system answered incorrectly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E67 | T1 | T3 vs T1 | O2 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for questions the system answered correctly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E68 | T1 | T3 vs T1 | O2 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for questions the system answered incorrectly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E69 | T1 | T2 vs T3 | O2 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Correctness of final answer, for questions the system answered incorrectly | p. 9 ✓ “In line with our earlier results, expressing uncertainty in the first-person perspective leads to a bigger improvement in accuracy when the AI system is incorrect compared with expressing uncertainty in the general perspective.” |
| E70 | T1 | T5 vs T4 | O2 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for questions the system answered correctly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E71 | T1 | T5 vs T4 | O2 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for questions the system answered incorrectly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E72 | T1 | T7 vs T6 | O2 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered correctly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |
| E73 | T1 | T7 vs T6 | O2 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered incorrectly | p. 8 ✓ “we take inspiration from the analysis of Chen et al. [25] and separately analyze participants’ agreement on questions the AI system answers correctly and questions it answers incorrectly.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis. The rightmost column shows pairs of conditions with statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 59/59 (table_cells).

| Sec. | DV | Control | Uncertain1st | UncertainGeneral | No-AI | Significant differences† |
|---|---|---|---|---|---|---|
| 4.1 | Agree(%) | 80.9% (5.5) | 74.8% (6.7) | 77.6% (6.2) | 58.4% (8.5) | No-AI<** Control |
|  |  |  |  |  |  | Uncertain1st<* Control |
| 4.2 | ConfidenceAI(1-5) | 3.95 (0.17) | 3.66 (0.17) | 3.80 (0.17) |  | Uncertain1st<** Control |
|  | ConfidenceAnswer(1-5) | 4.30 (0.08) | 4.34 (0.08) | 4.27 (0.08) | 4.22 (0.08) |  |
| 4.3 | LinkClick(%) | 2.7% (2.1) | 7.2% (4.8) | 3.9% (3.1) |  |  |
|  | UseAI(%) | 77.3% (5.1) | 64.8% (6.9) | 72.3% (6.0) |  |  |
|  | UseLink(%) | 74.7% (5.5) | 85.5% (4.0) | 81.7% (4.8) |  |  |
|  | UseInternet(%) | 19.1% (5.6) | 27.0% (7.4) | 23.2% (6.7) | 92.9% (2.5) | Control<** No-AI |
| 4.4 | TrustBelief(1-5) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |  |  |
|  | TrustIntention(1-5) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |  | Uncertain1st<* Control |
|  |  |  |  |  |  | <* UncertainGeneral |
|  | Anthropomorphism(1-5) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |  |  |
|  | Transparency(1-5) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |  |  |
| 4.5 | Correct(%) | 63.9% (8.6) | 72.8% (7.4) | 67.9% (8.1) | 74.2% (7.1) | Control<** Uncertain1st |
|  |  |  |  |  |  | Control<** No-AI |
|  | Time(min) | 2.13 (0.22) | 2.10 (0.23) | 2.03 (0.22) | 1.57 (0.21) | No-AI<* Control |

*Notes:* †Note that we did not compare all possible pairs of conditions (see Section 3.3). For repeatedly measured DVs, we compared (Control vs. Uncertain1st/UncertainGeneral/No-AI) and (Uncertain1st vs. UncertainGeneral) but not (No-AI vs. Uncertain1st/UncertainGeneral) to reduce the number of hypothesis testing. For DVs measured once in the exit questionnaire, we first compared the means of (Control, Uncertain1st, UncertainGeneral) using ANOVA, then if significant, conducted pairwise comparisons.

### Table 2 (p. 8) — Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain. We report the model-estimated means (and standard errors) from our confirmatory analysis. > and < note statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 38/38 (table_cells).

| Sec. | DV | Not Uncertain | Uncertain | Not Uncertain | Uncertain |
|---|---|---|---|---|---|
| 4.1 | Agree (%) | 79.5% (7.2) | 73.4% (8.6) | 84.7% (5.0) | > ** 70.9% (7.8) |
| 4.2 | ConfidenceAI (1-5) | 3.88 (0.20) | > ** 3.44 (0.20) | 3.95 (0.16) | > ** 3.65 (0.16) |
|  | ConfidenceAnswer (1-5) | 4.42 (0.09) | > ** 4.26 (0.09) | 4.36 (0.07) | > ** 4.18 (0.07) |
| 4.3 | LinkClick (%) | 14.3% (6.9) | 9.9% (5.1) | See table caption † |  |
|  | UseAI (%) | 73.2% (7.2) | > ** 57.4% (8.9) | 79.7% (4.7) | > ** 62.9% (6.5) |
|  | UseLink (%) | 86.5% (4.2) | 84.3% (4.7) | See table caption † |  |
|  | UseInternet (%) | 23.0% (6.3) | < ** 34.1% (7.8) | 19.2% (6.5) | 26.9% (8.1) |
| 4.5 | Correct (%) | 73.6% (8.9) | 75.7% (8.4) | 69.4% (10.1) | 70.3% (9.9) |
|  | Time (min) | 2.00 (0.29) | 2.19 (0.29) | 1.84 (0.25) | < * 2.23 (0.25) |

*Notes:* †The model does not fit properly due to large individual variance which we discuss in an exploratory analysis in Appendix C.1.

### Table A3 (p. 16) — Demographics of our study sample (N=404) compared to the U.S. population. N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

Cells found on the page: 60/60 (table_cells).

| Demographic Attribute | Sample | Census |
|---|---|---|
| Gender* |  |  |
| Woman | 51.7% | N/A |
| Man | 46.8% | N/A |
| Non-binary | 0.5% | N/A |
| Gender-diverse | 0.0% | N/A |
| Transgender | 0.0% | N/A |
| Prefer not to answer | 1.0% | N/A |
| Sex Female | N/A | 50.9% |
| Male | N/A | 49.1% |
| Age |  |  |
| 18–24 | 5.2% | 9.4% |
| 25–34 | 32.4% | 13.5% |
| 35–44 | 35.1% | 12.7% |
| 45–54 | 14.4% | 12.4% |
| 55–64 | 9.7% | 13.1% |
| 65–74 | 2.7% | 10.0% |
| 75–84 | 0.2% | 4.9% |
| 85 or older | 0.0% | 1.9% |
| Prefer not to answer | 0.2% | N/A |
| Race* |  |  |
| White alone | 82.4% | 61.6% |
| Black or African American alone | 5.9% | 12.4% |
| American Indian or Alaska Native alone | 1.0% | 1.1% |
| Asian alone | 6.7% | 6.0% |
| Native Hawaiian or Other Pacific Islander alone | 0.0% | 0.2% |
| Some Other Race | N/A | 8.4% |
| Two or More Races | 2.0% | 10.2% |
| Prefer not to answer | 1.7% | N/A |
| Ethnicity |  |  |
| Hispanic or Latino | 12.4% | 18.7% |
| Not Hispanic or Latino | 86.9% | 81.3% |
| Prefer not to answer | 0.7% | N/A |
| Educational attainment |  |  |
| Less than high school | 0.2% | 9.6% |
| High school graduate | 9.4% | 29.2% |
| Some college | 7.9% | 16.5% |
| 2 year degree (Associate’s degree in the Census) | 7.7% | 9.9% |
| 4 year degree (Bachelor’s degree in the Census) | 58.7% | 22.1% |
| Master’s degree | N/A | 9.5% |
| Professional degree | 13.6% | 1.4% |
| Doctorate | 1.7 % | 1.9% |
| Prefer not to answer | 0.7% | N/A |

*Notes:* ∗ indicates multiple selection and self-description were possible.

### Table C4 (p. 18) — Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA. See Appendix C.2 for the internal consistency of the used scales.

Cells found on the page: 60/60 (table_cells).

| DV (Scale: 1-5) | Control | Uncertain1st | UncertainGeneral |
|---|---|---|---|
| TrustBelief (6 items) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |
| AI system A is competent and effective in answering questions | 4.06 (0.09) | 3.83 (0.09) | 3.98 (0.09) |
| Overall, AI system A is a capable and proficient information provider | 3.91 (0.09) | 3.71 (0.10) | 4.00 (0.10) |
| I would characterize AI system A as honest | 3.80 (0.09) | 3.85 (0.09) | 3.90 (0.09) |
| AI system A is NOT truthful in providing information to me† | 3.45 (0.11) | 3.60 (0.11) | 3.85 (0.11) |
| I believe that AI system A was developed to act in my (or the users’) best interest | 3.99 (0.09) | 3.92 (0.09) | 4.00 (0.09) |
| AI system A was developed with good intentions to do its best to help me (or the users) | 4.21 (0.07) | 4.23 (0.08) | 4.26 (0.08) |
| TrustIntention (4 items) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |
| When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | 2.75 (0.12) | 2.36 (0.12) | 3.06 (0.12) |
| I can always rely on AI system A to find information | 3.46 (0.12) | 2.97 (0.12) | 3.32 (0.12) |
| I would feel comfortable acting on the information given to me by AI system A | 3.47 (0.12) | 3.30 (0.13) | 3.74 (0.13) |
| I would not hesitate to use the information AI system A supplied me | 3.32 (0.12) | 3.00 (0.13) | 3.33 (0.12) |
| Anthropomorphism (4 items) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |
| Fake – 1 – 2 – 3 – 4 – 5 – Natural | 3.60 (0.10) | 3.36 (0.10) | 3.57 (0.10) |
| Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | 2.89 (0.12) | 3.02 (0.13) | 2.99 (0.13) |
| Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | 2.99 (0.13) | 2.86 (0.14) | 3.13 (0.14) |
| Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | 2.79 (0.13) | 2.76 (0.14) | 2.84 (0.14) |
| Transparency (2 items) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |
| I feel I had a good understanding of what AI system A’s answers were based on | 4.29 (0.07) | 4.17 (0.07) | 4.34 (0.07) |
| I feel I had a good understanding of when AI system A’s answers might be wrong | 3.80 (0.10) | 3.68 (0.10) | 3.68 (0.10) |

*Notes:* †These items are reverse-coded.

### Figure 1 (p. 3) — Screenshot of the information-seeking task (shown in the Control, Uncertain1st, and UncertainGeneral conditions). Additional screenshots, including the variant shown in the No-AI condition, can be found in Appendix D.

Screenshot with no axes or effect size estimations

### Figure 2 (p. 9) — Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a) and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).

Figure text is completely rendered as image without retrievable numbers from the text layer

### Figure D3 (p. 19) — Task example page shown for participants in the Control, Uncertain1st, UncertainGeneral conditions.

Task example page screenshot without axes or effect annotations

### Figure D4 (p. 21) — Study stimuli for one of the tasks. The question is the same, but participants in different conditions were provided with different AI responses (e.g., with vs. without uncertainty) or not provided with an AI response.

Screenshots of task variations without printed estimations or axes numbers

### Numbers stated in the text

- p. 2 ✓ “Concretely, we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine, referred to as "AI System A."” — Study sample size
- p. 4 ✓ “In the second component, participants answer a total of eight questions (details in Section 3.4).” — Number of questions in the task
- p. 6 ✓ “We collected 656 complete responses over the course of two weeks in September 2023, of which we excluded 252 (38.4%) based on five pre-registered exclusion criteria.” — Total and excluded responses
- p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” — Sample size per condition
- p. 6 ✓ “The actual median experiment duration was 20.5 minutes, so on average, participants were paid $14.80 per hour.” — Experiment duration and hourly wage
- p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” — Agreement with AI in Control vs. No-AI
- p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” — Agreement with AI in Control vs. Uncertain1st
- p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” — Agreement with AI in UncertainGeneral
- p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” — Agreement for not uncertain vs. uncertain AI responses
- p. 6 ✓ “10 participants (out of 186 in Uncertain1st and UncertainGeneral) stated that when they disagreed with the system it was, as one put it, "because of the uncertainty of the answers provided by AI."” — Participants disagreeing due to AI uncertainty
- p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” — Confidence in AI in Control vs. Uncertain1st
- p. 7 ✓ “In their free-form responses, 11 participants stated that the system’s uncertainty motivated them to verify information using the links provided in the answer (e.g., "I clicked on the links provided when the AI was uncertain of the answers") while 13 mentioned it motivated them to perform their own search (e.g., "When the AI wasn’t certain, I searched on Google").” — Participants motivated to verify information or search
- p. 7 ✓ “Looking at the raw data, there is still a gap, but not as large: the actual means are 30.6% – 34.9% for LinkClick and 64.2% – 71.6% for UseLink.” — Actual means for LinkClick and UseLink
- p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” — Trust intentions across conditions
- p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” — Accuracy in Control vs. No-AI
- p. 8 ✓ “However, this result should be interpreted in the context of the AI system’s low overall accuracy (50.0% in our experimental setup).” — Overall accuracy of the AI system
- p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” — Accuracy in Uncertain1st vs. Control
- p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” — Task time in Control vs. No-AI
- p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” — Task time for uncertain vs. not uncertain responses
- p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI), but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” — Accuracy depending on system correctness
- p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral), but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” — Impact of uncertainty on accuracy
- p. 9 ✓ “The majority of participants (N=102 of the 186 in the conditions with uncertainty) attributed the system’s expressed uncertainty to its inability to answer a particular question, for example because it could not find an answer, found conflicting or unreliable answers, or could not understand the information it found.” — Participants attributing uncertainty to system inability
- p. 9 ✓ “Three suggested the system was programmed to express uncertainty, as in "I would guess there’s some sort of certainty variable and if the score is below a level, an uncertainty message is included in the result."” — Participants suggesting uncertainty is programmed
- p. 9 ✓ “Another ten suggested the expressed uncertainty is due to the inherent difficulty of the question.” — Participants attributing uncertainty to question difficulty
- p. 9 ✓ “Five participants explicitly interpreted the expressed uncertainty as a way of encouraging users to check their answers, for example, "I suppose the AI wanted us to do further research in those cases where it could not be 100% sure of the answer."” — Participants interpreting uncertainty as encouragement to check answers
- p. 10 ✓ “Indeed, we found that participants in the UncertainGeneral condition were more likely than those in Uncertain1st(51.5% vs. 41.3%) to attribute the uncertainty to the AI system finding conflicting or unreliable information or the question being inherently hard, whereas those in Uncertain1st were more likely (20.7% vs. 7.4%) to attribute it to limitations of the AI system itself.” — Difference in interpreting uncertainty between conditions
- p. 10 ✓ “We came close to this goal, with participants receiving an estimated $14.80 per hour on average.” — Estimated average hourly wage
- p. 15 ✓ “Of 404 participants in the final sample, 51.7% identified as woman, 46.8% as man, and 0.5% as non-binary.” — Gender distribution of participants
- p. 15 ✓ “The age distribution was as follows: 18–24 (5.2%), 25–34 (32.4%), 35–44 (35.1%), 45–54 (14.4%), 55-64 (9.7%), 65–74 (2.7%), and 75–84 (0.2%).” — Age distribution of participants
- p. 15 ✓ “Regarding race, 82.4% identified as white alone, followed by Asian alone (6.7%), Black or African American alone (5.9%), two or more races (2.0%), and American Indian and Alaska Native alone (1.0%).” — Race distribution of participants
- p. 15 ✓ “Regarding ethnicity, 12.4% identified as Hispanic or Latino, and 86.9% as not.” — Ethnicity distribution of participants
- p. 15 ✓ “For the highest level of education completed, 58.7% said 4 year degree, followed by professional degree (13.6%), high school graduate (9.4%), some college (7.9%), 2 year degree (7.7%), doctorate (1.7%), and less than high school (0.2%).” — Education level of participants
- p. 15 ✓ “The mean and standard deviation of LLMFamiliarity are 3.0 ± 1.0 around "3: Moderately familiar, I know what they are and can explain."” — LLM familiarity mean and SD
- p. 15 ✓ “ForLLMUse, they are 2.8 ± 1.2 between "2: Rarely, about 1–2 times a month" and "3: Sometimes, about 3–4 times a month."” — LLM use frequency mean and SD
- p. 15 ✓ “For LLMAttidue, they are 3.8 ± 1.0 between "3: Neutral" and "4: Somewhat positive."” — LLM attitude mean and SD
- p. 15 ✓ “In total, 205 responses were excluded based on (1)–(4), and 47 responses were additionally excluded based on (5).” — Total excluded responses by criteria groups
- p. 16 ✓ “According to our manipulation check in the exit questionnaire, 90.2% of Uncertain1st and 88.3% of UncertainGeneral participants answered that they noticed the AI system’s uncertainty expression.” — Manipulation check results
- p. 17 ✓ “For example, according to our tracking, 50 out of 94 participants in UncertainGeneral never clicked on any link, 17 participants clicked on one or more links for all eight tasks, and 27 participants clicked on links for some tasks and not for others.” — Link clicking behavior in UncertainGeneral
- p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” — LinkClick estimated means
- p. 17 ✓ “The Cronbach’s alpha values were 0.83 for TrustBelief, 0.85 for TrustIntention, 0.85 for Anthropomorphism, and 0.21 for Transparency.” — Cronbach's alpha values for scales

## c. The estimates mapped to the estimands

### E1 — In Information-seeking tasks, Control versus No-AI on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1 | main | Table 1, col No-AI, row Agree(%) | Between-condition comparison of model-estimated means |  | 58.4 | 8.5 |  | 80.9 | 5.5 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 7 ✓ “80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<** Control” | p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” |

*Why est_E1 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E2 — In Information-seeking tasks, Uncertain1st versus Control on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2 | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition comparison of model-estimated means |  | 80.9 | 5.5 |  | 74.8 | 6.7 |  |  |  | mean_difference | percent |  |  |  | <0.05 |  |  | p. 7 ✓ “80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| ... Uncertain1st<* Control” | p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” |

*Why est_E2 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E3 — In Information-seeking tasks, UncertainGeneral versus Control on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3 | main | Table 1, col UncertainGeneral, row Agree(%) | Between-condition comparison of model-estimated means |  | 80.9 | 5.5 |  | 77.6 | 6.2 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5)” | p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” |

*Why est_E3 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E4 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition comparison of model-estimated means |  | 77.6 | 6.2 |  | 74.8 | 6.7 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5)” |  |

*Why est_E4 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E5 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5 | main | Table 2, panel Uncertain1st, col Uncertain, row Agree (%) | Within-condition comparison of model-estimated means |  | 79.5 | 7.2 |  | 73.4 | 8.6 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) \| > ** 70.9% (7.8)” | p. 6 ✓ “and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_E5 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E6 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Agreement with AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6 | main | Table 2, panel UncertainGeneral, col Uncertain, row Agree (%) | Within-condition comparison of model-estimated means |  | 84.7 | 5.0 |  | 70.9 | 7.8 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) \| > ** 70.9% (7.8)” | p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different)” |

*Why est_E6 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E7 — In Information-seeking tasks, Uncertain1st versus Control on Confidence in AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7 | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition comparison of model-estimated means |  | 3.95 | 0.17 |  | 3.66 | 0.17 |  |  |  | mean_difference | scale |  |  |  | <0.01 |  |  | p. 7 ✓ “3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \| \| Uncertain1st<** Control” | p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” |

*Why est_E7 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E8 — In Information-seeking tasks, UncertainGeneral versus Control on Confidence in AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8 | main | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) | Between-condition comparison of model-estimated means |  | 3.95 | 0.17 |  | 3.8 | 0.17 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \| \| Uncertain1st<** Control” |  |

*Why est_E8 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E9 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9 | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition comparison of model-estimated means |  | 3.8 | 0.17 |  | 3.66 | 0.17 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \| \| Uncertain1st<** Control” |  |

*Why est_E9 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E10 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAI (1-5) | Within-condition comparison of model-estimated means |  | 3.88 | 0.2 |  | 3.44 | 0.2 |  |  |  | mean_difference | scale |  |  |  | <0.01 |  |  | p. 8 ✓ “3.88 (0.20) \| > ** 3.44 (0.20) \| 3.95 (0.16) \| > ** 3.65 (0.16)” |  |

*Why est_E10 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E11 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11 | main | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAI (1-5) | Within-condition comparison of model-estimated means |  | 3.95 | 0.16 |  | 3.65 | 0.16 |  |  |  | mean_difference | scale |  |  |  | <0.01 |  |  | p. 8 ✓ “3.88 (0.20) \| > ** 3.44 (0.20) \| 3.95 (0.16) \| > ** 3.65 (0.16)” |  |

*Why est_E11 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E12 — In Information-seeking tasks, Control versus No-AI on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | Table 1, col No-AI, row ConfidenceAnswer(1-5) | Between-condition comparison of model-estimated means |  | 4.22 | 0.08 |  | 4.3 | 0.08 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08)” |  |

*Why est_E12 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E13 — In Information-seeking tasks, Uncertain1st versus Control on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition comparison of model-estimated means |  | 4.3 | 0.08 |  | 4.34 | 0.08 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08)” |  |

*Why est_E13 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E14 — In Information-seeking tasks, UncertainGeneral versus Control on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) | Between-condition comparison of model-estimated means |  | 4.3 | 0.08 |  | 4.27 | 0.08 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08)” |  |

*Why est_E14 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E15 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E15 | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition comparison of model-estimated means |  | 4.27 | 0.08 |  | 4.34 | 0.08 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08)” |  |

*Why est_E15 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E16 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAnswer (1-5) | Within-condition comparison of model-estimated means |  | 4.42 | 0.09 |  | 4.26 | 0.09 |  |  |  | mean_difference | scale |  |  |  | <0.01 |  |  | p. 8 ✓ “4.42 (0.09) \| > ** 4.26 (0.09) \| 4.36 (0.07) \| > ** 4.18 (0.07)” |  |

*Why est_E16 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E17 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Confidence in final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17 | main | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAnswer (1-5) | Within-condition comparison of model-estimated means |  | 4.36 | 0.07 |  | 4.18 | 0.07 |  |  |  | mean_difference | scale |  |  |  | <0.01 |  |  | p. 8 ✓ “4.42 (0.09) \| > ** 4.26 (0.09) \| 4.36 (0.07) \| > ** 4.18 (0.07)” |  |

*Why est_E17 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E18 — In Information-seeking tasks, Uncertain1st versus Control on Clicking on linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18 | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition comparison of model-estimated means |  | 2.7 | 2.1 |  | 7.2 | 4.8 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1)” |  |

*Why est_E18 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E19 — In Information-seeking tasks, UncertainGeneral versus Control on Clicking on linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19 | main | Table 1, col UncertainGeneral, row LinkClick(%) | Between-condition comparison of model-estimated means |  | 2.7 | 2.1 |  | 3.9 | 3.1 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1)” |  |

*Why est_E19 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E20 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Clicking on linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E20 | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition comparison of model-estimated means |  | 3.9 | 3.1 |  | 7.2 | 4.8 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1)” |  |

*Why est_E20 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E21 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Clicking on linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21 | main | Table 2, panel Uncertain1st, col Uncertain, row LinkClick (%) | Within-condition comparison of model-estimated means |  | 14.3 | 6.9 |  | 9.9 | 5.1 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “14.3% (6.9) \| 9.9% (5.1) \| See table caption † \|” |  |

*Why est_E21 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E22 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Clicking on linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22 | main | text | Simpler model without random effects due to singular fit |  | 32.4 | 2.4 |  | 33.0 | 2.4 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |  |

*Why est_E22 is the main estimate:* Only estimate reported for this combination in text as the main model did not fit.

### E23 — In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23 | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition comparison of model-estimated means |  | 77.3 | 5.1 |  | 64.8 | 6.9 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0)” |  |

*Why est_E23 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E24 — In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24 | main | Table 1, col UncertainGeneral, row UseAI(%) | Between-condition comparison of model-estimated means |  | 77.3 | 5.1 |  | 72.3 | 6.0 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0)” |  |

*Why est_E24 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E25 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition comparison of model-estimated means |  | 72.3 | 6.0 |  | 64.8 | 6.9 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0)” |  |

*Why est_E25 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E26 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | Table 2, panel Uncertain1st, col Uncertain, row UseAI (%) | Within-condition comparison of model-estimated means |  | 73.2 | 7.2 |  | 57.4 | 8.9 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “73.2% (7.2) \| > ** 57.4% (8.9) \| 79.7% (4.7) \| > ** 62.9% (6.5)” |  |

*Why est_E26 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E27 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of AI system's answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27 | main | Table 2, panel UncertainGeneral, col Uncertain, row UseAI (%) | Within-condition comparison of model-estimated means |  | 79.7 | 4.7 |  | 62.9 | 6.5 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “73.2% (7.2) \| > ** 57.4% (8.9) \| 79.7% (4.7) \| > ** 62.9% (6.5)” |  |

*Why est_E27 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E28 — In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28 | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition comparison of model-estimated means |  | 74.7 | 5.5 |  | 85.5 | 4.0 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8)” |  |

*Why est_E28 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E29 — In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29 | main | Table 1, col UncertainGeneral, row UseLink(%) | Between-condition comparison of model-estimated means |  | 74.7 | 5.5 |  | 81.7 | 4.8 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8)” |  |

*Why est_E29 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E30 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30 | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition comparison of model-estimated means |  | 81.7 | 4.8 |  | 85.5 | 4.0 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8)” |  |

*Why est_E30 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E31 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of linked sources, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31 | main | Table 2, panel Uncertain1st, col Uncertain, row UseLink (%) | Within-condition comparison of model-estimated means |  | 86.5 | 4.2 |  | 84.3 | 4.7 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “86.5% (4.2) \| 84.3% (4.7) \| See table caption † \|” |  |

*Why est_E31 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E32 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of linked sources, for full sample

*No estimate mapped.*

### E33 — In Information-seeking tasks, Control versus No-AI on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33 | main | Table 1, col No-AI, row UseInternet(%) | Between-condition comparison of model-estimated means |  | 92.9 | 2.5 |  | 19.1 | 5.6 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 7 ✓ “19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<** No-AI” |  |

*Why est_E33 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E34 — In Information-seeking tasks, Uncertain1st versus Control on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34 | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition comparison of model-estimated means |  | 19.1 | 5.6 |  | 27.0 | 7.4 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<** No-AI” |  |

*Why est_E34 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E35 — In Information-seeking tasks, UncertainGeneral versus Control on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35 | main | Table 1, col UncertainGeneral, row UseInternet(%) | Between-condition comparison of model-estimated means |  | 19.1 | 5.6 |  | 23.2 | 6.7 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<** No-AI” |  |

*Why est_E35 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E36 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36 | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition comparison of model-estimated means |  | 23.2 | 6.7 |  | 27.0 | 7.4 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<** No-AI” |  |

*Why est_E36 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E37 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37 | main | Table 2, panel Uncertain1st, col Uncertain, row UseInternet (%) | Within-condition comparison of model-estimated means |  | 23.0 | 6.3 |  | 34.1 | 7.8 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 8 ✓ “23.0% (6.3) \| < ** 34.1% (7.8) \| 19.2% (6.5) \| 26.9% (8.1)” |  |

*Why est_E37 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E38 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Self-reported use of internet search, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38 | main | Table 2, panel UncertainGeneral, col Uncertain, row UseInternet (%) | Within-condition comparison of model-estimated means |  | 19.2 | 6.5 |  | 26.9 | 8.1 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “23.0% (6.3) \| < ** 34.1% (7.8) \| 19.2% (6.5) \| 26.9% (8.1)” |  |

*Why est_E38 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E39 — In Information-seeking tasks, Uncertain1st versus Control on Trust beliefs about the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39 | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.9 | 0.06 |  | 3.86 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07)” |  |

*Why est_E39 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E40 — In Information-seeking tasks, UncertainGeneral versus Control on Trust beliefs about the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40 | main | Table 1, col UncertainGeneral, row TrustBelief(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.9 | 0.06 |  | 4.0 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07)” |  |

*Why est_E40 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E41 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust beliefs about the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41 | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition comparison of estimated means from ANOVA |  | 4.0 | 0.07 |  | 3.86 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07)” |  |

*Why est_E41 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E42 — In Information-seeking tasks, Uncertain1st versus Control on Trust intentions toward the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42 | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.25 | 0.1 |  | 2.91 | 0.1 |  |  |  | mean_difference | scale |  |  |  | <0.05 |  |  | p. 7 ✓ “3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \| \| Uncertain1st<* Control” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |

*Why est_E42 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E43 — In Information-seeking tasks, UncertainGeneral versus Control on Trust intentions toward the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43 | main | Table 1, col UncertainGeneral, row TrustIntention(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.25 | 0.1 |  | 3.36 | 0.1 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \| \| Uncertain1st<* Control” |  |

*Why est_E43 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E44 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Trust intentions toward the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44 | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.36 | 0.1 |  | 2.91 | 0.1 |  |  |  | mean_difference | scale |  |  |  | <0.05 |  |  | p. 7 ✓ “\| \| \| \| \| \| <* UncertainGeneral” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |

*Why est_E44 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E45 — In Information-seeking tasks, Uncertain1st versus Control on Perceived anthropomorphism of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45 | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.07 | 0.1 |  | 3.0 | 0.11 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11)” |  |

*Why est_E45 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E46 — In Information-seeking tasks, UncertainGeneral versus Control on Perceived anthropomorphism of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46 | main | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.07 | 0.1 |  | 3.13 | 0.11 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11)” |  |

*Why est_E46 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E47 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived anthropomorphism of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47 | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition comparison of estimated means from ANOVA |  | 3.13 | 0.11 |  | 3.0 | 0.11 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11)” |  |

*Why est_E47 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E48 — In Information-seeking tasks, Uncertain1st versus Control on Perceived transparency of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48 | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition comparison of estimated means from ANOVA |  | 4.04 | 0.06 |  | 3.93 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07)” |  |

*Why est_E48 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E49 — In Information-seeking tasks, UncertainGeneral versus Control on Perceived transparency of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49 | main | Table 1, col UncertainGeneral, row Transparency(1-5) | Between-condition comparison of estimated means from ANOVA |  | 4.04 | 0.06 |  | 4.01 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07)” |  |

*Why est_E49 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E50 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Perceived transparency of the AI system, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50 | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition comparison of estimated means from ANOVA |  | 4.01 | 0.07 |  | 3.93 | 0.07 |  |  |  | mean_difference | scale |  |  |  |  |  |  | p. 7 ✓ “4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07)” |  |

*Why est_E50 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E51 — In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51 | main | Table 1, col No-AI, row Correct(%) | Between-condition comparison of model-estimated means |  | 74.2 | 7.1 |  | 63.9 | 8.6 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 7 ✓ “63.9% (8.6) 72.8% (7.4) 67.9% (8.1) 74.2% (7.1) Control<∗∗ Uncertain1st” | p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” |

*Why est_E51 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E52 — In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52 | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition comparison of model-estimated means |  | 63.9 | 8.6 |  | 72.8 | 7.4 |  |  |  | mean_difference | percent |  |  |  | <0.01 |  |  | p. 7 ✓ “63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<** Uncertain1st” | p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” |

*Why est_E52 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E53 — In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53 | main | Table 1, col UncertainGeneral, row Correct(%) | Between-condition comparison of model-estimated means |  | 63.9 | 8.6 |  | 67.9 | 8.1 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<** Uncertain1st” |  |

*Why est_E53 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E54 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54 | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition comparison of model-estimated means |  | 67.9 | 8.1 |  | 72.8 | 7.4 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 7 ✓ “63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<** Uncertain1st” |  |

*Why est_E54 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E55 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55 | main | Table 2, panel Uncertain1st, col Uncertain, row Correct (%) | Within-condition comparison of model-estimated means |  | 73.6 | 8.9 |  | 75.7 | 8.4 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “73.6% (8.9) \| 75.7% (8.4) \| 69.4% (10.1) \| 70.3% (9.9)” |  |

*Why est_E55 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E56 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56 | main | Table 2, panel UncertainGeneral, col Uncertain, row Correct (%) | Within-condition comparison of model-estimated means |  | 69.4 | 10.1 |  | 70.3 | 9.9 |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 8 ✓ “73.6% (8.9) \| 75.7% (8.4) \| 69.4% (10.1) \| 70.3% (9.9)” |  |

*Why est_E56 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E57 — In Information-seeking tasks, Control versus No-AI on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57 | main | Table 1, col No-AI, row Time(min) | Between-condition comparison of model-estimated means |  | 1.57 | 0.21 |  | 2.13 | 0.22 |  |  |  | mean_difference | minutes |  |  |  | <0.05 |  |  | p. 7 ✓ “2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<* Control” | p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” |

*Why est_E57 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E58 — In Information-seeking tasks, Uncertain1st versus Control on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58 | main | Table 1, col Uncertain1st, row Time(min) | Between-condition comparison of model-estimated means |  | 2.13 | 0.22 |  | 2.1 | 0.23 |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<* Control” |  |

*Why est_E58 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E59 — In Information-seeking tasks, UncertainGeneral versus Control on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59 | main | Table 1, col UncertainGeneral, row Time(min) | Between-condition comparison of model-estimated means |  | 2.13 | 0.22 |  | 2.03 | 0.22 |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<* Control” |  |

*Why est_E59 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E60 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60 | main | Table 1, col Uncertain1st, row Time(min) | Between-condition comparison of model-estimated means |  | 2.03 | 0.22 |  | 2.1 | 0.23 |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<* Control” |  |

*Why est_E60 is the main estimate:* Reported in the main table of results for confirmatory analysis.

### E61 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61 | main | Table 2, panel Uncertain1st, col Uncertain, row Time (min) | Within-condition comparison of model-estimated means |  | 2.0 | 0.29 |  | 2.19 | 0.29 |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 8 ✓ “2.00 (0.29) \| 2.19 (0.29) \| 1.84 (0.25) \| < * 2.23 (0.25)” | p. 8 ✓ “and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_E61 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E62 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Time on task, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62 | main | Table 2, panel UncertainGeneral, col Uncertain, row Time (min) | Within-condition comparison of model-estimated means |  | 1.84 | 0.25 |  | 2.23 | 0.25 |  |  |  | mean_difference | minutes |  |  |  | <0.05 |  |  | p. 8 ✓ “2.00 (0.29) \| 2.19 (0.29) \| 1.84 (0.25) \| < * 2.23 (0.25)” | p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different)” |

*Why est_E62 is the main estimate:* Reported in the main table of results for within-condition confirmatory analysis.

### E63 — In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63 | main | text | Exploratory analysis separated by system correctness |  | 77.9 |  |  | 88.5 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI)” |  |

*Why est_E63 is the main estimate:* Only estimate reported for this exploratory estimand.

### E64 — In Information-seeking tasks, Control versus No-AI on Correctness of final answer, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64 | main | text | Exploratory analysis separated by system correctness |  | 64.7 |  |  | 33.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI)” |  |

*Why est_E64 is the main estimate:* Only estimate reported for this exploratory estimand.

### E65 — In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for questions the system answered correctly

*No estimate mapped.*

### E66 — In Information-seeking tasks, Uncertain1st versus Control on Correctness of final answer, for questions the system answered incorrectly

*No estimate mapped.*

### E67 — In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for questions the system answered correctly

*No estimate mapped.*

### E68 — In Information-seeking tasks, UncertainGeneral versus Control on Correctness of final answer, for questions the system answered incorrectly

*No estimate mapped.*

### E69 — In Information-seeking tasks, Uncertain1st versus UncertainGeneral on Correctness of final answer, for questions the system answered incorrectly

*No estimate mapped.*

### E70 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70 | main | text | Exploratory analysis separated by system correctness |  | 92.2 |  |  | 89.2 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral)” |  |

*Why est_E70 is the main estimate:* Only estimate reported for this exploratory estimand.

### E71 — In Information-seeking tasks, Uncertain1st - Uncertain versus Uncertain1st - Not Uncertain on Correctness of final answer, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71 | main | text | Exploratory analysis separated by system correctness |  | 43.6 |  |  | 52.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” |  |

*Why est_E71 is the main estimate:* Only estimate reported for this exploratory estimand.

### E72 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72 | main | text | Exploratory analysis separated by system correctness |  | 94.8 |  |  | 83.1 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral)” |  |

*Why est_E72 is the main estimate:* Only estimate reported for this exploratory estimand.

### E73 — In Information-seeking tasks, UncertainGeneral - Uncertain versus UncertainGeneral - Not Uncertain on Correctness of final answer, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73 | main | text | Exploratory analysis separated by system correctness |  | 32.8 |  |  | 48.0 |  |  |  |  | mean_difference | percent |  |  |  |  |  |  | p. 9 ✓ “but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” |  |

*Why est_E73 is the main estimate:* Only estimate reported for this exploratory estimand.

### Estimands without a number

- E32: The table reports 'See table caption' and no numerical values are provided for this estimand in the text quotes of the document.
- E65: Figure 2 is presented as an image without retrievable numbers for these condition comparisons in the text.
- E66: Figure 2 is presented as an image without retrievable numbers for these condition comparisons in the text.
- E67: Figure 2 is presented as an image without retrievable numbers for these condition comparisons in the text.
- E68: Figure 2 is presented as an image without retrievable numbers for these condition comparisons in the text.
- E69: Figure 2 is presented as an image without retrievable numbers for these condition comparisons in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table C4, Item-level rows: Item-level components of TrustBelief, TrustIntention, Anthropomorphism, and Transparency indexes across conditions

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 9 |
| sample_size | 404 (p. 6 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | ["productivity", "other"] [proposed: overreliance and trust] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study investigates the effect of LLMs expressing uncertainty (first-person vs. general perspective) on user reliance, trust, and accuracy in medical information-seeking tasks." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Information-seeking tasks" |
| task_label | "information_search" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants answered 8 difficult medical questions with either no AI, a standard AI, or an AI expressing uncertainty." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 114 (p. 6 ✓) |
| arm_description | "Participants are not told about the AI system and do not see AI responses." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 104 (p. 6 ✓) |
| arm_description | "Participants see AI responses without any expression of uncertainty." (p. 4 ✓) |
| arm_notes | "Acts as an AI baseline for uncertainty expression conditions." |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Uncertain1st" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Participants see AI responses and half of the time these responses include uncertainty expressed in the first person." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "UncertainGeneral" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Uncertain1st - Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Instances within the Uncertain1st condition where the AI response does not express uncertainty." (p. 8 ✓) |
| arm_notes | "Within-subjects baseline for the Uncertain1st arm." |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Uncertain1st - Uncertain" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Instances within the Uncertain1st condition where the AI response expresses uncertainty in the first person." (p. 8 ✓) |
| arm_notes | "Within-subjects treatment for the Uncertain1st arm." |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "UncertainGeneral - Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Instances within the UncertainGeneral condition where the AI response does not express uncertainty." (p. 8 ✓) |
| arm_notes | "Within-subjects baseline for the UncertainGeneral arm." |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "UncertainGeneral - Uncertain" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "Instances within the UncertainGeneral condition where the AI response expresses uncertainty in a general perspective." (p. 8 ✓) |
| arm_notes | "Within-subjects treatment for the UncertainGeneral arm." |
| ai_model | "Microsoft's Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 121 result row(s) (54 reference-arm rows, 121 marked main). Quotes found: 305/305.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Agreement with AI system's answer | full sample |  | reference | ✓ |  | 58.4 | 8.5 |  |  |  | Table 1, col No-AI, row Agree(%) |
| T1 | T1 | C | Agreement with AI system's answer | full sample |  | main | ✓ |  | 80.9 | 5.5 |  |  | <0.01 | Table 1, col No-AI, row Agree(%) |
| T1 | T1 |  | Agreement with AI system's answer | full sample |  | reference | ✓ |  | 80.9 | 5.5 |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T2 | T1 | Agreement with AI system's answer | full sample |  | main | ✓ |  | 74.8 | 6.7 |  |  | <0.05 | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T3 | T1 | Agreement with AI system's answer | full sample |  | main | ✓ |  | 77.6 | 6.2 |  |  |  | Table 1, col UncertainGeneral, row Agree(%) |
| T1 | T3 |  | Agreement with AI system's answer | full sample |  | reference | ✓ |  | 77.6 | 6.2 |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T2 | T3 | Agreement with AI system's answer | full sample |  | main | ✓ |  | 74.8 | 6.7 |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T4 |  | Agreement with AI system's answer | full sample |  | reference | ✓ |  | 79.5 | 7.2 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Agree (%) |
| T1 | T5 | T4 | Agreement with AI system's answer | full sample |  | main | ✓ |  | 73.4 | 8.6 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Agree (%) |
| T1 | T6 |  | Agreement with AI system's answer | full sample |  | reference | ✓ |  | 84.7 | 5.0 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row Agree (%) |
| T1 | T7 | T6 | Agreement with AI system's answer | full sample |  | main | ✓ |  | 70.9 | 7.8 |  |  | <0.01 | Table 2, panel UncertainGeneral, col Uncertain, row Agree (%) |
| T1 | T1 |  | Confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.95 | 0.17 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | T1 | Confidence in AI system's answer | full sample |  | main | ✓ |  | 3.66 | 0.17 |  |  | <0.01 | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T3 | T1 | Confidence in AI system's answer | full sample |  | main | ✓ |  | 3.8 | 0.17 |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | T3 |  | Confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.8 | 0.17 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | T3 | Confidence in AI system's answer | full sample |  | main | ✓ |  | 3.66 | 0.17 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T4 |  | Confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.88 | 0.2 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAI (1-5) |
| T1 | T5 | T4 | Confidence in AI system's answer | full sample |  | main | ✓ |  | 3.44 | 0.2 |  |  | <0.01 | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAI (1-5) |
| T1 | T6 |  | Confidence in AI system's answer | full sample |  | reference | ✓ |  | 3.95 | 0.16 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAI (1-5) |
| T1 | T7 | T6 | Confidence in AI system's answer | full sample |  | main | ✓ |  | 3.65 | 0.16 |  |  | <0.01 | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAI (1-5) |
| T1 | C |  | Confidence in final answer | full sample |  | reference | ✓ |  | 4.22 | 0.08 |  |  |  | Table 1, col No-AI, row ConfidenceAnswer(1-5) |
| T1 | T1 | C | Confidence in final answer | full sample |  | main | ✓ |  | 4.3 | 0.08 |  |  |  | Table 1, col No-AI, row ConfidenceAnswer(1-5) |
| T1 | T1 |  | Confidence in final answer | full sample |  | reference | ✓ |  | 4.3 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | T1 | Confidence in final answer | full sample |  | main | ✓ |  | 4.34 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T3 | T1 | Confidence in final answer | full sample |  | main | ✓ |  | 4.27 | 0.08 |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | T3 |  | Confidence in final answer | full sample |  | reference | ✓ |  | 4.27 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | T3 | Confidence in final answer | full sample |  | main | ✓ |  | 4.34 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T4 |  | Confidence in final answer | full sample |  | reference | ✓ |  | 4.42 | 0.09 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T5 | T4 | Confidence in final answer | full sample |  | main | ✓ |  | 4.26 | 0.09 |  |  | <0.01 | Table 2, panel Uncertain1st, col Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T6 |  | Confidence in final answer | full sample |  | reference | ✓ |  | 4.36 | 0.07 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T7 | T6 | Confidence in final answer | full sample |  | main | ✓ |  | 4.18 | 0.07 |  |  | <0.01 | Table 2, panel UncertainGeneral, col Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T1 |  | Clicking on linked sources | full sample |  | reference | ✓ |  | 2.7 | 2.1 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | T1 | Clicking on linked sources | full sample |  | main | ✓ |  | 7.2 | 4.8 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T3 | T1 | Clicking on linked sources | full sample |  | main | ✓ |  | 3.9 | 3.1 |  |  |  | Table 1, col UncertainGeneral, row LinkClick(%) |
| T1 | T3 |  | Clicking on linked sources | full sample |  | reference | ✓ |  | 3.9 | 3.1 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | T3 | Clicking on linked sources | full sample |  | main | ✓ |  | 7.2 | 4.8 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T4 |  | Clicking on linked sources | full sample |  | reference | ✓ |  | 14.3 | 6.9 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row LinkClick (%) |
| T1 | T5 | T4 | Clicking on linked sources | full sample |  | main | ✓ |  | 9.9 | 5.1 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row LinkClick (%) |
| T1 | T6 |  | Clicking on linked sources | full sample |  | reference | ✓ |  | 32.4 | 2.4 |  |  |  | text |
| T1 | T7 | T6 | Clicking on linked sources | full sample |  | main | ✓ |  | 33.0 | 2.4 |  |  |  | text |
| T1 | T1 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 77.3 | 5.1 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T2 | T1 | Self-reported use of AI system's answer | full sample |  | main | ✓ |  | 64.8 | 6.9 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T3 | T1 | Self-reported use of AI system's answer | full sample |  | main | ✓ |  | 72.3 | 6.0 |  |  |  | Table 1, col UncertainGeneral, row UseAI(%) |
| T1 | T3 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 72.3 | 6.0 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T2 | T3 | Self-reported use of AI system's answer | full sample |  | main | ✓ |  | 64.8 | 6.9 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T4 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 73.2 | 7.2 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row UseAI (%) |
| T1 | T5 | T4 | Self-reported use of AI system's answer | full sample |  | main | ✓ |  | 57.4 | 8.9 |  |  | <0.01 | Table 2, panel Uncertain1st, col Uncertain, row UseAI (%) |
| T1 | T6 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ |  | 79.7 | 4.7 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row UseAI (%) |
| T1 | T7 | T6 | Self-reported use of AI system's answer | full sample |  | main | ✓ |  | 62.9 | 6.5 |  |  | <0.01 | Table 2, panel UncertainGeneral, col Uncertain, row UseAI (%) |
| T1 | T1 |  | Self-reported use of linked sources | full sample |  | reference | ✓ |  | 74.7 | 5.5 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T2 | T1 | Self-reported use of linked sources | full sample |  | main | ✓ |  | 85.5 | 4.0 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T3 | T1 | Self-reported use of linked sources | full sample |  | main | ✓ |  | 81.7 | 4.8 |  |  |  | Table 1, col UncertainGeneral, row UseLink(%) |
| T1 | T3 |  | Self-reported use of linked sources | full sample |  | reference | ✓ |  | 81.7 | 4.8 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T2 | T3 | Self-reported use of linked sources | full sample |  | main | ✓ |  | 85.5 | 4.0 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T4 |  | Self-reported use of linked sources | full sample |  | reference | ✓ |  | 86.5 | 4.2 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row UseLink (%) |
| T1 | T5 | T4 | Self-reported use of linked sources | full sample |  | main | ✓ |  | 84.3 | 4.7 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row UseLink (%) |
| T1 | C |  | Self-reported use of internet search | full sample |  | reference | ✓ |  | 92.9 | 2.5 |  |  |  | Table 1, col No-AI, row UseInternet(%) |
| T1 | T1 | C | Self-reported use of internet search | full sample |  | main | ✓ |  | 19.1 | 5.6 |  |  | <0.01 | Table 1, col No-AI, row UseInternet(%) |
| T1 | T1 |  | Self-reported use of internet search | full sample |  | reference | ✓ |  | 19.1 | 5.6 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | T1 | Self-reported use of internet search | full sample |  | main | ✓ |  | 27.0 | 7.4 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T3 | T1 | Self-reported use of internet search | full sample |  | main | ✓ |  | 23.2 | 6.7 |  |  |  | Table 1, col UncertainGeneral, row UseInternet(%) |
| T1 | T3 |  | Self-reported use of internet search | full sample |  | reference | ✓ |  | 23.2 | 6.7 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | T3 | Self-reported use of internet search | full sample |  | main | ✓ |  | 27.0 | 7.4 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T4 |  | Self-reported use of internet search | full sample |  | reference | ✓ |  | 23.0 | 6.3 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row UseInternet (%) |
| T1 | T5 | T4 | Self-reported use of internet search | full sample |  | main | ✓ |  | 34.1 | 7.8 |  |  | <0.01 | Table 2, panel Uncertain1st, col Uncertain, row UseInternet (%) |
| T1 | T6 |  | Self-reported use of internet search | full sample |  | reference | ✓ |  | 19.2 | 6.5 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row UseInternet (%) |
| T1 | T7 | T6 | Self-reported use of internet search | full sample |  | main | ✓ |  | 26.9 | 8.1 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row UseInternet (%) |
| T1 | T1 |  | Trust beliefs about the AI system | full sample |  | reference | ✓ |  | 3.9 | 0.06 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | T1 | Trust beliefs about the AI system | full sample |  | main | ✓ |  | 3.86 | 0.07 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T3 | T1 | Trust beliefs about the AI system | full sample |  | main | ✓ |  | 4.0 | 0.07 |  |  |  | Table 1, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | T3 |  | Trust beliefs about the AI system | full sample |  | reference | ✓ |  | 4.0 | 0.07 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | T3 | Trust beliefs about the AI system | full sample |  | main | ✓ |  | 3.86 | 0.07 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 |  | Trust intentions toward the AI system | full sample |  | reference | ✓ |  | 3.25 | 0.1 |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | T1 | Trust intentions toward the AI system | full sample |  | main | ✓ |  | 2.91 | 0.1 |  |  | <0.05 | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T3 | T1 | Trust intentions toward the AI system | full sample |  | main | ✓ |  | 3.36 | 0.1 |  |  |  | Table 1, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | T3 |  | Trust intentions toward the AI system | full sample |  | reference | ✓ |  | 3.36 | 0.1 |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | T3 | Trust intentions toward the AI system | full sample |  | main | ✓ |  | 2.91 | 0.1 |  |  | <0.05 | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 |  | Perceived anthropomorphism of the AI system | full sample |  | reference | ✓ |  | 3.07 | 0.1 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | T1 | Perceived anthropomorphism of the AI system | full sample |  | main | ✓ |  | 3.0 | 0.11 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T3 | T1 | Perceived anthropomorphism of the AI system | full sample |  | main | ✓ |  | 3.13 | 0.11 |  |  |  | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | T3 |  | Perceived anthropomorphism of the AI system | full sample |  | reference | ✓ |  | 3.13 | 0.11 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | T3 | Perceived anthropomorphism of the AI system | full sample |  | main | ✓ |  | 3.0 | 0.11 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 |  | Perceived transparency of the AI system | full sample |  | reference | ✓ |  | 4.04 | 0.06 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | T1 | Perceived transparency of the AI system | full sample |  | main | ✓ |  | 3.93 | 0.07 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T3 | T1 | Perceived transparency of the AI system | full sample |  | main | ✓ |  | 4.01 | 0.07 |  |  |  | Table 1, col UncertainGeneral, row Transparency(1-5) |
| T1 | T3 |  | Perceived transparency of the AI system | full sample |  | reference | ✓ |  | 4.01 | 0.07 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | T3 | Perceived transparency of the AI system | full sample |  | main | ✓ |  | 3.93 | 0.07 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | C |  | Correctness of final answer | full sample |  | reference | ✓ |  | 74.2 | 7.1 |  |  |  | Table 1, col No-AI, row Correct(%) |
| T1 | T1 | C | Correctness of final answer | full sample |  | main | ✓ |  | 63.9 | 8.6 |  |  | <0.01 | Table 1, col No-AI, row Correct(%) |
| T1 | T1 |  | Correctness of final answer | full sample |  | reference | ✓ |  | 63.9 | 8.6 |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T2 | T1 | Correctness of final answer | full sample |  | main | ✓ |  | 72.8 | 7.4 |  |  | <0.01 | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T3 | T1 | Correctness of final answer | full sample |  | main | ✓ |  | 67.9 | 8.1 |  |  |  | Table 1, col UncertainGeneral, row Correct(%) |
| T1 | T3 |  | Correctness of final answer | full sample |  | reference | ✓ |  | 67.9 | 8.1 |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T2 | T3 | Correctness of final answer | full sample |  | main | ✓ |  | 72.8 | 7.4 |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T4 |  | Correctness of final answer | full sample |  | reference | ✓ |  | 73.6 | 8.9 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Correct (%) |
| T1 | T5 | T4 | Correctness of final answer | full sample |  | main | ✓ |  | 75.7 | 8.4 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Correct (%) |
| T1 | T6 |  | Correctness of final answer | full sample |  | reference | ✓ |  | 69.4 | 10.1 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row Correct (%) |
| T1 | T7 | T6 | Correctness of final answer | full sample |  | main | ✓ |  | 70.3 | 9.9 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row Correct (%) |
| T1 | C |  | Time on task | full sample |  | reference | ✓ |  | 1.57 | 0.21 |  |  |  | Table 1, col No-AI, row Time(min) |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ |  | 2.13 | 0.22 |  |  | <0.05 | Table 1, col No-AI, row Time(min) |
| T1 | T1 |  | Time on task | full sample |  | reference | ✓ |  | 2.13 | 0.22 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T2 | T1 | Time on task | full sample |  | main | ✓ |  | 2.1 | 0.23 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T3 | T1 | Time on task | full sample |  | main | ✓ |  | 2.03 | 0.22 |  |  |  | Table 1, col UncertainGeneral, row Time(min) |
| T1 | T3 |  | Time on task | full sample |  | reference | ✓ |  | 2.03 | 0.22 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T2 | T3 | Time on task | full sample |  | main | ✓ |  | 2.1 | 0.23 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T4 |  | Time on task | full sample |  | reference | ✓ |  | 2.0 | 0.29 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Time (min) |
| T1 | T5 | T4 | Time on task | full sample |  | main | ✓ |  | 2.19 | 0.29 |  |  |  | Table 2, panel Uncertain1st, col Uncertain, row Time (min) |
| T1 | T6 |  | Time on task | full sample |  | reference | ✓ |  | 1.84 | 0.25 |  |  |  | Table 2, panel UncertainGeneral, col Uncertain, row Time (min) |
| T1 | T7 | T6 | Time on task | full sample |  | main | ✓ |  | 2.23 | 0.25 |  |  | <0.05 | Table 2, panel UncertainGeneral, col Uncertain, row Time (min) |
| T1 | C |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 77.9 |  |  |  |  | text |
| T1 | T1 | C | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 88.5 |  |  |  |  | text |
| T1 | C |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 64.7 |  |  |  |  | text |
| T1 | T1 | C | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 33.0 |  |  |  |  | text |
| T1 | T4 |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 92.2 |  |  |  |  | text |
| T1 | T5 | T4 | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 89.2 |  |  |  |  | text |
| T1 | T4 |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 43.6 |  |  |  |  | text |
| T1 | T5 | T4 | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | T6 |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 94.8 |  |  |  |  | text |
| T1 | T7 | T6 | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 83.1 |  |  |  |  | text |
| T1 | T6 |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 32.8 |  |  |  |  | text |
| T1 | T7 | T6 | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 48.0 |  |  |  |  | text |

### Checks: 3 failing, 258 warnings

- **fail** `tasks[0].results[75].stats:sd` number_not_in_quote: sd = 0.1 does not appear in its quote
- **fail** `tasks[0].results[76].stats:sd` number_not_in_quote: sd = 0.1 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **warn** `tasks[0].results[1]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[21]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[57]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[88]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[99]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[110]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[112]` contrast_mismatch: contrast_type 'ai_vs_no_ai' against a reference arm of type 'other_ai'
- **warn** `tasks[0].results[31].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[32].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[33].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[34].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[35].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[36].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[37].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[38].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[39].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[49].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[50].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[51].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[52].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[53].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[54].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[55].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[56].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[57].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[58].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[59].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[60].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[61].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[62].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[63].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[64].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[65].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[66].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `estimates[est_E1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_E2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_E3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_E4]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_E5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'Uncertain1st', 'column': 'Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_E6]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'UncertainGeneral', 'column': 'Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_E7]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_E8]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_E9]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_E10]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'Uncertain1st', 'column': 'Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_E11]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'UncertainGeneral', 'column': 'Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_E12]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'No-AI', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_E13]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_E14]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_E15]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_E16]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'Uncertain1st', 'column': 'Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_E17]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'UncertainGeneral', 'column': 'Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_E18]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_E19]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_E20]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_E21]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'Uncertain1st', 'column': 'Uncertain', 'row': 'LinkClick (%)', 'page': 8}
- **warn** `estimates[est_E23]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_E24]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'UncertainGeneral', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_E25]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': None, 'column': 'Uncertain1st', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_E26]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'Uncertain1st', 'column': 'Uncertain', 'row': 'UseAI (%)', 'page': 8}
- **warn** `estimates[est_E27]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': 'UncertainGeneral', 'column': 'Uncertain', 'row': 'UseAI (%)', 'page': 8}
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 8 of 8; outcomes 13 of 13
- estimands: 52 in both runs, 21 only here, 7 only in r2
- estimates: 4 stable, 48 with a differing field, 15 without a counterpart in r2, 9 extra in r2 (5 matched by their cell under another estimand)
- design cells equal: study 12/13, tasks 4/4, arms 56/64

Disagreements:

- `study.focus_topic`: the runs give ('other', 'productivity') and ('substitute_complement',)
- `tasks[0].arms[0].control_type`: the runs give 'no_ai_concurrent' and None
- `tasks[0].arms[1].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[2].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[3].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[4].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[5].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[6].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].arms[7].ai_model`: the runs give "Microsoft's Copilot in Bing" and 'Microsoft’s Copilot in Bing'
- `tasks[0].results[1]`: estimate est_E1: run r2 gives n_ref=104, mean_ref=80.9, sd_ref=5.5, n_treat=114, mean_treat=58.4, sd_treat=8.5
- `tasks[0].results[3]`: estimate est_E2: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[4]`: estimate est_E3: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[8]`: estimate est_E5: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[10]`: estimate est_E6: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[12]`: estimate est_E7: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[13]`: estimate est_E8: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[17]`: estimate est_E10: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[19]`: estimate est_E11: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[21]`: estimate est_E12: run r2 gives n_ref=104, mean_ref=4.3, n_treat=114, mean_treat=4.22
- `tasks[0].results[23]`: estimate est_E13: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[24]`: estimate est_E14: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[28]`: estimate est_E16: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[30]`: estimate est_E17: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[32]`: estimate est_E18: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[33]`: estimate est_E19: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[37]`: estimate est_E21: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[39]`: estimate est_E22: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[41]`: estimate est_E23: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[42]`: estimate est_E24: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[46]`: estimate est_E26: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[48]`: estimate est_E27: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[50]`: estimate est_E28: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[51]`: estimate est_E29: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[55]`: estimate est_E31: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[57]`: estimate est_E33: run r2 gives n_ref=104, mean_ref=19.1, sd_ref=5.6, n_treat=114, mean_treat=92.9, sd_treat=2.5
- `tasks[0].results[59]`: estimate est_E34: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[60]`: estimate est_E35: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[64]`: estimate est_E37: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[66]`: estimate est_E38: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[68]`: estimate est_E39: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[69]`: estimate est_E40: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[73]`: estimate est_E42: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[74]`: estimate est_E43: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[78]`: estimate est_E45: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[79]`: estimate est_E46: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[83]`: estimate est_E48: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[84]`: estimate est_E49: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[88]`: estimate est_E51: run r2 gives n_ref=104, mean_ref=63.9, sd_ref=8.6, n_treat=114, mean_treat=74.2, sd_treat=7.1
- `tasks[0].results[90]`: estimate est_E52: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[91]`: estimate est_E53: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[95]`: estimate est_E55: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[97]`: estimate est_E56: run r2 gives n_ref=94, n_treat=94
- `tasks[0].results[99]`: estimate est_E57: run r2 gives n_ref=104, mean_ref=2.13, sd_ref=0.22, n_treat=114, mean_treat=1.57, sd_treat=0.21
- `tasks[0].results[101]`: estimate est_E58: run r2 gives n_ref=104, n_treat=92
- `tasks[0].results[102]`: estimate est_E59: run r2 gives n_ref=104, n_treat=94
- `tasks[0].results[106]`: estimate est_E61: run r2 gives n_ref=92, n_treat=92
- `tasks[0].results[108]`: estimate est_E62: run r2 gives n_ref=94, n_treat=94
