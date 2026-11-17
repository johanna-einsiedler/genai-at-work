# Split extraction, a trial — GenAI Adoption Increases the Density of Knowledge and Collaboration Networks: Evidence from a Field Experiment (7045909b98fa)

Four passes run 2026-11-17 05:55 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 107,096 input and 119,412 output tokens, about $1.65. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Three-month field experiment of regular work tasks | Employees in technology services worked for three months. Surveys were administered before the intervention and three months after to self-report collaboration networks, knowledge networks, projects managed, and satisfaction. | 316 employees across 42 teams | p. 10 ✓ “We randomly assigned each of the 42 teams in the organization to either the experimental condition (GenAI implementation) or the control condition (business as usual) using a computerized random draw to ensure impartial assignment.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control group | Business as usual without access to the AI tool | Employees in the control teams | 121 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The teams in the control group continued with business as usual, meaning they did not have access to the AI tool and relied on existing resources and traditional methods for the same tasks” |
| T1 | T1 |  |  | Treatment group | Access to a grounded GenAI assistant customized with organization-specific knowledge | Employees in the experimental teams | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The intervention, in the form of a grounded GenAI assistant, was introduced to the experimental teams in September 2024. Training and awareness sessions were provided to teams” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| kn_degree | Knowledge networks degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “Degree captures an individual’s overall connectivity within a network and is defined as the number of direct ties an actor maintains relative to the total number of possible ties” |
| kn_in_degree | Knowledge networks in-degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor, reflecting their popularity or importance within the network” |
| kn_out_degree | Knowledge networks out-degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual . It shows how many connections an actor initiates, indicating their influence or activity within the network” |
| col_degree | Collaboration networks degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “Degree, out-degree and in-degree for collaboration networks were calculated from the survey data following standard network analysis definitions to understand the network structures” |
| col_in_degree | Collaboration networks in-degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor, reflecting their popularity or importance within the network” |
| col_out_degree | Collaboration networks out-degree centrality | ties | up | behaviour |  | other | worker | self-reported survey | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual . It shows how many connections an actor initiates, indicating their influence or activity within the network” |
| satisfaction | Satisfaction with knowledge access | scale | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 17 ✓ “As an additional subjective measure of work-related outcomes, we also included a measure of participants’ satisfaction with their perceived knowledge access when requesting advice” |
| projects | Projects managed | projects | up | performance | output_count | productivity_time | worker | self-reported survey based on CRM records | p. 17 ✓ “We measured employee output by asking participants to report, based on their current CRM records, the number of projects they had worked on during the past three months” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_1 | T1 | T1 vs C | kn_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on kn_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_degree_2 | T1 | T1 vs C | kn_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on kn_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_degree_3 | T1 | T1 vs C | kn_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on kn_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_kn_degree_4 | T1 | T1 vs C | kn_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_degree_5 | T1 | T1 vs C | kn_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_degree_6 | T1 | T1 vs C | kn_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_degree_7 | T1 | T1 vs C | kn_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_degree_8 | T1 | T1 vs C | kn_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on kn_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_kn_degree_9 | T1 | T1 vs C | kn_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on kn_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_degree_10 | T1 | T1 vs C | kn_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on kn_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_kn_in_degree_1 | T1 | T1 vs C | kn_in_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on kn_in_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_in_degree_2 | T1 | T1 vs C | kn_in_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on kn_in_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_in_degree_3 | T1 | T1 vs C | kn_in_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on kn_in_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_kn_in_degree_4 | T1 | T1 vs C | kn_in_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_in_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_in_degree_5 | T1 | T1 vs C | kn_in_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_in_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_in_degree_6 | T1 | T1 vs C | kn_in_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_in_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_in_degree_7 | T1 | T1 vs C | kn_in_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_in_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_in_degree_8 | T1 | T1 vs C | kn_in_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on kn_in_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_kn_in_degree_9 | T1 | T1 vs C | kn_in_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on kn_in_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_in_degree_10 | T1 | T1 vs C | kn_in_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on kn_in_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_kn_out_degree_1 | T1 | T1 vs C | kn_out_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on kn_out_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_out_degree_2 | T1 | T1 vs C | kn_out_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on kn_out_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_out_degree_3 | T1 | T1 vs C | kn_out_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on kn_out_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_kn_out_degree_4 | T1 | T1 vs C | kn_out_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_out_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_out_degree_5 | T1 | T1 vs C | kn_out_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on kn_out_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_out_degree_6 | T1 | T1 vs C | kn_out_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_out_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_out_degree_7 | T1 | T1 vs C | kn_out_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on kn_out_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_kn_out_degree_8 | T1 | T1 vs C | kn_out_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on kn_out_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_kn_out_degree_9 | T1 | T1 vs C | kn_out_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on kn_out_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_kn_out_degree_10 | T1 | T1 vs C | kn_out_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on kn_out_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_col_degree_1 | T1 | T1 vs C | col_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on col_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_degree_2 | T1 | T1 vs C | col_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on col_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_degree_3 | T1 | T1 vs C | col_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on col_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_col_degree_4 | T1 | T1 vs C | col_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_degree_5 | T1 | T1 vs C | col_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_degree_6 | T1 | T1 vs C | col_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_degree_7 | T1 | T1 vs C | col_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_degree_8 | T1 | T1 vs C | col_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on col_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_col_degree_9 | T1 | T1 vs C | col_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on col_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_degree_10 | T1 | T1 vs C | col_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on col_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_col_in_degree_1 | T1 | T1 vs C | col_in_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on col_in_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_in_degree_2 | T1 | T1 vs C | col_in_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on col_in_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_in_degree_3 | T1 | T1 vs C | col_in_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on col_in_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_col_in_degree_4 | T1 | T1 vs C | col_in_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_in_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_in_degree_5 | T1 | T1 vs C | col_in_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_in_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_in_degree_6 | T1 | T1 vs C | col_in_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_in_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_in_degree_7 | T1 | T1 vs C | col_in_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_in_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_in_degree_8 | T1 | T1 vs C | col_in_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on col_in_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_col_in_degree_9 | T1 | T1 vs C | col_in_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on col_in_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_in_degree_10 | T1 | T1 vs C | col_in_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on col_in_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_col_out_degree_1 | T1 | T1 vs C | col_out_degree | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on col_out_degree, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_out_degree_2 | T1 | T1 vs C | col_out_degree | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on col_out_degree, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_out_degree_3 | T1 | T1 vs C | col_out_degree | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on col_out_degree, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_col_out_degree_4 | T1 | T1 vs C | col_out_degree | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_out_degree, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_out_degree_5 | T1 | T1 vs C | col_out_degree | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on col_out_degree, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_out_degree_6 | T1 | T1 vs C | col_out_degree | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_out_degree, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_out_degree_7 | T1 | T1 vs C | col_out_degree | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on col_out_degree, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_col_out_degree_8 | T1 | T1 vs C | col_out_degree | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on col_out_degree, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_col_out_degree_9 | T1 | T1 vs C | col_out_degree | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on col_out_degree, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_col_out_degree_10 | T1 | T1 vs C | col_out_degree | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on col_out_degree, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_satisfaction_1 | T1 | T1 vs C | satisfaction | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on satisfaction, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_satisfaction_2 | T1 | T1 vs C | satisfaction | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on satisfaction, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_satisfaction_3 | T1 | T1 vs C | satisfaction | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on satisfaction, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_satisfaction_4 | T1 | T1 vs C | satisfaction | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on satisfaction, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_satisfaction_5 | T1 | T1 vs C | satisfaction | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on satisfaction, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_satisfaction_6 | T1 | T1 vs C | satisfaction | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on satisfaction, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_satisfaction_7 | T1 | T1 vs C | satisfaction | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on satisfaction, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_satisfaction_8 | T1 | T1 vs C | satisfaction | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on satisfaction, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_satisfaction_9 | T1 | T1 vs C | satisfaction | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on satisfaction, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_satisfaction_10 | T1 | T1 vs C | satisfaction | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on satisfaction, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| est_projects_1 | T1 | T1 vs C | projects | full sample | pre-treatment | ai_vs_no_ai |  | Table 1, Table 2a | In task_1, T1 versus C on projects, for full sample, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_projects_2 | T1 | T1 vs C | projects | full sample | post-treatment | ai_vs_no_ai |  | Table 2a | In task_1, T1 versus C on projects, for full sample, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_projects_3 | T1 | T1 vs C | projects | full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In task_1, T1 versus C on projects, for full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| est_projects_4 | T1 | T1 vs C | projects | Generalists | pre-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on projects, for Generalists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_projects_5 | T1 | T1 vs C | projects | Generalists | post-treatment | ai_vs_no_ai |  | Table 2b | In task_1, T1 versus C on projects, for Generalists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_projects_6 | T1 | T1 vs C | projects | Specialists | pre-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on projects, for Specialists, at pre-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_projects_7 | T1 | T1 vs C | projects | Specialists | post-treatment | ai_vs_no_ai |  | Table 2c | In task_1, T1 versus C on projects, for Specialists, at post-treatment | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables.” |
| est_projects_8 | T1 | T1 vs C | projects | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In task_1, T1 versus C on projects, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| est_projects_9 | T1 | T1 vs C | projects | team level | pre-treatment | ai_vs_no_ai |  | Table 1 | In task_1, T1 versus C on projects, for team level, at pre-treatment | p. 11 ✓ “There were no significant differences between the treatment and control teams in key baseline measures such as average output or network metrics before intervention” |
| est_projects_10 | T1 | T1 vs C | projects | team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In task_1, T1 versus C on projects, for team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |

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

| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Knowledge networks |  |  |  |  |
| Degree | 3.824 | 4.178 | 4.664 | 9.391 |
| Degree (SE) | (2.874) | (3.473) | (2.832) | (9.192) |
| In-degree | 1.941 | 2.076 | 2.261 | 4.711 |
| In-degree (SE) | (2.92) | (3.425) | (2.883) | (8.212) |
| Out-degree | 1.882 | 2.102 | 2.403 | 4.680 |
| Out-degree (SE) | (1.276) | (1.203) | (1.361) | (2.218) |
| Collaboration networks |  |  |  |  |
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

| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Knowledge networks |  |  |  |  |
| Degree | 2.692 | 2.606 | 3.462 | 7.350 |
| Degree (SE) | (2.217) | (1.313) | (2.322) | (7.992) |
| In-Degree | 0.500 | 0.299 | 0.821 | 2.584 |
| In-Degree (SE) | (1.884) | (0.869) | (1.884) | (6.975) |
| Out-Degree | 2.192 | 2.307 | 2.641 | 4.766 |
| Out-Degree (SE) | (1.162) | (1.054) | (1.45) | (2.22) |
| Collaboration networks |  |  |  |  |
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

| Variable | Mcontrol.pre (SDcontrol.pre) | MAI.pre (SDAI.pre) | Mcontrol.post (SDcontrol.post) | MAI.post (SDAI.post) |
|---|---|---|---|---|
| Knowledge networks |  |  |  |  |
| Degree | 5.759 | 7.789 | 6.862 | 17.553 |
| Degree (SE) | (2.415) | (3.441) | (1.995) | (10.757) |
| In-Degree | 4.586 | 6.211 | 4.931 | 12.474 |
| In-Degree (SE) | (2.368) | (3.239) | (2.086) | (9.599) |
| Out-Degree | 1.172 | 1.579 | 1.931 | 5.079 |
| Out-Degree (SE) | (0.71) | (1.13) | (0.883) | (2.097) |
| Collaboration networks |  |  |  |  |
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



### Table 4 (p. 40) — Regression outputs: Treatment effects on outcome differences

Cells found on the page: 0/0 (empty).

**Panel 4a Treatment effects on outcome differences – Individual level treatment effects (standard errors clustered at team level)**

**4a Treatment effects on outcome differences – Individual level treatment effects (standard errors clustered at team level)**

**Panel 4b Treatment effects on outcome differences between generalists and specialists (standard errors clustered at team level)**

**4b Treatment effects on outcome differences between generalists and specialists (standard errors clustered at team level)**

*Notes:* Notes: N = 316, # clusters = 42, df = 314 Notes: n = 282 (Managers are excluded from this analysis, which accounts for the smaller sample size reported in this table.), # clusters = 41, df = 278 OLS on outcome differences ( post-pre). Standard errors clustered at the eam level. Significance: * p < .05, ** p < .01, *** p < .001. Coefficients reported with clustered SEs in parentheses.

### Figure 1 (p. 41) — Knowledge and collaboration networks pre- and post-treatment

Notes: Each node represents an employee in the experiment; N = 316. Red nodes = treatment group. Black nodes = control group. Edge = relationship between employees.

### Figure 2 (p. 42) — Overview of results at the individual and team level

Treatment effects with SE (individual level) and Treatment effects with SE (team level) bar charts

| label | value |
|---|---|
| Treatment effects with SE (individual level) x-axis | 0 |
| Treatment effects with SE (individual level) x-axis | 1 |
| Treatment effects with SE (individual level) x-axis | 2 |
| Treatment effects with SE (individual level) x-axis | 3 |
| Treatment effects with SE (individual level) x-axis | 4 |
| Treatment effects with SE (individual level) x-axis | 5 |
| Treatment effects with SE (individual level) x-axis | 6 |
| Treatment effects with SE (individual level) x-axis | 7 |
| Treatment effects with SE (individual level) x-axis | 8 |
| Treatment effects with SE (team level) x-axis | 0 |
| Treatment effects with SE (team level) x-axis | 1 |
| Treatment effects with SE (team level) x-axis | 2 |
| Treatment effects with SE (team level) x-axis | 3 |
| Treatment effects with SE (team level) x-axis | 4 |
| Treatment effects with SE (team level) x-axis | 5 |
| Treatment effects with SE (team level) x-axis | 6 |
| Treatment effects with SE (team level) x-axis | 7 |
| Treatment effects with SE (team level) x-axis | 8 |
| Treatment effects with SE (team level) x-axis | 9 |
| Treatment effects with SE (team level) x-axis | 10 |

Numbers found on the page: 20/20.

### Numbers stated in the text

- p. 3 ✓ “We study 316 employees across 42 teams, randomly assigning teams to receive access to a “grounded” GenAI tool tailored to the firm’s knowledge base (treatment) or to work as usual without access to such a tool (control).” — Sample size and experiment arms
- p. 10 ✓ “In total, there were 333 employees in these roles.” — Initial population size
- p. 10 ✓ “Eventually, 318 employees responded to the survey (316 with a response in both, pre- and post-treatment assessment) and participated actively and voluntarily in the experiment.” — Final sample sizes and responses
- p. 10 ✓ “We randomly assigned each of the 42 teams in the organization to either the experimental condition (GenAI implementation) or the control condition (business as usual) using a computerized random draw to ensure impartial assignment.” — Unit of randomization and total teams
- p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” — Assignment distribution across arms
- p. 11 ✓ “Participants consisted of 217 generalists, 67 specialists and 34 managers.” — Sample breakdown by role
- p. 11 ✓ “Within the experimental group, there were 137 generalists, 38 specialists and 22 managers; in the control group, there were 80 generalists, 29 specialists and 12 managers.” — Role breakdown across arms
- p. 11 ✓ “Overall, about 37% of participants were female.” — Gender demographics
- p. 12 ✓ “Participation in the surveys was voluntary and confidential, but we achieved high response rates: 95.5% (318 out of 333) for the first survey and 95.2% (317 out of 333) for the second.” — Survey response rates
- p. 12 ✓ “We collected answers from 318 individuals, but two respondents only had one answer each in the pre- or post-treatment survey.” — Missing data
- p. 12 ✓ “Therefore, the final sample size was 316 (all of whom provided both pre- and post-intervention responses).” — Final sample size
- p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” — Analytical sample size
- p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” — Effect on collaboration degree centrality
- p. 14 ✓ “For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to” — Effect on knowledge degree centrality
- p. 15 ✓ “Degree centrality increased by 7.34 for specialists and by 8.71 for generalists, in-degree centrality increased by 3.26 for specialists and by 4.45 for generalists, and out-degree centrality increased by 4.08 for specialists and by 4.26 for generalists as highlighted in Table 2b and 2c.” — Effect on collaboration centrality by role
- p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” — Interaction effects on collaboration centrality
- p. 16 ✓ “Results for the knowledge network indicate specialists experienced an increase of 6.26 in their in-degree centrality whereas generalists only experienced an increase of 2.28.” — Effect on knowledge in-degree centrality by role
- p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” — Interaction effect on knowledge in-degree centrality
- p. 16 ✓ “Degree centrality increased by 9.76 for specialists and by 4.74 for generalists and out-degree centrality increased by 3.50 for specialists and by 2.46 for generalists.” — Effect on knowledge degree and out-degree by role
- p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” — Effect on output for generalists
- p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” — Effect on output for specialists
- p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” — Interaction effect on output
- p. 18 ✓ “Notably, even though the percentage increase in output for generalists (28.3%) is only marginally higher than that for specialists (26.4%), this is because of their different baselines.” — Percentage increase in output by role
- p. 18 ✓ “To provide additional insight into the mechanisms underlying these quantitative patterns, we conducted a small set of follow‑up interviews with employees in the treatment group (seven generalists and six specialists).” — Qualitative sample size

## c. The estimates mapped to the estimands

### est_kn_degree_1 — In task_1, T1 versus C on kn_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree | Welch t-test on pre-treatment difference | 121 | 3.793 |  | 197 | 4.178 |  | 318 | 0.384 | 0.384 | mean_difference | ties |  |  | 0.285 |  | 1.070 |  | p. 35 ✓ “Know degree \| 3.793 \| 4.178 \| 0.384 \| 1.070 \| 290.1 \| .285” |  |
| est_kn_degree_1_tab2 | supporting | Table 2a, panel Knowledge networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 3.824 | 2.874 |  | 4.178 | 3.473 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Degree 3.824 4.178 4.664 9.391 (2.874) (3.473) (2.832) (9.192” |  |

*Why est_kn_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_degree_2 — In task_1, T1 versus C on kn_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_2_tab2 | main | Table 2a, panel Knowledge networks, col Mcontrol.post, row Degree | Descriptive levels |  | 4.664 | 2.832 |  | 9.391 | 9.192 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Degree 3.824 4.178 4.664 9.391 (2.874) (3.473) (2.832) (9.192” |  |

*Why est_kn_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_kn_degree_3 — In task_1, T1 versus C on kn_degree, for full sample, at post-pre difference

*No estimate mapped.*

### est_kn_degree_4 — In task_1, T1 versus C on kn_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_4_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 2.692 | 2.217 |  | 2.606 | 1.313 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Degree 2.692 2.606 3.462 7.350 (2.217) (1.313) (2.322) (7.992” |  |

*Why est_kn_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_degree_5 — In task_1, T1 versus C on kn_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_5_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.post, row Degree | Descriptive levels |  | 3.462 | 2.322 |  | 7.35 | 7.992 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Degree 2.692 2.606 3.462 7.350 (2.217) (1.313) (2.322) (7.992” |  |

*Why est_kn_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_degree_6 — In task_1, T1 versus C on kn_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_6_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 5.759 | 2.415 |  | 7.789 | 3.441 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Degree 5.759 7.789 6.862 17.553 (2.415) (3.441) (1.995) (10.757” |  |

*Why est_kn_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_degree_7 — In task_1, T1 versus C on kn_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_7_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.post, row Degree | Descriptive levels |  | 6.862 | 1.995 |  | 17.553 | 10.757 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Degree 5.759 7.789 6.862 17.553 (2.415) (3.441) (1.995) (10.757” |  |

*Why est_kn_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_degree_8 — In task_1, T1 versus C on kn_degree, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### est_kn_degree_9 — In task_1, T1 versus C on kn_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree | Welch t-test on pre-treatment difference | 17 | 4.666 |  | 25 | 5.377 |  | 42 | 0.711 | 0.711 | mean_difference | ties |  |  | 0.398 |  | 0.854 |  | p. 35 ✓ “Know degree \| 4.666 \| 5.377 \| 0.711 \| 0.854 \| 40.4 \| .398” |  |

*Why est_kn_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_degree_10 — In task_1, T1 versus C on kn_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_kn_in_degree_1 — In task_1, T1 versus C on kn_in_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn | Welch t-test on pre-treatment difference | 121 | 1.909 |  | 197 | 2.076 |  | 318 | 0.167 | 0.167 | mean_difference | ties |  |  | 0.643 |  | 0.464 |  | p. 35 ✓ “KnowIn \| 1.909 \| 2.076 \| 0.167 \| 0.464 \| 285.0 \| .643” |  |
| est_kn_in_degree_1_tab2 | supporting | Table 2a, panel Knowledge networks, col Mcontrol.pre, row In-degree | Descriptive levels |  | 1.941 | 2.92 |  | 2.076 | 3.425 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “In-degree 1.941 2.076 2.261 4.711 (2.92) (3.425) (2.883) (8.212” |  |

*Why est_kn_in_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_in_degree_2 — In task_1, T1 versus C on kn_in_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_2_tab2 | main | Table 2a, panel Knowledge networks, col Mcontrol.post, row In-degree | Descriptive levels |  | 2.261 | 2.883 |  | 4.711 | 8.212 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “In-degree 1.941 2.076 2.261 4.711 (2.92) (3.425) (2.883) (8.212” |  |

*Why est_kn_in_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_kn_in_degree_3 — In task_1, T1 versus C on kn_in_degree, for full sample, at post-pre difference

*No estimate mapped.*

### est_kn_in_degree_4 — In task_1, T1 versus C on kn_in_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_4_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.pre, row In-Degree | Descriptive levels |  | 0.5 | 1.884 |  | 0.299 | 0.869 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “In-Degree 0.500 0.299 0.821 2.584 (1.884) (0.869) (1.884) (6.975” |  |

*Why est_kn_in_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_in_degree_5 — In task_1, T1 versus C on kn_in_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_5_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.post, row In-Degree | Descriptive levels |  | 0.821 | 1.884 |  | 2.584 | 6.975 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “In-Degree 0.500 0.299 0.821 2.584 (1.884) (0.869) (1.884) (6.975” |  |

*Why est_kn_in_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_in_degree_6 — In task_1, T1 versus C on kn_in_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_6_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.pre, row In-Degree | Descriptive levels |  | 4.586 | 2.368 |  | 6.211 | 3.239 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “In-Degree 4.586 6.211 4.931 12.474 (2.368) (3.239) (2.086) (9.599” |  |

*Why est_kn_in_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_in_degree_7 — In task_1, T1 versus C on kn_in_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_7_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.post, row In-Degree | Descriptive levels |  | 4.931 | 2.086 |  | 12.474 | 9.599 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “In-Degree 4.586 6.211 4.931 12.474 (2.368) (3.239) (2.086) (9.599” |  |

*Why est_kn_in_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_in_degree_8 — In task_1, T1 versus C on kn_in_degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_8_text | main | text | Interaction of treatment and generalist status |  |  |  |  |  |  |  | -3.954 | -3.954 | interaction | ties |  |  |  | < .05 |  |  | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain” |  |

*Why est_kn_in_degree_8_text is the main estimate:* Reported in text as interaction effect.

### est_kn_in_degree_9 — In task_1, T1 versus C on kn_in_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_in_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn | Welch t-test on pre-treatment difference | 17 | 3.127 |  | 25 | 3.421 |  | 42 | 0.294 | 0.294 | mean_difference | ties |  |  | 0.759 |  | 0.309 |  | p. 35 ✓ “KnowIn \| 3.127 \| 3.421 \| 0.294 \| 0.309 \| 40.9 \| .759” |  |

*Why est_kn_in_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_in_degree_10 — In task_1, T1 versus C on kn_in_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_kn_out_degree_1 — In task_1, T1 versus C on kn_out_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut | Welch t-test on pre-treatment difference | 121 | 1.884 |  | 197 | 2.102 |  | 318 | 0.217 | 0.217 | mean_difference | ties |  |  | 0.131 |  | 1.513 |  | p. 35 ✓ “KnowOut \| 1.884 \| 2.102 \| 0.217 \| 1.513 \| 244.1 \| .131” |  |
| est_kn_out_degree_1_tab2 | supporting | Table 2a, panel Knowledge networks, col Mcontrol.pre, row Out-degree | Descriptive levels |  | 1.882 | 1.276 |  | 2.102 | 1.203 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Out-degree 1.882 2.102 2.403 4.680 (1.276) (1.203) (1.361) (2.218” |  |

*Why est_kn_out_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_out_degree_2 — In task_1, T1 versus C on kn_out_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_2_tab2 | main | Table 2a, panel Knowledge networks, col Mcontrol.post, row Out-degree | Descriptive levels |  | 2.403 | 1.361 |  | 4.68 | 2.218 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Out-degree 1.882 2.102 2.403 4.680 (1.276) (1.203) (1.361) (2.218” |  |

*Why est_kn_out_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_kn_out_degree_3 — In task_1, T1 versus C on kn_out_degree, for full sample, at post-pre difference

*No estimate mapped.*

### est_kn_out_degree_4 — In task_1, T1 versus C on kn_out_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_4_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Out-Degree | Descriptive levels |  | 2.192 | 1.162 |  | 2.307 | 1.054 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Out-Degree 2.192 2.307 2.641 4.766 (1.162) (1.054) (1.45) (2.22” |  |

*Why est_kn_out_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_out_degree_5 — In task_1, T1 versus C on kn_out_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_5_tab2b | main | Table 2b, panel Knowledge networks, col Mcontrol.post, row Out-Degree | Descriptive levels |  | 2.641 | 1.45 |  | 4.766 | 2.22 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Out-Degree 2.192 2.307 2.641 4.766 (1.162) (1.054) (1.45) (2.22” |  |

*Why est_kn_out_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_kn_out_degree_6 — In task_1, T1 versus C on kn_out_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_6_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Out-Degree | Descriptive levels |  | 1.172 | 0.71 |  | 1.579 | 1.13 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Out-Degree 1.172 1.579 1.931 5.079 (0.71) (1.13) (0.883) (2.097” |  |

*Why est_kn_out_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_out_degree_7 — In task_1, T1 versus C on kn_out_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_7_tab2c | main | Table 2c, panel Knowledge networks, col Mcontrol.post, row Out-Degree | Descriptive levels |  | 1.931 | 0.883 |  | 5.079 | 2.097 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Out-Degree 1.172 1.579 1.931 5.079 (0.71) (1.13) (0.883) (2.097” |  |

*Why est_kn_out_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_kn_out_degree_8 — In task_1, T1 versus C on kn_out_degree, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### est_kn_out_degree_9 — In task_1, T1 versus C on kn_out_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_kn_out_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut | Welch t-test on pre-treatment difference | 17 | 1.539 |  | 25 | 1.956 |  | 42 | 0.417 | 0.417 | mean_difference | ties |  |  | 0.127 |  | 1.556 |  | p. 35 ✓ “KnowOut \| 1.539 \| 1.956 \| 0.417 \| 1.556 \| 40.9 \| .127” |  |

*Why est_kn_out_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_kn_out_degree_10 — In task_1, T1 versus C on kn_out_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_col_degree_1 — In task_1, T1 versus C on col_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree | Welch t-test on pre-treatment difference | 121 | 9.471 |  | 197 | 10.655 |  | 318 | 1.184 | 1.184 | mean_difference | ties |  |  | 0.093 |  | 1.687 |  | p. 35 ✓ “Col degree \| 9.471 \| 10.655 \| 1.184 \| 1.687 \| 293.9 \| .093” |  |
| est_col_degree_1_tab2 | supporting | Table 2a, panel Collaboration networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 9.571 | 5.518 |  | 10.655 | 6.875 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Degree 9.571 10.655 10.689 18.426 (5.518) (6.875) (5.499) (11.985” |  |

*Why est_col_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_degree_2 — In task_1, T1 versus C on col_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_2_tab2 | main | Table 2a, panel Collaboration networks, col Mcontrol.post, row Degree | Descriptive levels |  | 10.689 | 5.499 |  | 18.426 | 11.985 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Degree 9.571 10.655 10.689 18.426 (5.518) (6.875) (5.499) (11.985” |  |

*Why est_col_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_col_degree_3 — In task_1, T1 versus C on col_degree, for full sample, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_3_text | main | text | Regression on outcome differences |  |  |  |  |  |  |  | 6.65 | 6.65 | difference_in_differences | ties |  |  |  | < .001 |  |  | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001). Similar patterns are observed for in-degree and” |  |

*Why est_col_degree_3_text is the main estimate:* Quoted in text as the main effect on collaboration networks.

### est_col_degree_4 — In task_1, T1 versus C on col_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_4_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 9.526 | 5.839 |  | 9.701 | 5.745 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Degree 9.526 9.701 11.090 18.409 (5.839) (5.745) (5.636) (12.22” |  |

*Why est_col_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_degree_5 — In task_1, T1 versus C on col_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_5_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.post, row Degree | Descriptive levels |  | 11.09 | 5.636 |  | 18.409 | 12.22 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Degree 9.526 9.701 11.090 18.409 (5.839) (5.745) (5.636) (12.22” |  |

*Why est_col_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_degree_6 — In task_1, T1 versus C on col_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_6_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Degree | Descriptive levels |  | 7.69 | 2.606 |  | 9.105 | 5.598 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Degree 7.690 9.105 7.586 16.447 (2.606) (5.598) (2.542) (10.724” |  |

*Why est_col_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_degree_7 — In task_1, T1 versus C on col_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_7_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.post, row Degree | Descriptive levels |  | 7.586 | 2.542 |  | 16.447 | 10.724 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Degree 7.690 9.105 7.586 16.447 (2.606) (5.598) (2.542) (10.724” |  |

*Why est_col_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_degree_8 — In task_1, T1 versus C on col_degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_8_text | main | text | Interaction of treatment and generalist status |  |  |  |  |  |  |  | -0.151 | -0.151 | interaction | ties |  |  |  | > .10 |  |  | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10” |  |

*Why est_col_degree_8_text is the main estimate:* Reported in text as interaction effect.

### est_col_degree_9 — In task_1, T1 versus C on col_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree | Welch t-test on pre-treatment difference | 17 | 8.674 |  | 25 | 9.997 |  | 42 | 1.323 | 1.323 | mean_difference | ties |  |  | 0.205 |  | 1.290 |  | p. 35 ✓ “Col degree \| 8.674 \| 9.997 \| 1.323 \| 1.290 \| 39.4 \| .205” |  |

*Why est_col_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_degree_10 — In task_1, T1 versus C on col_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_col_in_degree_1 — In task_1, T1 versus C on col_in_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn | Welch t-test on pre-treatment difference | 121 | 4.752 |  | 197 | 5.289 |  | 318 | 0.537 | 0.537 | mean_difference | ties |  |  | 0.283 |  | 1.077 |  | p. 35 ✓ “ColIn \| 4.752 \| 5.289 \| 0.537 \| 1.077 \| 285.5 \| .283” |  |
| est_col_in_degree_1_tab2 | supporting | Table 2a, panel Collaboration networks, col Mcontrol.pre, row In-degree | Descriptive levels |  | 4.815 | 4.029 |  | 5.289 | 4.759 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “In-degree 4.815 5.289 5.311 9.178 (4.029) (4.759) (3.933) (9” |  |

*Why est_col_in_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_in_degree_2 — In task_1, T1 versus C on col_in_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_2_tab2 | main | Table 2a, panel Collaboration networks, col Mcontrol.post, row In-degree | Descriptive levels |  | 5.311 | 3.933 |  | 9.178 | 9.0 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “In-degree 4.815 5.289 5.311 9.178 (4.029) (4.759) (3.933) (9” |  |

*Why est_col_in_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_col_in_degree_3 — In task_1, T1 versus C on col_in_degree, for full sample, at post-pre difference

*No estimate mapped.*

### est_col_in_degree_4 — In task_1, T1 versus C on col_in_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_4_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.pre, row In-Degree | Descriptive levels |  | 4.474 | 4.474 |  | 4.336 | 4.253 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “In-Degree 4.474 4.336 5.218 8.788 (4.474) (4.253) (4.25) (9.529” |  |

*Why est_col_in_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_in_degree_5 — In task_1, T1 versus C on col_in_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_5_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.post, row In-Degree | Descriptive levels |  | 5.218 | 4.25 |  | 8.788 | 9.529 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “In-Degree 4.474 4.336 5.218 8.788 (4.474) (4.253) (4.25) (9.529” |  |

*Why est_col_in_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_in_degree_6 — In task_1, T1 versus C on col_in_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_6_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.pre, row In-Degree | Descriptive levels |  | 4.276 | 1.925 |  | 5.132 | 3.55 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “In-Degree 4.276 5.132 4.034 8.395 (1.925) (3.55) (1.86) (6.033” |  |

*Why est_col_in_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_in_degree_7 — In task_1, T1 versus C on col_in_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_7_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.post, row In-Degree | Descriptive levels |  | 4.034 | 1.86 |  | 8.395 | 6.033 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “In-Degree 4.276 5.132 4.034 8.395 (1.925) (3.55) (1.86) (6.033” |  |

*Why est_col_in_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_in_degree_8 — In task_1, T1 versus C on col_in_degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_8_text | main | text | Interaction of treatment and generalist status |  |  |  |  |  |  |  | 0.204 | 0.204 | interaction | ties |  |  |  | > .10 |  |  | p. 15 ✓ “...in-degree centrality (b = 0.204; p > .10)...” |  |

*Why est_col_in_degree_8_text is the main estimate:* Reported in text as interaction effect.

### est_col_in_degree_9 — In task_1, T1 versus C on col_in_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_in_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn | Welch t-test on pre-treatment difference | 17 | 4.46 |  | 25 | 5.278 |  | 42 | 0.818 | 0.818 | mean_difference | ties |  |  | 0.24 |  | 1.193 |  | p. 35 ✓ “ColIn \| 4.460 \| 5.278 \| 0.818 \| 1.193 \| 39.5 \| .240” |  |

*Why est_col_in_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_in_degree_10 — In task_1, T1 versus C on col_in_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_col_out_degree_1 — In task_1, T1 versus C on col_out_degree, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut | Welch t-test on pre-treatment difference | 121 | 4.719 |  | 197 | 5.365 |  | 318 | 0.646 | 0.646 | mean_difference | ties |  |  | 0.08 |  | 1.759 |  | p. 35 ✓ “ColOut \| 4.719 \| 5.365 \| 0.646 \| 1.759 \| 273.0 \| .080” |  |
| est_col_out_degree_1_tab2 | supporting | Table 2a, panel Collaboration networks, col Mcontrol.pre, row Out-degree | Descriptive levels |  | 4.756 | 3.064 |  | 5.365 | 3.372 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Out-degree 4.756 5.365 5.378 9.249 (3.064) (3.372) (2.98) (4.927” |  |

*Why est_col_out_degree_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_out_degree_2 — In task_1, T1 versus C on col_out_degree, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_2_tab2 | main | Table 2a, panel Collaboration networks, col Mcontrol.post, row Out-degree | Descriptive levels |  | 5.378 | 2.98 |  | 9.249 | 4.927 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Out-degree 4.756 5.365 5.378 9.249 (3.064) (3.372) (2.98) (4.927” |  |

*Why est_col_out_degree_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_col_out_degree_3 — In task_1, T1 versus C on col_out_degree, for full sample, at post-pre difference

*No estimate mapped.*

### est_col_out_degree_4 — In task_1, T1 versus C on col_out_degree, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_4_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Out-Degree | Descriptive levels |  | 5.051 | 2.984 |  | 5.365 | 2.708 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Out-Degree 5.051 5.365 5.872 9.620 (2.984) (2.708) (2.88) (4.614” |  |

*Why est_col_out_degree_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_out_degree_5 — In task_1, T1 versus C on col_out_degree, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_5_tab2b | main | Table 2b, panel Collaboration networks, col Mcontrol.post, row Out-Degree | Descriptive levels |  | 5.872 | 2.88 |  | 9.62 | 4.614 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Out-Degree 5.051 5.365 5.872 9.620 (2.984) (2.708) (2.88) (4.614” |  |

*Why est_col_out_degree_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_col_out_degree_6 — In task_1, T1 versus C on col_out_degree, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_6_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Out-Degree | Descriptive levels |  | 3.414 | 1.88 |  | 3.974 | 3.275 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Out-Degree 3.414 3.974 3.552 8.053 (1.88) (3.275) (1.862) (5.844” |  |

*Why est_col_out_degree_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_out_degree_7 — In task_1, T1 versus C on col_out_degree, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_7_tab2c | main | Table 2c, panel Collaboration networks, col Mcontrol.post, row Out-Degree | Descriptive levels |  | 3.552 | 1.862 |  | 8.053 | 5.844 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Out-Degree 3.414 3.974 3.552 8.053 (1.88) (3.275) (1.862) (5.844” |  |

*Why est_col_out_degree_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_col_out_degree_8 — In task_1, T1 versus C on col_out_degree, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_8_text | main | text | Interaction of treatment and generalist status |  |  |  |  |  |  |  | -0.506 | -0.506 | interaction | ties |  |  |  | > .10 |  |  | p. 15 ✓ “...or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_col_out_degree_8_text is the main estimate:* Reported in text as interaction effect.

### est_col_out_degree_9 — In task_1, T1 versus C on col_out_degree, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_col_out_degree_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut | Welch t-test on pre-treatment difference | 17 | 4.214 |  | 25 | 4.719 |  | 42 | 0.505 | 0.505 | mean_difference | ties |  |  | 0.416 |  | 0.822 |  | p. 35 ✓ “ColOut \| 4.214 \| 4.719 \| 0.505 \| 0.822 \| 40.3 \| .416” |  |

*Why est_col_out_degree_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_col_out_degree_10 — In task_1, T1 versus C on col_out_degree, for team level, at post-pre difference

*No estimate mapped.*

### est_satisfaction_1 — In task_1, T1 versus C on satisfaction, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction | Welch t-test on pre-treatment difference | 121 | 3.314 |  | 197 | 3.244 |  | 318 | -0.070 | -0.07 | mean_difference | scale |  |  | 0.69 |  | -0.399 |  | p. 35 ✓ “Satisfaction \| 3.314 \| 3.244 \| -0.070 \| -0.399 \| 251.8 \| .690” |  |
| est_satisfaction_1_tab2 | supporting | Table 2a, col Mcontrol.pre, row Satisfaction | Descriptive levels |  | 3.303 | 1.537 |  | 3.244 | 1.515 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Satisfaction 3.303 3.244 3.336 4.873 (1.537) (1.515) (1.445) (1.473” |  |

*Why est_satisfaction_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_satisfaction_2 — In task_1, T1 versus C on satisfaction, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_2_tab2 | main | Table 2a, col Mcontrol.post, row Satisfaction | Descriptive levels |  | 3.336 | 1.445 |  | 4.873 | 1.473 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Satisfaction 3.303 3.244 3.336 4.873 (1.537) (1.515) (1.445) (1.473” |  |

*Why est_satisfaction_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_satisfaction_3 — In task_1, T1 versus C on satisfaction, for full sample, at post-pre difference

*No estimate mapped.*

### est_satisfaction_4 — In task_1, T1 versus C on satisfaction, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_4_tab2b | main | Table 2b, col Mcontrol.pre, row Satisfaction | Descriptive levels |  | 2.872 | 1.506 |  | 2.912 | 1.447 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Satisfaction 2.872 2.912 2.885 4.839 (1.506) (1.447) (1.328) (1.501” |  |

*Why est_satisfaction_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_satisfaction_5 — In task_1, T1 versus C on satisfaction, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_5_tab2b | main | Table 2b, col Mcontrol.post, row Satisfaction | Descriptive levels |  | 2.885 | 1.328 |  | 4.839 | 1.501 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Satisfaction 2.872 2.912 2.885 4.839 (1.506) (1.447) (1.328) (1.501” |  |

*Why est_satisfaction_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_satisfaction_6 — In task_1, T1 versus C on satisfaction, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_6_tab2c | main | Table 2c, col Mcontrol.pre, row Satisfaction | Descriptive levels |  | 4.034 | 1.295 |  | 4.132 | 1.318 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Satisfaction 4.034 4.132 4.069 5.500 (1.295) (1.318) (1.251) (1.033” |  |

*Why est_satisfaction_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_satisfaction_7 — In task_1, T1 versus C on satisfaction, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_7_tab2c | main | Table 2c, col Mcontrol.post, row Satisfaction | Descriptive levels |  | 4.069 | 1.251 |  | 5.5 | 1.033 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Satisfaction 4.034 4.132 4.069 5.500 (1.295) (1.318) (1.251) (1.033” |  |

*Why est_satisfaction_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_satisfaction_8 — In task_1, T1 versus C on satisfaction, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### est_satisfaction_9 — In task_1, T1 versus C on satisfaction, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_satisfaction_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction | Welch t-test on pre-treatment difference | 17 | 3.66 |  | 25 | 3.632 |  | 42 | -0.028 | -0.028 | mean_difference | scale |  |  | 0.93 |  | -0.089 |  | p. 35 ✓ “Satisfaction \| 3.660 \| 3.632 \| -0.028 \| -0.089 \| 36.6 \| .930” |  |

*Why est_satisfaction_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_satisfaction_10 — In task_1, T1 versus C on satisfaction, for team level, at post-pre difference

*No estimate mapped.*

### est_projects_1 — In task_1, T1 versus C on projects, for full sample, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_1_tab1 | main | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects | Welch t-test on pre-treatment difference | 121 | 8.901 |  | 197 | 9.934 |  | 318 | 1.033 | 1.033 | mean_difference | projects |  |  | 0.118 |  | 1.568 |  | p. 35 ✓ “Projects \| 8.901 \| 9.934 \| 1.033 \| 1.568 \| 263.9 \| .118” |  |
| est_projects_1_tab2 | supporting | Table 2a, col Mcontrol.pre, row Projects | Descriptive levels |  | 8.731 | 5.478 |  | 9.934 | 5.881 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Projects 8.731 9.934 8.387 12.706 (5.478) (5.881) (5.753) (6.9” |  |

*Why est_projects_1_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_projects_2 — In task_1, T1 versus C on projects, for full sample, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_2_tab2 | main | Table 2a, col Mcontrol.post, row Projects | Descriptive levels |  | 8.387 | 5.753 |  | 12.706 | 6.9 |  |  |  |  |  |  |  |  |  |  |  | p. 36 ✓ “Projects 8.731 9.934 8.387 12.706 (5.478) (5.881) (5.753) (6.9” |  |

*Why est_projects_2_tab2 is the main estimate:* Only estimate reported for this estimand.

### est_projects_3 — In task_1, T1 versus C on projects, for full sample, at post-pre difference

*No estimate mapped.*

### est_projects_4 — In task_1, T1 versus C on projects, for Generalists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_4_tab2b | main | Table 2b, col Mcontrol.pre, row Projects | Descriptive levels |  | 11.577 | 4.534 |  | 12.701 | 4.629 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Projects 11.577 12.701 11.218 16.299 (4.534) (4.629) (5.018) (4.632” |  |

*Why est_projects_4_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_projects_5 — In task_1, T1 versus C on projects, for Generalists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_5_tab2b | main | Table 2b, col Mcontrol.post, row Projects | Descriptive levels |  | 11.218 | 5.018 |  | 16.299 | 4.632 |  |  |  |  |  |  |  |  |  |  |  | p. 37 ✓ “Projects 11.577 12.701 11.218 16.299 (4.534) (4.629) (5.018) (4.632” |  |

*Why est_projects_5_tab2b is the main estimate:* Only estimate reported for this estimand.

### est_projects_6 — In task_1, T1 versus C on projects, for Specialists, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_6_tab2c | main | Table 2c, col Mcontrol.pre, row Projects | Descriptive levels |  | 3.828 | 1.733 |  | 4.289 | 3.083 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Projects 3.828 4.289 3.483 5.421 (1.733) (3.083) (2.08) (3.583” |  |

*Why est_projects_6_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_projects_7 — In task_1, T1 versus C on projects, for Specialists, at post-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_7_tab2c | main | Table 2c, col Mcontrol.post, row Projects | Descriptive levels |  | 3.483 | 2.08 |  | 5.421 | 3.583 |  |  |  |  |  |  |  |  |  |  |  | p. 38 ✓ “Projects 3.828 4.289 3.483 5.421 (1.733) (3.083) (2.08) (3.583” |  |

*Why est_projects_7_tab2c is the main estimate:* Only estimate reported for this estimand.

### est_projects_8 — In task_1, T1 versus C on projects, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_8_text | main | text | Interaction of treatment and generalist status |  |  |  |  |  |  |  | 2.48 | 2.48 | interaction | projects |  |  |  | < .01 |  |  | p. 18 ✓ “p < .001). As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists” |  |

*Why est_projects_8_text is the main estimate:* Reported in text as interaction effect.

### est_projects_9 — In task_1, T1 versus C on projects, for team level, at pre-treatment

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_projects_9_tab1 | main | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects | Welch t-test on pre-treatment difference | 17 | 6.764 |  | 25 | 7.916 |  | 42 | 1.153 | 1.153 | mean_difference | projects |  |  | 0.435 |  | 0.788 |  | p. 35 ✓ “Projects \| 6.764 \| 7.916 \| 1.153 \| 0.788 \| 39.8 \| .435” |  |

*Why est_projects_9_tab1 is the main estimate:* Covariate balance check explicitly testing the pre-treatment difference.

### est_projects_10 — In task_1, T1 versus C on projects, for team level, at post-pre difference

*No estimate mapped.*

### Estimands without a number

- est_kn_degree_3: Table 4a is not transcribed
- est_kn_in_degree_3: Table 4a is not transcribed
- est_kn_out_degree_3: Table 4a is not transcribed
- est_col_in_degree_3: Table 4a is not transcribed
- est_col_out_degree_3: Table 4a is not transcribed
- est_satisfaction_3: Table 4a is not transcribed
- est_projects_3: Table 4a is not transcribed
- est_kn_degree_8: Table 4b is not transcribed and text lacks number
- est_kn_out_degree_8: Table 4b is not transcribed and text lacks number
- est_satisfaction_8: Table 4b is not transcribed and text lacks number
- est_kn_degree_10: Figure 2 prints no numbers
- est_kn_in_degree_10: Figure 2 prints no numbers
- est_kn_out_degree_10: Figure 2 prints no numbers
- est_col_degree_10: Figure 2 prints no numbers
- est_col_in_degree_10: Figure 2 prints no numbers
- est_col_out_degree_10: Figure 2 prints no numbers
- est_satisfaction_10: Figure 2 prints no numbers
- est_projects_10: Figure 2 prints no numbers

### Effect estimates in the exhibits that belong to no estimand

- text, p. 18: Pre-post difference in projects managed for Generalists in the AI arm
- text, p. 18: Pre-post difference in projects managed for Specialists in the AI arm
- text, p. 15: Pre-post changes in collaboration centrality for specialists and generalists in the AI arm
- text, p. 16: Pre-post changes in knowledge in-degree centrality for specialists and generalists in the AI arm
- text, p. 16: Pre-post changes in knowledge degree and out-degree centrality for specialists and generalists in the AI arm

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 14 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | 2024 (p. 11 ✓) |
| period_start_month | 9 |
| period_end_year | null (p. 11 ✓) |
| period_end_month | null |
| sample_size | 316 (p. 10 ✓) |
| preregistered | "not_stated" |
| incentivized | "not_stated" |
| focus_topic | "other" [proposed: networks for collaboration and knowledge sharing] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The experiment randomizes GenAI access at the team level but analyzes outcomes at the individual level." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "regular work tasks" |
| task_label | "other" [proposed: daily work tasks] (p. 9 ✓) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Field experiment measuring natural work output and network centrality, not a standardized lab task." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control group" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "teams in the control group" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Central Europe"] (p. 1 ✓) |
| n_arm | 121 (p. 10 ✓) |
| arm_description | "Business as usual without access to the AI tool" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Treatment group" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "teams in the treatment group" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 1 ✓) |
| countries | ["Central Europe"] (p. 1 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "Access to a grounded GenAI assistant customized with organization-specific knowledge" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and eventually GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 10 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 132 result row(s) (62 reference-arm rows, 124 marked main). Quotes found: 243/243.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Knowledge networks degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 3.793 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree |
| T1 | T1 | C | Knowledge networks degree centrality | full sample | pre-treatment | main | ✓ | 197 | 4.178 |  | 0.384 |  | 0.285 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree |
| T1 | C |  | Knowledge networks in-degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 1.909 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn |
| T1 | T1 | C | Knowledge networks in-degree centrality | full sample | pre-treatment | main | ✓ | 197 | 2.076 |  | 0.167 |  | 0.643 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn |
| T1 | C |  | Knowledge networks out-degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 1.884 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut |
| T1 | T1 | C | Knowledge networks out-degree centrality | full sample | pre-treatment | main | ✓ | 197 | 2.102 |  | 0.217 |  | 0.131 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut |
| T1 | C |  | Collaboration networks degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 9.471 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree |
| T1 | T1 | C | Collaboration networks degree centrality | full sample | pre-treatment | main | ✓ | 197 | 10.655 |  | 1.184 |  | 0.093 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree |
| T1 | C |  | Collaboration networks in-degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 4.752 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn |
| T1 | T1 | C | Collaboration networks in-degree centrality | full sample | pre-treatment | main | ✓ | 197 | 5.289 |  | 0.537 |  | 0.283 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn |
| T1 | C |  | Collaboration networks out-degree centrality | full sample | pre-treatment | reference | ✓ | 121 | 4.719 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut |
| T1 | T1 | C | Collaboration networks out-degree centrality | full sample | pre-treatment | main | ✓ | 197 | 5.365 |  | 0.646 |  | 0.08 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut |
| T1 | C |  | Satisfaction with knowledge access | full sample | pre-treatment | reference | ✓ | 121 | 3.314 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | full sample | pre-treatment | main | ✓ | 197 | 3.244 |  | -0.070 |  | 0.69 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction |
| T1 | C |  | Projects managed | full sample | pre-treatment | reference | ✓ | 121 | 8.901 |  |  |  |  | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects |
| T1 | T1 | C | Projects managed | full sample | pre-treatment | main | ✓ | 197 | 9.934 |  | 1.033 |  | 0.118 | Table 1, panel Overview of covariate balance at the individual level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects |
| T1 | C |  | Knowledge networks degree centrality | team level | pre-treatment | reference | ✓ | 17 | 4.666 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree |
| T1 | T1 | C | Knowledge networks degree centrality | team level | pre-treatment | main | ✓ | 25 | 5.377 |  | 0.711 |  | 0.398 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Know degree |
| T1 | C |  | Knowledge networks in-degree centrality | team level | pre-treatment | reference | ✓ | 17 | 3.127 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn |
| T1 | T1 | C | Knowledge networks in-degree centrality | team level | pre-treatment | main | ✓ | 25 | 3.421 |  | 0.294 |  | 0.759 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowIn |
| T1 | C |  | Knowledge networks out-degree centrality | team level | pre-treatment | reference | ✓ | 17 | 1.539 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut |
| T1 | T1 | C | Knowledge networks out-degree centrality | team level | pre-treatment | main | ✓ | 25 | 1.956 |  | 0.417 |  | 0.127 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row KnowOut |
| T1 | C |  | Collaboration networks degree centrality | team level | pre-treatment | reference | ✓ | 17 | 8.674 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree |
| T1 | T1 | C | Collaboration networks degree centrality | team level | pre-treatment | main | ✓ | 25 | 9.997 |  | 1.323 |  | 0.205 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Col degree |
| T1 | C |  | Collaboration networks in-degree centrality | team level | pre-treatment | reference | ✓ | 17 | 4.46 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn |
| T1 | T1 | C | Collaboration networks in-degree centrality | team level | pre-treatment | main | ✓ | 25 | 5.278 |  | 0.818 |  | 0.24 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColIn |
| T1 | C |  | Collaboration networks out-degree centrality | team level | pre-treatment | reference | ✓ | 17 | 4.214 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut |
| T1 | T1 | C | Collaboration networks out-degree centrality | team level | pre-treatment | main | ✓ | 25 | 4.719 |  | 0.505 |  | 0.416 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row ColOut |
| T1 | C |  | Satisfaction with knowledge access | team level | pre-treatment | reference | ✓ | 17 | 3.66 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | team level | pre-treatment | main | ✓ | 25 | 3.632 |  | -0.028 |  | 0.93 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Satisfaction |
| T1 | C |  | Projects managed | team level | pre-treatment | reference | ✓ | 17 | 6.764 |  |  |  |  | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects |
| T1 | T1 | C | Projects managed | team level | pre-treatment | main | ✓ | 25 | 7.916 |  | 1.153 |  | 0.435 | Table 1, panel Overview of covariate balance at the team level (pre-treatment), col MAI.pre-Mcontrol.pre, row Projects |
| T1 | T1 | C | Knowledge networks degree centrality | full sample | pre-treatment | supporting |  |  | 4.178 | 3.473 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Knowledge networks degree centrality | full sample | post-treatment | reference | ✓ |  | 4.664 | 2.832 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Knowledge networks degree centrality | full sample | post-treatment | main | ✓ |  | 9.391 | 9.192 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | full sample | pre-treatment | supporting |  |  | 2.076 | 3.425 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.pre, row In-degree |
| T1 | C |  | Knowledge networks in-degree centrality | full sample | post-treatment | reference | ✓ |  | 2.261 | 2.883 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row In-degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | full sample | post-treatment | main | ✓ |  | 4.711 | 8.212 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row In-degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | full sample | pre-treatment | supporting |  |  | 2.102 | 1.203 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.pre, row Out-degree |
| T1 | C |  | Knowledge networks out-degree centrality | full sample | post-treatment | reference | ✓ |  | 2.403 | 1.361 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row Out-degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | full sample | post-treatment | main | ✓ |  | 4.68 | 2.218 |  |  |  | Table 2a, panel Knowledge networks, col Mcontrol.post, row Out-degree |
| T1 | T1 | C | Collaboration networks degree centrality | full sample | pre-treatment | supporting |  |  | 10.655 | 6.875 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Collaboration networks degree centrality | full sample | post-treatment | reference | ✓ |  | 10.689 | 5.499 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Collaboration networks degree centrality | full sample | post-treatment | main | ✓ |  | 18.426 | 11.985 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | full sample | pre-treatment | supporting |  |  | 5.289 | 4.759 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.pre, row In-degree |
| T1 | C |  | Collaboration networks in-degree centrality | full sample | post-treatment | reference | ✓ |  | 5.311 | 3.933 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row In-degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | full sample | post-treatment | main | ✓ |  | 9.178 | 9.0 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row In-degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | full sample | pre-treatment | supporting |  |  | 5.365 | 3.372 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.pre, row Out-degree |
| T1 | C |  | Collaboration networks out-degree centrality | full sample | post-treatment | reference | ✓ |  | 5.378 | 2.98 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row Out-degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | full sample | post-treatment | main | ✓ |  | 9.249 | 4.927 |  |  |  | Table 2a, panel Collaboration networks, col Mcontrol.post, row Out-degree |
| T1 | T1 | C | Satisfaction with knowledge access | full sample | pre-treatment | supporting |  |  | 3.244 | 1.515 |  |  |  | Table 2a, col Mcontrol.pre, row Satisfaction |
| T1 | C |  | Satisfaction with knowledge access | full sample | post-treatment | reference | ✓ |  | 3.336 | 1.445 |  |  |  | Table 2a, col Mcontrol.post, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | full sample | post-treatment | main | ✓ |  | 4.873 | 1.473 |  |  |  | Table 2a, col Mcontrol.post, row Satisfaction |
| T1 | T1 | C | Projects managed | full sample | pre-treatment | supporting |  |  | 9.934 | 5.881 |  |  |  | Table 2a, col Mcontrol.pre, row Projects |
| T1 | C |  | Projects managed | full sample | post-treatment | reference | ✓ |  | 8.387 | 5.753 |  |  |  | Table 2a, col Mcontrol.post, row Projects |
| T1 | T1 | C | Projects managed | full sample | post-treatment | main | ✓ |  | 12.706 | 6.9 |  |  |  | Table 2a, col Mcontrol.post, row Projects |
| T1 | C |  | Knowledge networks degree centrality | Generalists | pre-treatment | reference | ✓ |  | 2.692 | 2.217 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Degree |
| T1 | T1 | C | Knowledge networks degree centrality | Generalists | pre-treatment | main | ✓ |  | 2.606 | 1.313 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Knowledge networks degree centrality | Generalists | post-treatment | reference | ✓ |  | 3.462 | 2.322 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Knowledge networks degree centrality | Generalists | post-treatment | main | ✓ |  | 7.35 | 7.992 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | C |  | Knowledge networks in-degree centrality | Generalists | pre-treatment | reference | ✓ |  | 0.5 | 1.884 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row In-Degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | Generalists | pre-treatment | main | ✓ |  | 0.299 | 0.869 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row In-Degree |
| T1 | C |  | Knowledge networks in-degree centrality | Generalists | post-treatment | reference | ✓ |  | 0.821 | 1.884 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row In-Degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | Generalists | post-treatment | main | ✓ |  | 2.584 | 6.975 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row In-Degree |
| T1 | C |  | Knowledge networks out-degree centrality | Generalists | pre-treatment | reference | ✓ |  | 2.192 | 1.162 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Out-Degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | Generalists | pre-treatment | main | ✓ |  | 2.307 | 1.054 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.pre, row Out-Degree |
| T1 | C |  | Knowledge networks out-degree centrality | Generalists | post-treatment | reference | ✓ |  | 2.641 | 1.45 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row Out-Degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | Generalists | post-treatment | main | ✓ |  | 4.766 | 2.22 |  |  |  | Table 2b, panel Knowledge networks, col Mcontrol.post, row Out-Degree |
| T1 | C |  | Collaboration networks degree centrality | Generalists | pre-treatment | reference | ✓ |  | 9.526 | 5.839 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Degree |
| T1 | T1 | C | Collaboration networks degree centrality | Generalists | pre-treatment | main | ✓ |  | 9.701 | 5.745 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Collaboration networks degree centrality | Generalists | post-treatment | reference | ✓ |  | 11.09 | 5.636 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Collaboration networks degree centrality | Generalists | post-treatment | main | ✓ |  | 18.409 | 12.22 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | C |  | Collaboration networks in-degree centrality | Generalists | pre-treatment | reference | ✓ |  | 4.474 | 4.474 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row In-Degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | Generalists | pre-treatment | main | ✓ |  | 4.336 | 4.253 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row In-Degree |
| T1 | C |  | Collaboration networks in-degree centrality | Generalists | post-treatment | reference | ✓ |  | 5.218 | 4.25 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row In-Degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | Generalists | post-treatment | main | ✓ |  | 8.788 | 9.529 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row In-Degree |
| T1 | C |  | Collaboration networks out-degree centrality | Generalists | pre-treatment | reference | ✓ |  | 5.051 | 2.984 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Out-Degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | Generalists | pre-treatment | main | ✓ |  | 5.365 | 2.708 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.pre, row Out-Degree |
| T1 | C |  | Collaboration networks out-degree centrality | Generalists | post-treatment | reference | ✓ |  | 5.872 | 2.88 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row Out-Degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | Generalists | post-treatment | main | ✓ |  | 9.62 | 4.614 |  |  |  | Table 2b, panel Collaboration networks, col Mcontrol.post, row Out-Degree |
| T1 | C |  | Satisfaction with knowledge access | Generalists | pre-treatment | reference | ✓ |  | 2.872 | 1.506 |  |  |  | Table 2b, col Mcontrol.pre, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | Generalists | pre-treatment | main | ✓ |  | 2.912 | 1.447 |  |  |  | Table 2b, col Mcontrol.pre, row Satisfaction |
| T1 | C |  | Satisfaction with knowledge access | Generalists | post-treatment | reference | ✓ |  | 2.885 | 1.328 |  |  |  | Table 2b, col Mcontrol.post, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | Generalists | post-treatment | main | ✓ |  | 4.839 | 1.501 |  |  |  | Table 2b, col Mcontrol.post, row Satisfaction |
| T1 | C |  | Projects managed | Generalists | pre-treatment | reference | ✓ |  | 11.577 | 4.534 |  |  |  | Table 2b, col Mcontrol.pre, row Projects |
| T1 | T1 | C | Projects managed | Generalists | pre-treatment | main | ✓ |  | 12.701 | 4.629 |  |  |  | Table 2b, col Mcontrol.pre, row Projects |
| T1 | C |  | Projects managed | Generalists | post-treatment | reference | ✓ |  | 11.218 | 5.018 |  |  |  | Table 2b, col Mcontrol.post, row Projects |
| T1 | T1 | C | Projects managed | Generalists | post-treatment | main | ✓ |  | 16.299 | 4.632 |  |  |  | Table 2b, col Mcontrol.post, row Projects |
| T1 | C |  | Knowledge networks degree centrality | Specialists | pre-treatment | reference | ✓ |  | 5.759 | 2.415 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Degree |
| T1 | T1 | C | Knowledge networks degree centrality | Specialists | pre-treatment | main | ✓ |  | 7.789 | 3.441 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Knowledge networks degree centrality | Specialists | post-treatment | reference | ✓ |  | 6.862 | 1.995 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Knowledge networks degree centrality | Specialists | post-treatment | main | ✓ |  | 17.553 | 10.757 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row Degree |
| T1 | C |  | Knowledge networks in-degree centrality | Specialists | pre-treatment | reference | ✓ |  | 4.586 | 2.368 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row In-Degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | Specialists | pre-treatment | main | ✓ |  | 6.211 | 3.239 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row In-Degree |
| T1 | C |  | Knowledge networks in-degree centrality | Specialists | post-treatment | reference | ✓ |  | 4.931 | 2.086 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row In-Degree |
| T1 | T1 | C | Knowledge networks in-degree centrality | Specialists | post-treatment | main | ✓ |  | 12.474 | 9.599 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row In-Degree |
| T1 | C |  | Knowledge networks out-degree centrality | Specialists | pre-treatment | reference | ✓ |  | 1.172 | 0.71 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Out-Degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | Specialists | pre-treatment | main | ✓ |  | 1.579 | 1.13 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.pre, row Out-Degree |
| T1 | C |  | Knowledge networks out-degree centrality | Specialists | post-treatment | reference | ✓ |  | 1.931 | 0.883 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row Out-Degree |
| T1 | T1 | C | Knowledge networks out-degree centrality | Specialists | post-treatment | main | ✓ |  | 5.079 | 2.097 |  |  |  | Table 2c, panel Knowledge networks, col Mcontrol.post, row Out-Degree |
| T1 | C |  | Collaboration networks degree centrality | Specialists | pre-treatment | reference | ✓ |  | 7.69 | 2.606 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Degree |
| T1 | T1 | C | Collaboration networks degree centrality | Specialists | pre-treatment | main | ✓ |  | 9.105 | 5.598 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Degree |
| T1 | C |  | Collaboration networks degree centrality | Specialists | post-treatment | reference | ✓ |  | 7.586 | 2.542 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | T1 | C | Collaboration networks degree centrality | Specialists | post-treatment | main | ✓ |  | 16.447 | 10.724 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row Degree |
| T1 | C |  | Collaboration networks in-degree centrality | Specialists | pre-treatment | reference | ✓ |  | 4.276 | 1.925 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row In-Degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | Specialists | pre-treatment | main | ✓ |  | 5.132 | 3.55 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row In-Degree |
| T1 | C |  | Collaboration networks in-degree centrality | Specialists | post-treatment | reference | ✓ |  | 4.034 | 1.86 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row In-Degree |
| T1 | T1 | C | Collaboration networks in-degree centrality | Specialists | post-treatment | main | ✓ |  | 8.395 | 6.033 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row In-Degree |
| T1 | C |  | Collaboration networks out-degree centrality | Specialists | pre-treatment | reference | ✓ |  | 3.414 | 1.88 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Out-Degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | Specialists | pre-treatment | main | ✓ |  | 3.974 | 3.275 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.pre, row Out-Degree |
| T1 | C |  | Collaboration networks out-degree centrality | Specialists | post-treatment | reference | ✓ |  | 3.552 | 1.862 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row Out-Degree |
| T1 | T1 | C | Collaboration networks out-degree centrality | Specialists | post-treatment | main | ✓ |  | 8.053 | 5.844 |  |  |  | Table 2c, panel Collaboration networks, col Mcontrol.post, row Out-Degree |
| T1 | C |  | Satisfaction with knowledge access | Specialists | pre-treatment | reference | ✓ |  | 4.034 | 1.295 |  |  |  | Table 2c, col Mcontrol.pre, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | Specialists | pre-treatment | main | ✓ |  | 4.132 | 1.318 |  |  |  | Table 2c, col Mcontrol.pre, row Satisfaction |
| T1 | C |  | Satisfaction with knowledge access | Specialists | post-treatment | reference | ✓ |  | 4.069 | 1.251 |  |  |  | Table 2c, col Mcontrol.post, row Satisfaction |
| T1 | T1 | C | Satisfaction with knowledge access | Specialists | post-treatment | main | ✓ |  | 5.5 | 1.033 |  |  |  | Table 2c, col Mcontrol.post, row Satisfaction |
| T1 | C |  | Projects managed | Specialists | pre-treatment | reference | ✓ |  | 3.828 | 1.733 |  |  |  | Table 2c, col Mcontrol.pre, row Projects |
| T1 | T1 | C | Projects managed | Specialists | pre-treatment | main | ✓ |  | 4.289 | 3.083 |  |  |  | Table 2c, col Mcontrol.pre, row Projects |
| T1 | C |  | Projects managed | Specialists | post-treatment | reference | ✓ |  | 3.483 | 2.08 |  |  |  | Table 2c, col Mcontrol.post, row Projects |
| T1 | T1 | C | Projects managed | Specialists | post-treatment | main | ✓ |  | 5.421 | 3.583 |  |  |  | Table 2c, col Mcontrol.post, row Projects |
| T1 | C |  | Collaboration networks degree centrality | full sample | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks degree centrality | full sample | post-pre difference | main | ✓ |  |  |  | 6.65 |  | < .001 | text |
| T1 | C |  | Collaboration networks degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.151 |  | > .10 | text |
| T1 | C |  | Collaboration networks in-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks in-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 0.204 |  | > .10 | text |
| T1 | C |  | Collaboration networks out-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration networks out-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.506 |  | > .10 | text |
| T1 | C |  | Knowledge networks in-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Knowledge networks in-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -3.954 |  | < .05 | text |
| T1 | C |  | Projects managed | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Projects managed | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 2.48 |  | < .01 | text |

### Checks: 18 failing, 196 warnings

- **fail** `estimates[est_kn_degree_1_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 1, column 1): est_kn_degree_1_tab2, est_col_degree_1_tab2
- **fail** `estimates[est_kn_degree_2_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 1, column 3): est_kn_degree_2_tab2, est_col_degree_2_tab2
- **fail** `estimates[est_kn_in_degree_1_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 3, column 1): est_kn_in_degree_1_tab2, est_col_in_degree_1_tab2
- **fail** `estimates[est_kn_in_degree_2_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 3, column 3): est_kn_in_degree_2_tab2, est_col_in_degree_2_tab2
- **fail** `estimates[est_kn_out_degree_1_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 5, column 1): est_kn_out_degree_1_tab2, est_col_out_degree_1_tab2
- **fail** `estimates[est_kn_out_degree_2_tab2]` duplicate_source_cell: 2 estimates cite the same cell (Table 2a, row 5, column 3): est_kn_out_degree_2_tab2, est_col_out_degree_2_tab2
- **fail** `estimates[est_kn_degree_4_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 1, column 1): est_kn_degree_4_tab2b, est_col_degree_4_tab2b
- **fail** `estimates[est_kn_degree_5_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 1, column 3): est_kn_degree_5_tab2b, est_col_degree_5_tab2b
- **fail** `estimates[est_kn_in_degree_4_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 3, column 1): est_kn_in_degree_4_tab2b, est_col_in_degree_4_tab2b
- **fail** `estimates[est_kn_in_degree_5_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 3, column 3): est_kn_in_degree_5_tab2b, est_col_in_degree_5_tab2b
- **fail** `estimates[est_kn_out_degree_4_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 5, column 1): est_kn_out_degree_4_tab2b, est_col_out_degree_4_tab2b
- **fail** `estimates[est_kn_out_degree_5_tab2b]` duplicate_source_cell: 2 estimates cite the same cell (Table 2b, row 5, column 3): est_kn_out_degree_5_tab2b, est_col_out_degree_5_tab2b
- **fail** `estimates[est_kn_degree_6_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 1, column 1): est_kn_degree_6_tab2c, est_col_degree_6_tab2c
- **fail** `estimates[est_kn_degree_7_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 1, column 3): est_kn_degree_7_tab2c, est_col_degree_7_tab2c
- **fail** `estimates[est_kn_in_degree_6_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 3, column 1): est_kn_in_degree_6_tab2c, est_col_in_degree_6_tab2c
- **fail** `estimates[est_kn_in_degree_7_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 3, column 3): est_kn_in_degree_7_tab2c, est_col_in_degree_7_tab2c
- **fail** `estimates[est_kn_out_degree_6_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 5, column 1): est_kn_out_degree_6_tab2c, est_col_out_degree_6_tab2c
- **fail** `estimates[est_kn_out_degree_7_tab2c]` duplicate_source_cell: 2 estimates cite the same cell (Table 2c, row 5, column 3): est_kn_out_degree_7_tab2c, est_col_out_degree_7_tab2c
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 121 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 197 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 318 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 17 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 25 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 42 is on the cited page but not in the quote
- **warn** `estimates[est_col_degree_1_tab2]` number_not_in_source_row: mean_ref = 9.571 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_1_tab2]` number_not_in_source_row: mean_treat = 10.655 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_1_tab2]` number_not_in_source_row: sd_ref = 5.518 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_1_tab2]` number_not_in_source_row: sd_treat = 6.875 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_2_tab2]` number_not_in_source_row: mean_ref = 10.689 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_2_tab2]` number_not_in_source_row: mean_treat = 18.426 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_2_tab2]` number_not_in_source_row: sd_ref = 5.499 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_degree_2_tab2]` number_not_in_source_row: sd_treat = 11.985 is not in the cited row “Degree” nor its SE row
- **warn** `estimates[est_col_in_degree_1_tab2]` number_not_in_source_row: mean_ref = 4.815 is not in the cited row “In-degree” nor its SE row
- **warn** `estimates[est_col_in_degree_1_tab2]` number_not_in_source_row: mean_treat = 5.289 is not in the cited row “In-degree” nor its SE row
- **warn** `estimates[est_col_in_degree_1_tab2]` number_not_in_source_row: sd_ref = 4.029 is not in the cited row “In-degree” nor its SE row
- **warn** `estimates[est_col_in_degree_1_tab2]` number_not_in_source_row: sd_treat = 4.759 is not in the cited row “In-degree” nor its SE row
- …
