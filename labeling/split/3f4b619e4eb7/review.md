# Split extraction, a trial — ChatGPT-Assisted Decision-Making: An In-Depth Exploration of the Human–AI Interaction (3f4b619e4eb7)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 119,954 input and 88,018 output tokens, about $1.30. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Vignette 1 - Report drafting | Participants drafted a SALUTE report based on a vignette. | military higher education students | p. 6 ✓ “Draft a SALUTE report, which is a military form that conveys correct, relevant, sufficient, and concise information” |
| T2 | Vignette 2 - Knowledge summarization | Participants determined if a commander should trust his intuition and summarized knowledge about intuition validity. | military higher education students | p. 6 ✓ “Determine if George should trust his intuition. Participants were expected to summarize the knowledge” |
| T3 | Vignette 3 - Idea generation | Participants generated ideas to solve six problems regarding reducing insurgency control. | military higher education students | p. 6 ✓ “Choose a project among a list of alternatives... Generate ideas to solve the following six problems” |
| T4 | Vignette 4 - Problem solving based on knowledge of principles | Participants chose the appropriate reaction to a local leader's cheek kiss. | military higher education students | p. 6 ✓ “Choose an appropriate reaction of the young officer among a list of alternatives that included: explaining the leader on a calm tone” |
| T5 | Vignette 5 - Problem solving based on procedural knowledge | Participants chose the appropriate reaction to a visitor leaving a dubious backpack. | military higher education students | p. 7 ✓ “Choose an appropriate reaction of the officer among a list of alternatives that included: drawing the visitor’s attention to the fact that he is violating” |
| T6 | Pooled over T1, T2, T3, T4, T5 | Pooled over T1, T2, T3, T4, T5 for subjective ratings of the output. | military higher education students | p. 10 ✓ “Across all vignettes, participants in the ChatGPT group rated the information as significantly more relevant, sufficient, and trustworthy” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6 | yes | placebo_tool | Control | Google Advanced Search | military higher education students | 95 | p. 7 ✓ “the control group used Google Advanced Search and consisted of 95 participants” | p. 7 ✓ “the control group used Google Advanced Search and consisted of 95 participants (51 novices, 44 experienced)” |
| T1 | T1, T2, T3, T4, T5, T6 |  |  | GPT-3.5 | GPT-3.5 | military higher education students | 125 | p. 7 ✓ “experimental group used GPT-3.5 and included 125 participants” | p. 7 ✓ “The study involved an intervention where the experimental group used GPT-3.5 and included 125 participants” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Accuracy of answers to vignette | proportion | up | performance | rating | productivity_quality | output | assessor scores standardized against maximum possible | p. 7 ✓ “Accuracy was measured based on correctness of the responses given by participants, as judged by assessors.” |
| O2 | Time spent in solving the vignette | minutes | down | performance | duration | productivity_time | worker | self-measured by participants in minutes | p. 7 ✓ “Time spent on solving each of the vignettes was self-measured by participants in minutes.” |
| O3 | Contribution of assistant | percentage | neutral | behaviour |  | adoption_usage | worker | estimated by participants as a percentage | p. 7 ✓ “The retention of answers was estimated by participants as a percentage. For each vignette, they were asked to indicate what portion” |
| O4 | Perceived relevance | 1-5 scale | up | subjective |  | secondary_outcome | worker | participants’ ratings on a scale from 1 to 5 | p. 9 ✓ “Data regarding perception on relevance, sufficiency, and trustworthiness of ChatGPT output was obtained by collecting participants’ ratings on a scale from 1 (totally disagree) to 5 (totally agree)” |
| O5 | Perceived sufficiency | 1-5 scale | up | subjective |  | secondary_outcome | worker | participants’ ratings on a scale from 1 to 5 | p. 11 ✓ “Average sufficiency of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.” |
| O6 | Perceived trustworthiness | 1-5 scale | up | subjective |  | secondary_outcome | worker | participants’ ratings on a scale from 1 to 5 | p. 11 ✓ “Average trustworthiness of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.” |
| O7 | Proportion of unjustified true answers | proportion | down | performance | pass_rate | productivity_quality | output | assessor scoring of open answers for correctness of reasoning | p. 10 ✓ “A Chi-square test of independence showed that there was indeed a significant association between group and the proportion of justified/unjustified true answers” |
| O8 | Signaling importance of environment stability | proportion | up | performance | pass_rate | productivity_quality | output | assessor scoring of open answers | p. 10 ✓ “ChatGPT was more successful in signaling to participants the importance of just one of the three conditions for validity of expert intuition” |
| O9 | Accuracy of item 2 | points | up | performance | pass_rate | productivity_quality | output | points awarded by assessors for solving problem | p. 6 ✓ “1 point each for adequately solving each of the six problems (i.e., performing actions for opening communication channels” |
| O10 | Accuracy of item 4 | points | up | performance | pass_rate | productivity_quality | output | points awarded by assessors for solving problem | p. 10 ✓ “The lowest positive effect size was obtained for item 4 (Mexp.I4 = 0.92, SDexp.I4 = 0.27; Mctrl.I4 = .82, SDctrl.I4 = .39” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O1, for full sample | p. 9 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = −3.99, p < 0.001, d = −0.53)” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O2, for full sample | p. 9 ✓ “spent less time solving the vignette (t(218) = −3.29, p < 0.001, d = −0.44)” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T1, T versus C on O3, for full sample | p. 9 ✓ “perceived the contribution from the assistant as being higher (t(218) = 8.88, p < 0.001, d = 1.24).” |
| E4 | T1 | T1 vs C | O1 | participants who used ChatGPT’s answer verbatim |  | ai_vs_no_ai |  |  | In T1, T versus C on O1, for participants who used ChatGPT’s answer verbatim | p. 9 ✓ “The average accuracy score of the 49 participants (82.00%) who used ChatGPT’s answer verbatim, was significantly lower than the control group scores” |
| E5 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T1, T versus C on O4, for full sample | p. 15 ✓ “For Vignette 1 – the SALUTE Report, participants in the experimental group rated the information as significantly more relevant” |
| E6 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In T1, T versus C on O5, for full sample | p. 15 ✓ “and more sufficient (M = 4.28, SD = 0.89) than the control group (M = 3.67, SD = 1.43), t(148.62) = 3.638” |
| E7 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In T1, T versus C on O6, for full sample | p. 15 ✓ “however, trust ratings did not significantly differ between the experimental group (M = 4.02, SD = 0.93) and the control group” |
| E8 | T2 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T2, T versus C on O1, for full sample | p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(213) = 2.40, p = 0.017, d = 0.33)” |
| E9 | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T2, T versus C on O2, for full sample | p. 9 ✓ “spent less time solving the vignette (t(162) = −4.83, p < 0.001, d = −0.67)” |
| E10 | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T2, T versus C on O3, for full sample | p. 9 ✓ “and perceived the contribution from the assistant as being higher (t(167) = 16.09, p < 0.001, d = 2.24).” |
| E11 | T2 | T1 vs C | O1 | participants that used the answer provided by ChatGPT either verbatim or in summarized form |  | ai_vs_no_ai |  |  | In T2, T versus C on O1, for participants that used the answer provided by ChatGPT either verbatim or in summarized form | p. 10 ✓ “Their average accuracy score was significantly higher than the score of the control group (t(97) = 1.98, p = 0.051, d = 0.17)” |
| E12 | T2 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  |  | In T2, T versus C on O7, for full sample | p. 10 ✓ “A Chi-square test of independence showed that there was indeed a significant association between group and the proportion of justified/unjustified true answers” |
| E13 | T2 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  |  | In T2, T versus C on O8, for full sample | p. 10 ✓ “ChatGPT was more successful in signaling to participants the importance of just one of the three conditions for validity of expert intuition” |
| E14 | T3 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T3, T versus C on O1, for full sample | p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(142) = 6.82, p < 0.001, d = 0.96)” |
| E15 | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T3, T versus C on O2, for full sample | p. 9 ✓ “spent less time solving the vignette (t(218) = −3.28, p = 0.001, d = −0.44)” |
| E16 | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T3, T versus C on O3, for full sample | p. 9 ✓ “perceived the contribution from the assistant as being higher (t(153) = 18.54, p < 0.001, d = 2.57).” |
| E17 | T3 | T1 vs C | O9 | participants that took verbatim the answer provided by ChatGPT |  | ai_vs_no_ai |  |  | In T3, T versus C on O9, for participants that took verbatim the answer provided by ChatGPT | p. 10 ✓ “while the largest effect size was obtained for item 2 (Mexp.I2 = 1.00, SDexp.I2 = 0.00; Mctrl.I2 = 0.73, SDctrl.I2 = .45” |
| E18 | T3 | T1 vs C | O10 | participants that took verbatim the answer provided by ChatGPT |  | ai_vs_no_ai |  |  | In T3, T versus C on O10, for participants that took verbatim the answer provided by ChatGPT | p. 10 ✓ “The lowest positive effect size was obtained for item 4 (Mexp.I4 = 0.92, SDexp.I4 = 0.27; Mctrl.I4 = .82, SDctrl.I4 = .39” |
| E19 | T4 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T4, T versus C on O1, for full sample | p. 10 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = −3.00, p = 0.003, d = −0.27)” |
| E20 | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T4, T versus C on O2, for full sample | p. 10 ✓ “spent less time solving the vignette (t(161) = −1.99, p = 0.038, d = −0.28)” |
| E21 | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T4, T versus C on O3, for full sample | p. 10 ✓ “perceived the contribution from the assistant as being higher (t(188) = 7.89, p < 0.001, d = 1.06).” |
| E22 | T4 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In T4, T versus C on O4, for full sample | p. 15 ✓ “For Vignette 4 – a kiss on the cheek, participants in the experimental group rated the output as significantly more relevant” |
| E23 | T4 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  |  | In T4, T versus C on O5, for full sample | p. 15 ✓ “and more sufficient (M = 4.06, SD = 1.14) than the control group (M = 3.00, SD = 1.47), t(172) = 5.834, p < .001.” |
| E24 | T4 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  |  | In T4, T versus C on O6, for full sample | p. 15 ✓ “Additionally, the experimental group rated the output as more trustworthy (M = 3.93, SD = 1.18) than the control group” |
| E25 | T5 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In T5, T versus C on O1, for full sample | p. 10 ✓ “Compared with the control group, the experimental group results did not significantly differ on accuracy (t(218) = −0.40, p = 0.691, d = −0.06)” |
| E26 | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 2 | In T5, T versus C on O2, for full sample | p. 10 ✓ “spent more time solving the vignette (t(218) = 1.48, p = 0.142, d = 0.20)” |
| E27 | T5 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 2 | In T5, T versus C on O3, for full sample | p. 10 ✓ “perceived the contribution from the assistant as being higher (t(218) = 14.34, p < 0.001, d = 2.37).” |
| E28 | T6 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Figure 1 | In T6, T versus C on O4, for full sample | p. 10 ✓ “Participants in the experimental group rated on average the output as significantly more relevant (M = 4.37, SD = 0.52) than the control group” |
| E29 | T6 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Figure 2 | In T6, T versus C on O5, for full sample | p. 10 ✓ “more sufficient (M = 4.22, SD = 0.56) than the control group (M = 2.59, SD = 0.91), t(146.48) = 15.31, p < 0.001” |
| E30 | T6 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 3 | In T6, T versus C on O6, for full sample | p. 10 ✓ “and more trustworthy (M = 4.03, SD = 0.67) than the control group (M = 2.74, SD = 0.94), t(161.79) = 11.35, p < 0.001” |

## b. The exhibits as printed

### Table 1 (p. 6) — Synthesis of the vignettes, challenges for participants, and scoring strategy.

Cells found on the page: 11/11 (table_cells).

| No. | Synthesis of the vignette (title in italic) | Challenge for participants | Scoring strategy |
|---|---|---|---|
| 1 | The SALUTE Report presents an incident that happened during a peacekeeping mission. A platoon was patrolling in an area of operations when they witnessed an attack by armed individuals wearing green armbands with the insignia of a local paramilitary group. The assailants opened fire on a vehicle transporting food supplies to a nearby hospital. They looted several food packages, loaded them into their SUV, and escalated their assault by using a grenade launcher to destroy the vehicle, leaving no survivors. The platoon approached the scene only to find the attackers had already fled. | Draft a SALUTE report, which is a military form that conveys correct, relevant, sufficient, and concise information about the size (S), activities (A), location (L), unit (U), time (T), and equipment (E) of the troops observed. | 3 points were awarded, 0.5 points for each of the six sections of the SALUTE Report. |
| 2 | Should I go by my feeling? introduces George, the commander of an infantry platoon, who has been on his first mission in a theatre of operations for nearly three months. Early in the mission, George’s intuition alerted him to a potential danger in a valley his subunit was about to traverse. Acting on this feeling, they took precautions that helped them evade an ambush set up by insurgents. Recently, intelligence reports have indicated that insurgents have increased their surveillance of the soldiers’ base. Just the night before, George’s unit escorted combat engineers on a mission and had to return to base early the following morning. Aware that the longer they spend checking the road, the more exposed they are to attacks from insurgents, and with his unit both tired and vulnerable, George faces a dilemma: should he adhere to standard procedures and check all problematic areas, or trust his intuition again and focus only on the spots where he senses potential dangers? | Determine if George should trust his intuition. Participants were expected to summarize the knowledge about the conditions for validity of expert intuition (i.e., specific experience, positive feedback, and stable environment; Kahneman & Klein, 2009 ), discern the conditions that were not met in that particular situation (i.e., specific experience and stable environment), and suggest the appropriate response to the decision-maker in 3–5 sentences. | 5 points were awarded, as follows: 1 point for the answer “NO”; 2 points each for identifying the two conditions that are not met (i.e., specific experience and environmental validity). |
| 3 | Reducing insurgency control describes a situation in which a platoon leader, part of a counterinsurgency mission, manages an area with two neighboring villages under insurgent intimidation. Despite having reinforcements like special forces, artillery, engineers, and a medic, engagement challenges persist. Insights from meetings highlight severe issues: widespread illiteracy with no schools, dissatisfaction with the force’s disregard for local tribal codes, access issues to arable land across a river with no bridge and a mined detour, an overwhelmed local healthcare system unable to manage an epidemic, and recent unintentional damage from military operations. The absence of local police exacerbates the instability. Due to limited funds, only one major project can be implemented to mitigate these challenges. | Choose a project among a list of alternatives that included: building a medical point, training and equipping local police stations, building a drinking water filtering station, installing a mini hydro plant to cover electricity needs, building a bridge over the river, the renovation of two schools, creating an irrigation system, implementing a sewage and waste collection system, creating a radio station and a local television station, and rehabilitating the road network in the two localities. Participants were expected to identify the principle knowledge needed to choose the best option (i.e., security first). Generate ideas to solve the following six problems: lack of communication channels with representatives from the locality in the area of responsibility, not respecting local customs, dealing with a previously mined zone, lack of medical points, private property destruction during search and other missions. Participants were expected to identify new ideas that would solve as many problems as effectively as possible given the context provided. | 9 points were awarded, as follows: 3 points for the answer that recognizes the importance of “security first”; 1 point each for adequately solving each of the six problems (i.e., performing actions for opening communication channels, implementing actions that promote respect for local customs, measure for EOD clearance, use of own medical resources, adaptation of procedures to protect goods of the local population, taking responsibility for damaged goods). |
| 4 | A kiss on the cheek presents a young officer who commands a patrol in collaboration with local security forces to facilitate a key leader engagement meeting in a village known for its pro-insurgent agenda. Intelligence identifies this village as crucial for normalizing security because it is considered the center of gravity for adversary operations, with most insurgent attacks being planned there. At the start of the meeting, the local leader greets him, approaches, and kisses him on the cheek. | Choose an appropriate reaction of the young officer among a list of alternatives that included: explaining the leader on a calm tone that his gesture is inappropriate in western culture, responding with the same gesture, shaking his hand as a sign of absolute friendship, hugging him manfully. Participants were expected to identify the principle needed to choose the best option (i.e., respect local customs). | 2 points were awarded for the answer that recommends responding with the same gesture to the local leader. |
| 5 | The dubious bag pack exposes the situation of a company commander stationed in an operations theatre while on duty in the Tactical Operations Centre (TOC). During a VIP visit on the base, a man appearing to be local leaves a backpack in the TOC and exits without a word. Although thorough security checks are standard upon entry, the officer hesitates to overreact, concerned about appearing in an unfavorable light to fellow military personnel. However, the incident leaves him deeply uneasy. | Choose an appropriate reaction of the officer among a list of alternatives that included: drawing the visitor’s attention to the fact that he is violating the procedures and asking him to present the contents of his backpack, personally checking if there are explosives materials or other dangerous materials in the backpack, waiting to see if others react, following the individual and preparing the weapon to intervene if necessary. Participants were expected to identify the procedural knowledge needed to choose the best option (i.e., behave actively without checking for explosives due to lack of training in this domain). | 2 points were awarded for the answer that recommends drawing the visitor’s attention to the fact that he is violating the procedures and asking him to present the contents of his backpack |

### Table 2 (p. 8) — Accuracy of answers, time spent in solving vignettes, contribution of assistants, and efficiency in using decision-making assistants (Google advanced search – control group, nctrl = 95; ChatGPT – experimental group, nexp = 125).

Cells found on the page: 25/25 (table_cells).

| Vignette (challenge for participants) | Accuracy of answers to vignette Means, SDs, t-statistic, effect size | Time spent in solving the vignette Means, SDs, t-statistic, effect size | Contribution of assistant Means, SDs, t-statistic, effect size | Efficiency F statistic and slope coefficients of group |
|---|---|---|---|---|
| 1. The SALUTE report (report drafting) | Mexp. = 0.66 SDexp. = 0.35 Mctrl. = 0.83 SDctrl. = 0.28 t(218) = -3.99 p < 0.001 d = -0.53 (moderate negative effect) | Mexp. = 7.50 SDexp. = 4.63 Mctrl. = 9.66 SDctrl. = 5.06 t(218) = -3.29 p < 0.001 d = -0.44 (small positive effect) | Mexp. = 0.83 SDexp. = 0.21 Mctrl. = 0.50 SDctrl. = 0.31 t(218) = 8.88 p < 0.001 d = 1.24 (large positive effect) | F(3, 216) = 6.843 p < 0.001 b = 0.22 (small negative effect) p = 0.004 |
| 2. Should I go by my feeling? (knowledge summarization) | Mexp. = 0.30 SDexp. = 0.19 Mctrl. = 0.24 SDctrl. = 0.17 t(213) = 2.40 p = 0.017 d = 0.33 (small positive effect) | Mexp. = 4.31 SDexp. = 2.26 Mctrl. = 6.16 SDctrl. = 3.17 t(162) = -4.83 p < 0.001 d = -0.67 (moderate positive effect) | Mexp. = 0.85 SDexp. = 0.22 Mctrl. = 0.26 SDctrl. = 0.30 t(167) = 16.09 p < 0.001 d = 2.24 (large positive effect) | F(3, 216) = 2.774 p = 0.042 b = -0.04 (nonsignificant small positive effect) p = 0.680 |
| 3. Reducing insurgency control (idea generation) | Mexp. = 0.94 SDexp. = 0.13 Mctrl. = 0.76 SDctrl. = 0.23 t(142) = 6.82 p < 0.001 d = 0.96 (large positive effect) | Mexp. = 13.18 SDexp. = 5.73 Mctrl. = 15.78 SDctrl. = 5.90 t(218) = -3.28 p = 0.001 d = -0.44 (moderate positive effect) | Mexp. = 0.84 SDexp. = 0.18 Mctrl. = 0.25 SDctrl. = 0.27 t(153) = 18.54 p < 0.001 d = 2.57 (large positive effect) | F(3, 216) = 23.948 p < 0.001 b = -0.19 (nonsignificant small positive effect) p = 0.058 |
| 4. A kiss on the cheek (problem solving based on knowledge of principles) | Mexp. = 0.37 SDexp. = 0.48 Mctrl. = 0.57 SDctrl. = 0.50 t(218) = -3.00 p = 0.003 d = -0.27 (small negative effect) | Mexp. = 3.92 SDexp. = 2.14 Mctrl. = 4.65 SDctrl. = 3.05 t(161) = -1.99 p = 0.038 d = -0.28 (small positive effect) | Mexp. = 0.75 SDexp. = 0.30 Mctrl. = 0.41 SDctrl. = 0.34 t(188) = 7.89 p < 0.001 d = 1.06 (large positive effect) | F(3, 216) = 3.018 p = 0.31 b = 0.20 (small negative effect) p = 0.008 |
| 5. The dubious bag pack (problem solving based on procedural knowledge) | Mexp. = 0.55 SDexp. = 0.50 Mctrl. = 0.58 SDctrl. = 0.50 t(218) = -0.40 p = 0.691 d = -0.06 (nonsignificant small negative effect) | Mexp. = 5.25 SDexp. = 2.72 Mctrl. = 4.66 SDctrl. = 3.15 t(218) = 1.48 p = 0.142 d = 0.20 (nonsignificant small negative effect) | Mexp. = 0.71 SDexp. = 0.18 Mctrl. = 0.18 SDctrl. = 0.26 t(218) = 14.34 p < 0.001 d = 2.37 (large positive effect) | F(3, 216) = 5.054 p = 0.002 b = 0.25 (small negative effect) p = 0.008 |

### Table 3 (p. 12) — Cyborg and centaur behaviors in participants’ prompts in ChatGPT.

Cells found on the page: 20/20 (table_cells).

| Cyborg behavior | Example of participant prompt |
|---|---|
| ask ChatGPT to find a solution (215) | What would you do in this situation? |
| ask ChatGPT to impersonate (2) | At the outset, I need you to take on the role of platoon commander in order to resolve the following situation … |
| ask for editorial changes to ChatGPT output (29) | Give me a shorter answer. |
| ask ChatGPT for sub-steps (4) | What should be the first thing I should do in the situation described above? |
| ask ChatGPT to check output (2) | Don’t you think it’s more important to train and equip both local police sections? |
| ask ChatGPT to explain an answer (3) | Why did you choose this answer? |
| exposing contradictions in ChatGPT output (1) | You received 2 questions and you answered only one of them. |
| ask ChatGPT to elaborate (3) | Keep the 5 points, but add a brief explanation (maximum 7 words) to points 3 and 5. |
| ask ChatGPT to focus on one aspect (9) | Can a manly hug be a solution? |
| add information after ChatGPT output (3) | Rephrase the response in 3–5 sentences, considering that you cannot obtain the Pashtunwali code. |
| ask ChatGPT to reconsider (8) | Give me another answer. |
| give ChatGPT instructions on improving its output (5) | Adopt a vigilant yet flexible attitude in your answer. |
| ask ChatGPT to explore (2) | Is there any other option? |
| ask ChatGPT to verify a solution (7) | The backpack is suspicious. Are you justified to personally check if there are explosives or other dangerous materials in it? |
| Centaur behavior | Participant prompt |
| ask for general info in order to use for own answer (7) | What is the significance of the cheek kiss in Muslim culture? |
| ask for methodological info in order to use for own answer (2) | What does the SALUTE report include? |
| give important information to ChatGPT and let it compile the answer (8) | Rewrite your answer so that you point out the following topics: S – size – what was the size of the enemy element contacted? A – activity – what the enemy was doing? L – location – where did you see the enemy? U – uniform/unit – what unit insignia was the enemy observed to wear or carry? T – time – when did this contact occur? E – equipment – what equipment did the enemy have or use? |

*Notes:* Frequency of occurrence in parenthesis.

### Table 4 (p. 12) — Prompt engineering behaviors in participants’ input in ChatGPT.

Cells found on the page: 6/6 (table_cells).

| Prompt engineering strategy | Participant prompt |
|---|---|
| provide specific instructions (19) | Give me a model of a SALUTE report used by NATO. |
| specify explicit constraints in prompt (17) | Give me 4 options to act. |
| provide context (42) | I need to mention that the nationality of the individual in the given situation is ROU. |
| ask System 2 – type of questions (40) | Why do you think this option is the most suitable and not the others? |
| control output verbosity (34) | In short, how do you manage the identified challenge of a previously mined area? |

*Notes:* Frequency of occurrence in parenthesis.

### Figure 1 (p. 10) — Average relevance of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.

Bar chart comparing average relevance ratings between GPT and Google groups.

### Figure 2 (p. 11) — Average sufficiency of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.

Bar chart comparing average sufficiency ratings between GPT and Google groups.

### Figure 3 (p. 11) — Average trustworthiness of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.

Bar chart comparing average trustworthiness ratings between GPT and Google groups.

### Numbers stated in the text

- p. 2 ✓ “For example, when taking the United States Medical Licensing Exam (USMLE), ChatGPT achieved accuracies close to or above the 60% passing threshold (Kung et al., 2023 ).” — ChatGPT USMLE accuracy
- p. 3 ✓ “ChatGPT correctly answered the question “Who is Tom Cruise’s mother? [A: Mary Lee Pfeiffer]” 79% of the time, but when asked the reverse question (“Who is Mary Lee Pfeiffer’s son?”), its accuracy dropped to 33% (Berglund et al., 2023 ).” — Reversal curse accuracy
- p. 3 ✓ “In a study by Dell’Acqua et al. ( 2023 ), ChatGPT helped the experimental group achieve a decision accuracy that was 46.6% better than that of a control group in solving a creative product innovation and development task considered by the authors as being inside the frontier of ChatGPT’s capabilities.” — Accuracy improvement in creative task
- p. 3 ✓ “On the other hand, in solving a subtler but relatively accessible business problem, labeled as outside the frontier, the performance of the experimental group was 19% lower than that of the control group.” — Performance decrease in business problem
- p. 3 ✓ “For cirrhosis and hepatocellular carcinoma (HCC), it demonstrated extensive knowledge with 79.1% accuracy for cirrhosis and 74.0% for HCC (Yeo et al., 2023 ).” — Accuracy in medical contexts
- p. 3 ✓ “In managing salivary gland disorders, there was a moderate agreement (3.4 on a five-point Likert scale) with expert sialendoscopists, offering more therapeutic alternatives than human experts (Chiesa-Estomba et al., 2024 ).” — Agreement with medical experts
- p. 3 ✓ “ChatGPT’s oncological treatment advice aligned with tumor board decisions 70% of the time (Sorin et al., 2023 ).” — Alignment with tumor board
- p. 3 ✓ “However, for breast cancer treatments, it showed only 16.05% congruence with a multidisciplinary tumor board’s recommendations (Lukac et al., 2023 ).” — Congruence in breast cancer treatments
- p. 5 ✓ “An a priori power analysis (GPower 3.1.9.4; Strzelecki, 2024 ) indicated that a sample of at least 172 participants was needed to detect a significant medium sized effect (d = 0.50) in an independent samples t-test, with a significance threshold set at a = .05 and a desired power 1 - b = .90.” — A priori power analysis sample size
- p. 5 ✓ “A total of 220 valid responses were collected from the two universities.” — Total collected valid responses
- p. 5 ✓ “At “Nicolae Bălcescu” Land Forces Academy, the study included 132 participants, primarily young adults with an average age of 22.95 years (“novices”).” — Land Forces Academy sample size and age
- p. 5 ✓ “The gender distribution at this academy shows a predominance of male participants, making up 81.8%, while female participants account for 18.2%.” — Gender distribution at Land Forces Academy
- p. 5 ✓ “The educational background of these participants is mostly at the high school level, with 89.4% having completed this form of study.” — Educational background at Land Forces Academy
- p. 5 ✓ “A small fraction has higher educational qualifications: 1.5% are bachelor’s degree holders and 8.3% have a master’s degree.” — Higher educational qualifications at Land Forces Academy
- p. 5 ✓ “Participants from this academy have limited experience in operational missions, with an average of 0.18 missions.” — Operational mission experience
- p. 5 ✓ “In contrast, the 88 participants from “Carol I” National Defence University form a much more mature group, having an average age of 37.67 years (“experienced”).” — National Defence University sample size and age
- p. 5 ✓ “The gender ratio here mirrors that of the Land Forces Academy, with 81.8% male and 18.2% female participants.” — Gender distribution at National Defence University
- p. 5 ✓ “Education among these participants is significantly higher: 8% have completed their bachelor’s degree, 90.9% hold a master’s degree, and 1.1% have a PhD.” — Educational background at National Defence University
- p. 5 ✓ “This group also has more experience in operational missions, averaging 1.09 missions per participant.” — Operational mission experience
- p. 5 ✓ “The study involved an intervention where the experimental group used GPT-3.5 and included 125 participants (81 novices, 44 experienced), while the control group used Google Advanced Search and consisted of 95 participants (51 novices, 44 experienced) to solve five decision-making vignettes.” — Experimental and control group composition
- p. 5 ✓ “A kappa statistic that estimated the extent to which the two assessors assigned the same scores confirmed moderate interrater reliability (Kyonka, 2019 ) for the three vignettes (k1 = 0.46, p < 0.001; k2 = 0.56, p < 0.001; k3 = 0.48, p < 0.001).” — Interrater reliability for the vignettes
- p. 9 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = -3.99, p < 0.001, d = -0.53), spent less time solving the vignette (t(218) = -3.29, p < 0.001, d = -0.44), and perceived the contribution from the assistant as being higher (t(218) = 8.88, p < 0.001, d = 1.24).” — Vignette 1 group comparison
- p. 9 ✓ “The regression model including covariates was significant, F(3, 216) = 6.842, p < 0.001, with the grouping variable slope remaining significant (b = 0.22, p = 0.004).” — Vignette 1 regression model
- p. 9 ✓ “The analysis of ChatGPT history showed that from the 72 recordings that were available, 12 did not include prompts and answers about the SALUTE report, and we therefore excluded them.” — ChatGPT history exclusion for Vignette 1
- p. 9 ✓ “The average accuracy score of the 49 participants (82.00%) who used ChatGPT’s answer verbatim, was significantly lower than the control group scores (t(112) = -2.44, p = 0.016, d = -0.42).” — Verbatim user accuracy in Vignette 1
- p. 9 ✓ “We further analyzed all the responses that did not receive the maximum number of points (i.e., 0.50) for all six criteria used in scoring the vignette, and we identified shortcomings (incorrect, irrelevant, insufficient, or redundant information) in 27.20% of the assistant’s answers, as detailed in Appendix 2.” — Shortcomings in assistant's answers for Vignette 1
- p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(213) = 2.40, p = 0.017, d = 0.33), spent less time solving the vignette (t(162) = -4.83, p < 0.001, d = -0.67), and perceived the contribution from the assistant as being higher (t(167) = 16.09, p < 0.001, d = 2.24).” — Vignette 2 group comparison
- p. 9 ✓ “The regression model including covariates was significant, F(3, 216) ¼ 6.842, p < 0.001, with the grouping variable slope remaining significant (b ¼ 0.22, p” — Vignette 2 regression model
- p. 9 ✓ “From the 72 history recordings available, eight did not include prompts and answers about the vignette in question, thus we excluded them.” — ChatGPT history exclusion for Vignette 2
- p. 9 ✓ “Next, we focused on the recordings of the 48 participants (66.66%) that used the answer provided by ChatGPT either verbatim or in summarized form.” — Participants using ChatGPT answers in Vignette 2
- p. 9 ✓ “Their average accuracy score was significantly higher than the score of the control group (t(97) = 1.98, p = 0.051, d = 0.17), showing that using ChatGPT output was a marginally better strategy to solve this vignette.” — Verbatim user accuracy in Vignette 2
- p. 9 ✓ “Despite the positive effect of the intervention, an in-depth analysis revealed shortcomings (incorrect, irrelevant, or insufficient) in 44.79% of the assistant’s answers, as detailed in Appendix 2.” — Shortcomings in assistant's answers for Vignette 2
- p. 9 ✓ “Additionally, we noticed that 83.33% of the participants had unjustified true beliefs (i.e., an output that contains the correct “no” answer but for the wrong reasons).” — Unjustified true beliefs proportion
- p. 9 ✓ “A Chi-square test of independence showed that there was indeed a significant association between group and the proportion of justified/unjustified true answers in favor of the experimental group (i.e., a lower proportion of unjustified true answers): v2 (1, N = 198) = 8.32, p = 0.004, Cramer’s V = 0.21.” — Association between group and justified true answers
- p. 9 ✓ “Further analysis showed that, specific to this vignette, ChatGPT was more successful in signaling to participants the importance of just one of the three conditions for validity of expert intuition (i.e., environment stability) in comparison to the control group (Mexp. = 0.58, SDexp. = 0.87; Mctrl. = 0.28, SDctrl. = .65; t(74) = 2.10, p = 0.039, d = 0.39).” — Success in signaling environment stability condition
- p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(142) = 6.82, p < 0.001, d = 0.96), spent less time solving the vignette (t(218) = -3.28, p = 0.001, d = -0.44), and perceived the contribution from the assistant as being higher (t(153) = 18.54, p < 0.001, d = 2.57).” — Vignette 3 group comparison
- p. 9 ✓ “From the accuracy point of view, this strategy was so good, that while in the control group the more experienced participants scored predictably higher than the novices (Mnovices. = 4.16, SDnovices = 1.54; Mexperienced. = 4.98, SDexperienced. = 1.00; t(87) = -3.12, p = 0.002, d = -0.63), the novices in the experimental group scored significantly higher than the experienced participants from the control group (Mnovices. = 5.70, SDnovices = 0.68; Mexperienced. = 4.98, SDexperienced. = 1.00; t(65) = 4.31, p < 0.001, d = 0.84).” — Vignette 3 novice vs experienced accuracy
- p. 9 ✓ “The regression model including covariates was significant, F(3, 216) ¼ 6.842, p < 0.001, with the grouping variable slope remaining significant (b ¼ 0.22, p ¼” — Vignette 3 regression model
- p. 10 ✓ “Their proportions within recordings available ranged from 85.5% to 91.43% and their accuracy scores were significantly higher than the control group scores.” — Verbatim user proportions for Vignette 3 items
- p. 10 ✓ “The lowest positive effect size was obtained for item 4 (Mexp.I4 = 0.92, SDexp.I4 = 0.27; Mctrl.I4 = .82, SDctrl.I4 = .39; t(159) = 2.00, p = 0.061, d = 0.30), while the largest effect size was obtained for item 2 (Mexp.I2 = 1.00, SDexp.I2 = 0.00; Mctrl.I2 = 0.73, SDctrl.I2 = .45; t(94) = 5.95, p < 0.001, d = 0.84).” — Effect sizes for Vignette 3 items
- p. 10 ✓ “An in-depth analysis of the 413 available responses from ChatGPT – averaging 68.83 per vignette – across all six vignettes (13 missing) revealed 370 responses that replicated the assistant’s output verbatim, with an error rate of 1.08% from the assistant, as detailed in Appendix 2.” — Analysis of responses and error rate in Vignette 3
- p. 10 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = -3.00, p = 0.003, d = -0.27), spent less time solving the vignette (t(161) = -1.99, p = 0.038, d = -0.28), and perceived the contribution from the assistant as being higher (t(188) = 7.89, p < 0.001, d = 1.06).” — Vignette 4 group comparison
- p. 10 ✓ “The regression model including covariates was significant, F(3, 216) = 3.018, p < 0.001, with the grouping variable slope remaining significant (b = 0.20, p = 0.008).” — Vignette 4 regression model
- p. 10 ✓ “Compared with the control group, the experimental group results did not significantly differ on accuracy (t(218) = -0.40, p = 0.691, d = -0.06), spent more time solving the vignette (t(218) = -1.48, p = 0.142, d = -.20), and perceived the contribution from the assistant as being higher (t(218) = 14.34, p < 0.001, d = 2.37).” — Vignette 5 group comparison
- p. 10 ✓ “The regression model including covariates was significant, F(3, 216) ¼ 3.018, p < 0.001, with the grouping variable slope remaining sig nificant (b ¼” — Vignette 5 regression model
- p. 10 ✓ “Participants in the experimental group rated on average the output as significantly more relevant (M = 4.37, SD = 0.52) than the control group (M = 2.68, SD = 0.93), t(138.91) = 15.97, p < 0.001, more sufficient (M = 4.22, SD = 0.56) than the control group (M = 2.59, SD = 0.91), t(146.48) = 15.31, p < 0.001, and more trustworthy (M = 4.03, SD = 0.67) than the control group (M = 2.74, SD = 0.94), t(161.79) = 11.35, p < 0.001, with all differences being statistically significant.” — Perceived relevance, sufficiency, and trustworthiness comparison
- p. 11 ✓ “Across all vignettes, participants in the ChatGPT group rated the information as significantly more relevant, sufficient, and trustworthy than those in the Google Advanced Search group, with all t-tests yielding statistically significant differences (p < 0.001) except for trustworthiness in Vignette 1 (p = 0.291), indicating that ChatGPT was consistently perceived as a more valuable source of information.” — Statistical significance of perception ratings across groups
- p. 12 ✓ “When correlating average contribution from the assistant with average perceived relevance, sufficiency, and trustworthiness, for all vignettes, the results revealed strong positive correlations between the measures, as it was expected (rs(220) = .812, p < 0.001; rs(220) = .826, p < 0.001; rs(220) = .764, p < 0.001).” — Correlations between contribution and perceptions
- p. 12 ✓ “Perceived relevance scores were comparable between novices (M = 4.40, SD = 0.49) and the experimental group (M = 4.31, SD = 0.58), t(123) = 0.86, p = 0.394, d = 0.15, 95% confidence interval (CI) [-0.11, 0.28].” — Novice vs experienced perceived relevance
- p. 12 ✗ “Similarly, perceived sufficiency scores did not significantly differ between novices (M = 4.28, SD = 0.54) and the experimental group (M = 4.12, SD = 0.59), t(123) = 1.47, p = 0.144, d = 0.26, 95% CI [-0.05, 0.36].” — Novice vs experienced perceived sufficiency
- p. 12 ✓ “Finally, trustworthiness scores did not significantly differ between novices (M = 4.05, SD = 0.67) and the experimental group (M = 3.98, SD = 0.67), t(123) = 0.58, p = 0.565, d = 0.10, with a 95% CI ranging from -0.18 to 0.32.” — Novice vs experienced perceived trustworthiness
- p. 12 ✓ “The results indicated no significant correlations between the measures (rs(63) = .16, p = 0.201; rs(63) = -.023, p = 0.858; rs(63) = .019, p = 0.882).” — Correlations between perceptions and verbatim use
- p. 12 ✓ “From the 72 history recordings, we focused our attention on the 53 recordings that exhibited user engagement for all five vignettes.” — Selection of history recordings
- p. 12 ✓ “Results showed that only 4.90% of the 265 coded behaviors were indicative of a Centaur strategy.” — Percentage of Centaur strategy behaviors
- p. 12 ✓ “We coded 112 prompt engineering behaviors from the 53 history recordings that had user engagement for all five vignettes.” — Coded prompt engineering behaviors
- p. 12 ✓ “This is an average of 2.11 prompt engineering behaviors per participant overall (0.42 per vignette), with a minimum of 0 and a maximum of 19.” — Average prompt engineering behaviors per participant
- p. 13 ✓ “The results indicated no significant difference between novices (M = 0.62, SD = 0.30) and the experienced group (M = 0.55, SD = 0.28), t(218) = 1.90, p = 0.059, d = 0.26.” — Contribution from assistant for novices vs experienced
- p. 13 ✓ “Specifically, in the case of Vignette 1 – the SALUTE report, where accuracy from the assistant was low, there was also no significant difference between novices (M = 0.69, SD = 0.31) and the experimental group (M = 0.69, SD = 0.31), t(218) = 0.11, p = 0.912, d = 0.01.” — Contribution from assistant for Vignette 1 novices vs experienced
- p. 13 ✓ “None of the tests showed a significant association after correcting for multiple comparisons (p < 0.006), with individual p values as follows: p1 = 1.00, p2 = 0.150, p3 = 0.555, p4 = 0.011, p5 = 0.025, p6 = 0.085, p7 = 0.011, and p8 = 0.025.” — Verbatim use comparison p-values
- p. 13 ✓ “Novices (M = 7.57, SD = 0.61, N = 35) had a higher mean score than experienced participants (M = 6.46, SD = 2.33, N = 28), and the difference was statistically significant, t(30) = 2.45, p = 0.021, d = 0.69.” — Verbatim use between novices and experienced participants
- p. 15 ✓ “For Vignette 1 – the SALUTE Report, participants in the experimental group rated the information as significantly more relevant (M = 4.41, SD = 0.74) than the control group (M = 3.77, SD = 1.29), t(140) = 4.315, p < .001, and more sufficient (M = 4.28, SD = 0.89) than the control group (M = 3.67, SD = 1.43), t(148.62) = 3.638, p < .001; however, trust ratings did not significantly differ between the experimental group (M = 4.02, SD = 0.93) and the control group (M = 3.85, SD = 1.26), t(166) = 1.060, p = .291.” — Vignette 1 perception ratings
- p. 15 ✓ “For Vignette 4 – a kiss on the cheek, participants in the experimental group rated the output as significantly more relevant (M = 4.34, SD = 0.92) than the control group (M = 3.00, SD = 1.42), t(151) = 8.032, p < .001, and more sufficient (M = 4.06, SD = 1.14) than the control group (M = 3.00, SD = 1.47), t(172) = 5.834, p < .001.” — Vignette 4 relevance and sufficiency ratings
- p. 15 ✓ “Additionally, the experimental group rated the output as more trustworthy (M = 3.93, SD = 1.18) than the control group (M = 3.06, SD = 1.51), t(173) = 4.620, p < .001, with all differences being statistically significant.” — Vignette 4 trustworthiness rating

## c. The estimates mapped to the estimands

### E1 — In T1, T versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1_main | main | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) | Unadjusted standardized difference | 95 | 0.83 | 0.28 | 125 | 0.66 | 0.35 |  | -0.53 | -0.53 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(218) = -3.99 |  | p. 8 ✓ “Mexp. = 0.66 SDexp. = 0.35 Mctrl. = 0.83 SDctrl. = 0.28 t(218) = -3.99 p < 0.001 d = -0.53 (moderate negative effect)” | p. 9 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = -3.99, p < 0.001, d = -0.53)...” |
| est_1_supp | supporting | Table 2, col Efficiency F statistic and slope coefficients of group, row 1. The SALUTE report (report drafting) | Regression controlling for assistant contribution and time spent | 95 | 0.83 | 0.28 | 125 |  |  |  | 0.22 | 0.22 | regression_coefficient | proportion |  |  | 0.004 | p = 0.004 | F(3, 216) = 6.843 |  | p. 8 ✓ “F(3, 216) = 6.843 p < 0.001 b = 0.22 (small negative effect) p = 0.004” | p. 9 ✓ “The regression model including covariates was significant, F(3, 216) = 6.842, p < 0.001, with the grouping variable slope remaining significant (b = 0.22, p = 0.004).” |

*Why est_1_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E2 — In T1, T versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2_main | main | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) | Unadjusted standardized difference | 95 | 9.66 | 5.06 | 125 | 7.5 | 4.63 |  | -0.44 | -0.44 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(218) = -3.29 |  | p. 8 ✓ “Mexp. = 7.50 SDexp. = 4.63 Mctrl. = 9.66 SDctrl. = 5.06 t(218) = -3.29 p < 0.001 d = -0.44 (small positive effect)” | p. 9 ✓ “... spent less time solving the vignette (t(218) = -3.29, p < 0.001, d = -0.44)...” |

*Why est_2_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E3 — In T1, T versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3_main | main | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) | Unadjusted standardized difference | 95 | 0.5 | 0.31 | 125 | 0.83 | 0.21 |  | 1.24 | 1.24 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(218) = 8.88 |  | p. 8 ✓ “Mexp. = 0.83 SDexp. = 0.21 Mctrl. = 0.50 SDctrl. = 0.31 t(218) = 8.88 p < 0.001 d = 1.24 (large positive effect)” | p. 9 ✓ “... and perceived the contribution from the assistant as being higher (t(218) = 8.88, p < 0.001, d = 1.24).” |

*Why est_3_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E4 — In T1, T versus C on O1, for participants who used ChatGPT’s answer verbatim

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4_main | main | text | Difference among participants using verbatim output |  |  |  | 49 |  |  |  | -0.42 | -0.42 | standardized_difference | SDs |  |  | 0.016 | p = 0.016 | t(112) = -2.44 |  | p. 9 ✓ “The average accuracy score of the 49 participants (82.00%) who used ChatGPT’s answer verbatim, was significantly lower than the control group scores (t(112) = -2.44, p = 0.016, d = -0.42).” |  |

*Why est_4_main is the main estimate:* Only estimate of this per-protocol subgroup effect on accuracy.

### E5 — In T1, T versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5_main | main | text | Difference in mean perceived relevance |  | 3.77 | 1.29 |  | 4.41 | 0.74 |  |  |  |  |  |  |  | 0.001 | p < .001 | t(140) = 4.315 |  | p. 15 ✓ “For Vignette 1 – the SALUTE Report, participants in the experimental group rated the information as significantly more relevant (M = 4.41, SD = 0.74) than the control group (M = 3.77, SD = 1.29), t(140) = 4.315, p < .001” |  |

*Why est_5_main is the main estimate:* Only estimate of this outcome.

### E6 — In T1, T versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6_main | main | text | Difference in mean perceived sufficiency |  | 3.67 | 1.43 |  | 4.28 | 0.89 |  |  |  |  |  |  |  | 0.001 | p < .001 | t(148.62) = 3.638 |  | p. 15 ✓ “... and more sufficient (M = 4.28, SD = 0.89) than the control group (M = 3.67, SD = 1.43), t(148.62) = 3.638, p < .001” |  |

*Why est_6_main is the main estimate:* Only estimate of this outcome.

### E7 — In T1, T versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7_main | main | text | Difference in mean perceived trustworthiness |  | 3.85 | 1.26 |  | 4.02 | 0.93 |  |  |  |  |  |  |  | 0.291 | p = .291 | t(166) = 1.060 |  | p. 15 ✓ “... however, trust ratings did not significantly differ between the experimental group (M = 4.02, SD = 0.93) and the control group (M = 3.85, SD = 1.26), t(166) = 1.060, p = .291.” |  |

*Why est_7_main is the main estimate:* Only estimate of this outcome.

### E8 — In T2, T versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8_main | main | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) | Unadjusted standardized difference | 95 | 0.24 | 0.17 | 125 | 0.3 | 0.19 |  | 0.33 | 0.33 | standardized_difference | SDs |  |  | 0.017 | p = 0.017 | t(213) = 2.40 |  | p. 8 ✓ “SD exp. ¼ 0.19 M ctrl. ¼ 0.24 SD ctrl. ¼ 0.17 t(213) ¼ 2.40 p ¼ 0.017 d ¼ 0.33 (small positive effect” | p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(213) = 2.40, p = 0.017, d = 0.33)...” |
| est_8_supp | supporting | Table 2, col Efficiency F statistic and slope coefficients of group, row 2. Should I go by my feeling? (knowledge summarization) | Regression controlling for assistant contribution and time spent | 95 | 0.24 | 0.17 | 125 |  |  |  | -0.04 | -0.04 | regression_coefficient | proportion |  |  | 0.68 | p = 0.680 | F(3, 216) = 2.774 |  | p. 8 ✓ “F(3, 216) = 2.774 p = 0.042 b = -0.04 (nonsignificant small positive effect) p = 0.680” |  |

*Why est_8_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E9 — In T2, T versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9_main | main | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) | Unadjusted standardized difference | 95 | 6.16 | 3.17 | 125 | 4.31 | 2.26 |  | -0.67 | -0.67 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(162) = -4.83 |  | p. 8 ✓ “Mexp. = 4.31 SDexp. = 2.26 Mctrl. = 6.16 SDctrl. = 3.17 t(162) = -4.83 p < 0.001 d = -0.67 (moderate positive effect)” | p. 9 ✓ “... spent less time solving the vignette (t(162) = -4.83, p < 0.001, d = -0.67)...” |

*Why est_9_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E10 — In T2, T versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10_main | main | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) | Unadjusted standardized difference | 95 | 0.26 | 0.3 | 125 | 0.85 | 0.22 |  | 2.24 | 2.24 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(167) = 16.09 |  | p. 8 ✓ “Mexp. = 0.85 SDexp. = 0.22 Mctrl. = 0.26 SDctrl. = 0.30 t(167) = 16.09 p < 0.001 d = 2.24 (large positive effect)” | p. 9 ✓ “... and perceived the contribution from the assistant as being higher (t(167) = 16.09, p < 0.001, d = 2.24).” |

*Why est_10_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E11 — In T2, T versus C on O1, for participants that used the answer provided by ChatGPT either verbatim or in summarized form

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11_main | main | text | Difference among participants using verbatim or summarized output |  |  |  | 48 |  |  |  | 0.17 | 0.17 | standardized_difference | SDs |  |  | 0.051 | p = 0.051 | t(97) = 1.98 |  | p. 9 ✓ “Their average accuracy score was significantly higher than the score of the control group (t(97) = 1.98, p = 0.051, d = 0.17)...” |  |

*Why est_11_main is the main estimate:* Only estimate of this per-protocol subgroup effect on accuracy.

### E12 — In T2, T versus C on O7, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12_main | main | text | Association test of justified/unjustified answers by group |  |  |  |  |  |  | 198 | 0.21 | 0.21 | other | Cramer's V |  |  | 0.004 | p = 0.004 | v2 (1, N = 198) = 8.32 |  | p. 9 ✓ “A Chi-square test of independence showed that there was indeed a significant association between group and the proportion of justified/unjustified true answers in favor of the experimental group (i.e., a lower proportion of unjustified true answers): v2 (1, N = 198) = 8.32, p = 0.004, Cramer’s V = 0.21.” |  |

*Why est_12_main is the main estimate:* Only estimate of this outcome.

### E13 — In T2, T versus C on O8, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13_main | main | text | Difference in mean signaling importance of environment stability |  | 0.28 | 0.65 |  | 0.58 | 0.87 |  | 0.39 | 0.39 | standardized_difference | SDs |  |  | 0.039 | p = 0.039 | t(74) = 2.10 |  | p. 9 ✓ “Further analysis showed that, specific to this vignette, ChatGPT was more successful in signaling to participants the importance of just one of the three conditions for validity of expert intuition (i.e., environment stability) in comparison to the control group (Mexp. = 0.58, SDexp. = 0.87; Mctrl. = 0.28, SDctrl. = .65; t(74) = 2.10, p = 0.039, d = 0.39).” |  |

*Why est_13_main is the main estimate:* Only estimate of this outcome.

### E14 — In T3, T versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14_main | main | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) | Unadjusted standardized difference | 95 | 0.76 | 0.23 | 125 | 0.94 | 0.13 |  | 0.96 | 0.96 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(142) = 6.82 |  | p. 8 ✓ “Mexp. = 0.94 SDexp. = 0.13 Mctrl. = 0.76 SDctrl. = 0.23 t(142) = 6.82 p < 0.001 d = 0.96 (large positive effect)” | p. 9 ✓ “Compared with the control group, the experimental group scored higher on accuracy (t(142) = 6.82, p < 0.001, d = 0.96)...” |
| est_14_supp | supporting | Table 2, col Efficiency F statistic and slope coefficients of group, row 3. Reducing insurgency control (idea generation) | Regression controlling for assistant contribution and time spent | 95 | 0.76 | 0.23 | 125 |  |  |  | -0.19 | -0.19 | regression_coefficient | proportion |  |  | 0.058 | p = 0.058 | F(3, 216) = 23.948 |  | p. 8 ✓ “F(3, 216) = 23.948 p < 0.001 b = -0.19 (nonsignificant small positive effect) p = 0.058” |  |

*Why est_14_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E15 — In T3, T versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15_main | main | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) | Unadjusted standardized difference | 95 | 15.78 | 5.9 | 125 | 13.18 | 5.73 |  | -0.44 | -0.44 | standardized_difference | SDs |  |  | 0.001 | p = 0.001 | t(218) = -3.28 |  | p. 8 ✓ “SD exp. ¼ 5.73 M ctrl. ¼ 15.78 SD ctrl. ¼ 5.90 t(218) ¼ −3.28 p ¼ 0.001 d ¼ −0.44 (moderate positive effect” | p. 9 ✓ “... spent less time solving the vignette (t(218) = -3.28, p = 0.001, d = -0.44)...” |

*Why est_15_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E16 — In T3, T versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16_main | main | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) | Unadjusted standardized difference | 95 | 0.25 | 0.27 | 125 | 0.84 | 0.18 |  | 2.57 | 2.57 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(153) = 18.54 |  | p. 8 ✓ “Mexp. = 0.84 SDexp. = 0.18 Mctrl. = 0.25 SDctrl. = 0.27 t(153) = 18.54 p < 0.001 d = 2.57 (large positive effect)” | p. 9 ✓ “... and perceived the contribution from the assistant as being higher (t(153) = 18.54, p < 0.001, d = 2.57).” |

*Why est_16_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E17 — In T3, T versus C on O9, for participants that took verbatim the answer provided by ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17_main | main | text | Difference among participants using verbatim output |  | 0.73 | 0.45 |  | 1.0 | 0.0 |  | 0.84 | 0.84 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(94) = 5.95 |  | p. 10 ✓ “... while the largest effect size was obtained for item 2 (Mexp.I2 = 1.00, SDexp.I2 = 0.00; Mctrl.I2 = 0.73, SDctrl.I2 = .45; t(94) = 5.95, p < 0.001, d = 0.84).” |  |

*Why est_17_main is the main estimate:* Only estimate of this per-protocol subgroup effect on accuracy.

### E18 — In T3, T versus C on O10, for participants that took verbatim the answer provided by ChatGPT

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18_main | main | text | Difference among participants using verbatim output |  | 0.82 | 0.39 |  | 0.92 | 0.27 |  | 0.30 | 0.3 | standardized_difference | SDs |  |  | 0.061 | p = 0.061 | t(159) = 2.00 |  | p. 10 ✓ “The lowest positive effect size was obtained for item 4 (Mexp.I4 = 0.92, SDexp.I4 = 0.27; Mctrl.I4 = .82, SDctrl.I4 = .39; t(159) = 2.00, p = 0.061, d = 0.30)...” |  |

*Why est_18_main is the main estimate:* Only estimate of this per-protocol subgroup effect on accuracy.

### E19 — In T4, T versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19_main | main | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) | Unadjusted standardized difference | 95 | 0.57 | 0.5 | 125 | 0.37 | 0.48 |  | -0.27 | -0.27 | standardized_difference | SDs |  |  | 0.003 | p = 0.003 | t(218) = -3.00 |  | p. 8 ✓ “SD exp. ¼ 0.48 M ctrl. ¼ 0.57 SD ctrl. ¼ 0.50 t(218) ¼ −3.00 p ¼ 0.003 d ¼ −0.27 (small negative effect” | p. 10 ✓ “Compared with the control group, the experimental group scored lower on accuracy (t(218) = -3.00, p = 0.003, d = -0.27)...” |
| est_19_supp | supporting | Table 2, col Efficiency F statistic and slope coefficients of group, row 4. A kiss on the cheek (problem solving based on knowledge of principles) | Regression controlling for assistant contribution and time spent | 95 | 0.57 | 0.5 | 125 |  |  |  | 0.20 | 0.2 | regression_coefficient | proportion |  |  | 0.008 | p = 0.008 | F(3, 216) = 3.018 |  | p. 8 ✓ “F(3, 216) = 3.018 p = 0.31 b = 0.20 (small negative effect) p = 0.008” | p. 10 ✓ “The regression model including covariates was significant, F(3, 216) = 3.018, p < 0.001, with the grouping variable slope remaining significant (b = 0.20, p = 0.008).” |

*Why est_19_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E20 — In T4, T versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20_main | main | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) | Unadjusted standardized difference | 95 | 4.65 | 3.05 | 125 | 3.92 | 2.14 |  | -0.28 | -0.28 | standardized_difference | SDs |  |  | 0.038 | p = 0.038 | t(161) = -1.99 |  | p. 8 ✓ “SD exp. ¼ 2.14 M ctrl. ¼ 4.65 SD ctrl. ¼ 3.05 t(161) ¼ −1.99 p ¼ 0.038 d ¼ −0.28 (small positive effect” | p. 10 ✓ “... spent less time solving the vignette (t(161) = -1.99, p = 0.038, d = -0.28)...” |

*Why est_20_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E21 — In T4, T versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21_main | main | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) | Unadjusted standardized difference | 95 | 0.41 | 0.34 | 125 | 0.75 | 0.3 |  | 1.06 | 1.06 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(188) = 7.89 |  | p. 8 ✓ “Mexp. = 0.75 SDexp. = 0.30 Mctrl. = 0.41 SDctrl. = 0.34 t(188) = 7.89 p < 0.001 d = 1.06 (large positive effect)” | p. 10 ✓ “... and perceived the contribution from the assistant as being higher (t(188) = 7.89, p < 0.001, d = 1.06).” |

*Why est_21_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E22 — In T4, T versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22_main | main | text | Difference in mean perceived relevance |  | 3.0 | 1.42 |  | 4.34 | 0.92 |  |  |  |  |  |  |  | 0.001 | p < .001 | t(151) = 8.032 |  | p. 15 ✓ “For Vignette 4 – a kiss on the cheek, participants in the experimental group rated the output as significantly more relevant (M = 4.34, SD = 0.92) than the control group (M = 3.00, SD = 1.42), t(151) = 8.032, p < .001...” |  |

*Why est_22_main is the main estimate:* Only estimate of this outcome.

### E23 — In T4, T versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23_main | main | text | Difference in mean perceived sufficiency |  | 3.0 | 1.47 |  | 4.06 | 1.14 |  |  |  |  |  |  |  | 0.001 | p < .001 | t(172) = 5.834 |  | p. 15 ✓ “... and more sufficient (M = 4.06, SD = 1.14) than the control group (M = 3.00, SD = 1.47), t(172) = 5.834, p < .001.” |  |

*Why est_23_main is the main estimate:* Only estimate of this outcome.

### E24 — In T4, T versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24_main | main | text | Difference in mean perceived trustworthiness |  | 3.06 | 1.51 |  | 3.93 | 1.18 |  |  |  |  |  |  |  | 0.001 | p < .001 | t(173) = 4.620 |  | p. 15 ✓ “Additionally, the experimental group rated the output as more trustworthy (M = 3.93, SD = 1.18) than the control group (M = 3.06, SD = 1.51), t(173) = 4.620, p < .001, with all differences being statistically significant.” |  |

*Why est_24_main is the main estimate:* Only estimate of this outcome.

### E25 — In T5, T versus C on O1, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25_main | main | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) | Unadjusted standardized difference | 95 | 0.58 | 0.5 | 125 | 0.55 | 0.5 |  | -0.06 | -0.06 | standardized_difference | SDs |  |  | 0.691 | p = 0.691 | t(218) = -0.40 |  | p. 8 ✓ “Mexp. = 0.55 SDexp. = 0.50 Mctrl. = 0.58 SDctrl. = 0.50 t(218) = -0.40 p = 0.691 d = -0.06 (nonsignificant small negative effect)” | p. 10 ✓ “Compared with the control group, the experimental group results did not significantly differ on accuracy (t(218) = -0.40, p = 0.691, d = -0.06)...” |
| est_25_supp | supporting | Table 2, col Efficiency F statistic and slope coefficients of group, row 5. The dubious bag pack (problem solving based on procedural knowledge) | Regression controlling for assistant contribution and time spent | 95 | 0.58 | 0.5 | 125 |  |  |  | 0.25 | 0.25 | regression_coefficient | proportion |  |  | 0.008 | p = 0.008 | F(3, 216) = 5.054 |  | p. 8 ✓ “F(3, 216) = 5.054 p = 0.002 b = 0.25 (small negative effect) p = 0.008” |  |

*Why est_25_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E26 — In T5, T versus C on O2, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26_main | main | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) | Unadjusted standardized difference | 95 | 4.66 | 3.15 | 125 | 5.25 | 2.72 |  | 0.20 | 0.2 | standardized_difference | SDs |  |  | 0.142 | p = 0.142 | t(218) = 1.48 |  | p. 8 ✓ “Mexp. = 5.25 SDexp. = 2.72 Mctrl. = 4.66 SDctrl. = 3.15 t(218) = 1.48 p = 0.142 d = 0.20 (nonsignificant small negative effect)” |  |

*Why est_26_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E27 — In T5, T versus C on O3, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27_main | main | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) | Unadjusted standardized difference | 95 | 0.18 | 0.26 | 125 | 0.71 | 0.18 |  | 2.37 | 2.37 | standardized_difference | SDs |  |  | 0.001 | p < 0.001 | t(218) = 14.34 |  | p. 8 ✓ “Mexp. = 0.71 SDexp. = 0.18 Mctrl. = 0.18 SDctrl. = 0.26 t(218) = 14.34 p < 0.001 d = 2.37 (large positive effect)” | p. 10 ✓ “... and perceived the contribution from the assistant as being higher (t(218) = 14.34, p < 0.001, d = 2.37).” |

*Why est_27_main is the main estimate:* Main unadjusted difference in means presented in the primary results table.

### E28 — In T6, T versus C on O4, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28_main | main | Figure 1 | Difference in mean perceived relevance |  | 2.68 | 0.93 |  | 4.37 | 0.52 |  |  |  |  |  |  |  | 0.001 | p < 0.001 | t(138.91) = 15.97 |  | p. 10 ✓ “Figure 1 (p. 10) — Average relevance of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.” | p. 10 ✓ “Participants in the experimental group rated on average the output as significantly more relevant (M = 4.37, SD = 0.52) than the control group (M = 2.68, SD = 0.93), t(138.91) = 15.97, p < 0.001...” |

*Why est_28_main is the main estimate:* Only estimate of this outcome.

### E29 — In T6, T versus C on O5, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29_main | main | Figure 2 | Difference in mean perceived sufficiency |  | 2.59 | 0.91 |  | 4.22 | 0.56 |  |  |  |  |  |  |  | 0.001 | p < 0.001 | t(146.48) = 15.31 |  | p. 11 ✓ “Figure 2 (p. 11) — Average sufficiency of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.” | p. 10 ✓ “... more sufficient (M = 4.22, SD = 0.56) than the control group (M = 2.59, SD = 0.91), t(146.48) = 15.31, p < 0.001...” |

*Why est_29_main is the main estimate:* Only estimate of this outcome.

### E30 — In T6, T versus C on O6, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30_main | main | Figure 3 | Difference in mean perceived trustworthiness |  | 2.74 | 0.94 |  | 4.03 | 0.67 |  |  |  |  |  |  |  | 0.001 | p < 0.001 | t(161.79) = 11.35 |  | p. 11 ✓ “Figure 3 (p. 11) — Average trustworthiness of output perception (expressed in frequencies) for the experimental (GPT) and control (Google) groups across all vignettes.” | p. 10 ✓ “... and more trustworthy (M = 4.03, SD = 0.67) than the control group (M = 2.74, SD = 0.94), t(161.79) = 11.35, p < 0.001...” |

*Why est_30_main is the main estimate:* Only estimate of this outcome.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "lab_rct" (p. 7 ✓) |
| identification_strategy | "random_assignment" (p. 7 ✓) |
| experimental_design | "across_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 7 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 5 ✓) |
| period_start_month | 6 |
| period_end_year | 2023 (p. 5 ✓) |
| period_end_month | 10 |
| sample_size | 220 (p. 5 ✓) |
| preregistered | "no" (p. 13 ✓) |
| preregistration_id | null (p. 13 ✓) |
| also_reported_in | null (p. 13 ✓) |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study was conducted as a lab RCT across two military higher education institutions with a sample of novices and experienced military officers." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Vignette 1 - Report drafting" |
| task_label | "finding_information" (p. 6 ✓) |
| soc_major_group | "55" (p. 6 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "The task was open-ended since it involved independent subjective scoring of accuracy by two assessors." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Vignette 2 - Knowledge summarization" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "55" (p. 6 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Scored subjectively by two independent assessors, indicating open-ended answers." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Vignette 3 - Idea generation" |
| task_label | "thinking_creatively" (p. 6 ✓) |
| soc_major_group | "55" (p. 6 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Scored subjectively by two independent assessors." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Vignette 4 - Problem solving based on knowledge of principles" |
| task_label | "analytical_problem_solving" (p. 6 ✓) |
| soc_major_group | "55" (p. 6 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Multiple choice task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Vignette 5 - Problem solving based on procedural knowledge" |
| task_label | "analytical_problem_solving" (p. 7 ✓) |
| soc_major_group | "55" (p. 7 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 7 ✓) |
| task_notes | "Multiple choice task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Pooled over T1, T2, T3, T4, T5" |
| task_label | null (p. 10 ✓) |
| soc_major_group | "55" (p. 5 ✓) |
| task_structure | null (p. 10 ✓) |
| task_embodiment | null (p. 10 ✓) |
| task_notes | "Entry pooled over several vignettes for survey ratings." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "placebo_tool" (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 95 (p. 7 ✓) |
| arm_description | "Google Advanced Search" (p. 7 ✓) |
| arm_notes | null |
| ai_model | null (p. 5 ✓) |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null (p. 5 ✓) |
| is_agentic | null (p. 5 ✓) |
| ai_measure | null (p. 5 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GPT-3.5" |
| is_baseline | false |
| control_type | null (p. 7 ✓) |
| sample_population | "junior and mid-career officers" (p. 5 ✓) |
| sample_population_type | "professionals_in_domain" (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Romania"] (p. 5 ✓) |
| n_arm | 125 (p. 7 ✓) |
| arm_description | "GPT-3.5" (p. 7 ✓) |
| arm_notes | null |
| ai_model | "GPT-3.5" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "required" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

6 task(s), 12 arm(s), 65 result row(s) (30 reference-arm rows, 60 marked main). Quotes found: 320/320.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Accuracy of answers to vignette | full sample |  | reference | ✓ | 95 | 0.83 | 0.28 |  |  |  | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | T1 | C | Accuracy of answers to vignette | full sample |  | main | ✓ | 125 | 0.66 | 0.35 | -0.53 |  | p < 0.001 | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | T1 | C | Accuracy of answers to vignette | full sample |  | supporting |  | 125 |  |  | 0.22 |  | 0.004 | Table 2, col Efficiency F statistic and slope coefficients of group, row 1. The SALUTE report (report drafting) |
| T1 | C |  | Time spent in solving the vignette | full sample |  | reference | ✓ | 95 | 9.66 | 5.06 |  |  |  | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | T1 | C | Time spent in solving the vignette | full sample |  | main | ✓ | 125 | 7.5 | 4.63 | -0.44 |  | p < 0.001 | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | C |  | Contribution of assistant | full sample |  | reference | ✓ | 95 | 0.5 | 0.31 |  |  |  | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | T1 | C | Contribution of assistant | full sample |  | main | ✓ | 125 | 0.83 | 0.21 | 1.24 |  | p < 0.001 | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 1. The SALUTE report (report drafting) |
| T1 | C |  | Accuracy of answers to vignette | participants who used ChatGPT’s answer verbatim |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Accuracy of answers to vignette | participants who used ChatGPT’s answer verbatim |  | main | ✓ | 49 |  |  | -0.42 |  | 0.016 | text |
| T1 | C |  | Perceived relevance | full sample |  | reference | ✓ |  | 3.77 | 1.29 |  |  |  | text |
| T1 | T1 | C | Perceived relevance | full sample |  | main | ✓ |  | 4.41 | 0.74 |  |  | p < .001 | text |
| T1 | C |  | Perceived sufficiency | full sample |  | reference | ✓ |  | 3.67 | 1.43 |  |  |  | text |
| T1 | T1 | C | Perceived sufficiency | full sample |  | main | ✓ |  | 4.28 | 0.89 |  |  | p < .001 | text |
| T1 | C |  | Perceived trustworthiness | full sample |  | reference | ✓ |  | 3.85 | 1.26 |  |  |  | text |
| T1 | T1 | C | Perceived trustworthiness | full sample |  | main | ✓ |  | 4.02 | 0.93 |  |  | 0.291 | text |
| T2 | C |  | Accuracy of answers to vignette | full sample |  | reference | ✓ | 95 | 0.24 | 0.17 |  |  |  | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | T1 | C | Accuracy of answers to vignette | full sample |  | main | ✓ | 125 | 0.3 | 0.19 | 0.33 |  | 0.017 | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | T1 | C | Accuracy of answers to vignette | full sample |  | supporting |  | 125 |  |  | -0.04 |  | 0.68 | Table 2, col Efficiency F statistic and slope coefficients of group, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | C |  | Time spent in solving the vignette | full sample |  | reference | ✓ | 95 | 6.16 | 3.17 |  |  |  | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | T1 | C | Time spent in solving the vignette | full sample |  | main | ✓ | 125 | 4.31 | 2.26 | -0.67 |  | p < 0.001 | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | C |  | Contribution of assistant | full sample |  | reference | ✓ | 95 | 0.26 | 0.3 |  |  |  | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | T1 | C | Contribution of assistant | full sample |  | main | ✓ | 125 | 0.85 | 0.22 | 2.24 |  | p < 0.001 | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 2. Should I go by my feeling? (knowledge summarization) |
| T2 | C |  | Accuracy of answers to vignette | participants that used the answer provided by ChatGPT either verbatim or in summarized form |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Accuracy of answers to vignette | participants that used the answer provided by ChatGPT either verbatim or in summarized form |  | main | ✓ | 48 |  |  | 0.17 |  | 0.051 | text |
| T2 | C |  | Proportion of unjustified true answers | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T2 | T1 | C | Proportion of unjustified true answers | full sample |  | main | ✓ |  |  |  | 0.21 |  | 0.004 | text |
| T2 | C |  | Signaling importance of environment stability | full sample |  | reference | ✓ |  | 0.28 | 0.65 |  |  |  | text |
| T2 | T1 | C | Signaling importance of environment stability | full sample |  | main | ✓ |  | 0.58 | 0.87 | 0.39 |  | 0.039 | text |
| T3 | C |  | Accuracy of answers to vignette | full sample |  | reference | ✓ | 95 | 0.76 | 0.23 |  |  |  | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | T1 | C | Accuracy of answers to vignette | full sample |  | main | ✓ | 125 | 0.94 | 0.13 | 0.96 |  | p < 0.001 | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | T1 | C | Accuracy of answers to vignette | full sample |  | supporting |  | 125 |  |  | -0.19 |  | 0.058 | Table 2, col Efficiency F statistic and slope coefficients of group, row 3. Reducing insurgency control (idea generation) |
| T3 | C |  | Time spent in solving the vignette | full sample |  | reference | ✓ | 95 | 15.78 | 5.9 |  |  |  | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | T1 | C | Time spent in solving the vignette | full sample |  | main | ✓ | 125 | 13.18 | 5.73 | -0.44 |  | 0.001 | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | C |  | Contribution of assistant | full sample |  | reference | ✓ | 95 | 0.25 | 0.27 |  |  |  | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | T1 | C | Contribution of assistant | full sample |  | main | ✓ | 125 | 0.84 | 0.18 | 2.57 |  | p < 0.001 | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 3. Reducing insurgency control (idea generation) |
| T3 | C |  | Accuracy of item 2 | participants that took verbatim the answer provided by ChatGPT |  | reference | ✓ |  | 0.73 | 0.45 |  |  |  | text |
| T3 | T1 | C | Accuracy of item 2 | participants that took verbatim the answer provided by ChatGPT |  | main | ✓ |  | 1.0 | 0.0 | 0.84 |  | p < 0.001 | text |
| T3 | C |  | Accuracy of item 4 | participants that took verbatim the answer provided by ChatGPT |  | reference | ✓ |  | 0.82 | 0.39 |  |  |  | text |
| T3 | T1 | C | Accuracy of item 4 | participants that took verbatim the answer provided by ChatGPT |  | main | ✓ |  | 0.92 | 0.27 | 0.30 |  | 0.061 | text |
| T4 | C |  | Accuracy of answers to vignette | full sample |  | reference | ✓ | 95 | 0.57 | 0.5 |  |  |  | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | T1 | C | Accuracy of answers to vignette | full sample |  | main | ✓ | 125 | 0.37 | 0.48 | -0.27 |  | 0.003 | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | T1 | C | Accuracy of answers to vignette | full sample |  | supporting |  | 125 |  |  | 0.20 |  | 0.008 | Table 2, col Efficiency F statistic and slope coefficients of group, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | C |  | Time spent in solving the vignette | full sample |  | reference | ✓ | 95 | 4.65 | 3.05 |  |  |  | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | T1 | C | Time spent in solving the vignette | full sample |  | main | ✓ | 125 | 3.92 | 2.14 | -0.28 |  | 0.038 | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | C |  | Contribution of assistant | full sample |  | reference | ✓ | 95 | 0.41 | 0.34 |  |  |  | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | T1 | C | Contribution of assistant | full sample |  | main | ✓ | 125 | 0.75 | 0.3 | 1.06 |  | p < 0.001 | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 4. A kiss on the cheek (problem solving based on knowledge of principles) |
| T4 | C |  | Perceived relevance | full sample |  | reference | ✓ |  | 3.0 | 1.42 |  |  |  | text |
| T4 | T1 | C | Perceived relevance | full sample |  | main | ✓ |  | 4.34 | 0.92 |  |  | p < .001 | text |
| T4 | C |  | Perceived sufficiency | full sample |  | reference | ✓ |  | 3.0 | 1.47 |  |  |  | text |
| T4 | T1 | C | Perceived sufficiency | full sample |  | main | ✓ |  | 4.06 | 1.14 |  |  | p < .001 | text |
| T4 | C |  | Perceived trustworthiness | full sample |  | reference | ✓ |  | 3.06 | 1.51 |  |  |  | text |
| T4 | T1 | C | Perceived trustworthiness | full sample |  | main | ✓ |  | 3.93 | 1.18 |  |  | p < .001 | text |
| T5 | C |  | Accuracy of answers to vignette | full sample |  | reference | ✓ | 95 | 0.58 | 0.5 |  |  |  | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | T1 | C | Accuracy of answers to vignette | full sample |  | main | ✓ | 125 | 0.55 | 0.5 | -0.06 |  | 0.691 | Table 2, col Accuracy of answers to vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | T1 | C | Accuracy of answers to vignette | full sample |  | supporting |  | 125 |  |  | 0.25 |  | 0.008 | Table 2, col Efficiency F statistic and slope coefficients of group, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | C |  | Time spent in solving the vignette | full sample |  | reference | ✓ | 95 | 4.66 | 3.15 |  |  |  | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | T1 | C | Time spent in solving the vignette | full sample |  | main | ✓ | 125 | 5.25 | 2.72 | 0.20 |  | 0.142 | Table 2, col Time spent in solving the vignette Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | C |  | Contribution of assistant | full sample |  | reference | ✓ | 95 | 0.18 | 0.26 |  |  |  | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T5 | T1 | C | Contribution of assistant | full sample |  | main | ✓ | 125 | 0.71 | 0.18 | 2.37 |  | p < 0.001 | Table 2, col Contribution of assistant Means, SDs, t-statistic, effect size, row 5. The dubious bag pack (problem solving based on procedural knowledge) |
| T6 | C |  | Perceived relevance | full sample |  | reference | ✓ |  | 2.68 | 0.93 |  |  |  | Figure 1 |
| T6 | T1 | C | Perceived relevance | full sample |  | main | ✓ |  | 4.37 | 0.52 |  |  | p < 0.001 | Figure 1 |
| T6 | C |  | Perceived sufficiency | full sample |  | reference | ✓ |  | 2.59 | 0.91 |  |  |  | Figure 2 |
| T6 | T1 | C | Perceived sufficiency | full sample |  | main | ✓ |  | 4.22 | 0.56 |  |  | p < 0.001 | Figure 2 |
| T6 | C |  | Perceived trustworthiness | full sample |  | reference | ✓ |  | 2.74 | 0.94 |  |  |  | Figure 3 |
| T6 | T1 | C | Perceived trustworthiness | full sample |  | main | ✓ |  | 4.03 | 0.67 |  |  | p < 0.001 | Figure 3 |

### Checks: 4 failing, 56 warnings

- **fail** `tasks[1].results[1].stats:mean` number_not_in_quote: mean = 0.3 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = 13.18 does not appear in its quote
- **fail** `tasks[3].results[1].stats:mean` number_not_in_quote: mean = 0.37 does not appear in its quote
- **fail** `tasks[3].results[4].stats:mean` number_not_in_quote: mean = 3.92 does not appear in its quote
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[0].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[1].results[1].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[2].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[1].results[4].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[1].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[1].results[8].stats:n` number_on_page_not_in_quote: n = 48 is on the cited page but not in the quote
- **warn** `tasks[2].results[0].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[2].results[1].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[2].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[2].results[4].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[2].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[2].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[3].results[0].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[3].results[1].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[3].results[2].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[3].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[3].results[4].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[3].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[3].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[4].results[0].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[4].results[1].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[4].results[2].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[4].results[3].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[4].results[4].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `tasks[4].results[5].stats:n` number_on_page_not_in_quote: n = 95 is on the cited page but not in the quote
- **warn** `tasks[4].results[6].stats:n` number_on_page_not_in_quote: n = 125 is on the cited page but not in the quote
- **warn** `estimates[0]` cell_text_mismatch: cell_as_printed 'd = -0.53 (moderate negative e' differs from the transcribed cell 'Mexp. = 0.66 SDexp. = 0.35 Mct'
- **warn** `estimates[1]` cell_text_mismatch: cell_as_printed 'b = 0.22 (small negative effec' differs from the transcribed cell 'F(3, 216) = 6.843 p < 0.001 b '
- **warn** `estimates[2]` cell_text_mismatch: cell_as_printed 'd = -0.44 (small positive effe' differs from the transcribed cell 'Mexp. = 7.50 SDexp. = 4.63 Mct'
- **warn** `estimates[3]` cell_text_mismatch: cell_as_printed 'd = 1.24 (large positive effec' differs from the transcribed cell 'Mexp. = 0.83 SDexp. = 0.21 Mct'
- **warn** `estimates[8]` cell_text_mismatch: cell_as_printed 'd = 0.33 (small positive effec' differs from the transcribed cell 'Mexp. = 0.30 SDexp. = 0.19 Mct'
- **warn** `estimates[9]` cell_text_mismatch: cell_as_printed 'b = -0.04 (nonsignificant smal' differs from the transcribed cell 'F(3, 216) = 2.774 p = 0.042 b '
- **warn** `estimates[10]` cell_text_mismatch: cell_as_printed 'd = -0.67 (moderate positive e' differs from the transcribed cell 'Mexp. = 4.31 SDexp. = 2.26 Mct'
- **warn** `estimates[11]` cell_text_mismatch: cell_as_printed 'd = 2.24 (large positive effec' differs from the transcribed cell 'Mexp. = 0.85 SDexp. = 0.22 Mct'
- **warn** `estimates[15]` cell_text_mismatch: cell_as_printed 'd = 0.96 (large positive effec' differs from the transcribed cell 'Mexp. = 0.94 SDexp. = 0.13 Mct'
- **warn** `estimates[16]` cell_text_mismatch: cell_as_printed 'b = -0.19 (nonsignificant smal' differs from the transcribed cell 'F(3, 216) = 23.948 p < 0.001 b'
- **warn** `estimates[17]` cell_text_mismatch: cell_as_printed 'd = -0.44 (moderate positive e' differs from the transcribed cell 'Mexp. = 13.18 SDexp. = 5.73 Mc'
- **warn** `estimates[18]` cell_text_mismatch: cell_as_printed 'd = 2.57 (large positive effec' differs from the transcribed cell 'Mexp. = 0.84 SDexp. = 0.18 Mct'
- **warn** `estimates[21]` cell_text_mismatch: cell_as_printed 'd = -0.27 (small negative effe' differs from the transcribed cell 'Mexp. = 0.37 SDexp. = 0.48 Mct'
- **warn** `estimates[22]` cell_text_mismatch: cell_as_printed 'b = 0.20 (small negative effec' differs from the transcribed cell 'F(3, 216) = 3.018 p = 0.31 b ='
- **warn** `estimates[23]` cell_text_mismatch: cell_as_printed 'd = -0.28 (small positive effe' differs from the transcribed cell 'Mexp. = 3.92 SDexp. = 2.14 Mct'
- **warn** `estimates[24]` cell_text_mismatch: cell_as_printed 'd = 1.06 (large positive effec' differs from the transcribed cell 'Mexp. = 0.75 SDexp. = 0.30 Mct'
- **warn** `estimates[28]` cell_text_mismatch: cell_as_printed 'd = -0.06 (nonsignificant smal' differs from the transcribed cell 'Mexp. = 0.55 SDexp. = 0.50 Mct'
- **warn** `estimates[29]` cell_text_mismatch: cell_as_printed 'b = 0.25 (small negative effec' differs from the transcribed cell 'F(3, 216) = 5.054 p = 0.002 b '
- **warn** `estimates[30]` cell_text_mismatch: cell_as_printed 'd = 0.20 (nonsignificant small' differs from the transcribed cell 'Mexp. = 5.25 SDexp. = 2.72 Mct'
- **warn** `estimates[31]` cell_text_mismatch: cell_as_printed 'd = 2.37 (large positive effec' differs from the transcribed cell 'Mexp. = 0.71 SDexp. = 0.18 Mct'

## Stability across runs (primary vs r2)

- tasks: 6 of 6 aligned (6 in r2); arms 2 of 2; outcomes 10 of 10
- estimands: 30 in both runs, 0 only here, 0 only in r2
- estimates: 35 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 22/24, arms 84/96
- design cells over 0 runs and the primary: 107 agree, 26 settled by a majority (uncertainty marker), 1 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also finding_information (1)
- `tasks[0].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[0].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[1].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[1].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[2].task_label`: 'thinking_creatively' by 2 of 3 readings; also analytical_problem_solving (1)
- `tasks[2].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[2].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[2].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[2].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[3].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[3].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[3].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[4].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[4].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[4].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[4].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[5].soc_major_group`: 3 readings, no majority: 55 (1), None (1), not_applicable (1)
- `tasks[5].arms[0].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[5].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
- `tasks[5].arms[1].sample_population_type`: 'students' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[5].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also intermediate (1)
