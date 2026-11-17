# Split extraction, a trial — GenAI Adoption Increases the Density of Knowledge and Collaboration Networks: Evidence from a Field Experiment (7045909b98fa)

Four passes run 2026-11-17 04:57 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 103,086 input and 64,532 output tokens, about $0.98. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Daily work activities and network interactions | Employees engaged in their usual work over three months, which involves collaboration, knowledge sharing, and managing customer projects. Their network ties, project output, and satisfaction were measured. | 316 employees across 42 teams | p. 10 ✓ “The participants in the field experiment consisted of employees in three key roles: generalists... specialists... and managers” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | business as usual without access to the GenAI tool | 17 teams (121 employees) | 121 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The teams in the control group continued with business as usual, meaning they did not have access to the AI tool and relied on existing resources” |
| T1 | T1 |  |  | GenAI Treatment | access to a grounded GenAI assistant customized with organization-specific knowledge | 25 teams (197 employees) | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The intervention, in the form of a grounded GenAI assistant, was introduced to the experimental teams in September 2024.” |
| C2 | T1 | yes | no_ai_prior | GenAI Treatment (pre-treatment) | baseline output before the implementation | 25 teams (197 employees) prior to GenAI intervention | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group” | p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI... compared to the baseline output before the implementation” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Knowledge network degree centrality | ties | up | behaviour |  | other | worker | survey data... number of direct ties an actor maintains | p. 12 ✓ “For measuring the knowledge network, we asked: “To whom did you reach out during the last 3 months for expert advice regarding your core product / service?” |
| O2 | Knowledge network in-degree centrality | ties | up | behaviour |  | other | worker | survey data... number of incoming ties | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor” |
| O3 | Knowledge network out-degree centrality | ties | up | behaviour |  | other | worker | survey data... number of outgoing ties | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual. It shows how many connections an actor initiates” |
| O4 | Collaboration network degree centrality | ties | up | behaviour |  | other | worker | survey data... number of direct ties | p. 12 ✓ “For our measures of collaboration networks, we assessed social interactions related to work: “With whom did you work closely during the last 3 months to achieve your objectives?” |
| O5 | Collaboration network in-degree centrality | ties | up | behaviour |  | other | worker | survey data... number of incoming ties | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor” |
| O6 | Collaboration network out-degree centrality | ties | up | behaviour |  | other | worker | survey data... number of outgoing ties | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual. It shows how many connections an actor initiates” |
| O7 | Satisfaction with knowledge access | scale | up | subjective |  | secondary_outcome | worker | survey self-report | p. 17 ✓ “we also included a measure of participants’ satisfaction with their perceived knowledge access when requesting advice within their intra-organizational networks.” |
| O8 | Number of projects managed | projects | up | performance | output_count | productivity_time | worker | self-report based on CRM records | p. 17 ✓ “We measured employee output by asking participants to report... the number of projects they had worked on during the past three months” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Full sample, at post-pre difference | p. 14 ✓ “For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to” |
| E2 | T1 | T1 vs C | O2 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Full sample, at post-pre difference | p. 15 ✓ “In-degree and out-degree centrality exhibit similar patterns, as illustrated in Table 2a and Figure 2.” |
| E3 | T1 | T1 vs C | O3 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Full sample, at post-pre difference | p. 15 ✓ “In-degree and out-degree centrality exhibit similar patterns, as illustrated in Table 2a and Figure 2.” |
| E4 | T1 | T1 vs C | O4 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Full sample, at post-pre difference | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group” |
| E5 | T1 | T1 vs C | O5 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Full sample, at post-pre difference | p. 14 ✓ “Similar patterns are observed for in-degree and out-degree centrality, as shown in Table 2a and Figure 2.” |
| E6 | T1 | T1 vs C | O6 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Full sample, at post-pre difference | p. 14 ✓ “Similar patterns are observed for in-degree and out-degree centrality, as shown in Table 2a and Figure 2.” |
| E7 | T1 | T1 vs C | O7 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| E8 | T1 | T1 vs C | O8 | Full sample | post-pre difference | ai_vs_no_ai |  | Table 4a, Figure 2 | In T1, GenAI Treatment versus Control on Number of projects managed, for Full sample, at post-pre difference | p. 14 ✓ “For each dependent variable, we computed difference scores by subtracting pre-treatment from post-treatment values. We then estimated a series of linear regressions” |
| E9 | T1 | T1 vs C | O1 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E10 | T1 | T1 vs C | O2 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Generalists vs Specialists, at post-pre difference | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant” |
| E11 | T1 | T1 vs C | O3 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E12 | T1 | T1 vs C | O4 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Generalists vs Specialists, at post-pre difference | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality” |
| E13 | T1 | T1 vs C | O5 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Generalists vs Specialists, at post-pre difference | p. 15 ✓ “the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for... in-degree centrality” |
| E14 | T1 | T1 vs C | O6 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Generalists vs Specialists, at post-pre difference | p. 15 ✓ “the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for... out-degree centrality” |
| E15 | T1 | T1 vs C | O7 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Generalists vs Specialists, at post-pre difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E16 | T1 | T1 vs C | O8 | Generalists vs Specialists | post-pre difference | interaction |  | Table 4b | In T1, GenAI Treatment versus Control on Number of projects managed, for Generalists vs Specialists, at post-pre difference | p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant” |
| E17 | T1 | T1 vs C | O1 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E18 | T1 | T1 vs C | O2 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E19 | T1 | T1 vs C | O3 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E20 | T1 | T1 vs C | O4 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E21 | T1 | T1 vs C | O5 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E22 | T1 | T1 vs C | O6 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E23 | T1 | T1 vs C | O7 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E24 | T1 | T1 vs C | O8 | Team level | post-pre difference | ai_vs_no_ai |  | Figure 2 | In T1, GenAI Treatment versus Control on Number of projects managed, for Team level, at post-pre difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E25 | T1 | T1 vs C2 | O8 | Generalists |  | pre_vs_post |  |  | In T1, GenAI Treatment versus GenAI Treatment (pre-treatment) on Number of projects managed, for Generalists | p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI... compared to the baseline output before the implementation” |
| E26 | T1 | T1 vs C2 | O8 | Specialists |  | pre_vs_post |  |  | In T1, GenAI Treatment versus GenAI Treatment (pre-treatment) on Number of projects managed, for Specialists | p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI... compared to the baseline output before the implementation” |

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

### E1 — In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Full sample, at post-pre difference

*No estimate mapped.*

### E2 — In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Full sample, at post-pre difference

*No estimate mapped.*

### E3 — In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Full sample, at post-pre difference

*No estimate mapped.*

### E4 — In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Full sample, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4 | main | text | Difference in differences (post-pre) |  | 1.12 |  |  | 7.77 |  |  | 6.65 | 6.65 | difference_in_differences |  |  |  |  | < .001 |  | team level | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” |  |

*Why est_E4 is the main estimate:* Main result for Hypothesis 1 reported in the text.

### E5 — In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Full sample, at post-pre difference

*No estimate mapped.*

### E6 — In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Full sample, at post-pre difference

*No estimate mapped.*

### E7 — In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Full sample, at post-pre difference

*No estimate mapped.*

### E8 — In T1, GenAI Treatment versus Control on Number of projects managed, for Full sample, at post-pre difference

*No estimate mapped.*

### E9 — In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E10 — In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10 | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -3.954 | -3.954 | interaction |  |  |  |  | < .05 |  | team level | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” |  |

*Why est_E10 is the main estimate:* Main test of Hypothesis 2b reported in the text.

### E11 — In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E12 — In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12 | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -0.151 | -0.151 | interaction |  |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E12 is the main estimate:* Main test of Hypothesis 2a reported in the text.

### E13 — In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13 | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | 0.204 | 0.204 | interaction |  |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E13 is the main estimate:* Main test of Hypothesis 2a reported in the text.

### E14 — In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14 | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -0.506 | -0.506 | interaction |  |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E14 is the main estimate:* Main test of Hypothesis 2a reported in the text.

### E15 — In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Generalists vs Specialists, at post-pre difference

*No estimate mapped.*

### E16 — In T1, GenAI Treatment versus Control on Number of projects managed, for Generalists vs Specialists, at post-pre difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16 | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | 2.48 | 2.48 | interaction |  |  |  |  | < .01 |  | team level | p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” |  |

*Why est_E16 is the main estimate:* Secondary outcome interaction analysis reported in the text.

### E17 — In T1, GenAI Treatment versus Control on Knowledge network degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E18 — In T1, GenAI Treatment versus Control on Knowledge network in-degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E19 — In T1, GenAI Treatment versus Control on Knowledge network out-degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E20 — In T1, GenAI Treatment versus Control on Collaboration network degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E21 — In T1, GenAI Treatment versus Control on Collaboration network in-degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E22 — In T1, GenAI Treatment versus Control on Collaboration network out-degree centrality, for Team level, at post-pre difference

*No estimate mapped.*

### E23 — In T1, GenAI Treatment versus Control on Satisfaction with knowledge access, for Team level, at post-pre difference

*No estimate mapped.*

### E24 — In T1, GenAI Treatment versus Control on Number of projects managed, for Team level, at post-pre difference

*No estimate mapped.*

### E25 — In T1, GenAI Treatment versus GenAI Treatment (pre-treatment) on Number of projects managed, for Generalists

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25 | main | text | Pre-post comparison for generalists |  | 12.7 | 4.63 |  | 16.3 | 4.63 |  |  |  | mean_difference |  |  |  |  | < .001 | t = 13.17 |  | p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” |  |

*Why est_E25 is the main estimate:* Main result for output comparison of generalists over time.

### E26 — In T1, GenAI Treatment versus GenAI Treatment (pre-treatment) on Number of projects managed, for Specialists

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26 | main | text | Pre-post comparison for specialists |  | 4.29 | 3.08 |  | 5.42 | 3.58 |  |  |  | mean_difference |  |  |  |  | < .001 | t = 6.39 |  | p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” |  |

*Why est_E26 is the main estimate:* Main result for output comparison of specialists over time.

### Estimands without a number

- E1: Table 4a is empty in the transcript and the partial text quote lacks the effect value.
- E2: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E3: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E5: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E6: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E7: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E8: Table 4a is empty in the transcript and no text quotes provide the numbers.
- E9: Table 4b is empty in the transcript and no text quotes provide the numbers.
- E11: Table 4b is empty in the transcript and no text quotes provide the numbers.
- E15: Table 4b is empty in the transcript and no text quotes provide the numbers.
- E17: Figure 2 is a bar chart with no numbers printed.
- E18: Figure 2 is a bar chart with no numbers printed.
- E19: Figure 2 is a bar chart with no numbers printed.
- E20: Figure 2 is a bar chart with no numbers printed.
- E21: Figure 2 is a bar chart with no numbers printed.
- E22: Figure 2 is a bar chart with no numbers printed.
- E23: Figure 2 is a bar chart with no numbers printed.
- E24: Figure 2 is a bar chart with no numbers printed.

### Effect estimates in the exhibits that belong to no estimand

- text, page 15: Pre-post difference in collaboration network centrality (degree, in-degree, out-degree) for the GenAI arm, separated by generalists and specialists.
- text, page 16: Pre-post difference in knowledge network in-degree centrality for the GenAI arm, separated by generalists and specialists.
- text, page 16: Pre-post difference in knowledge network degree and out-degree centrality for the GenAI arm, separated by generalists and specialists.
- text, page 18: Percentage increase in output (projects managed) pre-post for the GenAI arm, separated by generalists and specialists.
- Table 2a, entire table: Pre and post treatment levels for control and AI arms on all outcomes, without statistical tests of the treatment effect.
- Table 2b, entire table: Pre and post treatment levels for generalists in control and AI arms on all outcomes, without statistical tests.
- Table 2c, entire table: Pre and post treatment levels for specialists in control and AI arms on all outcomes, without statistical tests.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 14 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 10 ✓) |
| experimental_design | "across_person" (p. 1 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | 2024 (p. 11 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 11 ✓) |
| period_end_month | 12 |
| sample_size | 316 (p. 12 ✓) |
| preregistered | "not_stated" (p. 9 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | "other" [proposed: organizational networks] (p. 1 ✓) |
| focus_topic_secondary | ["productivity"] (p. 1 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "The study evaluates GenAI adoption's effect on organizational networks (collaboration and knowledge sharing) and output (projects managed) in a field experiment." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Daily work activities and network interactions" |
| task_label | "other" [proposed: daily knowledge work] (p. 9 ✓) |
| soc_major_group | "41" (p. 10 ✓) |
| task_structure | "open_ended" (p. 18 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "Employees performed their regular job duties; the study measured changes in their collaboration and knowledge networks, as well as the number of projects completed, via self-reported surveys." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "employees in three key roles: generalists - customer-facing sales personnel... specialists - technical product and service experts... and managers" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 3 ✓) |
| n_arm | 121 (p. 10 ✓) |
| arm_description | "business as usual without access to the GenAI tool" (p. 11 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI Treatment" |
| is_baseline | false |
| control_type | null (p. 11 ✓) |
| sample_population | "employees in three key roles: generalists - customer-facing sales personnel... specialists - technical product and service experts... and managers" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 3 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "access to a grounded GenAI assistant customized with organization-specific knowledge" (p. 11 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and eventually GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 3 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "GenAI Treatment (pre-treatment)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 18 ✓) |
| sample_population | "employees in three key roles: generalists - customer-facing sales personnel... specialists - technical product and service experts... and managers" (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 3 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "baseline output before the implementation" (p. 18 ✓) |
| arm_notes | "Measures the treatment group prior to receiving the GenAI intervention." |
| ai_model | null |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null |
| ai_measure | null |

## The assembled record and its checks

1 task(s), 3 arm(s), 16 result row(s) (8 reference-arm rows, 16 marked main). Quotes found: 75/76.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration network degree centrality | Full sample | post-pre difference | reference | ✓ |  | 1.12 |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | Full sample | post-pre difference | main | ✓ |  | 7.77 |  | 6.65 |  | < .001 | text |
| T1 | C |  | Knowledge network in-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Knowledge network in-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -3.954 |  | < .05 | text |
| T1 | C |  | Collaboration network degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.151 |  | > .10 | text |
| T1 | C |  | Collaboration network in-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network in-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 0.204 |  | > .10 | text |
| T1 | C |  | Collaboration network out-degree centrality | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network out-degree centrality | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | -0.506 |  | > .10 | text |
| T1 | C |  | Number of projects managed | Generalists vs Specialists | post-pre difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of projects managed | Generalists vs Specialists | post-pre difference | main | ✓ |  |  |  | 2.48 |  | < .01 | text |
| T1 | C2 |  | Number of projects managed | Generalists |  | reference | ✓ |  | 12.7 | 4.63 |  |  |  | text |
| T1 | T1 | C2 | Number of projects managed | Generalists |  | main | ✓ |  | 16.3 | 4.63 |  |  | < .001 | text |
| T1 | C2 |  | Number of projects managed | Specialists |  | reference | ✓ |  | 4.29 | 3.08 |  |  |  | text |
| T1 | T1 | C2 | Number of projects managed | Specialists |  | main | ✓ |  | 5.42 | 3.58 |  |  | < .001 | text |

### Checks: 3 failing, 7 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 1): "Their network ties, project output, and satisfaction were measured."
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 515 exceeds sample_size 316
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O3
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs C2 on O4

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 3; outcomes 8 of 8
- estimands: 24 in both runs, 2 only here, 56 only in r2
- estimates: 5 stable, 1 with a differing field, 2 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 3/4, arms 16/16
- design cells over 0 runs and the primary: 39 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `tasks[0].results[1]`: estimate est_E4: run r2 gives mean_ref=None, mean_treat=None
- `study.data_source`: ('experimental_data',) by 2 of 3 readings; also ('experimental_data', 'worker_household_survey') (1)
- `study.period_end_year`: 2024 by 2 of 3 readings; also None (1)
- `tasks[0].soc_major_group`: '41' by 2 of 3 readings; also not_applicable (1)
