# Split extraction, a trial — Effectiveness of LLM-based AI Assistance for small business productivity (ndcf0e9fb6e7)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 55,063 input and 63,109 output tokens, about $0.87. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Track and follow-up with new leads | Participants prioritized customers and composed a short email to one of the customers. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Track and follow-up with new leads. Users started with a spreadsheet prepopulated with a number of customers and some data about each.” |
| T2 | Organize receipts and invoices | Participants created a tracker for invoices and filled it with key details. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Organize receipts and invoices. Users were asked to create a tracker for invoices that could be found in their email inbox.” |
| T3 | Present business data | Participants reformatted a table in a slide deck and added an image. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Present business data. Users improved an existing slide deck by reformatting a table in the deck and adding an image.” |
| T4 | Research this prospect | Participants researched a company, took notes, and wrote a sales pitch. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Research this prospect. Users were given a real company name and asked to pitch this company to buy productivity software.” |
| T5 | Managing and facilitating meetings | Participants identified a party to follow up with from meeting minutes and wrote an email. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Managing and facilitating meetings. Users were given meeting minutes from an earnings call of a public company and asked to identify the right party to follow up with” |
| T6 | Save notes from communications with potential clients | Participants categorized feedback from emails and prioritized top follow-up actions. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Save notes from communications with potential clients. Users identified emails from clients that provided feedback.” |
| T7 | Overall productivity tasks | Pooled over T1, T2, T3, T4, T5, and T6. | Participants were recruited via the UserZoom and User Testing platforms (N = 320). | p. 5 ✓ “Participants completed three journeys, which were randomly selected from a full set of six. Each journey consisted of 2–3 tasks.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3, T4, T5, T6, T7 | yes | no_ai_concurrent | No-AI condition | Asked to abstain from using any AI tools | Participants were recruited via the UserZoom and User Testing platforms |  |  | p. 4 ✓ “In the no-AI condition they were asked to abstain from using any AI tools (including the workspace assistant, or another).” |
| T1 | T1, T2, T3, T4, T5, T6, T7 |  |  | AI condition | Access to Gemini in Workspace, told they can use AI if they find it helpful | Participants were recruited via the UserZoom and User Testing platforms |  |  | p. 4 ✓ “In the AI condition, users were told that they can use AI if they find it helpful and encouraged to use the workspace assistant.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Usage of AI | percent | up | behaviour |  | adoption_usage | worker | Independent raters assessed which AI tools the participant used from screen recordings | p. 6 ✓ “They also provided a reason for their rating and assessed which AI tools the participant used (if any).” |
| O2 | Time taken | seconds | down | performance | duration | productivity_time | worker | Collected via the software used to administer the experiment | p. 6 ✓ “At the completion of the journey, some measures were collected via the software used to administer the experiment (including time taken and clicks)” |
| O3 | Satisfaction with the output | points | up | subjective |  | secondary_outcome | worker | Self-reported measures collected at the completion of the journey | p. 6 ✓ “We identified three key metrics for productivity: 1) self-reported satisfaction with the output (referred to as satisfaction from here)” |
| O4 | Task completion | points | up | performance | pass_rate | productivity_quality | output | Independently rated by paid raters watching screen recordings of the participants' attempts | p. 6 ✓ “They assessed whether each participant completed the journey with full or partial success, according to pre-determined criteria for each journey” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E_Usage_Overall | T7 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  |  | In T_Overall, AI condition versus No-AI condition on Usage of AI. | p. 4 ✓ “Users were much more likely to use AI when encouraged. As instructed, not everyone used AI when encouraged (65 percent).” |
| E_Comp_SG1 | T7 | T1 vs C | O4 | lower skill vs higher skill |  | interaction |  |  | In T_Overall, AI condition versus No-AI condition on Task completion, for lower skill vs higher skill. | p. 7 ✓ “This means that people with higher completion rates had smaller benefits from AI, consistent with H2” |
| E_Time_SG1 | T7 | T1 vs C | O2 | lower skill vs higher skill |  | interaction |  |  | In T_Overall, AI condition versus No-AI condition on Time taken, for lower skill vs higher skill. | p. 7 ✓ “The effect of AI on time on task and satisfaction did not vary by skill level.” |
| E_Sat_SG1 | T7 | T1 vs C | O3 | lower skill vs higher skill |  | interaction |  |  | In T_Overall, AI condition versus No-AI condition on Satisfaction with the output, for lower skill vs higher skill. | p. 7 ✓ “The effect of AI on time on task and satisfaction did not vary by skill level.” |
| E_Sat_SG2 | T7 | T1 vs C | O3 | lower baseline satisfaction vs higher baseline satisfaction |  | interaction |  |  | In T_Overall, AI condition versus No-AI condition on Satisfaction with the output, for lower baseline satisfaction vs higher baseline satisfaction. | p. 7 ✓ “Participants with higher satisfaction (p > .10), and lower time on task (p >.10) enjoyed the same benefits of AI as those who liked their output less and spent longer on the task respectively.” |
| E_Time_SG3 | T7 | T1 vs C | O2 | slower vs faster workers |  | interaction |  |  | In T_Overall, AI condition versus No-AI condition on Time taken, for slower vs faster workers. | p. 7 ✓ “Participants with higher satisfaction (p > .10), and lower time on task (p >.10) enjoyed the same benefits of AI as those who liked their output less and spent longer on the task respectively.” |
| E_T1_Time | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T1_Sat | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T1, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T1_Comp | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T1, AI condition versus No-AI condition on Task completion. | p. 8 ✓ “The Gemini assistant did not provide measurable productivity bene ts in other tasks including producing small amounts of text (like a short email note or listing top follow up” |
| E_T2_Time | T2 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T2, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T2_Sat | T2 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T2, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T2_Comp | T2 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T2, AI condition versus No-AI condition on Task completion. | p. 8 ✓ “The Gemini assistant did not provide measurable productivity bene ts in other tasks including producing small amounts of text (like a short email note or listing top follow up” |
| E_T3_Time | T3 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T3, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T3_Sat | T3 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T3, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T3_Comp | T3 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T3, AI condition versus No-AI condition on Task completion. | p. 8 ✓ “The Gemini assistant did not provide measurable productivity bene ts in other tasks including producing small amounts of text (like a short email note or listing top follow up” |
| E_T4_Time | T4 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T4, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We found an effect of condition on satisfaction and time on task in the two journeys that included text-heavy tasks” |
| E_T4_Sat | T4 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T4, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We found an effect of condition on satisfaction and time on task in the two journeys that included text-heavy tasks” |
| E_T4_Comp | T4 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T4, AI condition versus No-AI condition on Task completion. | p. 7 ✓ “we found an effect for the text-heavy task of writing a sales pitch within the Research this prospect journey (0.25 points higher, t = 2.9).” |
| E_T5_Time | T5 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T5, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We found an effect of condition on satisfaction and time on task in the two journeys that included text-heavy tasks” |
| E_T5_Sat | T5 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T5, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We found an effect of condition on satisfaction and time on task in the two journeys that included text-heavy tasks” |
| E_T5_Comp | T5 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T5, AI condition versus No-AI condition on Task completion. | p. 8 ✓ “The Gemini assistant did not provide measurable productivity bene ts in other tasks including producing small amounts of text (like a short email note or listing top follow up” |
| E_T6_Time | T6 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 1 | In T6, AI condition versus No-AI condition on Time taken. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T6_Sat | T6 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 1 | In T6, AI condition versus No-AI condition on Satisfaction with the output. | p. 7 ✓ “We did not find significant effects of condition on satisfaction or time on task in the other four journeys.” |
| E_T6_Comp | T6 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 1, Figure 2 | In T6, AI condition versus No-AI condition on Task completion. | p. 8 ✓ “The Gemini assistant did not provide measurable productivity bene ts in other tasks including producing small amounts of text (like a short email note or listing top follow up” |

## b. The exhibits as printed

### Figure 1 (p. 11) — Typical starting display for a task

A screenshot or diagram of a starting display, with no numbers reporting effect sizes or arms.

### Figure 2 (p. 12) — Participants appeared to use AI in the tasks most in the tasks where it was most helpful. On the X-axis, we show the proportion of participants using AI when encouraged to do so. On the Y-axis, we show the difference in task completion between the AI condition and non-AI condition.

A chart describing AI usage proportion and task completion difference, with no explicit numbers printed in the text representation.

### Numbers stated in the text

- p. 3 ✓ “According to the Small Business Administration of the United States, small businesses are de ned as businesses where fewer than 500 people are employed; 82 percent of Americans were employed in such businesses in March ‘24 (13).” — Definition of small businesses and their employment proportion
- p. 4 ✓ “Participants were recruited via the UserZoom and User Testing platforms (N = 320).” — Total sample size
- p. 4 ✓ “As instructed, not everyone used AI when encouraged (65 percent).” — Compliance rate in the AI encouraged condition
- p. 4 ✓ “But surprisingly, many users also used AI even when explicitly instructed not to (20 percent).” — Non-compliance rate in the no-AI condition
- p. 5 ✓ “Participants completed three journeys, which were randomly selected from a full set of six.” — Number of tasks completed per participant
- p. 6 ✓ “For the analysis below, partial success was coded as 0.5 and full success was 1.” — Numeric coding values for task success
- p. 6 ✓ “We found that usage of AI was highest in text-heavy task (writing a sales pitch - 91 percent, answering a question based on meeting notes - 84 percent, and researching a prospect - 76 percent), followed by text-light tasks (composing an email for a lead follow- up - 82 percent, or for a meeting - 78 percent).” — Percentage of participants using AI across various task types
- p. 7 ✓ “We tested whether the interaction terms were necessary for each model in omnibus tests and found that they were necessary for satisfaction (Chisq(6)=50.2, p<.01), time taken (Chisq(6)=17.7, p<.01), and completion (Chisq(14)=54.6, p<.01).” — Omnibus test results for model interaction terms
- p. 7 ✓ “We found an effect of condition on satisfaction and time on task in the two journeys that included text-heavy tasks: Research This Prospect (savings of 132 seconds, t = -2.0, satisfaction 0.67 points higher, t = 2.6) and Managing and Facilitating Meetings (savings of 156 seconds, t = -2.2, satisfaction 0.93 points higher, t = 3.4).” — Productivity improvements in time and satisfaction for text-heavy tasks
- p. 7 ✓ “For task completion, which was measured on the task level, we found an effect for the text-heavy task of writing a sales pitch within the Research this prospect journey (0.25 points higher, t = 2.9).” — Improvement in task completion for the sales pitch task
- p. 7 ✓ “This means that people with higher completion rates had smaller bene ts from AI, consistent with H2 (r= -0.60, p < .01).” — Correlation between baseline task completion and magnitude of AI benefit

## c. The estimates mapped to the estimands

### E_Usage_Overall — In T_Overall, AI condition versus No-AI condition on Usage of AI.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Usage_Overall | main | text | Unadjusted proportions of participants using AI by assigned condition. |  | 20 |  |  | 65 |  |  |  |  |  |  |  |  |  |  |  |  | p. 4 ✓ “As instructed, not everyone used AI when encouraged (65 percent). But surprisingly, many users also used AI even when explicitly instructed not to (20 percent).” |  |

*Why est_Usage_Overall is the main estimate:* Reported in text as main usage statistics by condition.

### E_Comp_SG1 — In T_Overall, AI condition versus No-AI condition on Task completion, for lower skill vs higher skill.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Comp_SG1 | main | text | Correlation between baseline task completion and magnitude of AI benefit from mixed-effects model. |  |  |  |  |  |  |  | -0.60 | -0.6 | other | correlation coefficient |  |  |  | < .01 |  |  | p. 7 ✓ “This means that people with higher completion rates had smaller bene ts from AI, consistent with H2 (r= -0.60, p < .01).” |  |

*Why est_Comp_SG1 is the main estimate:* Reported in text as the main test for the interaction (Level Playing Field hypothesis).

### E_Time_SG1 — In T_Overall, AI condition versus No-AI condition on Time taken, for lower skill vs higher skill.

*No estimate mapped.*

### E_Sat_SG1 — In T_Overall, AI condition versus No-AI condition on Satisfaction with the output, for lower skill vs higher skill.

*No estimate mapped.*

### E_Sat_SG2 — In T_Overall, AI condition versus No-AI condition on Satisfaction with the output, for lower baseline satisfaction vs higher baseline satisfaction.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Sat_SG2 | main | text | Test of interaction between baseline satisfaction and AI condition. |  |  |  |  |  |  |  |  |  |  |  |  |  |  | > .10 |  |  | p. 7 ✓ “Participants with higher satisfaction (p > .10), and lower time on task (p >.10) enjoyed the same bene ts of AI as those who liked their output less and spent longer on the task respectively.” |  |

*Why est_Sat_SG2 is the main estimate:* Only estimate reported in text for this subgroup interaction.

### E_Time_SG3 — In T_Overall, AI condition versus No-AI condition on Time taken, for slower vs faster workers.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_Time_SG3 | main | text | Test of interaction between baseline speed and AI condition. |  |  |  |  |  |  |  |  |  |  |  |  |  |  | > .10 |  |  | p. 7 ✓ “Participants with higher satisfaction (p > .10), and lower time on task (p >.10) enjoyed the same bene ts of AI as those who liked their output less and spent longer on the task respectively.” |  |

*Why est_Time_SG3 is the main estimate:* Only estimate reported in text for this subgroup interaction.

### E_T1_Time — In T1, AI condition versus No-AI condition on Time taken.

*No estimate mapped.*

### E_T1_Sat — In T1, AI condition versus No-AI condition on Satisfaction with the output.

*No estimate mapped.*

### E_T1_Comp — In T1, AI condition versus No-AI condition on Task completion.

*No estimate mapped.*

### E_T2_Time — In T2, AI condition versus No-AI condition on Time taken.

*No estimate mapped.*

### E_T2_Sat — In T2, AI condition versus No-AI condition on Satisfaction with the output.

*No estimate mapped.*

### E_T2_Comp — In T2, AI condition versus No-AI condition on Task completion.

*No estimate mapped.*

### E_T3_Time — In T3, AI condition versus No-AI condition on Time taken.

*No estimate mapped.*

### E_T3_Sat — In T3, AI condition versus No-AI condition on Satisfaction with the output.

*No estimate mapped.*

### E_T3_Comp — In T3, AI condition versus No-AI condition on Task completion.

*No estimate mapped.*

### E_T4_Time — In T4, AI condition versus No-AI condition on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_Time | main | text | Mixed-effects linear model for time on task. |  |  |  |  |  |  |  | 132 | 132 | mean_difference | seconds |  |  |  |  | t = -2.0 |  | p. 7 ✓ “Research This Prospect (savings of 132 seconds, t = -2.0, satisfaction 0.67 points higher, t = 2.6)” |  |

*Why est_T4_Time is the main estimate:* Reported in text as main result for this task.

### E_T4_Sat — In T4, AI condition versus No-AI condition on Satisfaction with the output.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_Sat | main | text | Mixed-effects linear model for satisfaction. |  |  |  |  |  |  |  | 0.67 | 0.67 | mean_difference | points |  |  |  |  | t = 2.6 |  | p. 7 ✓ “Research This Prospect (savings of 132 seconds, t = -2.0, satisfaction 0.67 points higher, t = 2.6)” |  |

*Why est_T4_Sat is the main estimate:* Reported in text as main result for this task.

### E_T4_Comp — In T4, AI condition versus No-AI condition on Task completion.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T4_Comp | main | text | Mixed-effects linear model for task completion. |  |  |  |  |  |  |  | 0.25 | 0.25 | mean_difference | points |  |  |  |  | t = 2.9 |  | p. 7 ✓ “For task completion, which was measured on the task level, we found an effect for the text-heavy task of writing a sales pitch within the Research this prospect journey (0.25 points higher, t = 2.9).” |  |

*Why est_T4_Comp is the main estimate:* Reported in text as main result for this task.

### E_T5_Time — In T5, AI condition versus No-AI condition on Time taken.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_Time | main | text | Mixed-effects linear model for time on task. |  |  |  |  |  |  |  | 156 | 156 | mean_difference | seconds |  |  |  |  | t = -2.2 |  | p. 7 ✓ “Managing and Facilitating Meetings (savings of 156 seconds, t = -2.2, satisfaction 0.93 points higher, t = 3.4).” |  |

*Why est_T5_Time is the main estimate:* Reported in text as main result for this task.

### E_T5_Sat — In T5, AI condition versus No-AI condition on Satisfaction with the output.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_T5_Sat | main | text | Mixed-effects linear model for satisfaction. |  |  |  |  |  |  |  | 0.93 | 0.93 | mean_difference | points |  |  |  |  | t = 3.4 |  | p. 7 ✓ “Managing and Facilitating Meetings (savings of 156 seconds, t = -2.2, satisfaction 0.93 points higher, t = 3.4).” |  |

*Why est_T5_Sat is the main estimate:* Reported in text as main result for this task.

### E_T5_Comp — In T5, AI condition versus No-AI condition on Task completion.

*No estimate mapped.*

### E_T6_Time — In T6, AI condition versus No-AI condition on Time taken.

*No estimate mapped.*

### E_T6_Sat — In T6, AI condition versus No-AI condition on Satisfaction with the output.

*No estimate mapped.*

### E_T6_Comp — In T6, AI condition versus No-AI condition on Task completion.

*No estimate mapped.*

### Estimands without a number

- E_Time_SG1: Text states 'did not vary by skill level' but provides no numerical estimate.
- E_Sat_SG1: Text states 'did not vary by skill level' but provides no numerical estimate.
- E_T1_Time: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T1_Sat: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T1_Comp: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T2_Time: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T2_Sat: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T2_Comp: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T3_Time: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T3_Sat: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T3_Comp: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T5_Comp: Text says 'did not find effects for other tasks', and Table 1 with full results is missing.
- E_T6_Time: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T6_Sat: Table 1 is listed as available in Supplementary Files but missing from transcription.
- E_T6_Comp: Table 1 is listed as available in Supplementary Files but missing from transcription.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "online_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 7 ✓) |
| unit_of_analysis | "individual" (p. 4 ✓) |
| data_source | ["experimental_data"] (p. 4 ✓) |
| period_start_year | null |
| period_start_month | null |
| period_end_year | null |
| period_end_month | null |
| sample_size | 320 (p. 4 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["inequality"] (p. 8 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "Participants used Gemini in Workspace. Some participants in the no-AI condition used AI despite explicit instructions not to (20%). The study measured effects on tasks across several journeys." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Track and follow-up with new leads" |
| task_label | "writing_editing" (p. 5 ✓) |
| soc_major_group | "41" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants composed a short email for follow-up based on a spreadsheet." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Organize receipts and invoices" |
| task_label | "other" [proposed: data entry] (p. 5 ✓) |
| soc_major_group | "43" (p. 5 ✓) |
| task_structure | "closed" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Data entry and manual extraction from emails to spreadsheet." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Present business data" |
| task_label | "other" [proposed: presentation formatting] (p. 5 ✓) |
| soc_major_group | "43" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants edited a slide layout." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Research this prospect" |
| task_label | "writing_editing" (p. 5 ✓) |
| soc_major_group | "41" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Main outcome was writing a sales pitch." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T5

| field | value |
|---|---|
| task_id | "T5" |
| task_name | "Managing and facilitating meetings" |
| task_label | "writing_editing" (p. 5 ✓) |
| soc_major_group | "43" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Main outcome was writing an email." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T6

| field | value |
|---|---|
| task_id | "T6" |
| task_name | "Save notes from communications with potential clients" |
| task_label | "evaluating_classifying" (p. 5 ✓) |
| soc_major_group | "41" (p. 5 ✓) |
| task_structure | "open_ended" (p. 6 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | "Participants evaluated and classified client feedback to prioritize tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

### Task T7

| field | value |
|---|---|
| task_id | "T7" |
| task_name | "Overall productivity tasks" |
| task_label | null |
| soc_major_group | "not_applicable" (p. 5 ✓) |
| task_structure | null |
| task_embodiment | null |
| task_notes | "Pooled measure over tasks." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "No-AI condition" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Asked to abstain from using any AI tools" (p. 4 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 4 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI condition" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "employed and using Google Workspace for their work at least once a week" (p. 4 ✓) |
| sample_population_type | "crowdworkers_online_panel" (p. 4 ✓) |
| sample_expertise | "novice" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 4 ✓) |
| countries | ["online, unspecified"] (p. 4 ✓) |
| n_arm | null (p. 4 ✓) |
| arm_description | "Access to Gemini in Workspace, told they can use AI if they find it helpful" (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Gemini in Workspace" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| ai_use_required | "optional" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 4 ✓) |

## The assembled record and its checks

7 task(s), 14 arm(s), 18 result row(s) (9 reference-arm rows, 18 marked main). Quotes found: 244/244.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T4 | C |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Time taken | full sample |  | main | ✓ |  |  |  | 132 |  |  | text |
| T4 | C |  | Satisfaction with the output | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Satisfaction with the output | full sample |  | main | ✓ |  |  |  | 0.67 |  |  | text |
| T4 | C |  | Task completion | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T4 | T1 | C | Task completion | full sample |  | main | ✓ |  |  |  | 0.25 |  |  | text |
| T5 | C |  | Time taken | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C | Time taken | full sample |  | main | ✓ |  |  |  | 156 |  |  | text |
| T5 | C |  | Satisfaction with the output | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T5 | T1 | C | Satisfaction with the output | full sample |  | main | ✓ |  |  |  | 0.93 |  |  | text |
| T7 | C |  | Usage of AI | full sample |  | reference | ✓ |  | 20 |  |  |  |  | text |
| T7 | T1 | C | Usage of AI | full sample |  | main | ✓ |  | 65 |  |  |  |  | text |
| T7 | C |  | Task completion | lower skill vs higher skill |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T1 | C | Task completion | lower skill vs higher skill |  | main | ✓ |  |  |  | -0.60 |  | < .01 | text |
| T7 | C |  | Satisfaction with the output | lower baseline satisfaction vs higher baseline satisfaction |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T1 | C | Satisfaction with the output | lower baseline satisfaction vs higher baseline satisfaction |  | main | ✓ |  |  |  |  |  | > .10 | text |
| T7 | C |  | Time taken | slower vs faster workers |  | reference | ✓ |  |  |  |  |  |  | text |
| T7 | T1 | C | Time taken | slower vs faster workers |  | main | ✓ |  |  |  |  |  | > .10 | text |

### Checks: 0 failing, 5 warnings

- **info** `estimates[est_T4_Time]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T4_Sat]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T4_Comp]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T5_Time]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it
- **info** `estimates[est_T5_Sat]` no_reference_mean: a difference in the outcome's units with no reference mean printed: no relative change can be read from it

## Stability across runs (primary vs r2)

- tasks: 7 of 7 aligned (7 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 24 in both runs, 0 only here, 0 only in r2
- estimates: 9 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 26/28, arms 91/112
- design cells over 0 runs and the primary: 125 agree, 29 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].task_label`: 'writing_editing' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[0].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].task_label`: 'other' by 2 of 3 readings; also finding_information (1)
- `tasks[1].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[1].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[1].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[2].task_structure`: 'open_ended' by 2 of 3 readings; also closed (1)
- `tasks[2].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[2].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[2].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[3].task_label`: 'writing_editing' by 2 of 3 readings; also None (1)
- `tasks[3].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[3].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[3].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[4].task_label`: 'writing_editing' by 2 of 3 readings; also None (1)
- `tasks[4].soc_major_group`: '43' by 2 of 3 readings; also 11 (1)
- `tasks[4].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[4].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[4].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[5].task_label`: 'evaluating_classifying' by 2 of 3 readings; also None (1)
- `tasks[5].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[5].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[5].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[6].soc_major_group`: 'not_applicable' by 2 of 3 readings; also None (1)
- `tasks[6].arms[0].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
- `tasks[6].arms[0].ai_role`: 'none' by 2 of 3 readings; also None (1)
- `tasks[6].arms[1].sample_population_type`: 'crowdworkers_online_panel' by 2 of 3 readings; also general_population (1)
