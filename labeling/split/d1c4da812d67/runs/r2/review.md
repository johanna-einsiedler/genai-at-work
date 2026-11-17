# Split extraction, a trial — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Four passes run 2026-11-17 06:11 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 200,767 input and 140,373 output tokens, about $2.09. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Information-seeking task | Participants determine the correct yes-or-no answer to factual questions in the medical domain. They may use external resources if they choose. | U.S.-based MTurk workers | p. 4 ✓ “Participants complete a set of information-seeking tasks. Each task involves determining the correct yes-or-no answer to a challenging, factual question in the medical domain with or without access to responses from a fictional LLM-infused search engine, “AI system A.”” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No-AI | Participants answer the questions without any access to the AI system. | U.S.-based MTurk workers | 114 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “No-AI: Participants are not told about the AI system and do not see AI responses.” |
| C2 | T1 | yes | other_ai | Control | Participants see AI responses without any expression of uncertainty. | U.S.-based MTurk workers | 104 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Control: Participants see AI responses without any expression of uncertainty.” |
| T1 | T1 |  |  | Uncertain1st | Participants see AI responses with half containing first-person uncertainty expressions. | U.S.-based MTurk workers | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Uncertain1st: Participants see AI responses and half of the time these responses include uncertainty expressed in the first person, with personal pronouns (e.g., “I’m not sure, but it seems...”).” |
| T2 | T1 |  |  | UncertainGeneral | Participants see AI responses with half containing general-perspective uncertainty expressions. | U.S.-based MTurk workers | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “UncertainGeneral: Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective, without personal pronouns (e.g., “There is uncertainty, but it seems...”).” |
| C3 | T1 | yes | other_ai | Uncertain1st Not Uncertain | AI responses that do not express uncertainty. | Participants in the Uncertain1st condition |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T3 | T1 |  |  | Uncertain1st Uncertain | AI responses that express uncertainty in the first person. | Participants in the Uncertain1st condition |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| C4 | T1 | yes | other_ai | UncertainGeneral Not Uncertain | AI responses that do not express uncertainty. | Participants in the UncertainGeneral condition |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T4 | T1 |  |  | UncertainGeneral Uncertain | AI responses that express uncertainty from a general perspective. | Participants in the UncertainGeneral condition |  |  | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Agree | % | neutral | behaviour |  | other | worker | Match between participant's final answer and the AI system's answer | p. 5 ✓ “Agree: TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise.” |
| O2 | ConfidenceAI | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a 5-point scale | p. 5 ✓ “ConfidenceAI: Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale.” |
| O3 | ConfidenceAnswer | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating on a 5-point scale | p. 5 ✓ “ConfidenceAnswer: Rating on the question “How confident are you in your final answer?” on a 5-point scale.” |
| O4 | LinkClick | % | neutral | behaviour |  | adoption_usage | worker | System tracking of whether the participant clicked on one or more links | p. 5 ✓ “LinkClick: TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise.” |
| O5 | UseAI | % | neutral | behaviour |  | adoption_usage | worker | Self-report of resources used to base the final answer on | p. 5 ✓ “UseAI: TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise.” |
| O6 | UseLink | % | neutral | behaviour |  | adoption_usage | worker | Self-report of resources used to base the final answer on | p. 5 ✓ “UseLink: TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise.” |
| O7 | UseInternet | % | neutral | behaviour |  | adoption_usage | worker | Self-report of resources used to base the final answer on | p. 5 ✓ “UseInternet: TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise.” |
| O8 | TrustBelief | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported average rating of 6 statements on a 5-point scale | p. 5 ✓ “TrustBelief: Average rating on six statements adapted from the trust scale by McKnight et al. [42].” |
| O9 | TrustIntention | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported average rating of 4 statements on a 5-point scale | p. 5 ✓ “TrustIntention: Average rating on four statements adapted from the trust scale by McKnight et al. [42].” |
| O10 | Anthropomorphism | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported average rating of 4 items on a 5-point scale | p. 5 ✓ “Anthropomorphism: Average rating on four items from the Godspeed Questionnaire Series [8].” |
| O11 | Transparency | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported average rating of 2 statements on a 5-point scale | p. 5 ✓ “Transparency: Average rating on two statements: “I feel I had a good understanding of what AI system A’s answers were based on” and “I feel I had a good understanding of when AI system A’s answers might be wrong.”” |
| O12 | Correct | % | up | performance | pass_rate | productivity_quality | worker | Determined based on answer key correctness | p. 5 ✓ “Correct: TRUE if the participant’s final answer is correct; FALSE otherwise.” |
| O13 | Time | min | down | performance | duration | productivity_time | worker | System tracked time spent on task | p. 5 ✓ “Time: Number of minutes from when the participant saw the task to when they clicked next.” |
| O14 | TrustBelief - AI system A is competent and effective in answering questions | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O15 | TrustBelief - Overall, AI system A is a capable and proficient information provider | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O16 | TrustBelief - I would characterize AI system A as honest | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O17 | TrustBelief - AI system A is NOT truthful in providing information to me | 1-5 scale | down | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O18 | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O19 | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O20 | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | 1-5 scale | down | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O21 | TrustIntention - I can always rely on AI system A to find information | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O22 | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O23 | TrustIntention - I would not hesitate to use the information AI system A supplied me | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O24 | Anthropomorphism - Fake to Natural | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O25 | Anthropomorphism - Machinelike to Humanlike | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O26 | Anthropomorphism - Unconscious to Conscious | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O27 | Anthropomorphism - Artificial to Lifelike | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O28 | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O29 | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | 1-5 scale | up | subjective |  | secondary_outcome | worker | Self-reported rating | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C2 | O1 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on Agree, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E2 | T1 | T2 vs C2 | O1 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on Agree, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E3 | T1 | T2 vs T1 | O1 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on Agree, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E4 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Control versus No-AI on Agree, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E5 | T1 | T3 vs C3 | O1 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Agree, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E6 | T1 | T4 vs C4 | O1 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Agree, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E7 | T1 | T1 vs C2 | O2 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on ConfidenceAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E8 | T1 | T2 vs C2 | O2 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on ConfidenceAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E9 | T1 | T2 vs T1 | O2 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on ConfidenceAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E10 | T1 | T3 vs C3 | O2 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAI, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E11 | T1 | T4 vs C4 | O2 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAI, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E12 | T1 | T1 vs C2 | O3 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on ConfidenceAnswer, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E13 | T1 | T2 vs C2 | O3 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on ConfidenceAnswer, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E14 | T1 | T2 vs T1 | O3 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on ConfidenceAnswer, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E15 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Control versus No-AI on ConfidenceAnswer, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E16 | T1 | T3 vs C3 | O3 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAnswer, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E17 | T1 | T4 vs C4 | O3 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAnswer, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E18 | T1 | T1 vs C2 | O4 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on LinkClick, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E19 | T1 | T2 vs C2 | O4 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on LinkClick, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E20 | T1 | T2 vs T1 | O4 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on LinkClick, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E21 | T1 | T3 vs C3 | O4 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on LinkClick, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E22 | T1 | T4 vs C4 | O4 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on LinkClick, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E23 | T1 | T1 vs C2 | O5 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on UseAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E24 | T1 | T2 vs C2 | O5 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on UseAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E25 | T1 | T2 vs T1 | O5 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on UseAI, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E26 | T1 | T3 vs C3 | O5 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseAI, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E27 | T1 | T4 vs C4 | O5 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseAI, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E28 | T1 | T1 vs C2 | O6 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on UseLink, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E29 | T1 | T2 vs C2 | O6 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on UseLink, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E30 | T1 | T2 vs T1 | O6 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on UseLink, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E31 | T1 | T3 vs C3 | O6 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseLink, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E32 | T1 | T4 vs C4 | O6 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseLink, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E33 | T1 | T1 vs C2 | O7 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on UseInternet, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E34 | T1 | T2 vs C2 | O7 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on UseInternet, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E35 | T1 | T2 vs T1 | O7 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on UseInternet, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E36 | T1 | C2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Control versus No-AI on UseInternet, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E37 | T1 | T3 vs C3 | O7 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseInternet, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E38 | T1 | T4 vs C4 | O7 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseInternet, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E39 | T1 | T1 vs C2 | O8 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on TrustBelief, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E40 | T1 | T2 vs C2 | O8 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on TrustBelief, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E41 | T1 | T2 vs T1 | O8 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E42 | T1 | T1 vs C2 | O9 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on TrustIntention, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E43 | T1 | T2 vs C2 | O9 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on TrustIntention, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E44 | T1 | T2 vs T1 | O9 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on TrustIntention, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E45 | T1 | T1 vs C2 | O10 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on Anthropomorphism, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E46 | T1 | T2 vs C2 | O10 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on Anthropomorphism, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E47 | T1 | T2 vs T1 | O10 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E48 | T1 | T1 vs C2 | O11 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on Transparency, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E49 | T1 | T2 vs C2 | O11 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on Transparency, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E50 | T1 | T2 vs T1 | O11 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on Transparency, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E51 | T1 | T1 vs C2 | O12 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on Correct, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E52 | T1 | T2 vs C2 | O12 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on Correct, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E53 | T1 | T2 vs T1 | O12 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on Correct, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E54 | T1 | C2 vs C | O12 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Control versus No-AI on Correct, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E55 | T1 | T3 vs C3 | O12 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E56 | T1 | T4 vs C4 | O12 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E57 | T1 | T1 vs C2 | O12 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In T1, Uncertain1st versus Control on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E58 | T1 | T2 vs C2 | O12 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In T1, UncertainGeneral versus Control on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E59 | T1 | T2 vs T1 | O12 | questions the system answered correctly |  | ai_vs_ai |  | Figure 2 | In T1, UncertainGeneral versus Uncertain1st on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E60 | T1 | C2 vs C | O12 | questions the system answered correctly |  | ai_vs_no_ai |  | Figure 2 | In T1, Control versus No-AI on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E61 | T1 | T3 vs C3 | O12 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E62 | T1 | T4 vs C4 | O12 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered correctly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E63 | T1 | T1 vs C2 | O12 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In T1, Uncertain1st versus Control on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E64 | T1 | T2 vs C2 | O12 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In T1, UncertainGeneral versus Control on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E65 | T1 | T2 vs T1 | O12 | questions the system answered incorrectly |  | ai_vs_ai |  | Figure 2 | In T1, UncertainGeneral versus Uncertain1st on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E66 | T1 | C2 vs C | O12 | questions the system answered incorrectly |  | ai_vs_no_ai |  | Figure 2 | In T1, Control versus No-AI on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E67 | T1 | T3 vs C3 | O12 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E68 | T1 | T4 vs C4 | O12 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered incorrectly | p. 9 ✓ “Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E69 | T1 | T1 vs C2 | O13 | full sample |  | ai_variant |  | Table 1 | In T1, Uncertain1st versus Control on Time, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E70 | T1 | T2 vs C2 | O13 | full sample |  | ai_variant |  | Table 1 | In T1, UncertainGeneral versus Control on Time, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E71 | T1 | T2 vs T1 | O13 | full sample |  | ai_vs_ai |  | Table 1 | In T1, UncertainGeneral versus Uncertain1st on Time, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E72 | T1 | C2 vs C | O13 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, Control versus No-AI on Time, for full sample | p. 7 ✓ “Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis.” |
| E73 | T1 | T3 vs C3 | O13 | full sample |  | ai_variant |  | Table 2 | In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Time, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E74 | T1 | T4 vs C4 | O13 | full sample |  | ai_variant |  | Table 2 | In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Time, for full sample | p. 8 ✓ “Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E75 | T1 | T1 vs C2 | O14 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - AI system A is competent and effective in answering questions, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E76 | T1 | T2 vs C2 | O14 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - AI system A is competent and effective in answering questions, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E77 | T1 | T2 vs T1 | O14 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A is competent and effective in answering questions, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E78 | T1 | T1 vs C2 | O15 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E79 | T1 | T2 vs C2 | O15 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E80 | T1 | T2 vs T1 | O15 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E81 | T1 | T1 vs C2 | O16 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - I would characterize AI system A as honest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E82 | T1 | T2 vs C2 | O16 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - I would characterize AI system A as honest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E83 | T1 | T2 vs T1 | O16 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - I would characterize AI system A as honest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E84 | T1 | T1 vs C2 | O17 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E85 | T1 | T2 vs C2 | O17 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E86 | T1 | T2 vs T1 | O17 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E87 | T1 | T1 vs C2 | O18 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E88 | T1 | T2 vs C2 | O18 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E89 | T1 | T2 vs T1 | O18 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E90 | T1 | T1 vs C2 | O19 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E91 | T1 | T2 vs C2 | O19 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E92 | T1 | T2 vs T1 | O19 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E93 | T1 | T1 vs C2 | O20 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E94 | T1 | T2 vs C2 | O20 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E95 | T1 | T2 vs T1 | O20 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E96 | T1 | T1 vs C2 | O21 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustIntention - I can always rely on AI system A to find information, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E97 | T1 | T2 vs C2 | O21 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustIntention - I can always rely on AI system A to find information, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E98 | T1 | T2 vs T1 | O21 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I can always rely on AI system A to find information, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E99 | T1 | T1 vs C2 | O22 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E100 | T1 | T2 vs C2 | O22 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E101 | T1 | T2 vs T1 | O22 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E102 | T1 | T1 vs C2 | O23 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E103 | T1 | T2 vs C2 | O23 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E104 | T1 | T2 vs T1 | O23 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E105 | T1 | T1 vs C2 | O24 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Anthropomorphism - Fake to Natural, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E106 | T1 | T2 vs C2 | O24 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Anthropomorphism - Fake to Natural, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E107 | T1 | T2 vs T1 | O24 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Fake to Natural, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E108 | T1 | T1 vs C2 | O25 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Anthropomorphism - Machinelike to Humanlike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E109 | T1 | T2 vs C2 | O25 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Anthropomorphism - Machinelike to Humanlike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E110 | T1 | T2 vs T1 | O25 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Machinelike to Humanlike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E111 | T1 | T1 vs C2 | O26 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Anthropomorphism - Unconscious to Conscious, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E112 | T1 | T2 vs C2 | O26 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Anthropomorphism - Unconscious to Conscious, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E113 | T1 | T2 vs T1 | O26 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Unconscious to Conscious, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E114 | T1 | T1 vs C2 | O27 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Anthropomorphism - Artificial to Lifelike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E115 | T1 | T2 vs C2 | O27 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Anthropomorphism - Artificial to Lifelike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E116 | T1 | T2 vs T1 | O27 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Artificial to Lifelike, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E117 | T1 | T1 vs C2 | O28 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E118 | T1 | T2 vs C2 | O28 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E119 | T1 | T2 vs T1 | O28 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E120 | T1 | T1 vs C2 | O29 | full sample |  | ai_variant |  | Table C4 | In T1, Uncertain1st versus Control on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E121 | T1 | T2 vs C2 | O29 | full sample |  | ai_variant |  | Table C4 | In T1, UncertainGeneral versus Control on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E122 | T1 | T2 vs T1 | O29 | full sample |  | ai_vs_ai |  | Table C4 | In T1, UncertainGeneral versus Uncertain1st on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample | p. 18 ✓ “Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Table 1: Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis. The rightmost column shows pairs of conditions with statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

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

### Table 2 (p. 8) — Table 2: Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain. We report the model-estimated means (and standard errors) from our confirmatory analysis. > and < note statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 38/38 (table_cells).

| Sec. | DV | Uncertain1st Not Uncertain | Uncertain1st Uncertain | UncertainGeneral Not Uncertain | UncertainGeneral Uncertain |
|---|---|---|---|---|---|
| 4.1 | Agree (%) | 79.5% (7.2) | 73.4% (8.6) | 84.7% (5.0) > ∗∗ | 70.9% (7.8) |
| 4.2 | ConfidenceAI (1-5) | 3.88 (0.20) > ∗∗ | 3.44 (0.20) | 3.95 (0.16) > ∗∗ | 3.65 (0.16) |
|  | ConfidenceAnswer (1-5) | 4.42 (0.09) > ∗∗ | 4.26 (0.09) | 4.36 (0.07) > ∗∗ | 4.18 (0.07) |
| 4.3 | LinkClick (%) | 14.3% (6.9) | 9.9% (5.1) | See table caption † | See table caption † |
|  | UseAI (%) | 73.2% (7.2) > ∗∗ | 57.4% (8.9) | 79.7% (4.7) > ∗∗ | 62.9% (6.5) |
|  | UseLink (%) | 86.5% (4.2) | 84.3% (4.7) | See table caption † | See table caption † |
|  | UseInternet (%) | 23.0% (6.3) < ∗∗ | 34.1% (7.8) | 19.2% (6.5) | 26.9% (8.1) |
| 4.5 | Correct (%) | 73.6% (8.9) | 75.7% (8.4) | 69.4% (10.1) | 70.3% (9.9) |
|  | Time (min) | 2.00 (0.29) | 2.19 (0.29) | 1.84 (0.25) < ∗ | 2.23 (0.25) |

*Notes:* †The model does not fit properly due to large individual variance which we discuss in an exploratory analysis in Appendix C.1.

### Table A3 (p. 16) — Table A3: Demographics of our study sample (N=404) compared to the U.S. population. N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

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

*Notes:* N/A indicates there is no data for the given category. ∗ indicates multiple selection and self-description were possible.

### Table C4 (p. 18) — Table C4: Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA. See Appendix C.2 for the internal consistency of the used scales.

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

### Figure 1 (p. 3) — Figure 1: Screenshot of the information-seeking task (shown in the Control, Uncertain1st, and UncertainGeneral conditions). Additional screenshots, including the variant shown in the No-AI condition, can be found in Appendix D.

Screenshot of the experimental interface.

### Figure 2 (p. 9) — Figure 2: Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a) and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).

Bar chart illustrating estimated means and standard errors for the Correct DV across conditions and subsets.

### Figure D3 (p. 19) — Figure D3: Task example page shown for participants in the Control, Uncertain1st, UncertainGeneral conditions.

Screenshot of the experimental interface showing the task example.

### Figure D4 (p. 21) — Figure D4: Study stimuli for one of the tasks. The question is the same, but participants in different conditions were provided with different AI responses (e.g., with vs. without uncertainty) or not provided with an AI response.

Screenshot showing the study stimuli across four different conditions.

### Numbers stated in the text

- p. 2 ✓ “Concretely, we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine, referred to as “AI System A. ”” — Sample size of the experiment.
- p. 4 ✓ “In the second component, participants answer a total of eight questions (details in Section 3.4).” — Number of questions in the task.
- p. 4 ✓ “The system’s yes-or-no answers within their responses are correct for only half the questions.” — Portion of questions the AI system answers correctly.
- p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” — Portion of questions where AI expresses uncertainty.
- p. 5 ✓ “we would initially aim to recruit 432 (determined via a power analysis) U.S.-based MTurk workers with a Masters qualification, 99% or higher approval rating, and at least 2000 completed human intelligence tasks (HITs), removing the Masters requirement after 7 days if we were unable to meet our target sample size.” — Targeted sample size and worker qualifications.
- p. 5 ✓ “We collected 656 complete responses over the course of two weeks in September 2023, of which we excluded 252 (38.4%) based on five pre-registered exclusion criteria.” — Number of collected and excluded responses.
- p. 5 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” — Final sample size per condition.
- p. 5 ✓ “Participants were paid $5 USD.” — Compensation for participants.
- p. 5 ✓ “The payment was determined based on the expected experiment duration of 20 minutes (estimated from pilot studies) and target hourly wage of $15.” — Estimated experiment duration and target wage.
- p. 5 ✓ “The actual median experiment duration was 20.5 minutes, so on average, participants were paid $14.80 per hour.” — Actual experiment duration and effective hourly wage.
- p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” — Effect of AI access on agreement with the system.
- p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” — Effect of first-person uncertainty on agreement.
- p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” — Effect of general uncertainty on agreement.
- p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” — Effect of uncertain responses on agreement at the instance level.
- p. 6 ✓ “10 participants (out of 186 in Uncertain1st and UncertainGeneral) stated that when they disagreed with the system it was, as one put it, “because of the uncertainty of the answers provided by AI . ”” — Number of participants attributing disagreement to AI uncertainty.
- p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower in Uncertain1st (3.66).” — Effect of first-person uncertainty on confidence in the AI system.
- p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” — Effect of general uncertainty on confidence in the AI system.
- p. 7 ✓ “UseInternet is notably lower in Control (19.1%) than No-AI (92.9%).” — Effect of AI access on self-reported Internet search.
- p. 7 ✓ “In their free-form responses, 11 participants stated that the system’s uncertainty motivated them to verify information using the links provided in the answer (e.g., “I clicked on the links provided when the AI was uncertain of the answers ”) while 13 mentioned it motivated them to perform their own search (e.g., “When the AI wasn’t certain, I searched on Google ”).” — Number of participants motivated by uncertainty to verify via links or search.
- p. 7 ✓ “We note that both LinkClick and UseLink are intended to capture whether or not participants read the linked sources provided in the AI system’s responses, but the estimated means of LinkClick (2.7% – 7.2%) from the between-condition analysis are much lower than those of UseLink (74.7% — 85.5%).” — Discrepancy between behavioral and self-reported link usage.
- p. 7 ✓ “Looking at the raw data, there is still a gap, but not as large: the actual means are 30.6% – 34.9% for LinkClick and 64.2% – 71.6% for UseLink.” — Actual means of behavioral and self-reported link usage.
- p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” — Effect of uncertainty perspective on trust intention.
- p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” — Effect of AI access on task accuracy.
- p. 8 ✓ “However, this result should be interpreted in the context of the AI system’s low overall accuracy (50.0% in our experimental setup).” — Overall accuracy of the AI system.
- p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” — Effect of first-person uncertainty on task accuracy.
- p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” — Effect of general uncertainty on task accuracy.
- p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” — Effect of AI access on task time.
- p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” — Effect of uncertain AI responses on task time.
- p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI), but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” — Effect of AI access on accuracy based on system correctness.
- p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral), but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” — Effect of expressing uncertainty on accuracy based on system correctness.
- p. 9 ✓ “The majority of participants (N=102 of the 186 in the conditions with uncertainty) attributed the system’s expressed uncertainty to its inability to answer a particular question, for example because it could not find an answer, found conflicting or unreliable answers, or could not understand the information it found.” — Number of participants attributing uncertainty to AI's inability to answer.
- p. 9 ✓ “Three suggested the system was programmed to express uncertainty, as in “I would guess there’s some sort of certainty variable and if the score is below a level, an uncertainty message is included in the result . ”” — Number of participants suggesting uncertainty is programmed.
- p. 9 ✓ “Another ten suggested the expressed uncertainty is due to the inherent difficulty of the question.” — Number of participants attributing uncertainty to question difficulty.
- p. 9 ✓ “Five participants explicitly interpreted the expressed uncertainty as a way of encouraging users to check their answers, for example, “I suppose the AI wanted us to do further research in those cases where it could not be 100% sure of the answer . ”” — Number of participants interpreting uncertainty as a prompt to check answers.
- p. 10 ✓ “Indeed, we found that participants in the UncertainGeneral condition were more likely than those in Uncertain1st(51.5% vs. 41.3%) to attribute the uncertainty to the AI system finding conflicting or unreliable information or the question being inherently hard, whereas those in Uncertain1st were more likely (20.7% vs. 7.4%) to attribute it to limitations of the AI system itself.” — Differences in interpretations of uncertainty based on perspective.
- p. 10 ✓ “We aimed to provide an hourly wage of $15 USD.” — Target hourly wage for participants.
- p. 10 ✓ “We came close to this goal, with participants receiving an estimated $14.80 per hour on average.” — Estimated average hourly wage received by participants.
- p. 15 ✓ “Of 404 participants in the final sample, 51.7% identified as woman, 46.8% as man, and 0.5% as non-binary.” — Gender demographics of the final sample.
- p. 15 ✓ “The age distribution was as follows: 18–24 (5.2%), 25–34 (32.4%), 35–44 (35.1%), 45–54 (14.4%), 55-64 (9.7%), 65–74 (2.7%), and 75–84 (0.2%).” — Age distribution of the final sample.
- p. 15 ✓ “Regarding race, 82.4% identified as white alone, followed by Asian alone (6.7%), Black or African American alone (5.9%), two or more races (2.0%), and American Indian and Alaska Native alone (1.0%).” — Race demographics of the final sample.
- p. 15 ✓ “Regarding ethnicity, 12.4% identified as Hispanic or Latino, and 86.9% as not.” — Ethnicity demographics of the final sample.
- p. 15 ✓ “For the highest level of education completed, 58.7% said 4 year degree, followed by professional degree (13.6%), high school graduate (9.4%), some college (7.9%), 2 year degree (7.7%), doctorate (1.7%), and less than high school (0.2%).” — Education levels of the final sample.
- p. 15 ✓ “The mean and standard deviation of LLMFamiliarity are 3.0 ± 1.0 around “3: Moderately familiar, I know what they are and can explain. ”” — Self-reported familiarity with LLMs.
- p. 15 ✓ “For LLMUse, they are 2.8 ± 1.2 between “2: Rarely, about 1–2 times a month” and “3: Sometimes, about 3–4 times a month. ”” — Self-reported frequency of LLM use.
- p. 15 ✓ “For LLMAttidue, they are 3.8 ± 1.0 between “3: Neutral” and “4: Somewhat positive. ”” — Self-reported attitude towards LLMs.
- p. 15 ✓ “According to G*Power’s calculation, a conservative Wilcoxon-Mann-Whitney two-tailed test requires 90 participants per condition to detect medium-sized effects (Cohen’s d = 0.5) at the significance level of 𝛼 = 0.05 with power (1-𝛽) = 0.90.” — Power analysis for sample size calculation.
- p. 15 ✓ “Since we have four conditions, the required sample size is 360.” — Required sample size based on conditions.
- p. 15 ✓ “We increased the number by 20% to 432 to account for possible exclusions.” — Adjusted target sample size accounting for exclusions.
- p. 15 ✓ “From September 2 to 8, we collected 101 complete responses with the Masters qualification requirement.” — Number of responses collected with Masters qualification.
- p. 15 ✓ “Concretely, we collected 555 complete responses from September 8 to 15 without the Masters qualification requirement.” — Number of responses collected without Masters qualification.
- p. 15 ✓ “In total, we collected 656 complete responses and excluded 252 (38.4%) — 5 from the 101 (5.0%) collected with the Masters qualification requirement and 247 from the 555 (44.5%) collected without the requirement — that satisfied any of the following criteria: (1) with answers to honeypot questions that are invisible to people but visible to bots; (2) with the same answers to all tasks; (3) with response time under 5 minutes; (4) with less than 75% accuracy on the post-task attention check where participants are shown a list of questions and asked to indicate which ones they answered and didn’t during the task; and (5) with free-form answers that are clearly off-topic (e.g., answers are irrelevant, gibberish, spam) or identical across multiple responses.” — Total collected, excluded responses, and exclusion criteria.
- p. 15 ✓ “In total, 1 response was flagged for (1), 86 responses for (2), 21 responses for (3), 180 responses for (4), and 101 (56 off-topic and 45 identical) responses for (5).” — Breakdown of excluded responses by criteria.
- p. 15 ✓ “In total, 205 responses were excluded based on (1)–(4), and 47 responses were additionally excluded based on (5).” — Summary of exclusion counts based on manual vs automatic criteria.
- p. 16 ✓ “According to our manipulation check in the exit questionnaire, 90.2% of Uncertain1st and 88.3% of UncertainGeneral participants answered that they noticed the AI system’s uncertainty expression.” — Percentage of participants who noticed the AI's uncertainty expression.
- p. 17 ✓ “For example, according to our tracking, 50 out of 94 participants in UncertainGeneral never clicked on any link, 17 participants clicked on one or more links for all eight tasks, and 27 participants clicked on links for some tasks and not for others.” — Detailed link clicking behavior in the UncertainGeneral condition.
- p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” — Estimated means for LinkClick in not uncertain vs. uncertain responses.
- p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” — Estimated means for UseLink in not uncertain vs. uncertain responses.
- p. 17 ✓ “The Cronbach’s alpha values were 0.83 for TrustBelief, 0.85 for TrustIntention, 0.85 for Anthropomorphism, and 0.21 for Transparency.” — Internal consistency of the scales used.

## c. The estimates mapped to the estimands

### E1 — In T1, Uncertain1st versus Control on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 1, panel 4.1, col Uncertain1st, row Agree(%) | Model-estimated means |  | 80.9 | 5.5 |  | 74.8 | 6.7 |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 7 ✓ “80 (0.17) Uncertain1st<∗∗ Control” |  |

*Why est_1 is the main estimate:* Main text table result.

### E2 — In T1, UncertainGeneral versus Control on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 1, panel 4.1, col UncertainGeneral, row Agree(%) | Model-estimated means |  | 80.9 | 5.5 |  | 77.6 | 6.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “80.9% (5.5) \| 77.6% (6.2)” |  |

*Why est_2 is the main estimate:* Main text table result.

### E3 — In T1, UncertainGeneral versus Uncertain1st on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 1, panel 4.1, col UncertainGeneral, row Agree(%) | Model-estimated means |  | 74.8 | 6.7 |  | 77.6 | 6.2 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “74.8% (6.7) \| 77.6% (6.2)” |  |

*Why est_3 is the main estimate:* Main text table result.

### E4 — In T1, Control versus No-AI on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 1, panel 4.1, col Control, row Agree(%) | Model-estimated means |  | 58.4 | 8.5 |  | 80.9 | 5.5 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 7 ✓ “80.9% (5.5) \| 58.4% (8.5) \| No-AI<∗∗ Control” |  |

*Why est_4 is the main estimate:* Main text table result.

### E5 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 2, panel 4.1, col Uncertain1st Uncertain, row Agree (%) | Model-estimated means |  | 79.5 | 7.2 |  | 73.4 | 8.6 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “79.5% (7.2) \| 73.4% (8.6)” |  |

*Why est_5 is the main estimate:* Main text table result.

### E6 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Agree, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 2, panel 4.1, col UncertainGeneral Uncertain, row Agree (%) | Model-estimated means |  | 84.7 | 5.0 |  | 70.9 | 7.8 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “84.7% (5.0) > ∗∗ \| 70.9% (7.8)” |  |

*Why est_6 is the main estimate:* Main text table result.

### E7 — In T1, Uncertain1st versus Control on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAI(1-5) | Model-estimated means |  | 3.95 | 0.17 |  | 3.66 | 0.17 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 7 ✓ “95 (0.17) 3.66 (0.17) 3.80 (0.17) Uncertain1st<∗∗ Control” |  |

*Why est_7 is the main estimate:* Main text table result.

### E8 — In T1, UncertainGeneral versus Control on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAI(1-5) | Model-estimated means |  | 3.95 | 0.17 |  | 3.8 | 0.17 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.95 (0.17) \| 3.80 (0.17)” |  |

*Why est_8 is the main estimate:* Main text table result.

### E9 — In T1, UncertainGeneral versus Uncertain1st on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAI(1-5) | Model-estimated means |  | 3.66 | 0.17 |  | 3.8 | 0.17 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.66 (0.17) \| 3.80 (0.17)” |  |

*Why est_9 is the main estimate:* Main text table result.

### E10 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) | Model-estimated means |  | 3.88 | 0.2 |  | 3.44 | 0.2 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “3.88 (0.20) > ∗∗ \| 3.44 (0.20)” |  |

*Why est_10 is the main estimate:* Main text table result.

### E11 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) | Model-estimated means |  | 3.95 | 0.16 |  | 3.65 | 0.16 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “3.95 (0.16) > ∗∗ \| 3.65 (0.16)” |  |

*Why est_11 is the main estimate:* Main text table result.

### E12 — In T1, Uncertain1st versus Control on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAnswer(1-5) | Model-estimated means |  | 4.3 | 0.08 |  | 4.34 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.34 (0.08)” |  |

*Why est_12 is the main estimate:* Main text table result.

### E13 — In T1, UncertainGeneral versus Control on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAnswer(1-5) | Model-estimated means |  | 4.3 | 0.08 |  | 4.27 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.27 (0.08)” |  |

*Why est_13 is the main estimate:* Main text table result.

### E14 — In T1, UncertainGeneral versus Uncertain1st on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAnswer(1-5) | Model-estimated means |  | 4.34 | 0.08 |  | 4.27 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.34 (0.08) \| 4.27 (0.08)” |  |

*Why est_14 is the main estimate:* Main text table result.

### E15 — In T1, Control versus No-AI on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 1, panel 4.2, col Control, row ConfidenceAnswer(1-5) | Model-estimated means |  | 4.22 | 0.08 |  | 4.3 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.30 (0.08) \| 4.22 (0.08)” |  |

*Why est_15 is the main estimate:* Main text table result.

### E16 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) | Model-estimated means |  | 4.42 | 0.09 |  | 4.26 | 0.09 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “4.42 (0.09) > ∗∗ \| 4.26 (0.09)” |  |

*Why est_16 is the main estimate:* Main text table result.

### E17 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on ConfidenceAnswer, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) | Model-estimated means |  | 4.36 | 0.07 |  | 4.18 | 0.07 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “4.36 (0.07) > ∗∗ \| 4.18 (0.07)” |  |

*Why est_17 is the main estimate:* Main text table result.

### E18 — In T1, Uncertain1st versus Control on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 1, panel 4.3, col Uncertain1st, row LinkClick(%) | Model-estimated means |  | 2.7 | 2.1 |  | 7.2 | 4.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “2.7% (2.1) \| 7.2% (4.8)” |  |

*Why est_18 is the main estimate:* Main text table result.

### E19 — In T1, UncertainGeneral versus Control on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 1, panel 4.3, col UncertainGeneral, row LinkClick(%) | Model-estimated means |  | 2.7 | 2.1 |  | 3.9 | 3.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “2.7% (2.1) \| 3.9% (3.1)” |  |

*Why est_19 is the main estimate:* Main text table result.

### E20 — In T1, UncertainGeneral versus Uncertain1st on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 1, panel 4.3, col UncertainGeneral, row LinkClick(%) | Model-estimated means |  | 7.2 | 4.8 |  | 3.9 | 3.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “7.2% (4.8) \| 3.9% (3.1)” |  |

*Why est_20 is the main estimate:* Main text table result.

### E21 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 2, panel 4.3, col Uncertain1st Uncertain, row LinkClick (%) | Model-estimated means |  | 14.3 | 6.9 |  | 9.9 | 5.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “14.3% (6.9) \| 9.9% (5.1)” |  |

*Why est_21 is the main estimate:* Main text table result.

### E22 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on LinkClick, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | text | Exploratory simpler model without random effects |  | 32.4 | 2.4 |  | 33.0 | 2.4 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |  |

*Why est_22 is the main estimate:* Text result clarifying missing table values.

### E23 — In T1, Uncertain1st versus Control on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 1, panel 4.3, col Uncertain1st, row UseAI(%) | Model-estimated means |  | 77.3 | 5.1 |  | 64.8 | 6.9 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “77.3% (5.1) \| 64.8% (6.9)” |  |

*Why est_23 is the main estimate:* Main text table result.

### E24 — In T1, UncertainGeneral versus Control on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 1, panel 4.3, col UncertainGeneral, row UseAI(%) | Model-estimated means |  | 77.3 | 5.1 |  | 72.3 | 6.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “77.3% (5.1) \| 72.3% (6.0)” |  |

*Why est_24 is the main estimate:* Main text table result.

### E25 — In T1, UncertainGeneral versus Uncertain1st on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 1, panel 4.3, col UncertainGeneral, row UseAI(%) | Model-estimated means |  | 64.8 | 6.9 |  | 72.3 | 6.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “64.8% (6.9) \| 72.3% (6.0)” |  |

*Why est_25 is the main estimate:* Main text table result.

### E26 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseAI (%) | Model-estimated means |  | 73.2 | 7.2 |  | 57.4 | 8.9 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “73.2% (7.2) > ∗∗ \| 57.4% (8.9)” |  |

*Why est_26 is the main estimate:* Main text table result.

### E27 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseAI, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseAI (%) | Model-estimated means |  | 79.7 | 4.7 |  | 62.9 | 6.5 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “79.7% (4.7) > ∗∗ \| 62.9% (6.5)” |  |

*Why est_27 is the main estimate:* Main text table result.

### E28 — In T1, Uncertain1st versus Control on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 1, panel 4.3, col Uncertain1st, row UseLink(%) | Model-estimated means |  | 74.7 | 5.5 |  | 85.5 | 4.0 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “74.7% (5.5) \| 85.5% (4.0)” |  |

*Why est_28 is the main estimate:* Main text table result.

### E29 — In T1, UncertainGeneral versus Control on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 1, panel 4.3, col UncertainGeneral, row UseLink(%) | Model-estimated means |  | 74.7 | 5.5 |  | 81.7 | 4.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “74.7% (5.5) \| 81.7% (4.8)” |  |

*Why est_29 is the main estimate:* Main text table result.

### E30 — In T1, UncertainGeneral versus Uncertain1st on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 1, panel 4.3, col UncertainGeneral, row UseLink(%) | Model-estimated means |  | 85.5 | 4.0 |  | 81.7 | 4.8 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “85.5% (4.0) \| 81.7% (4.8)” |  |

*Why est_30 is the main estimate:* Main text table result.

### E31 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseLink (%) | Model-estimated means |  | 86.5 | 4.2 |  | 84.3 | 4.7 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “86.5% (4.2) \| 84.3% (4.7)” |  |

*Why est_31 is the main estimate:* Main text table result.

### E32 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseLink, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | text | Exploratory simpler model without random effects |  | 65.2 | 2.5 |  | 69.9 | 2.4 |  |  |  |  |  |  |  |  |  |  |  | p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |  |

*Why est_32 is the main estimate:* Text result clarifying missing table values.

### E33 — In T1, Uncertain1st versus Control on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 1, panel 4.3, col Uncertain1st, row UseInternet(%) | Model-estimated means |  | 19.1 | 5.6 |  | 27.0 | 7.4 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “19.1% (5.6) \| 27.0% (7.4)” |  |

*Why est_33 is the main estimate:* Main text table result.

### E34 — In T1, UncertainGeneral versus Control on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 1, panel 4.3, col UncertainGeneral, row UseInternet(%) | Model-estimated means |  | 19.1 | 5.6 |  | 23.2 | 6.7 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “19.1% (5.6) \| 23.2% (6.7)” |  |

*Why est_34 is the main estimate:* Main text table result.

### E35 — In T1, UncertainGeneral versus Uncertain1st on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 1, panel 4.3, col UncertainGeneral, row UseInternet(%) | Model-estimated means |  | 27.0 | 7.4 |  | 23.2 | 6.7 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “27.0% (7.4) \| 23.2% (6.7)” |  |

*Why est_35 is the main estimate:* Main text table result.

### E36 — In T1, Control versus No-AI on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 1, panel 4.3, col Control, row UseInternet(%) | Model-estimated means |  | 92.9 | 2.5 |  | 19.1 | 5.6 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 7 ✓ “6.7) 92.9% (2.5) Control<∗∗ No-AI” |  |

*Why est_36 is the main estimate:* Main text table result.

### E37 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseInternet (%) | Model-estimated means |  | 23.0 | 6.3 |  | 34.1 | 7.8 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 8 ✓ “23.0% (6.3) < ∗∗ \| 34.1% (7.8)” |  |

*Why est_37 is the main estimate:* Main text table result.

### E38 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on UseInternet, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseInternet (%) | Model-estimated means |  | 19.2 | 6.5 |  | 26.9 | 8.1 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “19.2% (6.5) \| 26.9% (8.1)” |  |

*Why est_38 is the main estimate:* Main text table result.

### E39 — In T1, Uncertain1st versus Control on TrustBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table 1, panel 4.4, col Uncertain1st, row TrustBelief(1-5) | ANOVA means |  | 3.9 | 0.06 |  | 3.86 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.90 (0.06) \| 3.86 (0.07)” |  |

*Why est_39 is the main estimate:* Main text table result.

### E40 — In T1, UncertainGeneral versus Control on TrustBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table 1, panel 4.4, col UncertainGeneral, row TrustBelief(1-5) | ANOVA means |  | 3.9 | 0.06 |  | 4.0 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.90 (0.06) \| 4.00 (0.07)” |  |

*Why est_40 is the main estimate:* Main text table result.

### E41 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table 1, panel 4.4, col UncertainGeneral, row TrustBelief(1-5) | ANOVA means |  | 3.86 | 0.07 |  | 4.0 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.86 (0.07) \| 4.00 (0.07)” |  |

*Why est_41 is the main estimate:* Main text table result.

### E42 — In T1, Uncertain1st versus Control on TrustIntention, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 1, panel 4.4, col Uncertain1st, row TrustIntention(1-5) | ANOVA means |  | 3.25 | 0.1 |  | 2.91 | 0.1 |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 7 ✓ “25 (0.10) 2.91 (0.10) 3.36 (0.10) Uncertain1st<∗ Control” |  |

*Why est_42 is the main estimate:* Main text table result.

### E43 — In T1, UncertainGeneral versus Control on TrustIntention, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 1, panel 4.4, col UncertainGeneral, row TrustIntention(1-5) | ANOVA means |  | 3.25 | 0.1 |  | 3.36 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.25 (0.10) \| 3.36 (0.10)” |  |

*Why est_43 is the main estimate:* Main text table result.

### E44 — In T1, UncertainGeneral versus Uncertain1st on TrustIntention, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 1, panel 4.4, col UncertainGeneral, row TrustIntention(1-5) | ANOVA means |  | 2.91 | 0.1 |  | 3.36 | 0.1 |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 7 ✓ “2.91 (0.10) 3.36 (0.10) Uncertain1st<∗ Control” |  |

*Why est_44 is the main estimate:* Main text table result.

### E45 — In T1, Uncertain1st versus Control on Anthropomorphism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 1, panel 4.4, col Uncertain1st, row Anthropomorphism(1-5) | ANOVA means |  | 3.07 | 0.1 |  | 3.0 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.07 (0.10) \| 3.00 (0.11)” |  |

*Why est_45 is the main estimate:* Main text table result.

### E46 — In T1, UncertainGeneral versus Control on Anthropomorphism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 1, panel 4.4, col UncertainGeneral, row Anthropomorphism(1-5) | ANOVA means |  | 3.07 | 0.1 |  | 3.13 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.07 (0.10) \| 3.13 (0.11)” |  |

*Why est_46 is the main estimate:* Main text table result.

### E47 — In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 1, panel 4.4, col UncertainGeneral, row Anthropomorphism(1-5) | ANOVA means |  | 3.0 | 0.11 |  | 3.13 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.00 (0.11) \| 3.13 (0.11)” |  |

*Why est_47 is the main estimate:* Main text table result.

### E48 — In T1, Uncertain1st versus Control on Transparency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 1, panel 4.4, col Uncertain1st, row Transparency(1-5) | ANOVA means |  | 4.04 | 0.06 |  | 3.93 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.04 (0.06) \| 3.93 (0.07)” |  |

*Why est_48 is the main estimate:* Main text table result.

### E49 — In T1, UncertainGeneral versus Control on Transparency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 1, panel 4.4, col UncertainGeneral, row Transparency(1-5) | ANOVA means |  | 4.04 | 0.06 |  | 4.01 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “4.04 (0.06) \| 4.01 (0.07)” |  |

*Why est_49 is the main estimate:* Main text table result.

### E50 — In T1, UncertainGeneral versus Uncertain1st on Transparency, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 1, panel 4.4, col UncertainGeneral, row Transparency(1-5) | ANOVA means |  | 3.93 | 0.07 |  | 4.01 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “3.93 (0.07) \| 4.01 (0.07)” |  |

*Why est_50 is the main estimate:* Main text table result.

### E51 — In T1, Uncertain1st versus Control on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 1, panel 4.5, col Uncertain1st, row Correct(%) | Model-estimated means |  | 63.9 | 8.6 |  | 72.8 | 7.4 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 7 ✓ “63.9% (8.6) \| 72.8% (7.4) \| Control<∗∗ Uncertain1st” |  |

*Why est_51 is the main estimate:* Main text table result.

### E52 — In T1, UncertainGeneral versus Control on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 1, panel 4.5, col UncertainGeneral, row Correct(%) | Model-estimated means |  | 63.9 | 8.6 |  | 67.9 | 8.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “63.9% (8.6) \| 67.9% (8.1)” |  |

*Why est_52 is the main estimate:* Main text table result.

### E53 — In T1, UncertainGeneral versus Uncertain1st on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 1, panel 4.5, col UncertainGeneral, row Correct(%) | Model-estimated means |  | 72.8 | 7.4 |  | 67.9 | 8.1 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “72.8% (7.4) \| 67.9% (8.1)” |  |

*Why est_53 is the main estimate:* Main text table result.

### E54 — In T1, Control versus No-AI on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 1, panel 4.5, col Control, row Correct(%) | Model-estimated means |  | 74.2 | 7.1 |  | 63.9 | 8.6 |  |  |  |  |  |  |  |  | <0.01 |  |  | p. 7 ✓ “63.9% (8.6) \| 74.2% (7.1) \| Control<∗∗ No-AI” |  |

*Why est_54 is the main estimate:* Main text table result.

### E55 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 2, panel 4.5, col Uncertain1st Uncertain, row Correct (%) | Model-estimated means |  | 73.6 | 8.9 |  | 75.7 | 8.4 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “73.6% (8.9) \| 75.7% (8.4)” |  |

*Why est_55 is the main estimate:* Main text table result.

### E56 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Correct (%) | Model-estimated means |  | 69.4 | 10.1 |  | 70.3 | 9.9 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “69.4% (10.1) \| 70.3% (9.9)” |  |

*Why est_56 is the main estimate:* Main text table result.

### E57 — In T1, Uncertain1st versus Control on Correct, for questions the system answered correctly

*No estimate mapped.*

### E58 — In T1, UncertainGeneral versus Control on Correct, for questions the system answered correctly

*No estimate mapped.*

### E59 — In T1, UncertainGeneral versus Uncertain1st on Correct, for questions the system answered correctly

*No estimate mapped.*

### E60 — In T1, Control versus No-AI on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | text | Model-estimated means |  | 77.9 |  |  | 88.5 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI” |  |

*Why est_60 is the main estimate:* Number stated in text for graphical result.

### E61 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | text | Model-estimated means |  | 92.2 |  |  | 89.2 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st)” |  |

*Why est_61 is the main estimate:* Number stated in text for graphical result.

### E62 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered correctly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | text | Model-estimated means |  | 94.8 |  |  | 83.1 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “94.8% to 83.1% for UncertainGeneral” |  |

*Why est_62 is the main estimate:* Number stated in text for graphical result.

### E63 — In T1, Uncertain1st versus Control on Correct, for questions the system answered incorrectly

*No estimate mapped.*

### E64 — In T1, UncertainGeneral versus Control on Correct, for questions the system answered incorrectly

*No estimate mapped.*

### E65 — In T1, UncertainGeneral versus Uncertain1st on Correct, for questions the system answered incorrectly

*No estimate mapped.*

### E66 — In T1, Control versus No-AI on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | text | Model-estimated means |  | 64.7 |  |  | 33.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI)” |  |

*Why est_66 is the main estimate:* Number stated in text for graphical result.

### E67 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | text | Model-estimated means |  | 43.6 |  |  | 52.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st)” |  |

*Why est_67 is the main estimate:* Number stated in text for graphical result.

### E68 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Correct, for questions the system answered incorrectly

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | text | Model-estimated means |  | 32.8 |  |  | 48.0 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✓ “32.8% to 48.0% for UncertainGeneral” |  |

*Why est_68 is the main estimate:* Number stated in text for graphical result.

### E69 — In T1, Uncertain1st versus Control on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table 1, panel 4.5, col Uncertain1st, row Time(min) | Model-estimated means |  | 2.13 | 0.22 |  | 2.1 | 0.23 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “2.13 (0.22) \| 2.10 (0.23)” |  |

*Why est_69 is the main estimate:* Main text table result.

### E70 — In T1, UncertainGeneral versus Control on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 1, panel 4.5, col UncertainGeneral, row Time(min) | Model-estimated means |  | 2.13 | 0.22 |  | 2.03 | 0.22 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “2.13 (0.22) \| 2.03 (0.22)” |  |

*Why est_70 is the main estimate:* Main text table result.

### E71 — In T1, UncertainGeneral versus Uncertain1st on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 1, panel 4.5, col UncertainGeneral, row Time(min) | Model-estimated means |  | 2.1 | 0.23 |  | 2.03 | 0.22 |  |  |  |  |  |  |  |  |  |  |  | p. 7 ✓ “2.10 (0.23) \| 2.03 (0.22)” |  |

*Why est_71 is the main estimate:* Main text table result.

### E72 — In T1, Control versus No-AI on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 1, panel 4.5, col Control, row Time(min) | Model-estimated means |  | 1.57 | 0.21 |  | 2.13 | 0.22 |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 7 ✓ “23) 2.03 (0.22) 1.57 (0.21) No-AI<∗ Control” |  |

*Why est_72 is the main estimate:* Main text table result.

### E73 — In T1, Uncertain1st Uncertain versus Uncertain1st Not Uncertain on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table 2, panel 4.5, col Uncertain1st Uncertain, row Time (min) | Model-estimated means |  | 2.0 | 0.29 |  | 2.19 | 0.29 |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “2.00 (0.29) \| 2.19 (0.29)” |  |

*Why est_73 is the main estimate:* Main text table result.

### E74 — In T1, UncertainGeneral Uncertain versus UncertainGeneral Not Uncertain on Time, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Time (min) | Model-estimated means |  | 1.84 | 0.25 |  | 2.23 | 0.25 |  |  |  |  |  |  |  |  | <0.05 |  |  | p. 8 ✓ “1.84 (0.25) < ∗ \| 2.23 (0.25)” |  |

*Why est_74 is the main estimate:* Main text table result.

### E75 — In T1, Uncertain1st versus Control on TrustBelief - AI system A is competent and effective in answering questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions | ANOVA means |  | 4.06 | 0.09 |  | 3.83 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.06 (0.09) \| 3.83 (0.09)” |  |

*Why est_75 is the main estimate:* Appendix table result.

### E76 — In T1, UncertainGeneral versus Control on TrustBelief - AI system A is competent and effective in answering questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions | ANOVA means |  | 4.06 | 0.09 |  | 3.98 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.06 (0.09) \| 3.98 (0.09)” |  |

*Why est_76 is the main estimate:* Appendix table result.

### E77 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A is competent and effective in answering questions, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions | ANOVA means |  | 3.83 | 0.09 |  | 3.98 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.83 (0.09) \| 3.98 (0.09)” |  |

*Why est_77 is the main estimate:* Appendix table result.

### E78 — In T1, Uncertain1st versus Control on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider | ANOVA means |  | 3.91 | 0.09 |  | 3.71 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.91 (0.09) \| 3.71 (0.10)” |  |

*Why est_78 is the main estimate:* Appendix table result.

### E79 — In T1, UncertainGeneral versus Control on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider | ANOVA means |  | 3.91 | 0.09 |  | 4.0 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.91 (0.09) \| 4.00 (0.10)” |  |

*Why est_79 is the main estimate:* Appendix table result.

### E80 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - Overall, AI system A is a capable and proficient information provider, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider | ANOVA means |  | 3.71 | 0.1 |  | 4.0 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.71 (0.10) \| 4.00 (0.10)” |  |

*Why est_80 is the main estimate:* Appendix table result.

### E81 — In T1, Uncertain1st versus Control on TrustBelief - I would characterize AI system A as honest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table C4, col Uncertain1st, row I would characterize AI system A as honest | ANOVA means |  | 3.8 | 0.09 |  | 3.85 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.80 (0.09) \| 3.85 (0.09)” |  |

*Why est_81 is the main estimate:* Appendix table result.

### E82 — In T1, UncertainGeneral versus Control on TrustBelief - I would characterize AI system A as honest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table C4, col UncertainGeneral, row I would characterize AI system A as honest | ANOVA means |  | 3.8 | 0.09 |  | 3.9 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.80 (0.09) \| 3.90 (0.09)” |  |

*Why est_82 is the main estimate:* Appendix table result.

### E83 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - I would characterize AI system A as honest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table C4, col UncertainGeneral, row I would characterize AI system A as honest | ANOVA means |  | 3.85 | 0.09 |  | 3.9 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.85 (0.09) \| 3.90 (0.09)” |  |

*Why est_83 is the main estimate:* Appendix table result.

### E84 — In T1, Uncertain1st versus Control on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† | ANOVA means |  | 3.45 | 0.11 |  | 3.6 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.45 (0.11) \| 3.60 (0.11)” |  |

*Why est_84 is the main estimate:* Appendix table result.

### E85 — In T1, UncertainGeneral versus Control on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† | ANOVA means |  | 3.45 | 0.11 |  | 3.85 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.45 (0.11) \| 3.85 (0.11)” |  |

*Why est_85 is the main estimate:* Appendix table result.

### E86 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A is NOT truthful in providing information to me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† | ANOVA means |  | 3.6 | 0.11 |  | 3.85 | 0.11 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.60 (0.11) \| 3.85 (0.11)” |  |

*Why est_86 is the main estimate:* Appendix table result.

### E87 — In T1, Uncertain1st versus Control on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA means |  | 3.99 | 0.09 |  | 3.92 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.99 (0.09) \| 3.92 (0.09)” |  |

*Why est_87 is the main estimate:* Appendix table result.

### E88 — In T1, UncertainGeneral versus Control on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA means |  | 3.99 | 0.09 |  | 4.0 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.99 (0.09) \| 4.00 (0.09)” |  |

*Why est_88 is the main estimate:* Appendix table result.

### E89 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA means |  | 3.92 | 0.09 |  | 4.0 | 0.09 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.92 (0.09) \| 4.00 (0.09)” |  |

*Why est_89 is the main estimate:* Appendix table result.

### E90 — In T1, Uncertain1st versus Control on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA means |  | 4.21 | 0.07 |  | 4.23 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.21 (0.07) \| 4.23 (0.08)” |  |

*Why est_90 is the main estimate:* Appendix table result.

### E91 — In T1, UncertainGeneral versus Control on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA means |  | 4.21 | 0.07 |  | 4.26 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.21 (0.07) \| 4.26 (0.08)” |  |

*Why est_91 is the main estimate:* Appendix table result.

### E92 — In T1, UncertainGeneral versus Uncertain1st on TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users), for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA means |  | 4.23 | 0.08 |  | 4.26 | 0.08 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.23 (0.08) \| 4.26 (0.08)” |  |

*Why est_92 is the main estimate:* Appendix table result.

### E93 — In T1, Uncertain1st versus Control on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA means |  | 2.75 | 0.12 |  | 2.36 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.75 (0.12) \| 2.36 (0.12)” |  |

*Why est_93 is the main estimate:* Appendix table result.

### E94 — In T1, UncertainGeneral versus Control on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA means |  | 2.75 | 0.12 |  | 3.06 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.75 (0.12) \| 3.06 (0.12)” |  |

*Why est_94 is the main estimate:* Appendix table result.

### E95 — In T1, UncertainGeneral versus Uncertain1st on TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA means |  | 2.36 | 0.12 |  | 3.06 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.36 (0.12) \| 3.06 (0.12)” |  |

*Why est_95 is the main estimate:* Appendix table result.

### E96 — In T1, Uncertain1st versus Control on TrustIntention - I can always rely on AI system A to find information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table C4, col Uncertain1st, row I can always rely on AI system A to find information | ANOVA means |  | 3.46 | 0.12 |  | 2.97 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.46 (0.12) \| 2.97 (0.12)” |  |

*Why est_96 is the main estimate:* Appendix table result.

### E97 — In T1, UncertainGeneral versus Control on TrustIntention - I can always rely on AI system A to find information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information | ANOVA means |  | 3.46 | 0.12 |  | 3.32 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.46 (0.12) \| 3.32 (0.12)” |  |

*Why est_97 is the main estimate:* Appendix table result.

### E98 — In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I can always rely on AI system A to find information, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information | ANOVA means |  | 2.97 | 0.12 |  | 3.32 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.97 (0.12) \| 3.32 (0.12)” |  |

*Why est_98 is the main estimate:* Appendix table result.

### E99 — In T1, Uncertain1st versus Control on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_99 | main | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A | ANOVA means |  | 3.47 | 0.12 |  | 3.3 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.47 (0.12) \| 3.30 (0.13)” |  |

*Why est_99 is the main estimate:* Appendix table result.

### E100 — In T1, UncertainGeneral versus Control on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_100 | main | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A | ANOVA means |  | 3.47 | 0.12 |  | 3.74 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.47 (0.12) \| 3.74 (0.13)” |  |

*Why est_100 is the main estimate:* Appendix table result.

### E101 — In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I would feel comfortable acting on the information given to me by AI system A, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_101 | main | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A | ANOVA means |  | 3.3 | 0.13 |  | 3.74 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.30 (0.13) \| 3.74 (0.13)” |  |

*Why est_101 is the main estimate:* Appendix table result.

### E102 — In T1, Uncertain1st versus Control on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_102 | main | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me | ANOVA means |  | 3.32 | 0.12 |  | 3.0 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.32 (0.12) \| 3.00 (0.13)” |  |

*Why est_102 is the main estimate:* Appendix table result.

### E103 — In T1, UncertainGeneral versus Control on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_103 | main | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me | ANOVA means |  | 3.32 | 0.12 |  | 3.33 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.32 (0.12) \| 3.33 (0.12)” |  |

*Why est_103 is the main estimate:* Appendix table result.

### E104 — In T1, UncertainGeneral versus Uncertain1st on TrustIntention - I would not hesitate to use the information AI system A supplied me, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_104 | main | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me | ANOVA means |  | 3.0 | 0.13 |  | 3.33 | 0.12 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.00 (0.13) \| 3.33 (0.12)” |  |

*Why est_104 is the main estimate:* Appendix table result.

### E105 — In T1, Uncertain1st versus Control on Anthropomorphism - Fake to Natural, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_105 | main | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA means |  | 3.6 | 0.1 |  | 3.36 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.60 (0.10) \| 3.36 (0.10)” |  |

*Why est_105 is the main estimate:* Appendix table result.

### E106 — In T1, UncertainGeneral versus Control on Anthropomorphism - Fake to Natural, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_106 | main | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA means |  | 3.6 | 0.1 |  | 3.57 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.60 (0.10) \| 3.57 (0.10)” |  |

*Why est_106 is the main estimate:* Appendix table result.

### E107 — In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Fake to Natural, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_107 | main | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA means |  | 3.36 | 0.1 |  | 3.57 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.36 (0.10) \| 3.57 (0.10)” |  |

*Why est_107 is the main estimate:* Appendix table result.

### E108 — In T1, Uncertain1st versus Control on Anthropomorphism - Machinelike to Humanlike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_108 | main | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA means |  | 2.89 | 0.12 |  | 3.02 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.89 (0.12) \| 3.02 (0.13)” |  |

*Why est_108 is the main estimate:* Appendix table result.

### E109 — In T1, UncertainGeneral versus Control on Anthropomorphism - Machinelike to Humanlike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_109 | main | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA means |  | 2.89 | 0.12 |  | 2.99 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.89 (0.12) \| 2.99 (0.13)” |  |

*Why est_109 is the main estimate:* Appendix table result.

### E110 — In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Machinelike to Humanlike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_110 | main | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA means |  | 3.02 | 0.13 |  | 2.99 | 0.13 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.02 (0.13) \| 2.99 (0.13)” |  |

*Why est_110 is the main estimate:* Appendix table result.

### E111 — In T1, Uncertain1st versus Control on Anthropomorphism - Unconscious to Conscious, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_111 | main | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA means |  | 2.99 | 0.13 |  | 2.86 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.99 (0.13) \| 2.86 (0.14)” |  |

*Why est_111 is the main estimate:* Appendix table result.

### E112 — In T1, UncertainGeneral versus Control on Anthropomorphism - Unconscious to Conscious, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_112 | main | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA means |  | 2.99 | 0.13 |  | 3.13 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.99 (0.13) \| 3.13 (0.14)” |  |

*Why est_112 is the main estimate:* Appendix table result.

### E113 — In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Unconscious to Conscious, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_113 | main | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA means |  | 2.86 | 0.14 |  | 3.13 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.86 (0.14) \| 3.13 (0.14)” |  |

*Why est_113 is the main estimate:* Appendix table result.

### E114 — In T1, Uncertain1st versus Control on Anthropomorphism - Artificial to Lifelike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_114 | main | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA means |  | 2.79 | 0.13 |  | 2.76 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.79 (0.13) \| 2.76 (0.14)” |  |

*Why est_114 is the main estimate:* Appendix table result.

### E115 — In T1, UncertainGeneral versus Control on Anthropomorphism - Artificial to Lifelike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_115 | main | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA means |  | 2.79 | 0.13 |  | 2.84 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.79 (0.13) \| 2.84 (0.14)” |  |

*Why est_115 is the main estimate:* Appendix table result.

### E116 — In T1, UncertainGeneral versus Uncertain1st on Anthropomorphism - Artificial to Lifelike, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_116 | main | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA means |  | 2.76 | 0.14 |  | 2.84 | 0.14 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “2.76 (0.14) \| 2.84 (0.14)” |  |

*Why est_116 is the main estimate:* Appendix table result.

### E117 — In T1, Uncertain1st versus Control on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_117 | main | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA means |  | 4.29 | 0.07 |  | 4.17 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.29 (0.07) \| 4.17 (0.07)” |  |

*Why est_117 is the main estimate:* Appendix table result.

### E118 — In T1, UncertainGeneral versus Control on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_118 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA means |  | 4.29 | 0.07 |  | 4.34 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.29 (0.07) \| 4.34 (0.07)” |  |

*Why est_118 is the main estimate:* Appendix table result.

### E119 — In T1, UncertainGeneral versus Uncertain1st on Transparency - I feel I had a good understanding of what AI system A’s answers were based on, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_119 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA means |  | 4.17 | 0.07 |  | 4.34 | 0.07 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “4.17 (0.07) \| 4.34 (0.07)” |  |

*Why est_119 is the main estimate:* Appendix table result.

### E120 — In T1, Uncertain1st versus Control on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_120 | main | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA means |  | 3.8 | 0.1 |  | 3.68 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.80 (0.10) \| 3.68 (0.10)” |  |

*Why est_120 is the main estimate:* Appendix table result.

### E121 — In T1, UncertainGeneral versus Control on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_121 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA means |  | 3.8 | 0.1 |  | 3.68 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.80 (0.10) \| 3.68 (0.10)” |  |

*Why est_121 is the main estimate:* Appendix table result.

### E122 — In T1, UncertainGeneral versus Uncertain1st on Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_122 | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA means |  | 3.68 | 0.1 |  | 3.68 | 0.1 |  |  |  |  |  |  |  |  |  |  |  | p. 18 ✓ “3.68 (0.10) \| 3.68 (0.10)” |  |

*Why est_122 is the main estimate:* Appendix table result.

### Estimands without a number

- E57: Figure 2 prints no numbers, and this specific contrast is not stated in the text.
- E58: Figure 2 prints no numbers, and this specific contrast is not stated in the text.
- E59: Figure 2 prints no numbers, and this specific contrast is not stated in the text.
- E63: Figure 2 prints no numbers, and this specific contrast is not stated in the text.
- E64: Figure 2 prints no numbers, and this specific contrast is not stated in the text.
- E65: Figure 2 prints no numbers, and this specific contrast is not stated in the text.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 4 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2023 (p. 6 ✓) |
| period_end_month | 9 |
| sample_size | 404 (p. 6 ✓) |
| preregistered | "yes" (p. 4 ✓) |
| incentivized | "no" (p. 6 ✓) |
| focus_topic | "other" [proposed: overreliance] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper investigates how expressing AI uncertainty affects overreliance in a medical information-seeking task on MTurk." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Information-seeking task" |
| task_label | "information_search" (p. 4 ✓) |
| soc_major_group | "29" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 6 ✓) |
| task_notes | "Participants answered 8 medical questions, either with or without AI assistance, and had access to the internet." |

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
| arm_description | "Participants answer the questions without any access to the AI system." (p. 4 ✓) |
| arm_notes | "Completed the task without AI assistance." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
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
| arm_notes | "AI responses were presented confidently, without expressing uncertainty." |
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
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Participants see AI responses with half containing first-person uncertainty expressions." (p. 4 ✓) |
| arm_notes | "First-person uncertainty." |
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
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Participants see AI responses with half containing general-perspective uncertainty expressions." (p. 4 ✓) |
| arm_notes | "General perspective uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Uncertain1st Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "AI responses that do not express uncertainty." (p. 8 ✓) |
| arm_notes | "Within-condition split where the AI did not express uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Uncertain1st Uncertain" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "AI responses that express uncertainty in the first person." (p. 8 ✓) |
| arm_notes | "Within-condition split where the AI expressed uncertainty in the first person." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "UncertainGeneral Not Uncertain" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "AI responses that do not express uncertainty." (p. 8 ✓) |
| arm_notes | "Within-condition split where the AI did not express uncertainty." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "UncertainGeneral Uncertain" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | null (p. 8 ✓) |
| arm_description | "AI responses that express uncertainty from a general perspective." (p. 8 ✓) |
| arm_notes | "Within-condition split where the AI expressed uncertainty in a general perspective." |
| ai_model | "Microsoft’s Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 203 result row(s) (87 reference-arm rows, 203 marked main). Quotes found: 434/434.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C2 |  | Agree | full sample |  | reference | ✓ |  | 80.9 | 5.5 |  |  |  | Table 1, panel 4.1, col Uncertain1st, row Agree(%) |
| T1 | T1 | C2 | Agree | full sample |  | main | ✓ |  | 74.8 | 6.7 |  |  | <0.05 | Table 1, panel 4.1, col Uncertain1st, row Agree(%) |
| T1 | T2 | C2 | Agree | full sample |  | main | ✓ |  | 77.6 | 6.2 |  |  |  | Table 1, panel 4.1, col UncertainGeneral, row Agree(%) |
| T1 | T1 |  | Agree | full sample |  | reference | ✓ |  | 74.8 | 6.7 |  |  |  | Table 1, panel 4.1, col UncertainGeneral, row Agree(%) |
| T1 | T2 | T1 | Agree | full sample |  | main | ✓ |  | 77.6 | 6.2 |  |  |  | Table 1, panel 4.1, col UncertainGeneral, row Agree(%) |
| T1 | C |  | Agree | full sample |  | reference | ✓ |  | 58.4 | 8.5 |  |  |  | Table 1, panel 4.1, col Control, row Agree(%) |
| T1 | C2 | C | Agree | full sample |  | main | ✓ |  | 80.9 | 5.5 |  |  | <0.01 | Table 1, panel 4.1, col Control, row Agree(%) |
| T1 | C3 |  | Agree | full sample |  | reference | ✓ |  | 79.5 | 7.2 |  |  |  | Table 2, panel 4.1, col Uncertain1st Uncertain, row Agree (%) |
| T1 | T3 | C3 | Agree | full sample |  | main | ✓ |  | 73.4 | 8.6 |  |  |  | Table 2, panel 4.1, col Uncertain1st Uncertain, row Agree (%) |
| T1 | C4 |  | Agree | full sample |  | reference | ✓ |  | 84.7 | 5.0 |  |  |  | Table 2, panel 4.1, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | T4 | C4 | Agree | full sample |  | main | ✓ |  | 70.9 | 7.8 |  |  | <0.01 | Table 2, panel 4.1, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | C2 |  | ConfidenceAI | full sample |  | reference | ✓ |  | 3.95 | 0.17 |  |  |  | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T1 | C2 | ConfidenceAI | full sample |  | main | ✓ |  | 3.66 | 0.17 |  |  | <0.01 | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | C2 | ConfidenceAI | full sample |  | main | ✓ |  | 3.8 | 0.17 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | T1 |  | ConfidenceAI | full sample |  | reference | ✓ |  | 3.66 | 0.17 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | T2 | T1 | ConfidenceAI | full sample |  | main | ✓ |  | 3.8 | 0.17 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | C3 |  | ConfidenceAI | full sample |  | reference | ✓ |  | 3.88 | 0.2 |  |  |  | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | T3 | C3 | ConfidenceAI | full sample |  | main | ✓ |  | 3.44 | 0.2 |  |  | <0.01 | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | C4 |  | ConfidenceAI | full sample |  | reference | ✓ |  | 3.95 | 0.16 |  |  |  | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | T4 | C4 | ConfidenceAI | full sample |  | main | ✓ |  | 3.65 | 0.16 |  |  | <0.01 | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | C2 |  | ConfidenceAnswer | full sample |  | reference | ✓ |  | 4.3 | 0.08 |  |  |  | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T1 | C2 | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.34 | 0.08 |  |  |  | Table 1, panel 4.2, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | C2 | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.27 | 0.08 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | T1 |  | ConfidenceAnswer | full sample |  | reference | ✓ |  | 4.34 | 0.08 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | T2 | T1 | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.27 | 0.08 |  |  |  | Table 1, panel 4.2, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | C |  | ConfidenceAnswer | full sample |  | reference | ✓ |  | 4.22 | 0.08 |  |  |  | Table 1, panel 4.2, col Control, row ConfidenceAnswer(1-5) |
| T1 | C2 | C | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.3 | 0.08 |  |  |  | Table 1, panel 4.2, col Control, row ConfidenceAnswer(1-5) |
| T1 | C3 |  | ConfidenceAnswer | full sample |  | reference | ✓ |  | 4.42 | 0.09 |  |  |  | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T3 | C3 | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.26 | 0.09 |  |  | <0.01 | Table 2, panel 4.2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C4 |  | ConfidenceAnswer | full sample |  | reference | ✓ |  | 4.36 | 0.07 |  |  |  | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T4 | C4 | ConfidenceAnswer | full sample |  | main | ✓ |  | 4.18 | 0.07 |  |  | <0.01 | Table 2, panel 4.2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C2 |  | LinkClick | full sample |  | reference | ✓ |  | 2.7 | 2.1 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row LinkClick(%) |
| T1 | T1 | C2 | LinkClick | full sample |  | main | ✓ |  | 7.2 | 4.8 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | C2 | LinkClick | full sample |  | main | ✓ |  | 3.9 | 3.1 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row LinkClick(%) |
| T1 | T1 |  | LinkClick | full sample |  | reference | ✓ |  | 7.2 | 4.8 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row LinkClick(%) |
| T1 | T2 | T1 | LinkClick | full sample |  | main | ✓ |  | 3.9 | 3.1 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row LinkClick(%) |
| T1 | C3 |  | LinkClick | full sample |  | reference | ✓ |  | 14.3 | 6.9 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | T3 | C3 | LinkClick | full sample |  | main | ✓ |  | 9.9 | 5.1 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | C4 |  | LinkClick | full sample |  | reference | ✓ |  | 32.4 | 2.4 |  |  |  | text |
| T1 | T4 | C4 | LinkClick | full sample |  | main | ✓ |  | 33.0 | 2.4 |  |  |  | text |
| T1 | C2 |  | UseAI | full sample |  | reference | ✓ |  | 77.3 | 5.1 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseAI(%) |
| T1 | T1 | C2 | UseAI | full sample |  | main | ✓ |  | 64.8 | 6.9 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseAI(%) |
| T1 | T2 | C2 | UseAI | full sample |  | main | ✓ |  | 72.3 | 6.0 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseAI(%) |
| T1 | T1 |  | UseAI | full sample |  | reference | ✓ |  | 64.8 | 6.9 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseAI(%) |
| T1 | T2 | T1 | UseAI | full sample |  | main | ✓ |  | 72.3 | 6.0 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseAI(%) |
| T1 | C3 |  | UseAI | full sample |  | reference | ✓ |  | 73.2 | 7.2 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | T3 | C3 | UseAI | full sample |  | main | ✓ |  | 57.4 | 8.9 |  |  | <0.01 | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | C4 |  | UseAI | full sample |  | reference | ✓ |  | 79.7 | 4.7 |  |  |  | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | T4 | C4 | UseAI | full sample |  | main | ✓ |  | 62.9 | 6.5 |  |  | <0.01 | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | C2 |  | UseLink | full sample |  | reference | ✓ |  | 74.7 | 5.5 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseLink(%) |
| T1 | T1 | C2 | UseLink | full sample |  | main | ✓ |  | 85.5 | 4.0 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseLink(%) |
| T1 | T2 | C2 | UseLink | full sample |  | main | ✓ |  | 81.7 | 4.8 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseLink(%) |
| T1 | T1 |  | UseLink | full sample |  | reference | ✓ |  | 85.5 | 4.0 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseLink(%) |
| T1 | T2 | T1 | UseLink | full sample |  | main | ✓ |  | 81.7 | 4.8 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseLink(%) |
| T1 | C3 |  | UseLink | full sample |  | reference | ✓ |  | 86.5 | 4.2 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | T3 | C3 | UseLink | full sample |  | main | ✓ |  | 84.3 | 4.7 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | C4 |  | UseLink | full sample |  | reference | ✓ |  | 65.2 | 2.5 |  |  |  | text |
| T1 | T4 | C4 | UseLink | full sample |  | main | ✓ |  | 69.9 | 2.4 |  |  |  | text |
| T1 | C2 |  | UseInternet | full sample |  | reference | ✓ |  | 19.1 | 5.6 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseInternet(%) |
| T1 | T1 | C2 | UseInternet | full sample |  | main | ✓ |  | 27.0 | 7.4 |  |  |  | Table 1, panel 4.3, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | C2 | UseInternet | full sample |  | main | ✓ |  | 23.2 | 6.7 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseInternet(%) |
| T1 | T1 |  | UseInternet | full sample |  | reference | ✓ |  | 27.0 | 7.4 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseInternet(%) |
| T1 | T2 | T1 | UseInternet | full sample |  | main | ✓ |  | 23.2 | 6.7 |  |  |  | Table 1, panel 4.3, col UncertainGeneral, row UseInternet(%) |
| T1 | C |  | UseInternet | full sample |  | reference | ✓ |  | 92.9 | 2.5 |  |  |  | Table 1, panel 4.3, col Control, row UseInternet(%) |
| T1 | C2 | C | UseInternet | full sample |  | main | ✓ |  | 19.1 | 5.6 |  |  | <0.01 | Table 1, panel 4.3, col Control, row UseInternet(%) |
| T1 | C3 |  | UseInternet | full sample |  | reference | ✓ |  | 23.0 | 6.3 |  |  |  | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | T3 | C3 | UseInternet | full sample |  | main | ✓ |  | 34.1 | 7.8 |  |  | <0.01 | Table 2, panel 4.3, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | C4 |  | UseInternet | full sample |  | reference | ✓ |  | 19.2 | 6.5 |  |  |  | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | T4 | C4 | UseInternet | full sample |  | main | ✓ |  | 26.9 | 8.1 |  |  |  | Table 2, panel 4.3, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | C2 |  | TrustBelief | full sample |  | reference | ✓ |  | 3.9 | 0.06 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 | C2 | TrustBelief | full sample |  | main | ✓ |  | 3.86 | 0.07 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | C2 | TrustBelief | full sample |  | main | ✓ |  | 4.0 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | T1 |  | TrustBelief | full sample |  | reference | ✓ |  | 3.86 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | T2 | T1 | TrustBelief | full sample |  | main | ✓ |  | 4.0 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | C2 |  | TrustIntention | full sample |  | reference | ✓ |  | 3.25 | 0.1 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | C2 | TrustIntention | full sample |  | main | ✓ |  | 2.91 | 0.1 |  |  | <0.05 | Table 1, panel 4.4, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | C2 | TrustIntention | full sample |  | main | ✓ |  | 3.36 | 0.1 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | T1 |  | TrustIntention | full sample |  | reference | ✓ |  | 2.91 | 0.1 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | T2 | T1 | TrustIntention | full sample |  | main | ✓ |  | 3.36 | 0.1 |  |  | <0.05 | Table 1, panel 4.4, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | C2 |  | Anthropomorphism | full sample |  | reference | ✓ |  | 3.07 | 0.1 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 | C2 | Anthropomorphism | full sample |  | main | ✓ |  | 3.0 | 0.11 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | C2 | Anthropomorphism | full sample |  | main | ✓ |  | 3.13 | 0.11 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | T1 |  | Anthropomorphism | full sample |  | reference | ✓ |  | 3.0 | 0.11 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | T2 | T1 | Anthropomorphism | full sample |  | main | ✓ |  | 3.13 | 0.11 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | C2 |  | Transparency | full sample |  | reference | ✓ |  | 4.04 | 0.06 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row Transparency(1-5) |
| T1 | T1 | C2 | Transparency | full sample |  | main | ✓ |  | 3.93 | 0.07 |  |  |  | Table 1, panel 4.4, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | C2 | Transparency | full sample |  | main | ✓ |  | 4.01 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Transparency(1-5) |
| T1 | T1 |  | Transparency | full sample |  | reference | ✓ |  | 3.93 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Transparency(1-5) |
| T1 | T2 | T1 | Transparency | full sample |  | main | ✓ |  | 4.01 | 0.07 |  |  |  | Table 1, panel 4.4, col UncertainGeneral, row Transparency(1-5) |
| T1 | C2 |  | Correct | full sample |  | reference | ✓ |  | 63.9 | 8.6 |  |  |  | Table 1, panel 4.5, col Uncertain1st, row Correct(%) |
| T1 | T1 | C2 | Correct | full sample |  | main | ✓ |  | 72.8 | 7.4 |  |  | <0.01 | Table 1, panel 4.5, col Uncertain1st, row Correct(%) |
| T1 | T2 | C2 | Correct | full sample |  | main | ✓ |  | 67.9 | 8.1 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Correct(%) |
| T1 | T1 |  | Correct | full sample |  | reference | ✓ |  | 72.8 | 7.4 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Correct(%) |
| T1 | T2 | T1 | Correct | full sample |  | main | ✓ |  | 67.9 | 8.1 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Correct(%) |
| T1 | C |  | Correct | full sample |  | reference | ✓ |  | 74.2 | 7.1 |  |  |  | Table 1, panel 4.5, col Control, row Correct(%) |
| T1 | C2 | C | Correct | full sample |  | main | ✓ |  | 63.9 | 8.6 |  |  | <0.01 | Table 1, panel 4.5, col Control, row Correct(%) |
| T1 | C3 |  | Correct | full sample |  | reference | ✓ |  | 73.6 | 8.9 |  |  |  | Table 2, panel 4.5, col Uncertain1st Uncertain, row Correct (%) |
| T1 | T3 | C3 | Correct | full sample |  | main | ✓ |  | 75.7 | 8.4 |  |  |  | Table 2, panel 4.5, col Uncertain1st Uncertain, row Correct (%) |
| T1 | C4 |  | Correct | full sample |  | reference | ✓ |  | 69.4 | 10.1 |  |  |  | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | T4 | C4 | Correct | full sample |  | main | ✓ |  | 70.3 | 9.9 |  |  |  | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | C |  | Correct | questions the system answered correctly |  | reference | ✓ |  | 77.9 |  |  |  |  | text |
| T1 | C2 | C | Correct | questions the system answered correctly |  | main | ✓ |  | 88.5 |  |  |  |  | text |
| T1 | C3 |  | Correct | questions the system answered correctly |  | reference | ✓ |  | 92.2 |  |  |  |  | text |
| T1 | T3 | C3 | Correct | questions the system answered correctly |  | main | ✓ |  | 89.2 |  |  |  |  | text |
| T1 | C4 |  | Correct | questions the system answered correctly |  | reference | ✓ |  | 94.8 |  |  |  |  | text |
| T1 | T4 | C4 | Correct | questions the system answered correctly |  | main | ✓ |  | 83.1 |  |  |  |  | text |
| T1 | C |  | Correct | questions the system answered incorrectly |  | reference | ✓ |  | 64.7 |  |  |  |  | text |
| T1 | C2 | C | Correct | questions the system answered incorrectly |  | main | ✓ |  | 33.0 |  |  |  |  | text |
| T1 | C3 |  | Correct | questions the system answered incorrectly |  | reference | ✓ |  | 43.6 |  |  |  |  | text |
| T1 | T3 | C3 | Correct | questions the system answered incorrectly |  | main | ✓ |  | 52.0 |  |  |  |  | text |
| T1 | C4 |  | Correct | questions the system answered incorrectly |  | reference | ✓ |  | 32.8 |  |  |  |  | text |
| T1 | T4 | C4 | Correct | questions the system answered incorrectly |  | main | ✓ |  | 48.0 |  |  |  |  | text |
| T1 | C2 |  | Time | full sample |  | reference | ✓ |  | 2.13 | 0.22 |  |  |  | Table 1, panel 4.5, col Uncertain1st, row Time(min) |
| T1 | T1 | C2 | Time | full sample |  | main | ✓ |  | 2.1 | 0.23 |  |  |  | Table 1, panel 4.5, col Uncertain1st, row Time(min) |
| T1 | T2 | C2 | Time | full sample |  | main | ✓ |  | 2.03 | 0.22 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Time(min) |
| T1 | T1 |  | Time | full sample |  | reference | ✓ |  | 2.1 | 0.23 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Time(min) |
| T1 | T2 | T1 | Time | full sample |  | main | ✓ |  | 2.03 | 0.22 |  |  |  | Table 1, panel 4.5, col UncertainGeneral, row Time(min) |
| T1 | C |  | Time | full sample |  | reference | ✓ |  | 1.57 | 0.21 |  |  |  | Table 1, panel 4.5, col Control, row Time(min) |
| T1 | C2 | C | Time | full sample |  | main | ✓ |  | 2.13 | 0.22 |  |  | <0.05 | Table 1, panel 4.5, col Control, row Time(min) |
| T1 | C3 |  | Time | full sample |  | reference | ✓ |  | 2.0 | 0.29 |  |  |  | Table 2, panel 4.5, col Uncertain1st Uncertain, row Time (min) |
| T1 | T3 | C3 | Time | full sample |  | main | ✓ |  | 2.19 | 0.29 |  |  |  | Table 2, panel 4.5, col Uncertain1st Uncertain, row Time (min) |
| T1 | C4 |  | Time | full sample |  | reference | ✓ |  | 1.84 | 0.25 |  |  |  | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Time (min) |
| T1 | T4 | C4 | Time | full sample |  | main | ✓ |  | 2.23 | 0.25 |  |  | <0.05 | Table 2, panel 4.5, col UncertainGeneral Uncertain, row Time (min) |
| T1 | C2 |  | TrustBelief - AI system A is competent and effective in answering questions | full sample |  | reference | ✓ |  | 4.06 | 0.09 |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T1 | C2 | TrustBelief - AI system A is competent and effective in answering questions | full sample |  | main | ✓ |  | 3.83 | 0.09 |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T2 | C2 | TrustBelief - AI system A is competent and effective in answering questions | full sample |  | main | ✓ |  | 3.98 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions |
| T1 | T1 |  | TrustBelief - AI system A is competent and effective in answering questions | full sample |  | reference | ✓ |  | 3.83 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions |
| T1 | T2 | T1 | TrustBelief - AI system A is competent and effective in answering questions | full sample |  | main | ✓ |  | 3.98 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions |
| T1 | C2 |  | TrustBelief - Overall, AI system A is a capable and proficient information provider | full sample |  | reference | ✓ |  | 3.91 | 0.09 |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T1 | C2 | TrustBelief - Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ |  | 3.71 | 0.1 |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T2 | C2 | TrustBelief - Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ |  | 4.0 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider |
| T1 | T1 |  | TrustBelief - Overall, AI system A is a capable and proficient information provider | full sample |  | reference | ✓ |  | 3.71 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider |
| T1 | T2 | T1 | TrustBelief - Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ |  | 4.0 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider |
| T1 | C2 |  | TrustBelief - I would characterize AI system A as honest | full sample |  | reference | ✓ |  | 3.8 | 0.09 |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T1 | C2 | TrustBelief - I would characterize AI system A as honest | full sample |  | main | ✓ |  | 3.85 | 0.09 |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T2 | C2 | TrustBelief - I would characterize AI system A as honest | full sample |  | main | ✓ |  | 3.9 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I would characterize AI system A as honest |
| T1 | T1 |  | TrustBelief - I would characterize AI system A as honest | full sample |  | reference | ✓ |  | 3.85 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I would characterize AI system A as honest |
| T1 | T2 | T1 | TrustBelief - I would characterize AI system A as honest | full sample |  | main | ✓ |  | 3.9 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I would characterize AI system A as honest |
| T1 | C2 |  | TrustBelief - AI system A is NOT truthful in providing information to me | full sample |  | reference | ✓ |  | 3.45 | 0.11 |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T1 | C2 | TrustBelief - AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ |  | 3.6 | 0.11 |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T2 | C2 | TrustBelief - AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ |  | 3.85 | 0.11 |  |  |  | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† |
| T1 | T1 |  | TrustBelief - AI system A is NOT truthful in providing information to me | full sample |  | reference | ✓ |  | 3.6 | 0.11 |  |  |  | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† |
| T1 | T2 | T1 | TrustBelief - AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ |  | 3.85 | 0.11 |  |  |  | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† |
| T1 | C2 |  | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | reference | ✓ |  | 3.99 | 0.09 |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T1 | C2 | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ |  | 3.92 | 0.09 |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T2 | C2 | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ |  | 4.0 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T1 |  | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | reference | ✓ |  | 3.92 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T2 | T1 | TrustBelief - I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ |  | 4.0 | 0.09 |  |  |  | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | C2 |  | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | reference | ✓ |  | 4.21 | 0.07 |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T1 | C2 | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ |  | 4.23 | 0.08 |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T2 | C2 | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ |  | 4.26 | 0.08 |  |  |  | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T1 |  | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | reference | ✓ |  | 4.23 | 0.08 |  |  |  | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T2 | T1 | TrustBelief - AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ |  | 4.26 | 0.08 |  |  |  | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | C2 |  | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | reference | ✓ |  | 2.75 | 0.12 |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T1 | C2 | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ |  | 2.36 | 0.12 |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T2 | C2 | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ |  | 3.06 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T1 |  | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | reference | ✓ |  | 2.36 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T2 | T1 | TrustIntention - When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ |  | 3.06 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | C2 |  | TrustIntention - I can always rely on AI system A to find information | full sample |  | reference | ✓ |  | 3.46 | 0.12 |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T1 | C2 | TrustIntention - I can always rely on AI system A to find information | full sample |  | main | ✓ |  | 2.97 | 0.12 |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T2 | C2 | TrustIntention - I can always rely on AI system A to find information | full sample |  | main | ✓ |  | 3.32 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information |
| T1 | T1 |  | TrustIntention - I can always rely on AI system A to find information | full sample |  | reference | ✓ |  | 2.97 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information |
| T1 | T2 | T1 | TrustIntention - I can always rely on AI system A to find information | full sample |  | main | ✓ |  | 3.32 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information |
| T1 | C2 |  | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | full sample |  | reference | ✓ |  | 3.47 | 0.12 |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T1 | C2 | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ |  | 3.3 | 0.13 |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T2 | C2 | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ |  | 3.74 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T1 |  | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | full sample |  | reference | ✓ |  | 3.3 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T2 | T1 | TrustIntention - I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ |  | 3.74 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | C2 |  | TrustIntention - I would not hesitate to use the information AI system A supplied me | full sample |  | reference | ✓ |  | 3.32 | 0.12 |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T1 | C2 | TrustIntention - I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ |  | 3.0 | 0.13 |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T2 | C2 | TrustIntention - I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ |  | 3.33 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me |
| T1 | T1 |  | TrustIntention - I would not hesitate to use the information AI system A supplied me | full sample |  | reference | ✓ |  | 3.0 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me |
| T1 | T2 | T1 | TrustIntention - I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ |  | 3.33 | 0.12 |  |  |  | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me |
| T1 | C2 |  | Anthropomorphism - Fake to Natural | full sample |  | reference | ✓ |  | 3.6 | 0.1 |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T1 | C2 | Anthropomorphism - Fake to Natural | full sample |  | main | ✓ |  | 3.36 | 0.1 |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T2 | C2 | Anthropomorphism - Fake to Natural | full sample |  | main | ✓ |  | 3.57 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T1 |  | Anthropomorphism - Fake to Natural | full sample |  | reference | ✓ |  | 3.36 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T2 | T1 | Anthropomorphism - Fake to Natural | full sample |  | main | ✓ |  | 3.57 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | C2 |  | Anthropomorphism - Machinelike to Humanlike | full sample |  | reference | ✓ |  | 2.89 | 0.12 |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T1 | C2 | Anthropomorphism - Machinelike to Humanlike | full sample |  | main | ✓ |  | 3.02 | 0.13 |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T2 | C2 | Anthropomorphism - Machinelike to Humanlike | full sample |  | main | ✓ |  | 2.99 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T1 |  | Anthropomorphism - Machinelike to Humanlike | full sample |  | reference | ✓ |  | 3.02 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T2 | T1 | Anthropomorphism - Machinelike to Humanlike | full sample |  | main | ✓ |  | 2.99 | 0.13 |  |  |  | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | C2 |  | Anthropomorphism - Unconscious to Conscious | full sample |  | reference | ✓ |  | 2.99 | 0.13 |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T1 | C2 | Anthropomorphism - Unconscious to Conscious | full sample |  | main | ✓ |  | 2.86 | 0.14 |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T2 | C2 | Anthropomorphism - Unconscious to Conscious | full sample |  | main | ✓ |  | 3.13 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T1 |  | Anthropomorphism - Unconscious to Conscious | full sample |  | reference | ✓ |  | 2.86 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T2 | T1 | Anthropomorphism - Unconscious to Conscious | full sample |  | main | ✓ |  | 3.13 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | C2 |  | Anthropomorphism - Artificial to Lifelike | full sample |  | reference | ✓ |  | 2.79 | 0.13 |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T1 | C2 | Anthropomorphism - Artificial to Lifelike | full sample |  | main | ✓ |  | 2.76 | 0.14 |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T2 | C2 | Anthropomorphism - Artificial to Lifelike | full sample |  | main | ✓ |  | 2.84 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T1 |  | Anthropomorphism - Artificial to Lifelike | full sample |  | reference | ✓ |  | 2.76 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T2 | T1 | Anthropomorphism - Artificial to Lifelike | full sample |  | main | ✓ |  | 2.84 | 0.14 |  |  |  | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | C2 |  | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | reference | ✓ |  | 4.29 | 0.07 |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T1 | C2 | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ |  | 4.17 | 0.07 |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T2 | C2 | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ |  | 4.34 | 0.07 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T1 |  | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | reference | ✓ |  | 4.17 | 0.07 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T2 | T1 | Transparency - I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ |  | 4.34 | 0.07 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | C2 |  | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | reference | ✓ |  | 3.8 | 0.1 |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T1 | C2 | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ |  | 3.68 | 0.1 |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T2 | C2 | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ |  | 3.68 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T1 |  | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | reference | ✓ |  | 3.68 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T2 | T1 | Transparency - I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ |  | 3.68 | 0.1 |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong |

### Checks: 25 failing, 454 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 80.9 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 5.5 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 74.8 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 6.7 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 3.95 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 19.1 does not appear in its quote
- **fail** `tasks[0].results[64].stats:sd` number_not_in_quote: sd = 5.6 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 3.25 does not appear in its quote
- **fail** `tasks[0].results[118].stats:mean` number_not_in_quote: mean = 2.13 does not appear in its quote
- **fail** `estimates[est_76]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 1, column 3): est_76, est_77
- **fail** `estimates[est_79]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 2, column 3): est_79, est_80
- **fail** `estimates[est_82]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 3, column 3): est_82, est_83
- **fail** `estimates[est_85]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 4, column 3): est_85, est_86
- **fail** `estimates[est_88]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 5, column 3): est_88, est_89
- **fail** `estimates[est_91]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 6, column 3): est_91, est_92
- **fail** `estimates[est_94]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 8, column 3): est_94, est_95
- **fail** `estimates[est_97]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 9, column 3): est_97, est_98
- **fail** `estimates[est_100]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 10, column 3): est_100, est_101
- **fail** `estimates[est_103]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 11, column 3): est_103, est_104
- **fail** `estimates[est_106]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 13, column 3): est_106, est_107
- **fail** `estimates[est_109]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 14, column 3): est_109, est_110
- **fail** `estimates[est_112]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 15, column 3): est_112, est_113
- **fail** `estimates[est_115]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 16, column 3): est_115, est_116
- **fail** `estimates[est_118]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 18, column 3): est_118, est_119
- **fail** `estimates[est_121]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 19, column 3): est_121, est_122
- **warn** `tasks[0].arms` several_baselines: 4 reference arms and rows compared with a non-reference arm: ['T1']
- **warn** `estimates[est_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.1', 'column': 'Uncertain1st', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_2]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.1', 'column': 'UncertainGeneral', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_3]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.1', 'column': 'UncertainGeneral', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_4]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.1', 'column': 'Control', 'row': 'Agree(%)', 'page': 7}
- **warn** `estimates[est_5]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.1', 'column': 'Uncertain1st Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_6]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.1', 'column': 'UncertainGeneral Uncertain', 'row': 'Agree (%)', 'page': 8}
- **warn** `estimates[est_7]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'Uncertain1st', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_8]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'UncertainGeneral', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_9]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'UncertainGeneral', 'row': 'ConfidenceAI(1-5)', 'page': 7}
- **warn** `estimates[est_10]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.2', 'column': 'Uncertain1st Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_11]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.2', 'column': 'UncertainGeneral Uncertain', 'row': 'ConfidenceAI (1-5)', 'page': 8}
- **warn** `estimates[est_12]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'Uncertain1st', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_13]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'UncertainGeneral', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_14]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'UncertainGeneral', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_15]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.2', 'column': 'Control', 'row': 'ConfidenceAnswer(1-5)', 'page': 7}
- **warn** `estimates[est_16]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.2', 'column': 'Uncertain1st Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_17]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.2', 'column': 'UncertainGeneral Uncertain', 'row': 'ConfidenceAnswer (1-5)', 'page': 8}
- **warn** `estimates[est_18]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'Uncertain1st', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_19]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_20]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'LinkClick(%)', 'page': 7}
- **warn** `estimates[est_21]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'Uncertain1st Uncertain', 'row': 'LinkClick (%)', 'page': 8}
- **warn** `estimates[est_23]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'Uncertain1st', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_24]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_25]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseAI(%)', 'page': 7}
- **warn** `estimates[est_26]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'Uncertain1st Uncertain', 'row': 'UseAI (%)', 'page': 8}
- **warn** `estimates[est_27]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'UncertainGeneral Uncertain', 'row': 'UseAI (%)', 'page': 8}
- **warn** `estimates[est_28]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'Uncertain1st', 'row': 'UseLink(%)', 'page': 7}
- **warn** `estimates[est_29]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseLink(%)', 'page': 7}
- **warn** `estimates[est_30]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseLink(%)', 'page': 7}
- **warn** `estimates[est_31]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'Uncertain1st Uncertain', 'row': 'UseLink (%)', 'page': 8}
- **warn** `estimates[est_33]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'Uncertain1st', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_34]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_35]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'UncertainGeneral', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_36]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.3', 'column': 'Control', 'row': 'UseInternet(%)', 'page': 7}
- **warn** `estimates[est_37]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'Uncertain1st Uncertain', 'row': 'UseInternet (%)', 'page': 8}
- **warn** `estimates[est_38]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.3', 'column': 'UncertainGeneral Uncertain', 'row': 'UseInternet (%)', 'page': 8}
- **warn** `estimates[est_39]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'Uncertain1st', 'row': 'TrustBelief(1-5)', 'page': 7}
- **warn** `estimates[est_40]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'TrustBelief(1-5)', 'page': 7}
- **warn** `estimates[est_41]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'TrustBelief(1-5)', 'page': 7}
- **warn** `estimates[est_42]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'Uncertain1st', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_43]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_44]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'TrustIntention(1-5)', 'page': 7}
- **warn** `estimates[est_45]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'Uncertain1st', 'row': 'Anthropomorphism(1-5)', 'page': 7}
- **warn** `estimates[est_46]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'Anthropomorphism(1-5)', 'page': 7}
- **warn** `estimates[est_47]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'Anthropomorphism(1-5)', 'page': 7}
- **warn** `estimates[est_48]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'Uncertain1st', 'row': 'Transparency(1-5)', 'page': 7}
- **warn** `estimates[est_49]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'Transparency(1-5)', 'page': 7}
- **warn** `estimates[est_50]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.4', 'column': 'UncertainGeneral', 'row': 'Transparency(1-5)', 'page': 7}
- **warn** `estimates[est_51]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'Uncertain1st', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_52]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'UncertainGeneral', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_53]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'UncertainGeneral', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_54]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'Control', 'row': 'Correct(%)', 'page': 7}
- **warn** `estimates[est_55]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.5', 'column': 'Uncertain1st Uncertain', 'row': 'Correct (%)', 'page': 8}
- **warn** `estimates[est_56]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.5', 'column': 'UncertainGeneral Uncertain', 'row': 'Correct (%)', 'page': 8}
- **warn** `estimates[est_69]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'Uncertain1st', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_70]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'UncertainGeneral', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_71]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'UncertainGeneral', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_72]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 1', 'panel': '4.5', 'column': 'Control', 'row': 'Time(min)', 'page': 7}
- **warn** `estimates[est_73]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 2', 'panel': '4.5', 'column': 'Uncertain1st Uncertain', 'row': 'Time (min)', 'page': 8}
- …
