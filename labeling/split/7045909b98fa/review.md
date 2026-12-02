# Split extraction, a trial — GenAI Adoption Increases the Density of Knowledge and Collaboration Networks: Evidence from a Field Experiment (7045909b98fa)

Four passes run 2026-11-30 20:07 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 92,310 input and 61,604 output tokens, about $0.92. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Regular work in a tech services firm | Employees perform their regular customer-facing and technical support work over three months, with or without a customized generative AI assistant, and self-report their intra-organizational collaboration and knowledge networks as well as project output. | 316 employees across 42 teams | p. 9 ✓ “For example, sales team members used the assistant to prepare for customer meetings by generating summaries of each customer’s history” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | business as usual without access to the AI tool | control teams | 121 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The teams in the control group continued with business as usual, meaning they did not have access to the AI tool and relied on existing resources and traditional methods for the same tasks” |
| T1 | T1 |  |  | GenAI | a grounded GenAI assistant | experimental teams | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The intervention, in the form of a grounded GenAI assistant, was introduced to the experimental teams in September 2024.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Collaboration networks - Degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 12 ✓ “With whom did you work closely during the last 3 months to achieve your objectives?” |
| O2 | Collaboration networks - In-degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 13 ✓ “In-degree measures the number of incoming ties to an actor.” |
| O3 | Collaboration networks - Out-degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual .” |
| O4 | Knowledge networks - Degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 12 ✓ “To whom did you reach out during the last 3 months for expert advice regarding your core product / service?” |
| O5 | Knowledge networks - In-degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 13 ✓ “It indicates how many connections are directed towards a particular actor, reflecting their popularity or importance within the network” |
| O6 | Knowledge networks - Out-degree | ties | up | behaviour |  | other | worker | calculated from the survey data following standard network analysis definitions | p. 13 ✓ “It shows how many connections an actor initiates, indicating their influence or activity within the network” |
| O7 | Satisfaction with perceived knowledge access | score | up | subjective |  | secondary_outcome | worker | subjective survey question | p. 17 ✓ “As an additional subjective measure of work-related outcomes, we also included a measure of participants’ satisfaction with their perceived knowledge access when requesting advice within their intra-organizational networks.” |
| O8 | Number of projects managed | projects | up | performance | output_count | productivity_time | worker | self-reported from CRM | p. 17 ✓ “On how many customer projects did you work / have you actively supported during the last 3 months based on your current CRM reporting?” |
| O9 | Female | proportion | neutral | subjective |  | other | worker | demographic data collection | p. 11 ✓ “Basic demographics (e.g., gender composition) were recorded: Overall, about 37% of participants were female.” |
| O10 | Generalist role | proportion | neutral | subjective |  | other | worker | organizational role designation | p. 3 ✓ “Some of these employees were generalists (sales team members), whereas others were specialists (technical support).” |
| O11 | Team size | count | neutral | subjective |  | other | worker | organizational data | p. 10 ✓ “The decision to randomize at the team level (cluster randomization) was made to avoid cross-contamination” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - Degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E2 | T1 | T1 vs C | O2 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - In-degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E3 | T1 | T1 vs C | O3 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - Out-degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E4 | T1 | T1 vs C | O4 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - Degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E5 | T1 | T1 vs C | O5 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - In-degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E6 | T1 | T1 vs C | O6 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - Out-degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E7 | T1 | T1 vs C | O7 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E8 | T1 | T1 vs C | O8 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Number of projects managed, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E9 | T1 | T1 vs C | O9 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Female, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E10 | T1 | T1 vs C | O10 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Generalist role, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E11 | T1 | T1 vs C | O11 | full sample | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Team size, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E12 | T1 | T1 vs C | O1 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - Degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E13 | T1 | T1 vs C | O2 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - In-degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E14 | T1 | T1 vs C | O3 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Collaboration networks - Out-degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E15 | T1 | T1 vs C | O4 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - Degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E16 | T1 | T1 vs C | O5 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - In-degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E17 | T1 | T1 vs C | O6 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Knowledge networks - Out-degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E18 | T1 | T1 vs C | O7 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E19 | T1 | T1 vs C | O8 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Number of projects managed, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E20 | T1 | T1 vs C | O9 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Female, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E21 | T1 | T1 vs C | O10 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Generalist role, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E22 | T1 | T1 vs C | O11 | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In T1, T1 versus C1 on Team size, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| E23 | T1 | T1 vs C | O1 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Collaboration networks - Degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E24 | T1 | T1 vs C | O2 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Collaboration networks - In-degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E25 | T1 | T1 vs C | O3 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Collaboration networks - Out-degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E26 | T1 | T1 vs C | O4 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Knowledge networks - Degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E27 | T1 | T1 vs C | O5 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Knowledge networks - In-degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E28 | T1 | T1 vs C | O6 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Knowledge networks - Out-degree, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E29 | T1 | T1 vs C | O7 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E30 | T1 | T1 vs C | O8 | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, T1 versus C1 on Number of projects managed, for full sample, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E31 | T1 | T1 vs C | O1 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Collaboration networks - Degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E32 | T1 | T1 vs C | O2 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Collaboration networks - In-degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E33 | T1 | T1 vs C | O3 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Collaboration networks - Out-degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E34 | T1 | T1 vs C | O4 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Knowledge networks - Degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E35 | T1 | T1 vs C | O5 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Knowledge networks - In-degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E36 | T1 | T1 vs C | O6 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Knowledge networks - Out-degree, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E37 | T1 | T1 vs C | O7 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E38 | T1 | T1 vs C | O8 | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, T1 versus C1 on Number of projects managed, for team level, at post-pre difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables.” |
| E39 | T1 | T1 vs C | O1 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E40 | T1 | T1 vs C | O2 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - In-degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E41 | T1 | T1 vs C | O3 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Out-degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E42 | T1 | T1 vs C | O4 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E43 | T1 | T1 vs C | O5 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - In-degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E44 | T1 | T1 vs C | O6 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Out-degree, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E45 | T1 | T1 vs C | O7 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E46 | T1 | T1 vs C | O8 | Generalists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Number of projects managed, for Generalists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E47 | T1 | T1 vs C | O1 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E48 | T1 | T1 vs C | O2 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - In-degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E49 | T1 | T1 vs C | O3 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Out-degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E50 | T1 | T1 vs C | O4 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E51 | T1 | T1 vs C | O5 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - In-degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E52 | T1 | T1 vs C | O6 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Out-degree, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E53 | T1 | T1 vs C | O7 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E54 | T1 | T1 vs C | O8 | Specialists | post-pre difference | ai_vs_no_ai |  | Table 4b | In T1, T1 versus C1 on Number of projects managed, for Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E55 | T1 | T1 vs C | O1 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E56 | T1 | T1 vs C | O2 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - In-degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E57 | T1 | T1 vs C | O3 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Collaboration networks - Out-degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E58 | T1 | T1 vs C | O4 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E59 | T1 | T1 vs C | O5 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - In-degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E60 | T1 | T1 vs C | O6 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Knowledge networks - Out-degree, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E61 | T1 | T1 vs C | O7 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E62 | T1 | T1 vs C | O8 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, T1 versus C1 on Number of projects managed, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |

## b. The exhibits as printed

### Table 1 (p. 35) — Overview of covariate balance

Cells found on the page: 60/60 (table_cells).

**Panel Overview of covariate balance at the individual level (pre-treatment)**

**Overview of covariate balance at the individual level (pre-treatment)**
| Variable (pre-treatment) | Mcontrol.pre | MAI.pre | MAI.pre-Mcontrol.pre | t stat (Welch) | df | p value |
|---|---|---|---|---|---|---|
| Female | 0.388 | 0.345 | -0.043 | -0.773 | 248.8 | .440 |
| Generalist | 0.661 | 0.695 | 0.034 | 0.631 | 248.2 | .528 |
| Team size | 11.975 | 13.802 | 1.827 | 1.842 | 264.5 | .067 |
| Satisfaction | 3.314 | 3.244 | -0.070 | -0.399 | 251.8 | .690 |
| Projects | 8.901 | 9.934 | 1.033 | 1.568 | 263.9 | .118 |
| Know degree | 3.793 | 4.178 | 0.384 | 1.070 | 290.1 | .285 |
| KnowIn | 1.909 | 2.076 | 0.167 | 0.464 | 285.0 | .643 |
| KnowOut | 1.884 | 2.102 | 0.217 | 1.513 | 244.1 | .131 |
| Col degree | 9.471 | 10.655 | 1.184 | 1.687 | 293.9 | .093 |
| ColIn | 4.752 | 5.289 | 0.537 | 1.077 | 285.5 | .283 |
| ColOut | 4.719 | 5.365 | 0.646 | 1.759 | 273.0 | .080 |

**Panel Overview of covariate balance at the team level (pre-treatment)**

**Overview of covariate balance at the team level (pre-treatment)**
| Variable (pre-treatment) | Mcontrol.pre | MAI.pre | MAI.pre-Mcontrol.pre | t stat (Welch) | df | p value |
|---|---|---|---|---|---|---|
| Female | 0.408 | 0.364 | -0.044 | -0.572 | 32.0 | .571 |
| Generalist | 0.389 | 0.480 | 0.091 | 0.584 | 37.1 | .563 |
| Team size | 7.944 | 8.360 | 0.416 | 0.173 | 35.9 | .864 |
| Satisfaction | 3.660 | 3.632 | -0.028 | -0.089 | 36.6 | .930 |
| Projects | 6.764 | 7.916 | 1.153 | 0.788 | 39.8 | .435 |
| Know degree | 4.666 | 5.377 | 0.711 | 0.854 | 40.4 | .398 |
| KnowIn | 3.127 | 3.421 | 0.294 | 0.309 | 40.9 | .759 |
| KnowOut | 1.539 | 1.956 | 0.417 | 1.556 | 40.9 | .127 |
| Col degree | 8.674 | 9.997 | 1.323 | 1.290 | 39.4 | .205 |
| ColIn | 4.460 | 5.278 | 0.818 | 1.193 | 39.5 | .240 |
| ColOut | 4.214 | 4.719 | 0.505 | 0.822 | 40.3 | .416 |

*Notes:* Notes: At individual level: N = 318 (ncontrol = 121; nAI = 197), assessment answers of all respondents pre-treatment. All variables reported in this table are measured prior to treatment ; at team level: ncontrol = 17; nAI = 25); t stats and (approximated) degrees of freedom from Welch t tests.

### Table 2a (p. 36) — Pre- and post-statistics (all participants)

Cells found on the page: 60/60 (table_cells).

**Panel Knowledge networks**

**Knowledge networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 3.824 | 4.178 | 4.664 | 9.391 |
| Degree (SE) | (2.874) | (3.473) | (2.832) | (9.192) |
| In-degree | 1.941 | 2.076 | 2.261 | 4.711 |
| In-degree (SE) | (2.92) | (3.425) | (2.883) | (8.212) |
| Out-degree | 1.882 | 2.102 | 2.403 | 4.680 |
| Out-degree (SE) | (1.276) | (1.203) | (1.361) | (2.218) |

**Panel Collaboration networks**

**Collaboration networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 9.571 | 10.655 | 10.689 | 18.426 |
| Degree (SE) | (5.518) | (6.875) | (5.499) | (11.985) |
| In-degree | 4.815 | 5.289 | 5.311 | 9.178 |
| In-degree (SE) | (4.029) | (4.759) | (3.933) | (9) |
| Out-degree | 4.756 | 5.365 | 5.378 | 9.249 |
| Out-degree (SE) | (3.064) | (3.372) | (2.98) | (4.927) |
| Satisfaction | 3.303 | 3.244 | 3.336 | 4.873 |
| Satisfaction (SE) | (1.537) | (1.515) | (1.445) | (1.473) |
| Projects | 8.731 | 9.934 | 8.387 | 12.706 |
| Projects (SE) | (5.478) | (5.881) | (5.753) | (6.9) |

### Table 2b (p. 37) — Pre- and post-statistics (Generalists)

Cells found on the page: 60/60 (table_cells).

**Panel Knowledge networks**

**Knowledge networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 2.692 | 2.606 | 3.462 | 7.350 |
| Degree (SE) | (2.217) | (1.313) | (2.322) | (7.992) |
| In-Degree | 0.500 | 0.299 | 0.821 | 2.584 |
| In-Degree (SE) | (1.884) | (0.869) | (1.884) | (6.975) |
| Out-Degree | 2.192 | 2.307 | 2.641 | 4.766 |
| Out-Degree (SE) | (1.162) | (1.054) | (1.45) | (2.22) |

**Panel Collaboration networks**

**Collaboration networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 9.526 | 9.701 | 11.090 | 18.409 |
| Degree (SE) | (5.839) | (5.745) | (5.636) | (12.22) |
| In-Degree | 4.474 | 4.336 | 5.218 | 8.788 |
| In-Degree (SE) | (4.474) | (4.253) | (4.25) | (9.529) |
| Out-Degree | 5.051 | 5.365 | 5.872 | 9.620 |
| Out-Degree (SE) | (2.984) | (2.708) | (2.88) | (4.614) |
| Satisfaction | 2.872 | 2.912 | 2.885 | 4.839 |
| Satisfaction (SE) | (1.506) | (1.447) | (1.328) | (1.501) |
| Projects | 11.577 | 12.701 | 11.218 | 16.299 |
| Projects (SE) | (4.534) | (4.629) | (5.018) | (4.632) |

### Table 2c (p. 38) — Pre- and post-statistics (Specialists)

Cells found on the page: 60/60 (table_cells).

**Panel Knowledge networks**

**Knowledge networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 5.759 | 7.789 | 6.862 | 17.553 |
| Degree (SE) | (2.415) | (3.441) | (1.995) | (10.757) |
| In-Degree | 4.586 | 6.211 | 4.931 | 12.474 |
| In-Degree (SE) | (2.368) | (3.239) | (2.086) | (9.599) |
| Out-Degree | 1.172 | 1.579 | 1.931 | 5.079 |
| Out-Degree (SE) | (0.71) | (1.13) | (0.883) | (2.097) |

**Panel Collaboration networks**

**Collaboration networks**
| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Degree | 7.690 | 9.105 | 7.586 | 16.447 |
| Degree (SE) | (2.606) | (5.598) | (2.542) | (10.724) |
| In-Degree | 4.276 | 5.132 | 4.034 | 8.395 |
| In-Degree (SE) | (1.925) | (3.55) | (1.86) | (6.033) |
| Out-Degree | 3.414 | 3.974 | 3.552 | 8.053 |
| Out-Degree (SE) | (1.88) | (3.275) | (1.862) | (5.844) |
| Satisfaction | 4.034 | 4.132 | 4.069 | 5.500 |
| Satisfaction (SE) | (1.295) | (1.318) | (1.251) | (1.033) |
| Projects | 3.828 | 4.289 | 3.483 | 5.421 |
| Projects (SE) | (1.733) | (3.083) | (2.08) | (3.583) |

### Table 3 (p. 39) — Zero-order correlations

Cells found on the page: 0/0 (empty).



### Table 4a (p. 40) — Treatment effects on outcome differences – Individual level treatment effects (standard errors clustered at team level)

Cells found on the page: 0/0 (empty).



*Notes:* Notes: N = 316, # clusters = 42, df = 314

### Table 4b (p. 40) — Treatment effects on outcome differences between generalists and specialists (standard errors clustered at team level)

Cells found on the page: 0/0 (empty).



*Notes:* Notes: n = 282 (Managers are excluded from this analysis, which accounts for the smaller sample size reported in this table.), # clusters = 41, df = 278 OLS on outcome differences ( post-pre). Standard errors clustered at the eam level. Significance: * p < .05, ** p < .01, *** p < .001. Coefficients reported with clustered SEs in parentheses.

### Figure 1 (p. 41) — Knowledge and collaboration networks pre- and post-treatment

Notes: Each node represents an employee in the experiment; N = 316. Red nodes = treatment group. Black nodes = control group. Edge = relationship between employees.

### Figure 2 (p. 42) — Overview of results at the individual and team level

Bar charts displaying treatment effects with standard errors for individual and team levels across network, satisfaction, and project outcomes.

| label | value |
|---|---|
| Treatment effects with SE (individual level) | 0 |
| Treatment effects with SE (individual level) | 1 |
| Treatment effects with SE (individual level) | 2 |
| Treatment effects with SE (individual level) | 3 |
| Treatment effects with SE (individual level) | 4 |
| Treatment effects with SE (individual level) | 5 |
| Treatment effects with SE (individual level) | 6 |
| Treatment effects with SE (individual level) | 7 |
| Treatment effects with SE (individual level) | 8 |
| Treatment effects with SE (team level) | 0 |
| Treatment effects with SE (team level) | 1 |
| Treatment effects with SE (team level) | 2 |
| Treatment effects with SE (team level) | 3 |
| Treatment effects with SE (team level) | 4 |
| Treatment effects with SE (team level) | 5 |
| Treatment effects with SE (team level) | 6 |
| Treatment effects with SE (team level) | 7 |
| Treatment effects with SE (team level) | 8 |
| Treatment effects with SE (team level) | 9 |
| Treatment effects with SE (team level) | 10 |

Numbers found on the page: 20/20.

### Numbers stated in the text

- p. 1 ✓ “We test these ideas in a randomized field experiment with 316 employees at a European technology services firm, randomly assigning members of 42 teams to either use a GenAI assistant customized with organization-specific knowledge (treatment) or work as usual without it (control).” — sample size and teams
- p. 3 ✓ “We study 316 employees across 42 teams, randomly assigning teams to receive access to a “grounded” GenAI tool tailored to the firm’s knowledge base (treatment) or to work as usual without access to such a tool (control).” — sample size and teams
- p. 10 ✓ “Eventually, 318 employees responded to the survey (316 with a response in both, pre- and post-treatment assessment) and participated actively and voluntarily in the experiment.” — survey respondents
- p. 10 ✓ “We randomly assigned each of the 42 teams in the organization to either the experimental condition (GenAI implementation) or the control condition (business as usual) using a computerized random draw to ensure impartial assignment.” — randomization of teams
- p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” — sample per condition
- p. 11 ✓ “Participants consisted of 217 generalists, 67 specialists and 34 managers.” — sample composition
- p. 11 ✓ “Within the experimental group, there were 137 generalists, 38 specialists and 22 managers; in the control group, there were 80 generalists, 29 specialists and 12 managers.” — sample composition by condition
- p. 12 ✓ “Participation in the surveys was voluntary and confidential, but we achieved high response rates: 95.5% (318 out of 333) for the first survey and 95.2% (317 out of 333) for the second.” — survey response rates
- p. 12 ✓ “We collected answers from 318 individuals, but two respondents only had one answer each in the pre- or post-treatment survey.” — incomplete responses
- p. 12 ✓ “Therefore, the final sample size was 316 (all of whom provided both pre- and post-intervention responses).” — final sample size
- p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” — units of analysis
- p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” — collaboration degree centrality
- p. 14 ✓ “For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to” — knowledge degree centrality
- p. 15 ✓ “Degree centrality increased by 7.34 for specialists and by 8.71 for generalists, in-degree centrality increased by 3.26 for specialists and by 4.45 for generalists, and out-degree centrality increased by 4.08 for specialists and by 4.26 for generalists as highlighted in Table 2b and 2c.” — collaboration centrality by role
- p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” — non-significant interaction effects
- p. 16 ✓ “Results for the knowledge network indicate specialists experienced an increase of 6.26 in their in-degree centrality whereas generalists only experienced an increase of 2.28.” — knowledge in-degree by role
- p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” — interaction effect on knowledge in-degree
- p. 16 ✓ “Degree centrality increased by 9.76 for specialists and by 4.74 for generalists and out-degree centrality increased by 3.50 for specialists and by 2.46 for generalists.” — knowledge centrality by role
- p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” — output for generalists
- p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” — output for specialists
- p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” — interaction effect on output
- p. 18 ✓ “Notably, even though the percentage increase in output for generalists (28.3%) is only marginally higher than that for specialists (26.4%), this is because of their different baselines.” — percentage increase in output by role

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C1 on Collaboration networks - Degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_tbl2a | main | Table 2a, panel Collaboration networks, row Degree | Pre-treatment levels |  | 9.571 | 5.518 |  | 10.655 | 6.875 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “9.571” |  |

*Why est_E1_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E2 — In T1, T1 versus C1 on Collaboration networks - In-degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E2_tbl2a | main | Table 2a, panel Collaboration networks, row In-degree | Pre-treatment levels |  | 4.815 | 4.029 |  | 5.289 | 4.759 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “4.815” |  |

*Why est_E2_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E3 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E3_tbl2a | main | Table 2a, panel Collaboration networks, row Out-degree | Pre-treatment levels |  | 4.756 | 3.064 |  | 5.365 | 3.372 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “4.756” |  |

*Why est_E3_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E4 — In T1, T1 versus C1 on Knowledge networks - Degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_tbl2a | main | Table 2a, panel Knowledge networks, row Degree | Pre-treatment levels |  | 3.824 | 2.874 |  | 4.178 | 3.473 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “3.824” |  |

*Why est_E4_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E5 — In T1, T1 versus C1 on Knowledge networks - In-degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E5_tbl2a | main | Table 2a, panel Knowledge networks, row In-degree | Pre-treatment levels |  | 1.941 | 2.92 |  | 2.076 | 3.425 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “1.941” |  |

*Why est_E5_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E6 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E6_tbl2a | main | Table 2a, panel Knowledge networks, row Out-degree | Pre-treatment levels |  | 1.882 | 1.276 |  | 2.102 | 1.203 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “1.882” |  |

*Why est_E6_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E7 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E7_tbl2a | main | Table 2a, panel Collaboration networks, row Satisfaction | Pre-treatment levels |  | 3.303 | 1.537 |  | 3.244 | 1.515 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “3.303” |  |

*Why est_E7_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E8 — In T1, T1 versus C1 on Number of projects managed, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E8_tbl2a | main | Table 2a, panel Collaboration networks, row Projects | Pre-treatment levels |  | 8.731 | 5.478 |  | 9.934 | 5.881 | 316 |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “8.731” |  |

*Why est_E8_tbl2a is the main estimate:* Pre-treatment summary statistics.

### E9 — In T1, T1 versus C1 on Female, for full sample, at pre-treatment

*No estimate mapped.*

### E10 — In T1, T1 versus C1 on Generalist role, for full sample, at pre-treatment

*No estimate mapped.*

### E11 — In T1, T1 versus C1 on Team size, for full sample, at pre-treatment

*No estimate mapped.*

### E12 — In T1, T1 versus C1 on Collaboration networks - Degree, for team level, at pre-treatment

*No estimate mapped.*

### E13 — In T1, T1 versus C1 on Collaboration networks - In-degree, for team level, at pre-treatment

*No estimate mapped.*

### E14 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for team level, at pre-treatment

*No estimate mapped.*

### E15 — In T1, T1 versus C1 on Knowledge networks - Degree, for team level, at pre-treatment

*No estimate mapped.*

### E16 — In T1, T1 versus C1 on Knowledge networks - In-degree, for team level, at pre-treatment

*No estimate mapped.*

### E17 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for team level, at pre-treatment

*No estimate mapped.*

### E18 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for team level, at pre-treatment

*No estimate mapped.*

### E19 — In T1, T1 versus C1 on Number of projects managed, for team level, at pre-treatment

*No estimate mapped.*

### E20 — In T1, T1 versus C1 on Female, for team level, at pre-treatment

*No estimate mapped.*

### E21 — In T1, T1 versus C1 on Generalist role, for team level, at pre-treatment

*No estimate mapped.*

### E22 — In T1, T1 versus C1 on Team size, for team level, at pre-treatment

*No estimate mapped.*

### E23 — In T1, T1 versus C1 on Collaboration networks - Degree, for full sample, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E23_text | main | text | Difference-in-differences |  | 1.12 |  |  | 7.77 |  | 316 | 6.65 | 6.65 | difference_in_differences | ties |  |  |  | < .001 |  | team | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” |  |

*Why est_E23_text is the main estimate:* Main text result for collaboration networks.

### E24 — In T1, T1 versus C1 on Collaboration networks - In-degree, for full sample, at post-pre difference

*No estimate mapped.*

### E25 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for full sample, at post-pre difference

*No estimate mapped.*

### E26 — In T1, T1 versus C1 on Knowledge networks - Degree, for full sample, at post-pre difference

*No estimate mapped.*

### E27 — In T1, T1 versus C1 on Knowledge networks - In-degree, for full sample, at post-pre difference

*No estimate mapped.*

### E28 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for full sample, at post-pre difference

*No estimate mapped.*

### E29 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for full sample, at post-pre difference

*No estimate mapped.*

### E30 — In T1, T1 versus C1 on Number of projects managed, for full sample, at post-pre difference

*No estimate mapped.*

### E31 — In T1, T1 versus C1 on Collaboration networks - Degree, for team level, at post-pre difference

*No estimate mapped.*

### E32 — In T1, T1 versus C1 on Collaboration networks - In-degree, for team level, at post-pre difference

*No estimate mapped.*

### E33 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for team level, at post-pre difference

*No estimate mapped.*

### E34 — In T1, T1 versus C1 on Knowledge networks - Degree, for team level, at post-pre difference

*No estimate mapped.*

### E35 — In T1, T1 versus C1 on Knowledge networks - In-degree, for team level, at post-pre difference

*No estimate mapped.*

### E36 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for team level, at post-pre difference

*No estimate mapped.*

### E37 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for team level, at post-pre difference

*No estimate mapped.*

### E38 — In T1, T1 versus C1 on Number of projects managed, for team level, at post-pre difference

*No estimate mapped.*

### E39 — In T1, T1 versus C1 on Collaboration networks - Degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E40 — In T1, T1 versus C1 on Collaboration networks - In-degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E41 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E42 — In T1, T1 versus C1 on Knowledge networks - Degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E43 — In T1, T1 versus C1 on Knowledge networks - In-degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E44 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for Generalists, at post-pre difference

*No estimate mapped.*

### E45 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Generalists, at post-pre difference

*No estimate mapped.*

### E46 — In T1, T1 versus C1 on Number of projects managed, for Generalists, at post-pre difference

*No estimate mapped.*

### E47 — In T1, T1 versus C1 on Collaboration networks - Degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E48 — In T1, T1 versus C1 on Collaboration networks - In-degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E49 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E50 — In T1, T1 versus C1 on Knowledge networks - Degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E51 — In T1, T1 versus C1 on Knowledge networks - In-degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E52 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for Specialists, at post-pre difference

*No estimate mapped.*

### E53 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Specialists, at post-pre difference

*No estimate mapped.*

### E54 — In T1, T1 versus C1 on Number of projects managed, for Specialists, at post-pre difference

*No estimate mapped.*

### E55 — In T1, T1 versus C1 on Collaboration networks - Degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E55_text | main | text | OLS with interaction |  |  |  |  |  |  | 282 | -0.151 | -0.151 | interaction | ties |  |  |  | > .10 |  | team | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10)” |  |

*Why est_E55_text is the main estimate:* Main text result for interaction effect.

### E56 — In T1, T1 versus C1 on Collaboration networks - In-degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E56_text | main | text | OLS with interaction |  |  |  |  |  |  | 282 | 0.204 | 0.204 | interaction | ties |  |  |  | > .10 |  | team | p. 15 ✓ “in-degree centrality (b = 0.204; p > .10)” |  |

*Why est_E56_text is the main estimate:* Main text result for interaction effect.

### E57 — In T1, T1 versus C1 on Collaboration networks - Out-degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E57_text | main | text | OLS with interaction |  |  |  |  |  |  | 282 | -0.506 | -0.506 | interaction | ties |  |  |  | > .10 |  | team | p. 15 ✓ “or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E57_text is the main estimate:* Main text result for interaction effect.

### E58 — In T1, T1 versus C1 on Knowledge networks - Degree, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E59 — In T1, T1 versus C1 on Knowledge networks - In-degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E59_text | main | text | OLS with interaction |  |  |  |  |  |  | 282 | -3.954 | -3.954 | interaction | ties |  |  |  | < .05 |  | team | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05)” |  |

*Why est_E59_text is the main estimate:* Main text result for interaction effect.

### E60 — In T1, T1 versus C1 on Knowledge networks - Out-degree, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E61 — In T1, T1 versus C1 on Satisfaction with perceived knowledge access, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E62 — In T1, T1 versus C1 on Number of projects managed, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E62_text | main | text | OLS with interaction |  |  |  |  |  |  | 282 | 2.48 | 2.48 | interaction | projects |  |  |  | < .01 |  | team | p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01)” |  |

*Why est_E62_text is the main estimate:* Main text result for interaction effect.

### Estimands without a number

- E9: Baseline covariate balance check only.
- E10: Baseline covariate balance check only.
- E11: Baseline covariate balance check only.
- E12: Baseline covariate balance check only.
- E13: Baseline covariate balance check only.
- E14: Baseline covariate balance check only.
- E15: Baseline covariate balance check only.
- E16: Baseline covariate balance check only.
- E17: Baseline covariate balance check only.
- E18: Baseline covariate balance check only.
- E19: Baseline covariate balance check only.
- E20: Baseline covariate balance check only.
- E21: Baseline covariate balance check only.
- E22: Baseline covariate balance check only.
- E24: Table 4a is empty in transcription.
- E25: Table 4a is empty in transcription.
- E26: Table 4a is empty in transcription and text quote is cut off.
- E27: Table 4a is empty in transcription.
- E28: Table 4a is empty in transcription.
- E29: Table 4a is empty in transcription.
- E30: Table 4a is empty in transcription.
- E31: Figure 2 has no printed numbers in transcription.
- E32: Figure 2 has no printed numbers in transcription.
- E33: Figure 2 has no printed numbers in transcription.
- E34: Figure 2 has no printed numbers in transcription.
- E35: Figure 2 has no printed numbers in transcription.
- E36: Figure 2 has no printed numbers in transcription.
- E37: Figure 2 has no printed numbers in transcription.
- E38: Figure 2 has no printed numbers in transcription.
- E39: Table 4b is empty in transcription.
- E40: Table 4b is empty in transcription.
- E41: Table 4b is empty in transcription.
- E42: Table 4b is empty in transcription.
- E43: Table 4b is empty in transcription.
- E44: Table 4b is empty in transcription.
- E45: Table 4b is empty in transcription.
- E46: Table 4b is empty in transcription.
- E47: Table 4b is empty in transcription.
- E48: Table 4b is empty in transcription.
- E49: Table 4b is empty in transcription.
- E50: Table 4b is empty in transcription.
- E51: Table 4b is empty in transcription.
- E52: Table 4b is empty in transcription.
- E53: Table 4b is empty in transcription.
- E54: Table 4b is empty in transcription.
- E58: Table 4b is empty in transcription and text does not print these numbers.
- E60: Table 4b is empty in transcription and text does not print these numbers.
- E61: Table 4b is empty in transcription and text does not print these numbers.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 14 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 8 ✓) |
| period_start_year | 2024 (p. 11 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 11 ✓) |
| period_end_month | 12 |
| sample_size | 316 (p. 12 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: organizational networks] (p. 3 ✓) |
| focus_topic_secondary | ["productivity", "substitute_complement"] (p. 22 ✗) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study randomizes AI access at the team level, tracking network changes and outputs over three months in a regular work setting." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Regular customer-facing and technical support work" |
| task_label | null (p. 10 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "The study observes employees performing their regular jobs, categorized as generalists, specialists, and managers. General work over a three month period." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teams in the control group" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Central Europe"] (p. 9 ✓) |
| n_arm | 121 (p. 10 ✓) |
| arm_description | "business as usual without access to the AI tool" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "experimental teams" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 10 ✓) |
| countries | ["Central Europe"] (p. 9 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "a grounded GenAI assistant" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "grounded models building on GPT-4 and eventually GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "not_stated" (p. 11 ✓) |
| is_agentic | false (p. 9 ✗) |
| ai_measure | "experimental_access" (p. 10 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 28 result row(s) (14 reference-arm rows, 28 marked main). Quotes found: 82/84.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration networks - Degree | full sample | pre-treatment | reference | ✓ |  | 9.571 | 5.518 |  |  |  | Table 2a, panel Collaboration networks, row Degree |
| T1 | T1 | C | Collaboration networks - Degree | full sample | pre-treatment | main | ✓ |  | 10.655 | 6.875 |  |  |  | Table 2a, panel Collaboration networks, row Degree |
| T1 | C |  | Collaboration networks - In-degree | full sample | pre-treatment | reference | ✓ |  | 4.815 | 4.029 |  |  |  | Table 2a, panel Collaboration networks, row In-degree |
| T1 | T1 | C | Collaboration networks - In-degree | full sample | pre-treatment | main | ✓ |  | 5.289 | 4.759 |  |  |  | Table 2a, panel Collaboration networks, row In-degree |
| T1 | C |  | Collaboration networks - Out-degree | full sample | pre-treatment | reference | ✓ |  | 4.756 | 3.064 |  |  |  | Table 2a, panel Collaboration networks, row Out-degree |
| T1 | T1 | C | Collaboration networks - Out-degree | full sample | pre-treatment | main | ✓ |  | 5.365 | 3.372 |  |  |  | Table 2a, panel Collaboration networks, row Out-degree |
| T1 | C |  | Knowledge networks - Degree | full sample | pre-treatment | reference | ✓ |  | 3.824 | 2.874 |  |  |  | Table 2a, panel Knowledge networks, row Degree |
| T1 | T1 | C | Knowledge networks - Degree | full sample | pre-treatment | main | ✓ |  | 4.178 | 3.473 |  |  |  | Table 2a, panel Knowledge networks, row Degree |
| T1 | C |  | Knowledge networks - In-degree | full sample | pre-treatment | reference | ✓ |  | 1.941 | 2.92 |  |  |  | Table 2a, panel Knowledge networks, row In-degree |
| T1 | T1 | C | Knowledge networks - In-degree | full sample | pre-treatment | main | ✓ |  | 2.076 | 3.425 |  |  |  | Table 2a, panel Knowledge networks, row In-degree |
| T1 | C |  | Knowledge networks - Out-degree | full sample | pre-treatment | reference | ✓ |  | 1.882 | 1.276 |  |  |  | Table 2a, panel Knowledge networks, row Out-degree |
| T1 | T1 | C | Knowledge networks - Out-degree | full sample | pre-treatment | main | ✓ |  | 2.102 | 1.203 |  |  |  | Table 2a, panel Knowledge networks, row Out-degree |
| T1 | C |  | Satisfaction with perceived knowledge access | full sample | pre-treatment | reference | ✓ |  | 3.303 | 1.537 |  |  |  | Table 2a, panel Collaboration networks, row Satisfaction |
| T1 | T1 | C | Satisfaction with perceived knowledge access | full sample | pre-treatment | main | ✓ |  | 3.244 | 1.515 |  |  |  | Table 2a, panel Collaboration networks, row Satisfaction |
| T1 | C |  | Number of projects managed | full sample | pre-treatment | reference | ✓ |  | 8.731 | 5.478 |  |  |  | Table 2a, panel Collaboration networks, row Projects |
| T1 | T1 | C | Number of projects managed | full sample | pre-treatment | main | ✓ |  | 9.934 | 5.881 |  |  |  | Table 2a, panel Collaboration networks, row Projects |
| T1 | C |  | Collaboration networks - Degree | full sample | post-pre difference | reference | ✓ |  | 1.12 |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks - Degree | full sample | post-pre difference | main | ✓ |  | 7.77 |  | 6.65 |  | < .001 | text |
| T1 | C |  | Collaboration networks - Degree | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks - Degree | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.151 |  | > .10 | text |
| T1 | C |  | Collaboration networks - In-degree | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks - In-degree | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 0.204 |  | > .10 | text |
| T1 | C |  | Collaboration networks - Out-degree | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks - Out-degree | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.506 |  | > .10 | text |
| T1 | C |  | Knowledge networks - In-degree | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Knowledge networks - In-degree | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -3.954 |  | < .05 | text |
| T1 | C |  | Number of projects managed | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of projects managed | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 2.48 |  | < .01 | text |

### Checks: 27 failing, 31 warnings

- **fail** `study.focus_topic_secondary` quote_not_found: quote not found in the PDF text (p. 22): "We observed a predominantly augmentation-oriented effect in our context: The AI did not replace human interaction or wor"
- **fail** `tasks[0].arms[1].is_agentic` quote_not_found: quote not found in the PDF text (p. 9): "The AI assistant was capable of quickly searching and summarizing large volumes of internal documents... provided releva"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **fail** `tasks[0].results[0].stats:sd` number_not_in_quote: sd = 5.518 does not appear in its quote
- **fail** `tasks[0].results[1].stats:mean` number_not_in_quote: mean = 10.655 does not appear in its quote
- **fail** `tasks[0].results[1].stats:sd` number_not_in_quote: sd = 6.875 does not appear in its quote
- **fail** `tasks[0].results[2].stats:sd` number_not_in_quote: sd = 4.029 does not appear in its quote
- **fail** `tasks[0].results[3].stats:mean` number_not_in_quote: mean = 5.289 does not appear in its quote
- **fail** `tasks[0].results[3].stats:sd` number_not_in_quote: sd = 4.759 does not appear in its quote
- **fail** `tasks[0].results[4].stats:sd` number_not_in_quote: sd = 3.064 does not appear in its quote
- **fail** `tasks[0].results[5].stats:mean` number_not_in_quote: mean = 5.365 does not appear in its quote
- **fail** `tasks[0].results[5].stats:sd` number_not_in_quote: sd = 3.372 does not appear in its quote
- **fail** `tasks[0].results[6].stats:sd` number_not_in_quote: sd = 2.874 does not appear in its quote
- **fail** `tasks[0].results[7].stats:mean` number_not_in_quote: mean = 4.178 does not appear in its quote
- **fail** `tasks[0].results[7].stats:sd` number_not_in_quote: sd = 3.473 does not appear in its quote
- **fail** `tasks[0].results[8].stats:sd` number_not_in_quote: sd = 2.92 does not appear in its quote
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 2.076 does not appear in its quote
- **fail** `tasks[0].results[9].stats:sd` number_not_in_quote: sd = 3.425 does not appear in its quote
- **fail** `tasks[0].results[10].stats:sd` number_not_in_quote: sd = 1.276 does not appear in its quote
- **fail** `tasks[0].results[11].stats:mean` number_not_in_quote: mean = 2.102 does not appear in its quote
- **fail** `tasks[0].results[11].stats:sd` number_not_in_quote: sd = 1.203 does not appear in its quote
- **fail** `tasks[0].results[12].stats:sd` number_not_in_quote: sd = 1.537 does not appear in its quote
- **fail** `tasks[0].results[13].stats:mean` number_not_in_quote: mean = 3.244 does not appear in its quote
- **fail** `tasks[0].results[13].stats:sd` number_not_in_quote: sd = 1.515 does not appear in its quote
- **fail** `tasks[0].results[14].stats:sd` number_not_in_quote: sd = 5.478 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 9.934 does not appear in its quote
- **fail** `tasks[0].results[15].stats:sd` number_not_in_quote: sd = 5.881 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[13].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[15].effect:n_obs` n_not_in_quote: n_obs = 316 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 316 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[23].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[25].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `exhibits[Table 2a].panels[0].header[1]` exhibit_column_unreferenced: column “Mcontrol.pre (SDcontrol.pre)” of Table 2a Knowledge networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[0].header[2]` exhibit_column_unreferenced: column “MAI.pre (SDAI.pre)” of Table 2a Knowledge networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[0].header[3]` exhibit_column_unreferenced: column “Mcontrol.post (SDcontrol.post)” of Table 2a Knowledge networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[0].header[4]` exhibit_column_unreferenced: column “MAI.post (SDAI.post)” of Table 2a Knowledge networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[1].header[1]` exhibit_column_unreferenced: column “Mcontrol.pre (SDcontrol.pre)” of Table 2a Collaboration networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[1].header[2]` exhibit_column_unreferenced: column “MAI.pre (SDAI.pre)” of Table 2a Collaboration networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[1].header[3]` exhibit_column_unreferenced: column “Mcontrol.post (SDcontrol.post)” of Table 2a Collaboration networks is never cited although the panel is in use
- **warn** `exhibits[Table 2a].panels[1].header[4]` exhibit_column_unreferenced: column “MAI.post (SDAI.post)” of Table 2a Collaboration networks is never cited although the panel is in use
- **info** `estimates[est_E1_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E2_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E3_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E4_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E5_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E6_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E7_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E8_tbl2a]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[est_E23_text]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 62 in both runs, 0 only here, 0 only in r2
- estimates: 14 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 15/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also ('productivity', 'substitute_complement') (1)
- `tasks[0].soc_major_group`: 'not_applicable' by 2 of 3 readings; also 41 (1)
