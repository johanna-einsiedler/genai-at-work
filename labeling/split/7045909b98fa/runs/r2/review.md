# Split extraction, a trial — GenAI Adoption Increases the Density of Knowledge and Collaboration Networks: Evidence from a Field Experiment (7045909b98fa)

Four passes run 2026-11-02 06:40 with gemini-3.1-pro-preview, prompt version 6c23d30a34+368cfbc623; 105,761 input and 58,970 output tokens, about $0.92. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Daily knowledge-intensive and collaborative work | Employees performed their regular daily tasks, including managing customer projects, providing technical support, and collaborating with colleagues, over a three-month period. | 316 employees (generalists, specialists, and managers) at a technology services firm | p. 3 ✓ “We test our predictions in a randomized field experiment at a technology services firm in Central Europe. We study 316 employees across 42 teams” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Business as usual without access to the GenAI tool, relying on traditional methods. | 17 teams | 121 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The teams in the control group continued with business as usual, meaning they did not have access to the AI tool and relied on existing resources and traditional methods for the same tasks” |
| T1 | T1 |  |  | Grounded GenAI | Access to a grounded GenAI assistant customized with organization-specific knowledge and connected to CRM and communication data. | 25 teams | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The intervention, in the form of a grounded GenAI assistant, was introduced to the experimental teams in September 2024.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| col_degree | Collaboration network degree centrality | ties | up | behaviour |  | other | worker | calculated from survey data on whom employees worked closely with | p. 13 ✓ “Degree, out-degree and in-degree for collaboration networks were calculated from the survey data following standard network analysis definitions to understand the network structures and respective change in structure post-intervention” |
| col_in_degree | Collaboration network in-degree centrality | incoming ties | up | behaviour |  | other | worker | calculated from survey data on incoming collaboration connections | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor, reflecting their popularity or importance within the network” |
| col_out_degree | Collaboration network out-degree centrality | outgoing ties | up | behaviour |  | other | worker | calculated from survey data on outgoing collaboration connections | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual. It shows how many connections an actor initiates, indicating their influence or activity within the network” |
| know_degree | Knowledge network degree centrality | ties | up | behaviour |  | other | worker | calculated from survey data on whom employees reached out to for expert advice | p. 13 ✓ “Degree captures an individual’s overall connectivity within a network and is defined as the number of direct ties an actor maintains relative to the total number of possible ties” |
| know_in_degree | Knowledge network in-degree centrality | incoming ties | up | behaviour |  | other | worker | calculated from survey data on incoming knowledge requests | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor, reflecting their popularity or importance within the network” |
| know_out_degree | Knowledge network out-degree centrality | outgoing ties | up | behaviour |  | other | worker | calculated from survey data on outgoing knowledge requests | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual. It shows how many connections an actor initiates, indicating their influence or activity within the network” |
| satisfaction | Satisfaction with knowledge access | rating | up | subjective |  | secondary_outcome | worker | self-reported survey | p. 17 ✓ “As an additional subjective measure of work-related outcomes, we also included a measure of participants’ satisfaction with their perceived knowledge access when requesting advice within their intra-organizational networks.” |
| projects | Number of projects managed or supported | projects | up | performance | output_count | productivity_time | worker | self-reported based on current CRM reporting | p. 17 ✓ “We measured employee output by asking participants to report, based on their current CRM records, the number of projects they had worked on during the past three months” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | col_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Collaboration network degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E2 | T1 | T1 vs C | col_in_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Collaboration network in-degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E3 | T1 | T1 vs C | col_out_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Collaboration network out-degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E4 | T1 | T1 vs C | know_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Knowledge network degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E5 | T1 | T1 vs C | know_in_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Knowledge network in-degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E6 | T1 | T1 vs C | know_out_degree | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Knowledge network out-degree centrality, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E7 | T1 | T1 vs C | satisfaction | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Satisfaction with knowledge access, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E8 | T1 | T1 vs C | projects | full sample | post-pre difference | ai_vs_no_ai | itt | Table 4a, Figure 2 | In T1, T1 versus C on Number of projects managed or supported, for full sample, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E9 | T1 | T1 vs C | col_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Collaboration network degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E10 | T1 | T1 vs C | col_in_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Collaboration network in-degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E11 | T1 | T1 vs C | col_out_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Collaboration network out-degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E12 | T1 | T1 vs C | know_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Knowledge network degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E13 | T1 | T1 vs C | know_in_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Knowledge network in-degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E14 | T1 | T1 vs C | know_out_degree | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Knowledge network out-degree centrality, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E15 | T1 | T1 vs C | satisfaction | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Satisfaction with knowledge access, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E16 | T1 | T1 vs C | projects | team-level aggregated | post-pre difference | ai_vs_no_ai | itt | Figure 2 | In T1, T1 versus C on Number of projects managed or supported, for team-level aggregated, at post-pre difference. | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E17 | T1 | T1 vs C | col_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Collaboration network degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E18 | T1 | T1 vs C | col_in_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Collaboration network in-degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E19 | T1 | T1 vs C | col_out_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Collaboration network out-degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E20 | T1 | T1 vs C | know_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Knowledge network degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E21 | T1 | T1 vs C | know_in_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Knowledge network in-degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E22 | T1 | T1 vs C | know_out_degree | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Knowledge network out-degree centrality, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E23 | T1 | T1 vs C | satisfaction | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Satisfaction with knowledge access, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E24 | T1 | T1 vs C | projects | generalists and specialists | post-pre difference | interaction | itt | Table 4b | In T1, T1 versus C on Number of projects managed or supported, for generalists and specialists, at post-pre difference. | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |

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

### Table 2a (p. 36) — Table 2a: Pre- and post-statistics (all participants)

Cells found on the page: 60/60 (table_cells).

| Variable | Pre-treatment Mcontrol.pre (SDcontrol.pre) | Pre-treatment MAI.pre (SDAI.pre) | Post-treatment Mcontrol.post (SDcontrol.post) | Post-treatment MAI.post (SDAI.post) |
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

### Table 2b (p. 37) — Table 2b: Pre- and post-statistics (Generalists)

Cells found on the page: 60/60 (table_cells).

| Variable | Pre-treatment Mcontrol.pre (SDcontrol.pre) | Pre-treatment MAI.pre (SDAI.pre) | Post-treatment Mcontrol.post (SDcontrol.post) | Post-treatment MAI.post (SDAI.post) |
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

### Table 2c (p. 38) — Table 2c: Pre- and post-statistics (Specialists)

Cells found on the page: 60/60 (table_cells).

| Variable | Pre-treatment Mcontrol.pre (SDcontrol.pre) | Pre-treatment MAI.pre (SDAI.pre) | Post-treatment Mcontrol.post (SDcontrol.post) | Post-treatment MAI.post (SDAI.post) |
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

### Figure 1 (p. 41) — Figure 1: Knowledge and collaboration networks pre- and post-treatment

Notes: Each node represents an employee in the experiment; N = 316. Red nodes = treatment group. Black nodes = control group. Edge = relationship between employees.

| label | value |
|---|---|
| N | 316 |

Numbers found on the page: 1/1.

### Figure 2 (p. 42) — Figure 2: Overview of results at the individual and team level

Treatment effects with SE at individual and team levels corresponding to axis categories.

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

- p. 3 ✓ “We study 316 employees across 42 teams, randomly assigning teams to receive access to a “grounded” GenAI tool tailored to the firm’s knowledge base (treatment) or to work as usual without access to such a tool (control).” — sample size and random assignment
- p. 10 ✓ “In total, there were 333 employees in these roles.” — total eligible employees
- p. 10 ✓ “Eventually, 318 employees responded to the survey (316 with a response in both, pre- and post-treatment assessment) and participated actively and voluntarily in the experiment.” — survey respondents and final sample
- p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” — sample size per arm
- p. 11 ✓ “Participants consisted of 217 generalists, 67 specialists and 34 managers.” — sample composition by role
- p. 11 ✓ “Within the experimental group, there were 137 generalists, 38 specialists and 22 managers; in the control group, there were 80 generalists, 29 specialists and 12 managers.” — role composition per arm
- p. 11 ✓ “Overall, about 37% of participants were female.” — proportion of female participants
- p. 12 ✓ “Participation in the surveys was voluntary and confidential, but we achieved high response rates: 95.5% (318 out of 333) for the first survey and 95.2% (317 out of 333) for the second.” — survey response rates
- p. 12 ✓ “We collected answers from 318 individuals, but two respondents only had one answer each in the pre- or post-treatment survey.” — incomplete responses
- p. 12 ✓ “Therefore, the final sample size was 316 (all of whom provided both pre- and post-intervention responses).” — final sample size
- p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” — sample size for analyses
- p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” — effect on collaboration degree centrality
- p. 14 ✓ “For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to” — effect on knowledge degree centrality
- p. 15 ✓ “Degree centrality increased by 7.34 for specialists and by 8.71 for generalists, in-degree centrality increased by 3.26 for specialists and by 4.45 for generalists, and out-degree centrality increased by 4.08 for specialists and by 4.26 for generalists as highlighted in Table 2b and 2c.” — collaboration centrality increases by role
- p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” — interaction effects on collaboration centrality
- p. 16 ✓ “Results for the knowledge network indicate specialists experienced an increase of 6.26 in their in-degree centrality whereas generalists only experienced an increase of 2.28.” — knowledge in-degree centrality increases by role
- p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” — interaction effect on knowledge in-degree centrality
- p. 16 ✓ “Degree centrality increased by 9.76 for specialists and by 4.74 for generalists and out-degree centrality increased by 3.50 for specialists and by 2.46 for generalists.” — knowledge degree and out-degree centrality increases by role
- p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” — generalists output increase
- p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” — specialists output increase
- p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” — interaction effect on output
- p. 18 ✓ “Notably, even though the percentage increase in output for generalists (28.3%) is only marginally higher than that for specialists (26.4%), this is because of their different baselines.” — percentage increase in output by role
- p. 18 ✓ “To provide additional insight into the mechanisms underlying these quantitative patterns, we conducted a small set of follow‑up interviews with employees in the treatment group (seven generalists and six specialists).” — sample size for follow-up interviews
- p. 40 ✓ “Notes: N = 316, # clusters = 42, df = 314” — analysis sample size and degrees of freedom
- p. 40 ✓ “Notes: n = 282 (Managers are excluded from this analysis, which accounts for the smaller sample size reported in this table.), # clusters = 41, df = 278” — subgroup analysis sample size and degrees of freedom

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Collaboration network degree centrality, for full sample, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E1_1 | main | text | Difference-in-differences, full sample |  |  |  |  |  |  | 316 | 6.65 | 6.65 | difference_in_differences | ties |  |  |  | < .001 |  | team level | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” |  |

*Why est_E1_1 is the main estimate:* Quoted in the text as the primary result for collaboration degree centrality.

### E2 — In T1, T1 versus C on Collaboration network in-degree centrality, for full sample, at post-pre difference.

*No estimate mapped.*

### E3 — In T1, T1 versus C on Collaboration network out-degree centrality, for full sample, at post-pre difference.

*No estimate mapped.*

### E4 — In T1, T1 versus C on Knowledge network degree centrality, for full sample, at post-pre difference.

*No estimate mapped.*

### E5 — In T1, T1 versus C on Knowledge network in-degree centrality, for full sample, at post-pre difference.

*No estimate mapped.*

### E6 — In T1, T1 versus C on Knowledge network out-degree centrality, for full sample, at post-pre difference.

*No estimate mapped.*

### E7 — In T1, T1 versus C on Satisfaction with knowledge access, for full sample, at post-pre difference.

*No estimate mapped.*

### E8 — In T1, T1 versus C on Number of projects managed or supported, for full sample, at post-pre difference.

*No estimate mapped.*

### E9 — In T1, T1 versus C on Collaboration network degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E10 — In T1, T1 versus C on Collaboration network in-degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E11 — In T1, T1 versus C on Collaboration network out-degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E12 — In T1, T1 versus C on Knowledge network degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E13 — In T1, T1 versus C on Knowledge network in-degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E14 — In T1, T1 versus C on Knowledge network out-degree centrality, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E15 — In T1, T1 versus C on Satisfaction with knowledge access, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E16 — In T1, T1 versus C on Number of projects managed or supported, for team-level aggregated, at post-pre difference.

*No estimate mapped.*

### E17 — In T1, T1 versus C on Collaboration network degree centrality, for generalists and specialists, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E17_1 | main | text | Difference-in-differences interaction with generalist status |  |  |  |  |  |  | 282 | -0.151 | -0.151 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E17_1 is the main estimate:* Quoted in the text as the primary interaction term result for this outcome.

### E18 — In T1, T1 versus C on Collaboration network in-degree centrality, for generalists and specialists, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E18_1 | main | text | Difference-in-differences interaction with generalist status |  |  |  |  |  |  | 282 | 0.204 | 0.204 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E18_1 is the main estimate:* Quoted in the text as the primary interaction term result for this outcome.

### E19 — In T1, T1 versus C on Collaboration network out-degree centrality, for generalists and specialists, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E19_1 | main | text | Difference-in-differences interaction with generalist status |  |  |  |  |  |  | 282 | -0.506 | -0.506 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E19_1 is the main estimate:* Quoted in the text as the primary interaction term result for this outcome.

### E20 — In T1, T1 versus C on Knowledge network degree centrality, for generalists and specialists, at post-pre difference.

*No estimate mapped.*

### E21 — In T1, T1 versus C on Knowledge network in-degree centrality, for generalists and specialists, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E21_1 | main | text | Difference-in-differences interaction with generalist status |  |  |  |  |  |  | 282 | -3.954 | -3.954 | interaction | ties |  |  |  | < .05 |  | team level | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” |  |

*Why est_E21_1 is the main estimate:* Quoted in the text as the primary interaction term result for this outcome.

### E22 — In T1, T1 versus C on Knowledge network out-degree centrality, for generalists and specialists, at post-pre difference.

*No estimate mapped.*

### E23 — In T1, T1 versus C on Satisfaction with knowledge access, for generalists and specialists, at post-pre difference.

*No estimate mapped.*

### E24 — In T1, T1 versus C on Number of projects managed or supported, for generalists and specialists, at post-pre difference.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E24_1 | main | text | Difference-in-differences interaction with generalist status |  |  |  |  |  |  | 282 | 2.48 | 2.48 | interaction | projects |  |  |  | < .01 |  | team level | p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” |  |

*Why est_E24_1 is the main estimate:* Quoted in the text as the primary interaction term result for output.

### Estimands without a number

- E2: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E3: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E4: The text quote containing the estimate for this outcome is truncated in the transcription, and Table 4a is omitted.
- E5: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E6: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E7: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E8: Table 4a is missing from the transcription, and the specific estimate is not quoted in the text.
- E9: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E10: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E11: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E12: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E13: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E14: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E15: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E16: Figure 2 numbers are not transcribed (only axis ticks), and the estimate is not quoted in the text.
- E20: Table 4b is missing from the transcription, and the specific interaction estimate is not quoted in the text.
- E22: Table 4b is missing from the transcription, and the specific interaction estimate is not quoted in the text.
- E23: Table 4b is missing from the transcription, and the specific interaction estimate is not quoted in the text.

### Effect estimates in the exhibits that belong to no estimand

- text, p. 14: Pre-post difference in collaboration degree centrality strictly within the treatment (7.77) and control (1.12) groups
- text, p. 14: Pre-post difference in knowledge degree centrality strictly within the treatment group (5.21)
- text, p. 15: Pre-post differences in collaboration centrality metrics (degree, in-degree, out-degree) within the treatment group, separately for specialist and generalist subgroups (7.34, 8.71, 3.26, 4.45, 4.08, 4.26)
- text, p. 16: Pre-post differences in knowledge centrality metrics (in-degree, degree, out-degree) within the treatment group, separately for specialist and generalist subgroups (6.26, 2.28, 9.76, 4.74, 3.50, 2.46)
- text, p. 18: Pre-post difference in output (projects managed) strictly within the treatment group, separately for generalists (t = 13.17) and specialists (t = 6.39)
- text, p. 18: Percentage increase in output for generalists (28.3%) and specialists (26.4%)
- Table 1, All rows: Pre-treatment balance tests comparing Treatment and Control means before the intervention
- Table 2a, All rows: Pre-treatment and post-treatment raw means and standard deviations, full sample
- Table 2b, All rows: Pre-treatment and post-treatment raw means and standard deviations, generalists subgroup
- Table 2c, All rows: Pre-treatment and post-treatment raw means and standard deviations, specialists subgroup

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 1 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | 2024 (p. 11 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 11 ✓) |
| period_end_month | 12 |
| sample_size | 316 (p. 12 ✓) |
| preregistered | "not_stated" (p. 1 ✓) |
| incentivized | "not_stated" (p. 7 ✓) |
| focus_topic | ["productivity", "substitute_complement"] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study is a field experiment at a technology services firm investigating the impact of a grounded GenAI tool on network connectivity (knowledge and collaboration networks) and individual productivity (projects handled)." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Daily knowledge-intensive and collaborative work" |
| task_label | "other" [proposed: collaborative knowledge work] (p. 1 ✗) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 19 ✓) |
| task_embodiment | "remote" (p. 9 ✗) |
| task_notes | "Employees performed their regular daily tasks over a three-month period." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "employees in three key roles: generalists... specialists... and managers" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Central Europe"] (p. 3 ✓) |
| n_arm | 121 (p. 10 ✓) |
| arm_description | "Business as usual without access to the GenAI tool, relying on traditional methods." (p. 11 ✓) |
| arm_notes | "17 teams" |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Grounded GenAI" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "employees in three key roles: generalists... specialists... and managers" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 9 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 3 ✓) |
| countries | ["Central Europe"] (p. 3 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "Access to a grounded GenAI assistant customized with organization-specific knowledge and connected to CRM and communication data." (p. 11 ✓) |
| arm_notes | "25 teams" |
| ai_model | "GPT-4 and eventually GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 12 result row(s) (6 reference-arm rows, 12 marked main). Quotes found: 60/62.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration network degree centrality | full sample | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | full sample | post-pre difference | main | ✓ |  |  |  | 6.65 |  | < .001 | text |
| T1 | C |  | Collaboration network degree centrality | generalists and specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | generalists and specialists | post-pre difference | main | ✓ |  |  |  | -0.151 |  | > .10 | text |
| T1 | C |  | Collaboration network in-degree centrality | generalists and specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network in-degree centrality | generalists and specialists | post-pre difference | main | ✓ |  |  |  | 0.204 |  | > .10 | text |
| T1 | C |  | Collaboration network out-degree centrality | generalists and specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network out-degree centrality | generalists and specialists | post-pre difference | main | ✓ |  |  |  | -0.506 |  | > .10 | text |
| T1 | C |  | Knowledge network in-degree centrality | generalists and specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Knowledge network in-degree centrality | generalists and specialists | post-pre difference | main | ✓ |  |  |  | -3.954 |  | < .05 | text |
| T1 | C |  | Number of projects managed or supported | generalists and specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of projects managed or supported | generalists and specialists | post-pre difference | main | ✓ |  |  |  | 2.48 |  | < .01 | text |

### Checks: 3 failing, 16 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "managing customer projects, providing technical support, and collaborating with colleagues"
- **fail** `tasks[0].task_embodiment` quote_not_found: quote not found in the PDF text (p. 9): "online meetings or calls by providing answers or resources in real time"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 316 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[5].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[7].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[9].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[11].effect:n_obs` n_not_in_quote: n_obs = 282 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[0].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[1].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[2].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[3].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[4].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[5].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[6].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[7].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[8].finding_type` other_without_term: finding_type is other without a proposed term
- **warn** `tasks[0].results[9].finding_type` other_without_term: finding_type is other without a proposed term
