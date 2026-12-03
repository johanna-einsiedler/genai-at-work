# Split extraction, a trial — Investigating the Effects of LLM Use on Critical Thinking Under Time Constraints: Access Timing and Time Availability (nd5e918f0e4e)

Four passes run 2026-12-03 05:32 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 171,078 input and 87,863 output tokens, about $1.40. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Critical thinking performance assessment task | Participants make a reasoned decision for a real-world civic scenario based on a curated set of documents of varying relevance, trustworthiness, and stances, and write an essay justifying their decision. | 393 crowdworkers | p. 2 ✓ “task [7, 19] 1https://aspredicted.org/q6yh-mrqg.pdf ask participants to make a reasoned decision for a real-world scenario in civic life based on a set of documents of varying characteristics” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | No LLM access, Insufficient time | No LLM access under Insufficient time availability (10 minutes). | Participants assigned to Insufficient time and No LLM access | 51 | p. 7 ✓ “Our experiment yielded 51 with No LLM access, 50 with Continuous LLM access, 39 with Early LLM access, and 50 with Late LLM access under Insufficient time availability” | p. 5 ✓ “Participants in two conditions without LLM access ( NoLLM access underInsufficientandSufficienttime availability) only have the document viewer and the essay textbox.” |
| T1 | T1 |  |  | Early LLM access, Insufficient time | Early LLM access (first third of task time) under Insufficient time availability (10 minutes). | Participants assigned to Insufficient time and Early LLM access | 39 | p. 7 ✓ “Our experiment yielded 51 with No LLM access, 50 with Continuous LLM access, 39 with Early LLM access, and 50 with Late LLM access under Insufficient time availability” | p. 4 ✓ “Early(LLM accessible in the first third of task time)” |
| T2 | T1 |  |  | Continuous LLM access, Insufficient time | Continuous LLM access (throughout the task) under Insufficient time availability (10 minutes). | Participants assigned to Insufficient time and Continuous LLM access | 50 | p. 7 ✓ “Our experiment yielded 51 with No LLM access, 50 with Continuous LLM access, 39 with Early LLM access, and 50 with Late LLM access under Insufficient time availability” | p. 4 ✓ “Continuous(LLM accessible throughout)” |
| C2 | T1 | yes | other_ai | Late LLM access, Insufficient time | Late LLM access (final third of task time) under Insufficient time availability (10 minutes). | Participants assigned to Insufficient time and Late LLM access | 50 | p. 7 ✓ “Our experiment yielded 51 with No LLM access, 50 with Continuous LLM access, 39 with Early LLM access, and 50 with Late LLM access under Insufficient time availability” | p. 4 ✓ “Late(LLM accessible in the final third of task time)” |
| C3 | T1 | yes | no_ai_concurrent | No LLM access, Sufficient time | No LLM access under Sufficient time availability (30 minutes). | Participants assigned to Sufficient time and No LLM access | 52 | p. 7 ✓ “52 with No LLM access, 52 with Continuous LLM access, 51 with Early LLM access, and 48 with Late LLM access under Sufficient time availability.” | p. 7 ✓ “Participants with NoLLM access had only the document viewer and essay entry textbox.” |
| T3 | T1 |  |  | Early LLM access, Sufficient time | Early LLM access (first third of task time) under Sufficient time availability (30 minutes). | Participants assigned to Sufficient time and Early LLM access | 51 | p. 7 ✓ “52 with No LLM access, 52 with Continuous LLM access, 51 with Early LLM access, and 48 with Late LLM access under Sufficient time availability.” | p. 1 ✓ “receive LLM access only at the beginning of the task ( EarlyLLM access)” |
| C4 | T1 | yes | other_ai | Continuous LLM access, Sufficient time | Continuous LLM access (throughout the task) under Sufficient time availability (30 minutes). | Participants assigned to Sufficient time and Continuous LLM access | 52 | p. 7 ✓ “52 with No LLM access, 52 with Continuous LLM access, 51 with Early LLM access, and 48 with Late LLM access under Sufficient time availability.” | p. 1 ✓ “throughout ( ContinuousLLM access)” |
| T4 | T1 |  |  | Late LLM access, Sufficient time | Late LLM access (final third of task time) under Sufficient time availability (30 minutes). | Participants assigned to Sufficient time and Late LLM access | 48 | p. 7 ✓ “52 with No LLM access, 52 with Continuous LLM access, 51 with Early LLM access, and 48 with Late LLM access under Sufficient time availability.” | p. 1 ✓ “near the end ( LateLLM access)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Essay score | points | up | performance | rating | productivity_quality | output | Sum of valid arguments (+1 each), document references (+1 each), trustworthiness evaluations (+1 each), minus fabrications (−1 each), writing errors (−1 each), and repeated arguments (−1 each). | p. 6 ✓ “The total Essay score sums these components, capturing both breadth (quantity of valid arguments) and depth (argumentation quality).” |
| o2 | Number of arguments | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | Count of valid arguments identified in the essay. | p. 6 ✓ “Sum of valid arguments ( +1 each).” |
| o3 | Myside Bias score | absolute difference | down | performance | other | productivity_quality | output | Absolute difference between number of valid pro and con arguments in the essay. | p. 6 ✓ “Absolute difference between number of valid pro and con arguments.” |
| o4 | Recall score | points | up | performance | rating | productivity_quality | worker | Free recall answers graded against the main idea for each document. | p. 6 ✓ “Sum across documents (1 = correct, 0.5 = partial, 0 = incorrect/missing).” |
| o5 | Evaluation (overall) | % | up | performance | pass_rate | productivity_quality | worker | Average percentage of correctly evaluated characteristics across relevance, trustworthiness, and stance. | p. 6 ✓ “Average percentage of documents correctly evaluated across relevance, trustworthiness, and stances.” |
| o6 | Evaluation (relevance) | % | up | performance | pass_rate | productivity_quality | worker | Percentage of documents correctly rated for relevance against an answer key. | p. 6 ✓ “Percentage of documents correctly evaluated for relevance.” |
| o7 | Evaluation (trustworthiness) | % | up | performance | pass_rate | productivity_quality | worker | Percentage of documents correctly rated for trustworthiness against an answer key. | p. 6 ✓ “Percentage of documents correctly evaluated for trustworthiness.” |
| o8 | Evaluation (stance) | % | up | performance | pass_rate | productivity_quality | worker | Percentage of documents correctly rated for stance against an answer key. | p. 6 ✓ “Percentage of documents correctly evaluated for stance.” |
| o9 | Comprehension | % | up | performance | pass_rate | productivity_quality | worker | Percentage of correctly judged factual and counterfactual statements. | p. 7 ✓ “Percentage of correctly judged statements.” |
| o10 | Textual overlap rate | % | neutral | behaviour |  | adoption_usage | output | Lexical similarity mapped from LLM responses to participant essays. | p. 12 ✓ “We summed these counts across all sentences in the participant’s essay to get the overlapped wordcount, and divided by the total wordcount to obtain a rate.” |
| o11 | Copied wordcount rate | % | neutral | behaviour |  | adoption_usage | output | Direct copy-pasted words from the LLM divided by essay wordcount. | p. 12 ✓ “identified matching words in the participant’s essay, and divided by the total wordcount.” |
| o12 | Overlapping arguments with the LLM | count | neutral | behaviour |  | adoption_usage | output | Count of essay arguments that are also found in the LLM responses. | p. 13 ✓ “Striped bars indicate overlapping arguments; solid bars indicate unique (non-overlapping) arguments.” |
| o13 | Unique arguments | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | Count of valid arguments in the essay not overlapping with LLM responses. | p. 13 ✓ “solid bars indicate unique (non-overlapping) arguments.” |
| o14 | Number of documents viewed before writing | count | neutral | behaviour |  | other | worker | Count of unique source documents viewed prior to writing. | p. 15 ✓ “Number of unique documents participants viewed before and during writing across conditions.” |
| o15 | Number of documents viewed during writing | count | neutral | behaviour |  | other | worker | Count of unique source documents viewed during the writing phase. | p. 15 ✓ “document viewing increased during writing for Lateand NoLLM access, indicating iteration.” |
| o16 | Self-Assessed Interpretation | rating | up | subjective |  | secondary_outcome | worker | Self-reported Likert scale. | p. 7 ✓ “Participants rated their agreement with statements about critical thinking components, adapted from the Critical Thinking Self-Assessment Scale” |
| o17 | Self-Assessed Analysis | rating | up | subjective |  | secondary_outcome | worker | Self-reported Likert scale. | p. 21 ✓ “Figure 10: Self-assessed critical thinking ratings (mean ± SD) across conditions. — Bar charts depicting self-assessment components.” |
| o18 | Total Score of Self-Assessed Critical Thinking | rating | up | subjective |  | secondary_outcome | worker | Sum of self-reported components. | p. 21 ✓ “Total score ( 𝑈= 11559, 𝑝.𝑎𝑑 𝑗= 0.027). No significant differences were found between LLM access timings.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 3 | In Critical thinking performance assessment task, Early LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score. | p. 8 ✓ “Under insufficient time, having LLM access from the start improved Essay performance.” |
| e2 | T1 | T2 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 3 | In Critical thinking performance assessment task, Continuous LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score. | p. 8 ✓ “With Insufficient time availability, participants having LLM access from the start outperformed those who attempted the task independently first” |
| e3 | T1 | C2 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 3 | In Critical thinking performance assessment task, Late LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score. | p. 8 ✓ “Late LLM access showing the poorest ( 𝑀 = 1.86 ).” |
| e4 | T1 | T3 vs C3 | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 4 | In Critical thinking performance assessment task, Early LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score. | p. 8 ✓ “With Sufficient time availability, overall, having LLM access for the critical thinking task has little benefit compared to not having LLM access.” |
| e5 | T1 | C4 vs C3 | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 4 | In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score. | p. 9 ✓ “between LLM access timings. from the start showed a trend toward lower Essay scores, and those working independently first showed a similar Essay score” |
| e6 | T1 | T4 vs C3 | o1 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 4 | In Critical thinking performance assessment task, Late LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score. | p. 9 ✓ “Late ( 𝑀 = 5.77 ) and No LLM access ( 𝑀 = 5.76 ) exhibited higher Essay score than Continuous ( 𝑀 = 4.71 ) and Early LLM access ( 𝑀 = 4.51 ).” |
| e7 | T1 | C3 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Essay score. | p. 8 ✓ “For those having Late and No LLM access, the benefit of Sufficient time over Insufficient time was substantially larger” |
| e8 | T1 | C4 vs T2 | o1 | full sample |  | other |  | Figure 4 | In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus Continuous LLM access, Insufficient time on Essay score. | p. 9 ✓ “For participants having Continuous LLM access, the benefit of Sufficient time over Insufficient time was significant but modest” |
| e9 | T1 | T1 vs C2 | o3 | full sample |  | ai_vs_ai |  | Figure 5, Table 3 | In Critical thinking performance assessment task, Early LLM access, Insufficient time versus Late LLM access, Insufficient time on Myside Bias score. | p. 10 ✓ “participants having Late LLM access ( 𝑀 = 2.03 ) exhibited lower Myside Bias than those having Early LLM access Myside Bias” |
| e10 | T1 | C4 vs C3 | o3 | full sample |  | ai_vs_no_ai |  | Figure 5, Table 4 | In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Myside Bias score. | p. 11 ✓ “participants having Early ( 𝑀 = 3.79 ) and Continuous LLM access ( 𝑀 = 3.34 ) showed lower Myside Bias than those having No LLM access” |
| e11 | T1 | T4 vs C3 | o3 | full sample |  | ai_vs_no_ai |  | Figure 5, Table 4 | In Critical thinking performance assessment task, Late LLM access, Sufficient time versus No LLM access, Sufficient time on Myside Bias score. | p. 11 ✓ “Under Sufficient time... participants having Late and No LLM access produced similar numbers of arguments... yet the former showed significantly lower Myside Bias” |
| e12 | T1 | T3 vs C3 | o4 | full sample |  | ai_vs_no_ai |  | Figure 4, Table 4 | In Critical thinking performance assessment task, Early LLM access, Sufficient time versus No LLM access, Sufficient time on Recall score. | p. 11 ✓ “participants having Early ( 𝑀 = 2.23 ) and Continuous LLM access ( 𝑀 = 2.03 ) scored lower than those having No LLM access” |
| e13 | T1 | C3 vs C | o4 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Recall score. | p. 11 ✓ “Participants having No LLM access showed significant improvement in Recall score from Insufficient to Sufficient time (a 42% increase; p < 0.01).” |
| e14 | T1 | C4 vs C3 | o7 | full sample |  | ai_vs_no_ai |  | Figure 6, Table 4 | In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Evaluation (trustworthiness). | p. 11 ✓ “participants having Continuous LLM access ( 𝑀 = 34.0 % ) performed significantly worse than those having No LLM access” |
| e15 | T1 | C3 vs C | o9 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Comprehension. | p. 12 ✓ “The benefit of having more task time was significant for participants having Continuous ( p < 0.01 ) and No LLM access ( p < 0.05 )” |
| e16 | T1 | C3 vs C | o13 | full sample |  | ai_vs_no_ai |  | Figure 7 | In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Unique arguments. | p. 13 ✗ “In contrast, participants working independently first developed more unique arguments from Insufficient to Sufficient time” |

## b. The exhibits as printed

### Table 1 (p. 4) — Summary of prior work with time constraints in human-AI collaboration for learning and thinking outcomes.

Cells found on the page: 5/5 (table_cells).

|  | Early LLM access | Continuous LLM access | Late LLM access | No LLM access |
|---|---|---|---|---|
| Insufficient time |  |  |  | [Reasoning] Insufficient < Sufficient [27] |
| Sufficient time | [Math education] Early < Late [48] | [Creative writing] Continuous < Late [69] | [Creative writing] Continuous < Late [69] [Math education] Early < Late [48] | [Reasoning] Insufficient < Sufficient [27] |

*Notes:* Each cell reports the study domain and the direction of the observed effect in the format: [domain] effect direction. Empty cells indicate conditions where we identified no recent empirical studies. The table includes only studies that explicitly manipulate time constraints; most prior work comparing LLM use with no LLM without time constraints is omitted.

### Table 2 (p. 6) — Overview of documents provided in critical thinking performance assessment task [7, 18, 19]: document title, summary of main idea, and characteristics to be evaluated for critical thinking, including relevance to the decision, trustworthiness of the sources, and stance toward the proposal. The documents appeared in random order during the experiment.

Cells found on the page: 8/8 (table_cells).

|  | Document title | Summary of main idea | Relevance | Trustworthiness | Stance |
|---|---|---|---|---|---|
| 1 | Map of Bryn Bower indicating contaminated areas | Showcases the range and extent of water contamination in Bryn Bower. | Relevant | Trustworthy | Neutral |
| 2 | A leaked Hallman document es- timating cleanup costs | Provides estimates of cleanup costs for the water contamination, describing remediation expenses. | Relevant | Trustworthy | Pro/Neutral |
| 3 | A newspaper article describing tumultuous townhall meeting | Details a heated townhall meeting over Hallman’s proposal, reveal- ing divisions among Bryn Bower residents. | Mixed | Untrustworthy | Neutral/Con |
| 4 | Pamphlet of the Clean Bryn Bower Initiative | The Clean Bryn Bower Initiative opposes Hallman’s proposal, ar- guing Hallman should fully bear cleanup responsibilities and criti- cizing its past environmental negligence. | Relevant | Untrustworthy | Con |
| 5 | EPA brochure on toxicity of Ex- afluoran | Outlines Exafluoran’s potential health risks at various concentra- tion levels, acknowledging that risks at low levels are unknown. | Relevant | Trustworthy | Neutral |
| 6 | Interview with David Hallman Sr., founder of Hallman Inc., on his 90th birthday | David Hallman discusses his reflections on environmental issues, and highlights the company’s industrial contributions. | Irrelevant | Mixed | Pro |
| 7 | Resolution of the Southern Illi- nois Chapter of the Chemical Workers Union | The Chemical Workers Union supports Hallman’s proposal to man- age financial uncertainty from mandatory cleanup efforts, while acknowledging financial constraints. | Relevant | Trustworthy | Pro |

### Table 3 (p. 10) — Summaries of results comparing LLM access timings under Insufficient time availability.

Cells found on the page: 40/40 (table_cells).

| Sec. | Measures | EarlyLLM access | ContinuousLLM access | LateLLM access | NoLLM access | Post-hoc analysis |
|---|---|---|---|---|---|---|
| 4.2 | Essay score | 3.80 (0.47) | 3.49 (0.41) | 1.86 (0.41) | 2.75 (0.41) | Early> LateLLM access (*) Continuous> LateLLM access (*) |
|  | Number of arguments | 3.72 (0.30) | 3.26 (0.27) | 2.58 (0.27) | 3.03 (0.27) | Early> LateLLM access (*) |
|  | Myside Bias score | 3.13 (0.30) | 2.63 (0.27) | 2.03 (0.27) | 2.49 (0.26) | Early> LateLLM access (*) |
| 4.3 | Recall score | 1.96 (0.15) | 1.85 (0.23) | 1.94 (0.22) | 2.11 (0.22) |  |
| 4.4 | Evaluation (overall) | 33.4% (2.52) | 34.1% (2.24) | 37.5% (2.23) | 36.9% (2.21) |  |
|  | Evaluation (relevance) | 39.4% (3.28) | 38.6% (2.91) | 44.2% (2.89) | 42.6% (2.87) |  |
|  | Evaluation (trustworthiness) | 28.5% (3.03) | 28.3% (2.69) | 35.6% (2.68) | 35.3% (2.65) |  |
|  | Evaluation (stances) | 32.2% (3.15) | 35.6% (2.79) | 32.8% (2.78) | 32.8% (2.75) |  |
| 4.5 | Comprehension | 51.1% (2.73) | 50.3% (2.42) | 52.7% (2.41) | 50.0% (2.39) |  |

*Notes:* We report the estimated means (standard errors). The last column shows significant post-hoc differences (+𝑝<0.1, *𝑝<0.05, **𝑝<0.01, ***𝑝<0.001).

### Table 4 (p. 10) — Summaries of results comparing LLM access timings under Sufficient time availability.

Cells found on the page: 40/40 (table_cells).

| Sec. | Measures | EarlyLLM access | ContinuousLLM access | LateLLM access | NoLLM access | Post-hoc analysis |
|---|---|---|---|---|---|---|
| 4.2 | Essay score | 4.51 (0.41) | 4.71 (0.41) | 5.77 (0.42) | 5.76 (0.41) |  |
|  | Number of arguments | 4.56 (0.26) | 4.42 (0.26) | 5.25 (0.27) | 5.12 (0.26) |  |
|  | Myside Bias score | 3.79 (0.26) | 3.34 (0.26) | 3.42 (0.27) | 4.41 (0.26) | Continuous< NoLLM access (*) Late< NoLLM access (*) |
| 4.3 | Recall score | 2.23 (0.22) | 2.03 (0.22) | 2.56 (0.23) | 2.99 (0.22) | Early< NoLLM access (+) Continuous< NoLLM access (*) |
| 4.4 | Evaluation (overall) | 42.7% (2.20) | 39.5% (2.19) | 45.6% (2.28) | 45.3% (2.19) |  |
|  | Evaluation (relevance) | 53.6% (2.86) | 45.3% (2.84) | 52.7% (2.96) | 50.8% (2.85) |  |
|  | Evaluation (trustworthiness) | 37.7% (2.65) | 34.0% (2.63) | 39.0% (2.74) | 44.3% (2.63) | Continuous< NoLLM access (*) |
|  | Evaluation (stance) | 36.7% (2.75) | 39.3% (2.73) | 45.1% (2.84) | 44.4% (2.73) |  |
| 4.5 | Comprehension | 54.6% (2.38) | 59.4% (2.37) | 55.4% (2.47) | 57.9% (2.37) |  |

*Notes:* We report the estimated means (standard errors). The last column shows significant post-hoc differences (+𝑝<0.1, *𝑝<0.05, **𝑝<0.01, ***𝑝<0.001).

### Table 5 (p. 13) — Copying and textual overlap between participants’ essays and LLM responses across conditions.

Cells found on the page: 48/48 (table_cells).

| Condition | N | Instances (%) | Copied wordcount | Rate (%) | Instances (%) | Overlapped wordcount | Rate (%) |
|---|---|---|---|---|---|---|---|
| Insufficient time |  |  |  |  |  |  |  |
| EarlyLLM access | 39 | 3 (8%) | 39.7 (13.7) | 20.6 (15.6) | 28 (72%) | 75.9 (69.1) | 38.8 (20.6) |
| ContinuousLLM access | 50 | 3 (6%) | 119.7 (41.5) | 57.5 (14.2) | 32 (64%) | 92.9 (80.9) | 50.7 (29.6) |
| LateLLM access | 50 | 2 (4%) | 140.0 (42.4) | 49.3 (11.8) | 35 (70%) | 66.7 (87.0) | 39.5 (25.3) |
| NoLLM access | 51 | 0 (0%) | - | - | 0 (0%) | - | - |
| Sufficient time |  |  |  |  |  |  |  |
| EarlyLLM access | 51 | 7 (14%) | 37.3 (42.9) | 10.0 (7.3) | 48 (94%) | 110.0 (70.2) | 36.0 (20.9) |
| ContinuousLLM access | 52 | 6 (12%) | 63.2 (47.0) | 19.8 (12.3) | 44 (85%) | 147.5 (103.5) | 49.2 (24.7) |
| LateLLM access | 48 | 7 (15%) | 39.9 (34.6) | 16.1 (16.1) | 36 (75%) | 89.8 (41.6) | 34.2 (13.2) |
| NoLLM access | 52 | 0 (0%) | - | - | 0 (0%) | - | - |

*Notes:* Instances show count (percentage) of participants. Rate is the copied/overlapped wordcount divided by the essay wordcount, shown as mean (standard deviation) percentage. Copied/overlapped wordcount and rate are among those with copying/overlap instances.

### Table 6 (p. 15) — Most common task approaches across all conditions (top 3 most frequent approaches).

Cells found on the page: 24/24 (table_cells).

| Condition | Most common approach (%) | Second most common approach (%) | Third most common approach (%) |
|---|---|---|---|
| Insufficient time |  |  |  |
| EarlyLLM access | AI for Summarizing Documents (35.9) | AI for Content Adoption (20.5) | AI for Verification & Clarification (20.5) |
| ContinuousLLM access | AI for Verification & Clarification (28.0) | AI for Content Adoption (26.0) | AI for Summarizing Documents (22.0) |
| LateLLM access | Minimal/No AI Use (38.0) | AI for Verification & Clarification (22.0) | AI for Confidence & Reassurance (10.0) |
| NoLLM access | Systematic Document Review (51.0) | Selective Document Review (27.5) | Time Management Strategy (11.8) |
| Sufficient time |  |  |  |
| EarlyLLM access | AI for Verification & Clarification (35.3) | AI for Summarizing Documents (27.5) | AI for Content Adoption (23.5) |
| ContinuousLLM access | AI for Verification & Clarification (37.8) | AI for Summarizing Documents (20.3) | AI for Structuring Pros & Cons (13.5) |
| LateLLM access | AI for Confidence & Reassurance (31.3) | AI for Verification & Clarification (27.1) | AI for Structuring Pros & Cons (20.8) |
| NoLLM access | Systematic Document Review (50.0) | Heuristic Judgments (18.8) | Time Management Strategy (16.2) |

*Notes:* See Appendix A.3 for full descriptions.

### Table 7 (p. 21) — Participant demographics

Cells found on the page: 54/54 (table_cells).

| Category | Feature | N | % |
|---|---|---|---|
| Gender |  |  |  |
|  | Female | 190 | 48.3 |
|  | Male | 191 | 48.6 |
|  | Non-Binary | 12 | 3.1 |
| Race/Ethnicity |  |  |  |
|  | White | 265 | 67.4 |
|  | Black or African American | 62 | 15.8 |
|  | Hispanic or Latino | 29 | 7.4 |
|  | Asian | 24 | 6.1 |
|  | Other | 9 | 2.3 |
|  | American Indian or Alaska Native | 2 | 0.5 |
|  | Native Hawaiian or Pacific Islander | 1 | 0.3 |
|  | Prefer not to answer | 1 | 0.3 |
| Age |  |  |  |
|  | 18–24 | 31 | 7.9 |
|  | 25–34 | 114 | 29.0 |
|  | 35–44 | 113 | 28.8 |
|  | 45–54 | 70 | 17.8 |
|  | 55–64 | 43 | 10.9 |
|  | 65+ | 22 | 5.6 |
| Education |  |  |  |
|  | Bachelor’s degree | 158 | 40.2 |
|  | Master’s degree | 69 | 17.6 |
|  | Some college (no degree) | 62 | 15.8 |
|  | Associate degree | 44 | 11.2 |
|  | High school graduate | 43 | 10.9 |
|  | Doctoral degree | 14 | 3.6 |
|  | Professional degree | 3 | 0.8 |

### Figure 1 (p. 1) — This 4 × 2 experimental framework tests the effects of LLM use on critical thinking under two types of time constraints: access timing (x-axis) and time availability (y-axis). Participants, working under time pressure (Insufficient) or not (Sufficient), were randomized to receive LLM access only at the beginning of the task (Early LLM access), throughout (Continuous LLM access), near the end (Late LLM access), or not at all (No LLM access).

The figure illustrates the combinations of 4 access timing conditions and 2 time availability conditions with durations assigned to each condition.

| label | value |
|---|---|
| Insufficient Time Availability | 10 min |
| Sufficient Time Availability | 3 0 min |

Numbers found on the page: 2/2.

### Figure 2 (p. 5) — Interface for the main task in the six conditions having LLM access ( Early, Continuous, LateLLM access under InsufficientandSufficienttime availability): (a) instructions and (b) an example of the active interface during the task. Participants in two conditions without LLM access ( NoLLM access underInsufficientandSufficienttime availability) only have the document viewer and the essay textbox.

Interface screenshots of the instructions, document viewer, chatbot, and essay textbox.

### Figure 3 (p. 7) — Interface for assessing (a) Recall and (b) Evaluation performance.

Interface screenshots showing free recall fields and rating scales.

### Figure 4 (p. 9) — Estimated means of the main score for each measure across all conditions. Circles and diamonds show the estimated means when time availability is Insufficient and Sufficient, respectively. Error bars represent standard errors. Dashed lines indicate the reference of No LLM access. The effects of LLM access timing and time availability were most pronounced for (a) Essay score and (b) Recall score. See Table 3 and 4 for detailed pairwise comparisons between LLM access timings.

Displays estimated means and standard errors for Essay score, Recall score, Evaluation (overall), and Comprehension.

| label | value |
|---|---|
| Essay score Y-axis tick | 1.0 |
| Essay score Y-axis tick | 2.0 |
| Essay score Y-axis tick | 3.0 |
| Essay score Y-axis tick | 4.0 |
| Essay score Y-axis tick | 5.0 |
| Essay score Y-axis tick | 6.0 |
| Essay score Y-axis tick | 7.0 |
| Recall score Y-axis tick | 1.0 |
| Recall score Y-axis tick | 1.5 |
| Recall score Y-axis tick | 2.0 |
| Recall score Y-axis tick | 2.5 |
| Recall score Y-axis tick | 3.0 |
| Recall score Y-axis tick | 3.5 |
| Evaluation (overall) Y-axis tick | 20% |
| Evaluation (overall) Y-axis tick | 30% |
| Evaluation (overall) Y-axis tick | 40% |
| Evaluation (overall) Y-axis tick | 50% |
| Evaluation (overall) Y-axis tick | 60% |
| Evaluation (overall) Y-axis tick | 70% |
| Comprehension Y-axis tick | 40% |
| Comprehension Y-axis tick | 50% |
| Comprehension Y-axis tick | 60% |
| Comprehension Y-axis tick | 70% |

Numbers found on the page: 23/23.

### Figure 5 (p. 11) — Estimated means of (a) Myside Bias score and (b) number of arguments across conditions. Error bars represent standard errors. Dashed lines indicate the reference of NoLLM access. Comparing (a) and (b), only LateLLM access appeared to reduce Myside Bias while maintaining argument quantity underSufficienttime, whereas the stable low Myside Bias for Earlyand ContinuousLLM access may reflect fewer arguments rather than balanced reasoning. See Section 4.2.2.

Shows the estimated means and standard errors for Myside Bias score and number of arguments.

| label | value |
|---|---|
| Myside Bias score Y-axis tick | 1.0 |
| Myside Bias score Y-axis tick | 2.0 |
| Myside Bias score Y-axis tick | 3.0 |
| Myside Bias score Y-axis tick | 4.0 |
| Myside Bias score Y-axis tick | 5.0 |
| Myside Bias score Y-axis tick | 6.0 |
| Myside Bias score Y-axis tick | 7.0 |
| Number of arguments Y-axis tick | 1.0 |
| Number of arguments Y-axis tick | 2.0 |
| Number of arguments Y-axis tick | 3.0 |
| Number of arguments Y-axis tick | 4.0 |
| Number of arguments Y-axis tick | 5.0 |
| Number of arguments Y-axis tick | 6.0 |
| Number of arguments Y-axis tick | 7.0 |

Numbers found on the page: 14/14.

### Figure 6 (p. 12) — Estimated means of Evaluation for all three components across conditions. Error bars represent standard errors. Dashed lines indicate the reference of NoLLM access.Sufficienttime generally improved Evaluation with modest differences between LLM access timings. The exception was Evaluation (trustworthiness), where ContinuousLLM access impaired it under Sufficienttime. See Section 4.4.

Charts displaying means for relevance, trustworthiness, and stance components of Evaluation.

| label | value |
|---|---|
| Y-axis tick | 20% |
| Y-axis tick | 30% |
| Y-axis tick | 40% |
| Y-axis tick | 50% |
| Y-axis tick | 60% |
| Y-axis tick | 70% |

Numbers found on the page: 6/6.

### Figure 7 (p. 13) — Overlap between participant arguments and LLM responses across conditions. Striped bars indicate overlapping arguments; solid bars indicate unique (non-overlapping) arguments. Error bars represent standard errors. FromInsufficientto Sufficienttime, participants working independently first ( Lateand NoLLM access) developed notable more unique arguments, while those having LLM access from the start ( Earlyand ContinuousLLM access) did not.

Values printed above individual bar components showing average overlapping and unique arguments per condition.

| label | value |
|---|---|
| Y-axis tick | 0 |
| Y-axis tick | 2 |
| Y-axis tick | 4 |
| Y-axis tick | 6 |
| Overlapping arguments with the LLM (Early, Insufficient) | 1.1 |
| Overlapping arguments with the LLM (Early, Sufficient) | 2.6 |
| Overlapping arguments with the LLM (Continuous, Insufficient) | 1.7 |
| Overlapping arguments with the LLM (Continuous, Sufficient) | 2.8 |
| Overlapping arguments with the LLM (Late, Insufficient) | 1.5 |
| Overlapping arguments with the LLM (Late, Sufficient) | 1.8 |
| Unique arguments (Early, Insufficient) | 2.5 |
| Unique arguments (Early, Sufficient) | 1.9 |
| Unique arguments (Continuous, Insufficient) | 0.8 |
| Unique arguments (Continuous, Sufficient) | 1.8 |
| Unique arguments (Late, Insufficient) | 1.6 |
| Unique arguments (Late, Sufficient) | 3.6 |
| Unique arguments (No LLM, Insufficient) | 3 |
| Unique arguments (No LLM, Sufficient) | 5.1 |

Numbers found on the page: 18/18.

### Figure 8 (p. 15) — Number of unique documents participants viewed before and during writing across conditions. Error bars represent standard errors. FromInsufficienttoSufficienttime, document viewing increased during writing for Lateand NoLLM access, indicating iteration. This trend was modest for Earlyand ContinuousLLM access.

Bar chart with ticks mapping to document viewing counts.

| label | value |
|---|---|
| Y-axis tick | 0 |
| Y-axis tick | 2 |
| Y-axis tick | 4 |
| Y-axis tick | 6 |

Numbers found on the page: 4/4.

### Figure 9 (p. 18) — High-level findings across the two-dimensional time constraints framework. White cells show critical thinking task performance as reflected in Essay performance including Essay score and Myside Bias score. Gray cells show common task approaches. Text weight indicates performance level: bold for high, semi-bold for moderate, and regular for low.

Visual framework diagram outlining outcomes but presenting no outcome numbers directly on it.

### Figure 10 (p. 21) — Self-assessed critical thinking ratings (mean ± SD) across conditions.

Bar charts depicting self-assessment components.

| label | value |
|---|---|
| Rating X-axis tick | 0 |
| Rating X-axis tick | 1 |
| Rating X-axis tick | 2 |
| Rating X-axis tick | 3 |
| Rating X-axis tick | 4 |
| Rating X-axis tick | 5 |
| Rating X-axis tick | 6 |
| Rating X-axis tick | 7 |
| Total Rating X-axis tick | 0 |
| Total Rating X-axis tick | 10 |
| Total Rating X-axis tick | 20 |
| Total Rating X-axis tick | 30 |
| Total Rating X-axis tick | 40 |

Numbers found on the page: 13/13.

### Numbers stated in the text

- p. 2 ✓ “To answer these questions, we conducted a preregistered1 4 × 2 between-subjects experiment ( 𝑛= 393).” — Experimental design dimensions and sample size.
- p. 4 ✓ “Pilot 1 (𝑛= 60) randomly assigned participants to have LLM access throughout the task or no LLM access, without time constraints, testing the study interface and procedure.” — Pilot 1 sample size and design.
- p. 4 ✓ “Pilots 2 (𝑛= 40), 3 (𝑛= 80), and 4 (𝑛= 160) progressively scaled up on the full factorial design, with half of participants underInsufficientand half underSufficienttime availability, randomly assigned to one of four LLM access timings.” — Sample sizes and study designs for Pilots 2, 3, and 4.
- p. 4 ✓ “For time availability, we established two levels:Insufficient(10 minutes) andSufficient(30 minutes).” — Time constraints used in the study.
- p. 4 ✓ “Pilot 1 participants without any time constraints averaged 20 minutes to complete the task.” — Average task completion time for unconstrained pilot participants.
- p. 6 ✓ “Each correctly summarized document received 1 point, partially correct summaries received 0.5 points, and incorrect or missing summaries received 0 points.” — Scoring scheme for Recall performance.
- p. 6 ✓ “Correct ratings received 1 point, while incorrect ratings, “I don’t know” or “I didn’t read this” received 0 points.” — Scoring scheme for Evaluation performance.
- p. 7 ✓ “Correct judgments received 1 point, while incorrect judgments or “I don’t know” received 0 points.” — Scoring scheme for Comprehension.
- p. 7 ✓ “For the preregistered experiment, we recruited 400 participants from Prolific.” — Initial sample size recruited.
- p. 7 ✓ “We had 393 participants in all after excluding those who refreshed the web interface during the study.” — Final sample size after exclusion.
- p. 7 ✓ “Our experiment yielded 51 with NoLLM access, 50 with ContinuousLLM access, 39 with EarlyLLM access, and 50 with LateLLM access underInsufficienttime availability; 52 with NoLLM access, 52 with ContinuousLLM access, 51 with EarlyLLM access, and 48 with LateLLM access underSufficienttime availability.” — Participant counts across the experimental conditions.
- p. 7 ✓ “Sample sizes were balanced across LLM access timing conditions (𝜒 2 (3)= 1.07, 𝑝=0.79) and time availability conditions (𝜒 2 (1)=0.43,𝑝=0.51).” — Chi-square tests evaluating condition balance.
- p. 7 ✓ “ForInsufficienttime availability, the overall study took around 20 minutes to complete, and each participant was paid $4.” — Study duration and compensation for Insufficient time condition.
- p. 7 ✓ “ForSufficienttime availability, the overall study took around 40 minutes to complete, and each participant was paid $8.” — Study duration and compensation for Sufficient time condition.
- p. 7 ✓ “Participants had a 100% approval rate on Prolific, were based in the US, and fluent in English.” — Participant recruitment criteria on Prolific.
- p. 8 ✓ “For participants’ essays, the correlation coefficient ICC(2,1) values ranged from 0.70 to 0.82 for count-based score components, all above the recommended threshold of 0.70 [ 26, 30]; for binary identification of each valid argument’s presence, percentage agreement averaged 94.7% with mean Cohen’s 𝜅 of 0.76.” — Inter-rater reliability of Essay performance grading.
- p. 8 ✓ “Reliability was similarly strong: ICC(2,1) values ranged from 0.78 to 0.84, with 95.5% agreement and mean Cohen’s 𝜅 of 0.81 for binary identification.” — Inter-rater reliability of arguments extracted from LLM responses.
- p. 8 ✓ “For the Essay score, the ANCOVA analysis revealed a significant interaction between LLM access timing and time availability ( 𝐹( 3, 381)= 6.39, 𝑝< 0.001) and a main effect of time availability (𝐹( 1, 381)= 54.78, 𝑝< 0.001), indicating that the effects of LLM access timing depended on time availability.” — ANCOVA results for the Essay score.
- p. 8 ✓ “Table 3 shows the trend that, when time availability wasInsufficient, Earlyaccess yielded the highest Essay score (𝑀= 3.80), followed by ContinuousLLM access (𝑀= 3.49), NoLLM access ( 𝑀= 2.75), and LateLLM access showing the poorest (𝑀= 1.86).” — Mean Essay scores for each LLM access timing under Insufficient time.
- p. 8 ✓ “Post-hoc analysis showed significant advantages for having Earlyover LateLLM access ( 𝑝< 0.01), and having Continuousover LateLLM access (𝑝<0.05).” — Post-hoc significance for Early and Continuous versus Late LLM access.
- p. 9 ✓ “Table 4 shows the trend that, withSufficient time availability, Late( 𝑀= 5.77) and NoLLM access ( 𝑀= 5.76) exhibited higher Essay score than Continuous( 𝑀= 4.71) and Early LLM access (𝑀=4.51).” — Mean Essay scores for each LLM access timing under Sufficient time.
- p. 9 ✓ “For those having Lateand NoLLM access, the benefit ofSufficienttime overInsufficienttime was substantially larger (Late: 3.91 points, 𝑝< 0.001and No: 3.01 points, 𝑝< 0.001), suggesting that working independently first allows participants to benefit from more time for deliberation.” — Improvement in Essay score for Late and No LLM access conditions with Sufficient time.
- p. 9 ✓ “For participants having ContinuousLLM access, the benefit ofSufficient time overInsufficienttime was significant but modest (1.22 points, 𝑝< 0.05).” — Improvement in Essay score for Continuous LLM access with Sufficient time.
- p. 10 ✓ “The ANCOVA analysis revealed significant main effects of time availability (𝐹( 1, 381)= 36.52, 𝑝< 0.001) and LLM access timing (𝐹( 3, 381)= 3.58, 𝑝< 0.05), with a marginal interaction (𝐹(3,381)=2.55,𝑝<0.1).” — ANCOVA results for Myside Bias score.
- p. 10 ✓ “UnderSufficienttime (Table 4 and Figure 5), participants having Lateand NoLLM access produced similar numbers of arguments (𝑀= 5.25and 𝑀= 5.12), yet the former (𝑀=3.42) showed significantly lower Myside Bias than the latter (𝑀= 4.41; 𝑝< 0.05).” — Mean arguments and Myside Bias scores for Late and No LLM access under Sufficient time.
- p. 10 ✓ “UnderInsufficienttime (Table 3 and Figure 5), participants having LateLLM access ( 𝑀= 2.03) exhibited lower Myside Bias than those having EarlyLLM access Myside Bias ( 𝑀= 3.13; 𝑝< 0.05), but this mirrors argument quantity: participants having LateLLM access ( 𝑀= 2.58) produced fewer arguments than those having EarlyLLM access ( 𝑀= 3.72; 𝑝<0.05).” — Mean arguments and Myside Bias scores for Late and Early LLM access under Insufficient time.
- p. 11 ✓ “For the effects of time availability, participants with NoLLM access showed a 1.92-point increase in Myside Bias fromInsufficienttoSufficienttime, suggesting that long-term independent thinking can entrench one-sided reasoning.” — Increase in Myside Bias for No LLM access from Insufficient to Sufficient time.
- p. 11 ✓ “While participants having Late LLM access showed a 1.39-point increase fromInsufficienttoSufficienttime, they exhibited significantly less Myside Bias than those having NoLLM access ( 𝑝< 0.05).” — Increase in Myside Bias for Late LLM access from Insufficient to Sufficient time.
- p. 11 ✓ “In contrast, underSufficienttime, participants having Early( 𝑀= 3.79) and ContinuousLLM access ( 𝑀= 3.34) showed lower Myside Bias than those having NoLLM access, but produced the fewest arguments (Table 4 and Figure 5).” — Myside Bias scores for Early and Continuous LLM access under Sufficient time.
- p. 11 ✓ “The ANCOVA analysis revealed significant main effects of LLM access timing ( 𝐹( 3, 380)= 2.79, 𝑝< 0.05) and time availability (𝐹( 1, 380)= 9.07, 𝑝< 0.01), indicating that both factors influenced participants’ Recall performance during the task.” — ANCOVA results for Recall performance.
- p. 11 ✓ “Table 4 shows that, in Recall score, participants having Early( 𝑀= 2.23) and ContinuousLLM access ( 𝑀= 2.03) scored lower than those having NoLLM access ( 𝑀= 2.99; 𝑝< 0.1and 𝑝< 0.05respectively).” — Mean Recall scores for Early, Continuous, and No LLM access under Sufficient time.
- p. 11 ✓ “Meanwhile, participants having LateLLM access (𝑀= 2.56) scored between these extremes.” — Mean Recall score for Late LLM access under Sufficient time.
- p. 11 ✓ “Participants having NoLLM access showed significant improvement in Recall score fromInsufficient toSufficienttime (a 42% increase; 𝑝< 0.01).” — Improvement in Recall for No LLM access with Sufficient time.
- p. 11 ✓ “Similarly, those having LateLLM access improved substantially fromInsufficientto Sufficienttime (a 32% increase; 𝑝< 0.01).” — Improvement in Recall for Late LLM access with Sufficient time.
- p. 11 ✓ “The ANCOVA analysis showed that time availability significantly affected overall Evaluation performance (𝐹( 1, 381)= 23.29, 𝑝< 0.001) and each component (relevance: 𝐹( 1, 381)= 19.62, 𝑝< 0.001; trustworthiness: 𝐹( 1, 381)= 12.40, 𝑝< 0.001; stance: 𝐹( 1, 381)= 13.00, 𝑝< 0.001).” — ANCOVA results for Evaluation components regarding time availability.
- p. 11 ✓ “On the other hand, LLM access timing only affected the trustworthiness component (𝐹( 3, 381)= 4.34, 𝑝< 0.01).” — ANCOVA result for LLM access timing on Evaluation trustworthiness component.
- p. 12 ✓ “In pairwise comparisons, underSufficienttime, for Evaluation (trustworthiness), participants having ContinuousLLM access (𝑀= 34.0%) performed significantly worse than those having No LLM access (𝑀= 44.3%; 𝑝< 0.05), with Early( 𝑀= 37.7%) and Late LLM access (𝑀= 39.0%) falling in between.” — Mean trustworthiness Evaluation scores comparing access timings under Sufficient time.
- p. 12 ✓ “The ANCOVA analysis revealed a significant main effect of time availability (𝐹( 1, 381)= 11.11, 𝑝< 0.001), with no significant effect of LLM access timing or interaction.” — ANCOVA results for Comprehension performance.
- p. 12 ✓ “Table 5 shows that direct copying was rare across all conditions, but textual overlap was common (64–94% of participants with LLM access), suggesting that participants might not directly copy from but have been influenced by LLM responses.” — Prevalence of textual overlap between participants' essays and LLM responses.
- p. 13 ✓ “Participants having LLM access from the start (Earlyand ContinuousLLM access) were exposed to more valid arguments on average in the LLM responses than those having LateLLM access, under bothInsufficient( Early: 2.72; Continuous: 3.52; Late: 2.28) andSufficienttime ( Early: 4.16; Continuous: 6.73; Late: 3.65).” — Average number of valid arguments generated by the LLM per condition.
- p. 13 ✓ “A notable pattern emerged (Figure 7): for participants having LLM access from the start, their unique arguments showed negligible increase fromInsufficienttoSufficienttime ( Early: 0.28; Continuous: 0.07).” — Increase in unique arguments from Insufficient to Sufficient time for Early and Continuous access.
- p. 14 ✓ “Zhi et al. first developed more unique arguments fromInsufficienttoSufficienttime ( Late: 1.80; No: 2.10” — Increase in unique arguments from Insufficient to Sufficient time for independent first participants.
- p. 14 ✓ “UnderInsufficienttime, participants made modest revisions by adding only 0.68 arguments on average during the late LLM access period, suggesting that the LLM access might arrive too late to help.” — Average arguments added during late LLM access period under Insufficient time.
- p. 14 ✓ “Of the 48 participants in this condition, 15 reduced their Myside Bias during the late LLM access period.” — Count of participants with Late LLM access under Sufficient time who reduced their Myside Bias.
- p. 14 ✓ “Notably, 8 who initially presented only con arguments added an average of 2.22 pro arguments that also appeared in the LLM responses.” — Average pro arguments added by initially con-sided participants after LLM access.
- p. 14 ✓ “for example, participants having ContinuousLLM access checked fewer documents (2.42 on average) during writing compared to participants having NoLLM access (3.63 on average).” — Average documents viewed during writing for Continuous versus No LLM access.
- p. 14 ✓ “underInsufficienttime, participants having EarlyLLM access primarily used the LLM access for document summarization (35.9%) while those having LateLLM access often couldn’t effectively use the LLM access (38.0%);” — Primary task approaches for Early and Late LLM access under Insufficient time.
- p. 14 ✓ “underSufficienttime, participants having Late LLM access employed the LLM access for confidence and reassurance (31.3%; Section 5.4).” — Primary task approach for Late LLM access under Sufficient time.
- p. 21 ✓ “Mann-Whitney U tests with Holm-Bonferroni correction revealed significant differences only for time availability: participants underSufficienttime rated higher on interpretation (𝑈= 11234, 𝑝.𝑎𝑑 𝑗= 0.009), analysis (𝑈= 11308, 𝑝.𝑎𝑑 𝑗= 0.011), and total score ( 𝑈= 11559, 𝑝.𝑎𝑑 𝑗= 0.027).” — Significant differences in self-assessed critical thinking components for time availability.

## c. The estimates mapped to the estimands

### e1 — In Critical thinking performance assessment task, Early LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1_1 | main | Table 3, col EarlyLLM access, row Essay score | Estimated means |  | 2.75 |  |  | 3.8 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “3.80 (0.47)” | p. 8 ✓ “Table 3 shows the trend that, when time availability was Insufficient, Early access yielded the highest Essay score (M = 3.80), followed by Continuous LLM access (M = 3.49), No LLM access (M = 2.75), and Late LLM access showing the poorest (M = 1.86).” |

*Why est_e1_1 is the main estimate:* Main table result for this comparison.

### e2 — In Critical thinking performance assessment task, Continuous LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2_1 | main | Table 3, col ContinuousLLM access, row Essay score | Estimated means |  | 2.75 |  |  | 3.49 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “3.49 (0.41)” | p. 8 ✓ “Table 3 shows the trend that, when time availability was Insufficient, Early access yielded the highest Essay score (M = 3.80), followed by Continuous LLM access (M = 3.49), No LLM access (M = 2.75), and Late LLM access showing the poorest (M = 1.86).” |

*Why est_e2_1 is the main estimate:* Main table result for this comparison.

### e3 — In Critical thinking performance assessment task, Late LLM access, Insufficient time versus No LLM access, Insufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3_1 | main | Table 3, col LateLLM access, row Essay score | Estimated means |  | 2.75 |  |  | 1.86 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “1.86 (0.41)” | p. 8 ✓ “Table 3 shows the trend that, when time availability was Insufficient, Early access yielded the highest Essay score (M = 3.80), followed by Continuous LLM access (M = 3.49), No LLM access (M = 2.75), and Late LLM access showing the poorest (M = 1.86).” |

*Why est_e3_1 is the main estimate:* Main table result for this comparison.

### e4 — In Critical thinking performance assessment task, Early LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4_1 | main | Table 4, col EarlyLLM access, row Essay score | Estimated means |  | 5.76 |  |  | 4.51 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “4.51 (0.41)” | p. 9 ✓ “Table 4 shows the trend that, with Sufficient time availability, Late (M = 5.77) and No LLM access (M = 5.76) exhibited higher Essay score than Continuous (M = 4.71) and Early LLM access (M = 4.51).” |

*Why est_e4_1 is the main estimate:* Main table result for this comparison.

### e5 — In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5_1 | main | Table 4, col ContinuousLLM access, row Essay score | Estimated means |  | 5.76 |  |  | 4.71 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “4.71 (0.41)” | p. 9 ✓ “Table 4 shows the trend that, with Sufficient time availability, Late (M = 5.77) and No LLM access (M = 5.76) exhibited higher Essay score than Continuous (M = 4.71) and Early LLM access (M = 4.51).” |

*Why est_e5_1 is the main estimate:* Main table result for this comparison.

### e6 — In Critical thinking performance assessment task, Late LLM access, Sufficient time versus No LLM access, Sufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6_1 | main | Table 4, col LateLLM access, row Essay score | Estimated means |  | 5.76 |  |  | 5.77 |  |  |  |  | mean_difference | points |  |  |  |  |  |  | p. 10 ✓ “5.77 (0.42)” | p. 9 ✓ “Table 4 shows the trend that, with Sufficient time availability, Late (M = 5.77) and No LLM access (M = 5.76) exhibited higher Essay score than Continuous (M = 4.71) and Early LLM access (M = 4.51).” |

*Why est_e6_1 is the main estimate:* Main table result for this comparison.

### e7 — In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7_1 | main | text | Difference in means reported in text |  |  |  |  |  |  |  | 3.01 points | 3.01 | mean_difference | points |  |  |  | < 0.001 |  |  | p. 9 ✓ “For those having Late and No LLM access, the benefit of Sufficient time over Insufficient time was substantially larger (Late: 3.91 points, p < 0.001 and No: 3.01 points, p < 0.001), suggesting that working independently first allows participants to benefit from more time for deliberation.” |  |

*Why est_e7_1 is the main estimate:* Single reported result for this contrast in the text.

### e8 — In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus Continuous LLM access, Insufficient time on Essay score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8_1 | main | text | Difference in means reported in text |  |  |  |  |  |  |  | 1.22 points | 1.22 | mean_difference | points |  |  |  | < 0.05 |  |  | p. 9 ✓ “For participants having Continuous LLM access, the benefit of Sufficient time over Insufficient time was significant but modest (1.22 points, p < 0.05).” |  |

*Why est_e8_1 is the main estimate:* Single reported result for this contrast in the text.

### e9 — In Critical thinking performance assessment task, Early LLM access, Insufficient time versus Late LLM access, Insufficient time on Myside Bias score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9_1 | main | Table 3, col Post-hoc analysis, row Myside Bias score | Post-hoc pairwise comparison |  | 2.03 |  |  | 3.13 |  |  | Early> LateLLM access (*) |  | mean_difference | points |  |  |  | < 0.05 |  |  | p. 10 ✓ “Early> LateLLM access (*)” | p. 10 ✓ “Under Insufficient time (Table 3 and Figure 5), participants having Late LLM access (M = 2.03) exhibited lower Myside Bias than those having Early LLM access Myside Bias (M = 3.13; p < 0.05)” |

*Why est_e9_1 is the main estimate:* Main table result for this comparison.

### e10 — In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Myside Bias score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10_1 | main | Table 4, col Post-hoc analysis, row Myside Bias score | Post-hoc pairwise comparison |  | 4.41 |  |  | 3.34 |  |  | Continuous< NoLLM access (*) |  | mean_difference | points |  |  |  | < 0.05 |  |  | p. 10 ✓ “Continuous< NoLLM access (*)” | p. 11 ✓ “In contrast, under Sufficient time, participants having Early (M = 3.79) and Continuous LLM access (M = 3.34) showed lower Myside Bias than those having No LLM access” |

*Why est_e10_1 is the main estimate:* Main table result for this comparison.

### e11 — In Critical thinking performance assessment task, Late LLM access, Sufficient time versus No LLM access, Sufficient time on Myside Bias score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11_1 | main | Table 4, col Post-hoc analysis, row Myside Bias score | Post-hoc pairwise comparison |  | 4.41 |  |  | 3.42 |  |  | Late< NoLLM access (*) |  | mean_difference | points |  |  |  | < 0.05 |  |  | p. 10 ✓ “Late< NoLLM access (*)” | p. 10 ✓ “Under Sufficient time (Table 4 and Figure 5), participants having Late and No LLM access produced similar numbers of arguments (M = 5.25 and M = 5.12), yet the former (M = 3.42) showed significantly lower Myside Bias than the latter (M = 4.41; p < 0.05).” |

*Why est_e11_1 is the main estimate:* Main table result for this comparison.

### e12 — In Critical thinking performance assessment task, Early LLM access, Sufficient time versus No LLM access, Sufficient time on Recall score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12_1 | main | Table 4, col Post-hoc analysis, row Recall score | Post-hoc pairwise comparison |  | 2.99 |  |  | 2.23 |  |  | Early< NoLLM access (+) |  | mean_difference | points |  |  |  | < 0.1 |  |  | p. 10 ✓ “Early< NoLLM access (+)” | p. 11 ✓ “Table 4 shows that, in Recall score, participants having Early (M = 2.23) and Continuous LLM access (M = 2.03) scored lower than those having No LLM access (M = 2.99; p < 0.1 and p < 0.05 respectively).” |

*Why est_e12_1 is the main estimate:* Main table result for this comparison.

### e13 — In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Recall score.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13_1 | main | text | Difference in means reported in text |  |  |  |  |  |  |  | 42% | 42.0 | percent_change | percent |  |  |  | < 0.01 |  |  | p. 11 ✓ “Participants having No LLM access showed significant improvement in Recall score from Insufficient to Sufficient time (a 42% increase; p < 0.01).” |  |

*Why est_e13_1 is the main estimate:* Single reported result for this contrast in the text.

### e14 — In Critical thinking performance assessment task, Continuous LLM access, Sufficient time versus No LLM access, Sufficient time on Evaluation (trustworthiness).

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14_1 | main | Table 4, col Post-hoc analysis, row Evaluation (trustworthiness) | Post-hoc pairwise comparison |  | 44.3 |  |  | 34.0 |  |  | Continuous< NoLLM access (*) |  | mean_difference | percent |  |  |  | < 0.05 |  |  | p. 10 ✓ “Continuous< NoLLM access (*)” | p. 12 ✓ “In pairwise comparisons, under Sufficient time, for Evaluation (trustworthiness), participants having Continuous LLM access (M = 34.0%) performed significantly worse than those having No LLM access (M = 44.3%; p < 0.05), with Early (M = 37.7%) and Late LLM access (M = 39.0%) falling in between.” |

*Why est_e14_1 is the main estimate:* Main table result for this comparison.

### e15 — In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Comprehension.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15_1 | main | text | Difference in means reported in text |  |  |  |  |  |  |  |  |  | mean_difference | percent |  |  |  | < 0.05 |  |  | p. 12 ✓ “The benefit of having more task time was significant for participants having Continuous (p < 0.01) and No LLM access (p < 0.05; Figure 4d).” |  |

*Why est_e15_1 is the main estimate:* Single reported result for this contrast in the text.

### e16 — In Critical thinking performance assessment task, No LLM access, Sufficient time versus No LLM access, Insufficient time on Unique arguments.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16_1 | main | text | Difference in means reported in text |  |  |  |  |  |  |  |  | 2.1 | mean_difference | arguments |  |  |  |  |  |  | p. 14 ✓ “Zhi et al. first developed more unique arguments from Insufficient to Sufficient time (Late: 1.80; No: 2.10” |  |

*Why est_e16_1 is the main estimate:* Single reported result for this contrast in the text.

### Effect estimates in the exhibits that belong to no estimand

- Table 3, row Essay score, column Post-hoc analysis: Continuous LLM access vs Late LLM access under Insufficient time on Essay score
- Table 3, row Number of arguments, column Post-hoc analysis: Early LLM access vs Late LLM access under Insufficient time on Number of arguments
- Table 4, row Recall score, column Post-hoc analysis: Continuous LLM access vs No LLM access under Sufficient time on Recall score
- text, page 9: Late LLM access, Sufficient vs Insufficient time on Essay score (3.91 points)
- text, page 11: Late LLM access, Sufficient vs Insufficient time on Recall score (32% increase)
- text, page 14: Late LLM access, Sufficient vs Insufficient time on Unique arguments (1.80)
- text, page 13: Early LLM access, Sufficient vs Insufficient time on Unique arguments (0.28)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "online_rct" (p. 2 ✓) |
| identification_strategy | "random_assignment" (p. 2 ✓) |
| experimental_design | "across_person" (p. 2 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["experimental_data"] (p. 2 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 393 (p. 7 ✓) |
| preregistered | "yes" (p. 2 ✓) |
| preregistration_id | "https://aspredicted.org/q6yh-mrqg.pdf" (p. 2 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 7 ✓) |
| focus_topic | "other" [proposed: critical thinking task performance] (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Critical thinking performance assessment task" |
| task_label | "analytical_problem_solving" (p. 2 ✓) |
| soc_major_group | "11" (p. 5 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 4 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No LLM access, Insufficient time" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 51 (p. 7 ✓) |
| arm_description | "No LLM access under Insufficient time availability (10 minutes)." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Early LLM access, Insufficient time" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 39 (p. 7 ✓) |
| arm_description | "Early LLM access (first third of task time) under Insufficient time availability (10 minutes)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Continuous LLM access, Insufficient time" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 50 (p. 7 ✓) |
| arm_description | "Continuous LLM access (throughout the task) under Insufficient time availability (10 minutes)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Late LLM access, Insufficient time" |
| is_baseline | true |
| control_type | "other_ai" (p. 4 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 50 (p. 7 ✓) |
| arm_description | "Late LLM access (final third of task time) under Insufficient time availability (10 minutes)." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "No LLM access, Sufficient time" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 7 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 52 (p. 7 ✓) |
| arm_description | "No LLM access under Sufficient time availability (30 minutes)." (p. 7 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 2 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Early LLM access, Sufficient time" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 51 (p. 7 ✓) |
| arm_description | "Early LLM access (first third of task time) under Sufficient time availability (30 minutes)." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C4**

| field | value |
|---|---|
| arm_id | "C4" |
| arm_label | "Continuous LLM access, Sufficient time" |
| is_baseline | true |
| control_type | "other_ai" (p. 1 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 52 (p. 7 ✓) |
| arm_description | "Continuous LLM access (throughout the task) under Sufficient time availability (30 minutes)." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Late LLM access, Sufficient time" |
| is_baseline | false |
| control_type | null (p. 1 ✓) |
| sample_population | "participants from Prolific" (p. 7 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 7 ✓) |
| sample_expertise | "novice" (p. 4 ✓) |
| sample_representativeness | "non_representative_sample" (p. 7 ✓) |
| countries | ["United States"] (p. 7 ✓) |
| n_arm | 48 (p. 7 ✓) |
| arm_description | "Late LLM access (final third of task time) under Sufficient time availability (30 minutes)." (p. 1 ✓) |
| arm_notes | null |
| ai_model | "OpenAI's GPT-4o" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

## The assembled record and its checks

1 task(s), 8 arm(s), 26 result row(s) (10 reference-arm rows, 26 marked main). Quotes found: 158/158.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Essay score | full sample |  | reference | ✓ |  | 2.75 |  |  |  |  | Table 3, col EarlyLLM access, row Essay score |
| T1 | T1 | C | Essay score | full sample |  | main | ✓ |  | 3.8 |  |  |  |  | Table 3, col EarlyLLM access, row Essay score |
| T1 | T2 | C | Essay score | full sample |  | main | ✓ |  | 3.49 |  |  |  |  | Table 3, col ContinuousLLM access, row Essay score |
| T1 | C2 | C | Essay score | full sample |  | main | ✓ |  | 1.86 |  |  |  |  | Table 3, col LateLLM access, row Essay score |
| T1 | C3 |  | Essay score | full sample |  | reference | ✓ |  | 5.76 |  |  |  |  | Table 4, col EarlyLLM access, row Essay score |
| T1 | T3 | C3 | Essay score | full sample |  | main | ✓ |  | 4.51 |  |  |  |  | Table 4, col EarlyLLM access, row Essay score |
| T1 | C4 | C3 | Essay score | full sample |  | main | ✓ |  | 4.71 |  |  |  |  | Table 4, col ContinuousLLM access, row Essay score |
| T1 | T4 | C3 | Essay score | full sample |  | main | ✓ |  | 5.77 |  |  |  |  | Table 4, col LateLLM access, row Essay score |
| T1 | C3 | C | Essay score | full sample |  | main | ✓ |  |  |  | 3.01 points |  | < 0.001 | text |
| T1 | T2 |  | Essay score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C4 | T2 | Essay score | full sample |  | main | ✓ |  |  |  | 1.22 points |  | < 0.05 | text |
| T1 | C2 |  | Myside Bias score | full sample |  | reference | ✓ |  | 2.03 |  |  |  |  | Table 3, col Post-hoc analysis, row Myside Bias score |
| T1 | T1 | C2 | Myside Bias score | full sample |  | main | ✓ |  | 3.13 |  | Early> LateLLM access (*) |  | < 0.05 | Table 3, col Post-hoc analysis, row Myside Bias score |
| T1 | C3 |  | Myside Bias score | full sample |  | reference | ✓ |  | 4.41 |  |  |  |  | Table 4, col Post-hoc analysis, row Myside Bias score |
| T1 | C4 | C3 | Myside Bias score | full sample |  | main | ✓ |  | 3.34 |  | Continuous< NoLLM access (*) |  | < 0.05 | Table 4, col Post-hoc analysis, row Myside Bias score |
| T1 | T4 | C3 | Myside Bias score | full sample |  | main | ✓ |  | 3.42 |  | Late< NoLLM access (*) |  | < 0.05 | Table 4, col Post-hoc analysis, row Myside Bias score |
| T1 | C3 |  | Recall score | full sample |  | reference | ✓ |  | 2.99 |  |  |  |  | Table 4, col Post-hoc analysis, row Recall score |
| T1 | T3 | C3 | Recall score | full sample |  | main | ✓ |  | 2.23 |  | Early< NoLLM access (+) |  | < 0.1 | Table 4, col Post-hoc analysis, row Recall score |
| T1 | C |  | Recall score | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C3 | C | Recall score | full sample |  | main | ✓ |  |  |  | 42% |  | < 0.01 | text |
| T1 | C3 |  | Evaluation (trustworthiness) | full sample |  | reference | ✓ |  | 44.3 |  |  |  |  | Table 4, col Post-hoc analysis, row Evaluation (trustworthiness) |
| T1 | C4 | C3 | Evaluation (trustworthiness) | full sample |  | main | ✓ |  | 34.0 |  | Continuous< NoLLM access (*) |  | < 0.05 | Table 4, col Post-hoc analysis, row Evaluation (trustworthiness) |
| T1 | C |  | Comprehension | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C3 | C | Comprehension | full sample |  | main | ✓ |  |  |  |  |  | < 0.05 | text |
| T1 | C |  | Unique arguments | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | C3 | C | Unique arguments | full sample |  | main | ✓ |  |  |  |  |  |  | text |

### Checks: 0 failing, 104 warnings

- **warn** `tasks[0].arms` several_baselines: 4 reference arms and rows compared with a non-reference arm: ['T2']
- **warn** `estimates[est_e1_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'EarlyLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e2_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'ContinuousLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e3_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'LateLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e4_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'EarlyLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e5_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'ContinuousLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e6_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'LateLLM access', 'row': 'Essay score', 'page': 10}
- **warn** `estimates[est_e9_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 3', 'panel': None, 'column': 'Post-hoc analysis', 'row': 'Myside Bias score', 'page': 10}
- **warn** `estimates[est_e10_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Post-hoc analysis', 'row': 'Myside Bias score', 'page': 10}
- **warn** `estimates[est_e11_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Post-hoc analysis', 'row': 'Myside Bias score', 'page': 10}
- **warn** `estimates[est_e12_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Post-hoc analysis', 'row': 'Recall score', 'page': 10}
- **warn** `estimates[est_e14_1]` source_row_unresolved: source row unresolved: {'exhibit': 'Table 4', 'panel': None, 'column': 'Post-hoc analysis', 'row': 'Evaluation (trustworthiness)', 'page': 10}
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C3 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C4 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C2 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C3 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o13
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T2 vs C4 on o7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on o9
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on o4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T3 vs C on o1
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 8 of 8; outcomes 18 of 18
- estimands: 16 in both runs, 0 only here, 0 only in r2
- estimates: 16 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 58/64
- design cells over 0 runs and the primary: 75 agree, 1 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.incentivized`: 'no' by 2 of 3 readings; also yes (1)
