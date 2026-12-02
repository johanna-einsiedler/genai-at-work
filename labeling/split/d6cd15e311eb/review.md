# Split extraction, a trial — The Cybernetic Teammate: A Field Experiment on Generative AI and Teamwork (d6cd15e311eb)

Four passes run 2026-11-30 20:08 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 198,767 input and 90,593 output tokens, about $1.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | New Product Development Task | Participants generated five initial ideas, selected one, and developed it into a detailed new product solution to address a real business need for their business unit. | 791 P&G commercial and R&D professionals | p. 8 ✓ “Participants (whether alone or in teams) were assigned tasks within their own business units to develop viable ideas for new products, packaging, communication approaches, or retail execution, among others.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Individual No AI | An individual working alone without GenAI assistance. | P&G professionals working individually | 154 | p. 8 ✓ “Individuals 154” | p. 8 ✓ “the control, an individual without AI (Individual No AI)” |
| T1 | T1 |  |  | Team No AI | A team of two humans (one R&D, one commercial) working without GenAI assistance. | P&G professionals working in teams of two | 230 | p. 8 ✓ “Team participants 230 (115 teams)” | p. 8 ✓ “Treatment 1 (T1), a team (R&D + commercial) without AI (Team No AI)” |
| T2 | T1 |  |  | Individual + AI | An individual working alone with access to a GenAI tool (GPT-4) after a one-hour training session. | P&G professionals working individually | 155 | p. 8 ✓ “Individuals 155” | p. 8 ✓ “Treatment 2 (T2), an individual with AI (Individual + AI)” |
| T3 | T1 |  |  | Team + AI | A team of two humans (one R&D, one commercial) working with access to a GenAI tool (GPT-4) after a one-hour training session. | P&G professionals working in teams of two | 252 | p. 8 ✓ “Team participants 230 (115 teams” | p. 8 ✓ “Treatment 3 (T3), a team (R&D + commercial) with AI (Team + AI)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_qual | Solution Quality (Standardized) | Standard deviations | up | performance | rating | productivity_quality | output | Evaluated by human experts on a 1-10 scale and standardized based on the control group. | p. 10 ✓ “Our primary outcome measure is Quality, which captures the overall quality of submitted solutions on a scale from 1 to 10.” |
| o_len | Solution Length | Words | neutral | performance | other | productivity_time | output | Count of total words in the submitted solutions. | p. 10 ✓ “Solution Length measures the total number of words in the solutions submitted by participants.” |
| o_exp | Expected Quality | Binary | up | subjective |  | secondary_outcome | worker | Self-reported survey response on expectation to rank in the top 10 percent. | p. 10 ✓ “Expected Quality is a binary variable based on survey responses, where participants indicated whether they expected their solution to rank in the top 10% (one) or not (zero).” |
| o_nov | Solution Novelty | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts on a 1-10 scale. | p. 10 ✓ “Novelty measures the degree of innovation and originality in the submitted solutions on a scale from 1 to 10” |
| o_feas | Solution Feasibility | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts on a 1-10 scale. | p. 10 ✓ “Feasibility evaluates how practical and implementable the solutions are, also on a 1–10 scale.” |
| o_tech | Degree of Solution Technicality | 1-7 Likert scale | neutral | performance | rating | productivity_quality (from the kind; the model said other) | output | Rated by human evaluators on a 1 to 7 scale where higher is more technically oriented. | p. 10 ✓ “we measured the degree of Technicality of a solution using a one-to-seven Likert score assigned by the same human evaluators assessing solution quality” |
| o_pos | Positive Emotions | Standard deviations | up | subjective |  | secondary_outcome | worker | Difference between post-task and pretask survey responses on enthusiasm, energy, and excitement. | p. 10 ✓ “Positive emotions combine participants’ reported levels of Enthusiasm, Energy, and Excitement” |
| o_neg | Negative Emotions | Standard deviations | down | subjective |  | secondary_outcome | worker | Difference between post-task and pretask survey responses on anxiety, frustration, and distress. | p. 10 ✓ “negative emotions aggregate feelings of Anxiety, Frustration, and Distress.” |
| o_idea_qual | Average Quality of Ideas Generated | Standard deviations | up | performance | rating | productivity_quality | output | Average quality rating of the five initial ideas generated. | p. 15 ✓ “Panel (a) shows the average quality of ideas generated across experimental conditions, standardized relative to the control group” |
| o_prob_best | Probability of Selecting Highest-Quality Idea | Percentage | up | performance | pass_rate | productivity_quality | worker | Likelihood of choosing the highest-rated idea from the portfolio to develop further. | p. 15 ✓ “Panel (b) displays the probability that participants selected their highest-quality idea to develop further.” |
| o_gap | Quality Gap | Score gap | neutral | performance | dispersion | performance_dispersion | output | Difference in quality between the highest and lowest-rated ideas in a participant's portfolio. | p. 15 ✓ “Panel (c) displays the average gap between highest- and lowest-quality ideas within each portfolio.” |
| o_sel_qual | Average Quality of Selected Ideas | Standard deviations | up | performance | rating | productivity_quality | output | Quality rating of the single idea chosen for detailed development. | p. 15 ✓ “Panel (d) shows the average quality of selected ideas” |
| o_top10 | Probability of Being Rated Top 10% of Quality Scores | Percentage | up | performance | pass_rate | productivity_quality | output | Binary indicator equals one if the solution is in the highest decile of all submissions. | p. 17 ✓ “We created a binary measure called Top 10% Solutions, which equals one if a solution’s quality score (on a 1–10 scale) ranked in the highest decile” |
| o_imp | Solution Impact | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts on a 1-10 scale. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |
| o_biz | Business Potential | 1-10 scale | up | performance | rating | productivity_quality | output | Evaluated by human experts on a 1-10 scale. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential, using the same 1–10 scale and blinded evaluation process.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Figure 3 | In t1, arm2 versus arm1 on o_qual. | p. 10 ✓ “Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI” |
| e2 | T1 | T2 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2, Figure 3 | In t1, arm3 versus arm1 on o_qual. | p. 10 ✓ “individuals with AI demonstrate a 0.37 standard deviation increase (p < 0.01)” |
| e3 | T1 | T3 vs C | o_qual | full sample |  | ai_vs_no_ai |  | Table 2, Figure 2 | In t1, arm4 versus arm1 on o_qual. | p. 10 ✓ “teams with AI show a 0.39 standard deviation improvement (p < 0.01).” |
| e4 | T1 | T3 vs T1 | o_qual | full sample |  | ai_vs_no_ai |  | Table 2, Figure 3 | In t1, arm4 versus arm2 on o_qual. | p. 11 ✓ “The p-values for the t-tests comparing Team + AI and Team No AI are reported.” |
| e5 | T1 | T2 vs T1 | o_qual | full sample |  | ai_vs_no_ai |  | Figure 3 | In t1, arm3 versus arm2 on o_qual. | p. 11 ✓ “The right panel compares solutions between teams without AI and individuals with AI assistance.” |
| e6 | T1 | T1 vs C | o_len | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, arm2 versus arm1 on o_len. | p. 11 ✓ “Whereas teams without AI produced solutions only marginally longer than individual controls, the introduction of AI led to significantly longer outputs.” |
| e7 | T1 | T2 vs C | o_len | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, arm3 versus arm1 on o_len. | p. 11 ✓ “As shown in Table 3, these large effects persist across all specifications.” |
| e8 | T1 | T3 vs C | o_len | full sample |  | ai_vs_no_ai |  | Table 3 | In t1, arm4 versus arm1 on o_len. | p. 12 ✓ “Table 3. Solution Length” |
| e9 | T1 | T1 vs C | o_qual | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm2 versus arm1 on o_qual, for Noncore jobs. | p. 13 ✓ “Table 4. Solution Quality by Familiarity with the Type of Task (Standardized)” |
| e10 | T1 | T2 vs C | o_qual | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm3 versus arm1 on o_qual, for Noncore jobs. | p. 12 ✓ “However, when given access to AI, non-core-job employees working alone achieved performance levels comparable to teams with at least one core-job employee.” |
| e11 | T1 | T3 vs C | o_qual | Noncore jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm4 versus arm1 on o_qual, for Noncore jobs. | p. 12 ✓ “Figure 4 displays the average quality scores for solutions across different groups, separating between participants who are more familiar with this type of task (on the left) and participants less familiar with it (on the right)” |
| e12 | T1 | T1 vs C | o_qual | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm2 versus arm1 on o_qual, for Core jobs. | p. 11 ✓ “Figure 4 splits our sample between employees for whom product development is a core-job task” |
| e13 | T1 | T2 vs C | o_qual | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm3 versus arm1 on o_qual, for Core jobs. | p. 10 ✓ “Table 4 quantifies these quality differences through regression analysis.” |
| e14 | T1 | T3 vs C | o_qual | Core jobs |  | ai_vs_no_ai |  | Table 4, Figure 4 | In t1, arm4 versus arm1 on o_qual, for Core jobs. | p. 12 ✓ “The results are particularly noteworthy for non-core-job employees.” |
| e15 | T1 | T2 vs C | o_tech | Commercial participants |  | ai_vs_no_ai |  | Figure 5 | In t1, arm3 versus arm1 on o_tech, for Commercial participants. | p. 12 ✓ “The right graph depicts participants working with AI assistance. Notably, the distinction between commercial and technical participants disappears in this scenario.” |
| e16 | T1 | T2 vs C | o_tech | Technical participants |  | ai_vs_no_ai |  | Figure 5 | In t1, arm3 versus arm1 on o_tech, for Technical participants. | p. 12 ✓ “Both commercial and technical participants generated a more balanced mix of ideas, spanning the commercial/technical spectrum.” |
| e17 | T1 | T1 vs C | o_pos | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In t1, arm2 versus arm1 on o_pos. | p. 13 ✓ “Without AI assistance, individuals working alone show lower positive emotional responses compared with those working in teams” |
| e18 | T1 | T2 vs C | o_pos | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In t1, arm3 versus arm1 on o_pos. | p. 13 ✓ “individuals with AI showed a 0.457 standard deviation increase in positive emotions (p < 0.01) compared with the control group” |
| e19 | T1 | T3 vs C | o_pos | full sample |  | ai_vs_no_ai |  | Table 5, Figure 6 | In t1, arm4 versus arm1 on o_pos. | p. 13 ✓ “teams with AI demonstrated an even larger 0.635 standard deviation increase (p < 0.01).” |
| e20 | T1 | T1 vs C | o_neg | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In t1, arm2 versus arm1 on o_neg. | p. 14 ✓ “Table 6. Evolution of Self-Reported Negative Emotions Before and After the Task (Standardized)” |
| e21 | T1 | T2 vs C | o_neg | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In t1, arm3 versus arm1 on o_neg. | p. 13 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions” |
| e22 | T1 | T3 vs C | o_neg | full sample |  | ai_vs_no_ai |  | Table 6, Figure 7 | In t1, arm4 versus arm1 on o_neg. | p. 13 ✓ “( 0.233 and  0.235 standard deviations respectively, p < 0.05).” |
| e23 | T1 | T1 vs C | o_idea_qual | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm2 versus arm1 on o_idea_qual. | p. 15 ✓ “Panel (a) demonstrates that AI enhances the average quality of generated ideas, with both AI-enabled conditions showing marked improvements over their non-AI counterparts.” |
| e24 | T1 | T2 vs C | o_idea_qual | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm3 versus arm1 on o_idea_qual. | p. 15 ✓ “Figure 8 reveals where AI exerts its primary collaborative influence across the innovation process.” |
| e25 | T1 | T3 vs C | o_idea_qual | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm4 versus arm1 on o_idea_qual. | p. 15 ✓ “By constraining idea quantity to five across all conditions... we can isolate AI’s impact on the core levers” |
| e26 | T1 | T1 vs C | o_prob_best | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm2 versus arm1 on o_prob_best. | p. 15 ✓ “teams without AI demonstrate the strongest capability at identifying their best idea from their portfolio of five” |
| e27 | T1 | T2 vs C | o_prob_best | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm3 versus arm1 on o_prob_best. | p. 15 ✓ “correctly selecting their highest-quality concept approximately 50% of the time compared with roughly 37% for AI-enabled conditions.” |
| e28 | T1 | T3 vs C | o_prob_best | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm4 versus arm1 on o_prob_best. | p. 16 ✓ “Panel (b) shows that participants working without AI appear to have been better at identifying their own best ideas than those who worked with AI.” |
| e29 | T1 | T1 vs C | o_gap | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm2 versus arm1 on o_gap. | p. 15 ✓ “the range between highest and lowest-quality ideas remains extremely similar across all conditions” |
| e30 | T1 | T2 vs C | o_gap | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm3 versus arm1 on o_gap. | p. 15 ✓ “indicating that AI elevates the entire quality spectrum rather than constraining variance or eliminating creative extremes.” |
| e31 | T1 | T3 vs C | o_gap | full sample |  | ai_vs_no_ai |  | Figure 8 | In t1, arm4 versus arm1 on o_gap. | p. 15 ✓ “Interestingly, panel (c) shows that AI’s improvement in average quality occurs across the full distribution of idea quality” |
| e32 | T1 | T1 vs C | o_top10 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In t1, arm2 versus arm1 on o_top10. | p. 17 ✓ “Table 9. Probability of Being Rated Top 10% of Quality Scores” |
| e33 | T1 | T2 vs C | o_top10 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In t1, arm3 versus arm1 on o_top10. | p. 17 ✓ “Although individuals with AI show a small positive effect, this effect is not statistically significant” |
| e34 | T1 | T3 vs C | o_top10 | full sample |  | ai_vs_no_ai |  | Table 9, Figure 9 | In t1, arm4 versus arm1 on o_top10. | p. 17 ✓ “teams with AI were 9.2 percentage points more likely to produce solutions in the top decile compared with the control mean of 5.8%” |
| e35 | T1 | T3 vs T1 | o_top10 | full sample |  | ai_vs_no_ai |  | Table 9 | In t1, arm4 versus arm2 on o_top10. | p. 17 ✓ “The p-values for the t-tests comparing Team + AI with Team No AI and Individual + AI are reported.” |
| e36 | T1 | T3 vs T2 | o_top10 | full sample |  | ai_vs_ai |  | Table 9 | In t1, arm4 versus arm3 on o_top10. | p. 17 ✓ “Team + AI - Individual + AI p = 0.061” |
| e37 | T1 | T1 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Figure 10 | In t1, arm2 versus arm1 on o_exp. | p. 18 ✓ “Notes. This table shows the percentage of participants in each treat ment group who expected their solution to rank among the top 10 per cent” |
| e38 | T1 | T2 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Figure 10 | In t1, arm3 versus arm1 on o_exp. | p. 17 ✓ “AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10% compared with the control group” |
| e39 | T1 | T3 vs C | o_exp | full sample |  | ai_vs_no_ai |  | Figure 10 | In t1, arm4 versus arm1 on o_exp. | p. 17 ✓ “suggesting a disconnect between actual and perceived performance.” |
| e40 | T1 | T3 vs T1 | o_tech | full sample |  | ai_vs_no_ai |  | Figure 11 | In t1, arm4 versus arm2 on o_tech. | p. 18 ✓ “In contrast, AI-enabled teams show a more uniform, unimodal distribution (bimodality coefficient = 0.482), while maintaining similar overall levels of technical content.” |
| e41 | T1 | T1 vs C | o_nov | full sample |  | ai_vs_no_ai |  |  | In t1, arm2 versus arm1 on o_nov. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality” |
| e42 | T1 | T2 vs C | o_nov | full sample |  | ai_vs_no_ai |  |  | In t1, arm3 versus arm1 on o_nov. | p. 23 ✓ “whereas no significant differences emerge for Feasibility.” |
| e43 | T1 | T3 vs C | o_nov | full sample |  | ai_vs_no_ai |  |  | In t1, arm4 versus arm1 on o_nov. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |
| e44 | T1 | T1 vs C | o_feas | full sample |  | ai_vs_no_ai |  |  | In t1, arm2 versus arm1 on o_feas. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality” |
| e45 | T1 | T2 vs C | o_feas | full sample |  | ai_vs_no_ai |  |  | In t1, arm3 versus arm1 on o_feas. | p. 23 ✓ “whereas no significant differences emerge for Feasibility.” |
| e46 | T1 | T3 vs C | o_feas | full sample |  | ai_vs_no_ai |  |  | In t1, arm4 versus arm1 on o_feas. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |
| e47 | T1 | T1 vs C | o_imp | full sample |  | ai_vs_no_ai |  |  | In t1, arm2 versus arm1 on o_imp. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality” |
| e48 | T1 | T2 vs C | o_imp | full sample |  | ai_vs_no_ai |  |  | In t1, arm3 versus arm1 on o_imp. | p. 23 ✓ “whereas no significant differences emerge for Feasibility.” |
| e49 | T1 | T3 vs C | o_imp | full sample |  | ai_vs_no_ai |  |  | In t1, arm4 versus arm1 on o_imp. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |
| e50 | T1 | T1 vs C | o_biz | full sample |  | ai_vs_no_ai |  |  | In t1, arm2 versus arm1 on o_biz. | p. 23 ✓ “When we disaggregate them, we find that Novelty, Impact, and Business Potential closely mirror the patterns reported for overall Quality” |
| e51 | T1 | T2 vs C | o_biz | full sample |  | ai_vs_no_ai |  |  | In t1, arm3 versus arm1 on o_biz. | p. 23 ✓ “whereas no significant differences emerge for Feasibility.” |
| e52 | T1 | T3 vs C | o_biz | full sample |  | ai_vs_no_ai |  |  | In t1, arm4 versus arm1 on o_biz. | p. 23 ✓ “Evaluators assessed five dimensions of each solution, Quality, Novelty, Feasibility, Impact, and Business Potential” |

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
- p. 8 ✓ “Our analyses focus on 791 of these participants, who were randomly assigned across four conditions.” — analyzed sample size
- p. 11 ✓ “Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI (p < 0.05), highlighting the traditional benefits of collaboration.” — effect on quality for teams without AI vs individuals without AI
- p. 10 ✓ “The impact of AI is greater: individuals with AI dem onstrate a 0.37 standard deviation increase (p < 0.01), and teams with AI show a 0.39 standard deviation Dell’Acqua et” — effect on quality for AI users
- p. 14 ✓ “Specifically, individuals with AI showed a 0.457 standard deviation increase in positive emotions (p < 0.01) compared with the control group, and teams with AI demonstrated an even larger 0.635 standard deviation increase (p < 0.01).” — positive emotion effect
- p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and  0.235 standard deviations respectively, p < 0.05).” — negative emotion effect
- p. 15 ✓ “This selection process reveals an interesting pattern: teams without AI demonstrate the strongest capability at identifying their best idea from their portfolio of five, correctly selecting their highest-quality concept approximately 50% of the time compared with roughly 37% for AI-enabled conditions.” — selection effectiveness percentages
- p. 17 ✓ “Specifically, as quantified in Table 9 , teams with AI were 9.2 percentage points more likely to produce solutions in the top decile compared with the control mean of 5.8%, which corresponds to roughly three times more chances of being in the top decile of solutions.” — probability of top decile solutions
- p. 17 ✓ “AI-enabled participants were 9.2 percentage points less likely to expect their solutions to rank in the top 10% compared with the control group (p < 0.05), suggesting a disconnect between actual and perceived performance.” — perceived likelihood of top 10% placement
- p. 18 ✓ “Without AI, teams exhibit a clear bimodal distribution (bimodality coefficient = 0.564), suggesting that solutions tend to cluster around either technical or commercial orientations, likely reflecting the dominant perspective of the more influential team member.” — bimodality coefficient for teams without AI
- p. 19 ✓ “In contrast, AI-enabled teams show a more uniform, unimodal distribution (bimodality coefficient = 0.482), while maintaining similar overall levels of technical content.” — bimodality coefficient for AI-enabled teams
- p. 19 ✓ “Our results begin by confirming traditional assumptions about team effectiveness—teams without AI demonstrated modestly better performance (0.24 standard deviation, which represents around 6.3% improvement on the final outcome) compared with individuals working alone, reflecting the traditional benefits of cross-functional collaboration.” — performance improvement of teams without AI over individuals
- p. 19 ✓ “Individuals working with AI showed a 0.37 standard deviation performance increase (equating to around 9.6% improvement) over the baseline of working alone without AI.” — performance improvement of individuals with AI over baseline
- p. 19 ✓ “Teams augmented with AI showed similar levels of improvement (0.39 standard deviations, or around 10.2% improvement, over baseline): their performance was not significantly different from that of individuals using AI.” — performance improvement of teams with AI over baseline
- p. 20 ✓ “Individuals using AI performed about 0.37 standard deviations higher than individuals without AI, whereas teams using AI outperformed teams without AI by about 0.15 standard deviations.” — standard deviations performance comparisons
- p. 20 ✓ “This pattern suggests that roughly 40% of the solo performance improvement likely reflects AI enhancing noncollaborative aspects of work that also benefit teams, whereas the remaining 60% appears linked to AI substituting for some collaborative functions that human teammates typically provide.” — decomposition of AI performance improvement
- p. 20 ✓ “Moreover, AI-augmented teams were signifi cantly more likely to produce high-quality ideas in the top decile of the distribution, with Team + AI showing roughly three times the likelihood of breakthrough solu tions compared with individuals without AI, indicating Dell’Acqua et al.: The Cybernetic Teammate Organization Science” — likelihood of breakthrough solutions for AI-augmented teams vs individuals without AI

## c. The estimates mapped to the estimands

### e1 — In t1, arm2 versus arm1 on o_qual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e1_1 | main | Table 2, col Quality, row Team No AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 550 | 0.245** | 0.245 | regression_coefficient | SDs | 0.12 |  |  | ** |  |  | p. 11 ✓ “Team No AI 0.245**” | p. 11 ✓ “Teams without AI show a quality improvement of 0.24 standard deviations over individuals without AI (p < 0.05), highlighting the traditional benefits of collaboration.” |
| e1_2 | supporting | Table 2, col Quality, row Team No AI | Regression (Column 2) |  | -0.173 |  |  |  |  | 550 | 0.262** | 0.262 | regression_coefficient | SDs | 0.122 |  |  | ** |  |  | p. 11 ✓ “Team No AI 0.262**” |  |
| e1_3 | supporting | Table 2, col Quality, row Team No AI | Regression with controls (Column 3) |  | 0.306 |  |  |  |  | 550 | 0.307** | 0.307 | regression_coefficient | SDs | 0.131 |  |  | ** |  |  | p. 11 ✓ “Team No AI 0.307**” |  |
| e1_4 | supporting | text | Percentage improvement derived in text |  |  |  |  |  |  |  | 6.3 | 6.3 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “teams without AI demonstrated modestly better performance (0.24 standard deviation, which represents around 6.3% improvement on the final outcome)” |  |

*Why e1_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e2 — In t1, arm3 versus arm1 on o_qual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e2_1 | main | Table 2, col Quality, row Individual + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 550 | 0.373*** | 0.373 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 11 ✓ “Individual + AI 0.373***” | p. 10 ✓ “The impact of AI is greater: individuals with AI dem onstrate a 0.37 standard deviation increase (p < 0.01)” |
| e2_2 | supporting | Table 2, col Quality, row Individual + AI | Regression (Column 2) |  | -0.173 |  |  |  |  | 550 | 0.386*** | 0.386 | regression_coefficient | SDs | 0.108 |  |  | *** |  |  | p. 11 ✓ “Individual + AI 0.386***” |  |
| e2_3 | supporting | Table 2, col Quality, row Individual + AI | Regression with controls (Column 3) |  | 0.306 |  |  |  |  | 550 | 0.370*** | 0.37 | regression_coefficient | SDs | 0.107 |  |  | *** |  |  | p. 11 ✓ “Individual + AI 0.370***” |  |
| e2_4 | supporting | text | Percentage improvement derived in text |  |  |  |  |  |  |  | 9.6 | 9.6 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “Individuals working with AI showed a 0.37 standard deviation performance increase (equating to around 9.6% improvement) over the baseline of working alone without AI.” |  |

*Why e2_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e3 — In t1, arm4 versus arm1 on o_qual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e3_1 | main | Table 2, col Quality, row Team + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 550 | 0.392*** | 0.392 | regression_coefficient | SDs | 0.122 |  |  | *** |  |  | p. 11 ✓ “Team + AI 0.392***” | p. 10 ✓ “and teams with AI show a 0.39 standard deviation” |
| e3_2 | supporting | Table 2, col Quality, row Team + AI | Regression (Column 2) |  | -0.173 |  |  |  |  | 550 | 0.404*** | 0.404 | regression_coefficient | SDs | 0.123 |  |  | *** |  |  | p. 11 ✓ “Team + AI 0.404***” |  |
| e3_3 | supporting | Table 2, col Quality, row Team + AI | Regression with controls (Column 3) |  | 0.306 |  |  |  |  | 550 | 0.463*** | 0.463 | regression_coefficient | SDs | 0.139 |  |  | *** |  |  | p. 11 ✓ “Team + AI 0.463***” |  |
| e3_4 | supporting | text | Percentage improvement derived in text |  |  |  |  |  |  |  | 10.2 | 10.2 | percent_change | percent |  |  |  |  |  |  | p. 19 ✓ “Teams augmented with AI showed similar levels of improvement (0.39 standard deviations, or around 10.2% improvement, over baseline)” |  |

*Why e3_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e4 — In t1, arm4 versus arm2 on o_qual.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e4_1 | main | Table 2, col Quality, row Team + AI - Team No AI | Difference in coefficients (Column 1) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | SDs |  |  | 0.242 | p = 0.242 |  |  | p. 11 ✓ “Team + AI - Team No AI p = 0.242” |  |
| e4_2 | supporting | Table 2, col Quality, row Team + AI - Team No AI | Difference in coefficients (Column 2) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | SDs |  |  | 0.254 | p = 0.254 |  |  | p. 11 ✓ “Team + AI - Team No AI p = 0.254” |  |
| e4_3 | supporting | Table 2, col Quality, row Team + AI - Team No AI | Difference in coefficients with controls (Column 3) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | SDs |  |  | 0.216 | p = 0.216 |  |  | p. 11 ✓ “Team + AI - Team No AI p = 0.216” |  |
| e4_4 | robustness | text | Difference derived in text |  |  |  |  |  |  |  | 0.15 | 0.15 | regression_coefficient | SDs |  |  |  |  |  |  | p. 20 ✓ “teams using AI outperformed teams without AI by about 0.15 standard deviations.” |  |

*Why e4_1 is the main estimate:* First column of the main table.

### e5 — In t1, arm3 versus arm2 on o_qual.

*No estimate mapped.*

### e6 — In t1, arm2 versus arm1 on o_len.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e6_1 | main | Table 3, col Length, row Team No AI | Regression (Column 1) |  | 381.422 |  |  |  |  | 550 | 30.456 | 30.456 | regression_coefficient | Words | 27.419 |  |  |  |  |  | p. 12 ✓ “Team No AI 30.456” |  |
| e6_2 | supporting | Table 3, col Length, row Team No AI | Regression (Column 2) |  | 306.565 |  |  |  |  | 550 | 56.746* | 56.746 | regression_coefficient | Words | 30.865 |  |  | * |  |  | p. 12 ✓ “Team No AI 56.746*” |  |
| e6_3 | supporting | Table 3, col Length, row Team No AI | Regression with controls (Column 3) |  | 336.197 |  |  |  |  | 550 | 57.184+ | 57.184 | regression_coefficient | Words | 38.673 |  |  | + |  |  | p. 12 ✓ “Team No AI 57.184+” |  |

*Why e6_1 is the main estimate:* First column of the main table reporting this outcome.

### e7 — In t1, arm3 versus arm1 on o_len.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e7_1 | main | Table 3, col Length, row Individual + AI | Regression (Column 1) |  | 381.422 |  |  |  |  | 550 | 504.507*** | 504.507 | regression_coefficient | Words | 42.963 |  |  | *** |  |  | p. 12 ✓ “Individual + AI 504.507***” |  |
| e7_2 | supporting | Table 3, col Length, row Individual + AI | Regression (Column 2) |  | 306.565 |  |  |  |  | 550 | 511.568*** | 511.568 | regression_coefficient | Words | 45.206 |  |  | *** |  |  | p. 12 ✓ “Individual + AI 511.568***” |  |
| e7_3 | supporting | Table 3, col Length, row Individual + AI | Regression with controls (Column 3) |  | 336.197 |  |  |  |  | 550 | 503.833*** | 503.833 | regression_coefficient | Words | 45.081 |  |  | *** |  |  | p. 12 ✓ “Individual + AI 503.833***” |  |

*Why e7_1 is the main estimate:* First column of the main table reporting this outcome.

### e8 — In t1, arm4 versus arm1 on o_len.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e8_1 | main | Table 3, col Length, row Team + AI | Regression (Column 1) |  | 381.422 |  |  |  |  | 550 | 543.745*** | 543.745 | regression_coefficient | Words | 42.328 |  |  | *** |  |  | p. 12 ✓ “Team + AI 543.745***” |  |
| e8_2 | supporting | Table 3, col Length, row Team + AI | Regression (Column 2) |  | 306.565 |  |  |  |  | 550 | 556.997*** | 556.997 | regression_coefficient | Words | 43.737 |  |  | *** |  |  | p. 12 ✓ “Team + AI 556.997***” |  |
| e8_3 | supporting | Table 3, col Length, row Team + AI | Regression with controls (Column 3) |  | 336.197 |  |  |  |  | 550 | 551.578*** | 551.578 | regression_coefficient | Words | 51.989 |  |  | *** |  |  | p. 12 ✓ “Team + AI 551.578***” |  |

*Why e8_1 is the main estimate:* First column of the main table reporting this outcome.

### e9 — In t1, arm2 versus arm1 on o_qual, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e9_1 | main | Table 4, col Noncore jobs Model 1, row Team No AI | Regression for Noncore jobs (Model 1) |  | -0.009 |  |  |  |  | 218 | 0.023 | 0.023 | regression_coefficient | SDs | 0.228 |  |  |  |  |  | p. 13 ✓ “Team No AI 0.023” |  |
| e9_2 | supporting | Table 4, col Noncore jobs Model 2, row Team No AI | Regression for Noncore jobs (Model 2) |  | -0.194 |  |  |  |  | 218 | 0.026 | 0.026 | regression_coefficient | SDs | 0.24 |  |  |  |  |  | p. 13 ✓ “Team No AI 0.026” |  |
| e9_3 | supporting | Table 4, col Noncore jobs Model 3, row Team No AI | Regression for Noncore jobs with controls (Model 3) |  | 0.382 |  |  |  |  | 218 | -0.132 | -0.132 | regression_coefficient | SDs | 0.248 |  |  |  |  |  | p. 13 ✓ “Team No AI -0.132” |  |

*Why e9_1 is the main estimate:* First column corresponding to this subgroup.

### e10 — In t1, arm3 versus arm1 on o_qual, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e10_1 | main | Table 4, col Noncore jobs Model 1, row Individual + AI | Regression for Noncore jobs (Model 1) |  | -0.009 |  |  |  |  | 218 | 0.324** | 0.324 | regression_coefficient | SDs | 0.149 |  |  | ** |  |  | p. 13 ✓ “Individual + AI 0.324**” |  |
| e10_2 | supporting | Table 4, col Noncore jobs Model 2, row Individual + AI | Regression for Noncore jobs (Model 2) |  | -0.194 |  |  |  |  | 218 | 0.356** | 0.356 | regression_coefficient | SDs | 0.151 |  |  | ** |  |  | p. 13 ✓ “Individual + AI 0.356**” |  |
| e10_3 | supporting | Table 4, col Noncore jobs Model 3, row Individual + AI | Regression for Noncore jobs with controls (Model 3) |  | 0.382 |  |  |  |  | 218 | 0.360** | 0.36 | regression_coefficient | SDs | 0.156 |  |  | ** |  |  | p. 13 ✓ “Individual + AI 0.360**” |  |

*Why e10_1 is the main estimate:* First column corresponding to this subgroup.

### e11 — In t1, arm4 versus arm1 on o_qual, for Noncore jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e11_1 | main | Table 4, col Noncore jobs Model 1, row Team + AI | Regression for Noncore jobs (Model 1) |  | -0.009 |  |  |  |  | 218 | 0.330+ | 0.33 | regression_coefficient | SDs | 0.213 |  |  | + |  |  | p. 13 ✓ “Team + AI 0.330+” |  |
| e11_2 | supporting | Table 4, col Noncore jobs Model 2, row Team + AI | Regression for Noncore jobs (Model 2) |  | -0.194 |  |  |  |  | 218 | 0.299+ | 0.299 | regression_coefficient | SDs | 0.212 |  |  | + |  |  | p. 13 ✓ “Team + AI 0.299+” |  |
| e11_3 | supporting | Table 4, col Noncore jobs Model 3, row Team + AI | Regression for Noncore jobs with controls (Model 3) |  | 0.382 |  |  |  |  | 218 | 0.203 | 0.203 | regression_coefficient | SDs | 0.253 |  |  |  |  |  | p. 13 ✓ “Team + AI 0.203” |  |

*Why e11_1 is the main estimate:* First column corresponding to this subgroup.

### e12 — In t1, arm2 versus arm1 on o_qual, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e12_1 | main | Table 4, col Core jobs Model 1, row Team No AI | Regression for Core jobs (Model 1) |  | 0.01 |  |  |  |  | 332 | 0.309** | 0.309 | regression_coefficient | SDs | 0.152 |  |  | ** |  |  | p. 13 ✓ “Team No AI 0.309**” |  |
| e12_2 | supporting | Table 4, col Core jobs Model 2, row Team No AI | Regression for Core jobs (Model 2) |  | -0.143 |  |  |  |  | 332 | 0.328** | 0.328 | regression_coefficient | SDs | 0.151 |  |  | ** |  |  | p. 13 ✓ “Team No AI 0.328**” |  |
| e12_3 | supporting | Table 4, col Core jobs Model 3, row Team No AI | Regression for Core jobs with controls (Model 3) |  | 0.311 |  |  |  |  | 332 | 0.377** | 0.377 | regression_coefficient | SDs | 0.165 |  |  | ** |  |  | p. 13 ✓ “Team No AI 0.377**” |  |

*Why e12_1 is the main estimate:* First column corresponding to this subgroup.

### e13 — In t1, arm3 versus arm1 on o_qual, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e13_1 | main | Table 4, col Core jobs Model 1, row Individual + AI | Regression for Core jobs (Model 1) |  | 0.01 |  |  |  |  | 332 | 0.433*** | 0.433 | regression_coefficient | SDs | 0.152 |  |  | *** |  |  | p. 13 ✓ “Individual + AI 0.433***” |  |
| e13_2 | supporting | Table 4, col Core jobs Model 2, row Individual + AI | Regression for Core jobs (Model 2) |  | -0.143 |  |  |  |  | 332 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.15 |  |  | *** |  |  | p. 13 ✓ “Individual + AI 0.457***” |  |
| e13_3 | supporting | Table 4, col Core jobs Model 3, row Individual + AI | Regression for Core jobs with controls (Model 3) |  | 0.311 |  |  |  |  | 332 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.153 |  |  | *** |  |  | p. 13 ✓ “Individual + AI 0.457***” |  |

*Why e13_1 is the main estimate:* First column corresponding to this subgroup.

### e14 — In t1, arm4 versus arm1 on o_qual, for Core jobs.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e14_1 | main | Table 4, col Core jobs Model 1, row Team + AI | Regression for Core jobs (Model 1) |  | 0.01 |  |  |  |  | 332 | 0.397** | 0.397 | regression_coefficient | SDs | 0.157 |  |  | ** |  |  | p. 13 ✓ “Team + AI 0.397**” |  |
| e14_2 | supporting | Table 4, col Core jobs Model 2, row Team + AI | Regression for Core jobs (Model 2) |  | -0.143 |  |  |  |  | 332 | 0.386** | 0.386 | regression_coefficient | SDs | 0.157 |  |  | ** |  |  | p. 13 ✓ “Team + AI 0.386**” |  |
| e14_3 | supporting | Table 4, col Core jobs Model 3, row Team + AI | Regression for Core jobs with controls (Model 3) |  | 0.311 |  |  |  |  | 332 | 0.455** | 0.455 | regression_coefficient | SDs | 0.179 |  |  | ** |  |  | p. 13 ✓ “Team + AI 0.455**” |  |

*Why e14_1 is the main estimate:* First column corresponding to this subgroup.

### e15 — In t1, arm3 versus arm1 on o_tech, for Commercial participants.

*No estimate mapped.*

### e16 — In t1, arm3 versus arm1 on o_tech, for Technical participants.

*No estimate mapped.*

### e17 — In t1, arm2 versus arm1 on o_pos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e17_1 | main | Table 5, col Positive emotions, row Team No AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 533 | 0.269** | 0.269 | regression_coefficient | SDs | 0.124 |  |  | ** |  |  | p. 14 ✓ “Team No AI 0.269**” |  |
| e17_2 | supporting | Table 5, col Positive emotions, row Team No AI | Regression (Column 2) |  | -0.315 |  |  |  |  | 533 | 0.254** | 0.254 | regression_coefficient | SDs | 0.126 |  |  | ** |  |  | p. 14 ✓ “Team No AI 0.254**” |  |
| e17_3 | supporting | Table 5, col Positive emotions, row Team No AI | Regression with controls (Column 3) |  | 0.012 |  |  |  |  | 533 | 0.257* | 0.257 | regression_coefficient | SDs | 0.137 |  |  | * |  |  | p. 14 ✓ “Team No AI 0.257*” |  |

*Why e17_1 is the main estimate:* First column of the main table reporting this outcome.

### e18 — In t1, arm3 versus arm1 on o_pos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e18_1 | main | Table 5, col Positive emotions, row Individual + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 533 | 0.457*** | 0.457 | regression_coefficient | SDs | 0.107 |  |  | *** |  |  | p. 14 ✓ “Individual + AI 0.457***” | p. 14 ✓ “Specifically, individuals with AI showed a 0.457 standard deviation increase in positive emotions (p < 0.01) compared with the control group” |
| e18_2 | supporting | Table 5, col Positive emotions, row Individual + AI | Regression (Column 2) |  | -0.315 |  |  |  |  | 533 | 0.475*** | 0.475 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 14 ✓ “Individual + AI 0.475***” |  |
| e18_3 | supporting | Table 5, col Positive emotions, row Individual + AI | Regression with controls (Column 3) |  | 0.012 |  |  |  |  | 533 | 0.485*** | 0.485 | regression_coefficient | SDs | 0.106 |  |  | *** |  |  | p. 14 ✓ “Individual + AI 0.485***” |  |

*Why e18_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e19 — In t1, arm4 versus arm1 on o_pos.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e19_1 | main | Table 5, col Positive emotions, row Team + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 533 | 0.635*** | 0.635 | regression_coefficient | SDs | 0.131 |  |  | *** |  |  | p. 14 ✓ “Team + AI 0.635***” | p. 14 ✓ “and teams with AI demonstrated an even larger 0.635 standard deviation increase (p < 0.01).” |
| e19_2 | supporting | Table 5, col Positive emotions, row Team + AI | Regression (Column 2) |  | -0.315 |  |  |  |  | 533 | 0.635*** | 0.635 | regression_coefficient | SDs | 0.129 |  |  | *** |  |  | p. 14 ✓ “Team + AI 0.635***” |  |
| e19_3 | supporting | Table 5, col Positive emotions, row Team + AI | Regression with controls (Column 3) |  | 0.012 |  |  |  |  | 533 | 0.666*** | 0.666 | regression_coefficient | SDs | 0.153 |  |  | *** |  |  | p. 14 ✓ “Team + AI 0.666***” |  |

*Why e19_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e20 — In t1, arm2 versus arm1 on o_neg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e20_1 | main | Table 6, col Negative emotions, row Team No AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 530 | -0.136 | -0.136 | regression_coefficient | SDs | 0.124 |  |  |  |  |  | p. 14 ✓ “Team No AI -0.136” |  |
| e20_2 | supporting | Table 6, col Negative emotions, row Team No AI | Regression (Column 2) |  | 0.166 |  |  |  |  | 530 | -0.094 | -0.094 | regression_coefficient | SDs | 0.121 |  |  |  |  |  | p. 14 ✓ “Team No AI -0.094” |  |
| e20_3 | supporting | Table 6, col Negative emotions, row Team No AI | Regression with controls (Column 3) |  | 0.068 |  |  |  |  | 530 | -0.006 | -0.006 | regression_coefficient | SDs | 0.141 |  |  |  |  |  | p. 14 ✓ “Team No AI -0.006” |  |

*Why e20_1 is the main estimate:* First column of the main table reporting this outcome.

### e21 — In t1, arm3 versus arm1 on o_neg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e21_1 | main | Table 6, col Negative emotions, row Individual + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 530 | -0.233** | -0.233 | regression_coefficient | SDs | 0.117 |  |  | ** |  |  | p. 14 ✓ “Individual + AI -0.233**” | p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and  0.235 standard deviations respectively, p < 0.05).” |
| e21_2 | supporting | Table 6, col Negative emotions, row Individual + AI | Regression (Column 2) |  | 0.166 |  |  |  |  | 530 | -0.247** | -0.247 | regression_coefficient | SDs | 0.116 |  |  | ** |  |  | p. 14 ✓ “Individual + AI -0.247**” |  |
| e21_3 | supporting | Table 6, col Negative emotions, row Individual + AI | Regression with controls (Column 3) |  | 0.068 |  |  |  |  | 530 | -0.263** | -0.263 | regression_coefficient | SDs | 0.117 |  |  | ** |  |  | p. 14 ✓ “Individual + AI -0.263**” |  |

*Why e21_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e22 — In t1, arm4 versus arm1 on o_neg.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e22_1 | main | Table 6, col Negative emotions, row Team + AI | Regression (Column 1) |  | 0.0 |  |  |  |  | 530 | -0.235** | -0.235 | regression_coefficient | SDs | 0.118 |  |  | ** |  |  | p. 14 ✓ “Team + AI -0.235**” | p. 14 ✓ “Simultaneously, both individuals and teams using AI reported significant decreases in negative emotions ( 0.233 and  0.235 standard deviations respectively, p < 0.05).” |
| e22_2 | supporting | Table 6, col Negative emotions, row Team + AI | Regression (Column 2) |  | 0.166 |  |  |  |  | 530 | -0.221* | -0.221 | regression_coefficient | SDs | 0.116 |  |  | * |  |  | p. 14 ✓ “Team + AI -0.221*” |  |
| e22_3 | supporting | Table 6, col Negative emotions, row Team + AI | Regression with controls (Column 3) |  | 0.068 |  |  |  |  | 530 | -0.157 | -0.157 | regression_coefficient | SDs | 0.138 |  |  |  |  |  | p. 14 ✓ “Team + AI -0.157” |  |

*Why e22_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e23 — In t1, arm2 versus arm1 on o_idea_qual.

*No estimate mapped.*

### e24 — In t1, arm3 versus arm1 on o_idea_qual.

*No estimate mapped.*

### e25 — In t1, arm4 versus arm1 on o_idea_qual.

*No estimate mapped.*

### e26 — In t1, arm2 versus arm1 on o_prob_best.

*No estimate mapped.*

### e27 — In t1, arm3 versus arm1 on o_prob_best.

*No estimate mapped.*

### e28 — In t1, arm4 versus arm1 on o_prob_best.

*No estimate mapped.*

### e29 — In t1, arm2 versus arm1 on o_gap.

*No estimate mapped.*

### e30 — In t1, arm3 versus arm1 on o_gap.

*No estimate mapped.*

### e31 — In t1, arm4 versus arm1 on o_gap.

*No estimate mapped.*

### e32 — In t1, arm2 versus arm1 on o_top10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e32_1 | main | Table 9, col Top quality, row Team No AI | Regression (Column 1) |  | 0.058 |  |  |  |  | 550 | 0.037 | 0.037 | regression_coefficient | Probability | 0.033 |  |  |  |  |  | p. 17 ✓ “Team No AI 0.037” |  |
| e32_2 | supporting | Table 9, col Top quality, row Team No AI | Regression (Column 2) |  | -0.04 |  |  |  |  | 550 | 0.045+ | 0.045 | regression_coefficient | Probability | 0.034 |  |  | + |  |  | p. 17 ✓ “Team No AI 0.045+” |  |
| e32_3 | supporting | Table 9, col Top quality, row Team No AI | Regression with controls (Column 3) |  | 0.025 |  |  |  |  | 550 | 0.054+ | 0.054 | regression_coefficient | Probability | 0.041 |  |  | + |  |  | p. 17 ✓ “Team No AI 0.054+” |  |

*Why e32_1 is the main estimate:* First column of the main table reporting this outcome.

### e33 — In t1, arm3 versus arm1 on o_top10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e33_1 | main | Table 9, col Top quality, row Individual + AI | Regression (Column 1) |  | 0.058 |  |  |  |  | 550 | 0.019 | 0.019 | regression_coefficient | Probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI 0.019” |  |
| e33_2 | supporting | Table 9, col Top quality, row Individual + AI | Regression (Column 2) |  | -0.04 |  |  |  |  | 550 | 0.029 | 0.029 | regression_coefficient | Probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI 0.029” |  |
| e33_3 | supporting | Table 9, col Top quality, row Individual + AI | Regression with controls (Column 3) |  | 0.025 |  |  |  |  | 550 | 0.030 | 0.03 | regression_coefficient | Probability | 0.029 |  |  |  |  |  | p. 17 ✓ “Individual + AI 0.030” |  |

*Why e33_1 is the main estimate:* First column of the main table reporting this outcome.

### e34 — In t1, arm4 versus arm1 on o_top10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e34_1 | main | Table 9, col Top quality, row Team + AI | Regression (Column 1) |  | 0.058 |  |  |  |  | 550 | 0.092** | 0.092 | regression_coefficient | Probability | 0.037 |  |  | ** |  |  | p. 17 ✓ “Team + AI 0.092**” | p. 17 ✓ “teams with AI were 9.2 percentage points more likely to produce solutions in the top decile compared with the control mean of 5.8%” |
| e34_2 | supporting | Table 9, col Top quality, row Team + AI | Regression (Column 2) |  | -0.04 |  |  |  |  | 550 | 0.098** | 0.098 | regression_coefficient | Probability | 0.038 |  |  | ** |  |  | p. 17 ✓ “Team + AI 0.098**” |  |
| e34_3 | supporting | Table 9, col Top quality, row Team + AI | Regression with controls (Column 3) |  | 0.025 |  |  |  |  | 550 | 0.112** | 0.112 | regression_coefficient | Probability | 0.045 |  |  | ** |  |  | p. 17 ✓ “Team + AI 0.112**” |  |
| e34_4 | supporting | text | Ratio derived in text |  |  |  |  |  |  |  | 3 | 3.0 | ratio | ratio |  |  |  |  |  |  | p. 17 ✓ “which corresponds to roughly three times more chances of being in the top decile of solutions.” |  |

*Why e34_1 is the main estimate:* Quoted in the text as the primary result for this comparison.

### e35 — In t1, arm4 versus arm2 on o_top10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e35_1 | main | Table 9, col Top quality, row Team + AI - Team No AI | Difference in coefficients (Column 1) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.19 | p = 0.190 |  |  | p. 17 ✓ “Team + AI - Team No AI p = 0.190” |  |
| e35_2 | supporting | Table 9, col Top quality, row Team + AI - Team No AI | Difference in coefficients (Column 2) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.207 | p = 0.207 |  |  | p. 17 ✓ “Team + AI - Team No AI p = 0.207” |  |
| e35_3 | supporting | Table 9, col Top quality, row Team + AI - Team No AI | Difference in coefficients with controls (Column 3) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.175 | p = 0.175 |  |  | p. 17 ✓ “Team + AI - Team No AI p = 0.175” |  |

*Why e35_1 is the main estimate:* First column of the main table.

### e36 — In t1, arm4 versus arm3 on o_top10.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e36_1 | main | Table 9, col Top quality, row Team + AI - Individual + AI | Difference in coefficients (Column 1) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.061 | p = 0.061 |  |  | p. 17 ✓ “Team + AI - Individual + AI p = 0.061” |  |
| e36_2 | supporting | Table 9, col Top quality, row Team + AI - Individual + AI | Difference in coefficients (Column 2) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.077 | p = 0.077 |  |  | p. 17 ✓ “Team + AI - Individual + AI p = 0.077” |  |
| e36_3 | supporting | Table 9, col Top quality, row Team + AI - Individual + AI | Difference in coefficients with controls (Column 3) |  |  |  |  |  |  | 550 |  |  | regression_coefficient | Probability |  |  | 0.069 | p = 0.069 |  |  | p. 17 ✓ “Team + AI � Individual + AI p � 0:061” |  |

*Why e36_1 is the main estimate:* First column of the main table.

### e37 — In t1, arm2 versus arm1 on o_exp.

*No estimate mapped.*

### e38 — In t1, arm3 versus arm1 on o_exp.

*No estimate mapped.*

### e39 — In t1, arm4 versus arm1 on o_exp.

*No estimate mapped.*

### e40 — In t1, arm4 versus arm2 on o_tech.

*No estimate mapped.*

### e41 — In t1, arm2 versus arm1 on o_nov.

*No estimate mapped.*

### e42 — In t1, arm3 versus arm1 on o_nov.

*No estimate mapped.*

### e43 — In t1, arm4 versus arm1 on o_nov.

*No estimate mapped.*

### e44 — In t1, arm2 versus arm1 on o_feas.

*No estimate mapped.*

### e45 — In t1, arm3 versus arm1 on o_feas.

*No estimate mapped.*

### e46 — In t1, arm4 versus arm1 on o_feas.

*No estimate mapped.*

### e47 — In t1, arm2 versus arm1 on o_imp.

*No estimate mapped.*

### e48 — In t1, arm3 versus arm1 on o_imp.

*No estimate mapped.*

### e49 — In t1, arm4 versus arm1 on o_imp.

*No estimate mapped.*

### e50 — In t1, arm2 versus arm1 on o_biz.

*No estimate mapped.*

### e51 — In t1, arm3 versus arm1 on o_biz.

*No estimate mapped.*

### e52 — In t1, arm4 versus arm1 on o_biz.

*No estimate mapped.*

### Estimands without a number

- e5: Figure 3 plots distributions but prints no numeric effect sizes, and the text does not state the number.
- e15: Figure 5 plots distributions but prints no numbers.
- e16: Figure 5 plots distributions but prints no numbers.
- e23: Figure 8 has bar charts but prints no numeric effect sizes, and the text does not state the effect size.
- e24: Figure 8 has bar charts but prints no numeric effect sizes, and the text does not state the effect size.
- e25: Figure 8 has bar charts but prints no numeric effect sizes, and the text does not state the effect size.
- e26: Figure 8 plots bars without printed numbers. The text gives an isolated treatment mean without a reference mean.
- e27: Figure 8 plots bars without printed numbers. The text states an isolated treatment mean pooled across AI conditions.
- e28: Figure 8 plots bars without printed numbers. The text states an isolated treatment mean pooled across AI conditions.
- e29: Figure 8 plots bars without numbers.
- e30: Figure 8 plots bars without numbers.
- e31: Figure 8 plots bars without numbers.
- e37: Figure 10 contains bars without numerical labels.
- e38: Figure 10 contains bars without numerical labels, and the text pools this arm with another.
- e39: Figure 10 contains bars without numerical labels, and the text pools this arm with another.
- e40: Figure 11 plots distributions but prints no effect numbers.
- e41: The text states that Novelty closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e42: The text states that Novelty closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e43: The text states that Novelty closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e44: The text states that no significant differences emerge for Feasibility but prints no numbers for this specific estimate.
- e45: The text states that no significant differences emerge for Feasibility but prints no numbers for this specific estimate.
- e46: The text states that no significant differences emerge for Feasibility but prints no numbers for this specific estimate.
- e47: The text states that Impact closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e48: The text states that Impact closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e49: The text states that Impact closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e50: The text states that Business Potential closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e51: The text states that Business Potential closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.
- e52: The text states that Business Potential closely mirrors the patterns for overall Quality but prints no numbers for this specific estimate.

### Effect estimates in the exhibits that belong to no estimand

- text, page 15: Mean probability of selecting the highest-quality idea for arm2
- text, page 17: Effect on expected quality for the pooled AI conditions (arm3 and arm4) vs arm1
- text, page 18: Bimodality coefficient of the solution technicality distribution for arm2
- text, page 19: Bimodality coefficient of the solution technicality distribution for arm4
- Table 7, all rows and columns: Moderation of positive emotion change by expectation of AI use
- Table 8, all rows and columns: Moderation of negative emotion change by expectation of AI use

*Pass c was asked in 2 request(s) of 40, 12 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 3 ✓) |
| research_design | "field_rct" (p. 3 ✓) |
| identification_strategy | "random_assignment" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "other" [proposed: solution generated] (p. 9 ✓) |
| data_source | ["experimental_data"] (p. 7 ✓) |
| period_start_year | 2024 (p. 7 ✓) |
| period_start_month | 5 |
| period_end_year | 2024 (p. 7 ✓) |
| period_end_month | 7 |
| sample_size | 791 (p. 8 ✓) |
| preregistered | "yes" (p. 7 ✓) |
| preregistration_id | "AEARCTR-0013603" (p. 23 ✓) |
| also_reported_in | null |
| incentivized | "yes" (p. 9 ✓) |
| focus_topic | "substitute_complement" (p. 3 ✓) |
| focus_topic_secondary | ["productivity"] (p. 3 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | "" |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "New Product Development Task" |
| task_label | "thinking_creatively" (p. 9 ✓) |
| soc_major_group | "13" (p. 8 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 8 ✓) |
| task_notes | "Task consisted of idea generation, selection, and development." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Individual No AI" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 8 ✓) |
| sample_population | "P&G’s commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Europe", "Americas"] (p. 8 ✓) |
| n_arm | 154 (p. 8 ✓) |
| arm_description | "An individual working alone without GenAI assistance." (p. 8 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Team No AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "P&G’s commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Europe", "Americas"] (p. 8 ✓) |
| n_arm | 230 (p. 8 ✓) |
| arm_description | "A team of two humans (one R&D, one commercial) working without GenAI assistance." (p. 8 ✓) |
| arm_notes | "" |
| ai_model | null |
| ai_role | "none" (p. 8 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Individual + AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "P&G’s commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Europe", "Americas"] (p. 8 ✓) |
| n_arm | 155 (p. 8 ✓) |
| arm_description | "An individual working alone with access to a GenAI tool (GPT-4) after a one-hour training session." (p. 8 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4 and accessed through Microsoft Azure" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 23 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Team + AI" |
| is_baseline | false |
| control_type | null (p. 8 ✓) |
| sample_population | "P&G’s commercial and R&D functions" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "non_representative_sample" (p. 8 ✓) |
| countries | ["Europe", "Americas"] (p. 8 ✓) |
| n_arm | 252 (p. 8 ✓) |
| arm_description | "A team of two humans (one R&D, one commercial) working with access to a GenAI tool (GPT-4) after a one-hour training session." (p. 8 ✓) |
| arm_notes | "" |
| ai_model | "GPT-4 and accessed through Microsoft Azure" (p. 9 ✓) |
| ai_role | "open_ended_assistance" (p. 9 ✓) |
| ai_use_required | "optional" (p. 23 ✓) |
| is_agentic | false (p. 9 ✓) |
| ai_measure | "experimental_access" (p. 9 ✓) |

## The assembled record and its checks

1 task(s), 4 arm(s), 87 result row(s) (10 reference-arm rows, 34 marked main). Quotes found: 231/231.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Solution Quality (Standardized) | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 2, col Quality, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | full sample |  | main | ✓ |  |  |  | 0.245** | 0.12 | ** | Table 2, col Quality, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.262** | 0.122 | ** | Table 2, col Quality, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.307** | 0.131 | ** | Table 2, col Quality, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 6.3 |  |  | text |
| T1 | T2 | C | Solution Quality (Standardized) | full sample |  | main | ✓ |  |  |  | 0.373*** | 0.106 | *** | Table 2, col Quality, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.386*** | 0.108 | *** | Table 2, col Quality, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.370*** | 0.107 | *** | Table 2, col Quality, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 9.6 |  |  | text |
| T1 | T3 | C | Solution Quality (Standardized) | full sample |  | main | ✓ |  |  |  | 0.392*** | 0.122 | *** | Table 2, col Quality, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.404*** | 0.123 | *** | Table 2, col Quality, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 0.463*** | 0.139 | *** | Table 2, col Quality, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  | 10.2 |  |  | text |
| T1 | T1 |  | Solution Quality (Standardized) | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 2, col Quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Solution Quality (Standardized) | full sample |  | main | ✓ |  |  |  |  |  | 0.242 | Table 2, col Quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  |  |  | 0.254 | Table 2, col Quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Solution Quality (Standardized) | full sample |  | supporting |  |  |  |  |  |  | 0.216 | Table 2, col Quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Solution Quality (Standardized) | full sample |  | robustness |  |  |  |  | 0.15 |  |  | text |
| T1 | C |  | Solution Length | full sample |  | reference | ✓ |  | 381.422 |  |  |  |  | Table 3, col Length, row Team No AI |
| T1 | T1 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 30.456 | 27.419 |  | Table 3, col Length, row Team No AI |
| T1 | T1 | C | Solution Length | full sample |  | supporting |  |  |  |  | 56.746* | 30.865 | * | Table 3, col Length, row Team No AI |
| T1 | T1 | C | Solution Length | full sample |  | supporting |  |  |  |  | 57.184+ | 38.673 | + | Table 3, col Length, row Team No AI |
| T1 | T2 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 504.507*** | 42.963 | *** | Table 3, col Length, row Individual + AI |
| T1 | T2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 511.568*** | 45.206 | *** | Table 3, col Length, row Individual + AI |
| T1 | T2 | C | Solution Length | full sample |  | supporting |  |  |  |  | 503.833*** | 45.081 | *** | Table 3, col Length, row Individual + AI |
| T1 | T3 | C | Solution Length | full sample |  | main | ✓ |  |  |  | 543.745*** | 42.328 | *** | Table 3, col Length, row Team + AI |
| T1 | T3 | C | Solution Length | full sample |  | supporting |  |  |  |  | 556.997*** | 43.737 | *** | Table 3, col Length, row Team + AI |
| T1 | T3 | C | Solution Length | full sample |  | supporting |  |  |  |  | 551.578*** | 51.989 | *** | Table 3, col Length, row Team + AI |
| T1 | C |  | Solution Quality (Standardized) | Noncore jobs |  | reference | ✓ |  | -0.009 |  |  |  |  | Table 4, col Noncore jobs Model 1, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Noncore jobs |  | main | ✓ |  |  |  | 0.023 | 0.228 |  | Table 4, col Noncore jobs Model 1, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | 0.026 | 0.24 |  | Table 4, col Noncore jobs Model 2, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | -0.132 | 0.248 |  | Table 4, col Noncore jobs Model 3, row Team No AI |
| T1 | T2 | C | Solution Quality (Standardized) | Noncore jobs |  | main | ✓ |  |  |  | 0.324** | 0.149 | ** | Table 4, col Noncore jobs Model 1, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | 0.356** | 0.151 | ** | Table 4, col Noncore jobs Model 2, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | 0.360** | 0.156 | ** | Table 4, col Noncore jobs Model 3, row Individual + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Noncore jobs |  | main | ✓ |  |  |  | 0.330+ | 0.213 | + | Table 4, col Noncore jobs Model 1, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | 0.299+ | 0.212 | + | Table 4, col Noncore jobs Model 2, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Noncore jobs |  | supporting |  |  |  |  | 0.203 | 0.253 |  | Table 4, col Noncore jobs Model 3, row Team + AI |
| T1 | C |  | Solution Quality (Standardized) | Core jobs |  | reference | ✓ |  | 0.01 |  |  |  |  | Table 4, col Core jobs Model 1, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Core jobs |  | main | ✓ |  |  |  | 0.309** | 0.152 | ** | Table 4, col Core jobs Model 1, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.328** | 0.151 | ** | Table 4, col Core jobs Model 2, row Team No AI |
| T1 | T1 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.377** | 0.165 | ** | Table 4, col Core jobs Model 3, row Team No AI |
| T1 | T2 | C | Solution Quality (Standardized) | Core jobs |  | main | ✓ |  |  |  | 0.433*** | 0.152 | *** | Table 4, col Core jobs Model 1, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.457*** | 0.15 | *** | Table 4, col Core jobs Model 2, row Individual + AI |
| T1 | T2 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.457*** | 0.153 | *** | Table 4, col Core jobs Model 3, row Individual + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Core jobs |  | main | ✓ |  |  |  | 0.397** | 0.157 | ** | Table 4, col Core jobs Model 1, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.386** | 0.157 | ** | Table 4, col Core jobs Model 2, row Team + AI |
| T1 | T3 | C | Solution Quality (Standardized) | Core jobs |  | supporting |  |  |  |  | 0.455** | 0.179 | ** | Table 4, col Core jobs Model 3, row Team + AI |
| T1 | C |  | Positive Emotions | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 5, col Positive emotions, row Team No AI |
| T1 | T1 | C | Positive Emotions | full sample |  | main | ✓ |  |  |  | 0.269** | 0.124 | ** | Table 5, col Positive emotions, row Team No AI |
| T1 | T1 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.254** | 0.126 | ** | Table 5, col Positive emotions, row Team No AI |
| T1 | T1 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.257* | 0.137 | * | Table 5, col Positive emotions, row Team No AI |
| T1 | T2 | C | Positive Emotions | full sample |  | main | ✓ |  |  |  | 0.457*** | 0.107 | *** | Table 5, col Positive emotions, row Individual + AI |
| T1 | T2 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.475*** | 0.106 | *** | Table 5, col Positive emotions, row Individual + AI |
| T1 | T2 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.485*** | 0.106 | *** | Table 5, col Positive emotions, row Individual + AI |
| T1 | T3 | C | Positive Emotions | full sample |  | main | ✓ |  |  |  | 0.635*** | 0.131 | *** | Table 5, col Positive emotions, row Team + AI |
| T1 | T3 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.635*** | 0.129 | *** | Table 5, col Positive emotions, row Team + AI |
| T1 | T3 | C | Positive Emotions | full sample |  | supporting |  |  |  |  | 0.666*** | 0.153 | *** | Table 5, col Positive emotions, row Team + AI |
| T1 | C |  | Negative Emotions | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | Table 6, col Negative emotions, row Team No AI |
| T1 | T1 | C | Negative Emotions | full sample |  | main | ✓ |  |  |  | -0.136 | 0.124 |  | Table 6, col Negative emotions, row Team No AI |
| T1 | T1 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.094 | 0.121 |  | Table 6, col Negative emotions, row Team No AI |
| T1 | T1 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.006 | 0.141 |  | Table 6, col Negative emotions, row Team No AI |
| T1 | T2 | C | Negative Emotions | full sample |  | main | ✓ |  |  |  | -0.233** | 0.117 | ** | Table 6, col Negative emotions, row Individual + AI |
| T1 | T2 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.247** | 0.116 | ** | Table 6, col Negative emotions, row Individual + AI |
| T1 | T2 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.263** | 0.117 | ** | Table 6, col Negative emotions, row Individual + AI |
| T1 | T3 | C | Negative Emotions | full sample |  | main | ✓ |  |  |  | -0.235** | 0.118 | ** | Table 6, col Negative emotions, row Team + AI |
| T1 | T3 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.221* | 0.116 | * | Table 6, col Negative emotions, row Team + AI |
| T1 | T3 | C | Negative Emotions | full sample |  | supporting |  |  |  |  | -0.157 | 0.138 |  | Table 6, col Negative emotions, row Team + AI |
| T1 | C |  | Probability of Being Rated Top 10% of Quality Scores | full sample |  | reference | ✓ |  | 0.058 |  |  |  |  | Table 9, col Top quality, row Team No AI |
| T1 | T1 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | main | ✓ |  |  |  | 0.037 | 0.033 |  | Table 9, col Top quality, row Team No AI |
| T1 | T1 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.045+ | 0.034 | + | Table 9, col Top quality, row Team No AI |
| T1 | T1 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.054+ | 0.041 | + | Table 9, col Top quality, row Team No AI |
| T1 | T2 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | main | ✓ |  |  |  | 0.019 | 0.029 |  | Table 9, col Top quality, row Individual + AI |
| T1 | T2 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.029 | 0.029 |  | Table 9, col Top quality, row Individual + AI |
| T1 | T2 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.030 | 0.029 |  | Table 9, col Top quality, row Individual + AI |
| T1 | T3 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | main | ✓ |  |  |  | 0.092** | 0.037 | ** | Table 9, col Top quality, row Team + AI |
| T1 | T3 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.098** | 0.038 | ** | Table 9, col Top quality, row Team + AI |
| T1 | T3 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 0.112** | 0.045 | ** | Table 9, col Top quality, row Team + AI |
| T1 | T3 | C | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  | 3 |  |  | text |
| T1 | T1 |  | Probability of Being Rated Top 10% of Quality Scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Top quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | main | ✓ |  |  |  |  |  | 0.19 | Table 9, col Top quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  |  |  | 0.207 | Table 9, col Top quality, row Team + AI - Team No AI |
| T1 | T3 | T1 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  |  |  | 0.175 | Table 9, col Top quality, row Team + AI - Team No AI |
| T1 | T2 |  | Probability of Being Rated Top 10% of Quality Scores | full sample |  | reference | ✓ |  |  |  |  |  |  | Table 9, col Top quality, row Team + AI - Individual + AI |
| T1 | T3 | T2 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | main | ✓ |  |  |  |  |  | 0.061 | Table 9, col Top quality, row Team + AI - Individual + AI |
| T1 | T3 | T2 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  |  |  | 0.077 | Table 9, col Top quality, row Team + AI - Individual + AI |
| T1 | T3 | T2 | Probability of Being Rated Top 10% of Quality Scores | full sample |  | supporting |  |  |  |  |  |  | 0.069 | Table 9, col Top quality, row Team + AI - Individual + AI |

### Checks: 66 failing, 283 warnings

- **fail** `tasks[0].arms[3].n_arm` number_not_in_quote: n_arm = 252 does not appear in its quote
- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 381.422 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = -0.009 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.01 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 0.0 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.058 does not appear in its quote
- **fail** `tasks[0].results[78].effect:effect_value` number_not_in_quote: effect_value = 3.0 does not appear in its quote
- **fail** `tasks[0].results[86].effect:p_value` number_not_in_quote: p_value = 0.069 does not appear in its quote
- **fail** `estimates[e1_2]` source_cell_mismatch: effect 0.262 is not printed in the cited cell “0.245**” (Table 2, row “Team No AI”, column “Quality”)
- **fail** `estimates[e1_3]` source_cell_mismatch: effect 0.307 is not printed in the cited cell “0.245**” (Table 2, row “Team No AI”, column “Quality”)
- **fail** `estimates[e2_2]` source_cell_mismatch: effect 0.386 is not printed in the cited cell “0.373***” (Table 2, row “Individual + AI”, column “Quality”)
- **fail** `estimates[e2_3]` source_cell_mismatch: effect 0.37 is not printed in the cited cell “0.373***” (Table 2, row “Individual + AI”, column “Quality”)
- **fail** `estimates[e3_2]` source_cell_mismatch: effect 0.404 is not printed in the cited cell “0.392***” (Table 2, row “Team + AI”, column “Quality”)
- **fail** `estimates[e3_3]` source_cell_mismatch: effect 0.463 is not printed in the cited cell “0.392***” (Table 2, row “Team + AI”, column “Quality”)
- **fail** `estimates[e6_2]` source_cell_mismatch: effect 56.746 is not printed in the cited cell “30.456” (Table 3, row “Team No AI”, column “Length”)
- **fail** `estimates[e6_3]` source_cell_mismatch: effect 57.184 is not printed in the cited cell “30.456” (Table 3, row “Team No AI”, column “Length”)
- **fail** `estimates[e7_2]` source_cell_mismatch: effect 511.568 is not printed in the cited cell “504.507***” (Table 3, row “Individual + AI”, column “Length”)
- **fail** `estimates[e7_3]` source_cell_mismatch: effect 503.833 is not printed in the cited cell “504.507***” (Table 3, row “Individual + AI”, column “Length”)
- **fail** `estimates[e8_2]` source_cell_mismatch: effect 556.997 is not printed in the cited cell “543.745***” (Table 3, row “Team + AI”, column “Length”)
- **fail** `estimates[e8_3]` source_cell_mismatch: effect 551.578 is not printed in the cited cell “543.745***” (Table 3, row “Team + AI”, column “Length”)
- **fail** `estimates[e17_2]` source_cell_mismatch: effect 0.254 is not printed in the cited cell “0.269**” (Table 5, row “Team No AI”, column “Positive emotions”)
- **fail** `estimates[e17_3]` source_cell_mismatch: effect 0.257 is not printed in the cited cell “0.269**” (Table 5, row “Team No AI”, column “Positive emotions”)
- **fail** `estimates[e18_2]` source_cell_mismatch: effect 0.475 is not printed in the cited cell “0.457***” (Table 5, row “Individual + AI”, column “Positive emotions”)
- **fail** `estimates[e18_3]` source_cell_mismatch: effect 0.485 is not printed in the cited cell “0.457***” (Table 5, row “Individual + AI”, column “Positive emotions”)
- **fail** `estimates[e19_3]` source_cell_mismatch: effect 0.666 is not printed in the cited cell “0.635***” (Table 5, row “Team + AI”, column “Positive emotions”)
- **fail** `estimates[e20_2]` source_cell_mismatch: effect -0.094 is not printed in the cited cell “-0.136” (Table 6, row “Team No AI”, column “Negative emotions”)
- **fail** `estimates[e20_3]` source_cell_mismatch: effect -0.006 is not printed in the cited cell “-0.136” (Table 6, row “Team No AI”, column “Negative emotions”)
- **fail** `estimates[e21_2]` source_cell_mismatch: effect -0.247 is not printed in the cited cell “-0.233**” (Table 6, row “Individual + AI”, column “Negative emotions”)
- **fail** `estimates[e21_3]` source_cell_mismatch: effect -0.263 is not printed in the cited cell “-0.233**” (Table 6, row “Individual + AI”, column “Negative emotions”)
- **fail** `estimates[e22_2]` source_cell_mismatch: effect -0.221 is not printed in the cited cell “-0.235**” (Table 6, row “Team + AI”, column “Negative emotions”)
- **fail** `estimates[e22_3]` source_cell_mismatch: effect -0.157 is not printed in the cited cell “-0.235**” (Table 6, row “Team + AI”, column “Negative emotions”)
- **fail** `estimates[e32_2]` source_cell_mismatch: effect 0.045 is not printed in the cited cell “0.037” (Table 9, row “Team No AI”, column “Top quality”)
- **fail** `estimates[e32_3]` source_cell_mismatch: effect 0.054 is not printed in the cited cell “0.037” (Table 9, row “Team No AI”, column “Top quality”)
- **fail** `estimates[e33_2]` source_cell_mismatch: effect 0.029 is not printed in the cited cell “0.019” (Table 9, row “Individual + AI”, column “Top quality”)
- **fail** `estimates[e33_3]` source_cell_mismatch: effect 0.03 is not printed in the cited cell “0.019” (Table 9, row “Individual + AI”, column “Top quality”)
- **fail** `estimates[e34_2]` source_cell_mismatch: effect 0.098 is not printed in the cited cell “0.092**” (Table 9, row “Team + AI”, column “Top quality”)
- **fail** `estimates[e34_3]` source_cell_mismatch: effect 0.112 is not printed in the cited cell “0.092**” (Table 9, row “Team + AI”, column “Top quality”)
- **fail** `estimates[e1_2]` se_differs_from_table: se 0.122 but the table prints “(0.120)”
- **fail** `estimates[e1_3]` se_differs_from_table: se 0.131 but the table prints “(0.120)”
- **fail** `estimates[e2_2]` se_differs_from_table: se 0.108 but the table prints “(0.106)”
- **fail** `estimates[e2_3]` se_differs_from_table: se 0.107 but the table prints “(0.106)”
- **fail** `estimates[e3_2]` se_differs_from_table: se 0.123 but the table prints “(0.122)”
- **fail** `estimates[e3_3]` se_differs_from_table: se 0.139 but the table prints “(0.122)”
- **fail** `estimates[e6_2]` se_differs_from_table: se 30.865 but the table prints “(27.419)”
- **fail** `estimates[e6_3]` se_differs_from_table: se 38.673 but the table prints “(27.419)”
- **fail** `estimates[e7_2]` se_differs_from_table: se 45.206 but the table prints “(42.963)”
- **fail** `estimates[e7_3]` se_differs_from_table: se 45.081 but the table prints “(42.963)”
- **fail** `estimates[e8_2]` se_differs_from_table: se 43.737 but the table prints “(42.328)”
- **fail** `estimates[e8_3]` se_differs_from_table: se 51.989 but the table prints “(42.328)”
- **fail** `estimates[e17_2]` se_differs_from_table: se 0.126 but the table prints “(0.124)”
- **fail** `estimates[e17_3]` se_differs_from_table: se 0.137 but the table prints “(0.124)”
- **fail** `estimates[e18_2]` se_differs_from_table: se 0.106 but the table prints “(0.107)”
- **fail** `estimates[e18_3]` se_differs_from_table: se 0.106 but the table prints “(0.107)”
- **fail** `estimates[e19_2]` se_differs_from_table: se 0.129 but the table prints “(0.131)”
- **fail** `estimates[e19_3]` se_differs_from_table: se 0.153 but the table prints “(0.131)”
- **fail** `estimates[e20_2]` se_differs_from_table: se 0.121 but the table prints “(0.124)”
- **fail** `estimates[e20_3]` se_differs_from_table: se 0.141 but the table prints “(0.124)”
- **fail** `estimates[e21_2]` se_differs_from_table: se 0.116 but the table prints “(0.117)”
- **fail** `estimates[e22_2]` se_differs_from_table: se 0.116 but the table prints “(0.118)”
- **fail** `estimates[e22_3]` se_differs_from_table: se 0.138 but the table prints “(0.118)”
- **fail** `estimates[e32_2]` se_differs_from_table: se 0.034 but the table prints “(0.033)”
- **fail** `estimates[e32_3]` se_differs_from_table: se 0.041 but the table prints “(0.033)”
- **fail** `estimates[e34_2]` se_differs_from_table: se 0.038 but the table prints “(0.037)”
- **fail** `estimates[e34_3]` se_differs_from_table: se 0.045 but the table prints “(0.037)”
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.131 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.106 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.108 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.107 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.122 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.123 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.139 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 27.419 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:se` number_on_page_not_in_quote: se = 30.865 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 38.673 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 42.963 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 45.206 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].effect:se` number_on_page_not_in_quote: se = 45.081 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 42.328 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 43.737 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 550 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 51.989 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.228 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].effect:se` number_on_page_not_in_quote: se = 0.24 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.248 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.149 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.151 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:se` number_on_page_not_in_quote: se = 0.156 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.213 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.212 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 218 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.253 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.152 is on the cited page but not in the quote
- **warn** `tasks[0].results[40].effect:n_obs` number_on_page_not_in_quote: n_obs = 332 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 4 of 4; outcomes 15 of 15
- estimands: 52 in both runs, 0 only here, 0 only in r2
- estimates: 77 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 32/32
- design cells over 0 runs and the primary: 48 agree, 2 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic`: 'substitute_complement' by 2 of 3 readings; also productivity (1)
- `study.focus_topic_secondary`: ('productivity',) by 2 of 3 readings; also () (1)
