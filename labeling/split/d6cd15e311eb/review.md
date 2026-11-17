# Split extraction, a trial — The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork (d6cd15e311eb)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 179,754 input and 99,690 output tokens, about $1.56. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | New product development workshop | Participants were assigned tasks within their own business units to develop viable ideas for new products, packaging, communication approaches, or retail execution. The process required generating initial ideas, selecting one, and developing a detailed solution. | R&D and commercial professionals at Procter & Gamble | p. 7 ✓ “The experiment was conducted as a one-day virtual product development workshop, involving 826 participants from P&G’s commercial and R&D functions.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | Working individually without generative AI assistance | R&D and commercial professionals | 154 | p. 8 ✓ “Individuals 154” | p. 8 ✓ “Specifically, the four conditions are (1) the control, an individual without AI (Individual No AI);” |
| C2 | T1 | yes | no_ai_concurrent | Team No AI | Working in a two-person team (one commercial and one R&D professional) without generative AI assistance | R&D and commercial professionals | 115 | p. 8 ✓ “Team participants 230 (115 teams)” | p. 8 ✓ “(2) Treatment 1 (T1), a team (R&D + commercial) without AI (Team No AI);” |
| T1 | T1 |  |  | Individual + AI | Working individually with access to a generative AI tool (GPT-4) after a one-hour training session | R&D and commercial professionals | 155 | p. 8 ✓ “Individuals 155” | p. 8 ✓ “(3) Treatment 2 (T2), an individual with AI (Individual + AI);” |
| T2 | T1 |  |  | Team + AI | Working in a two-person team (one commercial and one R&D professional) with access to a generative AI tool (GPT-4) after a one-hour training session | R&D and commercial professionals | 126 | p. 8 ✓ “Team participants 230 (115 teams” | p. 8 ✓ “(4) Treatment 3 (T3), a team (R&D + commercial) with AI (Team + AI).” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Quality | Standardized (SDs) | up | performance | rating | productivity_quality | output | Human expert evaluators assigned scores from 1 to 10 which were standardized based on the control group mean | p. 10 ✓ “Our primary outcome measure is Quality, which captures the overall quality of submitted solutions on a scale from 1 to 10.” |
| O2 | Solution Length | Words | up | performance | other | other | output | Word count of the submitted solution | p. 10 ✓ “Solution Length measures the total number of words in the solutions submitted by participants.” |
| O3 | Positive emotions | Standardized (SDs) | up | subjective |  | secondary_outcome | worker | Calculated as the difference between post-task and pretask survey responses on a 1-7 scale | p. 10 ✓ “Positive emotions combine participants’ reported levels of Enthusiasm, Energy, and Excitement” |
| O4 | Negative emotions | Standardized (SDs) | down | subjective |  | secondary_outcome | worker | Calculated as the difference between post-task and pretask survey responses on a 1-7 scale | p. 10 ✓ “negative emotions aggregate feelings of Anxiety, Frustration, and Distress.” |
| O5 | Top 10% Solutions | Probability | up | performance | pass_rate | productivity_quality | output | Binary indicator constructed from human expert evaluations | p. 17 ✓ “We created a binary measure called Top 10% Solutions, which equals one if a solution’s quality score (on a 1–10 scale) ranked in the highest decile” |
| O6 | Average quality of ideas generated | Standardized (SDs) | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 16 ✓ “Panel (a) shows the average quality of ideas generated across experimental conditions” |
| O7 | Probability of selecting highest-quality idea | Probability | up | performance | pass_rate | productivity_quality | output | Binary outcome based on matching the selected idea with the one rated highest by evaluators | p. 16 ✓ “Panel (b) displays the probability that participants selected their highest-quality idea to develop further.” |
| O8 | Gap between highest- and lowest-quality ideas | Score difference | neutral | performance | dispersion | performance_dispersion | output | Difference in quality scores between the highest and lowest rated ideas in a participant's generated set | p. 16 ✓ “Panel (c) displays the average gap between highest- and lowest-quality ideas within each portfolio.” |
| O9 | Quality of selected ideas | Standardized (SDs) | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 16 ✓ “Panel (d) shows the average quality of selected ideas” |
| O10 | Expected Quality | Percentage | up | subjective |  | secondary_outcome | worker | Post-task survey binary response | p. 10 ✓ “Expected Quality is a binary variable based on survey responses, where participants indicated whether they expected their solution to rank in the top 10%” |
| O11 | Degree of Solution Technicality | 1-7 Likert score | neutral | performance | other | other | output | Evaluated by human experts | p. 10 ✓ “we measured the degree of Technicality of a solution using a one-to-seven Likert score assigned by the same human evaluators” |
| O12 | Novelty | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 10 ✓ “Novelty measures the degree of innovation and originality in the submitted solutions on a scale from 1 to 10” |
| O13 | Feasibility | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 10 ✓ “Feasibility evaluates how practical and implementable the solutions are, also on a 1–10 scale.” |
| O14 | Impact | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |
| O15 | Business Potential | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | C2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Figure 3 | In New product development workshop, Team No AI versus Individual No AI on Quality, for full sample. | p. 10 ✓ “Table 2 quantifies these quality differences through regression analysis.” |
| E2 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Figure 3 | In New product development workshop, Individual + AI versus Individual No AI on Quality, for full sample. | p. 10 ✓ “Table 2 quantifies these quality differences through regression analysis.” |
| E3 | T1 | T2 vs C | O1 | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In New product development workshop, Team + AI versus Individual No AI on Quality, for full sample. | p. 10 ✓ “Table 2 quantifies these quality differences through regression analysis.” |
| E4 | T1 | T2 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Table 2 | In New product development workshop, Team + AI versus Team No AI on Quality, for full sample. | p. 11 ✓ “The p-values for the t-tests comparing Team + AI and Team No AI are reported.” |
| E5 | T1 | T1 vs C2 | O1 | full sample |  | ai_vs_no_ai |  | Figure 3 | In New product development workshop, Individual + AI versus Team No AI on Quality, for full sample. | p. 11 ✓ “The right panel compares solutions between teams without AI and individuals with AI assistance.” |
| E6 | T1 | C2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In New product development workshop, Team No AI versus Individual No AI on Solution Length, for full sample. | p. 11 ✓ “As shown in Table 3, these large effects persist across all specifications.” |
| E7 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In New product development workshop, Individual + AI versus Individual No AI on Solution Length, for full sample. | p. 11 ✓ “As shown in Table 3, these large effects persist across all specifications.” |
| E8 | T1 | T2 vs C | O2 | full sample |  | ai_vs_no_ai |  | Table 3 | In New product development workshop, Team + AI versus Individual No AI on Solution Length, for full sample. | p. 11 ✓ “As shown in Table 3, these large effects persist across all specifications.” |
| E9 | T1 | C2 vs C | O1 | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Team No AI versus Individual No AI on Quality, for Core jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E10 | T1 | T1 vs C | O1 | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Individual + AI versus Individual No AI on Quality, for Core jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E11 | T1 | T2 vs C | O1 | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Team + AI versus Individual No AI on Quality, for Core jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E12 | T1 | C2 vs C | O1 | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Team No AI versus Individual No AI on Quality, for Noncore jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E13 | T1 | T1 vs C | O1 | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Individual + AI versus Individual No AI on Quality, for Noncore jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E14 | T1 | T2 vs C | O1 | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In New product development workshop, Team + AI versus Individual No AI on Quality, for Noncore jobs. | p. 11 ✓ “We start by examining the heterogeneity of the results across workers who have different familiarity with this type of task, as shown in Figure 4 and the corresponding Table 4.” |
| E15 | T1 | C2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In New product development workshop, Team No AI versus Individual No AI on Positive emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E16 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In New product development workshop, Individual + AI versus Individual No AI on Positive emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E17 | T1 | T2 vs C | O3 | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In New product development workshop, Team + AI versus Individual No AI on Positive emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E18 | T1 | C2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In New product development workshop, Team No AI versus Individual No AI on Negative emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E19 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In New product development workshop, Individual + AI versus Individual No AI on Negative emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E20 | T1 | T2 vs C | O4 | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In New product development workshop, Team + AI versus Individual No AI on Negative emotions, for full sample. | p. 13 ✓ “Tables 5 and 6 confirm these results.” |
| E21 | T1 | C2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team No AI versus Individual No AI on Average quality of ideas generated, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E22 | T1 | T1 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Individual + AI versus Individual No AI on Average quality of ideas generated, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E23 | T1 | T2 vs C | O6 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team + AI versus Individual No AI on Average quality of ideas generated, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E24 | T1 | C2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team No AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E25 | T1 | T1 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Individual + AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E26 | T1 | T2 vs C | O7 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team + AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E27 | T1 | C2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team No AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E28 | T1 | T1 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Individual + AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E29 | T1 | T2 vs C | O8 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team + AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E30 | T1 | C2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team No AI versus Individual No AI on Quality of selected ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E31 | T1 | T1 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Individual + AI versus Individual No AI on Quality of selected ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E32 | T1 | T2 vs C | O9 | full sample |  | ai_vs_no_ai |  | Figure 8 | In New product development workshop, Team + AI versus Individual No AI on Quality of selected ideas, for full sample. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| E33 | T1 | C2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In New product development workshop, Team No AI versus Individual No AI on Top 10% Solutions, for full sample. | p. 17 ✓ “Specifically, as quantified in Table 9, teams with AI were 9.2 percentage points more likely to produce solutions in the top decile” |
| E34 | T1 | T1 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In New product development workshop, Individual + AI versus Individual No AI on Top 10% Solutions, for full sample. | p. 17 ✓ “Specifically, as quantified in Table 9, teams with AI were 9.2 percentage points more likely to produce solutions in the top decile” |
| E35 | T1 | T2 vs C | O5 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In New product development workshop, Team + AI versus Individual No AI on Top 10% Solutions, for full sample. | p. 17 ✓ “Specifically, as quantified in Table 9, teams with AI were 9.2 percentage points more likely to produce solutions in the top decile” |
| E36 | T1 | T2 vs C2 | O5 | full sample |  | ai_vs_no_ai |  | Table 9 | In New product development workshop, Team + AI versus Team No AI on Top 10% Solutions, for full sample. | p. 17 ✓ “The p-values for the t-tests comparing Team + AI with Team No AI and Individual + AI are reported.” |
| E37 | T1 | T2 vs T1 | O5 | full sample |  | other |  | Table 9 | In New product development workshop, Team + AI versus Individual + AI on Top 10% Solutions, for full sample. | p. 17 ✓ “The p-values for the t-tests comparing Team + AI with Team No AI and Individual + AI are reported.” |
| E38 | T1 | C2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 10 | In New product development workshop, Team No AI versus Individual No AI on Expected Quality, for full sample. | p. 17 ✓ “As shown in Figure 10, AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10%” |
| E39 | T1 | T1 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 10 | In New product development workshop, Individual + AI versus Individual No AI on Expected Quality, for full sample. | p. 17 ✓ “As shown in Figure 10, AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10%” |
| E40 | T1 | T2 vs C | O10 | full sample |  | ai_vs_no_ai |  | Figure 10 | In New product development workshop, Team + AI versus Individual No AI on Expected Quality, for full sample. | p. 17 ✓ “As shown in Figure 10, AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10%” |
| E41 | T1 | T1 vs C | O11 | Commercial participants |  | ai_vs_no_ai |  | Figure 5 | In New product development workshop, Individual + AI versus Individual No AI on Degree of Solution Technicality, for Commercial participants. | p. 12 ✓ “Figure 5 illustrates the difference in idea generation between commercial and technical participants, with and without AI assistance.” |
| E42 | T1 | T1 vs C | O11 | Technical participants |  | ai_vs_no_ai |  | Figure 5 | In New product development workshop, Individual + AI versus Individual No AI on Degree of Solution Technicality, for Technical participants. | p. 12 ✓ “Figure 5 illustrates the difference in idea generation between commercial and technical participants, with and without AI assistance.” |
| E43 | T1 | T2 vs C2 | O11 | full sample |  | ai_vs_no_ai |  | Figure 11 | In New product development workshop, Team + AI versus Team No AI on Degree of Solution Technicality, for full sample. | p. 17 ✓ “Figure 11 shows the distribution of solution types, ranging from technically focused to market-focused approaches.” |
| E44 | T1 | C2 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team No AI versus Individual No AI on Novelty, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E45 | T1 | T1 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Individual + AI versus Individual No AI on Novelty, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E46 | T1 | T2 vs C | O12 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team + AI versus Individual No AI on Novelty, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E47 | T1 | C2 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team No AI versus Individual No AI on Feasibility, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E48 | T1 | T1 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Individual + AI versus Individual No AI on Feasibility, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E49 | T1 | T2 vs C | O13 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team + AI versus Individual No AI on Feasibility, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E50 | T1 | C2 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team No AI versus Individual No AI on Impact, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E51 | T1 | T1 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Individual + AI versus Individual No AI on Impact, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E52 | T1 | T2 vs C | O14 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team + AI versus Individual No AI on Impact, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E53 | T1 | C2 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team No AI versus Individual No AI on Business Potential, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E54 | T1 | T1 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Individual + AI versus Individual No AI on Business Potential, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |
| E55 | T1 | T2 vs C | O15 | full sample |  | ai_vs_no_ai |  |  | In New product development workshop, Team + AI versus Individual No AI on Business Potential, for full sample. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality, whereas no significant differences emerge for Feasibility.” |

## b. The exhibits as printed

### Table 1 (p. 8) — Table 1. Summary Statistics

Cells found on the page: 60/60 (table_cells).

**Panel Panel A: Individual**

**Panel A: Individual**
|  | Individual No AI | Individual + AI | Mean diff. |
|---|---|---|---|
| Female | 0.578 (0.494) | 0.555 (0.497) | -0.023 |
| Male | 0.422 (0.494) | 0.432 (0.495) | 0.010 |
| Band level | 2.071 (0.742) | 2.065 (0.762) | -0.006 |
| Experience inside company (years) | 12.351 (8.293) | 11.816 (7.807) | -0.535 |
| R&D specialist | 0.604 (0.491) | 0.594 (0.493) | -0.010 |
| Use of ChatGPT at work (1–5 Likert) | 2.786 (1.126) | 2.735 (1.206) | -0.050 |
| Use of ChatGPT personal (1–5 Likert) | 2.468 (1.200) | 2.529 (1.147) | 0.061 |
| Access to ChatGPT at work (yes = 1, no = 0) | 0.812 (0.392) | 0.800 (0.401) | -0.012 |
| Expectation of AI use at work pre-exp (1–5 Likert) | 3.539 (0.951) | 3.555 (1.027) | 0.016 |
| Individuals | 154 | 155 |  |

**Panel Panel B: Team**

**Panel B: Team**
|  | Team No AI | Team + AI | Mean diff. |
|---|---|---|---|
| Female | 0.596 (0.492) | 0.556 (0.498) | -0.040 |
| Male | 0.404 (0.492) | 0.444 (0.498) | 0.040 |
| Band level | 2.000 (0.714) | 2.083 (0.734) | 0.083 |
| Experience inside company (years) | 10.091 (7.616) | 10.476 (8.108) | 0.385 |
| R&D specialist | 0.500 (0.501) | 0.500 (0.501) | 0.000 |
| Use of ChatGPT at work (1–5 Likert) | 2.574 (1.225) | 2.615 (1.179) | 0.041 |
| Use of ChatGPT personal (1–5 Likert) | 2.326 (1.056) | 2.480 (1.092) | 0.154 |
| Access to ChatGPT at work (yes = 1, no = 0) | 0.713 (0.427) | 0.746 (0.384) | 0.033 |
| Expectation of AI use at work pre-exp (1–5 Likert) | 3.430 (1.003) | 3.534 (1.021) | 0.103 |
| Team participants | 230 (115 teams) | 252 (126 teams) |  |

*Notes:* Notes. Standard deviations are in parentheses. Diff., difference; pre-exp, pre-experiment.

### Table 2 (p. 11) — Table 2. Solution Quality (Standardized)

Cells found on the page: 34/34 (table_cells).

|  | Quality | Quality | Quality |
|---|---|---|---|
| Team No AI | 0.245** | 0.262** | 0.307** |
| Team No AI (SE) | (0.120) | (0.122) | (0.131) |
| Individual + AI | 0.373*** | 0.386*** | 0.370*** |
| Individual + AI (SE) | (0.106) | (0.108) | (0.107) |
| Team + AI | 0.392*** | 0.404*** | 0.463*** |
| Team + AI (SE) | (0.122) | (0.123) | (0.139) |
| Team + AI - Team No AI | p = 0.242 | p = 0.254 | p = 0.216 |
| Fixed effects | X | X |  |
| Controls |  |  | X |
| Control mean | 0.000 | -0.173 | 0.306 |
| Control mean (SE) | (0.081) | (0.173) | (0.228) |
| Observations | 550 | 550 | 550 |
| Adjusted R2 | 0.023 | 0.023 | 0.048 |

*Notes:* Notes. The p-values for the t-tests comparing Team + AI and Team No AI are reported. Fixed effects and controls are as discussed in the text. **p < 0.05; ***p < 0.01.

### Table 3 (p. 12) — Table 3. Solution Length

Cells found on the page: 28/28 (table_cells).

|  | Length | Length | Length |
|---|---|---|---|
| Team No AI | 30.456 | 56.746* | 57.184+ |
| Team No AI (SE) | (27.419) | (30.865) | (38.673) |
| Individual + AI | 504.507*** | 511.568*** | 503.833*** |
| Individual + AI (SE) | (42.963) | (45.206) | (45.081) |
| Team + AI | 543.745*** | 556.997*** | 551.578*** |
| Team + AI (SE) | (42.328) | (43.737) | (51.989) |
| Fixed effects | X | X |  |
| Controls |  |  | X |
| Control mean | 381.422 | 306.565 | 336.197 |
| Observations | 550 | 550 | 550 |
| Adjusted R2 | 0.317 | 0.337 | 0.344 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. +p < 0.2; *p < 0.1; ***p < 0.01.

### Table 4 (p. 13) — Table 4. Solution Quality by Familiarity with the Type of Task (Standardized)

Cells found on the page: 60/60 (table_cells).

|  | Noncore jobs Model 1 | Noncore jobs Model 2 | Noncore jobs Model 3 | Core jobs Model 1 | Core jobs Model 2 | Core jobs Model 3 |
|---|---|---|---|---|---|---|
| Team No AI | 0.023 | 0.026 | -0.132 | 0.309** | 0.328** | 0.377** |
| Team No AI (SE) | (0.228) | (0.240) | (0.248) | (0.152) | (0.151) | (0.165) |
| Individual + AI | 0.324** | 0.356** | 0.360** | 0.433*** | 0.457*** | 0.457*** |
| Individual + AI (SE) | (0.149) | (0.151) | (0.156) | (0.152) | (0.150) | (0.153) |
| Team + AI | 0.330+ | 0.299+ | 0.203 | 0.397** | 0.386** | 0.455** |
| Team + AI (SE) | (0.213) | (0.212) | (0.253) | (0.157) | (0.157) | (0.179) |
| Fixed effects | X | X | X | X | X | X |
| Controls |  |  | X |  |  | X |
| Control mean | -0.009 | -0.194 | 0.382 | 0.010 | -0.143 | 0.311 |
| Control mean (SE) | (0.112) | (0.258) | (0.336) | (0.117) | (0.232) | (0.317) |
| Observations | 218 | 218 | 218 | 332 | 332 | 332 |
| Adjusted R2 | 0.014 | 0.009 | 0.032 | 0.019 | 0.040 | 0.062 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. +p < 0.2; **p < 0.05; ***p < 0.01.

### Table 5 (p. 14) — Table 5. Evolution of Self-Reported Positive Emotions Before and After the Task (Standardized)

Cells found on the page: 28/28 (table_cells).

|  | Positive emotions | Positive emotions | Positive emotions |
|---|---|---|---|
| Team No AI | 0.269** | 0.254** | 0.257* |
| Team No AI (SE) | (0.124) | (0.126) | (0.137) |
| Individual + AI | 0.457*** | 0.475*** | 0.485*** |
| Individual + AI (SE) | (0.107) | (0.106) | (0.106) |
| Team + AI | 0.635*** | 0.635*** | 0.666*** |
| Team + AI (SE) | (0.131) | (0.129) | (0.153) |
| Fixed effects | X | X |  |
| Controls |  |  | X |
| Control mean | 0.000 | -0.315 | 0.012 |
| Observations | 533 | 533 | 533 |
| Adjusted R2 | 0.050 | 0.064 | 0.070 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. *p < 0.1; **p < 0.05; ***p < 0.01.

### Table 6 (p. 14) — Table 6. Evolution of Self-Reported Negative Emotions Before and After the Task (Standardized)

Cells found on the page: 31/31 (table_cells).

|  | Negative emotions | Negative emotions | Negative emotions |
|---|---|---|---|
| Team No AI | -0.136 | -0.094 | -0.006 |
| Team No AI (SE) | (0.124) | (0.121) | (0.141) |
| Individual + AI | -0.233** | -0.247** | -0.263** |
| Individual + AI (SE) | (0.117) | (0.116) | (0.117) |
| Team + AI | -0.235** | -0.221* | -0.157 |
| Team + AI (SE) | (0.118) | (0.116) | (0.138) |
| Fixed effects | X | X |  |
| Controls |  |  | X |
| Control mean | 0.000 | 0.166 | 0.068 |
| Control mean (SE) | (0.082) | (0.166) | (0.252) |
| Observations | 530 | 530 | 530 |
| Adjusted R2 | 0.005 | 0.022 | 0.031 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. *p < 0.1; **p < 0.05.

### Table 7 (p. 15) — Table 7. Average Evolution of Self-Reported Positive Emotions Before and After the Task Based on Expectation of Use of AI at Work

Cells found on the page: 31/31 (table_cells).

|  | Without AI (control) Positive emotions | Without AI (control) Positive emotions | Without AI (control) Positive emotions | With AI (treatment) Positive emotions | With AI (treatment) Positive emotions | With AI (treatment) Positive emotions |
|---|---|---|---|---|---|---|
| Diff. in expected use of GenAI | 0.297* | 0.231+ | 0.140 | 0.678*** | 0.701*** | 0.638*** |
| Diff. in expected use of GenAI (SE) | (0.171) | (0.178) | (0.182) | (0.248) | (0.234) | (0.243) |
| Fixed effects |  | X | X |  | X | X |
| Controls |  |  | X |  |  | X |
| Control mean | -0.992 | -1.606 | -1.083 | 0.013 | -0.931 | 0.992 |
| Observations | 262 | 262 | 262 | 271 | 271 | 271 |
| Adjusted R2 | 0.007 | 0.025 | 0.036 | 0.029 | 0.059 | 0.086 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. Diff., Difference. +p < 0.2; *p < 0.1; ***p < 0.01.

### Table 8 (p. 15) — Table 8. Average Evolution of Self-Reported Negative Emotions Before and After the Task Based on Expectation of Use of AI at Work

Cells found on the page: 31/31 (table_cells).

|  | Without AI (control) Negative emotions | Without AI (control) Negative emotions | Without AI (control) Negative emotions | With AI (treatment) Negative emotions | With AI (treatment) Negative emotions | With AI (treatment) Negative emotions |
|---|---|---|---|---|---|---|
| Diff. in expected use of GenAI | -0.270* | -0.240* | -0.170 | -0.581*** | -0.607*** | -0.663*** |
| Diff. in expected use of GenAI (SE) | (0.137) | (0.144) | (0.154) | (0.190) | (0.188) | (0.201) |
| Fixed effects |  | X | X |  | X | X |
| Controls |  |  | X |  |  | X |
| Control mean | -0.134 | 0.122 | 0.109 | -0.449** | 0.110 | 0.880 |
| Observations | 259 | 259 | 259 | 271 | 271 | 271 |
| Adjusted R2 | 0.007 | 0.032 | 0.071 | 0.023 | 0.028 | 0.077 |

*Notes:* Notes. Standard errors are in parentheses. Fixed effects and controls are as discussed in the text. Diff., Difference. *p < 0.1; **p < 0.05; ***p < 0.01.

### Table 9 (p. 17) — Table 9. Probability of Being Rated Top 10% of Quality Scores

Cells found on the page: 34/34 (table_cells).

|  | Top quality | Top quality | Top quality |
|---|---|---|---|
| Team No AI | 0.037 | 0.045+ | 0.054+ |
| Team No AI (SE) | (0.033) | (0.034) | (0.041) |
| Individual + AI | 0.019 | 0.029 | 0.030 |
| Individual + AI (SE) | (0.029) | (0.029) | (0.029) |
| Team + AI | 0.092** | 0.098** | 0.112** |
| Team + AI (SE) | (0.037) | (0.038) | (0.045) |
| Team + AI - Team No AI | p = 0.190 | p = 0.207 | p = 0.175 |
| Team + AI - Individual + AI | p = 0.061 | p = 0.077 | p = 0.069 |
| Fixed effects | X | X |  |
| Controls |  |  | X |
| Control mean | 0.058 | -0.040 | 0.025 |
| Observations | 550 | 550 | 550 |
| Adjusted R2 | 0.008 | 0.010 | 0.003 |

*Notes:* Notes. The p-values for the t-tests comparing Team + AI with Team No AI and Individual + AI are reported. Fixed effects and controls are as discussed in the text. +p < 0.2; **p < 0.05.

### Figure 1 (p. 9) — Figure 1. Treatment Matrix

Note. This figure displays the 2 × 2 experimental design showing four conditions: individuals and teams working either with or without AI assistance.

### Figure 2 (p. 11) — Figure 2. Average Solution Quality

Note. This figure displays the average quality scores for solutions across different groups, showing the relative performance of AI-treated versus non-AI-treated groups with standard errors.

### Figure 3 (p. 11) — Figure 3. Pairwise Density Comparisons

Notes. These figures illustrate the pairwise comparisons of solution quality distributions across different experimental conditions. The left panel compares solutions between individuals and teams working without AI assistance. The middle panel shows the quality distribution between individuals working alone with and without AI assistance. The right panel compares solutions between teams without AI and individuals with AI assistance.

### Figure 4 (p. 12) — Figure 4. Average Solution Quality: Core Jobs vs. Not

Note. This figure displays the average quality scores for solutions across different groups, separating between participants who are more familiar with this type of task (on the left) and participants less familiar with it (on the right) with standard errors.

### Figure 5 (p. 13) — Figure 5. Degree of Solution Technicality for Individuals

Notes. These figures illustrate the difference in idea generation between commercial and technical participants, with and without AI assistance. In both graphs, blue represents commercial participants and yellow represents technical participants. The x-axis indicates the commercial nature of ideas, with higher values representing more technically oriented suggestions.

### Figure 6 (p. 14) — Figure 6. Evolution of Positive Emotions During the Task

Notes. This figure presents the difference in self-reported positive emotions among participants before and after the task, comparing AI-treated and non-AI-treated groups to examine the emotional impact of AI on teamwork with standard errors. Positive emotions are answers to questions about enthusiasm, energy, and excitement. Higher numbers indicate stronger emotional responses.

### Figure 7 (p. 14) — Figure 7. Evolution of Negative Emotions During the Task

Notes. This figure presents the reduction in self-reported negative emotions among participants before and after the task, comparing AI-treated and non-AI-treated groups to examine the emotional impact of AI on teamwork with standard errors. Negative emotions are answers to questions about anxiety, frustration, and distress. Higher numbers indicate negative emotions decreased.

### Figure 8 (p. 16) — Figure 8. Decomposition of AI’s Impact on the New Product Development Process

Notes. Panel (a) shows the average quality of ideas generated across experimental conditions, standardized relative to the control group (Individual No AI). Panel (b) displays the probability that participants selected their highest-quality idea to develop further. Panel (c) displays the average gap between highest- and lowest-quality ideas within each portfolio. Panel (d) shows the average quality of selected ideas; although AI conditions show higher absolute quality, this reflects their elevated baseline rather than improved selection capability. All error bars represent standard errors.

### Figure 9 (p. 17) — Figure 9. Top 10% Solutions

Note. This figure displays the proportion of top 10% solutions across different treatments with standard errors.

### Figure 10 (p. 18) — Figure 10. Perceived Likelihood of Top 10 Percent Placement by Treatment Group

Notes. This table shows the percentage of participants in each treatment group who expected their solution to rank among the top 10 percent. It reflects participants’ confidence in their solutions across different conditions with standard errors.

### Figure 11 (p. 18) — Figure 11. Degree of Solution Technicality for Teams

Notes. These figures illustrate the difference in idea generation for teams. Dark blue represents Team No AI, and red represents Team + AI. The x-axis indicates the commercial nature of ideas, with higher values representing more technically oriented suggestions.

### Figure 12 (p. 19) — Figure 12. Retention of AI-Aided Solutions

Notes. This figure shows the distribution of AI-generated content retained in final solutions for AI-treated participants (individuals and teams). The retention rate represents the proportion of sentences in submitted solutions that were originally produced by AI (with at least 90% similarity), excluding content from initial human prompts.

### Numbers stated in the text

- p. 3 ✓ “Our research addresses these questions through a field experiment and organizational upskilling program involving 791 experienced professionals at Procter & Gamble (P&G), a global consumer packaged goods company with roughly 7,000 research and development (R&D) professionals worldwide.” — sample size and company workforce
- p. 3 ✓ “Our participants were randomly assigned to one of four conditions, in a 2 × 2 experimental design: (1) an individual working without GenAI, (2) a team of two humans without GenAI, (3) individuals with GenAI, and (4) a team of two humans plus GenAI.” — experimental design arms
- p. 8 ✓ “The experiment was conducted as a one-day virtual product development workshop, involving 826 participants from P&G’s commercial and R&D functions.” — initial sample size
- p. 8 ✓ “Our analyses focus on 791 of these participants, 8 who were randomly assigned across four conditions” — analyzed sample size
- p. 11 ✓ “Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI (p < 0.05), highlighting the traditional benefits of collaboration.” — effect on quality for teams without AI vs individuals without AI
- p. 10 ✓ “The impact of AI is greater: individuals with AI dem onstrate a 0.37 standard deviation increase (p < 0.01), and teams with AI show a 0.39 standard deviation Dell’Acqua et” — effect on quality for AI users
- p. 14 ✓ “Specifically, individuals with AI showed a 0.457 standard deviation increase in positive emotions (p < 0.01) compared with the control group, and teams with AI demonstrated an even larger 0.635 standard deviation increase (p < 0.01).” — positive emotion effect
- p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and  0.235 standard deviations respectively, p < 0.05).” — negative emotion effect
- p. 15 ✓ “This selection process reveals an interesting pattern: teams without AI demonstrate the strongest capability at identifying their best idea from their portfolio of five, correctly selecting their highest-quality concept approximately 50% of the time compared with roughly 37% for AI-enabled conditions.” — selection effectiveness percentages
- p. 17 ✓ “Specifically, as quantified in Table 9 , teams with AI were 9.2 percentage points more likely to produce solutions in the top decile compared with the control mean of 5.8%, which corresponds to roughly three times more chances of being in the top decile of solutions.” — probability of top decile solutions
- p. 17 ✓ “AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10% compared with the control group (p < 0.05), suggesting a disconnect between actual and perceived performance.” — perceived likelihood of top 10% placement
- p. 18 ✓ “AI, teams exhibit a clear bimodal distribution (bimodal ity coefficient � 0.564), suggesting that solutions tend to cluster around either technical or commercial orienta tions, likely reflecting the dominant perspective of the more influential team member” — bimodality coefficient for teams without AI
- p. 19 ✓ “In contrast, AI-enabled teams show a more uniform, unimodal distribution (bimodality coefficient = 0.482), while maintaining similar overall levels of technical content.” — bimodality coefficient for AI-enabled teams
- p. 19 ✓ “Our results begin by confirming traditional assumptions about team effectiveness—teams without AI demonstrated modestly better performance (0.24 standard deviation, which represents around 6.3% improvement on the final outcome) compared with individuals working alone, reflecting the traditional benefits of cross-functional collaboration.” — performance improvement of teams without AI over individuals
- p. 19 ✓ “Individuals working with AI showed a 0.37 standard deviation performance increase (equating to around 9.6% improvement) over the baseline of working alone without AI.” — performance improvement of individuals with AI over baseline
- p. 19 ✓ “Teams augmented with AI showed similar levels of improvement (0.39 standard deviations, or around 10.2% improvement, over baseline): their performance was not significantly different from that of individuals using AI.” — performance improvement of teams with AI over baseline
- p. 20 ✓ “Individuals using AI performed about 0.37 standard deviations higher than individuals without AI, whereas teams using AI outperformed teams without AI by about 0.15 standard deviations.” — standard deviations performance comparisons
- p. 20 ✓ “This pattern suggests that roughly 40% of the solo performance improvement likely reflects AI enhancing noncollaborative aspects of work that also benefit teams, whereas the remaining 60% appears linked to AI substituting for some collaborative functions that human teammates typically provide.” — decomposition of AI performance improvement
- p. 20 ✓ “Moreover, AI-augmented teams were signifi cantly more likely to produce high-quality ideas in the top decile of the distribution, with Team + AI showing roughly three times the likelihood of breakthrough solu tions compared with individuals without AI, indicating Dell’Acqua et al.: The Cybernetic Teammate Organization Science” — likelihood of breakthrough solutions for AI-augmented teams vs individuals without AI

## c. The estimates mapped to the estimands

### E1 — In New product development workshop, Team No AI versus Individual No AI on Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_1 | main | Table 2, col Quality (Column 1), row Team No AI | Model 1 |  | 0.0 |  |  |  |  | 550 | 0.245** | 0.245 | regression_coefficient | SDs | 0.12 |  |  | ** |  |  | p. 11 ✓ “Team No AI \| 0.245** \| 0.262** \| 0.307**” | p. 11 ✓ “Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI (p < 0.05), highlighting the traditional benefits of collaboration.” |
| E1_2 | supporting | Table 2, col Quality (Column 2), row Team No AI | Model 2 |  | -0.173 |  |  |  |  | 550 | 0.262** | 0.262 | regression_coefficient | SDs | 0.122 |  |  | ** |  |  | p. 11 ✓ “Team No AI \| 0.245** \| 0.262** \| 0.307**” |  |
| E1_3 | supporting | Table 2, col Quality (Column 3), row Team No AI | Model 3 |  | 0.306 |  |  |  |  | 550 | 0.307** | 0.307 | regression_coefficient | SDs | 0.131 |  |  | ** |  |  | p. 11 ✓ “Team No AI \| 0.245** \| 0.262** \| 0.307**” |  |

*Why E1_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E2 — In New product development workshop, Individual + AI versus Individual No AI on Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_1 | main | Table 2, col Quality (Column 1), row Individual + AI | Model 1 |  | 0.0 |  |  |  |  | 550 | 0.373*** | 0.373 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 11 ✓ “Individual + AI \| 0.373*** \| 0.386*** \| 0.370***” | p. 10 ✓ “The impact of AI is greater: individuals with AI dem onstrate a 0.37 standard deviation increase (p < 0.01)” |
| E2_2 | supporting | Table 2, col Quality (Column 2), row Individual + AI | Model 2 |  | -0.173 |  |  |  |  | 550 | 0.386*** | 0.386 | regression_coefficient | SDs | 0.108 |  |  | *** |  |  | p. 11 ✓ “Individual + AI \| 0.373*** \| 0.386*** \| 0.370***” |  |
| E2_3 | supporting | Table 2, col Quality (Column 3), row Individual + AI | Model 3 |  | 0.306 |  |  |  |  | 550 | 0.370*** | 0.37 | regression_coefficient | SDs | 0.107 |  |  | *** |  |  | p. 11 ✓ “Individual + AI \| 0.373*** \| 0.386*** \| 0.370***” |  |

*Why E2_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E3 — In New product development workshop, Team + AI versus Individual No AI on Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_1 | main | Table 2, col Quality (Column 1), row Team + AI | Model 1 |  | 0.0 |  |  |  |  | 550 | 0.392*** | 0.392 | regression_coefficient | SDs | 0.122 |  |  | *** |  |  | p. 11 ✓ “Team + AI \| 0.392*** \| 0.404*** \| 0.463***” | p. 10 ✓ “...and teams with AI show a 0.39 standard deviation” |
| E3_2 | supporting | Table 2, col Quality (Column 2), row Team + AI | Model 2 |  | -0.173 |  |  |  |  | 550 | 0.404*** | 0.404 | regression_coefficient | SDs | 0.123 |  |  | *** |  |  | p. 11 ✓ “Team + AI \| 0.392*** \| 0.404*** \| 0.463***” |  |
| E3_3 | supporting | Table 2, col Quality (Column 3), row Team + AI | Model 3 |  | 0.306 |  |  |  |  | 550 | 0.463*** | 0.463 | regression_coefficient | SDs | 0.139 |  |  | *** |  |  | p. 11 ✓ “Team + AI \| 0.392*** \| 0.404*** \| 0.463***” |  |

*Why E3_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E4 — In New product development workshop, Team + AI versus Team No AI on Quality, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_1 | main | text | Text estimate |  |  |  |  |  |  |  | 0.15 | 0.15 | regression_coefficient | SDs |  |  |  |  |  |  | p. 20 ✓ “whereas teams using AI outperformed teams without AI by about 0.15 standard deviations” |  |
| E4_2 | supporting | Table 2, col Quality (Column 1), row Team + AI - Team No AI | Model 1 |  |  |  |  |  |  | 550 | p = 0.242 |  |  |  |  |  | 0.242 | p = 0.242 |  |  | p. 11 ✓ “Team + AI - Team No AI \| p = 0.242 \| p = 0.254 \| p = 0.216” |  |
| E4_3 | supporting | Table 2, col Quality (Column 2), row Team + AI - Team No AI | Model 2 |  |  |  |  |  |  | 550 | p = 0.254 |  |  |  |  |  | 0.254 | p = 0.254 |  |  | p. 11 ✓ “Team + AI - Team No AI \| p = 0.242 \| p = 0.254 \| p = 0.216” |  |

*Why E4_1 is the main estimate:* Reported in text as effect value 0.15 SD.

### E5 — In New product development workshop, Individual + AI versus Team No AI on Quality, for full sample.

*No estimate mapped.*

### E6 — In New product development workshop, Team No AI versus Individual No AI on Solution Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_1 | main | Table 3, col Length (Column 1), row Team No AI | Model 1 |  | 381.422 |  |  |  |  | 550 | 30.456 | 30.456 | regression_coefficient | words | 27.419 |  |  |  |  |  | p. 12 ✓ “Team No AI \| 30.456 \| 56.746* \| 57.184+” |  |
| E6_2 | supporting | Table 3, col Length (Column 2), row Team No AI | Model 2 |  | 306.565 |  |  |  |  | 550 | 56.746* | 56.746 | regression_coefficient | words | 30.865 |  |  | * |  |  | p. 12 ✓ “Team No AI \| 30.456 \| 56.746* \| 57.184+” |  |
| E6_3 | supporting | Table 3, col Length (Column 3), row Team No AI | Model 3 |  | 336.197 |  |  |  |  | 550 | 57.184+ | 57.184 | regression_coefficient | words | 38.673 |  |  | + |  |  | p. 12 ✓ “Team No AI \| 30.456 \| 56.746* \| 57.184+” |  |

*Why E6_1 is the main estimate:* Model 1 specification is the primary approach in text.

### E7 — In New product development workshop, Individual + AI versus Individual No AI on Solution Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_1 | main | Table 3, col Length (Column 1), row Individual + AI | Model 1 |  | 381.422 |  |  |  |  | 550 | 504.507*** | 504.507 | regression_coefficient | words | 42.963 |  |  | *** |  |  | p. 12 ✓ “Individual + AI \| 504.507*** \| 511.568*** \| 503.833***” |  |
| E7_2 | supporting | Table 3, col Length (Column 2), row Individual + AI | Model 2 |  | 306.565 |  |  |  |  | 550 | 511.568*** | 511.568 | regression_coefficient | words | 45.206 |  |  | *** |  |  | p. 12 ✓ “Individual + AI \| 504.507*** \| 511.568*** \| 503.833***” |  |
| E7_3 | supporting | Table 3, col Length (Column 3), row Individual + AI | Model 3 |  | 336.197 |  |  |  |  | 550 | 503.833*** | 503.833 | regression_coefficient | words | 45.081 |  |  | *** |  |  | p. 12 ✓ “Individual + AI \| 504.507*** \| 511.568*** \| 503.833***” |  |

*Why E7_1 is the main estimate:* Model 1 specification.

### E8 — In New product development workshop, Team + AI versus Individual No AI on Solution Length, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_1 | main | Table 3, col Length (Column 1), row Team + AI | Model 1 |  | 381.422 |  |  |  |  | 550 | 543.745*** | 543.745 | regression_coefficient | words | 42.328 |  |  | *** |  |  | p. 12 ✓ “Team + AI \| 543.745*** \| 556.997*** \| 551.578***” |  |
| E8_2 | supporting | Table 3, col Length (Column 2), row Team + AI | Model 2 |  | 306.565 |  |  |  |  | 550 | 556.997*** | 556.997 | regression_coefficient | words | 43.737 |  |  | *** |  |  | p. 12 ✓ “Team + AI \| 543.745*** \| 556.997*** \| 551.578***” |  |
| E8_3 | supporting | Table 3, col Length (Column 3), row Team + AI | Model 3 |  | 336.197 |  |  |  |  | 550 | 551.578*** | 551.578 | regression_coefficient | words | 51.989 |  |  | *** |  |  | p. 12 ✓ “Team + AI \| 543.745*** \| 556.997*** \| 551.578***” |  |

*Why E8_1 is the main estimate:* Model 1 specification.

### E9 — In New product development workshop, Team No AI versus Individual No AI on Quality, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_1 | main | Table 4, col Core jobs Model 1, row Team No AI | Model 1 |  | 0.01 |  |  |  |  | 332 | 0.309** | 0.309 | regression_coefficient | SDs | 0.152 |  |  | ** |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |
| E9_2 | supporting | Table 4, col Core jobs Model 2, row Team No AI | Model 2 |  | -0.143 |  |  |  |  | 332 | 0.328** | 0.328 | regression_coefficient | SDs | 0.151 |  |  | ** |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |
| E9_3 | supporting | Table 4, col Core jobs Model 3, row Team No AI | Model 3 |  | 0.311 |  |  |  |  | 332 | 0.377** | 0.377 | regression_coefficient | SDs | 0.165 |  |  | ** |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |

*Why E9_1 is the main estimate:* Model 1 is the primary specification.

### E10 — In New product development workshop, Individual + AI versus Individual No AI on Quality, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_1 | main | Table 4, col Core jobs Model 1, row Individual + AI | Model 1 |  | 0.01 |  |  |  |  | 332 | 0.433*** | 0.433 | regression_coefficient | SDs | 0.152 |  |  | *** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |
| E10_2 | supporting | Table 4, col Core jobs Model 2, row Individual + AI | Model 2 |  | -0.143 |  |  |  |  | 332 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.15 |  |  | *** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |
| E10_3 | supporting | Table 4, col Core jobs Model 3, row Individual + AI | Model 3 |  | 0.311 |  |  |  |  | 332 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.153 |  |  | *** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |

*Why E10_1 is the main estimate:* Model 1 is the primary specification.

### E11 — In New product development workshop, Team + AI versus Individual No AI on Quality, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_1 | main | Table 4, col Core jobs Model 1, row Team + AI | Model 1 |  | 0.01 |  |  |  |  | 332 | 0.397** | 0.397 | regression_coefficient | SDs | 0.157 |  |  | ** |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |
| E11_2 | supporting | Table 4, col Core jobs Model 2, row Team + AI | Model 2 |  | -0.143 |  |  |  |  | 332 | 0.386** | 0.386 | regression_coefficient | SDs | 0.157 |  |  | ** |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |
| E11_3 | supporting | Table 4, col Core jobs Model 3, row Team + AI | Model 3 |  | 0.311 |  |  |  |  | 332 | 0.455** | 0.455 | regression_coefficient | SDs | 0.179 |  |  | ** |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |

*Why E11_1 is the main estimate:* Model 1 is the primary specification.

### E12 — In New product development workshop, Team No AI versus Individual No AI on Quality, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_1 | main | Table 4, col Noncore jobs Model 1, row Team No AI | Model 1 |  | -0.009 |  |  |  |  | 218 | 0.023 | 0.023 | regression_coefficient | SDs | 0.228 |  |  |  |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |
| E12_2 | supporting | Table 4, col Noncore jobs Model 2, row Team No AI | Model 2 |  | -0.194 |  |  |  |  | 218 | 0.026 | 0.026 | regression_coefficient | SDs | 0.24 |  |  |  |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |
| E12_3 | supporting | Table 4, col Noncore jobs Model 3, row Team No AI | Model 3 |  | 0.382 |  |  |  |  | 218 | -0.132 | -0.132 | regression_coefficient | SDs | 0.248 |  |  |  |  |  | p. 13 ✓ “Team No AI \| 0.023 \| 0.026 \| -0.132 \| 0.309** \| 0.328** \| 0.377**” |  |

*Why E12_1 is the main estimate:* Model 1 is the primary specification.

### E13 — In New product development workshop, Individual + AI versus Individual No AI on Quality, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_1 | main | Table 4, col Noncore jobs Model 1, row Individual + AI | Model 1 |  | -0.009 |  |  |  |  | 218 | 0.324** | 0.324 | regression_coefficient | SDs | 0.149 |  |  | ** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |
| E13_2 | supporting | Table 4, col Noncore jobs Model 2, row Individual + AI | Model 2 |  | -0.194 |  |  |  |  | 218 | 0.356** | 0.356 | regression_coefficient | SDs | 0.151 |  |  | ** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |
| E13_3 | supporting | Table 4, col Noncore jobs Model 3, row Individual + AI | Model 3 |  | 0.382 |  |  |  |  | 218 | 0.360** | 0.36 | regression_coefficient | SDs | 0.156 |  |  | ** |  |  | p. 13 ✓ “Individual + AI \| 0.324** \| 0.356** \| 0.360** \| 0.433*** \| 0.457*** \| 0.457***” |  |

*Why E13_1 is the main estimate:* Model 1 is the primary specification.

### E14 — In New product development workshop, Team + AI versus Individual No AI on Quality, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_1 | main | Table 4, col Noncore jobs Model 1, row Team + AI | Model 1 |  | -0.009 |  |  |  |  | 218 | 0.330+ | 0.33 | regression_coefficient | SDs | 0.213 |  |  | + |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |
| E14_2 | supporting | Table 4, col Noncore jobs Model 2, row Team + AI | Model 2 |  | -0.194 |  |  |  |  | 218 | 0.299+ | 0.299 | regression_coefficient | SDs | 0.212 |  |  | + |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |
| E14_3 | supporting | Table 4, col Noncore jobs Model 3, row Team + AI | Model 3 |  | 0.382 |  |  |  |  | 218 | 0.203 | 0.203 | regression_coefficient | SDs | 0.253 |  |  |  |  |  | p. 13 ✓ “Team + AI \| 0.330+ \| 0.299+ \| 0.203 \| 0.397** \| 0.386** \| 0.455**” |  |

*Why E14_1 is the main estimate:* Model 1 is the primary specification.

### E15 — In New product development workshop, Team No AI versus Individual No AI on Positive emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_1 | main | Table 5, col Positive emotions (Column 1), row Team No AI | Model 1 |  | 0.0 |  |  |  |  | 533 | 0.269** | 0.269 | regression_coefficient | SDs | 0.124 |  |  | ** |  |  | p. 14 ✓ “Team No AI \| 0.269** \| 0.254** \| 0.257*” |  |
| E15_2 | supporting | Table 5, col Positive emotions (Column 2), row Team No AI | Model 2 |  | -0.315 |  |  |  |  | 533 | 0.254** | 0.254 | regression_coefficient | SDs | 0.126 |  |  | ** |  |  | p. 14 ✓ “Team No AI \| 0.269** \| 0.254** \| 0.257*” |  |
| E15_3 | supporting | Table 5, col Positive emotions (Column 3), row Team No AI | Model 3 |  | 0.012 |  |  |  |  | 533 | 0.257* | 0.257 | regression_coefficient | SDs | 0.137 |  |  | * |  |  | p. 14 ✓ “Team No AI \| 0.269** \| 0.254** \| 0.257*” |  |

*Why E15_1 is the main estimate:* Model 1 is the primary specification quoted in text.

### E16 — In New product development workshop, Individual + AI versus Individual No AI on Positive emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_1 | main | Table 5, col Positive emotions (Column 1), row Individual + AI | Model 1 |  | 0.0 |  |  |  |  | 533 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.107 |  |  | *** |  |  | p. 14 ✓ “Individual + AI \| 0.457*** \| 0.475*** \| 0.485***” | p. 14 ✓ “Specifically, individuals with AI showed a 0.457 standard deviation increase in positive emotions (p < 0.01) compared with the control group” |
| E16_2 | supporting | Table 5, col Positive emotions (Column 2), row Individual + AI | Model 2 |  | -0.315 |  |  |  |  | 533 | 0.475*** | 0.475 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 14 ✓ “Individual + AI \| 0.457*** \| 0.475*** \| 0.485***” |  |
| E16_3 | supporting | Table 5, col Positive emotions (Column 3), row Individual + AI | Model 3 |  | 0.012 |  |  |  |  | 533 | 0.485*** | 0.485 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 14 ✓ “Individual + AI \| 0.457*** \| 0.475*** \| 0.485***” |  |

*Why E16_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E17 — In New product development workshop, Team + AI versus Individual No AI on Positive emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_1 | main | Table 5, col Positive emotions (Column 1), row Team + AI | Model 1 |  | 0.0 |  |  |  |  | 533 | 0.635*** | 0.635 | regression_coefficient | SDs | 0.131 |  |  | *** |  |  | p. 14 ✓ “Team + AI \| 0.635*** \| 0.635*** \| 0.666***” | p. 14 ✓ “...and teams with AI demonstrated an even larger 0.635 standard deviation increase (p < 0.01).” |
| E17_2 | supporting | Table 5, col Positive emotions (Column 2), row Team + AI | Model 2 |  | -0.315 |  |  |  |  | 533 | 0.635*** | 0.635 | regression_coefficient | SDs | 0.129 |  |  | *** |  |  | p. 14 ✓ “Team + AI \| 0.635*** \| 0.635*** \| 0.666***” |  |
| E17_3 | supporting | Table 5, col Positive emotions (Column 3), row Team + AI | Model 3 |  | 0.012 |  |  |  |  | 533 | 0.666*** | 0.666 | regression_coefficient | SDs | 0.153 |  |  | *** |  |  | p. 14 ✓ “Team + AI \| 0.635*** \| 0.635*** \| 0.666***” |  |

*Why E17_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E18 — In New product development workshop, Team No AI versus Individual No AI on Negative emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_1 | main | Table 6, col Negative emotions (Column 1), row Team No AI | Model 1 |  | 0.0 |  |  |  |  | 530 | -0.136 | -0.136 | regression_coefficient | SDs | 0.124 |  |  |  |  |  | p. 14 ✓ “Team No AI \| -0.136 \| -0.094 \| -0.006” |  |
| E18_2 | supporting | Table 6, col Negative emotions (Column 2), row Team No AI | Model 2 |  | 0.166 |  |  |  |  | 530 | -0.094 | -0.094 | regression_coefficient | SDs | 0.121 |  |  |  |  |  | p. 14 ✓ “Team No AI \| -0.136 \| -0.094 \| -0.006” |  |
| E18_3 | supporting | Table 6, col Negative emotions (Column 3), row Team No AI | Model 3 |  | 0.068 |  |  |  |  | 530 | -0.006 | -0.006 | regression_coefficient | SDs | 0.141 |  |  |  |  |  | p. 14 ✓ “Team No AI \| -0.136 \| -0.094 \| -0.006” |  |

*Why E18_1 is the main estimate:* Model 1 is the primary specification.

### E19 — In New product development workshop, Individual + AI versus Individual No AI on Negative emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_1 | main | Table 6, col Negative emotions (Column 1), row Individual + AI | Model 1 |  | 0.0 |  |  |  |  | 530 | -0.233** | -0.233 | regression_coefficient | SDs | 0.117 |  |  | ** |  |  | p. 14 ✓ “Individual + AI \| -0.233** \| -0.247** \| -0.263**” | p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and 0.235 standard deviations respectively, p < 0.05).” |
| E19_2 | supporting | Table 6, col Negative emotions (Column 2), row Individual + AI | Model 2 |  | 0.166 |  |  |  |  | 530 | -0.247** | -0.247 | regression_coefficient | SDs | 0.116 |  |  | ** |  |  | p. 14 ✓ “Individual + AI \| -0.233** \| -0.247** \| -0.263**” |  |
| E19_3 | supporting | Table 6, col Negative emotions (Column 3), row Individual + AI | Model 3 |  | 0.068 |  |  |  |  | 530 | -0.263** | -0.263 | regression_coefficient | SDs | 0.117 |  |  | ** |  |  | p. 14 ✓ “Individual + AI \| -0.233** \| -0.247** \| -0.263**” |  |

*Why E19_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E20 — In New product development workshop, Team + AI versus Individual No AI on Negative emotions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_1 | main | Table 6, col Negative emotions (Column 1), row Team + AI | Model 1 |  | 0.0 |  |  |  |  | 530 | -0.235** | -0.235 | regression_coefficient | SDs | 0.118 |  |  | ** |  |  | p. 14 ✓ “Team + AI \| -0.235** \| -0.221* \| -0.157” | p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and 0.235 standard deviations respectively, p < 0.05).” |
| E20_2 | supporting | Table 6, col Negative emotions (Column 2), row Team + AI | Model 2 |  | 0.166 |  |  |  |  | 530 | -0.221* | -0.221 | regression_coefficient | SDs | 0.116 |  |  | * |  |  | p. 14 ✓ “Team + AI \| -0.235** \| -0.221* \| -0.157” |  |
| E20_3 | supporting | Table 6, col Negative emotions (Column 3), row Team + AI | Model 3 |  | 0.068 |  |  |  |  | 530 | -0.157 | -0.157 | regression_coefficient | SDs | 0.138 |  |  |  |  |  | p. 14 ✓ “Team + AI \| -0.235** \| -0.221* \| -0.157” |  |

*Why E20_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E21 — In New product development workshop, Team No AI versus Individual No AI on Average quality of ideas generated, for full sample.

*No estimate mapped.*

### E22 — In New product development workshop, Individual + AI versus Individual No AI on Average quality of ideas generated, for full sample.

*No estimate mapped.*

### E23 — In New product development workshop, Team + AI versus Individual No AI on Average quality of ideas generated, for full sample.

*No estimate mapped.*

### E24 — In New product development workshop, Team No AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample.

*No estimate mapped.*

### E25 — In New product development workshop, Individual + AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample.

*No estimate mapped.*

### E26 — In New product development workshop, Team + AI versus Individual No AI on Probability of selecting highest-quality idea, for full sample.

*No estimate mapped.*

### E27 — In New product development workshop, Team No AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample.

*No estimate mapped.*

### E28 — In New product development workshop, Individual + AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample.

*No estimate mapped.*

### E29 — In New product development workshop, Team + AI versus Individual No AI on Gap between highest- and lowest-quality ideas, for full sample.

*No estimate mapped.*

### E30 — In New product development workshop, Team No AI versus Individual No AI on Quality of selected ideas, for full sample.

*No estimate mapped.*

### E31 — In New product development workshop, Individual + AI versus Individual No AI on Quality of selected ideas, for full sample.

*No estimate mapped.*

### E32 — In New product development workshop, Team + AI versus Individual No AI on Quality of selected ideas, for full sample.

*No estimate mapped.*

### E33 — In New product development workshop, Team No AI versus Individual No AI on Top 10% Solutions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_1 | main | Table 9, col Top quality (Column 1), row Team No AI | Model 1 |  | 0.058 |  |  |  |  | 550 | 0.037 | 0.037 | regression_coefficient | probability | 0.033 |  |  |  |  |  | p. 17 ✓ “Team No AI \| 0.037 \| 0.045+ \| 0.054+” |  |
| E33_2 | supporting | Table 9, col Top quality (Column 2), row Team No AI | Model 2 |  | -0.04 |  |  |  |  | 550 | 0.045+ | 0.045 | regression_coefficient | probability | 0.034 |  |  | + |  |  | p. 17 ✓ “Team No AI \| 0.037 \| 0.045+ \| 0.054+” |  |
| E33_3 | supporting | Table 9, col Top quality (Column 3), row Team No AI | Model 3 |  | 0.025 |  |  |  |  | 550 | 0.054+ | 0.054 | regression_coefficient | probability | 0.041 |  |  | + |  |  | p. 17 ✓ “Team No AI \| 0.037 \| 0.045+ \| 0.054+” |  |

*Why E33_1 is the main estimate:* Model 1 is the primary specification.

### E34 — In New product development workshop, Individual + AI versus Individual No AI on Top 10% Solutions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E34_1 | main | Table 9, col Top quality (Column 1), row Individual + AI | Model 1 |  | 0.058 |  |  |  |  | 550 | 0.019 | 0.019 | regression_coefficient | probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI \| 0.019 \| 0.029 \| 0.030” |  |
| E34_2 | supporting | Table 9, col Top quality (Column 2), row Individual + AI | Model 2 |  | -0.04 |  |  |  |  | 550 | 0.029 | 0.029 | regression_coefficient | probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI \| 0.019 \| 0.029 \| 0.030” |  |
| E34_3 | supporting | Table 9, col Top quality (Column 3), row Individual + AI | Model 3 |  | 0.025 |  |  |  |  | 550 | 0.030 | 0.03 | regression_coefficient | probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI \| 0.019 \| 0.029 \| 0.030” |  |

*Why E34_1 is the main estimate:* Model 1 is the primary specification.

### E35 — In New product development workshop, Team + AI versus Individual No AI on Top 10% Solutions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E35_1 | main | Table 9, col Top quality (Column 1), row Team + AI | Model 1 |  | 0.058 |  |  |  |  | 550 | 0.092** | 0.092 | regression_coefficient | probability | 0.037 |  |  | ** |  |  | p. 17 ✓ “Team + AI \| 0.092** \| 0.098** \| 0.112**” | p. 17 ✓ “Specifically, as quantified in Table 9 , teams with AI were 9.2 percentage points more likely to produce solutions in the top decile compared with the control mean of 5.8%, which corresponds to roughly three times more chances of being in the top decile of solutions.” |
| E35_2 | supporting | Table 9, col Top quality (Column 2), row Team + AI | Model 2 |  | -0.04 |  |  |  |  | 550 | 0.098** | 0.098 | regression_coefficient | probability | 0.038 |  |  | ** |  |  | p. 17 ✓ “Team + AI \| 0.092** \| 0.098** \| 0.112**” |  |
| E35_3 | supporting | Table 9, col Top quality (Column 3), row Team + AI | Model 3 |  | 0.025 |  |  |  |  | 550 | 0.112** | 0.112 | regression_coefficient | probability | 0.045 |  |  | ** |  |  | p. 17 ✓ “Team + AI \| 0.092** \| 0.098** \| 0.112**” |  |

*Why E35_1 is the main estimate:* Model 1 is quoted in the text as the primary specification.

### E36 — In New product development workshop, Team + AI versus Team No AI on Top 10% Solutions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E36_1 | main | Table 9, col Top quality (Column 1), row Team + AI - Team No AI | Model 1 |  |  |  |  |  |  | 550 | p = 0.190 |  |  |  |  |  | 0.19 | p = 0.190 |  |  | p. 17 ✓ “Team + AI - Team No AI \| p = 0.190 \| p = 0.207 \| p = 0.175” |  |
| E36_2 | supporting | Table 9, col Top quality (Column 2), row Team + AI - Team No AI | Model 2 |  |  |  |  |  |  | 550 | p = 0.207 |  |  |  |  |  | 0.207 | p = 0.207 |  |  | p. 17 ✓ “Team + AI - Team No AI \| p = 0.190 \| p = 0.207 \| p = 0.175” |  |
| E36_3 | supporting | Table 9, col Top quality (Column 3), row Team + AI - Team No AI | Model 3 |  |  |  |  |  |  | 550 | p = 0.175 |  |  |  |  |  | 0.175 | p = 0.175 |  |  | p. 17 ✓ “Team + AI - Team No AI \| p = 0.190 \| p = 0.207 \| p = 0.175” |  |

*Why E36_1 is the main estimate:* Model 1 is the primary specification.

### E37 — In New product development workshop, Team + AI versus Individual + AI on Top 10% Solutions, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E37_1 | main | Table 9, col Top quality (Column 1), row Team + AI - Individual + AI | Model 1 |  |  |  |  |  |  | 550 | p = 0.061 |  |  |  |  |  | 0.061 | p = 0.061 |  |  | p. 17 ✓ “Team + AI - Individual + AI \| p = 0.061 \| p = 0.077 \| p = 0.069” |  |
| E37_2 | supporting | Table 9, col Top quality (Column 2), row Team + AI - Individual + AI | Model 2 |  |  |  |  |  |  | 550 | p = 0.077 |  |  |  |  |  | 0.077 | p = 0.077 |  |  | p. 17 ✓ “Team + AI - Individual + AI \| p = 0.061 \| p = 0.077 \| p = 0.069” |  |
| E37_3 | supporting | Table 9, col Top quality (Column 3), row Team + AI - Individual + AI | Model 3 |  |  |  |  |  |  | 550 | p = 0.069 |  |  |  |  |  | 0.069 | p = 0.069 |  |  | p. 17 ✓ “Team + AI - Individual + AI \| p = 0.061 \| p = 0.077 \| p = 0.069” |  |

*Why E37_1 is the main estimate:* Model 1 is the primary specification.

### E38 — In New product development workshop, Team No AI versus Individual No AI on Expected Quality, for full sample.

*No estimate mapped.*

### E39 — In New product development workshop, Individual + AI versus Individual No AI on Expected Quality, for full sample.

*No estimate mapped.*

### E40 — In New product development workshop, Team + AI versus Individual No AI on Expected Quality, for full sample.

*No estimate mapped.*

### E41 — In New product development workshop, Individual + AI versus Individual No AI on Degree of Solution Technicality, for Commercial participants.

*No estimate mapped.*

### E42 — In New product development workshop, Individual + AI versus Individual No AI on Degree of Solution Technicality, for Technical participants.

*No estimate mapped.*

### E43 — In New product development workshop, Team + AI versus Team No AI on Degree of Solution Technicality, for full sample.

*No estimate mapped.*

### E44 — In New product development workshop, Team No AI versus Individual No AI on Novelty, for full sample.

*No estimate mapped.*

### E45 — In New product development workshop, Individual + AI versus Individual No AI on Novelty, for full sample.

*No estimate mapped.*

### E46 — In New product development workshop, Team + AI versus Individual No AI on Novelty, for full sample.

*No estimate mapped.*

### E47 — In New product development workshop, Team No AI versus Individual No AI on Feasibility, for full sample.

*No estimate mapped.*

### E48 — In New product development workshop, Individual + AI versus Individual No AI on Feasibility, for full sample.

*No estimate mapped.*

### E49 — In New product development workshop, Team + AI versus Individual No AI on Feasibility, for full sample.

*No estimate mapped.*

### E50 — In New product development workshop, Team No AI versus Individual No AI on Impact, for full sample.

*No estimate mapped.*

### E51 — In New product development workshop, Individual + AI versus Individual No AI on Impact, for full sample.

*No estimate mapped.*

### E52 — In New product development workshop, Team + AI versus Individual No AI on Impact, for full sample.

*No estimate mapped.*

### E53 — In New product development workshop, Team No AI versus Individual No AI on Business Potential, for full sample.

*No estimate mapped.*

### E54 — In New product development workshop, Individual + AI versus Individual No AI on Business Potential, for full sample.

*No estimate mapped.*

### E55 — In New product development workshop, Team + AI versus Individual No AI on Business Potential, for full sample.

*No estimate mapped.*

### Estimands without a number

- E5: Figure 3 is a density chart that prints no numbers for this comparison.
- E21: Figure 8 is a bar chart with standard errors but no printed numbers.
- E22: Figure 8 is a bar chart with standard errors but no printed numbers.
- E23: Figure 8 is a bar chart with standard errors but no printed numbers.
- E24: Figure 8 prints no numbers for this contrast.
- E25: Figure 8 prints no numbers for this contrast.
- E26: Figure 8 prints no numbers for this contrast.
- E27: Figure 8 prints no numbers for this contrast.
- E28: Figure 8 prints no numbers for this contrast.
- E29: Figure 8 prints no numbers for this contrast.
- E30: Figure 8 prints no numbers for this contrast.
- E31: Figure 8 prints no numbers for this contrast.
- E32: Figure 8 prints no numbers for this contrast.
- E38: Figure 10 prints no numbers for this contrast.
- E39: Figure 10 prints no numbers for this contrast.
- E40: Figure 10 prints no numbers for this contrast.
- E41: Figure 5 prints no numbers for this contrast.
- E42: Figure 5 prints no numbers for this contrast.
- E43: Figure 11 prints no numbers for this contrast.
- E44: The text states that Novelty mirrors overall Quality but prints no numerical estimates.
- E45: The text states that Novelty mirrors overall Quality but prints no numerical estimates.
- E46: The text states that Novelty mirrors overall Quality but prints no numerical estimates.
- E47: The text states that no significant differences emerge for Feasibility but prints no numbers.
- E48: The text states that no significant differences emerge for Feasibility but prints no numbers.
- E49: The text states that no significant differences emerge for Feasibility but prints no numbers.
- E50: The text states that Impact mirrors overall Quality but prints no numerical estimates.
- E51: The text states that Impact mirrors overall Quality but prints no numerical estimates.
- E52: The text states that Impact mirrors overall Quality but prints no numerical estimates.
- E53: The text states that Business Potential mirrors overall Quality but prints no numerical estimates.
- E54: The text states that Business Potential mirrors overall Quality but prints no numerical estimates.
- E55: The text states that Business Potential mirrors overall Quality but prints no numerical estimates.

### Effect estimates in the exhibits that belong to no estimand

- Table 7, Row: Diff. in expected use of GenAI: Association between expected use of GenAI and positive emotions for control and treatment groups
- Table 8, Row: Diff. in expected use of GenAI: Association between expected use of GenAI and negative emotions for control and treatment groups
- text, Page 17 text: AI-enabled participants were 9.2 percentage points less likely to expect...: Effect of AI (both individual and team combined) vs control on Expected Quality
- text, Page 15 text: correctly selecting their highest-quality concept approximately 50% of the time compared with roughly 37%...: Probability of selecting highest-quality idea for teams without AI vs AI-enabled conditions combined

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 8 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "other" [proposed: individual or team] (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 7 |
| sample_size | 791 (p. 8 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| incentivized | "yes" (p. 3 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "New product development workshop" |
| task_label | "ideation" (p. 9 ✓) |
| soc_major_group | "13" (p. 9 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Participants performed early-stage product development for their respective business units either as individuals or in dyads." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Individual No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "participants from P&G's commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Americas", "Europe"] (p. 8 ✓) |
| n_arm | 154 (p. 8 ✓) |
| arm_description | "Working individually without generative AI assistance" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Team No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "participants from P&G's commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Americas", "Europe"] (p. 8 ✓) |
| n_arm | 115 (p. 8 ✓) |
| arm_description | "Working in a two-person team (one commercial and one R&D professional) without generative AI assistance" (p. 8 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Individual + AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "participants from P&G's commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Americas", "Europe"] (p. 8 ✓) |
| n_arm | 155 (p. 8 ✓) |
| arm_description | "Working individually with access to a generative AI tool (GPT-4) after a one-hour training session" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 accessed through Microsoft Azure" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Team + AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "participants from P&G's commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Americas", "Europe"] (p. 8 ✓) |
| n_arm | 126 (p. 8 ✓) |
| arm_description | "Working in a two-person team (one commercial and one R&D professional) with access to a generative AI tool (GPT-4) after a one-hour training session" (p. 8 ✓) |
| arm_notes | null |
| ai_model | "GPT-4 accessed through Microsoft Azure" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 82 result row(s) (10 reference-arm rows, 34 marked main). Quotes found: 216/217.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Quality | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 2, col Quality (Column 1), row Team No AI |
| T1 | C2 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.245** | 0.12 | ** | Table 2, col Quality (Column 1), row Team No AI |
| T1 | C2 | C | Quality | full sample |  | supporting |  |  |  |  | 0.262** | 0.122 | ** | Table 2, col Quality (Column 2), row Team No AI |
| T1 | C2 | C | Quality | full sample |  | supporting |  |  |  |  | 0.307** | 0.131 | ** | Table 2, col Quality (Column 3), row Team No AI |
| T1 | T1 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.373*** | 0.106 | *** | Table 2, col Quality (Column 1), row Individual + AI |
| T1 | T1 | C | Quality | full sample |  | supporting |  |  |  |  | 0.386*** | 0.108 | *** | Table 2, col Quality (Column 2), row Individual + AI |
| T1 | T1 | C | Quality | full sample |  | supporting |  |  |  |  | 0.370*** | 0.107 | *** | Table 2, col Quality (Column 3), row Individual + AI |
| T1 | T2 | C | Quality | full sample |  | main | ✓ |  |  |  | 0.392*** | 0.122 | *** | Table 2, col Quality (Column 1), row Team + AI |
| T1 | T2 | C | Quality | full sample |  | supporting |  |  |  |  | 0.404*** | 0.123 | *** | Table 2, col Quality (Column 2), row Team + AI |
| T1 | T2 | C | Quality | full sample |  | supporting |  |  |  |  | 0.463*** | 0.139 | *** | Table 2, col Quality (Column 3), row Team + AI |
| T1 | C2 |  | Quality | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T2 | C2 | Quality | full sample |  | main | ✓ |  |  |  | 0.15 |  |  | text |
| T1 | T2 | C2 | Quality | full sample |  | supporting |  |  |  |  | p = 0.242 |  | 0.242 | Table 2, col Quality (Column 1), row Team + AI - Team No AI |
| T1 | T2 | C2 | Quality | full sample |  | supporting |  |  |  |  | p = 0.254 |  | 0.254 | Table 2, col Quality (Column 2), row Team + AI - Team No AI |
| T1 | C |  | Solution Length | full sample |  | reference | ✓ |  | 381.422 |  |  |  |  | Table 3, col Length (Column 1), row Team No AI |
| T1 | C2 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 30.456 | 27.419 |  | Table 3, col Length (Column 1), row Team No AI |
| T1 | C2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 56.746* | 30.865 | * | Table 3, col Length (Column 2), row Team No AI |
| T1 | C2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 57.184+ | 38.673 | + | Table 3, col Length (Column 3), row Team No AI |
| T1 | T1 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 504.507*** | 42.963 | *** | Table 3, col Length (Column 1), row Individual + AI |
| T1 | T1 | C | Solution Length | full sample |  | supporting |  |  |  |  | 511.568*** | 45.206 | *** | Table 3, col Length (Column 2), row Individual + AI |
| T1 | T1 | C | Solution Length | full sample |  | supporting |  |  |  |  | 503.833*** | 45.081 | *** | Table 3, col Length (Column 3), row Individual + AI |
| T1 | T2 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 543.745*** | 42.328 | *** | Table 3, col Length (Column 1), row Team + AI |
| T1 | T2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 556.997*** | 43.737 | *** | Table 3, col Length (Column 2), row Team + AI |
| T1 | T2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 551.578*** | 51.989 | *** | Table 3, col Length (Column 3), row Team + AI |
| T1 | C |  | Quality | Core jobs |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 4, col Core jobs Model 1, row Team No AI |
| T1 | C2 | C | Quality | Core jobs |  | main | ✓ |  |  |  | 0.309** | 0.152 | ** | Table 4, col Core jobs Model 1, row Team No AI |
| T1 | C2 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.328** | 0.151 | ** | Table 4, col Core jobs Model 2, row Team No AI |
| T1 | C2 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.377** | 0.165 | ** | Table 4, col Core jobs Model 3, row Team No AI |
| T1 | T1 | C | Quality | Core jobs |  | main | ✓ |  |  |  | 0.433*** | 0.152 | *** | Table 4, col Core jobs Model 1, row Individual + AI |
| T1 | T1 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.457*** | 0.15 | *** | Table 4, col Core jobs Model 2, row Individual + AI |
| T1 | T1 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.457*** | 0.153 | *** | Table 4, col Core jobs Model 3, row Individual + AI |
| T1 | T2 | C | Quality | Core jobs |  | main | ✓ |  |  |  | 0.397** | 0.157 | ** | Table 4, col Core jobs Model 1, row Team + AI |
| T1 | T2 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.386** | 0.157 | ** | Table 4, col Core jobs Model 2, row Team + AI |
| T1 | T2 | C | Quality | Core jobs |  | supporting |  |  |  |  | 0.455** | 0.179 | ** | Table 4, col Core jobs Model 3, row Team + AI |
| T1 | C |  | Quality | Noncore jobs |  | reference | ✓ |  | -0.009 |  |  |  |  | Table 4, col Noncore jobs Model 1, row Team No AI |
| T1 | C2 | C | Quality | Noncore jobs |  | main | ✓ |  |  |  | 0.023 | 0.228 |  | Table 4, col Noncore jobs Model 1, row Team No AI |
| T1 | C2 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | 0.026 | 0.24 |  | Table 4, col Noncore jobs Model 2, row Team No AI |
| T1 | C2 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | -0.132 | 0.248 |  | Table 4, col Noncore jobs Model 3, row Team No AI |
| T1 | T1 | C | Quality | Noncore jobs |  | main | ✓ |  |  |  | 0.324** | 0.149 | ** | Table 4, col Noncore jobs Model 1, row Individual + AI |
| T1 | T1 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | 0.356** | 0.151 | ** | Table 4, col Noncore jobs Model 2, row Individual + AI |
| T1 | T1 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | 0.360** | 0.156 | ** | Table 4, col Noncore jobs Model 3, row Individual + AI |
| T1 | T2 | C | Quality | Noncore jobs |  | main | ✓ |  |  |  | 0.330+ | 0.213 | + | Table 4, col Noncore jobs Model 1, row Team + AI |
| T1 | T2 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | 0.299+ | 0.212 | + | Table 4, col Noncore jobs Model 2, row Team + AI |
| T1 | T2 | C | Quality | Noncore jobs |  | supporting |  |  |  |  | 0.203 | 0.253 |  | Table 4, col Noncore jobs Model 3, row Team + AI |
| T1 | C |  | Positive emotions | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 5, col Positive emotions (Column 1), row Team No AI |
| T1 | C2 | C | Positive emotions | full sample |  | main | ✓ |  |  |  | 0.269** | 0.124 | ** | Table 5, col Positive emotions (Column 1), row Team No AI |
| T1 | C2 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.254** | 0.126 | ** | Table 5, col Positive emotions (Column 2), row Team No AI |
| T1 | C2 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.257* | 0.137 | * | Table 5, col Positive emotions (Column 3), row Team No AI |
| T1 | T1 | C | Positive emotions | full sample |  | main | ✓ |  |  |  | 0.457*** | 0.107 | *** | Table 5, col Positive emotions (Column 1), row Individual + AI |
| T1 | T1 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.475*** | 0.106 | *** | Table 5, col Positive emotions (Column 2), row Individual + AI |
| T1 | T1 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.485*** | 0.106 | *** | Table 5, col Positive emotions (Column 3), row Individual + AI |
| T1 | T2 | C | Positive emotions | full sample |  | main | ✓ |  |  |  | 0.635*** | 0.131 | *** | Table 5, col Positive emotions (Column 1), row Team + AI |
| T1 | T2 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.635*** | 0.129 | *** | Table 5, col Positive emotions (Column 2), row Team + AI |
| T1 | T2 | C | Positive emotions | full sample |  | supporting |  |  |  |  | 0.666*** | 0.153 | *** | Table 5, col Positive emotions (Column 3), row Team + AI |
| T1 | C |  | Negative emotions | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 6, col Negative emotions (Column 1), row Team No AI |
| T1 | C2 | C | Negative emotions | full sample |  | main | ✓ |  |  |  | -0.136 | 0.124 |  | Table 6, col Negative emotions (Column 1), row Team No AI |
| T1 | C2 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.094 | 0.121 |  | Table 6, col Negative emotions (Column 2), row Team No AI |
| T1 | C2 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.006 | 0.141 |  | Table 6, col Negative emotions (Column 3), row Team No AI |
| T1 | T1 | C | Negative emotions | full sample |  | main | ✓ |  |  |  | -0.233** | 0.117 | ** | Table 6, col Negative emotions (Column 1), row Individual + AI |
| T1 | T1 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.247** | 0.116 | ** | Table 6, col Negative emotions (Column 2), row Individual + AI |
| T1 | T1 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.263** | 0.117 | ** | Table 6, col Negative emotions (Column 3), row Individual + AI |
| T1 | T2 | C | Negative emotions | full sample |  | main | ✓ |  |  |  | -0.235** | 0.118 | ** | Table 6, col Negative emotions (Column 1), row Team + AI |
| T1 | T2 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.221* | 0.116 | * | Table 6, col Negative emotions (Column 2), row Team + AI |
| T1 | T2 | C | Negative emotions | full sample |  | supporting |  |  |  |  | -0.157 | 0.138 |  | Table 6, col Negative emotions (Column 3), row Team + AI |
| T1 | C |  | Top 10% Solutions | full sample |  | reference | ✓ |  | 0.058 |  |  |  |  | Table 9, col Top quality (Column 1), row Team No AI |
| T1 | C2 | C | Top 10% Solutions | full sample |  | main | ✓ |  |  |  | 0.037 | 0.033 |  | Table 9, col Top quality (Column 1), row Team No AI |
| T1 | C2 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.045+ | 0.034 | + | Table 9, col Top quality (Column 2), row Team No AI |
| T1 | C2 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.054+ | 0.041 | + | Table 9, col Top quality (Column 3), row Team No AI |
| T1 | T1 | C | Top 10% Solutions | full sample |  | main | ✓ |  |  |  | 0.019 | 0.029 |  | Table 9, col Top quality (Column 1), row Individual + AI |
| T1 | T1 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.029 | 0.029 |  | Table 9, col Top quality (Column 2), row Individual + AI |
| T1 | T1 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.030 | 0.029 |  | Table 9, col Top quality (Column 3), row Individual + AI |
| T1 | T2 | C | Top 10% Solutions | full sample |  | main | ✓ |  |  |  | 0.092** | 0.037 | ** | Table 9, col Top quality (Column 1), row Team + AI |
| T1 | T2 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.098** | 0.038 | ** | Table 9, col Top quality (Column 2), row Team + AI |
| T1 | T2 | C | Top 10% Solutions | full sample |  | supporting |  |  |  |  | 0.112** | 0.045 | ** | Table 9, col Top quality (Column 3), row Team + AI |
| T1 | C2 |  | Top 10% Solutions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Top quality (Column 1), row Team + AI - Team No AI |
| T1 | T2 | C2 | Top 10% Solutions | full sample |  | main | ✓ |  |  |  | p = 0.190 |  | 0.19 | Table 9, col Top quality (Column 1), row Team + AI - Team No AI |
| T1 | T2 | C2 | Top 10% Solutions | full sample |  | supporting |  |  |  |  | p = 0.207 |  | 0.207 | Table 9, col Top quality (Column 2), row Team + AI - Team No AI |
| T1 | T2 | C2 | Top 10% Solutions | full sample |  | supporting |  |  |  |  | p = 0.175 |  | 0.175 | Table 9, col Top quality (Column 3), row Team + AI - Team No AI |
| T1 | T1 |  | Top 10% Solutions | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Top quality (Column 1), row Team + AI - Individual + AI |
| T1 | T2 | T1 | Top 10% Solutions | full sample |  | main | ✓ |  |  |  | p = 0.061 |  | 0.061 | Table 9, col Top quality (Column 1), row Team + AI - Individual + AI |
| T1 | T2 | T1 | Top 10% Solutions | full sample |  | supporting |  |  |  |  | p = 0.077 |  | 0.077 | Table 9, col Top quality (Column 2), row Team + AI - Individual + AI |
| T1 | T2 | T1 | Top 10% Solutions | full sample |  | supporting |  |  |  |  | p = 0.069 |  | 0.069 | Table 9, col Top quality (Column 3), row Team + AI - Individual + AI |

### Checks: 62 failing, 278 warnings

- **fail** `tasks[0].goal_path_specification` quote_not_found: quote not found in the PDF text (p. 8): "develop viable ideas for new products, packaging, communication approaches, or retail execution. The process required ge"
- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 126 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 381.422 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.01 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = -0.009 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.058 does not appear in its quote
- **fail** `estimates[E1_2]` source_cell_mismatch: effect 0.262 is not printed in the cited cell “0.245**” (Table 2, row “Team No AI”, column “Quality (Column 2)”)
- **fail** `estimates[E1_3]` source_cell_mismatch: effect 0.307 is not printed in the cited cell “0.245**” (Table 2, row “Team No AI”, column “Quality (Column 3)”)
- **fail** `estimates[E2_2]` source_cell_mismatch: effect 0.386 is not printed in the cited cell “0.373***” (Table 2, row “Individual + AI”, column “Quality (Column 2)”)
- **fail** `estimates[E2_3]` source_cell_mismatch: effect 0.37 is not printed in the cited cell “0.373***” (Table 2, row “Individual + AI”, column “Quality (Column 3)”)
- **fail** `estimates[E3_2]` source_cell_mismatch: effect 0.404 is not printed in the cited cell “0.392***” (Table 2, row “Team + AI”, column “Quality (Column 2)”)
- **fail** `estimates[E3_3]` source_cell_mismatch: effect 0.463 is not printed in the cited cell “0.392***” (Table 2, row “Team + AI”, column “Quality (Column 3)”)
- **fail** `estimates[E6_2]` source_cell_mismatch: effect 56.746 is not printed in the cited cell “30.456” (Table 3, row “Team No AI”, column “Length (Column 2)”)
- **fail** `estimates[E6_3]` source_cell_mismatch: effect 57.184 is not printed in the cited cell “30.456” (Table 3, row “Team No AI”, column “Length (Column 3)”)
- **fail** `estimates[E7_2]` source_cell_mismatch: effect 511.568 is not printed in the cited cell “504.507***” (Table 3, row “Individual + AI”, column “Length (Column 2)”)
- **fail** `estimates[E7_3]` source_cell_mismatch: effect 503.833 is not printed in the cited cell “504.507***” (Table 3, row “Individual + AI”, column “Length (Column 3)”)
- **fail** `estimates[E8_2]` source_cell_mismatch: effect 556.997 is not printed in the cited cell “543.745***” (Table 3, row “Team + AI”, column “Length (Column 2)”)
- **fail** `estimates[E8_3]` source_cell_mismatch: effect 551.578 is not printed in the cited cell “543.745***” (Table 3, row “Team + AI”, column “Length (Column 3)”)
- **fail** `estimates[E15_2]` source_cell_mismatch: effect 0.254 is not printed in the cited cell “0.269**” (Table 5, row “Team No AI”, column “Positive emotions (Column 2)”)
- **fail** `estimates[E15_3]` source_cell_mismatch: effect 0.257 is not printed in the cited cell “0.269**” (Table 5, row “Team No AI”, column “Positive emotions (Column 3)”)
- **fail** `estimates[E16_2]` source_cell_mismatch: effect 0.475 is not printed in the cited cell “0.457***” (Table 5, row “Individual + AI”, column “Positive emotions (Column 2)”)
- **fail** `estimates[E16_3]` source_cell_mismatch: effect 0.485 is not printed in the cited cell “0.457***” (Table 5, row “Individual + AI”, column “Positive emotions (Column 3)”)
- **fail** `estimates[E17_3]` source_cell_mismatch: effect 0.666 is not printed in the cited cell “0.635***” (Table 5, row “Team + AI”, column “Positive emotions (Column 3)”)
- **fail** `estimates[E18_2]` source_cell_mismatch: effect -0.094 is not printed in the cited cell “-0.136” (Table 6, row “Team No AI”, column “Negative emotions (Column 2)”)
- **fail** `estimates[E18_3]` source_cell_mismatch: effect -0.006 is not printed in the cited cell “-0.136” (Table 6, row “Team No AI”, column “Negative emotions (Column 3)”)
- **fail** `estimates[E19_2]` source_cell_mismatch: effect -0.247 is not printed in the cited cell “-0.233**” (Table 6, row “Individual + AI”, column “Negative emotions (Column 2)”)
- **fail** `estimates[E19_3]` source_cell_mismatch: effect -0.263 is not printed in the cited cell “-0.233**” (Table 6, row “Individual + AI”, column “Negative emotions (Column 3)”)
- **fail** `estimates[E20_2]` source_cell_mismatch: effect -0.221 is not printed in the cited cell “-0.235**” (Table 6, row “Team + AI”, column “Negative emotions (Column 2)”)
- **fail** `estimates[E20_3]` source_cell_mismatch: effect -0.157 is not printed in the cited cell “-0.235**” (Table 6, row “Team + AI”, column “Negative emotions (Column 3)”)
- **fail** `estimates[E33_2]` source_cell_mismatch: effect 0.045 is not printed in the cited cell “0.037” (Table 9, row “Team No AI”, column “Top quality (Column 2)”)
- **fail** `estimates[E33_3]` source_cell_mismatch: effect 0.054 is not printed in the cited cell “0.037” (Table 9, row “Team No AI”, column “Top quality (Column 3)”)
- **fail** `estimates[E34_2]` source_cell_mismatch: effect 0.029 is not printed in the cited cell “0.019” (Table 9, row “Individual + AI”, column “Top quality (Column 2)”)
- **fail** `estimates[E34_3]` source_cell_mismatch: effect 0.03 is not printed in the cited cell “0.019” (Table 9, row “Individual + AI”, column “Top quality (Column 3)”)
- **fail** `estimates[E35_2]` source_cell_mismatch: effect 0.098 is not printed in the cited cell “0.092**” (Table 9, row “Team + AI”, column “Top quality (Column 2)”)
- **fail** `estimates[E35_3]` source_cell_mismatch: effect 0.112 is not printed in the cited cell “0.092**” (Table 9, row “Team + AI”, column “Top quality (Column 3)”)
- **fail** `estimates[E1_2]` se_differs_from_table: se 0.122 but the table prints “(0.120)”
- **fail** `estimates[E1_3]` se_differs_from_table: se 0.131 but the table prints “(0.120)”
- **fail** `estimates[E2_2]` se_differs_from_table: se 0.108 but the table prints “(0.106)”
- **fail** `estimates[E2_3]` se_differs_from_table: se 0.107 but the table prints “(0.106)”
- **fail** `estimates[E3_2]` se_differs_from_table: se 0.123 but the table prints “(0.122)”
- **fail** `estimates[E3_3]` se_differs_from_table: se 0.139 but the table prints “(0.122)”
- **fail** `estimates[E6_2]` se_differs_from_table: se 30.865 but the table prints “(27.419)”
- **fail** `estimates[E6_3]` se_differs_from_table: se 38.673 but the table prints “(27.419)”
- **fail** `estimates[E7_2]` se_differs_from_table: se 45.206 but the table prints “(42.963)”
- **fail** `estimates[E7_3]` se_differs_from_table: se 45.081 but the table prints “(42.963)”
- **fail** `estimates[E8_2]` se_differs_from_table: se 43.737 but the table prints “(42.328)”
- **fail** `estimates[E8_3]` se_differs_from_table: se 51.989 but the table prints “(42.328)”
- **fail** `estimates[E15_2]` se_differs_from_table: se 0.126 but the table prints “(0.124)”
- **fail** `estimates[E15_3]` se_differs_from_table: se 0.137 but the table prints “(0.124)”
- **fail** `estimates[E16_2]` se_differs_from_table: se 0.106 but the table prints “(0.107)”
- **fail** `estimates[E16_3]` se_differs_from_table: se 0.106 but the table prints “(0.107)”
- **fail** `estimates[E17_2]` se_differs_from_table: se 0.129 but the table prints “(0.131)”
- **fail** `estimates[E17_3]` se_differs_from_table: se 0.153 but the table prints “(0.131)”
- **fail** `estimates[E18_2]` se_differs_from_table: se 0.121 but the table prints “(0.124)”
- **fail** `estimates[E18_3]` se_differs_from_table: se 0.141 but the table prints “(0.124)”
- **fail** `estimates[E19_2]` se_differs_from_table: se 0.116 but the table prints “(0.117)”
- **fail** `estimates[E20_2]` se_differs_from_table: se 0.116 but the table prints “(0.118)”
- **fail** `estimates[E20_3]` se_differs_from_table: se 0.138 but the table prints “(0.118)”
- **fail** `estimates[E33_2]` se_differs_from_table: se 0.034 but the table prints “(0.033)”
- **fail** `estimates[E33_3]` se_differs_from_table: se 0.041 but the table prints “(0.033)”
- **fail** `estimates[E35_2]` se_differs_from_table: se 0.038 but the table prints “(0.037)”
- **fail** `estimates[E35_3]` se_differs_from_table: se 0.045 but the table prints “(0.037)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:se` number_on_page_not_in_quote: se = 0.106 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.108 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.107 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 27.419 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 30.865 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 38.673 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 42.963 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 45.206 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 45.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 42.328 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 43.737 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 51.989 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.151 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.165 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.15 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.157 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.157 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.179 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.228 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 55 in both runs, 0 only here, 0 only in r2
- estimates: 72 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 30/32
- design cells over 0 runs and the primary: 48 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'productivity' by 2 of 3 readings; also substitute_complement (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('productivity',) (1)
