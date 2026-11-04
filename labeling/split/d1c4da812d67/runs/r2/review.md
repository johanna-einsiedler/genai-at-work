# Split extraction, a trial — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Four passes run 2026-11-04 01:11 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 61,166 input and 12,981 output tokens, about $0.28. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Medical information-seeking task | Participants completed 8 information-seeking tasks to determine the correct yes-or-no answer to factual medical questions, with or without access to responses from a fictional LLM-infused search engine. | 404 U.S.-based MTurk workers | p. 4 ✓ “Participants complete a set of information-seeking tasks. Each task involves determining the correct yes-or-no answer to a challenging, factual question in the medical domain with or without access to responses from a fictional LLM-infused search engine, “AI system A.”” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control | AI responses without any expression of uncertainty | U.S.-based MTurk workers | 104 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Control: Participants see AI responses without any expression of uncertainty.” |
| T1 | T1 |  |  | Uncertain1st | AI responses, half of which include uncertainty expressed in the first person | U.S.-based MTurk workers | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st...” | p. 4 ✓ “Uncertain1st: Participants see AI responses and half of the time these responses include uncertainty expressed in the first person, with personal pronouns” |
| T2 | T1 |  |  | UncertainGeneral | AI responses, half of which include uncertainty expressed in a general perspective | U.S.-based MTurk workers | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral...” | p. 4 ✓ “UncertainGeneral: Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective, without personal pronouns” |
| T3 | T1 |  |  | No-AI | No access to the AI system | U.S.-based MTurk workers | 114 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “No-AI: Participants are not told about the AI system and do not see AI responses.” |
| T4 | T1 | yes | other_ai | Uncertain1st Not Uncertain | Instances with AI answers that are not uncertain within the Uncertain1st condition | Participants in the Uncertain1st condition | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st...” | p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” |
| T5 | T1 |  |  | Uncertain1st Uncertain | Instances with AI answers that are uncertain within the Uncertain1st condition | Participants in the Uncertain1st condition | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st...” | p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” |
| T6 | T1 | yes | other_ai | UncertainGeneral Not Uncertain | Instances with AI answers that are not uncertain within the UncertainGeneral condition | Participants in the UncertainGeneral condition | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral...” | p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” |
| T7 | T1 |  |  | UncertainGeneral Uncertain | Instances with AI answers that are uncertain within the UncertainGeneral condition | Participants in the UncertainGeneral condition | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral...” | p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Agreement with the AI system's answer | % | neutral | behaviour |  | adoption_usage | worker | TRUE if the participant’s final answer is the same as the AI system’s answer | p. 5 ✓ “Agree: TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise.” |
| O2 | Confidence in AI system's answer | 1-5 | up | subjective |  | secondary_outcome | worker | Self-reported rating on a 5-point scale | p. 5 ✓ “ConfidenceAI: Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale.” |
| O3 | Confidence in own final answer | 1-5 | up | subjective |  | secondary_outcome | worker | Self-reported rating on a 5-point scale | p. 5 ✓ “ConfidenceAnswer: Rating on the question “How confident are you in your final answer?” on a 5-point scale.” |
| O4 | Clicked on links in AI answer | % | up | behaviour |  | adoption_usage | worker | Behavioral tracking of link clicks | p. 5 ✓ “LinkClick: TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise.” |
| O5 | Final answer based on AI system's answer | % | neutral | behaviour |  | adoption_usage | worker | Self-reported selection from a list of resources | p. 5 ✓ “UseAI: TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise.” |
| O6 | Final answer based on linked sources | % | up | behaviour |  | adoption_usage | worker | Self-reported selection from a list of resources | p. 5 ✓ “UseLink: TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise.” |
| O7 | Final answer based on own Internet search | % | up | behaviour |  | adoption_usage | worker | Self-reported selection from a list of resources | p. 5 ✓ “UseInternet: TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise.” |
| O8 | Trust beliefs in AI system | 1-5 | up | subjective |  | secondary_outcome | worker | Average of 6 self-reported items on a 5-point scale | p. 5 ✓ “TrustBelief: Average rating on six statements adapted from the trust scale by McKnight et al.” |
| O9 | Trust intentions toward AI system | 1-5 | up | subjective |  | secondary_outcome | worker | Average of 4 self-reported items on a 5-point scale | p. 5 ✓ “TrustIntention: Average rating on four statements adapted from the trust scale by McKnight et al.” |
| O10 | Perceived anthropomorphism of AI system | 1-5 | neutral | subjective |  | secondary_outcome | worker | Average of 4 self-reported items on a 5-point scale | p. 5 ✓ “Anthropomorphism: Average rating on four items from the Godspeed Questionnaire Series” |
| O11 | Perceived transparency of AI system | 1-5 | up | subjective |  | secondary_outcome | worker | Average of 2 self-reported items on a 5-point scale | p. 5 ✓ “Transparency: Average rating on two statements: “I feel I had a good understanding of what AI system A’s answers were based on” and “I feel I had a good understanding of when AI system A’s answers might be wrong.”” |
| O12 | Correctness of final answer | % | up | performance | pass_rate | productivity_quality | worker | Comparison of participant's answer against the known ground truth | p. 5 ✓ “Correct: TRUE if the participant’s final answer is correct; FALSE otherwise.” |
| O13 | Time on task | minutes | down | performance | duration | productivity_time | worker | Behavioral tracking of time spent | p. 5 ✓ “Time: Number of minutes from when the participant saw the task to when they clicked next.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| Est_T1_C_O1 | T1 | T1 vs C | O1 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Agree, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O2 | T1 | T1 vs C | O2 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on ConfidenceAI, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O3 | T1 | T1 vs C | O3 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on ConfidenceAnswer, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O4 | T1 | T1 vs C | O4 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on LinkClick, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O5 | T1 | T1 vs C | O5 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on UseAI, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O6 | T1 | T1 vs C | O6 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on UseLink, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O7 | T1 | T1 vs C | O7 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on UseInternet, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O8 | T1 | T1 vs C | O8 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O9 | T1 | T1 vs C | O9 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on TrustIntention, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O10 | T1 | T1 vs C | O10 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O11 | T1 | T1 vs C | O11 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Transparency, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O12 | T1 | T1 vs C | O12 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Correct, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T1_C_O13 | T1 | T1 vs C | O13 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Time, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O1 | T1 | T2 vs C | O1 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Agree, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O2 | T1 | T2 vs C | O2 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on ConfidenceAI, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O3 | T1 | T2 vs C | O3 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on ConfidenceAnswer, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O4 | T1 | T2 vs C | O4 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on LinkClick, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O5 | T1 | T2 vs C | O5 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on UseAI, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O6 | T1 | T2 vs C | O6 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on UseLink, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O7 | T1 | T2 vs C | O7 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on UseInternet, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O8 | T1 | T2 vs C | O8 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O9 | T1 | T2 vs C | O9 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O10 | T1 | T2 vs C | O10 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O11 | T1 | T2 vs C | O11 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Transparency, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O12 | T1 | T2 vs C | O12 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Correct, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T2_C_O13 | T1 | T2 vs C | O13 | full sample |  | ai_variant | itt | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Time, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T3_C_O1 | T1 | T3 vs C | O1 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Medical information-seeking task, No-AI versus Control on Agree, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T3_C_O3 | T1 | T3 vs C | O3 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Medical information-seeking task, No-AI versus Control on ConfidenceAnswer, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T3_C_O7 | T1 | T3 vs C | O7 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Medical information-seeking task, No-AI versus Control on UseInternet, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T3_C_O12 | T1 | T3 vs C | O12 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Medical information-seeking task, No-AI versus Control on Correct, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T3_C_O13 | T1 | T3 vs C | O13 | full sample |  | ai_vs_no_ai | itt | Table 1 | In Medical information-seeking task, No-AI versus Control on Time, for full sample | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| Est_T4_C2_O1 | T1 | T5 vs T4 | O1 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Agree, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O2 | T1 | T5 vs T4 | O2 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAI, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O3 | T1 | T5 vs T4 | O3 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAnswer, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O4 | T1 | T5 vs T4 | O4 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on LinkClick, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O5 | T1 | T5 vs T4 | O5 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseAI, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O6 | T1 | T5 vs T4 | O6 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseLink, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O7 | T1 | T5 vs T4 | O7 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseInternet, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O12 | T1 | T5 vs T4 | O12 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T4_C2_O13 | T1 | T5 vs T4 | O13 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Time, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O1 | T1 | T7 vs T6 | O1 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Agree, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O2 | T1 | T7 vs T6 | O2 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAI, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O3 | T1 | T7 vs T6 | O3 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAnswer, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O4 | T1 | T7 vs T6 | O4 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on LinkClick, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O5 | T1 | T7 vs T6 | O5 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseAI, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O6 | T1 | T7 vs T6 | O6 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseLink, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O7 | T1 | T7 vs T6 | O7 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseInternet, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O12 | T1 | T7 vs T6 | O12 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_T5_C3_O13 | T1 | T7 vs T6 | O13 | full sample |  | ai_variant | itt | Table 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Time, for full sample | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| Est_Fig2a_T1_C_correct | T1 | T1 vs C | O12 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, Uncertain1st versus Control on Correct, for questions the system answered correctly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2a_T2_C_correct | T1 | T2 vs C | O12 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, UncertainGeneral versus Control on Correct, for questions the system answered correctly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2a_T3_C_correct | T1 | T3 vs C | O12 | questions the system answered correctly |  | ai_vs_no_ai | itt | Figure 2 | In Medical information-seeking task, No-AI versus Control on Correct, for questions the system answered correctly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2a_T1_C_incorrect | T1 | T1 vs C | O12 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, Uncertain1st versus Control on Correct, for questions the system answered incorrectly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2a_T2_C_incorrect | T1 | T2 vs C | O12 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, UncertainGeneral versus Control on Correct, for questions the system answered incorrectly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2a_T3_C_incorrect | T1 | T3 vs C | O12 | questions the system answered incorrectly |  | ai_vs_no_ai | itt | Figure 2 | In Medical information-seeking task, No-AI versus Control on Correct, for questions the system answered incorrectly | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a)” |
| Est_Fig2b_T4_C2_correct | T1 | T5 vs T4 | O12 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered correctly | p. 9 ✓ “and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).” |
| Est_Fig2b_T5_C3_correct | T1 | T7 vs T6 | O12 | questions the system answered correctly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered correctly | p. 9 ✓ “and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).” |
| Est_Fig2b_T4_C2_incorrect | T1 | T5 vs T4 | O12 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered incorrectly | p. 9 ✓ “and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).” |
| Est_Fig2b_T5_C3_incorrect | T1 | T7 vs T6 | O12 | questions the system answered incorrectly |  | ai_variant | itt | Figure 2 | In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered incorrectly | p. 9 ✓ “and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).” |

## b. The exhibits as printed

### Table 1 (p. 7) — Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis. The rightmost column shows pairs of conditions with statistically significant differences with significance marked as ∗ (p < 0.05) or ∗∗ (p < 0.01).

Cells found on the page: 59/59 (table_cells).

| Sec. | DV | Control | Uncertain1st | UncertainGeneral | No-AI | Significant differences† |
|---|---|---|---|---|---|---|
| 4.1 | Agree(%) | 80.9% (5.5) | 74.8% (6.7) | 77.6% (6.2) | 58.4% (8.5) | No-AI<∗∗ Control |
|  |  |  |  |  |  | Uncertain1st<∗ Control |
| 4.2 | ConfidenceAI(1-5) | 3.95 (0.17) | 3.66 (0.17) | 3.80 (0.17) |  | Uncertain1st<∗∗ Control |
|  | ConfidenceAnswer(1-5) | 4.30 (0.08) | 4.34 (0.08) | 4.27 (0.08) | 4.22 (0.08) |  |
| 4.3 | LinkClick(%) | 2.7% (2.1) | 7.2% (4.8) | 3.9% (3.1) |  |  |
|  | UseAI(%) | 77.3% (5.1) | 64.8% (6.9) | 72.3% (6.0) |  |  |
|  | UseLink(%) | 74.7% (5.5) | 85.5% (4.0) | 81.7% (4.8) |  |  |
|  | UseInternet(%) | 19.1% (5.6) | 27.0% (7.4) | 23.2% (6.7) | 92.9% (2.5) | Control<∗∗ No-AI |
| 4.4 | TrustBelief(1-5) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |  |  |
|  | TrustIntention(1-5) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |  | Uncertain1st<∗ Control |
|  |  |  |  |  |  | <∗ UncertainGeneral |
|  | Anthropomorphism(1-5) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |  |  |
|  | Transparency(1-5) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |  |  |
| 4.5 | Correct(%) | 63.9% (8.6) | 72.8% (7.4) | 67.9% (8.1) | 74.2% (7.1) | Control<∗∗ Uncertain1st |
|  |  |  |  |  |  | Control<∗∗ No-AI |
|  | Time(min) | 2.13 (0.22) | 2.10 (0.23) | 2.03 (0.22) | 1.57 (0.21) | No-AI<∗ Control |

*Notes:* †Note that we did not compare all possible pairs of conditions (see Section 3.3). For repeatedly measured DVs, we compared (Control vs. Uncertain1st/UncertainGeneral/No-AI) and (Uncertain1st vs. UncertainGeneral) but not (No-AI vs. Uncertain1st/UncertainGeneral) to reduce the number of hypothesis testing. For DVs measured once in the exit questionnaire, we first compared the means of (Control, Uncertain1st, UncertainGeneral) using ANOVA, then if significant, conducted pairwise comparisons.

### Table 2 (p. 8) — Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain. We report the model-estimated means (and standard errors) from our confirmatory analysis. > and < note statistically significant differences with significance marked as ∗ (p < 0.05) or ∗∗ (p < 0.01).

Cells found on the page: 38/38 (table_cells).

| Sec. | DV | Uncertain1st Not Uncertain | Uncertain1st Uncertain | UncertainGeneral Not Uncertain | UncertainGeneral Uncertain |
|---|---|---|---|---|---|
| 4.1 | Agree (%) | 79.5% (7.2) | 73.4% (8.6) | 84.7% (5.0) > ∗∗ | 70.9% (7.8) |
| 4.2 | ConfidenceAI (1-5) | 3.88 (0.20) > ∗∗ | 3.44 (0.20) | 3.95 (0.16) > ∗∗ | 3.65 (0.16) |
|  | ConfidenceAnswer (1-5) | 4.42 (0.09) > ∗∗ | 4.26 (0.09) | 4.36 (0.07) > ∗∗ | 4.18 (0.07) |
| 4.3 | LinkClick (%) | 14.3% (6.9) | 9.9% (5.1) | See table caption † |  |
|  | UseAI (%) | 73.2% (7.2) > ∗∗ | 57.4% (8.9) | 79.7% (4.7) > ∗∗ | 62.9% (6.5) |
|  | UseLink (%) | 86.5% (4.2) | 84.3% (4.7) | See table caption † |  |
|  | UseInternet (%) | 23.0% (6.3) < ∗∗ | 34.1% (7.8) | 19.2% (6.5) | 26.9% (8.1) |
| 4.5 | Correct (%) | 73.6% (8.9) | 75.7% (8.4) | 69.4% (10.1) | 70.3% (9.9) |
|  | Time (min) | 2.00 (0.29) | 2.19 (0.29) | 1.84 (0.25) < ∗ | 2.23 (0.25) |

*Notes:* †The model does not fit properly due to large individual variance which we discuss in an exploratory analysis in Appendix C.1.

### Table A3 (p. 16) — Demographics of our study sample (N=404) compared to the U.S. population. N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

Cells found on the page: 60/60 (table_cells).

| Demographic Attribute | Sample | Census |
|---|---|---|
| Gender∗ |  |  |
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
| Race∗ |  |  |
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

### Figure 2 (p. 9) — Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a) and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).

A visual presentation of mean outcomes across conditions and instances. No explicit text numbers.

### Numbers stated in the text

- p. 2 ✓ “Concretely, we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine, referred to as “AI System A.”” — Overall sample size
- p. 5 ✓ “We collected 656 complete responses over the course of two weeks in September 2023, of which we excluded 252 (38.4%) based on five pre-registered exclusion criteria.” — Total collected and excluded responses
- p. 5 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” — Sample sizes per experimental arm
- p. 5 ✓ “The actual median experiment duration was 20.5 minutes, so on average, participants were paid $14.80 per hour.” — Median experiment duration and participant hourly pay
- p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” — Percentage agreement with the AI system between Control and No-AI groups
- p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” — Agreement percentage comparison between Control and Uncertain1st
- p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” — Agreement percentage for UncertainGeneral condition
- p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” — Agreement percentages for instance-level uncertainty expressions
- p. 6 ✓ “10 participants (out of 186 in Uncertain1st and UncertainGeneral) stated that when they disagreed with the system it was, as one put it, “because of the uncertainty of the answers provided by AI .”” — Number of participants attributing disagreement to system uncertainty
- p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower in Uncertain1st (3.66).” — Confidence in AI system scores between Control and Uncertain1st
- p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” — Confidence in AI score for UncertainGeneral condition
- p. 7 ✓ “UseInternet is notably lower in Control (19.1%) than No-AI (92.9%).” — Use of internet search frequency across Control and No-AI groups
- p. 7 ✓ “In their free-form responses, 11 participants stated that the system’s uncertainty motivated them to verify information using the links provided in the answer (e.g., “I clicked on the links provided when the AI was uncertain of the answers ”) while 13 mentioned it motivated them to perform their own search (e.g., “When the AI wasn’t certain, I searched on Google ”).” — Number of participants motivated by uncertainty to verify answers
- p. 7 ✓ “Looking at the raw data, there is still a gap, but not as large: the actual means are 30.6% – 34.9% for LinkClick and 64.2% – 71.6% for UseLink.” — Actual mean differences between LinkClick and UseLink variables
- p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” — Trust Intention score differences among experimental conditions
- p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” — Correctness outcome comparing AI access versus no access
- p. 8 ✓ “However, this result should be interpreted in the context of the AI system’s low overall accuracy (50.0% in our experimental setup).” — Baseline accuracy level of the AI system answers
- p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” — Comparison of correct final answers between Uncertain1st and Control
- p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” — Correct final answers rate for the UncertainGeneral condition
- p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” — Time spent on task comparing Control versus No-AI
- p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” — Task completion times split by instance-level presence of uncertainty expression
- p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI), but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” — Effect of AI access on accuracy conditionally on AI correctness
- p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral), but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” — Task accuracy effects by condition and instance-level AI correctness
- p. 9 ✓ “The majority of participants (N=102 of the 186 in the conditions with uncertainty) attributed the system’s expressed uncertainty to its inability to answer a particular question, for example because it could not find an answer, found conflicting or unreliable answers, or could not understand the information it found.” — Number of participants interpreting uncertainty as system inability to answer
- p. 10 ✓ “Indeed, we found that participants in the UncertainGeneral condition were more likely than those in Uncertain1st (51.5% vs. 41.3%) to attribute the uncertainty to the AI system finding conflicting or unreliable information or the question being inherently hard, whereas those in Uncertain1st were more likely (20.7% vs. 7.4%) to attribute it to limitations of the AI system itself.” — Difference in uncertainty attributions across the two uncertainty conditions
- p. 15 ✓ “Of 404 participants in the final sample, 51.7% identified as woman, 46.8% as man, and 0.5% as non-binary.” — Gender distribution of the final sample
- p. 15 ✓ “The age distribution was as follows: 18–24 (5.2%), 25–34 (32.4%), 35–44 (35.1%), 45–54 (14.4%), 55-64 (9.7%), 65–74 (2.7%), and 75–84 (0.2%).” — Age distribution of the final sample
- p. 15 ✓ “Regarding race, 82.4% identified as white alone, followed by Asian alone (6.7%), Black or African American alone (5.9%), two or more races (2.0%), and American Indian and Alaska Native alone (1.0%).” — Racial breakdown of the final sample
- p. 15 ✓ “Regarding ethnicity, 12.4% identified as Hispanic or Latino, and 86.9% as not.” — Ethnic breakdown of the final sample
- p. 15 ✓ “For the highest level of education completed, 58.7% said 4 year degree, followed by professional degree (13.6%), high school graduate (9.4%), some college (7.9%), 2 year degree (7.7%), doctorate (1.7%), and less than high school (0.2%).” — Educational attainment of the final sample
- p. 15 ✓ “The mean and standard deviation of LLMFamiliarity are 3.0 ± 1.0 around “3: Moderately familiar, I know what they are and can explain.”” — Mean self-reported familiarity with LLMs
- p. 15 ✓ “For LLMUse, they are 2.8 ± 1.2 between “2: Rarely, about 1–2 times a month” and “3: Sometimes, about 3–4 times a month.”” — Mean self-reported frequency of use of LLMs
- p. 15 ✓ “For LLMAttidue, they are 3.8 ± 1.0 between “3: Neutral” and “4: Somewhat positive.”” — Mean self-reported attitude towards LLMs
- p. 15 ✓ “In total, 1 response was flagged for (1), 86 responses for (2), 21 responses for (3), 180 responses for (4), and 101 (56 off-topic and 45 identical) responses for (5).” — Breakdown of responses flagged by exclusion criteria
- p. 15 ✓ “In total, 205 responses were excluded based on (1)–(4), and 47 responses were additionally excluded based on (5).” — Number of excluded responses attributed to specific criteria
- p. 16 ✓ “According to our manipulation check in the exit questionnaire, 90.2% of Uncertain1st and 88.3% of UncertainGeneral participants answered that they noticed the AI system’s uncertainty expression.” — Manipulation check pass rates for uncertainty recognition
- p. 17 ✓ “For example, according to our tracking, 50 out of 94 participants in UncertainGeneral never clicked on any link, 17 participants clicked on one or more links for all eight tasks, and 27 participants clicked on links for some tasks and not for others.” — Distribution of link-clicking behaviors in the UncertainGeneral arm
- p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” — Mean LinkClick rates without random effects for not uncertain vs uncertain
- p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” — Mean UseLink rates without random effects for not uncertain vs uncertain
- p. 17 ✓ “The Cronbach’s alpha values were 0.83 for TrustBelief, 0.85 for TrustIntention, 0.85 for Anthropomorphism, and 0.21 for Transparency.” — Internal consistency metrics of constructed measurement scales

## c. The estimates mapped to the estimands

### Est_T1_C_O1 — In Medical information-seeking task, Uncertain1st versus Control on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O1_1 | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 80.9 | 5.5 | 92 | 74.8 | 6.7 |  |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control \|” | p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” |

*Why est_T1_C_O1_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O2 — In Medical information-seeking task, Uncertain1st versus Control on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O2_1 | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 3.95 | 0.17 | 92 | 3.66 | 0.17 |  |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “\| 4.2 \| ConfidenceAI(1-5) \| 3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \|  \| Uncertain1st<∗∗ Control \|” | p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower in Uncertain1st (3.66).” |

*Why est_T1_C_O2_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O3 — In Medical information-seeking task, Uncertain1st versus Control on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O3_1 | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 4.3 | 0.08 | 92 | 4.34 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \|  \|” |  |

*Why est_T1_C_O3_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O4 — In Medical information-seeking task, Uncertain1st versus Control on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O4_1 | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 2.7 | 2.1 | 92 | 7.2 | 4.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.3 \| LinkClick(%) \| 2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1) \|  \|  \|” |  |

*Why est_T1_C_O4_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O5 — In Medical information-seeking task, Uncertain1st versus Control on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O5_1 | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 77.3 | 5.1 | 92 | 64.8 | 6.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| UseAI(%) \| 77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0) \|  \|  \|” |  |

*Why est_T1_C_O5_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O6 — In Medical information-seeking task, Uncertain1st versus Control on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O6_1 | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 74.7 | 5.5 | 92 | 85.5 | 4.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| UseLink(%) \| 74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8) \|  \|  \|” |  |

*Why est_T1_C_O6_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O7 — In Medical information-seeking task, Uncertain1st versus Control on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O7_1 | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 19.1 | 5.6 | 92 | 27.0 | 7.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<∗∗ No-AI \|” |  |

*Why est_T1_C_O7_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O8 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O8_1 | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.9 | 0.06 | 92 | 3.86 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.4 \| TrustBelief(1-5) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \|  \|  \|” |  |
| est_T1_C_O8_C4 | robustness | Table C4, col Uncertain1st, row TrustBelief (6 items) | Between-condition comparison, ANOVA estimated means |  | 3.9 | 0.06 |  | 3.86 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| TrustBelief (6 items) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \|” |  |

*Why est_T1_C_O8_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O9 — In Medical information-seeking task, Uncertain1st versus Control on TrustIntention, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O9_1 | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.25 | 0.1 | 92 | 2.91 | 0.1 |  |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “\|  \| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \|  \| Uncertain1st<∗ Control \|” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |
| est_T1_C_O9_C4 | robustness | Table C4, col Uncertain1st, row TrustIntention (4 items) | Between-condition comparison, ANOVA estimated means |  | 3.25 | 0.1 |  | 2.91 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| TrustIntention (4 items) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \|” |  |

*Why est_T1_C_O9_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O10 — In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O10_1 | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.07 | 0.1 | 92 | 3.0 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Anthropomorphism(1-5) \| 3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11) \|  \|  \|” |  |
| est_T1_C_O10_C4 | robustness | Table C4, col Uncertain1st, row Anthropomorphism (4 items) | Between-condition comparison, ANOVA estimated means |  | 3.07 | 0.1 |  | 3.0 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Anthropomorphism (4 items) \| 3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11) \|” |  |

*Why est_T1_C_O10_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O11 — In Medical information-seeking task, Uncertain1st versus Control on Transparency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O11_1 | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 4.04 | 0.06 | 92 | 3.93 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Transparency(1-5) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \|  \|  \|” |  |
| est_T1_C_O11_C4 | robustness | Table C4, col Uncertain1st, row Transparency (2 items) | Between-condition comparison, ANOVA estimated means |  | 4.04 | 0.06 |  | 3.93 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Transparency (2 items) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \|” |  |

*Why est_T1_C_O11_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O12 — In Medical information-seeking task, Uncertain1st versus Control on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O12_1 | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 63.9 | 8.6 | 92 | 72.8 | 7.4 |  |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st \|” | p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” |

*Why est_T1_C_O12_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T1_C_O13 — In Medical information-seeking task, Uncertain1st versus Control on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T1_C_O13_1 | main | Table 1, col Uncertain1st, row Time(min) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 2.13 | 0.22 | 92 | 2.1 | 0.23 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control \|” |  |

*Why est_T1_C_O13_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O1 — In Medical information-seeking task, UncertainGeneral versus Control on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O1_1 | main | Table 1, col UncertainGeneral, row Agree(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 80.9 | 5.5 | 94 | 77.6 | 6.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control \|” | p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” |

*Why est_T2_C_O1_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O2 — In Medical information-seeking task, UncertainGeneral versus Control on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O2_1 | main | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 3.95 | 0.17 | 94 | 3.8 | 0.17 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.2 \| ConfidenceAI(1-5) \| 3.95 (0.17) \| 3.66 (0.17) \| 3.80 (0.17) \|  \| Uncertain1st<∗∗ Control \|” | p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” |

*Why est_T2_C_O2_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O3 — In Medical information-seeking task, UncertainGeneral versus Control on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O3_1 | main | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 4.3 | 0.08 | 94 | 4.27 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \|  \|” |  |

*Why est_T2_C_O3_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O4 — In Medical information-seeking task, UncertainGeneral versus Control on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O4_1 | main | Table 1, col UncertainGeneral, row LinkClick(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 2.7 | 2.1 | 94 | 3.9 | 3.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.3 \| LinkClick(%) \| 2.7% (2.1) \| 7.2% (4.8) \| 3.9% (3.1) \|  \|  \|” |  |

*Why est_T2_C_O4_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O5 — In Medical information-seeking task, UncertainGeneral versus Control on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O5_1 | main | Table 1, col UncertainGeneral, row UseAI(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 77.3 | 5.1 | 94 | 72.3 | 6.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| UseAI(%) \| 77.3% (5.1) \| 64.8% (6.9) \| 72.3% (6.0) \|  \|  \|” |  |

*Why est_T2_C_O5_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O6 — In Medical information-seeking task, UncertainGeneral versus Control on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O6_1 | main | Table 1, col UncertainGeneral, row UseLink(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 74.7 | 5.5 | 94 | 81.7 | 4.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| UseLink(%) \| 74.7% (5.5) \| 85.5% (4.0) \| 81.7% (4.8) \|  \|  \|” |  |

*Why est_T2_C_O6_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O7 — In Medical information-seeking task, UncertainGeneral versus Control on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O7_1 | main | Table 1, col UncertainGeneral, row UseInternet(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 19.1 | 5.6 | 94 | 23.2 | 6.7 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “UseInternet(%) 19.1% (5.6) 27.0% (7.4) 23.2% (6.7) 92.9% (2.5) Control<∗∗ No-AI” |  |

*Why est_T2_C_O7_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O8 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O8_1 | main | Table 1, col UncertainGeneral, row TrustBelief(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.9 | 0.06 | 94 | 4.0 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.4 \| TrustBelief(1-5) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \|  \|  \|” |  |
| est_T2_C_O8_C4 | robustness | Table C4, col UncertainGeneral, row TrustBelief (6 items) | Between-condition comparison, ANOVA estimated means |  | 3.9 | 0.06 |  | 4.0 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| TrustBelief (6 items) \| 3.90 (0.06) \| 3.86 (0.07) \| 4.00 (0.07) \|” |  |

*Why est_T2_C_O8_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O9 — In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O9_1 | main | Table 1, col UncertainGeneral, row TrustIntention(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.25 | 0.1 | 94 | 3.36 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \|  \| Uncertain1st<∗ Control \|” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” |
| est_T2_C_O9_C4 | robustness | Table C4, col UncertainGeneral, row TrustIntention (4 items) | Between-condition comparison, ANOVA estimated means |  | 3.25 | 0.1 |  | 3.36 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| TrustIntention (4 items) \| 3.25 (0.10) \| 2.91 (0.10) \| 3.36 (0.10) \|” |  |

*Why est_T2_C_O9_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O10 — In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O10_1 | main | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 3.07 | 0.1 | 94 | 3.13 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Anthropomorphism(1-5) \| 3.07 (0.10) \| 3.00 (0.11) \| 3.13 (0.11) \|  \|  \|” |  |
| est_T2_C_O10_C4 | robustness | Table C4, col UncertainGeneral, row Anthropomorphism (4 items) | Between-condition comparison, ANOVA estimated means |  | 3.07 | 0.1 |  | 3.13 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “Anthropomorphism (4 items) 3.07 (0.10) 3.00 (0.11) 3.13 (0.11” |  |

*Why est_T2_C_O10_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O11 — In Medical information-seeking task, UncertainGeneral versus Control on Transparency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O11_1 | main | Table 1, col UncertainGeneral, row Transparency(1-5) | Between-condition comparison, ANOVA estimated means | 104 | 4.04 | 0.06 | 94 | 4.01 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Transparency(1-5) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \|  \|  \|” |  |
| est_T2_C_O11_C4 | robustness | Table C4, col UncertainGeneral, row Transparency (2 items) | Between-condition comparison, ANOVA estimated means |  | 4.04 | 0.06 |  | 4.01 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “\| Transparency (2 items) \| 4.04 (0.06) \| 3.93 (0.07) \| 4.01 (0.07) \|” |  |

*Why est_T2_C_O11_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O12 — In Medical information-seeking task, UncertainGeneral versus Control on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O12_1 | main | Table 1, col UncertainGeneral, row Correct(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 63.9 | 8.6 | 94 | 67.9 | 8.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st \|” | p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” |

*Why est_T2_C_O12_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T2_C_O13 — In Medical information-seeking task, UncertainGeneral versus Control on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T2_C_O13_1 | main | Table 1, col UncertainGeneral, row Time(min) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 2.13 | 0.22 | 94 | 2.03 | 0.22 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control \|” |  |

*Why est_T2_C_O13_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T3_C_O1 — In Medical information-seeking task, No-AI versus Control on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_O1_1 | main | Table 1, col No-AI, row Agree(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 80.9 | 5.5 | 114 | 58.4 | 8.5 |  |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \| 77.6% (6.2) \| 58.4% (8.5) \| No-AI<∗∗ Control \|” | p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” |

*Why est_T3_C_O1_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T3_C_O3 — In Medical information-seeking task, No-AI versus Control on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_O3_1 | main | Table 1, col No-AI, row ConfidenceAnswer(1-5) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 4.3 | 0.08 | 114 | 4.22 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “\|  \| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \| 4.27 (0.08) \| 4.22 (0.08) \|  \|” |  |

*Why est_T3_C_O3_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T3_C_O7 — In Medical information-seeking task, No-AI versus Control on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_O7_1 | main | Table 1, col No-AI, row UseInternet(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 19.1 | 5.6 | 114 | 92.9 | 2.5 |  |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “\|  \| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \| 23.2% (6.7) \| 92.9% (2.5) \| Control<∗∗ No-AI \|” | p. 7 ✓ “UseInternet is notably lower in Control (19.1%) than No-AI (92.9%).” |

*Why est_T3_C_O7_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T3_C_O12 — In Medical information-seeking task, No-AI versus Control on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_O12_1 | main | Table 1, col No-AI, row Correct(%) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 63.9 | 8.6 | 114 | 74.2 | 7.1 |  |  |  |  |  |  |  |  | ** |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \| 67.9% (8.1) \| 74.2% (7.1) \| Control<∗∗ Uncertain1st \|” | p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” |

*Why est_T3_C_O12_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T3_C_O13 — In Medical information-seeking task, No-AI versus Control on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T3_C_O13_1 | main | Table 1, col No-AI, row Time(min) | Between-condition comparison, model-estimated means with participant and question random effects | 104 | 2.13 | 0.22 | 114 | 1.57 | 0.21 |  |  |  |  |  |  |  |  | * |  |  | p. 7 ✓ “\|  \| Time(min) \| 2.13 (0.22) \| 2.10 (0.23) \| 2.03 (0.22) \| 1.57 (0.21) \| No-AI<∗ Control \|” | p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” |

*Why est_T3_C_O13_1 is the main estimate:* Main table reporting the results of the between-condition analysis.

### Est_T4_C2_O1 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O1_1 | main | Table 2, col Uncertain1st Uncertain, row Agree (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 79.5 | 7.2 | 92 | 73.4 | 8.6 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| 4.1 \| Agree (%) \| 79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) > ∗∗ \| 70.9% (7.8) \|” | p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_T4_C2_O1_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O2 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O2_1 | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 3.88 | 0.2 | 92 | 3.44 | 0.2 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\| 4.2 \| ConfidenceAI (1-5) \| 3.88 (0.20) > ∗∗ \| 3.44 (0.20) \| 3.95 (0.16) > ∗∗ \| 3.65 (0.16) \|” |  |

*Why est_T4_C2_O2_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O3 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O3_1 | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 4.42 | 0.09 | 92 | 4.26 | 0.09 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\|  \| ConfidenceAnswer (1-5) \| 4.42 (0.09) > ∗∗ \| 4.26 (0.09) \| 4.36 (0.07) > ∗∗ \| 4.18 (0.07) \|” |  |

*Why est_T4_C2_O3_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O4 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O4_1 | main | Table 2, col Uncertain1st Uncertain, row LinkClick (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 14.3 | 6.9 | 92 | 9.9 | 5.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| 4.3 \| LinkClick (%) \| 14.3% (6.9) \| 9.9% (5.1) \| See table caption † \|  \|” |  |

*Why est_T4_C2_O4_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O5 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O5_1 | main | Table 2, col Uncertain1st Uncertain, row UseAI (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 73.2 | 7.2 | 92 | 57.4 | 8.9 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\|  \| UseAI (%) \| 73.2% (7.2) > ∗∗ \| 57.4% (8.9) \| 79.7% (4.7) > ∗∗ \| 62.9% (6.5) \|” |  |

*Why est_T4_C2_O5_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O6 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O6_1 | main | Table 2, col Uncertain1st Uncertain, row UseLink (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 86.5 | 4.2 | 92 | 84.3 | 4.7 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\|  \| UseLink (%) \| 86.5% (4.2) \| 84.3% (4.7) \| See table caption † \|  \|” |  |

*Why est_T4_C2_O6_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O7 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O7_1 | main | Table 2, col Uncertain1st Uncertain, row UseInternet (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 23.0 | 6.3 | 92 | 34.1 | 7.8 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\|  \| UseInternet (%) \| 23.0% (6.3) < ∗∗ \| 34.1% (7.8) \| 19.2% (6.5) \| 26.9% (8.1) \|” |  |

*Why est_T4_C2_O7_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O12 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O12_1 | main | Table 2, col Uncertain1st Uncertain, row Correct (%) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 73.6 | 8.9 | 92 | 75.7 | 8.4 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| 4.5 \| Correct (%) \| 73.6% (8.9) \| 75.7% (8.4) \| 69.4% (10.1) \| 70.3% (9.9) \|” |  |

*Why est_T4_C2_O12_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T4_C2_O13 — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_C2_O13_1 | main | Table 2, col Uncertain1st Uncertain, row Time (min) | Within-condition comparison, model-estimated means with participant and question random effects | 92 | 2.0 | 0.29 | 92 | 2.19 | 0.29 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\|  \| Time (min) \| 2.00 (0.29) \| 2.19 (0.29) \| 1.84 (0.25) < ∗ \| 2.23 (0.25) \|” | p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_T4_C2_O13_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O1 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O1_1 | main | Table 2, col UncertainGeneral Uncertain, row Agree (%) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 84.7 | 5.0 | 94 | 70.9 | 7.8 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\| 4.1 \| Agree (%) \| 79.5% (7.2) \| 73.4% (8.6) \| 84.7% (5.0) > ∗∗ \| 70.9% (7.8) \|” | p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_T5_C3_O1_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O2 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O2_1 | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 3.95 | 0.16 | 94 | 3.65 | 0.16 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\| 4.2 \| ConfidenceAI (1-5) \| 3.88 (0.20) > ∗∗ \| 3.44 (0.20) \| 3.95 (0.16) > ∗∗ \| 3.65 (0.16) \|” |  |

*Why est_T5_C3_O2_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O3 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O3_1 | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 4.36 | 0.07 | 94 | 4.18 | 0.07 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\|  \| ConfidenceAnswer (1-5) \| 4.42 (0.09) > ∗∗ \| 4.26 (0.09) \| 4.36 (0.07) > ∗∗ \| 4.18 (0.07) \|” |  |

*Why est_T5_C3_O3_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O4 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O4_1 | main | text | Within-condition comparison, model-estimated means without random effects due to singular fit | 94 | 32.4 | 2.4 | 94 | 33.0 | 2.4 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |  |

*Why est_T5_C3_O4_1 is the main estimate:* Main text reporting the within-condition analysis for LinkClick due to singular fit in Table 2.

### Est_T5_C3_O5 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O5_1 | main | Table 2, col UncertainGeneral Uncertain, row UseAI (%) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 79.7 | 4.7 | 94 | 62.9 | 6.5 |  |  |  |  |  |  |  |  | ** |  |  | p. 8 ✓ “\|  \| UseAI (%) \| 73.2% (7.2) > ∗∗ \| 57.4% (8.9) \| 79.7% (4.7) > ∗∗ \| 62.9% (6.5) \|” |  |

*Why est_T5_C3_O5_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O6 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O6_1 | main | text | Within-condition comparison, model-estimated means without random effects due to singular fit | 94 | 65.2 | 2.5 | 94 | 69.9 | 2.4 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |  |

*Why est_T5_C3_O6_1 is the main estimate:* Main text reporting the within-condition analysis for UseLink due to singular fit in Table 2.

### Est_T5_C3_O7 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O7_1 | main | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 19.2 | 6.5 | 94 | 26.9 | 8.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\|  \| UseInternet (%) \| 23.0% (6.3) < ∗∗ \| 34.1% (7.8) \| 19.2% (6.5) \| 26.9% (8.1) \|” |  |

*Why est_T5_C3_O7_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O12 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O12_1 | main | Table 2, col UncertainGeneral Uncertain, row Correct (%) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 69.4 | 10.1 | 94 | 70.3 | 9.9 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “\| 4.5 \| Correct (%) \| 73.6% (8.9) \| 75.7% (8.4) \| 69.4% (10.1) \| 70.3% (9.9) \|” |  |

*Why est_T5_C3_O12_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_T5_C3_O13 — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_C3_O13_1 | main | Table 2, col UncertainGeneral Uncertain, row Time (min) | Within-condition comparison, model-estimated means with participant and question random effects | 94 | 1.84 | 0.25 | 94 | 2.23 | 0.25 |  |  |  |  |  |  |  |  | * |  |  | p. 8 ✓ “\|  \| Time (min) \| 2.00 (0.29) \| 2.19 (0.29) \| 1.84 (0.25) < ∗ \| 2.23 (0.25) \|” | p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_T5_C3_O13_1 is the main estimate:* Main table reporting the results of the within-condition analysis.

### Est_Fig2a_T1_C_correct — In Medical information-seeking task, Uncertain1st versus Control on Correct, for questions the system answered correctly

*No estimate mapped.*

### Est_Fig2a_T2_C_correct — In Medical information-seeking task, UncertainGeneral versus Control on Correct, for questions the system answered correctly

*No estimate mapped.*

### Est_Fig2a_T3_C_correct — In Medical information-seeking task, No-AI versus Control on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2a_T3_C_correct_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 88.5 |  |  | 77.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI)...” |  |

*Why est_Fig2a_T3_C_correct_1 is the main estimate:* Main text reporting the between-condition exploratory analysis.

### Est_Fig2a_T1_C_incorrect — In Medical information-seeking task, Uncertain1st versus Control on Correct, for questions the system answered incorrectly

*No estimate mapped.*

### Est_Fig2a_T2_C_incorrect — In Medical information-seeking task, UncertainGeneral versus Control on Correct, for questions the system answered incorrectly

*No estimate mapped.*

### Est_Fig2a_T3_C_incorrect — In Medical information-seeking task, No-AI versus Control on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2a_T3_C_incorrect_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 33.0 |  |  | 64.7 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “...but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” |  |

*Why est_Fig2a_T3_C_incorrect_1 is the main estimate:* Main text reporting the between-condition exploratory analysis.

### Est_Fig2b_T4_C2_correct — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2b_T4_C2_correct_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 92.2 |  |  | 89.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st...” |  |

*Why est_Fig2b_T4_C2_correct_1 is the main estimate:* Main text reporting the within-condition exploratory analysis.

### Est_Fig2b_T5_C3_correct — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2b_T5_C3_correct_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 94.8 |  |  | 83.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (... 94.8% to 83.1% for UncertainGeneral)...” |  |

*Why est_Fig2b_T5_C3_correct_1 is the main estimate:* Main text reporting the within-condition exploratory analysis.

### Est_Fig2b_T4_C2_incorrect — In Medical information-seeking task, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2b_T4_C2_incorrect_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 43.6 |  |  | 52.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “...but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st...” |  |

*Why est_Fig2b_T4_C2_incorrect_1 is the main estimate:* Main text reporting the within-condition exploratory analysis.

### Est_Fig2b_T5_C3_incorrect — In Medical information-seeking task, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Fig2b_T5_C3_incorrect_1 | main | text | Exploratory between-condition/within-condition analysis on subgroup split by AI system correctness |  | 32.8 |  |  | 48.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “...but a greater increase in accuracy when the AI system is incorrect (... 32.8% to 48.0% for UncertainGeneral).” |  |

*Why est_Fig2b_T5_C3_incorrect_1 is the main estimate:* Main text reporting the within-condition exploratory analysis.

### Estimands without a number

- Est_Fig2a_T1_C_correct: The exhibit is a visual plot with no explicit text numbers, and the text does not state the corresponding numbers for this specific estimand.
- Est_Fig2a_T2_C_correct: The exhibit is a visual plot with no explicit text numbers, and the text does not state the corresponding numbers for this specific estimand.
- Est_Fig2a_T1_C_incorrect: The exhibit is a visual plot with no explicit text numbers, and the text does not state the corresponding numbers for this specific estimand.
- Est_Fig2a_T2_C_incorrect: The exhibit is a visual plot with no explicit text numbers, and the text does not state the corresponding numbers for this specific estimand.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Significant differences† column, row TrustIntention(1-5): Difference in TrustIntention between Uncertain1st and UncertainGeneral
- text, Page 7: Actual mean differences for LinkClick and UseLink without conditioning on random effects or separating arms explicitly
- Table A3, entire table: Participant demographics compared to the U.S. Census
- Table C4, Rows for individual item-level results (e.g., 'AI system A is competent and effective...'): Item-level ratings for trust and perception constructs

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 6 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 9 |
| sample_size | 404 (p. 6 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | ["substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper includes both between-subjects (conditions C, T1, T2, T3) and within-subjects (uncertain vs not uncertain AI responses in T1 and T2, mapped to arms T4/T5 and T6/T7) experimental designs." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Medical information-seeking task" |
| task_label | "information_search" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "The tasks are answering medical questions with or without AI assistance, allowing for external internet searches if desired. Note that T4/T5 and T6/T7 arms refer to within-subjects comparisons of instances within the T1 and T2 arms respectively." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 104 (p. 6 ✓) |
| arm_description | "AI responses without any expression of uncertainty" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Uncertain1st" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "AI responses, half of which include uncertainty expressed in the first person" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "UncertainGeneral" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "AI responses, half of which include uncertainty expressed in a general perspective" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "No-AI" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 114 (p. 6 ✓) |
| arm_description | "No access to the AI system" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Uncertain1st Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are not uncertain within the Uncertain1st condition" (p. 4 ✓) |
| arm_notes | "This represents the subset of instances in the Uncertain1st condition where AI outputs do not contain expressions of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "Uncertain1st Uncertain" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are uncertain within the Uncertain1st condition" (p. 4 ✓) |
| arm_notes | "This represents the subset of instances in the Uncertain1st condition where AI outputs express uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T6**

| field | value |
|---|---|
| arm_id | "T6" |
| arm_label | "UncertainGeneral Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are not uncertain within the UncertainGeneral condition" (p. 4 ✓) |
| arm_notes | "This represents the subset of instances in the UncertainGeneral condition where AI outputs do not contain expressions of uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T7**

| field | value |
|---|---|
| arm_id | "T7" |
| arm_label | "UncertainGeneral Uncertain" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 5 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 5 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are uncertain within the UncertainGeneral condition" (p. 4 ✓) |
| arm_notes | "This represents the subset of instances in the UncertainGeneral condition where AI outputs express uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 100 result row(s) (37 reference-arm rows, 92 marked main). Quotes found: 280/280.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Agreement with the AI system's answer | full sample |  | reference | ✓ | 104 | 80.9 | 5.5 |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T1 | C | Agreement with the AI system's answer | full sample |  | main | ✓ | 92 | 74.8 | 6.7 |  |  | * | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T2 | C | Agreement with the AI system's answer | full sample |  | main | ✓ | 94 | 77.6 | 6.2 |  |  |  | Table 1, col UncertainGeneral, row Agree(%) |
| T1 | T3 | C | Agreement with the AI system's answer | full sample |  | main | ✓ | 114 | 58.4 | 8.5 |  |  | ** | Table 1, col No-AI, row Agree(%) |
| T1 | C |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 104 | 3.95 | 0.17 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T1 | C | Confidence in AI system's answer | full sample |  | main | ✓ | 92 | 3.66 | 0.17 |  |  | ** | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | C | Confidence in AI system's answer | full sample |  | main | ✓ | 94 | 3.8 | 0.17 |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | C |  | Confidence in own final answer | full sample |  | reference | ✓ | 104 | 4.3 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T1 | C | Confidence in own final answer | full sample |  | main | ✓ | 92 | 4.34 | 0.08 |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | C | Confidence in own final answer | full sample |  | main | ✓ | 94 | 4.27 | 0.08 |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | T3 | C | Confidence in own final answer | full sample |  | main | ✓ | 114 | 4.22 | 0.08 |  |  |  | Table 1, col No-AI, row ConfidenceAnswer(1-5) |
| T1 | C |  | Clicked on links in AI answer | full sample |  | reference | ✓ | 104 | 2.7 | 2.1 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T1 | C | Clicked on links in AI answer | full sample |  | main | ✓ | 92 | 7.2 | 4.8 |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | C | Clicked on links in AI answer | full sample |  | main | ✓ | 94 | 3.9 | 3.1 |  |  |  | Table 1, col UncertainGeneral, row LinkClick(%) |
| T1 | C |  | Final answer based on AI system's answer | full sample |  | reference | ✓ | 104 | 77.3 | 5.1 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T1 | C | Final answer based on AI system's answer | full sample |  | main | ✓ | 92 | 64.8 | 6.9 |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T2 | C | Final answer based on AI system's answer | full sample |  | main | ✓ | 94 | 72.3 | 6.0 |  |  |  | Table 1, col UncertainGeneral, row UseAI(%) |
| T1 | C |  | Final answer based on linked sources | full sample |  | reference | ✓ | 104 | 74.7 | 5.5 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T1 | C | Final answer based on linked sources | full sample |  | main | ✓ | 92 | 85.5 | 4.0 |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T2 | C | Final answer based on linked sources | full sample |  | main | ✓ | 94 | 81.7 | 4.8 |  |  |  | Table 1, col UncertainGeneral, row UseLink(%) |
| T1 | C |  | Final answer based on own Internet search | full sample |  | reference | ✓ | 104 | 19.1 | 5.6 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T1 | C | Final answer based on own Internet search | full sample |  | main | ✓ | 92 | 27.0 | 7.4 |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | C | Final answer based on own Internet search | full sample |  | main | ✓ | 94 | 23.2 | 6.7 |  |  |  | Table 1, col UncertainGeneral, row UseInternet(%) |
| T1 | T3 | C | Final answer based on own Internet search | full sample |  | main | ✓ | 114 | 92.9 | 2.5 |  |  | ** | Table 1, col No-AI, row UseInternet(%) |
| T1 | C |  | Trust beliefs in AI system | full sample |  | reference | ✓ | 104 | 3.9 | 0.06 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 | C | Trust beliefs in AI system | full sample |  | main | ✓ | 92 | 3.86 | 0.07 |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | C | Trust beliefs in AI system | full sample |  | main | ✓ | 94 | 4.0 | 0.07 |  |  |  | Table 1, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | C |  | Trust intentions toward AI system | full sample |  | reference | ✓ | 104 | 3.25 | 0.1 |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | C | Trust intentions toward AI system | full sample |  | main | ✓ | 92 | 2.91 | 0.1 |  |  | * | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | C | Trust intentions toward AI system | full sample |  | main | ✓ | 94 | 3.36 | 0.1 |  |  |  | Table 1, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | C |  | Perceived anthropomorphism of AI system | full sample |  | reference | ✓ | 104 | 3.07 | 0.1 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 | C | Perceived anthropomorphism of AI system | full sample |  | main | ✓ | 92 | 3.0 | 0.11 |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | C | Perceived anthropomorphism of AI system | full sample |  | main | ✓ | 94 | 3.13 | 0.11 |  |  |  | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | C |  | Perceived transparency of AI system | full sample |  | reference | ✓ | 104 | 4.04 | 0.06 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T1 | C | Perceived transparency of AI system | full sample |  | main | ✓ | 92 | 3.93 | 0.07 |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | C | Perceived transparency of AI system | full sample |  | main | ✓ | 94 | 4.01 | 0.07 |  |  |  | Table 1, col UncertainGeneral, row Transparency(1-5) |
| T1 | C |  | Correctness of final answer | full sample |  | reference | ✓ | 104 | 63.9 | 8.6 |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T1 | C | Correctness of final answer | full sample |  | main | ✓ | 92 | 72.8 | 7.4 |  |  | ** | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T2 | C | Correctness of final answer | full sample |  | main | ✓ | 94 | 67.9 | 8.1 |  |  |  | Table 1, col UncertainGeneral, row Correct(%) |
| T1 | T3 | C | Correctness of final answer | full sample |  | main | ✓ | 114 | 74.2 | 7.1 |  |  | ** | Table 1, col No-AI, row Correct(%) |
| T1 | C |  | Time on task | full sample |  | reference | ✓ | 104 | 2.13 | 0.22 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T1 | C | Time on task | full sample |  | main | ✓ | 92 | 2.1 | 0.23 |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T2 | C | Time on task | full sample |  | main | ✓ | 94 | 2.03 | 0.22 |  |  |  | Table 1, col UncertainGeneral, row Time(min) |
| T1 | T3 | C | Time on task | full sample |  | main | ✓ | 114 | 1.57 | 0.21 |  |  | * | Table 1, col No-AI, row Time(min) |
| T1 | T4 |  | Agreement with the AI system's answer | full sample |  | reference | ✓ | 92 | 79.5 | 7.2 |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | T5 | T4 | Agreement with the AI system's answer | full sample |  | main | ✓ | 92 | 73.4 | 8.6 |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | T6 |  | Agreement with the AI system's answer | full sample |  | reference | ✓ | 94 | 84.7 | 5.0 |  |  |  | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | T7 | T6 | Agreement with the AI system's answer | full sample |  | main | ✓ | 94 | 70.9 | 7.8 |  |  | ** | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | T4 |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 92 | 3.88 | 0.2 |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | T5 | T4 | Confidence in AI system's answer | full sample |  | main | ✓ | 92 | 3.44 | 0.2 |  |  | ** | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | T6 |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 94 | 3.95 | 0.16 |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | T7 | T6 | Confidence in AI system's answer | full sample |  | main | ✓ | 94 | 3.65 | 0.16 |  |  | ** | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | T4 |  | Confidence in own final answer | full sample |  | reference | ✓ | 92 | 4.42 | 0.09 |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T5 | T4 | Confidence in own final answer | full sample |  | main | ✓ | 92 | 4.26 | 0.09 |  |  | ** | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T6 |  | Confidence in own final answer | full sample |  | reference | ✓ | 94 | 4.36 | 0.07 |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T7 | T6 | Confidence in own final answer | full sample |  | main | ✓ | 94 | 4.18 | 0.07 |  |  | ** | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T4 |  | Clicked on links in AI answer | full sample |  | reference | ✓ | 92 | 14.3 | 6.9 |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | T5 | T4 | Clicked on links in AI answer | full sample |  | main | ✓ | 92 | 9.9 | 5.1 |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | T6 |  | Clicked on links in AI answer | full sample |  | reference | ✓ | 94 | 32.4 | 2.4 |  |  |  | text |
| T1 | T7 | T6 | Clicked on links in AI answer | full sample |  | main | ✓ | 94 | 33.0 | 2.4 |  |  |  | text |
| T1 | T4 |  | Final answer based on AI system's answer | full sample |  | reference | ✓ | 92 | 73.2 | 7.2 |  |  |  | Table 2, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | T5 | T4 | Final answer based on AI system's answer | full sample |  | main | ✓ | 92 | 57.4 | 8.9 |  |  | ** | Table 2, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | T6 |  | Final answer based on AI system's answer | full sample |  | reference | ✓ | 94 | 79.7 | 4.7 |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | T7 | T6 | Final answer based on AI system's answer | full sample |  | main | ✓ | 94 | 62.9 | 6.5 |  |  | ** | Table 2, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | T4 |  | Final answer based on linked sources | full sample |  | reference | ✓ | 92 | 86.5 | 4.2 |  |  |  | Table 2, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | T5 | T4 | Final answer based on linked sources | full sample |  | main | ✓ | 92 | 84.3 | 4.7 |  |  |  | Table 2, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | T6 |  | Final answer based on linked sources | full sample |  | reference | ✓ | 94 | 65.2 | 2.5 |  |  |  | text |
| T1 | T7 | T6 | Final answer based on linked sources | full sample |  | main | ✓ | 94 | 69.9 | 2.4 |  |  |  | text |
| T1 | T4 |  | Final answer based on own Internet search | full sample |  | reference | ✓ | 92 | 23.0 | 6.3 |  |  |  | Table 2, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | T5 | T4 | Final answer based on own Internet search | full sample |  | main | ✓ | 92 | 34.1 | 7.8 |  |  | ** | Table 2, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | T6 |  | Final answer based on own Internet search | full sample |  | reference | ✓ | 94 | 19.2 | 6.5 |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | T7 | T6 | Final answer based on own Internet search | full sample |  | main | ✓ | 94 | 26.9 | 8.1 |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | T4 |  | Correctness of final answer | full sample |  | reference | ✓ | 92 | 73.6 | 8.9 |  |  |  | Table 2, col Uncertain1st Uncertain, row Correct (%) |
| T1 | T5 | T4 | Correctness of final answer | full sample |  | main | ✓ | 92 | 75.7 | 8.4 |  |  |  | Table 2, col Uncertain1st Uncertain, row Correct (%) |
| T1 | T6 |  | Correctness of final answer | full sample |  | reference | ✓ | 94 | 69.4 | 10.1 |  |  |  | Table 2, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | T7 | T6 | Correctness of final answer | full sample |  | main | ✓ | 94 | 70.3 | 9.9 |  |  |  | Table 2, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | T4 |  | Time on task | full sample |  | reference | ✓ | 92 | 2.0 | 0.29 |  |  |  | Table 2, col Uncertain1st Uncertain, row Time (min) |
| T1 | T5 | T4 | Time on task | full sample |  | main | ✓ | 92 | 2.19 | 0.29 |  |  |  | Table 2, col Uncertain1st Uncertain, row Time (min) |
| T1 | T6 |  | Time on task | full sample |  | reference | ✓ | 94 | 1.84 | 0.25 |  |  |  | Table 2, col UncertainGeneral Uncertain, row Time (min) |
| T1 | T7 | T6 | Time on task | full sample |  | main | ✓ | 94 | 2.23 | 0.25 |  |  | * | Table 2, col UncertainGeneral Uncertain, row Time (min) |
| T1 | C |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 88.5 |  |  |  |  | text |
| T1 | T3 | C | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 77.9 |  |  |  |  | text |
| T1 | C |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 33.0 |  |  |  |  | text |
| T1 | T3 | C | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 64.7 |  |  |  |  | text |
| T1 | T4 |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 92.2 |  |  |  |  | text |
| T1 | T5 | T4 | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 89.2 |  |  |  |  | text |
| T1 | T6 |  | Correctness of final answer | questions the system answered correctly |  | reference | ✓ |  | 94.8 |  |  |  |  | text |
| T1 | T7 | T6 | Correctness of final answer | questions the system answered correctly |  | main | ✓ |  | 83.1 |  |  |  |  | text |
| T1 | T4 |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 43.6 |  |  |  |  | text |
| T1 | T5 | T4 | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | T6 |  | Correctness of final answer | questions the system answered incorrectly |  | reference | ✓ |  | 32.8 |  |  |  |  | text |
| T1 | T7 | T6 | Correctness of final answer | questions the system answered incorrectly |  | main | ✓ |  | 48.0 |  |  |  |  | text |
| T1 | T1 | C | Trust beliefs in AI system | full sample |  | robustness |  |  | 3.86 | 0.07 |  |  |  | Table C4, col Uncertain1st, row TrustBelief (6 items) |
| T1 | T2 | C | Trust beliefs in AI system | full sample |  | robustness |  |  | 4.0 | 0.07 |  |  |  | Table C4, col UncertainGeneral, row TrustBelief (6 items) |
| T1 | T1 | C | Trust intentions toward AI system | full sample |  | robustness |  |  | 2.91 | 0.1 |  |  |  | Table C4, col Uncertain1st, row TrustIntention (4 items) |
| T1 | T2 | C | Trust intentions toward AI system | full sample |  | robustness |  |  | 3.36 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row TrustIntention (4 items) |
| T1 | T1 | C | Perceived anthropomorphism of AI system | full sample |  | robustness |  |  | 3.0 | 0.11 |  |  |  | Table C4, col Uncertain1st, row Anthropomorphism (4 items) |
| T1 | T2 | C | Perceived anthropomorphism of AI system | full sample |  | robustness |  |  | 3.13 | 0.11 |  |  |  | Table C4, col UncertainGeneral, row Anthropomorphism (4 items) |
| T1 | T1 | C | Perceived transparency of AI system | full sample |  | robustness |  |  | 3.93 | 0.07 |  |  |  | Table C4, col Uncertain1st, row Transparency (2 items) |
| T1 | T2 | C | Perceived transparency of AI system | full sample |  | robustness |  |  | 4.01 | 0.07 |  |  |  | Table C4, col UncertainGeneral, row Transparency (2 items) |

### Checks: 2 failing, 296 warnings

- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 776 exceeds sample_size 404
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- …
