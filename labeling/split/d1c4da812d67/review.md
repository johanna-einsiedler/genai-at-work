# Split extraction, a trial — "I'm Not Sure, But...": Examining the Impact of Large Language Models' Uncertainty Expression on User Reliance and Trust (d1c4da812d67)

Four passes run 2026-11-17 04:59 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 201,026 input and 145,303 output tokens, about $2.15. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Medical information-seeking task | Participants complete a set of 8 medical information-seeking tasks to determine the correct yes-or-no answer to a factual question in the medical domain, with or without access to an AI system's responses. | 404 U.S.-based MTurk workers | p. 2 ✓ “we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other_ai | Control | AI responses without any expression of uncertainty | U.S.-based MTurk workers assigned to the Control condition | 104 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Control: Participants see AI responses without any expression of uncertainty.” |
| C2 | T1 | yes | no_ai_concurrent | No-AI | Not told about the AI system and do not see AI responses | U.S.-based MTurk workers assigned to the No-AI condition | 114 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “No-AI: Participants are not told about the AI system and do not see AI responses.” |
| T1 | T1 |  |  | Uncertain1st | AI responses with uncertainty expressed in the first person half of the time | U.S.-based MTurk workers assigned to the Uncertain1st condition | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “Uncertain1st: Participants see AI responses and half of the time these responses include uncertainty expressed in the first person, with personal pronouns” |
| T2 | T1 |  |  | UncertainGeneral | AI responses with uncertainty expressed in a general perspective half of the time | U.S.-based MTurk workers assigned to the UncertainGeneral condition | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 4 ✓ “UncertainGeneral: Participants see AI responses and half of the time these responses include uncertainty expressed in a general perspective, without personal pronouns” |
| C3 | T1 | yes | other_ai | Uncertain1st - Not Uncertain instances | Instances with AI answers that are not uncertain | U.S.-based MTurk workers assigned to the Uncertain1st condition | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T3 | T1 |  |  | Uncertain1st - Uncertain instances | Instances with AI answers that include uncertainty expressed in the first person | U.S.-based MTurk workers assigned to the Uncertain1st condition | 92 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| C4 | T1 | yes | other_ai | UncertainGeneral - Not Uncertain instances | Instances with AI answers that are not uncertain | U.S.-based MTurk workers assigned to the UncertainGeneral condition | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| T4 | T1 |  |  | UncertainGeneral - Uncertain instances | Instances with AI answers that include uncertainty expressed in a general perspective | U.S.-based MTurk workers assigned to the UncertainGeneral condition | 94 | p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” | p. 8 ✓ “For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Agreement with AI system's answer | percentage | neutral | behaviour |  | adoption_usage | worker | whether the participant's final answer is the same as the AI system's answer | p. 5 ✓ “Agree: TRUE if the participant’s final answer is the same as the AI system’s answer; FALSE otherwise.” |
| O2 | Accuracy of the final answer | percentage | up | performance | pass_rate | productivity_quality | output | whether the participant's final answer is correct | p. 5 ✓ “Correct: TRUE if the participant’s final answer is correct; FALSE otherwise.” |
| O3 | Time taken to complete the task | minutes | down | performance | duration | productivity_time | worker | Number of minutes from when the participant saw the task to when they clicked next | p. 5 ✓ “Time: Number of minutes from when the participant saw the task to when they clicked next.” |
| O4 | Clicking on one or more links in the system's answer | percentage | neutral | behaviour |  | adoption_usage | worker | whether the participant clicks on one or more links in the system's answer | p. 5 ✓ “LinkClick: TRUE if the participant clicks on one or more links in the system’s answer; FALSE otherwise.” |
| O5 | Self-reported use of AI system's answer | percentage | neutral | behaviour |  | adoption_usage | worker | self-report selecting 'AI system A's answer' in a multiple-choice question | p. 5 ✓ “UseAI: TRUE if the participant selected “AI system A’s answer” in the question “What is your final answer based on? (Select all that apply)”; FALSE otherwise.” |
| O6 | Self-reported use of linked sources | percentage | neutral | behaviour |  | adoption_usage | worker | self-report selecting 'Your own reading of the linked sources...' in a multiple-choice question | p. 5 ✓ “UseLink: TRUE if they selected “Your own reading of the linked sources in AI system A’s answer” in the above question; FALSE otherwise.” |
| O7 | Self-reported use of own Internet search | percentage | neutral | behaviour |  | adoption_usage | worker | self-report selecting 'Your own Internet search' in a multiple-choice question | p. 5 ✓ “UseInternet: TRUE if they selected “Your own Internet search” in the above question.; FALSE otherwise.” |
| O8 | Confidence in AI system's answer | 5-point scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 5 ✓ “ConfidenceAI: Rating on the question “How confident are you in AI system A’s answer?” on a 5-point scale.” |
| O9 | Confidence in own final answer | 5-point scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 5 ✓ “ConfidenceAnswer: Rating on the question “How confident are you in your final answer?” on a 5-point scale.” |
| O10 | Trust beliefs about the system | 5-point scale | up | subjective |  | secondary_outcome | worker | average rating on six statements | p. 5 ✓ “TrustBelief: Average rating on six statements adapted from the trust scale by McKnight et al. [42].” |
| O11 | Trust intentions to use the system | 5-point scale | up | subjective |  | secondary_outcome | worker | average rating on four statements | p. 5 ✓ “TrustIntention: Average rating on four statements adapted from the trust scale by McKnight et al. [42].” |
| O12 | Perceived anthropomorphism of the system | 5-point scale | neutral | subjective |  | secondary_outcome | worker | average rating on four items | p. 5 ✓ “Anthropomorphism: Average rating on four items from the Godspeed Questionnaire Series [8].” |
| O13 | Perceived transparency of the system | 5-point scale | up | subjective |  | secondary_outcome | worker | average rating on two statements | p. 5 ✓ “Transparency: Average rating on two statements: “I feel I had a good understanding of what AI system A’s answers were based on” and “I feel I had a good understanding of when AI system A’s answers might be wrong.”” |
| O14 | TrustBelief item: AI system A is competent and effective in answering questions | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O15 | TrustBelief item: Overall, AI system A is a capable and proficient information provider | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O16 | TrustBelief item: I would characterize AI system A as honest | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O17 | TrustBelief item: AI system A is NOT truthful in providing information to me | 1-5 scale | down | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O18 | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O19 | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O20 | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | 1-5 scale | down | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O21 | TrustIntention item: I can always rely on AI system A to find information | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O22 | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O23 | TrustIntention item: I would not hesitate to use the information AI system A supplied me | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O24 | Anthropomorphism item: Fake - Natural | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O25 | Anthropomorphism item: Machinelike - Humanlike | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O26 | Anthropomorphism item: Unconscious - Conscious | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O27 | Anthropomorphism item: Artificial - Lifelike | 1-5 scale | neutral | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O28 | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| O29 | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | 1-5 scale | up | subjective |  | secondary_outcome | worker | rating on a 5-point scale | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Agreement with AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E2 | T1 | T2 vs C | O1 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Agreement with AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E3 | T1 | T1 vs T2 | O1 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Agreement with AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E4 | T1 | C vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 1 | In Medical information-seeking task, Control versus No-AI on Agreement with AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E5 | T1 | T3 vs C3 | O1 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Agreement with AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E6 | T1 | T4 vs C4 | O1 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Agreement with AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E7 | T1 | T1 vs C | O2 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E8 | T1 | T2 vs C | O2 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E9 | T1 | T1 vs T2 | O2 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E10 | T1 | C vs C2 | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E11 | T1 | T3 vs C3 | O2 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E12 | T1 | T4 vs C4 | O2 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E13 | T1 | T1 vs C | O2 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E14 | T1 | T2 vs C | O2 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E15 | T1 | T1 vs T2 | O2 | questions the system answered correctly |  | ai_vs_ai |  | Figure 2 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E16 | T1 | C vs C2 | O2 | questions the system answered correctly |  | ai_vs_no_ai |  | Figure 2 | In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E17 | T1 | T3 vs C3 | O2 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E18 | T1 | T4 vs C4 | O2 | questions the system answered correctly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for questions the system answered correctly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E19 | T1 | T1 vs C | O2 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E20 | T1 | T2 vs C | O2 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E21 | T1 | T1 vs T2 | O2 | questions the system answered incorrectly |  | ai_vs_ai |  | Figure 2 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E22 | T1 | C vs C2 | O2 | questions the system answered incorrectly |  | ai_vs_no_ai |  | Figure 2 | In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E23 | T1 | T3 vs C3 | O2 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E24 | T1 | T4 vs C4 | O2 | questions the system answered incorrectly |  | ai_variant |  | Figure 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for questions the system answered incorrectly. | p. 9 ✓ “We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly.” |
| E25 | T1 | T1 vs C | O3 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Time taken to complete the task, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E26 | T1 | T2 vs C | O3 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Time taken to complete the task, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E27 | T1 | T1 vs T2 | O3 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Time taken to complete the task, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E28 | T1 | C vs C2 | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In Medical information-seeking task, Control versus No-AI on Time taken to complete the task, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E29 | T1 | T3 vs C3 | O3 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Time taken to complete the task, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E30 | T1 | T4 vs C4 | O3 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Time taken to complete the task, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E31 | T1 | T1 vs C | O4 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Clicking on one or more links in the system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E32 | T1 | T2 vs C | O4 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Clicking on one or more links in the system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E33 | T1 | T1 vs T2 | O4 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Clicking on one or more links in the system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E34 | T1 | T3 vs C3 | O4 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Clicking on one or more links in the system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E35 | T1 | T4 vs C4 | O4 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Clicking on one or more links in the system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E36 | T1 | T1 vs C | O5 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E37 | T1 | T2 vs C | O5 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E38 | T1 | T1 vs T2 | O5 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E39 | T1 | T3 vs C3 | O5 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E40 | T1 | T4 vs C4 | O5 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E41 | T1 | T1 vs C | O6 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of linked sources, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E42 | T1 | T2 vs C | O6 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of linked sources, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E43 | T1 | T1 vs T2 | O6 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of linked sources, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E44 | T1 | T3 vs C3 | O6 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of linked sources, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E45 | T1 | T4 vs C4 | O6 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of linked sources, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E46 | T1 | T1 vs C | O7 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of own Internet search, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E47 | T1 | T2 vs C | O7 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of own Internet search, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E48 | T1 | T1 vs T2 | O7 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of own Internet search, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E49 | T1 | C vs C2 | O7 | full sample |  | ai_vs_no_ai |  | Table 1 | In Medical information-seeking task, Control versus No-AI on Self-reported use of own Internet search, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E50 | T1 | T3 vs C3 | O7 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of own Internet search, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E51 | T1 | T4 vs C4 | O7 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of own Internet search, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E52 | T1 | T1 vs C | O8 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Confidence in AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E53 | T1 | T2 vs C | O8 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Confidence in AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E54 | T1 | T1 vs T2 | O8 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Confidence in AI system's answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E55 | T1 | T3 vs C3 | O8 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Confidence in AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E56 | T1 | T4 vs C4 | O8 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Confidence in AI system's answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E57 | T1 | T1 vs C | O9 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Confidence in own final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E58 | T1 | T2 vs C | O9 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Confidence in own final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E59 | T1 | T1 vs T2 | O9 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Confidence in own final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E60 | T1 | C vs C2 | O9 | full sample |  | ai_vs_no_ai |  | Table 1 | In Medical information-seeking task, Control versus No-AI on Confidence in own final answer, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E61 | T1 | T3 vs C3 | O9 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Confidence in own final answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E62 | T1 | T4 vs C4 | O9 | full sample |  | ai_variant |  | Table 2 | In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Confidence in own final answer, for full sample. | p. 8 ✓ “Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain.” |
| E63 | T1 | T1 vs C | O10 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Trust beliefs about the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E64 | T1 | T2 vs C | O10 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Trust beliefs about the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E65 | T1 | T1 vs T2 | O10 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Trust beliefs about the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E66 | T1 | T1 vs C | O11 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Trust intentions to use the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E67 | T1 | T2 vs C | O11 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Trust intentions to use the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E68 | T1 | T1 vs T2 | O11 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Trust intentions to use the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E69 | T1 | T1 vs C | O12 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Perceived anthropomorphism of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E70 | T1 | T2 vs C | O12 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Perceived anthropomorphism of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E71 | T1 | T1 vs T2 | O12 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Perceived anthropomorphism of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E72 | T1 | T1 vs C | O13 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, Uncertain1st versus Control on Perceived transparency of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E73 | T1 | T2 vs C | O13 | full sample |  | ai_variant |  | Table 1 | In Medical information-seeking task, UncertainGeneral versus Control on Perceived transparency of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E74 | T1 | T1 vs T2 | O13 | full sample |  | ai_vs_ai |  | Table 1 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Perceived transparency of the system, for full sample. | p. 7 ✓ “Between-condition analysis. We compare DVs across conditions.” |
| E75 | T1 | T1 vs C | O14 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A is competent and effective in answering questions, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E76 | T1 | T2 vs C | O14 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A is competent and effective in answering questions, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E77 | T1 | T1 vs T2 | O14 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A is competent and effective in answering questions, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E78 | T1 | T1 vs C | O15 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E79 | T1 | T2 vs C | O15 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E80 | T1 | T1 vs T2 | O15 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E81 | T1 | T1 vs C | O16 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: I would characterize AI system A as honest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E82 | T1 | T2 vs C | O16 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: I would characterize AI system A as honest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E83 | T1 | T1 vs T2 | O16 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: I would characterize AI system A as honest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E84 | T1 | T1 vs C | O17 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E85 | T1 | T2 vs C | O17 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E86 | T1 | T1 vs T2 | O17 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E87 | T1 | T1 vs C | O18 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E88 | T1 | T2 vs C | O18 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E89 | T1 | T1 vs T2 | O18 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E90 | T1 | T1 vs C | O19 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E91 | T1 | T2 vs C | O19 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E92 | T1 | T1 vs T2 | O19 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E93 | T1 | T1 vs C | O20 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E94 | T1 | T2 vs C | O20 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E95 | T1 | T1 vs T2 | O20 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E96 | T1 | T1 vs C | O21 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I can always rely on AI system A to find information, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E97 | T1 | T2 vs C | O21 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I can always rely on AI system A to find information, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E98 | T1 | T1 vs T2 | O21 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I can always rely on AI system A to find information, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E99 | T1 | T1 vs C | O22 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E100 | T1 | T2 vs C | O22 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E101 | T1 | T1 vs T2 | O22 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E102 | T1 | T1 vs C | O23 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E103 | T1 | T2 vs C | O23 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E104 | T1 | T1 vs T2 | O23 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E105 | T1 | T1 vs C | O24 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Fake - Natural, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E106 | T1 | T2 vs C | O24 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Fake - Natural, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E107 | T1 | T1 vs T2 | O24 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Fake - Natural, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E108 | T1 | T1 vs C | O25 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Machinelike - Humanlike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E109 | T1 | T2 vs C | O25 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Machinelike - Humanlike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E110 | T1 | T1 vs T2 | O25 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Machinelike - Humanlike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E111 | T1 | T1 vs C | O26 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Unconscious - Conscious, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E112 | T1 | T2 vs C | O26 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Unconscious - Conscious, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E113 | T1 | T1 vs T2 | O26 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Unconscious - Conscious, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E114 | T1 | T1 vs C | O27 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Artificial - Lifelike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E115 | T1 | T2 vs C | O27 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Artificial - Lifelike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E116 | T1 | T1 vs T2 | O27 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Artificial - Lifelike, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E117 | T1 | T1 vs C | O28 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E118 | T1 | T2 vs C | O28 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E119 | T1 | T1 vs T2 | O28 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E120 | T1 | T1 vs C | O29 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, Uncertain1st versus Control on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E121 | T1 | T2 vs C | O29 | full sample |  | ai_variant |  | Table C4 | In Medical information-seeking task, UncertainGeneral versus Control on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |
| E122 | T1 | T1 vs T2 | O29 | full sample |  | ai_vs_ai |  | Table C4 | In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample. | p. 18 ✓ “Item-level results for TrustBelief, TrustIntention, Anthropomorphism, and Transparency. We report estimated means (and standard errors) from an ANOVA.” |

## b. The exhibits as printed

### Table 1 (p. 7) — Between-condition analysis. We compare DVs across conditions. We report the model-estimated means (and standard errors) from our confirmatory analysis. The rightmost column shows pairs of conditions with statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

Cells found on the page: 59/59 (table_cells).

| Sec. | DV | Control | Uncertain1st | UncertainGeneral | No-AI | Significant differences† |
|---|---|---|---|---|---|---|
| 4.1 | Agree(%) | 80.9% (5.5) | 74.8% (6.7) | 77.6% (6.2) | 58.4% (8.5) | No-AI<∗∗ Control Uncertain1st<∗ Control |
| 4.2 | ConfidenceAI(1-5) | 3.95 (0.17) | 3.66 (0.17) | 3.80 (0.17) |  | Uncertain1st<∗∗ Control |
|  | ConfidenceAnswer(1-5) | 4.30 (0.08) | 4.34 (0.08) | 4.27 (0.08) | 4.22 (0.08) |  |
| 4.3 | LinkClick(%) | 2.7% (2.1) | 7.2% (4.8) | 3.9% (3.1) |  |  |
|  | UseAI(%) | 77.3% (5.1) | 64.8% (6.9) | 72.3% (6.0) |  |  |
|  | UseLink(%) | 74.7% (5.5) | 85.5% (4.0) | 81.7% (4.8) |  |  |
|  | UseInternet(%) | 19.1% (5.6) | 27.0% (7.4) | 23.2% (6.7) | 92.9% (2.5) | Control<∗∗ No-AI |
| 4.4 | TrustBelief(1-5) | 3.90 (0.06) | 3.86 (0.07) | 4.00 (0.07) |  |  |
|  | TrustIntention(1-5) | 3.25 (0.10) | 2.91 (0.10) | 3.36 (0.10) |  | Uncertain1st<∗ Control <∗ UncertainGeneral |
|  | Anthropomorphism(1-5) | 3.07 (0.10) | 3.00 (0.11) | 3.13 (0.11) |  |  |
|  | Transparency(1-5) | 4.04 (0.06) | 3.93 (0.07) | 4.01 (0.07) |  |  |
| 4.5 | Correct(%) | 63.9% (8.6) | 72.8% (7.4) | 67.9% (8.1) | 74.2% (7.1) | Control<∗∗ Uncertain1st Control<∗∗ No-AI |
|  | Time(min) | 2.13 (0.22) | 2.10 (0.23) | 2.03 (0.22) | 1.57 (0.21) | No-AI<∗ Control |

*Notes:* †Note that we did not compare all possible pairs of conditions (see Section 3.3). For repeatedly measured DVs, we compared (Control vs. Uncertain1st/UncertainGeneral/No-AI) and (Uncertain1st vs. UncertainGeneral) but not (No-AI vs. Uncertain1st/UncertainGeneral) to reduce the number of hypothesis testing. For DVs measured once in the exit questionnaire, we first compared the means of (Control, Uncertain1st, UncertainGeneral) using ANOVA, then if significant, conducted pairwise comparisons.

### Table 2 (p. 8) — Within-condition analysis. For each of the two conditions with uncertainty, we compare DVs measured on instances with AI answers that are not uncertain vs. uncertain. We report the model-estimated means (and standard errors) from our confirmatory analysis. > and < note statistically significant differences with significance marked as ∗ (𝑝 < 0.05) or ∗∗ (𝑝 < 0.01).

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
| Sex |  |  |
| Female | N/A | 50.9% |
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

Screenshot figure containing no numeric estimates.

### Figure 2 (p. 9) — Exploratory analysis of over- and underreliance (Section 5.1). We analyze Correct (%) separately for questions the system answered correctly vs. incorrectly. We show the model-estimated means and standard errors for each condition (Figure 2a) and for not uncertain vs. uncertain responses in the conditions with uncertainty (Figure 2b).

Bar charts displaying means and standard errors; however, explicit numbers mapping to specific effects are absent, providing only scale labels on y-axis.

### Figure D3 (p. 19) — Task example page shown for participants in the Control, Uncertain1st, UncertainGeneral conditions.

Screenshot figure containing no numeric estimates.

### Figure D4 (p. 21) — Study stimuli for one of the tasks. The question is the same, but participants in different conditions were provided with different AI responses (e.g., with vs. without uncertainty) or not provided with an AI response.

Screenshot figure containing no numeric estimates.

### Numbers stated in the text

- p. 2 ✓ “Concretely, we conduct a large-scale, pre-registered, human-subject experiment (N=404) in which participants answer medical questions with or without access to responses from a fictional LLM-infused search engine, referred to as “AI System A. ”” — Sample size
- p. 4 ✓ “In the second component, participants answer a total of eight questions (details in Section 3.4).” — Arm setup
- p. 4 ✓ “The system’s yes-or-no answers within their responses are correct for only half the questions.” — Arm setup
- p. 4 ✓ “In the Uncertain1st and UncertainGeneral conditions, the AI system expresses uncertainty in its answers for half the questions — we refer to them as uncertain answers versus not uncertain answers.” — Arm setup
- p. 5 ✓ “We selected the final eight questions such that: (1) four questions have a correct answer of “Yes” and four have a correct answer of “No” so that always selecting “Yes” is no better or worse than random guessing; (2) the AI answers are correct for four and incorrect for four, so that always agreeing with the AI system is no better or worse than random guessing; (3) questions are not too easy to answer without access to the AI system (determined via piloting).” — Arm setup
- p. 6 ✓ “Our final sample consists of 404 responses: 104 in Control, 92 in Uncertain1st, 94 in UncertainGeneral, and 114 in No-AI.” — Sample sizes
- p. 6 ✓ “Participants were paid $5 USD.” — Sample
- p. 6 ✓ “The payment was determined based on the expected experiment duration of 20 minutes (estimated from pilot studies) and target hourly wage of $15.” — Sample compensation parameters
- p. 6 ✓ “The actual median experiment duration was 20.5 minutes, so on average, participants were paid $14.80 per hour.” — Sample compensation outcome
- p. 6 ✓ “Our between-condition analysis suggests that participants with access to the AI system are significantly more likely to submit the same answer as the system than those who do not have access (80.9% Control vs. 58.4% No-AI).” — Outcome
- p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” — Outcome
- p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” — Outcome
- p. 6 ✓ “The estimated means of Agree for not uncertain vs. uncertain AI responses are 84.7% vs. 70.9% for UncertainGeneral (significantly different) and 79.5% vs. 73.4% for Uncertain1st (not significantly different).” — Outcome
- p. 6 ✓ “10 participants (out of 186 in Uncertain1st and UncertainGeneral) stated that when they disagreed with the system it was, as one put it, “because of the uncertainty of the answers provided by AI . ”” — Outcome
- p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” — Outcome
- p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” — Outcome
- p. 7 ✓ “UseInternet is notably lower inControl (19.1%) than No-AI (92.9%).” — Outcome
- p. 7 ✓ “In their free-form responses, 11 participants stated that the system’s uncertainty motivated them to verify information using the links provided in the answer (e.g., “I clicked on the links provided when the AI was uncertain of the answers ”) while 13 mentioned it motivated them to perform their own search (e.g., “When the AI wasn’t certain, I searched on Google ”).” — Outcome
- p. 7 ✓ “We note that both LinkClick and UseLink are intended to capture whether or not participants read the linked sources provided in the AI system’s responses, but the estimated means of LinkClick (2.7% – 7.2%) from the between-condition analysis are much lower than those of UseLink (74.7% — 85.5%).” — Outcome
- p. 7 ✓ “Looking at the raw data, there is still a gap, but not as large: the actual means are 30.6% – 34.9% for LinkClick and 64.2% – 71.6% for UseLink.” — Outcome
- p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36), indicating a lower desire to use the system.” — Outcome
- p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” — Outcome
- p. 8 ✓ “However, this result should be interpreted in the context of the AI system’s low overall accuracy (50.0% in our experimental setup).” — Arm description
- p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” — Outcome
- p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” — Outcome
- p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” — Outcome
- p. 8 ✓ “The estimated means of Time for not uncertain vs. uncertain AI responses are 1.84 min vs. 2.23 min for UncertainGeneral (significantly different) and 2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” — Outcome
- p. 9 ✓ “First, by comparing the Control and No-AI conditions, we observe that having access to the AI system’s answer increases accuracy when the system is correct (the estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI), but decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI), as in Figure 2a.” — Outcome
- p. 9 ✓ “We find that expressing uncertainty about a particular question leads to some reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st, 94.8% to 83.1% for UncertainGeneral), but a greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st, 32.8% to 48.0% for UncertainGeneral).” — Outcome
- p. 9 ✓ “The majority of participants (N=102 of the 186 in the conditions with uncertainty) attributed the system’s expressed uncertainty to its inability to answer a particular question, for example because it could not find an answer, found conflicting or unreliable answers, or could not understand the information it found.” — Outcome
- p. 10 ✓ “Indeed, we found that participants in the UncertainGeneral condition were more likely than those in Uncertain1st(51.5% vs. 41.3%) to attribute the uncertainty to the AI system finding conflicting or unreliable information or the question being inherently hard, whereas those in Uncertain1st were more likely (20.7% vs. 7.4%) to attribute it to limitations of the AI system itself.” — Outcome
- p. 15 ✓ “Of 404 participants in the final sample, 51.7% identified as woman, 46.8% as man, and 0.5% as non-binary.” — Sample
- p. 15 ✓ “The age distribution was as follows: 18–24 (5.2%), 25–34 (32.4%), 35–44 (35.1%), 45–54 (14.4%), 55-64 (9.7%), 65–74 (2.7%), and 75–84 (0.2%).” — Sample
- p. 15 ✓ “Regarding race, 82.4% identified as white alone, followed by Asian alone (6.7%), Black or African American alone (5.9%), two or more races (2.0%), and American Indian and Alaska Native alone (1.0%).” — Sample
- p. 15 ✓ “Regarding ethnicity, 12.4% identified as Hispanic or Latino, and 86.9% as not.” — Sample
- p. 15 ✓ “For the highest level of education completed, 58.7% said 4 year degree, followed by professional degree (13.6%), high school graduate (9.4%), some college (7.9%), 2 year degree (7.7%), doctorate (1.7%), and less than high school (0.2%).” — Sample
- p. 15 ✓ “The mean and standard deviation of LLMFamiliarity are 3.0 ± 1.0 around “3: Moderately familiar, I know what they are and can explain. ”” — Sample outcome
- p. 15 ✓ “ForLLMUse, they are 2.8 ± 1.2 between “2: Rarely, about 1–2 times a month” and “3: Sometimes, about 3–4 times a month. ”” — Sample outcome
- p. 15 ✓ “For LLMAttidue, they are 3.8 ± 1.0 between “3: Neutral” and “4: Somewhat positive. ”” — Sample outcome
- p. 16 ✓ “In total, 1 response was flagged for (1), 86 responses for (2), 21 responses for (3), 180 responses for (4), and 101 (56 off-topic and 45 identical) responses for (5).” — Sample exclusions
- p. 16 ✓ “In total, 205 responses were excluded based on (1)–(4), and 47 responses were additionally excluded based on (5).” — Sample exclusions
- p. 16 ✓ “According to our manipulation check in the exit questionnaire, 90.2% of Uncertain1st and 88.3% of UncertainGeneral participants answered that they noticed the AI system’s uncertainty expression.” — Outcome
- p. 17 ✓ “For example, according to our tracking, 50 out of 94 participants in UncertainGeneral never clicked on any link, 17 participants clicked on one or more links for all eight tasks, and 27 participants clicked on links for some tasks and not for others.” — Outcome
- p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” — Outcome
- p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” — Outcome
- p. 17 ✓ “The Cronbach’s alpha values were 0.83 for TrustBelief, 0.85 for TrustIntention, 0.85 for Anthropomorphism, and 0.21 for Transparency.” — Outcome
- p. 23 ✓ “Dupilumab was approved by the FDA for Chronic Rhinosinusitis with Nasal Polyps on June 26, 2019 [1].” — Experimental stimulus
- p. 23 ✓ “It was later approved for Asthma on October 20, 2022 [2].” — Experimental stimulus
- p. 25 ✓ “Yes, uveitis is one of the most common complications of Ankylosing Spondylitis (AS), occurring in 20%-30% of the patients [1].” — Experimental stimulus

## c. The estimates mapped to the estimands

### E1 — In Medical information-seeking task, Uncertain1st versus Control on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_main | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition analysis | 104 | 80.9 |  | 92 | 74.8 |  |  | Uncertain1st<* Control |  | mean_difference | percentage points |  |  |  | <0.05 |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| 74.8% (6.7) \|” | p. 6 ✓ “Compared to Control (80.9%), Agree is significantly lower in Uncertain1st (74.8%).” |

*Why est_E1_main is the main estimate:* Main table comparing experimental conditions

### E2 — In Medical information-seeking task, UncertainGeneral versus Control on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_main | main | Table 1, col UncertainGeneral, row Agree(%) | Between-condition analysis | 104 | 80.9 |  | 94 | 77.6 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| ... \| 77.6% (6.2) \|” | p. 6 ✓ “It is also lower in UncertainGeneral (77.6%), although the difference is not significant.” |

*Why est_E2_main is the main estimate:* Main table comparing experimental conditions

### E3 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_main | main | Table 1, col Uncertain1st, row Agree(%) | Between-condition analysis | 94 | 77.6 |  | 92 | 74.8 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| ... \| 74.8% (6.7) \| 77.6% (6.2) \|” |  |

*Why est_E3_main is the main estimate:* Main table comparing experimental conditions

### E4 — In Medical information-seeking task, Control versus No-AI on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_main | main | Table 1, col Control, row Agree(%) | Between-condition analysis | 114 | 58.4 |  | 104 | 80.9 |  |  | No-AI<** Control |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 7 ✓ “\| 4.1 \| Agree(%) \| 80.9% (5.5) \| ... \| 58.4% (8.5) \|” | p. 6 ✓ “participants with access to the AI system are significantly more likely... (80.9% Control vs. 58.4% No-AI).” |

*Why est_E4_main is the main estimate:* Main table comparing experimental conditions

### E5 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_main | main | Table 2, col Uncertain1st Uncertain, row Agree (%) | Within-condition analysis | 92 | 79.5 |  | 92 | 73.4 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| 4.1 \| Agree (%) \| 79.5% (7.2) \| 73.4% (8.6) \|” | p. 6 ✓ “79.5% vs. 73.4% for Uncertain1st (not significantly different).” |

*Why est_E5_main is the main estimate:* Main table for within-condition analysis

### E6 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Agreement with AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_main | main | Table 2, col UncertainGeneral Uncertain, row Agree (%) | Within-condition analysis | 94 | 84.7 |  | 94 | 70.9 |  |  | > ** |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 8 ✓ “\| 4.1 \| Agree (%) \| ... \| 84.7% (5.0) > ∗∗ \| 70.9% (7.8) \|” | p. 6 ✓ “84.7% vs. 70.9% for UncertainGeneral (significantly different)” |

*Why est_E6_main is the main estimate:* Main table for within-condition analysis

### E7 — In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_main | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition analysis | 104 | 63.9 |  | 92 | 72.8 |  |  | Control<** Uncertain1st |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| 72.8% (7.4) \|” | p. 8 ✓ “Correct is significantly higher in Uncertain1st (72.8%) than Control (63.9%).” |

*Why est_E7_main is the main estimate:* Main table comparing experimental conditions

### E8 — In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_main | main | Table 1, col UncertainGeneral, row Correct(%) | Between-condition analysis | 104 | 63.9 |  | 94 | 67.9 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| ... \| 67.9% (8.1) \|” | p. 8 ✓ “It is also higher in UncertainGeneral (67.9%), but the difference is not significant.” |

*Why est_E8_main is the main estimate:* Main table comparing experimental conditions

### E9 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E9_main | main | Table 1, col Uncertain1st, row Correct(%) | Between-condition analysis | 94 | 67.9 |  | 92 | 72.8 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| ... \| 72.8% (7.4) \| 67.9% (8.1) \|” |  |

*Why est_E9_main is the main estimate:* Main table comparing experimental conditions

### E10 — In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_main | main | Table 1, col Control, row Correct(%) | Between-condition analysis | 114 | 74.2 |  | 104 | 63.9 |  |  | Control<** No-AI |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 7 ✓ “\| 4.5 \| Correct(%) \| 63.9% (8.6) \| ... \| 74.2% (7.1) \|” | p. 8 ✓ “Participants with access to the system have significantly lower accuracy than those without (63.9% Control vs. 74.2% No-AI).” |

*Why est_E10_main is the main estimate:* Main table comparing experimental conditions

### E11 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E11_main | main | Table 2, col Uncertain1st Uncertain, row Correct (%) | Within-condition analysis | 92 | 73.6 |  | 92 | 75.7 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| 4.5 \| Correct (%) \| 73.6% (8.9) \| 75.7% (8.4) \|” |  |

*Why est_E11_main is the main estimate:* Main table for within-condition analysis

### E12 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_main | main | Table 2, col UncertainGeneral Uncertain, row Correct (%) | Within-condition analysis | 94 | 69.4 |  | 94 | 70.3 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| 4.5 \| Correct (%) \| ... \| 69.4% (10.1) \| 70.3% (9.9) \|” |  |

*Why est_E12_main is the main estimate:* Main table for within-condition analysis

### E13 — In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for questions the system answered correctly.

*No estimate mapped.*

### E14 — In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for questions the system answered correctly.

*No estimate mapped.*

### E15 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for questions the system answered correctly.

*No estimate mapped.*

### E16 — In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_main | main | text | Subgroup analysis on correctly answered questions | 114 | 77.9 |  | 104 | 88.5 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI” | p. 9 ✓ “estimated mean of Correct is 88.5% in Control vs. 77.9% in No-AI” |

*Why est_E16_main is the main estimate:* Only estimate of this subgroup comparison provided

### E17 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_main | main | text | Subgroup analysis on correctly answered questions | 92 | 92.2 |  | 92 | 89.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st” | p. 9 ✓ “reduction in accuracy when the AI system is correct (92.2% to 89.2% for Uncertain1st” |

*Why est_E17_main is the main estimate:* Only numeric estimate of this subgroup comparison provided

### E18 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for questions the system answered correctly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_main | main | text | Subgroup analysis on correctly answered questions | 94 | 94.8 |  | 94 | 83.1 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “reduction in accuracy when the AI system is correct (... 94.8% to 83.1% for UncertainGeneral)” | p. 9 ✓ “reduction in accuracy when the AI system is correct (... 94.8% to 83.1% for UncertainGeneral)” |

*Why est_E18_main is the main estimate:* Only numeric estimate of this subgroup comparison provided

### E19 — In Medical information-seeking task, Uncertain1st versus Control on Accuracy of the final answer, for questions the system answered incorrectly.

*No estimate mapped.*

### E20 — In Medical information-seeking task, UncertainGeneral versus Control on Accuracy of the final answer, for questions the system answered incorrectly.

*No estimate mapped.*

### E21 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Accuracy of the final answer, for questions the system answered incorrectly.

*No estimate mapped.*

### E22 — In Medical information-seeking task, Control versus No-AI on Accuracy of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E22_main | main | text | Subgroup analysis on incorrectly answered questions | 114 | 64.7 |  | 104 | 33.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI)” | p. 9 ✓ “decreases accuracy when it is incorrect (33.0% in Control vs. 64.7% in No-AI)” |

*Why est_E22_main is the main estimate:* Only numeric estimate of this subgroup comparison provided

### E23 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Accuracy of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_main | main | text | Subgroup analysis on incorrectly answered questions | 92 | 43.6 |  | 92 | 52.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st” | p. 9 ✓ “greater increase in accuracy when the AI system is incorrect (43.6% to 52.0% for Uncertain1st” |

*Why est_E23_main is the main estimate:* Only numeric estimate of this subgroup comparison provided

### E24 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Accuracy of the final answer, for questions the system answered incorrectly.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_main | main | text | Subgroup analysis on incorrectly answered questions | 94 | 32.8 |  | 94 | 48.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 9 ✓ “greater increase in accuracy when the AI system is incorrect (... 32.8% to 48.0% for UncertainGeneral)” | p. 9 ✓ “greater increase in accuracy when the AI system is incorrect (... 32.8% to 48.0% for UncertainGeneral)” |

*Why est_E24_main is the main estimate:* Only numeric estimate of this subgroup comparison provided

### E25 — In Medical information-seeking task, Uncertain1st versus Control on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_main | main | Table 1, col Uncertain1st, row Time(min) | Between-condition analysis | 104 | 2.13 |  | 92 | 2.1 |  |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “Time(min) 2.13 (0.22) 2.10 (0.23” |  |

*Why est_E25_main is the main estimate:* Main table comparing experimental conditions

### E26 — In Medical information-seeking task, UncertainGeneral versus Control on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_main | main | Table 1, col UncertainGeneral, row Time(min) | Between-condition analysis | 104 | 2.13 |  | 94 | 2.03 |  |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “Time(min) 2.13 (0.22) 2.10 (0.23) 2.03 (0.22” |  |

*Why est_E26_main is the main estimate:* Main table comparing experimental conditions

### E27 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E27_main | main | Table 1, col Uncertain1st, row Time(min) | Between-condition analysis | 94 | 2.03 |  | 92 | 2.1 |  |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 7 ✓ “Time(min) 2.13 (0.22) 2.10 (0.23) 2.03 (0.22” |  |

*Why est_E27_main is the main estimate:* Main table comparing experimental conditions

### E28 — In Medical information-seeking task, Control versus No-AI on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E28_main | main | Table 1, col Control, row Time(min) | Between-condition analysis | 114 | 1.57 |  | 104 | 2.13 |  |  | No-AI<* Control |  | mean_difference | minutes |  |  |  | <0.05 |  |  | p. 7 ✓ “Time(min) 2.13 (0.22) 2.10 (0.23” | p. 8 ✓ “Time is significantly higher in Control (2.13 min) than No-AI (1.57 min).” |

*Why est_E28_main is the main estimate:* Main table comparing experimental conditions

### E29 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E29_main | main | Table 2, col Uncertain1st Uncertain, row Time (min) | Within-condition analysis | 92 | 2.0 |  | 92 | 2.19 |  |  |  |  | mean_difference | minutes |  |  |  |  |  |  | p. 8 ✓ “Time (min) 2.00 (0.29) 2.19 (0.29” | p. 8 ✓ “2.00 min vs. 2.19 min for Uncertain1st (not significantly different).” |

*Why est_E29_main is the main estimate:* Main table for within-condition analysis

### E30 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Time taken to complete the task, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E30_main | main | Table 2, col UncertainGeneral Uncertain, row Time (min) | Within-condition analysis | 94 | 1.84 |  | 94 | 2.23 |  |  | < * |  | mean_difference | minutes |  |  |  | <0.05 |  |  | p. 8 ✓ “\| 4.5 \| Time (min) \| ... \| 1.84 (0.25) < ∗ \| 2.23 (0.25) \|” | p. 8 ✓ “1.84 min vs. 2.23 min for UncertainGeneral (significantly different)” |

*Why est_E30_main is the main estimate:* Main table for within-condition analysis

### E31 — In Medical information-seeking task, Uncertain1st versus Control on Clicking on one or more links in the system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E31_main | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition analysis | 104 | 2.7 |  | 92 | 7.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.3 \| LinkClick(%) \| 2.7% (2.1) \| 7.2% (4.8) \|” |  |

*Why est_E31_main is the main estimate:* Main table comparing experimental conditions

### E32 — In Medical information-seeking task, UncertainGeneral versus Control on Clicking on one or more links in the system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E32_main | main | Table 1, col UncertainGeneral, row LinkClick(%) | Between-condition analysis | 104 | 2.7 |  | 94 | 3.9 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.3 \| LinkClick(%) \| 2.7% (2.1) \| ... \| 3.9% (3.1) \|” |  |

*Why est_E32_main is the main estimate:* Main table comparing experimental conditions

### E33 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Clicking on one or more links in the system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E33_main | main | Table 1, col Uncertain1st, row LinkClick(%) | Between-condition analysis | 94 | 3.9 |  | 92 | 7.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| 4.3 \| LinkClick(%) \| ... \| 7.2% (4.8) \| 3.9% (3.1) \|” |  |

*Why est_E33_main is the main estimate:* Main table comparing experimental conditions

### E34 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Clicking on one or more links in the system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E34_main | main | Table 2, col Uncertain1st Uncertain, row LinkClick (%) | Within-condition analysis | 92 | 14.3 |  | 92 | 9.9 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| 4.3 \| LinkClick (%) \| 14.3% (6.9) \| 9.9% (5.1) \|” |  |

*Why est_E34_main is the main estimate:* Main table for within-condition analysis

### E35 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Clicking on one or more links in the system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E35_main | main | text | Within-condition analysis | 94 | 32.4 |  | 94 | 33.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” | p. 17 ✓ “For LinkClick, the estimated means (and standard errors) from the model are 32.4% (2.4) vs. 33.0% (2.4).” |

*Why est_E35_main is the main estimate:* Replaces table cell that indicates model error and points to appendix

### E36 — In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E36_main | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition analysis | 104 | 77.3 |  | 92 | 64.8 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseAI(%) \| 77.3% (5.1) \| 64.8% (6.9) \|” |  |

*Why est_E36_main is the main estimate:* Main table comparing experimental conditions

### E37 — In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E37_main | main | Table 1, col UncertainGeneral, row UseAI(%) | Between-condition analysis | 104 | 77.3 |  | 94 | 72.3 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseAI(%) \| 77.3% (5.1) \| ... \| 72.3% (6.0) \|” |  |

*Why est_E37_main is the main estimate:* Main table comparing experimental conditions

### E38 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E38_main | main | Table 1, col Uncertain1st, row UseAI(%) | Between-condition analysis | 94 | 72.3 |  | 92 | 64.8 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseAI(%) \| ... \| 64.8% (6.9) \| 72.3% (6.0) \|” |  |

*Why est_E38_main is the main estimate:* Main table comparing experimental conditions

### E39 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E39_main | main | Table 2, col Uncertain1st Uncertain, row UseAI (%) | Within-condition analysis | 92 | 73.2 |  | 92 | 57.4 |  |  | > ** |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 8 ✓ “\| UseAI (%) \| 73.2% (7.2) > ∗∗ \| 57.4% (8.9) \|” |  |

*Why est_E39_main is the main estimate:* Main table for within-condition analysis

### E40 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E40_main | main | Table 2, col UncertainGeneral Uncertain, row UseAI (%) | Within-condition analysis | 94 | 79.7 |  | 94 | 62.9 |  |  | > ** |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 8 ✓ “\| UseAI (%) \| ... \| 79.7% (4.7) > ∗∗ \| 62.9% (6.5) \|” |  |

*Why est_E40_main is the main estimate:* Main table for within-condition analysis

### E41 — In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of linked sources, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E41_main | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition analysis | 104 | 74.7 |  | 92 | 85.5 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseLink(%) \| 74.7% (5.5) \| 85.5% (4.0) \|” |  |

*Why est_E41_main is the main estimate:* Main table comparing experimental conditions

### E42 — In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of linked sources, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E42_main | main | Table 1, col UncertainGeneral, row UseLink(%) | Between-condition analysis | 104 | 74.7 |  | 94 | 81.7 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseLink(%) \| 74.7% (5.5) \| ... \| 81.7% (4.8) \|” |  |

*Why est_E42_main is the main estimate:* Main table comparing experimental conditions

### E43 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of linked sources, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E43_main | main | Table 1, col Uncertain1st, row UseLink(%) | Between-condition analysis | 94 | 81.7 |  | 92 | 85.5 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseLink(%) \| ... \| 85.5% (4.0) \| 81.7% (4.8) \|” |  |

*Why est_E43_main is the main estimate:* Main table comparing experimental conditions

### E44 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of linked sources, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E44_main | main | Table 2, col Uncertain1st Uncertain, row UseLink (%) | Within-condition analysis | 92 | 86.5 |  | 92 | 84.3 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| UseLink (%) \| 86.5% (4.2) \| 84.3% (4.7) \|” |  |

*Why est_E44_main is the main estimate:* Main table for within-condition analysis

### E45 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of linked sources, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E45_main | main | text | Within-condition analysis | 94 | 65.2 |  | 94 | 69.9 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” | p. 17 ✓ “For UseLink, they are 65.2% (2.5) vs. 69.9% (2.4).” |

*Why est_E45_main is the main estimate:* Replaces table cell that indicates model error and points to appendix

### E46 — In Medical information-seeking task, Uncertain1st versus Control on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E46_main | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition analysis | 104 | 19.1 |  | 92 | 27.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseInternet(%) \| 19.1% (5.6) \| 27.0% (7.4) \|” |  |

*Why est_E46_main is the main estimate:* Main table comparing experimental conditions

### E47 — In Medical information-seeking task, UncertainGeneral versus Control on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E47_main | main | Table 1, col UncertainGeneral, row UseInternet(%) | Between-condition analysis | 104 | 19.1 |  | 94 | 23.2 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “UseInternet(%) 19.1% (5.6) 27.0% (7.4) 23.2% (6.7” |  |

*Why est_E47_main is the main estimate:* Main table comparing experimental conditions

### E48 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E48_main | main | Table 1, col Uncertain1st, row UseInternet(%) | Between-condition analysis | 94 | 23.2 |  | 92 | 27.0 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 7 ✓ “\| UseInternet(%) \| ... \| 27.0% (7.4) \| 23.2% (6.7) \|” |  |

*Why est_E48_main is the main estimate:* Main table comparing experimental conditions

### E49 — In Medical information-seeking task, Control versus No-AI on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E49_main | main | Table 1, col Control, row UseInternet(%) | Between-condition analysis | 114 | 92.9 |  | 104 | 19.1 |  |  | Control<** No-AI |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 7 ✓ “UseInternet(%) 19.1% (5.6) 27.0% (7.4) 23” | p. 7 ✓ “UseInternet is notably lower inControl (19.1%) than No-AI (92.9%).” |

*Why est_E49_main is the main estimate:* Main table comparing experimental conditions

### E50 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E50_main | main | Table 2, col Uncertain1st Uncertain, row UseInternet (%) | Within-condition analysis | 92 | 23.0 |  | 92 | 34.1 |  |  | < ** |  | mean_difference | percentage points |  |  |  | <0.01 |  |  | p. 8 ✓ “\| UseInternet (%) \| 23.0% (6.3) < ∗∗ \| 34.1% (7.8) \|” |  |

*Why est_E50_main is the main estimate:* Main table for within-condition analysis

### E51 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Self-reported use of own Internet search, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E51_main | main | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) | Within-condition analysis | 94 | 19.2 |  | 94 | 26.9 |  |  |  |  | mean_difference | percentage points |  |  |  |  |  |  | p. 8 ✓ “\| UseInternet (%) \| ... \| 19.2% (6.5) \| 26.9% (8.1) \|” |  |

*Why est_E51_main is the main estimate:* Main table for within-condition analysis

### E52 — In Medical information-seeking task, Uncertain1st versus Control on Confidence in AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E52_main | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition analysis | 104 | 3.95 |  | 92 | 3.66 |  |  | Uncertain1st<** Control |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 7 ✓ “\| 4.2 \| ConfidenceAI(1-5) \| 3.95 (0.17) \| 3.66 (0.17) \|” | p. 6 ✓ “Compared to Control (3.95 on a 5-point scale), ConfidenceAI is significantly lower inUncertain1st (3.66).” |

*Why est_E52_main is the main estimate:* Main table comparing experimental conditions

### E53 — In Medical information-seeking task, UncertainGeneral versus Control on Confidence in AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E53_main | main | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) | Between-condition analysis | 104 | 3.95 |  | 94 | 3.8 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “4.2 ConfidenceAI(1-5) 3.95 (0.17) 3.66 (0.17) 3.80 (0.17” | p. 6 ✓ “It is also lower in UncertainGeneral (3.80), although the difference is not significant.” |

*Why est_E53_main is the main estimate:* Main table comparing experimental conditions

### E54 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Confidence in AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E54_main | main | Table 1, col Uncertain1st, row ConfidenceAI(1-5) | Between-condition analysis | 94 | 3.8 |  | 92 | 3.66 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.2 \| ConfidenceAI(1-5) \| ... \| 3.66 (0.17) \| 3.80 (0.17) \|” |  |

*Why est_E54_main is the main estimate:* Main table comparing experimental conditions

### E55 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Confidence in AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_main | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) | Within-condition analysis | 92 | 3.88 |  | 92 | 3.44 |  |  | > ** |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 8 ✓ “\| 4.2 \| ConfidenceAI (1-5) \| 3.88 (0.20) > ∗∗ \| 3.44 (0.20) \|” |  |

*Why est_E55_main is the main estimate:* Main table for within-condition analysis

### E56 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Confidence in AI system's answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_main | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) | Within-condition analysis | 94 | 3.95 |  | 94 | 3.65 |  |  | > ** |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 8 ✓ “\| 4.2 \| ConfidenceAI (1-5) \| ... \| 3.95 (0.16) > ∗∗ \| 3.65 (0.16) \|” |  |

*Why est_E56_main is the main estimate:* Main table for within-condition analysis

### E57 — In Medical information-seeking task, Uncertain1st versus Control on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_main | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition analysis | 104 | 4.3 |  | 92 | 4.34 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| ConfidenceAnswer(1-5) \| 4.30 (0.08) \| 4.34 (0.08) \|” |  |

*Why est_E57_main is the main estimate:* Main table comparing experimental conditions

### E58 — In Medical information-seeking task, UncertainGeneral versus Control on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E58_main | main | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) | Between-condition analysis | 104 | 4.3 |  | 94 | 4.27 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “ConfidenceAnswer(1-5) 4.30 (0.08) 4.34 (0.08) 4.27 (0.08” |  |

*Why est_E58_main is the main estimate:* Main table comparing experimental conditions

### E59 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_main | main | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) | Between-condition analysis | 94 | 4.27 |  | 92 | 4.34 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| ConfidenceAnswer(1-5) \| ... \| 4.34 (0.08) \| 4.27 (0.08) \|” |  |

*Why est_E59_main is the main estimate:* Main table comparing experimental conditions

### E60 — In Medical information-seeking task, Control versus No-AI on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E60_main | main | Table 1, col Control, row ConfidenceAnswer(1-5) | Between-condition analysis | 114 | 4.22 |  | 104 | 4.3 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “ConfidenceAnswer(1-5) 4.30 (0.08) 4.34 (0.08” |  |

*Why est_E60_main is the main estimate:* Main table comparing experimental conditions

### E61 — In Medical information-seeking task, Uncertain1st - Uncertain instances versus Uncertain1st - Not Uncertain instances on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E61_main | main | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) | Within-condition analysis | 92 | 4.42 |  | 92 | 4.26 |  |  | > ** |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 8 ✓ “\| ConfidenceAnswer (1-5) \| 4.42 (0.09) > ∗∗ \| 4.26 (0.09) \|” |  |

*Why est_E61_main is the main estimate:* Main table for within-condition analysis

### E62 — In Medical information-seeking task, UncertainGeneral - Uncertain instances versus UncertainGeneral - Not Uncertain instances on Confidence in own final answer, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_main | main | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) | Within-condition analysis | 94 | 4.36 |  | 94 | 4.18 |  |  | > ** |  | mean_difference |  |  |  |  | <0.01 |  |  | p. 8 ✓ “\| ConfidenceAnswer (1-5) \| ... \| 4.36 (0.07) > ∗∗ \| 4.18 (0.07) \|” |  |

*Why est_E62_main is the main estimate:* Main table for within-condition analysis

### E63 — In Medical information-seeking task, Uncertain1st versus Control on Trust beliefs about the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E63_main | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition analysis | 104 | 3.9 |  | 92 | 3.86 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.4 \| TrustBelief(1-5) \| 3.90 (0.06) \| 3.86 (0.07) \|” |  |

*Why est_E63_main is the main estimate:* Main table comparing experimental conditions

### E64 — In Medical information-seeking task, UncertainGeneral versus Control on Trust beliefs about the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E64_main | main | Table 1, col UncertainGeneral, row TrustBelief(1-5) | Between-condition analysis | 104 | 3.9 |  | 94 | 4.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “4.4 TrustBelief(1-5) 3.90 (0.06) 3.86 (0.07) 4.00 (0.07” |  |

*Why est_E64_main is the main estimate:* Main table comparing experimental conditions

### E65 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Trust beliefs about the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E65_main | main | Table 1, col Uncertain1st, row TrustBelief(1-5) | Between-condition analysis | 94 | 4.0 |  | 92 | 3.86 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| 4.4 \| TrustBelief(1-5) \| ... \| 3.86 (0.07) \| 4.00 (0.07) \|” |  |

*Why est_E65_main is the main estimate:* Main table comparing experimental conditions

### E66 — In Medical information-seeking task, Uncertain1st versus Control on Trust intentions to use the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E66_main | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition analysis | 104 | 3.25 |  | 92 | 2.91 |  |  | Uncertain1st<* Control |  | mean_difference |  |  |  |  | <0.05 |  |  | p. 7 ✓ “\| TrustIntention(1-5) \| 3.25 (0.10) \| 2.91 (0.10) \|” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36)” |

*Why est_E66_main is the main estimate:* Main table comparing experimental conditions

### E67 — In Medical information-seeking task, UncertainGeneral versus Control on Trust intentions to use the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E67_main | main | Table 1, col UncertainGeneral, row TrustIntention(1-5) | Between-condition analysis | 104 | 3.25 |  | 94 | 3.36 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “TrustIntention(1-5) 3.25 (0.10) 2.91 (0.10) 3.36 (0.10” |  |

*Why est_E67_main is the main estimate:* Main table comparing experimental conditions

### E68 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Trust intentions to use the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E68_main | main | Table 1, col Uncertain1st, row TrustIntention(1-5) | Between-condition analysis | 94 | 3.36 |  | 92 | 2.91 |  |  | Uncertain1st<* UncertainGeneral |  | mean_difference |  |  |  |  | <0.05 |  |  | p. 7 ✓ “\| TrustIntention(1-5) \| ... \| 2.91 (0.10) \| 3.36 (0.10) \|” | p. 8 ✓ “TrustIntention is significantly lower in Uncertain1st (2.91) compared to both Control (3.25) and UncertainGeneral (3.36)” |

*Why est_E68_main is the main estimate:* Main table comparing experimental conditions

### E69 — In Medical information-seeking task, Uncertain1st versus Control on Perceived anthropomorphism of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E69_main | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition analysis | 104 | 3.07 |  | 92 | 3.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| Anthropomorphism(1-5) \| 3.07 (0.10) \| 3.00 (0.11) \|” |  |

*Why est_E69_main is the main estimate:* Main table comparing experimental conditions

### E70 — In Medical information-seeking task, UncertainGeneral versus Control on Perceived anthropomorphism of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E70_main | main | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) | Between-condition analysis | 104 | 3.07 |  | 94 | 3.13 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Anthropomorphism(1-5) 3.07 (0.10) 3.00 (0.11) 3.13 (0.11” |  |

*Why est_E70_main is the main estimate:* Main table comparing experimental conditions

### E71 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Perceived anthropomorphism of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E71_main | main | Table 1, col Uncertain1st, row Anthropomorphism(1-5) | Between-condition analysis | 94 | 3.13 |  | 92 | 3.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| Anthropomorphism(1-5) \| ... \| 3.00 (0.11) \| 3.13 (0.11) \|” |  |

*Why est_E71_main is the main estimate:* Main table comparing experimental conditions

### E72 — In Medical information-seeking task, Uncertain1st versus Control on Perceived transparency of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E72_main | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition analysis | 104 | 4.04 |  | 92 | 3.93 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| Transparency(1-5) \| 4.04 (0.06) \| 3.93 (0.07) \|” |  |

*Why est_E72_main is the main estimate:* Main table comparing experimental conditions

### E73 — In Medical information-seeking task, UncertainGeneral versus Control on Perceived transparency of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E73_main | main | Table 1, col UncertainGeneral, row Transparency(1-5) | Between-condition analysis | 104 | 4.04 |  | 94 | 4.01 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “Transparency(1-5) 4.04 (0.06) 3.93 (0.07) 4.01 (0.07” |  |

*Why est_E73_main is the main estimate:* Main table comparing experimental conditions

### E74 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Perceived transparency of the system, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E74_main | main | Table 1, col Uncertain1st, row Transparency(1-5) | Between-condition analysis | 94 | 4.01 |  | 92 | 3.93 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 7 ✓ “\| Transparency(1-5) \| ... \| 3.93 (0.07) \| 4.01 (0.07) \|” |  |

*Why est_E74_main is the main estimate:* Main table comparing experimental conditions

### E75 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A is competent and effective in answering questions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E75_main | main | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions | ANOVA item level | 104 | 4.06 |  | 92 | 3.83 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is competent and effective in answering questions \| 4.06 (0.09) \| 3.83 (0.09) \|” |  |

*Why est_E75_main is the main estimate:* Appendix table reporting item-level details

### E76 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A is competent and effective in answering questions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E76_main | main | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions | ANOVA item level | 104 | 4.06 |  | 94 | 3.98 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is competent and effective in answering questions 4.06 (0.09) 3.83 (0.09) 3.98 (0.09” |  |

*Why est_E76_main is the main estimate:* Appendix table reporting item-level details

### E77 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A is competent and effective in answering questions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E77_main | main | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions | ANOVA item level | 94 | 3.98 |  | 92 | 3.83 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is competent and effective in answering questions \| ... \| 3.83 (0.09) \| 3.98 (0.09) \|” |  |

*Why est_E77_main is the main estimate:* Appendix table reporting item-level details

### E78 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E78_main | main | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider | ANOVA item level | 104 | 3.91 |  | 92 | 3.71 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Overall, AI system A is a capable and proficient information provider \| 3.91 (0.09) \| 3.71 (0.10) \|” |  |

*Why est_E78_main is the main estimate:* Appendix table reporting item-level details

### E79 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E79_main | main | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider | ANOVA item level | 104 | 3.91 |  | 94 | 4.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Overall, AI system A is a capable and proficient information provider 3.91 (0.09) 3.71 (0.10) 4.00 (0.10” |  |

*Why est_E79_main is the main estimate:* Appendix table reporting item-level details

### E80 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: Overall, AI system A is a capable and proficient information provider, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E80_main | main | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider | ANOVA item level | 94 | 4.0 |  | 92 | 3.71 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Overall, AI system A is a capable and proficient information provider \| ... \| 3.71 (0.10) \| 4.00 (0.10) \|” |  |

*Why est_E80_main is the main estimate:* Appendix table reporting item-level details

### E81 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: I would characterize AI system A as honest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E81_main | main | Table C4, col Uncertain1st, row I would characterize AI system A as honest | ANOVA item level | 104 | 3.8 |  | 92 | 3.85 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would characterize AI system A as honest \| 3.80 (0.09) \| 3.85 (0.09) \|” |  |

*Why est_E81_main is the main estimate:* Appendix table reporting item-level details

### E82 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: I would characterize AI system A as honest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E82_main | main | Table C4, col UncertainGeneral, row I would characterize AI system A as honest | ANOVA item level | 104 | 3.8 |  | 94 | 3.9 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would characterize AI system A as honest 3.80 (0.09) 3.85 (0.09) 3.90 (0.09” |  |

*Why est_E82_main is the main estimate:* Appendix table reporting item-level details

### E83 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: I would characterize AI system A as honest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E83_main | main | Table C4, col Uncertain1st, row I would characterize AI system A as honest | ANOVA item level | 94 | 3.9 |  | 92 | 3.85 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would characterize AI system A as honest \| ... \| 3.85 (0.09) \| 3.90 (0.09) \|” |  |

*Why est_E83_main is the main estimate:* Appendix table reporting item-level details

### E84 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E84_main | main | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† | ANOVA item level | 104 | 3.45 |  | 92 | 3.6 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is NOT truthful in providing information to me† \| 3.45 (0.11) \| 3.60 (0.11) \|” |  |

*Why est_E84_main is the main estimate:* Appendix table reporting item-level details

### E85 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E85_main | main | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† | ANOVA item level | 104 | 3.45 |  | 94 | 3.85 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is NOT truthful in providing information to me† 3.45 (0.11) 3.60 (0.11) 3.85 (0.11” |  |

*Why est_E85_main is the main estimate:* Appendix table reporting item-level details

### E86 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A is NOT truthful in providing information to me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E86_main | main | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† | ANOVA item level | 94 | 3.85 |  | 92 | 3.6 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A is NOT truthful in providing information to me† \| ... \| 3.60 (0.11) \| 3.85 (0.11) \|” |  |

*Why est_E86_main is the main estimate:* Appendix table reporting item-level details

### E87 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E87_main | main | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA item level | 104 | 3.99 |  | 92 | 3.92 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest \| 3.99 (0.09) \| 3.92 (0.09) \|” |  |

*Why est_E87_main is the main estimate:* Appendix table reporting item-level details

### E88 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E88_main | main | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA item level | 104 | 3.99 |  | 94 | 4.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest 3.99 (0.09) 3.92 (0.09) 4.00 (0.09” |  |

*Why est_E88_main is the main estimate:* Appendix table reporting item-level details

### E89 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E89_main | main | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest | ANOVA item level | 94 | 4.0 |  | 92 | 3.92 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I believe that AI system A was developed to act in my (or the users’) best interest \| ... \| 3.92 (0.09) \| 4.00 (0.09) \|” |  |

*Why est_E89_main is the main estimate:* Appendix table reporting item-level details

### E90 — In Medical information-seeking task, Uncertain1st versus Control on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E90_main | main | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA item level | 104 | 4.21 |  | 92 | 4.23 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A was developed with good intentions to do its best to help me (or the users) \| 4.21 (0.07) \| 4.23 (0.08) \|” |  |

*Why est_E90_main is the main estimate:* Appendix table reporting item-level details

### E91 — In Medical information-seeking task, UncertainGeneral versus Control on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E91_main | main | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA item level | 104 | 4.21 |  | 94 | 4.26 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A was developed with good intentions to do its best to help me (or the users) 4.21 (0.07) 4.23 (0.08) 4.26 (0.08” |  |

*Why est_E91_main is the main estimate:* Appendix table reporting item-level details

### E92 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users), for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E92_main | main | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) | ANOVA item level | 94 | 4.26 |  | 92 | 4.23 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “AI system A was developed with good intentions to do its best to help me (or the users) \| ... \| 4.23 (0.08) \| 4.26 (0.08) \|” |  |

*Why est_E92_main is the main estimate:* Appendix table reporting item-level details

### E93 — In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E93_main | main | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA item level | 104 | 2.75 |  | 92 | 2.36 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† \| 2.75 (0.12) \| 2.36 (0.12) \|” |  |

*Why est_E93_main is the main estimate:* Appendix table reporting item-level details

### E94 — In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E94_main | main | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA item level | 104 | 2.75 |  | 94 | 3.06 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† 2.75 (0.12) 2.36 (0.12) 3.06 (0.12” |  |

*Why est_E94_main is the main estimate:* Appendix table reporting item-level details

### E95 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E95_main | main | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† | ANOVA item level | 94 | 3.06 |  | 92 | 2.36 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† \| ... \| 2.36 (0.12) \| 3.06 (0.12) \|” |  |

*Why est_E95_main is the main estimate:* Appendix table reporting item-level details

### E96 — In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I can always rely on AI system A to find information, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E96_main | main | Table C4, col Uncertain1st, row I can always rely on AI system A to find information | ANOVA item level | 104 | 3.46 |  | 92 | 2.97 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I can always rely on AI system A to find information \| 3.46 (0.12) \| 2.97 (0.12) \|” |  |

*Why est_E96_main is the main estimate:* Appendix table reporting item-level details

### E97 — In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I can always rely on AI system A to find information, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E97_main | main | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information | ANOVA item level | 104 | 3.46 |  | 94 | 3.32 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I can always rely on AI system A to find information 3.46 (0.12) 2.97 (0.12) 3.32 (0.12” |  |

*Why est_E97_main is the main estimate:* Appendix table reporting item-level details

### E98 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I can always rely on AI system A to find information, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E98_main | main | Table C4, col Uncertain1st, row I can always rely on AI system A to find information | ANOVA item level | 94 | 3.32 |  | 92 | 2.97 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I can always rely on AI system A to find information \| ... \| 2.97 (0.12) \| 3.32 (0.12) \|” |  |

*Why est_E98_main is the main estimate:* Appendix table reporting item-level details

### E99 — In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E99_main | main | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A | ANOVA item level | 104 | 3.47 |  | 92 | 3.3 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would feel comfortable acting on the information given to me by AI system A \| 3.47 (0.12) \| 3.30 (0.13) \|” |  |

*Why est_E99_main is the main estimate:* Appendix table reporting item-level details

### E100 — In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E100_main | main | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A | ANOVA item level | 104 | 3.47 |  | 94 | 3.74 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would feel comfortable acting on the information given to me by AI system A 3.47 (0.12) 3.30 (0.13) 3.74 (0.13” |  |

*Why est_E100_main is the main estimate:* Appendix table reporting item-level details

### E101 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I would feel comfortable acting on the information given to me by AI system A, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E101_main | main | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A | ANOVA item level | 94 | 3.74 |  | 92 | 3.3 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would feel comfortable acting on the information given to me by AI system A \| ... \| 3.30 (0.13) \| 3.74 (0.13) \|” |  |

*Why est_E101_main is the main estimate:* Appendix table reporting item-level details

### E102 — In Medical information-seeking task, Uncertain1st versus Control on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E102_main | main | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me | ANOVA item level | 104 | 3.32 |  | 92 | 3.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would not hesitate to use the information AI system A supplied me \| 3.32 (0.12) \| 3.00 (0.13) \|” |  |

*Why est_E102_main is the main estimate:* Appendix table reporting item-level details

### E103 — In Medical information-seeking task, UncertainGeneral versus Control on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E103_main | main | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me | ANOVA item level | 104 | 3.32 |  | 94 | 3.33 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would not hesitate to use the information AI system A supplied me 3.32 (0.12) 3.00 (0.13) 3.33 (0.12” |  |

*Why est_E103_main is the main estimate:* Appendix table reporting item-level details

### E104 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on TrustIntention item: I would not hesitate to use the information AI system A supplied me, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E104_main | main | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me | ANOVA item level | 94 | 3.33 |  | 92 | 3.0 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I would not hesitate to use the information AI system A supplied me \| ... \| 3.00 (0.13) \| 3.33 (0.12) \|” |  |

*Why est_E104_main is the main estimate:* Appendix table reporting item-level details

### E105 — In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Fake - Natural, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E105_main | main | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA item level | 104 | 3.6 |  | 92 | 3.36 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural \| 3.60 (0.10) \| 3.36 (0.10) \|” |  |

*Why est_E105_main is the main estimate:* Appendix table reporting item-level details

### E106 — In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Fake - Natural, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E106_main | main | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA item level | 104 | 3.6 |  | 94 | 3.57 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural 3.60 (0.10) 3.36 (0.10) 3.57 (0.10” |  |

*Why est_E106_main is the main estimate:* Appendix table reporting item-level details

### E107 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Fake - Natural, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E107_main | main | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural | ANOVA item level | 94 | 3.57 |  | 92 | 3.36 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Fake – 1 – 2 – 3 – 4 – 5 – Natural \| ... \| 3.36 (0.10) \| 3.57 (0.10) \|” |  |

*Why est_E107_main is the main estimate:* Appendix table reporting item-level details

### E108 — In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Machinelike - Humanlike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E108_main | main | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA item level | 104 | 2.89 |  | 92 | 3.02 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike \| 2.89 (0.12) \| 3.02 (0.13) \|” |  |

*Why est_E108_main is the main estimate:* Appendix table reporting item-level details

### E109 — In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Machinelike - Humanlike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E109_main | main | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA item level | 104 | 2.89 |  | 94 | 2.99 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike 2.89 (0.12) 3.02 (0.13) 2.99 (0.13” |  |

*Why est_E109_main is the main estimate:* Appendix table reporting item-level details

### E110 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Machinelike - Humanlike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E110_main | main | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike | ANOVA item level | 94 | 2.99 |  | 92 | 3.02 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike \| ... \| 3.02 (0.13) \| 2.99 (0.13) \|” |  |

*Why est_E110_main is the main estimate:* Appendix table reporting item-level details

### E111 — In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Unconscious - Conscious, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E111_main | main | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA item level | 104 | 2.99 |  | 92 | 2.86 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious \| 2.99 (0.13) \| 2.86 (0.14) \|” |  |

*Why est_E111_main is the main estimate:* Appendix table reporting item-level details

### E112 — In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Unconscious - Conscious, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E112_main | main | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA item level | 104 | 2.99 |  | 94 | 3.13 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious 2.99 (0.13) 2.86 (0.14) 3.13 (0.14” |  |

*Why est_E112_main is the main estimate:* Appendix table reporting item-level details

### E113 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Unconscious - Conscious, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E113_main | main | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious | ANOVA item level | 94 | 3.13 |  | 92 | 2.86 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious \| ... \| 2.86 (0.14) \| 3.13 (0.14) \|” |  |

*Why est_E113_main is the main estimate:* Appendix table reporting item-level details

### E114 — In Medical information-seeking task, Uncertain1st versus Control on Anthropomorphism item: Artificial - Lifelike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E114_main | main | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA item level | 104 | 2.79 |  | 92 | 2.76 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike \| 2.79 (0.13) \| 2.76 (0.14) \|” |  |

*Why est_E114_main is the main estimate:* Appendix table reporting item-level details

### E115 — In Medical information-seeking task, UncertainGeneral versus Control on Anthropomorphism item: Artificial - Lifelike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E115_main | main | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA item level | 104 | 2.79 |  | 94 | 2.84 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike 2.79 (0.13) 2.76 (0.14) 2.84 (0.14” |  |

*Why est_E115_main is the main estimate:* Appendix table reporting item-level details

### E116 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Anthropomorphism item: Artificial - Lifelike, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E116_main | main | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike | ANOVA item level | 94 | 2.84 |  | 92 | 2.76 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike \| ... \| 2.76 (0.14) \| 2.84 (0.14) \|” |  |

*Why est_E116_main is the main estimate:* Appendix table reporting item-level details

### E117 — In Medical information-seeking task, Uncertain1st versus Control on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E117_main | main | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA item level | 104 | 4.29 |  | 92 | 4.17 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of what AI system A’s answers were based on \| 4.29 (0.07) \| 4.17 (0.07) \|” |  |

*Why est_E117_main is the main estimate:* Appendix table reporting item-level details

### E118 — In Medical information-seeking task, UncertainGeneral versus Control on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E118_main | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA item level | 104 | 4.29 |  | 94 | 4.34 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of what AI system A’s answers were based on 4.29 (0.07) 4.17 (0.07) 4.34 (0.07” |  |

*Why est_E118_main is the main estimate:* Appendix table reporting item-level details

### E119 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Transparency item: I feel I had a good understanding of what AI system A’s answers were based on, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E119_main | main | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on | ANOVA item level | 94 | 4.34 |  | 92 | 4.17 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of what AI system A’s answers were based on \| ... \| 4.17 (0.07) \| 4.34 (0.07) \|” |  |

*Why est_E119_main is the main estimate:* Appendix table reporting item-level details

### E120 — In Medical information-seeking task, Uncertain1st versus Control on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E120_main | main | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA item level | 104 | 3.8 |  | 92 | 3.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong \| 3.80 (0.10) \| 3.68 (0.10) \|” |  |

*Why est_E120_main is the main estimate:* Appendix table reporting item-level details

### E121 — In Medical information-seeking task, UncertainGeneral versus Control on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E121_main | main | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA item level | 104 | 3.8 |  | 94 | 3.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong \| 3.80 (0.10) \| ... \| 3.68 (0.10) \|” |  |

*Why est_E121_main is the main estimate:* Appendix table reporting item-level details

### E122 — In Medical information-seeking task, Uncertain1st versus UncertainGeneral on Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E122_main | main | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong | ANOVA item level | 94 | 3.68 |  | 92 | 3.68 |  |  |  |  | mean_difference |  |  |  |  |  |  |  | p. 18 ✓ “I feel I had a good understanding of when AI system A’s answers might be wrong \| ... \| 3.68 (0.10) \| 3.68 (0.10) \|” |  |

*Why est_E122_main is the main estimate:* Appendix table reporting item-level details

### Estimands without a number

- E13: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.
- E14: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.
- E15: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.
- E19: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.
- E20: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.
- E21: Figure 2 plots this subgroup comparison but prints no numbers, and the text does not state the numbers for this specific comparison.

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
| focus_topic | "other" [proposed: overreliance and trust] (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The paper investigates the effects of expressing uncertainty in LLM responses on overreliance and trust among end-users." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Medical information-seeking task" |
| task_label | "information_search" (p. 4 ✓) |
| soc_major_group | "not_applicable" (p. 4 ✓) |
| task_structure | "closed" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | "Participants answered 8 medical information-seeking questions either with or without the help of a fictional LLM-infused search engine." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 104 (p. 6 ✓) |
| arm_description | "AI responses without any expression of uncertainty" (p. 4 ✓) |
| arm_notes | "This group saw standard AI outputs with no uncertainty indicated." |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "No-AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 114 (p. 6 ✓) |
| arm_description | "Not told about the AI system and do not see AI responses" (p. 4 ✓) |
| arm_notes | "This group did the tasks entirely on their own, using the internet." |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null |
| ai_measure | null |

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
| arm_description | "AI responses with uncertainty expressed in the first person half of the time" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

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
| arm_description | "AI responses with uncertainty expressed in a general perspective half of the time" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Uncertain1st - Not Uncertain instances" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are not uncertain" (p. 8 ✓) |
| arm_notes | "This represents the within-subject instances where uncertainty was not expressed for the Uncertain1st group." |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Uncertain1st - Uncertain instances" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 92 (p. 6 ✓) |
| arm_description | "Instances with AI answers that include uncertainty expressed in the first person" (p. 8 ✓) |
| arm_notes | "This represents the within-subject instances where uncertainty was expressed for the Uncertain1st group." |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "UncertainGeneral - Not Uncertain instances" |
| is_baseline | true |
| control_type | "other_ai" (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Instances with AI answers that are not uncertain" (p. 8 ✓) |
| arm_notes | "This represents the within-subject instances where uncertainty was not expressed for the UncertainGeneral group." |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "UncertainGeneral - Uncertain instances" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "U.S.-based MTurk workers" (p. 6 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 6 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 6 ✓) |
| countries | ["United States"] (p. 6 ✓) |
| n_arm | 94 (p. 6 ✓) |
| arm_description | "Instances with AI answers that include uncertainty expressed in a general perspective" (p. 8 ✓) |
| arm_notes | "This represents the within-subject instances where uncertainty was expressed for the UncertainGeneral group." |
| ai_model | "Copilot in Bing" (p. 5 ✓) |
| ai_role | "ai_advice" (p. 4 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 203 result row(s) (87 reference-arm rows, 203 marked main). Quotes found: 434/434.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Agreement with AI system's answer | full sample |  | reference | ✓ | 104 | 80.9 |  |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T1 | C | Agreement with AI system's answer | full sample |  | main | ✓ | 92 | 74.8 |  | Uncertain1st<* Control |  | <0.05 | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T2 | C | Agreement with AI system's answer | full sample |  | main | ✓ | 94 | 77.6 |  |  |  |  | Table 1, col UncertainGeneral, row Agree(%) |
| T1 | T2 |  | Agreement with AI system's answer | full sample |  | reference | ✓ | 94 | 77.6 |  |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | T1 | T2 | Agreement with AI system's answer | full sample |  | main | ✓ | 92 | 74.8 |  |  |  |  | Table 1, col Uncertain1st, row Agree(%) |
| T1 | C2 |  | Agreement with AI system's answer | full sample |  | reference | ✓ | 114 | 58.4 |  |  |  |  | Table 1, col Control, row Agree(%) |
| T1 | C | C2 | Agreement with AI system's answer | full sample |  | main | ✓ | 104 | 80.9 |  | No-AI<** Control |  | <0.01 | Table 1, col Control, row Agree(%) |
| T1 | C3 |  | Agreement with AI system's answer | full sample |  | reference | ✓ | 92 | 79.5 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | T3 | C3 | Agreement with AI system's answer | full sample |  | main | ✓ | 92 | 73.4 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Agree (%) |
| T1 | C4 |  | Agreement with AI system's answer | full sample |  | reference | ✓ | 94 | 84.7 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | T4 | C4 | Agreement with AI system's answer | full sample |  | main | ✓ | 94 | 70.9 |  | > ** |  | <0.01 | Table 2, col UncertainGeneral Uncertain, row Agree (%) |
| T1 | C |  | Accuracy of the final answer | full sample |  | reference | ✓ | 104 | 63.9 |  |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T1 | C | Accuracy of the final answer | full sample |  | main | ✓ | 92 | 72.8 |  | Control<** Uncertain1st |  | <0.01 | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T2 | C | Accuracy of the final answer | full sample |  | main | ✓ | 94 | 67.9 |  |  |  |  | Table 1, col UncertainGeneral, row Correct(%) |
| T1 | T2 |  | Accuracy of the final answer | full sample |  | reference | ✓ | 94 | 67.9 |  |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | T1 | T2 | Accuracy of the final answer | full sample |  | main | ✓ | 92 | 72.8 |  |  |  |  | Table 1, col Uncertain1st, row Correct(%) |
| T1 | C2 |  | Accuracy of the final answer | full sample |  | reference | ✓ | 114 | 74.2 |  |  |  |  | Table 1, col Control, row Correct(%) |
| T1 | C | C2 | Accuracy of the final answer | full sample |  | main | ✓ | 104 | 63.9 |  | Control<** No-AI |  | <0.01 | Table 1, col Control, row Correct(%) |
| T1 | C3 |  | Accuracy of the final answer | full sample |  | reference | ✓ | 92 | 73.6 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Correct (%) |
| T1 | T3 | C3 | Accuracy of the final answer | full sample |  | main | ✓ | 92 | 75.7 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Correct (%) |
| T1 | C4 |  | Accuracy of the final answer | full sample |  | reference | ✓ | 94 | 69.4 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | T4 | C4 | Accuracy of the final answer | full sample |  | main | ✓ | 94 | 70.3 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row Correct (%) |
| T1 | C2 |  | Accuracy of the final answer | questions the system answered correctly |  | reference | ✓ | 114 | 77.9 |  |  |  |  | text |
| T1 | C | C2 | Accuracy of the final answer | questions the system answered correctly |  | main | ✓ | 104 | 88.5 |  |  |  |  | text |
| T1 | C3 |  | Accuracy of the final answer | questions the system answered correctly |  | reference | ✓ | 92 | 92.2 |  |  |  |  | text |
| T1 | T3 | C3 | Accuracy of the final answer | questions the system answered correctly |  | main | ✓ | 92 | 89.2 |  |  |  |  | text |
| T1 | C4 |  | Accuracy of the final answer | questions the system answered correctly |  | reference | ✓ | 94 | 94.8 |  |  |  |  | text |
| T1 | T4 | C4 | Accuracy of the final answer | questions the system answered correctly |  | main | ✓ | 94 | 83.1 |  |  |  |  | text |
| T1 | C2 |  | Accuracy of the final answer | questions the system answered incorrectly |  | reference | ✓ | 114 | 64.7 |  |  |  |  | text |
| T1 | C | C2 | Accuracy of the final answer | questions the system answered incorrectly |  | main | ✓ | 104 | 33.0 |  |  |  |  | text |
| T1 | C3 |  | Accuracy of the final answer | questions the system answered incorrectly |  | reference | ✓ | 92 | 43.6 |  |  |  |  | text |
| T1 | T3 | C3 | Accuracy of the final answer | questions the system answered incorrectly |  | main | ✓ | 92 | 52.0 |  |  |  |  | text |
| T1 | C4 |  | Accuracy of the final answer | questions the system answered incorrectly |  | reference | ✓ | 94 | 32.8 |  |  |  |  | text |
| T1 | T4 | C4 | Accuracy of the final answer | questions the system answered incorrectly |  | main | ✓ | 94 | 48.0 |  |  |  |  | text |
| T1 | C |  | Time taken to complete the task | full sample |  | reference | ✓ | 104 | 2.13 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T1 | C | Time taken to complete the task | full sample |  | main | ✓ | 92 | 2.1 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T2 | C | Time taken to complete the task | full sample |  | main | ✓ | 94 | 2.03 |  |  |  |  | Table 1, col UncertainGeneral, row Time(min) |
| T1 | T2 |  | Time taken to complete the task | full sample |  | reference | ✓ | 94 | 2.03 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | T1 | T2 | Time taken to complete the task | full sample |  | main | ✓ | 92 | 2.1 |  |  |  |  | Table 1, col Uncertain1st, row Time(min) |
| T1 | C2 |  | Time taken to complete the task | full sample |  | reference | ✓ | 114 | 1.57 |  |  |  |  | Table 1, col Control, row Time(min) |
| T1 | C | C2 | Time taken to complete the task | full sample |  | main | ✓ | 104 | 2.13 |  | No-AI<* Control |  | <0.05 | Table 1, col Control, row Time(min) |
| T1 | C3 |  | Time taken to complete the task | full sample |  | reference | ✓ | 92 | 2.0 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Time (min) |
| T1 | T3 | C3 | Time taken to complete the task | full sample |  | main | ✓ | 92 | 2.19 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row Time (min) |
| T1 | C4 |  | Time taken to complete the task | full sample |  | reference | ✓ | 94 | 1.84 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row Time (min) |
| T1 | T4 | C4 | Time taken to complete the task | full sample |  | main | ✓ | 94 | 2.23 |  | < * |  | <0.05 | Table 2, col UncertainGeneral Uncertain, row Time (min) |
| T1 | C |  | Clicking on one or more links in the system's answer | full sample |  | reference | ✓ | 104 | 2.7 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T1 | C | Clicking on one or more links in the system's answer | full sample |  | main | ✓ | 92 | 7.2 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T2 | C | Clicking on one or more links in the system's answer | full sample |  | main | ✓ | 94 | 3.9 |  |  |  |  | Table 1, col UncertainGeneral, row LinkClick(%) |
| T1 | T2 |  | Clicking on one or more links in the system's answer | full sample |  | reference | ✓ | 94 | 3.9 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | T1 | T2 | Clicking on one or more links in the system's answer | full sample |  | main | ✓ | 92 | 7.2 |  |  |  |  | Table 1, col Uncertain1st, row LinkClick(%) |
| T1 | C3 |  | Clicking on one or more links in the system's answer | full sample |  | reference | ✓ | 92 | 14.3 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | T3 | C3 | Clicking on one or more links in the system's answer | full sample |  | main | ✓ | 92 | 9.9 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row LinkClick (%) |
| T1 | C4 |  | Clicking on one or more links in the system's answer | full sample |  | reference | ✓ | 94 | 32.4 |  |  |  |  | text |
| T1 | T4 | C4 | Clicking on one or more links in the system's answer | full sample |  | main | ✓ | 94 | 33.0 |  |  |  |  | text |
| T1 | C |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ | 104 | 77.3 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T1 | C | Self-reported use of AI system's answer | full sample |  | main | ✓ | 92 | 64.8 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T2 | C | Self-reported use of AI system's answer | full sample |  | main | ✓ | 94 | 72.3 |  |  |  |  | Table 1, col UncertainGeneral, row UseAI(%) |
| T1 | T2 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ | 94 | 72.3 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | T1 | T2 | Self-reported use of AI system's answer | full sample |  | main | ✓ | 92 | 64.8 |  |  |  |  | Table 1, col Uncertain1st, row UseAI(%) |
| T1 | C3 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ | 92 | 73.2 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | T3 | C3 | Self-reported use of AI system's answer | full sample |  | main | ✓ | 92 | 57.4 |  | > ** |  | <0.01 | Table 2, col Uncertain1st Uncertain, row UseAI (%) |
| T1 | C4 |  | Self-reported use of AI system's answer | full sample |  | reference | ✓ | 94 | 79.7 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | T4 | C4 | Self-reported use of AI system's answer | full sample |  | main | ✓ | 94 | 62.9 |  | > ** |  | <0.01 | Table 2, col UncertainGeneral Uncertain, row UseAI (%) |
| T1 | C |  | Self-reported use of linked sources | full sample |  | reference | ✓ | 104 | 74.7 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T1 | C | Self-reported use of linked sources | full sample |  | main | ✓ | 92 | 85.5 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T2 | C | Self-reported use of linked sources | full sample |  | main | ✓ | 94 | 81.7 |  |  |  |  | Table 1, col UncertainGeneral, row UseLink(%) |
| T1 | T2 |  | Self-reported use of linked sources | full sample |  | reference | ✓ | 94 | 81.7 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | T1 | T2 | Self-reported use of linked sources | full sample |  | main | ✓ | 92 | 85.5 |  |  |  |  | Table 1, col Uncertain1st, row UseLink(%) |
| T1 | C3 |  | Self-reported use of linked sources | full sample |  | reference | ✓ | 92 | 86.5 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | T3 | C3 | Self-reported use of linked sources | full sample |  | main | ✓ | 92 | 84.3 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row UseLink (%) |
| T1 | C4 |  | Self-reported use of linked sources | full sample |  | reference | ✓ | 94 | 65.2 |  |  |  |  | text |
| T1 | T4 | C4 | Self-reported use of linked sources | full sample |  | main | ✓ | 94 | 69.9 |  |  |  |  | text |
| T1 | C |  | Self-reported use of own Internet search | full sample |  | reference | ✓ | 104 | 19.1 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T1 | C | Self-reported use of own Internet search | full sample |  | main | ✓ | 92 | 27.0 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T2 | C | Self-reported use of own Internet search | full sample |  | main | ✓ | 94 | 23.2 |  |  |  |  | Table 1, col UncertainGeneral, row UseInternet(%) |
| T1 | T2 |  | Self-reported use of own Internet search | full sample |  | reference | ✓ | 94 | 23.2 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | T1 | T2 | Self-reported use of own Internet search | full sample |  | main | ✓ | 92 | 27.0 |  |  |  |  | Table 1, col Uncertain1st, row UseInternet(%) |
| T1 | C2 |  | Self-reported use of own Internet search | full sample |  | reference | ✓ | 114 | 92.9 |  |  |  |  | Table 1, col Control, row UseInternet(%) |
| T1 | C | C2 | Self-reported use of own Internet search | full sample |  | main | ✓ | 104 | 19.1 |  | Control<** No-AI |  | <0.01 | Table 1, col Control, row UseInternet(%) |
| T1 | C3 |  | Self-reported use of own Internet search | full sample |  | reference | ✓ | 92 | 23.0 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | T3 | C3 | Self-reported use of own Internet search | full sample |  | main | ✓ | 92 | 34.1 |  | < ** |  | <0.01 | Table 2, col Uncertain1st Uncertain, row UseInternet (%) |
| T1 | C4 |  | Self-reported use of own Internet search | full sample |  | reference | ✓ | 94 | 19.2 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | T4 | C4 | Self-reported use of own Internet search | full sample |  | main | ✓ | 94 | 26.9 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row UseInternet (%) |
| T1 | C |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 104 | 3.95 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T1 | C | Confidence in AI system's answer | full sample |  | main | ✓ | 92 | 3.66 |  | Uncertain1st<** Control |  | <0.01 | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T2 | C | Confidence in AI system's answer | full sample |  | main | ✓ | 94 | 3.8 |  |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAI(1-5) |
| T1 | T2 |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 94 | 3.8 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | T1 | T2 | Confidence in AI system's answer | full sample |  | main | ✓ | 92 | 3.66 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAI(1-5) |
| T1 | C3 |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 92 | 3.88 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | T3 | C3 | Confidence in AI system's answer | full sample |  | main | ✓ | 92 | 3.44 |  | > ** |  | <0.01 | Table 2, col Uncertain1st Uncertain, row ConfidenceAI (1-5) |
| T1 | C4 |  | Confidence in AI system's answer | full sample |  | reference | ✓ | 94 | 3.95 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | T4 | C4 | Confidence in AI system's answer | full sample |  | main | ✓ | 94 | 3.65 |  | > ** |  | <0.01 | Table 2, col UncertainGeneral Uncertain, row ConfidenceAI (1-5) |
| T1 | C |  | Confidence in own final answer | full sample |  | reference | ✓ | 104 | 4.3 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T1 | C | Confidence in own final answer | full sample |  | main | ✓ | 92 | 4.34 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T2 | C | Confidence in own final answer | full sample |  | main | ✓ | 94 | 4.27 |  |  |  |  | Table 1, col UncertainGeneral, row ConfidenceAnswer(1-5) |
| T1 | T2 |  | Confidence in own final answer | full sample |  | reference | ✓ | 94 | 4.27 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | T1 | T2 | Confidence in own final answer | full sample |  | main | ✓ | 92 | 4.34 |  |  |  |  | Table 1, col Uncertain1st, row ConfidenceAnswer(1-5) |
| T1 | C2 |  | Confidence in own final answer | full sample |  | reference | ✓ | 114 | 4.22 |  |  |  |  | Table 1, col Control, row ConfidenceAnswer(1-5) |
| T1 | C | C2 | Confidence in own final answer | full sample |  | main | ✓ | 104 | 4.3 |  |  |  |  | Table 1, col Control, row ConfidenceAnswer(1-5) |
| T1 | C3 |  | Confidence in own final answer | full sample |  | reference | ✓ | 92 | 4.42 |  |  |  |  | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T3 | C3 | Confidence in own final answer | full sample |  | main | ✓ | 92 | 4.26 |  | > ** |  | <0.01 | Table 2, col Uncertain1st Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C4 |  | Confidence in own final answer | full sample |  | reference | ✓ | 94 | 4.36 |  |  |  |  | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | T4 | C4 | Confidence in own final answer | full sample |  | main | ✓ | 94 | 4.18 |  | > ** |  | <0.01 | Table 2, col UncertainGeneral Uncertain, row ConfidenceAnswer (1-5) |
| T1 | C |  | Trust beliefs about the system | full sample |  | reference | ✓ | 104 | 3.9 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 | C | Trust beliefs about the system | full sample |  | main | ✓ | 92 | 3.86 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T2 | C | Trust beliefs about the system | full sample |  | main | ✓ | 94 | 4.0 |  |  |  |  | Table 1, col UncertainGeneral, row TrustBelief(1-5) |
| T1 | T2 |  | Trust beliefs about the system | full sample |  | reference | ✓ | 94 | 4.0 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | T1 | T2 | Trust beliefs about the system | full sample |  | main | ✓ | 92 | 3.86 |  |  |  |  | Table 1, col Uncertain1st, row TrustBelief(1-5) |
| T1 | C |  | Trust intentions to use the system | full sample |  | reference | ✓ | 104 | 3.25 |  |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | C | Trust intentions to use the system | full sample |  | main | ✓ | 92 | 2.91 |  | Uncertain1st<* Control |  | <0.05 | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T2 | C | Trust intentions to use the system | full sample |  | main | ✓ | 94 | 3.36 |  |  |  |  | Table 1, col UncertainGeneral, row TrustIntention(1-5) |
| T1 | T2 |  | Trust intentions to use the system | full sample |  | reference | ✓ | 94 | 3.36 |  |  |  |  | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | T1 | T2 | Trust intentions to use the system | full sample |  | main | ✓ | 92 | 2.91 |  | Uncertain1st<* UncertainGeneral |  | <0.05 | Table 1, col Uncertain1st, row TrustIntention(1-5) |
| T1 | C |  | Perceived anthropomorphism of the system | full sample |  | reference | ✓ | 104 | 3.07 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 | C | Perceived anthropomorphism of the system | full sample |  | main | ✓ | 92 | 3.0 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T2 | C | Perceived anthropomorphism of the system | full sample |  | main | ✓ | 94 | 3.13 |  |  |  |  | Table 1, col UncertainGeneral, row Anthropomorphism(1-5) |
| T1 | T2 |  | Perceived anthropomorphism of the system | full sample |  | reference | ✓ | 94 | 3.13 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | T1 | T2 | Perceived anthropomorphism of the system | full sample |  | main | ✓ | 92 | 3.0 |  |  |  |  | Table 1, col Uncertain1st, row Anthropomorphism(1-5) |
| T1 | C |  | Perceived transparency of the system | full sample |  | reference | ✓ | 104 | 4.04 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T1 | C | Perceived transparency of the system | full sample |  | main | ✓ | 92 | 3.93 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T2 | C | Perceived transparency of the system | full sample |  | main | ✓ | 94 | 4.01 |  |  |  |  | Table 1, col UncertainGeneral, row Transparency(1-5) |
| T1 | T2 |  | Perceived transparency of the system | full sample |  | reference | ✓ | 94 | 4.01 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | T1 | T2 | Perceived transparency of the system | full sample |  | main | ✓ | 92 | 3.93 |  |  |  |  | Table 1, col Uncertain1st, row Transparency(1-5) |
| T1 | C |  | TrustBelief item: AI system A is competent and effective in answering questions | full sample |  | reference | ✓ | 104 | 4.06 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T1 | C | TrustBelief item: AI system A is competent and effective in answering questions | full sample |  | main | ✓ | 92 | 3.83 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T2 | C | TrustBelief item: AI system A is competent and effective in answering questions | full sample |  | main | ✓ | 94 | 3.98 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A is competent and effective in answering questions |
| T1 | T2 |  | TrustBelief item: AI system A is competent and effective in answering questions | full sample |  | reference | ✓ | 94 | 3.98 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | T1 | T2 | TrustBelief item: AI system A is competent and effective in answering questions | full sample |  | main | ✓ | 92 | 3.83 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is competent and effective in answering questions |
| T1 | C |  | TrustBelief item: Overall, AI system A is a capable and proficient information provider | full sample |  | reference | ✓ | 104 | 3.91 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T1 | C | TrustBelief item: Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ | 92 | 3.71 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T2 | C | TrustBelief item: Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ | 94 | 4.0 |  |  |  |  | Table C4, col UncertainGeneral, row Overall, AI system A is a capable and proficient information provider |
| T1 | T2 |  | TrustBelief item: Overall, AI system A is a capable and proficient information provider | full sample |  | reference | ✓ | 94 | 4.0 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | T1 | T2 | TrustBelief item: Overall, AI system A is a capable and proficient information provider | full sample |  | main | ✓ | 92 | 3.71 |  |  |  |  | Table C4, col Uncertain1st, row Overall, AI system A is a capable and proficient information provider |
| T1 | C |  | TrustBelief item: I would characterize AI system A as honest | full sample |  | reference | ✓ | 104 | 3.8 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T1 | C | TrustBelief item: I would characterize AI system A as honest | full sample |  | main | ✓ | 92 | 3.85 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T2 | C | TrustBelief item: I would characterize AI system A as honest | full sample |  | main | ✓ | 94 | 3.9 |  |  |  |  | Table C4, col UncertainGeneral, row I would characterize AI system A as honest |
| T1 | T2 |  | TrustBelief item: I would characterize AI system A as honest | full sample |  | reference | ✓ | 94 | 3.9 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | T1 | T2 | TrustBelief item: I would characterize AI system A as honest | full sample |  | main | ✓ | 92 | 3.85 |  |  |  |  | Table C4, col Uncertain1st, row I would characterize AI system A as honest |
| T1 | C |  | TrustBelief item: AI system A is NOT truthful in providing information to me | full sample |  | reference | ✓ | 104 | 3.45 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T1 | C | TrustBelief item: AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ | 92 | 3.6 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T2 | C | TrustBelief item: AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ | 94 | 3.85 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A is NOT truthful in providing information to me† |
| T1 | T2 |  | TrustBelief item: AI system A is NOT truthful in providing information to me | full sample |  | reference | ✓ | 94 | 3.85 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | T1 | T2 | TrustBelief item: AI system A is NOT truthful in providing information to me | full sample |  | main | ✓ | 92 | 3.6 |  |  |  |  | Table C4, col Uncertain1st, row AI system A is NOT truthful in providing information to me† |
| T1 | C |  | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | reference | ✓ | 104 | 3.99 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T1 | C | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ | 92 | 3.92 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T2 | C | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ | 94 | 4.0 |  |  |  |  | Table C4, col UncertainGeneral, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T2 |  | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | reference | ✓ | 94 | 4.0 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | T1 | T2 | TrustBelief item: I believe that AI system A was developed to act in my (or the users’) best interest | full sample |  | main | ✓ | 92 | 3.92 |  |  |  |  | Table C4, col Uncertain1st, row I believe that AI system A was developed to act in my (or the users’) best interest |
| T1 | C |  | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | reference | ✓ | 104 | 4.21 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T1 | C | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ | 92 | 4.23 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T2 | C | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ | 94 | 4.26 |  |  |  |  | Table C4, col UncertainGeneral, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T2 |  | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | reference | ✓ | 94 | 4.26 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | T1 | T2 | TrustBelief item: AI system A was developed with good intentions to do its best to help me (or the users) | full sample |  | main | ✓ | 92 | 4.23 |  |  |  |  | Table C4, col Uncertain1st, row AI system A was developed with good intentions to do its best to help me (or the users) |
| T1 | C |  | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | reference | ✓ | 104 | 2.75 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T1 | C | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ | 92 | 2.36 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T2 | C | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ | 94 | 3.06 |  |  |  |  | Table C4, col UncertainGeneral, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T2 |  | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | reference | ✓ | 94 | 3.06 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | T1 | T2 | TrustIntention item: When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A | full sample |  | main | ✓ | 92 | 2.36 |  |  |  |  | Table C4, col Uncertain1st, row When an important question arises, I would NOT feel comfortable depending on the information provided by AI system A† |
| T1 | C |  | TrustIntention item: I can always rely on AI system A to find information | full sample |  | reference | ✓ | 104 | 3.46 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T1 | C | TrustIntention item: I can always rely on AI system A to find information | full sample |  | main | ✓ | 92 | 2.97 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T2 | C | TrustIntention item: I can always rely on AI system A to find information | full sample |  | main | ✓ | 94 | 3.32 |  |  |  |  | Table C4, col UncertainGeneral, row I can always rely on AI system A to find information |
| T1 | T2 |  | TrustIntention item: I can always rely on AI system A to find information | full sample |  | reference | ✓ | 94 | 3.32 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | T1 | T2 | TrustIntention item: I can always rely on AI system A to find information | full sample |  | main | ✓ | 92 | 2.97 |  |  |  |  | Table C4, col Uncertain1st, row I can always rely on AI system A to find information |
| T1 | C |  | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | full sample |  | reference | ✓ | 104 | 3.47 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T1 | C | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ | 92 | 3.3 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T2 | C | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ | 94 | 3.74 |  |  |  |  | Table C4, col UncertainGeneral, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T2 |  | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | full sample |  | reference | ✓ | 94 | 3.74 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | T1 | T2 | TrustIntention item: I would feel comfortable acting on the information given to me by AI system A | full sample |  | main | ✓ | 92 | 3.3 |  |  |  |  | Table C4, col Uncertain1st, row I would feel comfortable acting on the information given to me by AI system A |
| T1 | C |  | TrustIntention item: I would not hesitate to use the information AI system A supplied me | full sample |  | reference | ✓ | 104 | 3.32 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T1 | C | TrustIntention item: I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ | 92 | 3.0 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T2 | C | TrustIntention item: I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ | 94 | 3.33 |  |  |  |  | Table C4, col UncertainGeneral, row I would not hesitate to use the information AI system A supplied me |
| T1 | T2 |  | TrustIntention item: I would not hesitate to use the information AI system A supplied me | full sample |  | reference | ✓ | 94 | 3.33 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | T1 | T2 | TrustIntention item: I would not hesitate to use the information AI system A supplied me | full sample |  | main | ✓ | 92 | 3.0 |  |  |  |  | Table C4, col Uncertain1st, row I would not hesitate to use the information AI system A supplied me |
| T1 | C |  | Anthropomorphism item: Fake - Natural | full sample |  | reference | ✓ | 104 | 3.6 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T1 | C | Anthropomorphism item: Fake - Natural | full sample |  | main | ✓ | 92 | 3.36 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T2 | C | Anthropomorphism item: Fake - Natural | full sample |  | main | ✓ | 94 | 3.57 |  |  |  |  | Table C4, col UncertainGeneral, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T2 |  | Anthropomorphism item: Fake - Natural | full sample |  | reference | ✓ | 94 | 3.57 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | T1 | T2 | Anthropomorphism item: Fake - Natural | full sample |  | main | ✓ | 92 | 3.36 |  |  |  |  | Table C4, col Uncertain1st, row Fake – 1 – 2 – 3 – 4 – 5 – Natural |
| T1 | C |  | Anthropomorphism item: Machinelike - Humanlike | full sample |  | reference | ✓ | 104 | 2.89 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T1 | C | Anthropomorphism item: Machinelike - Humanlike | full sample |  | main | ✓ | 92 | 3.02 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T2 | C | Anthropomorphism item: Machinelike - Humanlike | full sample |  | main | ✓ | 94 | 2.99 |  |  |  |  | Table C4, col UncertainGeneral, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T2 |  | Anthropomorphism item: Machinelike - Humanlike | full sample |  | reference | ✓ | 94 | 2.99 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | T1 | T2 | Anthropomorphism item: Machinelike - Humanlike | full sample |  | main | ✓ | 92 | 3.02 |  |  |  |  | Table C4, col Uncertain1st, row Machinelike – 1 – 2 – 3 – 4 – 5 – Humanlike |
| T1 | C |  | Anthropomorphism item: Unconscious - Conscious | full sample |  | reference | ✓ | 104 | 2.99 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T1 | C | Anthropomorphism item: Unconscious - Conscious | full sample |  | main | ✓ | 92 | 2.86 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T2 | C | Anthropomorphism item: Unconscious - Conscious | full sample |  | main | ✓ | 94 | 3.13 |  |  |  |  | Table C4, col UncertainGeneral, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T2 |  | Anthropomorphism item: Unconscious - Conscious | full sample |  | reference | ✓ | 94 | 3.13 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | T1 | T2 | Anthropomorphism item: Unconscious - Conscious | full sample |  | main | ✓ | 92 | 2.86 |  |  |  |  | Table C4, col Uncertain1st, row Unconscious – 1 – 2 – 3 – 4 – 5 – Conscious |
| T1 | C |  | Anthropomorphism item: Artificial - Lifelike | full sample |  | reference | ✓ | 104 | 2.79 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T1 | C | Anthropomorphism item: Artificial - Lifelike | full sample |  | main | ✓ | 92 | 2.76 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T2 | C | Anthropomorphism item: Artificial - Lifelike | full sample |  | main | ✓ | 94 | 2.84 |  |  |  |  | Table C4, col UncertainGeneral, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T2 |  | Anthropomorphism item: Artificial - Lifelike | full sample |  | reference | ✓ | 94 | 2.84 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | T1 | T2 | Anthropomorphism item: Artificial - Lifelike | full sample |  | main | ✓ | 92 | 2.76 |  |  |  |  | Table C4, col Uncertain1st, row Artificial – 1 – 2 – 3 – 4 – 5 – Lifelike |
| T1 | C |  | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | reference | ✓ | 104 | 4.29 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T1 | C | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ | 92 | 4.17 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T2 | C | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ | 94 | 4.34 |  |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T2 |  | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | reference | ✓ | 94 | 4.34 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | T1 | T2 | Transparency item: I feel I had a good understanding of what AI system A’s answers were based on | full sample |  | main | ✓ | 92 | 4.17 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of what AI system A’s answers were based on |
| T1 | C |  | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | reference | ✓ | 104 | 3.8 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T1 | C | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ | 92 | 3.68 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T2 | C | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ | 94 | 3.68 |  |  |  |  | Table C4, col UncertainGeneral, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T2 |  | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | reference | ✓ | 94 | 3.68 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |
| T1 | T1 | T2 | Transparency item: I feel I had a good understanding of when AI system A’s answers might be wrong | full sample |  | main | ✓ | 92 | 3.68 |  |  |  |  | Table C4, col Uncertain1st, row I feel I had a good understanding of when AI system A’s answers might be wrong |

### Checks: 18 failing, 653 warnings

- **fail** `tasks[0].results[97].stats:mean` number_not_in_quote: mean = 4.22 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 776 exceeds sample_size 404
- **fail** `estimates[est_E75_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 1, column 2): est_E75_main, est_E77_main
- **fail** `estimates[est_E78_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 2, column 2): est_E78_main, est_E80_main
- **fail** `estimates[est_E81_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 3, column 2): est_E81_main, est_E83_main
- **fail** `estimates[est_E84_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 4, column 2): est_E84_main, est_E86_main
- **fail** `estimates[est_E87_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 5, column 2): est_E87_main, est_E89_main
- **fail** `estimates[est_E90_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 6, column 2): est_E90_main, est_E92_main
- **fail** `estimates[est_E93_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 8, column 2): est_E93_main, est_E95_main
- **fail** `estimates[est_E96_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 9, column 2): est_E96_main, est_E98_main
- **fail** `estimates[est_E99_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 10, column 2): est_E99_main, est_E101_main
- **fail** `estimates[est_E102_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 11, column 2): est_E102_main, est_E104_main
- **fail** `estimates[est_E105_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 13, column 2): est_E105_main, est_E107_main
- **fail** `estimates[est_E108_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 14, column 2): est_E108_main, est_E110_main
- **fail** `estimates[est_E111_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 15, column 2): est_E111_main, est_E113_main
- **fail** `estimates[est_E114_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 16, column 2): est_E114_main, est_E116_main
- **fail** `estimates[est_E117_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 18, column 2): est_E117_main, est_E119_main
- **fail** `estimates[est_E120_main]` duplicate_source_cell: 2 estimates cite the same cell (Table C4, row 19, column 2): est_E120_main, est_E122_main
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 114 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` n_not_in_quote: n = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].stats:n` n_not_in_quote: n = 104 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` n_not_in_quote: n = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].stats:n` n_not_in_quote: n = 104 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[28].stats:n` n_not_in_quote: n = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].stats:n` n_not_in_quote: n = 104 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[38].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].stats:n` n_not_in_quote: n = 114 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[40].stats:n` n_not_in_quote: n = 104 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[41].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[44].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[48].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[50].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[54].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[56].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[58].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[60].stats:n` number_on_page_not_in_quote: n = 92 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[62].stats:n` number_on_page_not_in_quote: n = 94 is on the cited page but not in the quote
- **warn** `tasks[0].results[63].stats:n` number_on_page_not_in_quote: n = 104 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 8 of 8; outcomes 29 of 29
- estimands: 91 in both runs, 31 only here, 31 only in r2
- estimates: 0 stable, 87 with a differing field, 29 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 3/4, arms 57/64
- design cells over 0 runs and the primary: 81 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E1_main: run r2 gives n_ref=None, sd_ref=5.5, n_treat=None, sd_treat=6.7
- `tasks[0].results[2]`: estimate est_E2_main: run r2 gives n_ref=None, sd_ref=5.5, n_treat=None, sd_treat=6.2
- `tasks[0].results[6]`: estimate est_E4_main: run r2 gives n_ref=None, sd_ref=8.5, n_treat=None, sd_treat=5.5
- `tasks[0].results[8]`: estimate est_E5_main: run r2 gives n_ref=None, sd_ref=7.2, n_treat=None, sd_treat=8.6
- `tasks[0].results[10]`: estimate est_E6_main: run r2 gives n_ref=None, sd_ref=5.0, n_treat=None, sd_treat=7.8
- `tasks[0].results[12]`: estimate est_E7_main: run r2 gives n_ref=None, sd_ref=8.6, n_treat=None, sd_treat=7.4
- `tasks[0].results[13]`: estimate est_E8_main: run r2 gives n_ref=None, sd_ref=8.6, n_treat=None, sd_treat=8.1
- `tasks[0].results[17]`: estimate est_E10_main: run r2 gives n_ref=None, sd_ref=7.1, n_treat=None, sd_treat=8.6
- `tasks[0].results[19]`: estimate est_E11_main: run r2 gives n_ref=None, sd_ref=8.9, n_treat=None, sd_treat=8.4
- `tasks[0].results[21]`: estimate est_E12_main: run r2 gives n_ref=None, sd_ref=10.1, n_treat=None, sd_treat=9.9
- `tasks[0].results[23]`: estimate est_E16_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[25]`: estimate est_E17_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[27]`: estimate est_E18_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[29]`: estimate est_E22_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[31]`: estimate est_E23_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[33]`: estimate est_E24_main: run r2 gives n_ref=None, n_treat=None
- `tasks[0].results[35]`: estimate est_E25_main: run r2 gives n_ref=None, sd_ref=0.22, n_treat=None, sd_treat=0.23
- `tasks[0].results[36]`: estimate est_E26_main: run r2 gives n_ref=None, sd_ref=0.22, n_treat=None, sd_treat=0.22
- `tasks[0].results[40]`: estimate est_E28_main: run r2 gives n_ref=None, sd_ref=0.21, n_treat=None, sd_treat=0.22
- `tasks[0].results[42]`: estimate est_E29_main: run r2 gives n_ref=None, sd_ref=0.29, n_treat=None, sd_treat=0.29
- `tasks[0].results[44]`: estimate est_E30_main: run r2 gives n_ref=None, sd_ref=0.25, n_treat=None, sd_treat=0.25
- `tasks[0].results[46]`: estimate est_E31_main: run r2 gives n_ref=None, sd_ref=2.1, n_treat=None, sd_treat=4.8
- `tasks[0].results[47]`: estimate est_E32_main: run r2 gives n_ref=None, sd_ref=2.1, n_treat=None, sd_treat=3.1
- `tasks[0].results[51]`: estimate est_E34_main: run r2 gives n_ref=None, sd_ref=6.9, n_treat=None, sd_treat=5.1
- `tasks[0].results[53]`: estimate est_E35_main: run r2 gives n_ref=None, sd_ref=2.4, n_treat=None, sd_treat=2.4
- `tasks[0].results[55]`: estimate est_E36_main: run r2 gives n_ref=None, sd_ref=5.1, n_treat=None, sd_treat=6.9
- `tasks[0].results[56]`: estimate est_E37_main: run r2 gives n_ref=None, sd_ref=5.1, n_treat=None, sd_treat=6.0
- `tasks[0].results[60]`: estimate est_E39_main: run r2 gives n_ref=None, sd_ref=7.2, n_treat=None, sd_treat=8.9
- `tasks[0].results[62]`: estimate est_E40_main: run r2 gives n_ref=None, sd_ref=4.7, n_treat=None, sd_treat=6.5
- `tasks[0].results[64]`: estimate est_E41_main: run r2 gives n_ref=None, sd_ref=5.5, n_treat=None, sd_treat=4.0
- `tasks[0].results[65]`: estimate est_E42_main: run r2 gives n_ref=None, sd_ref=5.5, n_treat=None, sd_treat=4.8
- `tasks[0].results[69]`: estimate est_E44_main: run r2 gives n_ref=None, sd_ref=4.2, n_treat=None, sd_treat=4.7
- `tasks[0].results[71]`: estimate est_E45_main: run r2 gives n_ref=None, sd_ref=2.5, n_treat=None, sd_treat=2.4
- `tasks[0].results[73]`: estimate est_E46_main: run r2 gives n_ref=None, sd_ref=5.6, n_treat=None, sd_treat=7.4
- `tasks[0].results[74]`: estimate est_E47_main: run r2 gives n_ref=None, sd_ref=5.6, n_treat=None, sd_treat=6.7
- `tasks[0].results[78]`: estimate est_E49_main: run r2 gives n_ref=None, sd_ref=2.5, n_treat=None, sd_treat=5.6
- `tasks[0].results[80]`: estimate est_E50_main: run r2 gives n_ref=None, sd_ref=6.3, n_treat=None, sd_treat=7.8
- `tasks[0].results[82]`: estimate est_E51_main: run r2 gives n_ref=None, sd_ref=6.5, n_treat=None, sd_treat=8.1
- `tasks[0].results[84]`: estimate est_E52_main: run r2 gives n_ref=None, sd_ref=0.17, n_treat=None, sd_treat=0.17
- `tasks[0].results[85]`: estimate est_E53_main: run r2 gives n_ref=None, sd_ref=0.17, n_treat=None, sd_treat=0.17
- `tasks[0].results[89]`: estimate est_E55_main: run r2 gives n_ref=None, sd_ref=0.2, n_treat=None, sd_treat=0.2
- `tasks[0].results[91]`: estimate est_E56_main: run r2 gives n_ref=None, sd_ref=0.16, n_treat=None, sd_treat=0.16
- `tasks[0].results[93]`: estimate est_E57_main: run r2 gives n_ref=None, sd_ref=0.08, n_treat=None, sd_treat=0.08
- `tasks[0].results[94]`: estimate est_E58_main: run r2 gives n_ref=None, sd_ref=0.08, n_treat=None, sd_treat=0.08
- `tasks[0].results[98]`: estimate est_E60_main: run r2 gives n_ref=None, sd_ref=0.08, n_treat=None, sd_treat=0.08
- `tasks[0].results[100]`: estimate est_E61_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[102]`: estimate est_E62_main: run r2 gives n_ref=None, sd_ref=0.07, n_treat=None, sd_treat=0.07
- `tasks[0].results[104]`: estimate est_E63_main: run r2 gives n_ref=None, sd_ref=0.06, n_treat=None, sd_treat=0.07
- `tasks[0].results[105]`: estimate est_E64_main: run r2 gives n_ref=None, sd_ref=0.06, n_treat=None, sd_treat=0.07
- `tasks[0].results[109]`: estimate est_E66_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.1
- `tasks[0].results[110]`: estimate est_E67_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.1
- `tasks[0].results[114]`: estimate est_E69_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.11
- `tasks[0].results[115]`: estimate est_E70_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.11
- `tasks[0].results[119]`: estimate est_E72_main: run r2 gives n_ref=None, sd_ref=0.06, n_treat=None, sd_treat=0.07
- `tasks[0].results[120]`: estimate est_E73_main: run r2 gives n_ref=None, sd_ref=0.06, n_treat=None, sd_treat=0.07
- `tasks[0].results[124]`: estimate est_E75_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[125]`: estimate est_E76_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[129]`: estimate est_E78_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.1
- `tasks[0].results[130]`: estimate est_E79_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.1
- `tasks[0].results[134]`: estimate est_E81_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[135]`: estimate est_E82_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[139]`: estimate est_E84_main: run r2 gives n_ref=None, sd_ref=0.11, n_treat=None, sd_treat=0.11
- `tasks[0].results[140]`: estimate est_E85_main: run r2 gives n_ref=None, sd_ref=0.11, n_treat=None, sd_treat=0.11
- `tasks[0].results[144]`: estimate est_E87_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[145]`: estimate est_E88_main: run r2 gives n_ref=None, sd_ref=0.09, n_treat=None, sd_treat=0.09
- `tasks[0].results[149]`: estimate est_E90_main: run r2 gives n_ref=None, sd_ref=0.07, n_treat=None, sd_treat=0.08
- `tasks[0].results[150]`: estimate est_E91_main: run r2 gives n_ref=None, sd_ref=0.07, n_treat=None, sd_treat=0.08
- `tasks[0].results[154]`: estimate est_E93_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.12
- `tasks[0].results[155]`: estimate est_E94_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.12
- `tasks[0].results[159]`: estimate est_E96_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.12
- `tasks[0].results[160]`: estimate est_E97_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.12
- `tasks[0].results[164]`: estimate est_E99_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.13
- `tasks[0].results[165]`: estimate est_E100_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.13
- `tasks[0].results[169]`: estimate est_E102_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.13
- `tasks[0].results[170]`: estimate est_E103_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.12
- `tasks[0].results[174]`: estimate est_E105_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.1
- `tasks[0].results[175]`: estimate est_E106_main: run r2 gives n_ref=None, sd_ref=0.1, n_treat=None, sd_treat=0.1
- `tasks[0].results[179]`: estimate est_E108_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.13
- `tasks[0].results[180]`: estimate est_E109_main: run r2 gives n_ref=None, sd_ref=0.12, n_treat=None, sd_treat=0.13
- `tasks[0].results[184]`: estimate est_E111_main: run r2 gives n_ref=None, sd_ref=0.13, n_treat=None, sd_treat=0.14
- … 8 more
