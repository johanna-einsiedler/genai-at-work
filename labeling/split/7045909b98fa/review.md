# Split extraction, a trial — GenAI Adoption Increases the Density of Knowledge and Collaboration Networks: Evidence from a Field Experiment (7045909b98fa)

Four passes run 2026-11-04 00:58 with gemini-3.1-pro-preview, prompt version 6c23d30a34+34d215c804; 107,283 input and 67,791 output tokens, about $1.03. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Daily work tasks | Daily work routines over three months, involving customer-facing sales, technical product and service support, and management. | Employees in generalist (sales), specialist (technical support), and manager roles at a technology services firm. | p. 10 ✓ “The participants in the field experiment consisted of employees in three key roles: generalists - customer-facing sales personnel with direct client contact; specialists - technical product and service experts who supported the generalists; and managers - supervisors of these employees.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control | Business as usual, relying on traditional methods like manual search in databases, personal expertise, and emailing colleagues. | 17 teams containing generalists, specialists, and managers. | 121 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 11 ✓ “The teams in the control group continued with business as usual, meaning they did not have access to the AI tool and relied on existing resources and traditional methods for the same tasks” |
| T1 | T1 |  |  | GenAI Treatment | Access to a grounded GenAI assistant connected to organizational knowledge bases, CRM, and communication data, providing real-time support and knowledge retrieval. | 25 teams containing generalists, specialists, and managers. | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” | p. 9 ✓ “The GenAI tool was customized using RAG to generate grounded models building on GPT-4 and eventually GPT-4o as the foundational model. This produced an AI assistant connected to the organizational knowledge bases and communication data” |
| T2 | T1 | yes | no_ai_prior | Pre-treatment baseline (AI group) | Baseline work output before the implementation of the grounded GenAI assistant. | Employees in the treatment group prior to the intervention. | 197 | p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group” | p. 11 ✓ “Participants completed a baseline survey prior to the intervention and a nearly identical survey three months later capturing the same key variables. By using identical measures at two points, we were able to track changes over time” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Knowledge network degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of direct ties seeking or providing expert advice relative to possible ties. | p. 13 ✓ “Degree captures an individual’s overall connectivity within a network and is defined as the number of direct ties an actor maintains relative to the total number of possible ties in that network.” |
| O2 | Knowledge network in-degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of incoming ties for expert advice. | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor” |
| O3 | Knowledge network out-degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of outgoing ties seeking expert advice. | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual . It shows how many connections an actor initiates” |
| O4 | Collaboration network degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of direct ties for achieving work objectives. | p. 13 ✓ “Degree, out-degree and in-degree for collaboration networks were calculated from the survey data following standard network analysis definitions” |
| O5 | Collaboration network in-degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of incoming ties for achieving work objectives. | p. 13 ✓ “In-degree measures the number of incoming ties to an actor. It indicates how many connections are directed towards a particular actor” |
| O6 | Collaboration network out-degree centrality | ties | up | behaviour |  | other | worker | Self-reported number of outgoing ties for achieving work objectives. | p. 13 ✓ “Out-degree measures the number of outgoing ties from an individual . It shows how many connections an actor initiates” |
| O7 | Satisfaction with knowledge access | score | up | subjective |  | secondary_outcome | worker | Self-reported satisfaction with perceived knowledge access when requesting advice. | p. 17 ✓ “we also included a measure of participants’ satisfaction with their perceived knowledge access when requesting advice within their intra-organizational networks.” |
| O8 | Number of projects managed | projects | up | performance | output_count | productivity_time | worker | Self-reported number of customer projects worked on or actively supported during the last 3 months based on CRM reporting. | p. 17 ✓ “We measured employee output by asking participants to report, based on their current CRM records, the number of projects they had worked on during the past three months” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E2 | T1 | T1 vs C | O2 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E3 | T1 | T1 vs C | O3 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E4 | T1 | T1 vs C | O4 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E5 | T1 | T1 vs C | O5 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E6 | T1 | T1 vs C | O6 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E7 | T1 | T1 vs C | O7 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E8 | T1 | T1 vs C | O8 | full sample | 3-month difference | ai_vs_no_ai | itt | Table 4, Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for full sample, at 3-month difference | p. 14 ✓ “We then estimated a series of linear regressions using these difference scores as the outcome variables. The primary independent variable was a binary indicator for treatment assignment” |
| E9 | T1 | T1 vs C | O1 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E10 | T1 | T1 vs C | O2 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E11 | T1 | T1 vs C | O3 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E12 | T1 | T1 vs C | O4 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E13 | T1 | T1 vs C | O5 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E14 | T1 | T1 vs C | O6 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E15 | T1 | T1 vs C | O7 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E16 | T1 | T1 vs C | O8 | generalists vs specialists | 3-month difference | interaction | itt | Table 4 | In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for generalists vs specialists, at 3-month difference | p. 14 ✓ “The primary independent variable was a binary indicator for treatment assignment, which we interacted with a dummy variable for generalist status to assess heterogeneous treatment effects.” |
| E17 | T1 | T1 vs C | O1 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E18 | T1 | T1 vs C | O2 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E19 | T1 | T1 vs C | O3 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E20 | T1 | T1 vs C | O4 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E21 | T1 | T1 vs C | O5 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E22 | T1 | T1 vs C | O6 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E23 | T1 | T1 vs C | O7 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E24 | T1 | T1 vs C | O8 | team-level aggregated | 3-month difference | ai_vs_no_ai | itt | Figure 2 | In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for team-level aggregated, at 3-month difference | p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” |
| E25 | T1 | T1 vs T2 | O8 | generalists | 3 months | pre_vs_post | not_applicable |  | In Daily work tasks, GenAI Treatment versus Pre-treatment baseline (AI group) on Number of projects managed, for generalists, at 3 months | p. 18 ✓ “generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation” |
| E26 | T1 | T1 vs T2 | O8 | specialists | 3 months | pre_vs_post | not_applicable |  | In Daily work tasks, GenAI Treatment versus Pre-treatment baseline (AI group) on Number of projects managed, for specialists, at 3 months | p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation” |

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

| Variable | Mcontrol.pre | MAI.pre | Mcontrol.post | MAI.post |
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

| Variable | Mcontrol.pre | MAI.pre | Mcontrol.post | MAI.post |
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

| Variable | Mcontrol.pre | MAI.pre | Mcontrol.post | MAI.post |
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

### Table 3 (p. 39) — Table 3: Zero-order correlations

Cells found on the page: 0/0 (empty).



### Table 4 (p. 40) — Table 4: Regression outputs: Treatment effects on outcome differences

Cells found on the page: 0/0 (empty).

**Panel 4a Treatment effects on outcome differences – Individual level treatment effects (standard errors clustered at team level)**

**4a Treatment effects on outcome differences – Individual level treatment effects (standard errors clustered at team level)**

**Panel 4b Treatment effects on outcome differences between generalists and specialists (standard errors clustered at team level)**

**4b Treatment effects on outcome differences between generalists and specialists (standard errors clustered at team level)**

*Notes:* Notes: N = 316, # clusters = 42, df = 314
Notes: n = 282 (Managers are excluded from this analysis, which accounts for the smaller sample size reported in this table.), # clusters = 41, df = 278
OLS on outcome differences ( post-pre). Standard errors clustered at the eam level. Significance: * p < .05, ** p < .01, *** p < .001. Coefficients reported with clustered SEs in parentheses.

### Figure 1 (p. 41) — Figure 1: Knowledge and collaboration networks pre- and post-treatment

Notes: Each node represents an employee in the experiment; N = 316. Red nodes = treatment group. Black nodes = control group. Edge = relationship between employees.

### Figure 2 (p. 42) — Figure 2: Overview of results at the individual and team level

Bar charts displaying the treatment effects with standard errors at the individual and team level for multiple outcomes (knowledge networks, collaboration networks, satisfaction, and projects).

| label | value |
|---|---|
| y-axis (individual level) | 0 |
| y-axis (individual level) | 1 |
| y-axis (individual level) | 2 |
| y-axis (individual level) | 3 |
| y-axis (individual level) | 4 |
| y-axis (individual level) | 5 |
| y-axis (individual level) | 6 |
| y-axis (individual level) | 7 |
| y-axis (individual level) | 8 |
| y-axis (team level) | 0 |
| y-axis (team level) | 1 |
| y-axis (team level) | 2 |
| y-axis (team level) | 3 |
| y-axis (team level) | 4 |
| y-axis (team level) | 5 |
| y-axis (team level) | 6 |
| y-axis (team level) | 7 |
| y-axis (team level) | 8 |
| y-axis (team level) | 9 |
| y-axis (team level) | 10 |

Numbers found on the page: 20/20.

### Numbers stated in the text

- p. 1 ✓ “We test these ideas in a randomized field experiment with 316 employees at a European technology services firm, randomly assigning members of 42 teams to either use a GenAI assista nt customized with organization-specific knowledge (treatment) or work as usual without it (control).” — sample size and number of teams in the experiment
- p. 3 ✓ “We study 316 employees across 42 teams, randomly assigning teams to receive access to a “grounded” GenAI tool tailored to the firm’s knowledge base (treatment) or to work as usual without access to such a tool (control).” — sample size and treatment assignment
- p. 3 ✓ “We measure outcomes over a two-week period prior to the treatment as well as three months after.” — outcome measurement timeline
- p. 10 ✓ “Eventually, 318 employees responded to the survey (316 with a response in both, pre- and post-treatment assessment) and participated actively and voluntarily in the experiment.” — number of survey respondents
- p. 10 ✓ “We randomly assigned each of the 42 teams in the organization to either the experimental condition (GenAI implementation) or the control condition (business as usual) using a computerized random draw to ensure impartial assignment.” — number of teams randomized
- p. 10 ✓ “In total, 25 teams (197 employees) were randomly selected for the treatment group, and 17 teams (121 employees) for the control group.” — team and employee breakdown by treatment arms
- p. 11 ✓ “Participants consisted of 217 generalists, 67 specialists and 34 managers.” — breakdown of participants by role
- p. 11 ✓ “Within the experimental group, there were 137 generalists, 38 specialists and 22 managers; in the control group, there were 80 generalists, 29 specialists and 12 managers.” — participant roles by experimental group
- p. 12 ✓ “Participation in the surveys was voluntary and confidential, but we achieved high response rates: 95.5% (318 out of 333) for the first survey and 95.2% (317 out of 333) for the second.” — survey response rates
- p. 12 ✓ “We collected answers from 318 individuals, but two respondents only had one answer each in the pre- or post-treatment survey.” — number of respondents and incomplete data
- p. 12 ✓ “Therefore, the final sample size was 316 (all of whom provided both pre- and post-intervention responses).” — final sample size
- p. 14 ✓ “Analyses were conducted at the individual level (N = 316), and we qualitatively replicated the findings using team-level aggregated data (n = 42).” — sample size for analyses
- p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” — collaboration network degree centrality increase
- p. 14 ✓ “For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to” — knowledge network degree centrality increase
- p. 15 ✓ “Degree centrality increased by 7.34 for specialists and by 8.71 for generalists, in-degree centrality increased by 3.26 for specialists and by 4.45 for generalists, and out-degree centrality increased by 4.08 for specialists and by 4.26 for generalists as highlighted in Table 2b and 2c.” — collaboration centrality increases by role
- p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” — interaction effects on collaboration centrality
- p. 16 ✓ “Results for the knowledge network indicate specialists experienced an increase of 6.26 in their in-degree centrality whereas generalists only experienced an increase of 2.28.” — knowledge network in-degree centrality increases by role
- p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” — interaction effect on knowledge network in-degree centrality
- p. 16 ✓ “Degree centrality increased by 9.76 for specialists and by 4.74 for generalists and out-degree centrality increased by 3.50 for specialists and by 2.46 for generalists.” — knowledge network degree and out-degree increases by role
- p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” — generalists output before and after GenAI implementation
- p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” — specialists output before and after GenAI implementation
- p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” — interaction effect on output for generalists vs specialists
- p. 18 ✓ “Notably, even though the percentage increase in output for generalists (28.3%) is only marginally higher than that for specialists (26.4%), this is because of their different baselines.” — percentage increase in output by role
- p. 18 ✓ “To provide additional insight into the mechanisms underlying these quantitative patterns, we conducted a small set of follow‑up interviews with employees in the treatment group (seven generalists and six specialists).” — number of interview participants by role

## c. The estimates mapped to the estimands

### E1 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for full sample, at 3-month difference

*No estimate mapped.*

### E2 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for full sample, at 3-month difference

*No estimate mapped.*

### E3 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for full sample, at 3-month difference

*No estimate mapped.*

### E4 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for full sample, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E4_text | main | text | Difference-in-differences treatment effect, clustered at team level |  |  |  |  |  |  |  | 6.65 | 6.65 | difference_in_differences | ties |  |  |  | < .001 |  | team level | p. 14 ✓ “For collaboration networks, degree centrality increased by 7.77 in the treatment group compared to 1.12 in the control group (MAI-Mcontrol = 6.65; p < .001).” |  |

*Why est_E4_text is the main estimate:* The text highlights this result as the main causal effect of the GenAI adoption on collaboration network degree centrality.

### E5 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for full sample, at 3-month difference

*No estimate mapped.*

### E6 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for full sample, at 3-month difference

*No estimate mapped.*

### E7 — In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for full sample, at 3-month difference

*No estimate mapped.*

### E8 — In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for full sample, at 3-month difference

*No estimate mapped.*

### E9 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for generalists vs specialists, at 3-month difference

*No estimate mapped.*

### E10 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for generalists vs specialists, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E10_text | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -3.954 | -3.954 | interaction | ties |  |  |  | < .05 |  | team level | p. 16 ✓ “As shown in Table 4b, the interaction between GenAI adoption and generalist status for in-degree centrality was negative and significant (b = -3.954; p < .05), indicating that generalists experienced a smaller gain.” |  |

*Why est_E10_text is the main estimate:* Reported as the primary test for the differential effect between generalists and specialists for knowledge in-degree centrality.

### E11 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for generalists vs specialists, at 3-month difference

*No estimate mapped.*

### E12 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for generalists vs specialists, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E12_text | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -0.151 | -0.151 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E12_text is the main estimate:* Reported as the primary test for the differential effect between generalists and specialists for collaboration degree centrality.

### E13 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for generalists vs specialists, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E13_text | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | 0.204 | 0.204 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E13_text is the main estimate:* Reported as the primary test for the differential effect between generalists and specialists for collaboration in-degree centrality.

### E14 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for generalists vs specialists, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E14_text | main | text | Interaction between GenAI adoption and generalist status |  |  |  |  |  |  |  | -0.506 | -0.506 | interaction | ties |  |  |  | > .10 |  | team level | p. 15 ✓ “As shown in Table 4b, the interaction terms capturing the differential effects of GenAI adoption for generalists relative to specialists are not statistically significant for degree centrality (b = -0.151; p > .10), in-degree centrality (b = 0.204; p > .10), or out-degree centrality (b = -0.506; p > .10).” |  |

*Why est_E14_text is the main estimate:* Reported as the primary test for the differential effect between generalists and specialists for collaboration out-degree centrality.

### E15 — In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for generalists vs specialists, at 3-month difference

*No estimate mapped.*

### E16 — In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for generalists vs specialists, at 3-month difference

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E16_text | main | text | Interaction between GenAI adoption and generalist status for output |  |  |  |  |  |  |  | 2.48 | 2.48 | interaction | projects |  |  |  | < .01 |  | team level | p. 18 ✓ “As shown in Table 4b, the interaction term between GenAI adoption and generalist status for output was positive and significant (b = 2.48; p < .01), indicating that generalists experience a substantially higher absolute increase in output than specialists.” |  |

*Why est_E16_text is the main estimate:* Main result testing the differential effect on output between generalists and specialists.

### E17 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E18 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network in-degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E19 — In Daily work tasks, GenAI Treatment versus Control on Knowledge network out-degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E20 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E21 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network in-degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E22 — In Daily work tasks, GenAI Treatment versus Control on Collaboration network out-degree centrality, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E23 — In Daily work tasks, GenAI Treatment versus Control on Satisfaction with knowledge access, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E24 — In Daily work tasks, GenAI Treatment versus Control on Number of projects managed, for team-level aggregated, at 3-month difference

*No estimate mapped.*

### E25 — In Daily work tasks, GenAI Treatment versus Pre-treatment baseline (AI group) on Number of projects managed, for generalists, at 3 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E25_text | main | text | Pre-post comparison for generalists |  | 12.7 | 4.63 |  | 16.3 | 4.63 |  |  |  | mean_difference | projects |  |  |  | < .001 | t = 13.17 |  | p. 18 ✓ “The results of our analysis show that generalists’ output, measured by projects managed, was significantly higher after the implementation of grounded GenAI (MAI.post = 16.30; SDAI.post = 4.63) compared to the baseline output before the implementation (MAI.pre = 12.7; SDAI.pre = 4.63; t = 13.17; p < .001).” |  |

*Why est_E25_text is the main estimate:* Provides the main within-group effect of GenAI adoption on output for generalists over time.

### E26 — In Daily work tasks, GenAI Treatment versus Pre-treatment baseline (AI group) on Number of projects managed, for specialists, at 3 months

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_E26_text | main | text | Pre-post comparison for specialists |  | 4.29 | 3.08 |  | 5.42 | 3.58 |  |  |  | mean_difference | projects |  |  |  | < .001 | t = 6.39 |  | p. 18 ✓ “The results for specialists show similar significant patterns after the implementation of grounded GenAI (MAI.post = 5.42; SDAI.post = 3.58) compared to the baseline output before the implementation (MAI.pre = 4.29; SDAI.pre = 3.08; t = 6.39; p < .001).” |  |

*Why est_E26_text is the main estimate:* Provides the main within-group effect of GenAI adoption on output for specialists over time.

### Estimands without a number

- E1: The coefficient is missing from the transcription of Table 4 and Figure 2, and the corresponding text quote was cut off in Pass b.
- E2: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E3: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E5: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E6: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E7: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E8: The coefficient is missing from the transcription of Table 4 and Figure 2.
- E9: The coefficient is missing from the transcription of Table 4.
- E11: The coefficient is missing from the transcription of Table 4.
- E15: The coefficient is missing from the transcription of Table 4.
- E17: The coefficient is missing from the transcription of Figure 2.
- E18: The coefficient is missing from the transcription of Figure 2.
- E19: The coefficient is missing from the transcription of Figure 2.
- E20: The coefficient is missing from the transcription of Figure 2.
- E21: The coefficient is missing from the transcription of Figure 2.
- E22: The coefficient is missing from the transcription of Figure 2.
- E23: The coefficient is missing from the transcription of Figure 2.
- E24: The coefficient is missing from the transcription of Figure 2.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Overview of covariate balance at the individual level (pre-treatment), column 'MAI.pre-Mcontrol.pre': Pre-treatment differences in outcomes and demographics between treatment and control groups (balance check)
- Table 1, Overview of covariate balance at the team level (pre-treatment), column 'MAI.pre-Mcontrol.pre': Pre-treatment differences in outcomes and demographics between treatment and control groups at team level (balance check)
- text, Page 15, 'Degree centrality increased by 7.34 for specialists and by 8.71 for generalists...': Pre-post differences in collaboration centrality for GenAI group by role (T1 vs C2)
- text, Page 16, 'Results for the knowledge network indicate specialists experienced an increase of 6.26 in their in-degree centrality...': Pre-post difference in knowledge in-degree centrality for GenAI group by role (T1 vs C2)
- text, Page 16, 'Degree centrality increased by 9.76 for specialists and by 4.74 for generalists...': Pre-post difference in knowledge degree and out-degree centrality for GenAI group by role (T1 vs C2)
- text, Page 18, 'percentage increase in output for generalists (28.3%) is only marginally higher than that for specialists (26.4%)': Percentage change in output from pre- to post-treatment for GenAI group by role
- text, Page 14, 'For knowledge networks, degree centrality increased by 5.21 in the treatment group compared to': Pre-post difference in knowledge degree centrality for GenAI group (and potentially diff-in-diff if not cut off)

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 1 ✓) |
| identification_strategy | "random_assignment" (p. 1 ✓) |
| experimental_design | "across_person" (p. 10 ✓) |
| unit_of_analysis | "individual" (p. 14 ✓) |
| data_source | ["experimental_data"] (p. 11 ✓) |
| period_start_year | 2024 (p. 11 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 11 ✓) |
| period_end_month | 12 |
| sample_size | 316 (p. 12 ✓) |
| preregistered | "not_stated" (p. 14 ✓) |
| incentivized | "not_stated" (p. 12 ✓) |
| focus_topic | ["productivity", "other"] [proposed: organizational_networks] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 1 ✓) |
| study_notes | "The paper estimates treatment effects by taking outcome differences (post minus pre) and comparing the treatment group to the control group using OLS." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Daily work routines" |
| task_label | "other" [proposed: general_knowledge_work] (p. 1 ✗) |
| soc_major_group | "not_applicable" (p. 10 ✓) |
| task_structure | "open_ended" (p. 9 ✓) |
| task_embodiment | "remote" (p. 9 ✓) |
| task_notes | "The task encompasses the natural day-to-day operations of employees at a technology services firm over a three-month period." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 11 ✓) |
| sample_population | "Employees in generalist (sales), specialist (technical support), and manager roles" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 9 ✓) |
| n_arm | 121 (p. 10 ✓) |
| arm_description | "Business as usual, relying on traditional methods like manual search in databases, personal expertise, and emailing colleagues." (p. 11 ✓) |
| arm_notes | "Control group operating concurrently with the treatment group without any access to the newly introduced GenAI tool." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "GenAI Treatment" |
| is_baseline | false |
| control_type | null (p. 9 ✓) |
| sample_population | "Employees in generalist (sales), specialist (technical support), and manager roles" (p. 11 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 9 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "Access to a grounded GenAI assistant connected to organizational knowledge bases, CRM, and communication data, providing real-time support and knowledge retrieval." (p. 9 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 and eventually GPT-4o" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 11 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Pre-treatment baseline (AI group)" |
| is_baseline | true |
| control_type | "no_ai_prior" (p. 11 ✓) |
| sample_population | "Employees in the treatment group prior to the intervention." (p. 10 ✓) |
| sample_population_type | "professionals_in_domain" (p. 10 ✓) |
| sample_expertise | "expert" (p. 10 ✓) |
| sample_representativeness | "non_representative_sample" (p. 9 ✓) |
| countries | ["Central Europe"] (p. 9 ✓) |
| n_arm | 197 (p. 10 ✓) |
| arm_description | "Baseline work output before the implementation of the grounded GenAI assistant." (p. 11 ✓) |
| arm_notes | "Pre-treatment values for the AI group." |
| ai_model | null (p. 11 ✓) |
| ai_role | "none" (p. 11 ✓) |
| is_agentic | null (p. 11 ✓) |
| ai_measure | null (p. 11 ✓) |

## The assembled record and its checks

1 task(s), 3 arm(s), 16 result row(s) (8 reference-arm rows, 16 marked main). Quotes found: 79/81.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Collaboration network degree centrality | full sample | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | full sample | 3-month difference | main | ✓ |  |  |  | 6.65 |  | < .001 | text |
| T1 | C |  | Knowledge network in-degree centrality | generalists vs specialists | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Knowledge network in-degree centrality | generalists vs specialists | 3-month difference | main | ✓ |  |  |  | -3.954 |  | < .05 | text |
| T1 | C |  | Collaboration network degree centrality | generalists vs specialists | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network degree centrality | generalists vs specialists | 3-month difference | main | ✓ |  |  |  | -0.151 |  | > .10 | text |
| T1 | C |  | Collaboration network in-degree centrality | generalists vs specialists | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network in-degree centrality | generalists vs specialists | 3-month difference | main | ✓ |  |  |  | 0.204 |  | > .10 | text |
| T1 | C |  | Collaboration network out-degree centrality | generalists vs specialists | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Collaboration network out-degree centrality | generalists vs specialists | 3-month difference | main | ✓ |  |  |  | -0.506 |  | > .10 | text |
| T1 | C |  | Number of projects managed | generalists vs specialists | 3-month difference | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Number of projects managed | generalists vs specialists | 3-month difference | main | ✓ |  |  |  | 2.48 |  | < .01 | text |
| T1 | T2 |  | Number of projects managed | generalists | 3 months | reference | ✓ |  | 12.7 | 4.63 |  |  |  | text |
| T1 | T1 | T2 | Number of projects managed | generalists | 3 months | main | ✓ |  | 16.3 | 4.63 |  |  | < .001 | text |
| T1 | T2 |  | Number of projects managed | specialists | 3 months | reference | ✓ |  | 4.29 | 3.08 |  |  |  | text |
| T1 | T1 | T2 | Number of projects managed | specialists | 3 months | main | ✓ |  | 5.42 | 3.58 |  |  | < .001 | text |

### Checks: 5 failing, 17 warnings

- **fail** `tasks[0].task_label` quote_not_found: quote not found in the PDF text (p. 1): "Daily work routines over three months, involving customer-facing sales, technical product and service support, and manag"
- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 10): "customer-facing sales, technical product and service support, and management"
- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2024 does not appear in its quote
- **fail** `tasks[0].arms` several_baselines: more than one baseline arm
- **fail** `tasks[0].arms` n_arm_exceeds_sample: sum of n_arm 515 exceeds sample_size 316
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
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O1
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O2
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O7
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O5
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O4
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O6
- **info** `estimands[T1]` grid_gap: task T1: no estimand for T1 vs T2 on O3

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 3; outcomes 8 of 8
- estimands: 24 in both runs, 2 only here, 0 only in r2
- estimates: 0 stable, 6 with a differing field, 2 without a counterpart in r2, 0 extra in r2
- design cells equal: study 11/13, tasks 3/4, arms 15/16

Disagreements:

- `study.data_source`: the runs give ('experimental_data',) and ('experimental_data', 'worker_household_survey')
- `study.focus_topic`: the runs give ('other', 'productivity') and ('productivity',)
- `tasks[0].soc_major_group`: the runs give 'not_applicable' and '41'
- `tasks[0].arms[1].ai_model`: the runs give 'GPT-4 and eventually GPT-4o' and 'GPT-4 and GPT-4o'
- `tasks[0].results[1]`: estimate est_E4_text: run r2 gives n_obs=316
- `tasks[0].results[3]`: estimate est_E10_text: run r2 gives n_obs=282
- `tasks[0].results[5]`: estimate est_E12_text: run r2 gives n_obs=282
- `tasks[0].results[7]`: estimate est_E13_text: run r2 gives n_obs=282
- `tasks[0].results[9]`: estimate est_E14_text: run r2 gives n_obs=282
- `tasks[0].results[11]`: estimate est_E16_text: run r2 gives n_obs=282
