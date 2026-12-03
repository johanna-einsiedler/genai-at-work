# Split extraction, a trial — Generative AI Boosts Productivity Across the Expertise Ladder (ndd27294c163)

Four passes run 2026-12-03 05:35 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 529,711 input and 119,794 output tokens, about $2.50. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | AI Replication Games Assignment | A seven-hour assignment where participants attempt to computationally reproduce a key result, find coding errors in the authors' code, propose two robustness checks, and write a referee report evaluating the assigned published study. | 286 participants across economics, management, political science and psychology, including undergraduates, graduate students, and professors or researchers. | p. 5 ✓ “Each participant received the article and its replication materials and worked individually for up to seven hours.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Human-only | Participants worked on the assignment using ordinary research materials and statistical software without access to generative AI. | 140 analyzed human-only respondents | 140 | p. 5 ✓ “The analysis includes 286 participants: 146 in the AI-assisted group and 140 in the human-only group.” | p. 5 ✓ “Human-only participants had access to the same ordinary research materials, documentation, and statistical software but pledged not to use generative AI.” |
| T1 | T1 |  |  | AI-assisted | Participants worked on the assignment with provisioned ChatGPT Plus access and could decide when and how to use generative AI alongside other tools. | 146 AI-assisted participants | 146 | p. 5 ✓ “The analysis includes 286 participants: 146 in the AI-assisted group and 140 in the human-only group.” | p. 5 ✓ “The AI-assisted group received ChatGPT Plus access and could also use other generative AI tools.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Computational reproducibility | percentage points | up | performance | pass_rate | productivity_quality | output | Self-reported indicator of whether the participant's output matched the designated numerical result or figure from the assigned article. | p. 6 ✓ “They reported whether their output matched the designated numerical result or figure.” |
| o2 | Accepted minor errors | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | The number of accepted minor coding errors or data irregularities identified by each participant, verified by four reviewers. | p. 7 ✓ “Four reviewers (lead authors: JPAp, DVa, DMi and LFi) classified accepted errors as minor or major according to their potential importance for the study's results.” |
| o3 | Accepted major errors | count | up | performance | output_count | productivity_time (from the kind; the model said productivity_quality) | output | The number of accepted major coding errors or data irregularities identified by each participant, verified by four reviewers. | p. 7 ✓ “A major error was one judged capable of affecting the sign, statistical significance, or substantive interpretation of a result.” |
| o4 | Two expert-approved robustness checks | percentage points | up | performance | pass_rate | productivity_quality | output | An indicator for whether the participant proposed at least two robustness checks that satisfied all four criteria as judged by designated expert graders. | p. 7 ✓ “An approved proposal had to satisfy all four criteria: a clear motivation, a test not already performed in the paper, feasible implementation, and relevance to the empirical strategy.” |
| o5 | Two approved robustness checks with numerical results | percentage points | up | performance | pass_rate | productivity_quality | output | An indicator for whether the participant produced two approved proposals that both included numerical results. | p. 7 ✓ “We record whether participants produced two approved proposals and whether both included numerical results.” |
| o6 | Appropriate referee report | percentage points | up | performance | pass_rate | productivity_quality | output | An indicator for whether every component of the referee report received a score of at least three from the expert grader. | p. 7 ✓ “an indicator for whether every component received a score of at least three, which we call an appropriate report.” |
| o7 | Overall referee report score | 0-5 scale | up | performance | rating | productivity_quality | output | An overall score from zero to five assigned by designated expert graders. | p. 7 ✓ “The same twenty designated expert graders assigned each report an overall score from zero to five” |
| o8 | Time to reproduction | minutes | down | performance | duration | productivity_time | worker | Elapsed minutes to successfully reproduce the assigned result, capped at 420 minutes for non-completion. | p. 7 ✓ “We summarize timing by using the recorded milestone time for participants who reach it and 420 minutes for those who do not.” |
| o9 | Time to first verified error | minutes | down | performance | duration | productivity_time | worker | Elapsed minutes to find the first accepted error of either severity, capped at 420 minutes for non-discovery. | p. 14 ✓ “We examine the first accepted error of either severity and the first accepted major error separately.” |
| o10 | Time to first verified major error | minutes | down | performance | duration | productivity_time | worker | Elapsed minutes to find the first accepted major error, capped at 420 minutes for non-discovery. | p. 14 ✓ “Restricted time equals the observed milestone time or 420 minutes for a non-event.” |
| o11 | Enjoyment of the event overall | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “AI-assisted participants reported greater enjoyment of the event and each task, and rated their expected performance more highly.” |
| o12 | Enjoyment of coding | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “Coding and proposing robustness checks showed the largest enjoyment differences, about 20 points each on a 0-100 scale.” |
| o13 | Enjoyment of proposing checks | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “These responses cover the four spring events and complement the measured output gains: participants accomplished more and experienced the work more positively” |
| o14 | Enjoyment of writing the report | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| o15 | Expected performance on reproduction | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “AI-assisted participants reported greater enjoyment of the event and each task, and rated their expected performance more highly.” |
| o16 | Expected performance on finding errors | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “These responses cover the four spring events and complement the measured output gains: participants accomplished more and experienced the work more positively” |
| o17 | Expected performance on proposing checks | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| o18 | Expected performance on writing the report | 0-100 scale | up | subjective |  | secondary_outcome | worker | Measured via a post-event exit survey on a 0-100 scale. | p. 11 ✓ “AI-assisted participants reported greater enjoyment of the event and each task, and rated their expected performance more highly.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e2 | T1 | T1 vs C | o1 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e3 | T1 | T1 vs C | o1 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e4 | T1 | T1 vs C | o1 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e5 | T1 | T1 vs C | o1 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e6 | T1 | T1 vs C | o1 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e7 | T1 | T1 vs C | o1 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e8 | T1 | T1 vs C | o1 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e9 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e10 | T1 | T1 vs C | o2 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e11 | T1 | T1 vs C | o2 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e12 | T1 | T1 vs C | o2 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e13 | T1 | T1 vs C | o2 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e14 | T1 | T1 vs C | o2 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e15 | T1 | T1 vs C | o2 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e16 | T1 | T1 vs C | o2 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e17 | T1 | T1 vs C | o2 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e18 | T1 | T1 vs C | o2 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e19 | T1 | T1 vs C | o3 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e20 | T1 | T1 vs C | o3 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e21 | T1 | T1 vs C | o3 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e22 | T1 | T1 vs C | o3 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e23 | T1 | T1 vs C | o3 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e24 | T1 | T1 vs C | o3 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e25 | T1 | T1 vs C | o3 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e26 | T1 | T1 vs C | o3 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e27 | T1 | T1 vs C | o3 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e28 | T1 | T1 vs C | o4 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e29 | T1 | T1 vs C | o4 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e30 | T1 | T1 vs C | o4 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e31 | T1 | T1 vs C | o4 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e32 | T1 | T1 vs C | o4 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e33 | T1 | T1 vs C | o4 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e34 | T1 | T1 vs C | o4 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e35 | T1 | T1 vs C | o4 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e36 | T1 | T1 vs C | o4 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e37 | T1 | T1 vs C | o5 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e38 | T1 | T1 vs C | o5 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e39 | T1 | T1 vs C | o5 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e40 | T1 | T1 vs C | o5 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e41 | T1 | T1 vs C | o5 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e42 | T1 | T1 vs C | o5 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e43 | T1 | T1 vs C | o5 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e44 | T1 | T1 vs C | o5 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e45 | T1 | T1 vs C | o5 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e46 | T1 | T1 vs C | o6 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e47 | T1 | T1 vs C | o6 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e48 | T1 | T1 vs C | o6 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e49 | T1 | T1 vs C | o6 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e50 | T1 | T1 vs C | o6 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e51 | T1 | T1 vs C | o6 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e52 | T1 | T1 vs C | o6 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e53 | T1 | T1 vs C | o6 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e54 | T1 | T1 vs C | o6 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e55 | T1 | T1 vs C | o7 | Within discipline |  | ai_vs_no_ai |  | Table 1, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Within discipline | p. 8 ✓ “Table 1: Vertical study: AI access and academic rank.” |
| e56 | T1 | T1 vs C | o7 | Undergraduates |  | ai_vs_no_ai |  | Table 1, Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Undergraduates | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e57 | T1 | T1 vs C | o7 | Graduate students |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate students | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e58 | T1 | T1 vs C | o7 | Professor/researcher |  | ai_vs_no_ai |  | Table S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Professor/researcher | p. 7 ✓ “Online Appendix Table S2 reports AI gains for each academic tier.” |
| e59 | T1 | T1 vs C | o7 | Graduate vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate vs undergraduate | p. 7 ✓ “Table 1, Panel B, compares graduate students and senior researchers separately with undergraduates, restricting attention to participants working within their own discipline.” |
| e60 | T1 | T1 vs C | o7 | Professor/researcher vs undergraduate |  | interaction |  | Table 1, Figure A3, Figure S1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Professor/researcher vs undergraduate | p. 7 ✓ “Each interaction measures whether AI changes the performance gap between the indicated group and undergraduates relative to the gap observed without AI.” |
| e61 | T1 | T1 vs C | o7 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table 2, Figure S2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate and senior researchers | p. 10 ✓ “Table 2: Horizontal study: AI access and disciplinary match.” |
| e62 | T1 | T1 vs C | o7 | Outside discipline vs within discipline |  | interaction |  | Table 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Outside discipline vs within discipline | p. 7 ✓ “The horizontal study asks whether AI gains differ between assignments inside and outside a researcher's discipline.” |
| e63 | T1 | T1 vs C | o7 | full sample |  | ai_vs_no_ai |  | Figure S3, Table S8 | In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for full sample | p. 68 ✓ “Figure S3: Additive AI effects with alternative control sets in the pooled primary sample.” |
| e64 | T1 | T1 vs C | o8 | full sample |  | ai_vs_no_ai |  | Table A1, Figure 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for full sample | p. 18 ✓ “Table A1: Timing of three computational milestones.” |
| e65 | T1 | T1 vs C | o8 | Within discipline |  | ai_vs_no_ai |  | Table A1, Figure 3 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for Within discipline | p. 9 ✓ “Appendix Table A1 reports timing estimates, Online Appendix Table S29 checks individual paper and event exclusions, and Online Appendix Figure S4 separates field assignments.” |
| e66 | T1 | T1 vs C | o8 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table A1, Figure S4 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for Graduate and senior researchers | p. 7 ✓ “The timing records show both whether participants reached computational milestones and when they reached them.” |
| e67 | T1 | T1 vs C | o9 | full sample |  | ai_vs_no_ai |  | Table A1, Figure 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for full sample | p. 18 ✓ “Table A1: Timing of three computational milestones.” |
| e68 | T1 | T1 vs C | o9 | Within discipline |  | ai_vs_no_ai |  | Table A1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for Within discipline | p. 9 ✓ “Appendix Table A1 reports timing estimates, Online Appendix Table S29 checks individual paper and event exclusions, and Online Appendix Figure S4 separates field assignments.” |
| e69 | T1 | T1 vs C | o9 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table A1, Figure S4 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for Graduate and senior researchers | p. 7 ✓ “The timing records show both whether participants reached computational milestones and when they reached them.” |
| e70 | T1 | T1 vs C | o10 | full sample |  | ai_vs_no_ai |  | Table A1, Figure 2 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for full sample | p. 18 ✓ “Table A1: Timing of three computational milestones.” |
| e71 | T1 | T1 vs C | o10 | Within discipline |  | ai_vs_no_ai |  | Table A1 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for Within discipline | p. 9 ✓ “Appendix Table A1 reports timing estimates, Online Appendix Table S29 checks individual paper and event exclusions, and Online Appendix Figure S4 separates field assignments.” |
| e72 | T1 | T1 vs C | o10 | Graduate and senior researchers |  | ai_vs_no_ai |  | Table A1, Figure S4 | In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for Graduate and senior researchers | p. 7 ✓ “The timing records show both whether participants reached computational milestones and when they reached them.” |
| e73 | T1 | T1 vs C | o11 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of the event overall, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e74 | T1 | T1 vs C | o12 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of coding, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e75 | T1 | T1 vs C | o13 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of proposing checks, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e76 | T1 | T1 vs C | o14 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of writing the report, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e77 | T1 | T1 vs C | o15 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on reproduction, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e78 | T1 | T1 vs C | o16 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on finding errors, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e79 | T1 | T1 vs C | o17 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on proposing checks, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |
| e80 | T1 | T1 vs C | o18 | full sample |  | ai_vs_no_ai |  | Table S35 | In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on writing the report, for full sample | p. 83 ✓ “Table S35: AI assistance improves the reported experience of analytical work” |

## b. The exhibits as printed

### Table 1 (p. 8) — Vertical study: AI access and academic rank.

Cells found on the page: 60/60 (table_cells).

**Panel A. Without interactions**

**A. Without interactions**
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥2(pp) | (5) Approved + numerical result ≥2(pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
|---|---|---|---|---|---|---|---|
| AI-assisted | 13.8** | 0.55*** | 0.14** | 16.4*** | 13.2** | 18.9*** | 0.91*** |
| AI-assisted (SE) | (5.6) | (0.21) | (0.07) | (5.3) | (5.2) | (5.1) | (0.22) |
| Graduate | 23.7** | 0.27 | 0.11 | 12.5 | 9.0 | -4.6 | 0.83*** |
| Graduate (SE) | (9.3) | (0.24) | (0.08) | (7.7) | (7.4) | (7.5) | (0.30) |
| Professor/researcher | 23.5** | 0.00 | 0.20** | 17.0** | 14.7* | -1.4 | 0.84*** |
| Professor/researcher (SE) | (9.4) | (0.21) | (0.08) | (7.6) | (7.6) | (8.1) | (0.31) |
| Sample mean | 70.8 | 0.500 | 0.109 | 22.4 | 19.9 | 18.3 | 2.50 |
| Control-group mean | 64.3 | 0.265 | 0.051 | 15.3 | 14.3 | 10.2 | 2.08 |
| Observations | 202 | 202 | 202 | 201 | 201 | 202 | 202 |

**Panel B. With interactions**

**B. With interactions**
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥2(pp) | (5) Approved + numerical result ≥2(pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
|---|---|---|---|---|---|---|---|
| AI-assisted | -7.1 | 0.11 | -0.05 | 23.4** | 20.9** | 19.3 | 0.76 |
| AI-assisted (SE) | (15.9) | (0.35) | (0.09) | (10.3) | (9.8) | (12.9) | (0.53) |
| Graduate | 9.1 | -0.14 | 0.00 | 16.1* | 11.9 | -4.5 | 0.78* |
| Graduate (SE) | (12.9) | (0.31) | (0.06) | (8.6) | (8.0) | (9.8) | (0.46) |
| Professor/researcher | 9.8 | -0.18 | 0.06 | 22.9*** | 22.3*** | -0.9 | 0.69 |
| Professor/researcher (SE) | (12.9) | (0.29) | (0.08) | (8.3) | (8.2) | (10.7) | (0.46) |
| AI×graduate | 25.6 | 0.74 | 0.19 | -6.1 | -4.6 | -0.1 | 0.07 |
| AI×graduate (SE) | (17.3) | (0.55) | (0.13) | (13.3) | (12.6) | (14.5) | (0.62) |
| AI×professor/researcher | 25.4 | 0.31 | 0.28* | -11.2 | -14.5 | -1.0 | 0.29 |
| AI×professor/researcher (SE) | (18.2) | (0.42) | (0.16) | (14.0) | (13.5) | (15.8) | (0.62) |
| Sample mean | 70.8 | 0.500 | 0.109 | 22.4 | 19.9 | 18.3 | 2.50 |
| Control-group mean | 64.3 | 0.265 | 0.051 | 15.3 | 14.3 | 10.2 | 2.08 |
| Observations | 202 | 202 | 202 | 201 | 201 | 202 | 202 |

*Notes:* OLS; robust standard errors in parentheses. Binary coefficients are percentage points (pp), and their sample and control-group means are percentages; counts and scores retain their original units. Means use each column’s estimation sample. All models include event, paper, and participant-discipline fixed effects. Both panels use within-discipline assignments and separate graduate and professor/researcher indicators, with undergraduates as the reference. Graduates include master’s and doctoral students; senior researchers are professors or doctorate-holding researchers. Panel A estimates a common AI effect. In Panel B, the AI row gives the undergraduate gain; adding the relevant interaction gives that career group’s gain. Noninteracted academic-rank rows in Panel B describe human-only differences relative to undergraduates. Estimation counts reflect the fixed-effect and outcome requirements in each column. Online Appendix Table S23 gives each outcome’s subgroup-by-arm counts. Stars denote unadjusted * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table 2 (p. 10) — Horizontal study: AI access and disciplinary match.

Cells found on the page: 60/60 (table_cells).

**Panel A. Without interactions**

**A. Without interactions**
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥2(pp) | (5) Approved + numerical result ≥2(pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
|---|---|---|---|---|---|---|---|
| AI-assisted | 20.4*** | 0.57*** | 0.18** | 14.2** | 14.7*** | 19.2*** | 0.93*** |
| AI-assisted (SE) | (5.0) | (0.19) | (0.07) | (5.8) | (5.5) | (4.7) | (0.20) |
| Outside discipline | -7.6 | -0.30* | -0.03 | 4.0 | -0.8 | -8.7 | 0.04 |
| Outside discipline (SE) | (7.9) | (0.18) | (0.15) | (8.2) | (8.4) | (7.0) | (0.31) |
| Sample mean | 76.6 | 0.423 | 0.176 | 26.9 | 23.1 | 17.2 | 2.65 |
| Control-group mean | 66.9 | 0.195 | 0.068 | 20.3 | 16.1 | 9.3 | 2.23 |
| Observations | 239 | 239 | 239 | 238 | 238 | 239 | 239 |

**Panel B. With interactions**

**B. With interactions**
|  | (1) Reproduction (pp) | (2) Minor errors (count) | (3) Major errors (count) | (4) Approved proposals ≥2(pp) | (5) Approved + numerical result ≥2(pp) | (6) Appropriate report (pp) | (7) Overall score (0–5) |
|---|---|---|---|---|---|---|---|
| AI-assisted | 18.7*** | 0.68*** | 0.17** | 14.3** | 11.3* | 19.7*** | 0.97*** |
| AI-assisted (SE) | (5.7) | (0.26) | (0.09) | (6.5) | (6.3) | (5.7) | (0.24) |
| Outside discipline | -10.4 | -0.13 | -0.04 | 4.3 | -6.4 | -7.9 | 0.11 |
| Outside discipline (SE) | (9.3) | (0.20) | (0.12) | (9.5) | (9.1) | (8.2) | (0.38) |
| AI×outside discipline | 6.3 | -0.39 | 0.02 | -0.6 | 12.5 | -1.7 | -0.15 |
| AI×outside discipline (SE) | (11.3) | (0.32) | (0.22) | (12.9) | (12.5) | (10.1) | (0.42) |
| Sample mean | 76.6 | 0.423 | 0.176 | 26.9 | 23.1 | 17.2 | 2.65 |
| Control-group mean | 66.9 | 0.195 | 0.068 | 20.3 | 16.1 | 9.3 | 2.23 |
| Observations | 239 | 239 | 239 | 238 | 238 | 239 | 239 |

*Notes:* OLS; robust standard errors in parentheses. Binary coefficients are percentage points (pp), and their sample and control-group means are percentages; counts and scores retain their original units. Means use each column’s estimation sample. All models include event, paper, and participant-discipline fixed effects. Both panels include graduate and senior researchers assigned within or outside their discipline, controlling for rank, coding years, a missing-coding-experience indicator, and prior GPT familiarity. Panel A estimates a common AI effect. In Panel B, the AI row gives the within-field gain; adding the interaction gives the outside-field gain. The outside-discipline row in Panel B describes the human-only gap. The sample contains 166 within-field and 73 outside-field graduate and senior researchers. Columns 4–5 omit one participant whose robustness submission is unavailable. Online Appendix Table S23 gives each outcome’s subgroup-by-arm counts. Stars denote unadjusted * p < 0.10, ** p < 0.05, *** p < 0.01.

### Table A1 (p. 20) — Timing of three computational milestones.

Cells found on the page: 27/27 (table_cells).

| Milestone | Comparison | N | AI effect (min) | 95% CI |
|---|---|---|---|---|
| Reproduction | Unadjusted | 272 | -56.5 | [-91.1, -21.9] |
| Reproduction | Within discipline | 199 | -50.6 | [-85.5, -15.8] |
| Reproduction | Graduate and senior | 235 | -71.7 | [-103.1, -40.4] |
| First verified error | Unadjusted | 247 | -47.0 | [-78.0, -16.1] |
| First verified error | Within discipline | 189 | -56.4 | [-88.4, -24.4] |
| First verified error | Graduate and senior | 214 | -65.0 | [-99.1, -31.0] |
| First verified major error | Unadjusted | 170 | -30.6 | [-58.9, -2.3] |
| First verified major error | Within discipline | 125 | -33.2 | [-64.6, -1.7] |
| First verified major error | Graduate and senior | 147 | -39.7 | [-76.4, -3.0] |

*Notes:* Primary sample after the Toronto restriction. Participants who do not reach the milestone receive 420 minutes; others receive their recorded time. Negative estimates combine earlier progress with a greater chance of reaching the milestone, rather than measuring labor time saved. Within-discipline models adjust for academic rank. Graduate and senior models adjust for field assignment, rank, coding years, missing coding years, and prior GPT familiarity. Both adjusted comparisons include event, paper, and participant-discipline fixed effects. Intervals use robust standard errors and the standard-normal critical value 1.96. Timing eligibility leaves 200 within-field reproduction records; the fixed-effect fit removes one singleton and retains 199. The first verified error includes either severity; the first verified major error uses major errors only. Error samples require an adjudicated opportunity and usable timing records.

### Table A2 (p. 24) — Sample balance, missingness, and assignment-to-report coverage

Cells found on the page: 60/60 (table_cells).

**Panel Panel A. Observed pretreatment characteristics**

**Panel A. Observed pretreatment characteristics**
| Variable | Human N | Mean (SD) | AI-assisted N | Mean (SD) | AI−H | Welch p |
|---|---|---|---|---|---|---|
| Years coding | 129 | 8.12 (5.77) | 141 | 7.91 (6.48) | -0.20 | 0.787 |
| Prior AI frequency (0-100) | 135 | 62.53 (25.61) | 144 | 67.17 (24.09) | 4.64 | 0.121 |
| Undergrad share | 140 | 0.11 (0.32) | 146 | 0.14 (0.35) | 0.03 | 0.457 |
| Grad share | 140 | 0.41 (0.49) | 146 | 0.41 (0.49) | 0.00 | 0.948 |
| Researcher share | 140 | 0.48 (0.50) | 146 | 0.45 (0.50) | -0.03 | 0.573 |
| Field: Economics | 140 | 0.56 (0.50) | 146 | 0.69 (0.46) | 0.13 | 0.019 |
| Field: Management | 140 | 0.06 (0.25) | 146 | 0.06 (0.24) | 0.00 | 0.927 |
| Field: Political Science | 140 | 0.13 (0.34) | 146 | 0.05 (0.23) | -0.07 | 0.032 |
| Field: Psychology | 140 | 0.25 (0.43) | 146 | 0.19 (0.40) | -0.06 | 0.237 |
| GPT: Some share | 137 | 0.72 (0.45) | 143 | 0.62 (0.49) | -0.09 | 0.099 |
| GPT: Heavy share | 137 | 0.28 (0.45) | 143 | 0.38 (0.49) | 0.09 | 0.099 |

**Panel Panel B. Missing outcomes and covariates**

**Panel B. Missing outcomes and covariates**
| Measure | Human missing / 140 | AI missing / 146 |
|---|---|---|
| Coding outcomes (each) | 0 (0.0%) | 0 (0.0%) |
| Robustness outcomes (each) | 0 (0.0%) | 1 (0.7%) |
| Human referee outcomes (each) | 0 (0.0%) | 0 (0.0%) |
| AI referee outcomes (each) | 0 (0.0%) | 0 (0.0%) |
| Coding years | 11 (7.9%) | 5 (3.4%) |
| GPT familiarity | 3 (2.1%) | 3 (2.1%) |
| Prior AI frequency | 5 (3.6%) | 2 (1.4%) |
| Exit-survey linkage | 0 (0.0%) | 3 (2.1%) |

**Panel Panel C. Saved assignments, analyzed reports, and survey linkage**

**Panel C. Saved assignments, analyzed reports, and survey linkage**
| Event | Arm | Saved assignments | Assignment-linked reports | Analyzed reports | Intake-survey matches | Exit-survey matches | Reconciliation flags |
|---|---|---|---|---|---|---|---|
| Ottawa | Human | 46 | 16 | 20 | 19 | 20 | 5 |
| Ottawa | AI | 47 | 22 | 23 | 23 | 20 | 6 |
| Toronto | Human | 49 | 32 | 33 | 32 | 33 | 9 |
| Toronto | AI | 48 | 30 | 30 | 30 | 30 | 7 |
| Cambridge | Human | 60 | 39 | 40 | 40 | 40 | 3 |
| Cambridge | AI | 62 | 44 | 47 | 47 | 47 | 4 |
| UCL | Human | 48 | 21 | 22 | 22 | 22 | 5 |
| UCL | AI | 48 | 16 | 18 | 18 | 18 | 2 |
| KCL | Human | 38 | 25 | 25 | 25 | 25 | 2 |
| KCL | AI | 41 | 28 | 28 | 28 | 28 | 2 |

**Panel Panel D. Human referee content and grading**

**Panel D. Human referee content and grading**
| Arm | Report / grade | N | Unknown grade |
|---|---|---|---|
| Human | No text; rubric assigns zero | 7 | 0 |
| Human | Text and expert review | 133 | 0 |
| AI | No text; rubric assigns zero | 4 | 0 |
| AI | Text and expert review | 142 | 0 |

*Notes:* Panel A reports observed means/SDs in the analyzed sample; categorical means are shares and Welch tests are unadjusted for strata/multiplicity. No respondent reports None for GPT familiarity. Panel B leaves unknown grades missing; missingness rates do not establish missing-at-random. Baseline software preference is unverified. Saved assignments comprise 487 participant-event rows and 474 distinct emails, with no within-event email duplicates. Exact event/email matching links 274 of 286 reports; one saved arm differs from the communicated assignment described in Section OA1. The 213 saved rows without a retained analyzed report are not automatically dropouts: eligibility, attendance, late changes, and submissions remain unreconciled. Three linked rows lack paper titles, rather than establishing paper switches. Eleven Toronto Other/Unsupported discipline entries were recoded through author-provided corrections recorded on May 19, 2026; independent source verification remains undocumented. Overrides are reconciliation flags, not necessarily reassignments. The linkage columns match analysis records to saved assignments and intake or exit surveys; they are not verified attendance counts or sequential attrition counts. Human grading covers all 275 submitted referee reports; 11 participants submitted no text and receive rubric zeros. One robustness outcome remains unavailable because the retained participant file contains only the referee-report sheet. Survey linkage does not objectively measure compliance.

### Table A3 (p. 25) — Participant debriefs: implementation, judgment, and verification

Cells found on the page: 13/13 (table_cells).

**Panel Panel A. Recorded corpus: Ottawa, October 16, 2025**

**Panel A. Recorded corpus: Ottawa, October 16, 2025**
| Session | Recorded assignment | Participants; duration |
|---|---|---|
| FG01 | Human-only; within discipline | 3; 30:46 |
| FG02 | AI-assisted; outside discipline | 2; 30:45 |
| FG03 | Human-only; outside discipline | 3; 44:07 |
| FG04 | AI-assisted; mixed discipline | 4 (3 within, 1 outside); 23:29 |

**Panel Panel B. Reported experiences and contrasting accounts**

**Panel B. Reported experiences and contrasting accounts**
| Theme / sources | Reported experience | Counterexample or interpretive limit |
|---|---|---|
| Selective delegation E14, E19, E20, E53, E54, E60 | AI turned human notes into prose, helped restructure intended points, and wrote code for participant-chosen robustness checks. | An AI-generated check remained unimplemented; one generated report offered summary without useful critique. Running code is not expert approval. |
| Verification E43, E44, E45, E46, E52 | Participants rejected suspected errors after code inspection. One described less time left for robustness work. | Actual error messages or missing dependencies elicited useful repairs; another account judged installation suggestions excessive. Rejected suggestions are not submitted false positives; perceived time costs are not causal estimates. |
| Practical familiarity E11, E15, E55, E57, E58 | Familiar software and methods could transfer across fields, while scientific interpretation still required additional understanding. | Broad field match did not guarantee topic familiarity. A student also reported help with concepts. These accounts do not establish an expertise interaction. |
| Human substitutes E03, E07, E26, E39, E65 | Controls described removing usual AI tools and seeking manual or peer assistance, sometimes without the needed expertise nearby. | Peer help could be useful or unavailable. Some valued unaided work and regarded randomization as fair. These accounts establish neither universal reliance nor compliance. |
| Task allocation E04, E28, E47, E51, E66 | Downloads, reading, and reporting-template uncertainty consumed attention before or alongside analytical work. | Other packages were small, clearly documented, and easy to run. Recalled time and complaints do not replace recorded outcomes or establish protocol breaches. |

*Notes:* All entries are paraphrased accounts, not verified performance outcomes. Participant counts and assignments follow introductions and discussion; the roster remains unverified. Source IDs resolve to recording times and stable transcript-segment ranges in the archived coding workbook. Key passages: E14, FG02 04:21–05:31; E19–E20, FG02 14:26–16:47; E45–E46, FG04 05:22–06:42; E43–E44, FG04 03:57–05:21; E52–E54, FG04 11:16–13:05; E57, FG04 13:47–15:24; E60, FG04 19:11–19:36; E65, FG03 22:25–23:50; E66, FG03 12:21–13:03. E56 is excluded because its transcription is ambiguous. The analysis does not estimate thematic prevalence or treatment effects. The thematic review is described in Online Appendix Section OA6.

### Figure 1 (p. 6) — Participant flow by event. Bands follow all 286 analyzed submissions from their recorded event into the primary sample and its treatment and article-assignment groups. Registration counts are person-event records after removing two same-event duplicate responses; they provide context rather than an attendance or attrition denominator. The primary sample excludes ten Toronto reports linked to deterministic outside-field assignments. Allocation preceded the research session; groups on the right describe retained participants rather than a later randomization. The vertical and horizontal samples overlap, and individual models impose further outcome and fixed-effect requirements.

Shows the flow of participants from event registration to analyzed submissions, broken down by treatment and assignment groups.

| label | value |
|---|---|
| Ottawa | 43 analyzed · 98 registered |
| Toronto | 63 analyzed · 99 registered |
| Cambridge | 87 analyzed · 124 registered |
| UCL | 40 analyzed · 99 registered |
| KCL | 53 analyzed · 78 registered |
| Primary sample | 276 |
| Toronto assignments excluded | 10 |
| AI-assisted | 142 |
| Human-only | 134 |
| Within field (AI) | 104 |
| Outside field (AI) | 38 |
| Within field (Human) | 99 |
| Outside field (Human) | 35 |
| Five AI Replication Games | 286 analyzed submissions |

Numbers found on the page: 14/14.

### Figure 2 (p. 11) — Computational progress during the seven-hour assignment. Share of eligible participants reaching each milestone over time. The reproduction, any-error, and major-error panels include 272, 247, and 170 participants, respectively; OA5 details the exclusions. Blue solid lines identify AI assistance; grey solid lines identify human-only work. Labels show completions or discoveries divided by the eligible sample in each arm. These milestone-specific samples differ from the within-field and graduate/senior samples in Tables 1 and 2, and success in one panel is not required for another. A verified error is a claim accepted by the error reviewers; the middle panel includes minor and major errors, and the right panel includes major errors only. Labels show discoveries or completions relative to each sample size. Error samples require a paper with at least one accepted error of the relevant severity in the pooled adjudication record, plus usable timing records. Participants who do not reach the milestone remain in the sample through 420 minutes. The curves describe the eligible primary samples after the Toronto restriction. Complete-sample curves appear in Online Appendix Figure S5. Appendix Table A1 reports timing estimates, Online Appendix Table S29 checks individual paper and event exclusions, and Online Appendix Figure S4 separates field assignments.

Shows cumulative completion or discovery over time.

| label | value |
|---|---|
| Reproduction AI-Assisted | 111/139 |
| Reproduction Human-Only | 86/133 |
| First true error AI-Assisted | 46/127 |
| First true error Human-Only | 22/120 |
| First major error AI-Assisted | 18/90 |
| First major error Human-Only | 6/80 |

Numbers found on the page: 6/6.

### Figure 3 (p. 12) — The AI advantage across the workday. Lines show adjusted differences in the probability of reproducing the assigned result by each elapsed minute, comparing AI-assisted with human-only participants. Separate regressions include paper and event fixed effects. The 2024 sample contains 68 teams and controls for team size, maximum and minimum academic position, and attendance. The current sample contains 200 within-field individuals with usable timing records and controls for academic rank. Shading gives pointwise 95% robust confidence intervals, not a simultaneous band. The dotted line excludes the 37 undergraduates, leaving 163 participants; its interval is omitted for readability. The timing sample differs from the 202-observation main-regression sample because it requires usable timing records. Its direct dummy-variable regressions retain 200 eligible individuals; Appendix Table A1 removes one singleton fixed-effect observation and retains 199. Noncompletion contributes 420 minutes to the restricted-time summary. Appendix Figures A1 and A2 report observed progress and final-output comparisons.



### Figure A1 (p. 19) — Observed reproduction progress in the two experiments. Curves show the share completing reproduction by each elapsed time. Shading marks the difference between arms. The samples match Figure 3; the curves are unadjusted. The earlier observations are teams and the current observations are individuals. These are completion shares per working unit, not output per person, and raw arm levels do not identify changes in model capability. Participants who do not complete remain in the denominator throughout the seven-hour window. Blue solid curves identify AI-assisted work; grey solid curves identify human-only work.



### Figure A2 (p. 21) — AI effects on reproduction and approved proposals. The horizontal axis gives the AI effect on reproduction and the vertical axis the effect on two approved proposals, both in percentage points. An arrow moving up and right means that assistance added more on both tasks in the later study. Each arrow connects two study estimates under one adjustment set, not the same people over time. The bold path uses event-by-paper fixed effects and study-specific composition controls; crosshairs show marginal 95% confidence intervals for that specification. Faint paths use no covariates, paper effects, event effects, paper plus event effects, or event-by-paper effects. All fits use the two relevant treatment arms. The earlier sample contains 68 teams; current within-field samples contain 202 observations for reproduction and 201 for proposals. These final-output samples differ from the timing samples. Proposal grading and team structure differ across experiments. Paths are dependent sensitivity checks, not independent replications. There are six adjustment specifications in each study. Some earlier-study estimates coincide or lie very close together, so fewer than six orange circles are visible; each blue triangle and its arrow uses the matching specification. The two axes represent two outcome families: reproduction and reaching the two-approved-proposal threshold, rather than the count of tasks completed.



### Figure A3 (p. 22) — Computational AI gains across career stages. The six panels show the additional AI gain for graduates and professors/researchers relative to undergraduates, separately for reproduction and discoveries of minor and major errors. A point above zero means a larger estimated AI gain than for undergraduates. The positive baseline pattern is suggestive, and the intervals show its uncertainty. Blue includes master’s students; orange excludes them. Squares mark the main specification. Vertical lines are pointwise 95% intervals; crosses at the bottom identify contrasts that cannot be estimated and are not zero estimates. Labeled blocks separate the specification families; dotted lines mark their boundaries. The order is fixed across panels: baseline (1), paper exclusions (2–20), event exclusions (21–25), common-support restrictions (26–29), assignment-specific AI slopes (30–35), event-by-rank fixed effects (36), and baseline-covariate or complete-case alternatives (37–43). All 507 identified structural contrasts from 516 attempts are shown. Nine contrasts are unidentifiable. Reproduction is more directionally stable than the error-count outcomes. These checks preserve separate career groups and use the original component outcomes. Blue triangles include master’s students; orange circles exclude them. Hollow squares surround the baseline estimates. Crosses at the bottom identify non-estimable contrasts.



### Figure A4 (p. 23) — The AI advantage across the workday excluding undergraduates. Solid lines show adjusted AI-minus-human differences in reproduction probability by elapsed time. The current sample excludes 37 undergraduates, retaining 163 within-field graduate and senior participants (80 AI-assisted and 83 human-only). The 2024 comparator remains 68 teams (35 AI-assisted and 33 human-only). Regressions use the same specification as Figure 3, refitted to the restricted current sample. Shading gives pointwise 95% HC1 confidence intervals using residual-degrees-of-freedom t critical values, not simultaneous bands. The dotted blue line shows the full 200-person current sample; its interval is omitted. The subgroup comparison does not test whether the two estimated effects differ.



### Figure S1 (p. 35) — Participant influence. Each curve orders the interaction estimates from every leave-one-participant-out model within its outcome, career comparison, and sample variant. Each contains 202 fits including master’s students and 183 excluding them. Shading denotes pointwise 95% intervals. Percentile positions need not correspond to the same participant across curves. All 2,310 identified contrasts are shown.



### Figure S2 (p. 69) — Average AI effects in the primary samples. Points and horizontal bars reproduce the additive AI coefficients and 95% heteroskedasticity-robust confidence intervals in Panel A of Tables 1 and 2. Left panels use within-field assignments; right panels use graduate and senior participants. Binary outcomes are in percentage points, error discoveries in counts, and report quality on its 0–5 scale. Axes share limits within each outcome pair and differ across outcomes. Samples exclude the ten Toronto reports with deterministic field assignments. Sample sizes reflect outcome availability and fixed-effect requirements. Tables retain exact means and the full coefficient hierarchy.



### Figure S3 (p. 70) — Additive AI effects with alternative control sets in the pooled primary sample. Orange circles include academic rank, field assignment, and event, paper, and participant-discipline fixed effects. Blue triangles add coding experience, its missing-value indicator, and prior AI familiarity. Bars show 95% heteroskedasticity-robust confidence intervals. Both models exclude the ten Toronto reports and use the same sample within each outcome. Binary outcomes are in percentage points, errors in counts, and report quality on its 0–5 scale. These pooled comparisons include all academic ranks and both field assignments; they differ from the design-specific samples in Tables 1 and 2. No treatment-interaction coefficient is interpreted as an average AI effect.



### Figure S4 (p. 80) — Computational progress within and outside participants’ fields. The three rows track reproduction, the first true coding error of either severity, and the first true major coding error. Columns distinguish studies within and outside the participant’s discipline. Curves use eligible graduate and senior participants. Each panel shows the events and sample sizes for AI-assisted and human-only participants. Error samples require a paper with an accepted defect of the relevant severity in the pooled adjudication record, plus usable timing records. Non-events remain in the sample through 420 minutes. These are descriptive comparisons within the indicated samples.



### Figure S5 (p. 92) — Complete-sample computational progress before the Toronto restriction. These curves retain the ten Toronto reports omitted from the primary analysis, subject to the original milestone eligibility and timing requirements.

Shows complete-sample cumulative completion or discovery over time before Toronto restriction.

| label | value |
|---|---|
| Reproduction AI-Assisted | 115/143 |
| Reproduction Human-Only | 90/139 |
| First verified error AI-Assisted | 47/131 |
| First verified error Human-Only | 23/126 |
| First major error AI-Assisted | 18/93 |
| First major error Human-Only | 6/84 |

Numbers found on the page: 6/6.

### Figure S6 (p. 92) — Complete-sample cross-study comparison before the Toronto restriction. These curves retain the ten Toronto reports omitted from the primary analysis, subject to the original milestone eligibility and timing requirements.



### Numbers stated in the text

- p. 4 ✓ “In our 2024 AI Replication Games experiment, AI-assisted teams performed similarly to human-only teams on most primary outcomes and performed worse on detecting major coding errors [1].” — experiment year
- p. 4 ✓ “We study this question in a randomized experiment with 286 participants across economics, management, political science and psychology.” — total participants
- p. 5 ✓ “We conducted five AI Replication Games: a pilot in Ottawa, Canada, in fall 2025, followed by events in Toronto, Canada, and Cambridge and London, United Kingdom, in spring 2026.” — number of events and years
- p. 5 ✓ “The analyzed sample contains 286 participants: 37 undergraduates, 117 master’s or PhD students, and 132 professors or doctorate-holding researchers, including postdoctoral researchers.” — participant breakdown
- p. 5 ✓ “Each participant received the article and its replication materials and worked individually for up to seven hours.” — task duration
- p. 5 ✓ “The analysis includes 286 participants: 146 in the AI-assisted group and 140 in the human-only group.” — group sizes
- p. 5 ✓ “All 140 analyzed human-only respondents identified their condition as human without AI.” — human-only condition check
- p. 5 ✓ “We matched responses for 143 of the 146 AI-assisted participants; all reported using an AI tool.” — survey matches
- p. 5 ✓ “Of these, 116 reported using ChatGPT, 44 of whom also reported using another tool.” — ChatGPT usage
- p. 5 ✓ “The remaining 27 reported using other tools but not ChatGPT.” — other tools usage
- p. 7 ✓ “Table 1 presents the vertical study of academic rank, using 202 within-field participants after omitting one singleton fixed-effect observation.” — vertical study sample size
- p. 7 ✓ “Table 2 presents the horizontal study of disciplinary match, using 239 graduate and senior researchers; undergraduates were eligible only for within-field assignment.” — horizontal study sample size
- p. 7 ✓ “In the within-discipline sample, access to AI increased the probability of successfully reproducing the assigned result by 13.8 percentage points.” — reproduction probability increase
- p. 7 ✓ “Across both treatment arms, 70.8% of participants in this sample reproduced the focal result, so assistance increased completion even when successful reproduction was already relatively common.” — reproduction rate
- p. 8 ✓ “On average, assistance increased the number of accepted minor errors by 0.55 and major errors by 0.14 per participant.” — error detection increase
- p. 8 ✓ “At least one accepted major error was identified in 13 of the 202 within-discipline reports.” — major errors identified
- p. 8 ✓ “In the within-discipline sample, access to AI increased the probability of proposing two expert-approved robustness checks by 16.4 percentage points.” — robustness checks increase
- p. 8 ✓ “The probability of producing two approved checks with numerical results increased by 13.2 percentage points.” — numerical checks increase
- p. 8 ✓ “The average overall score increased by 0.91 points on the zero-to-five scale, while the probability of producing an appropriate report increased by 18.9 percentage points.” — report score and appropriateness increase
- p. 9 ✓ “Among retained graduate and senior researchers assigned within or outside their field, AI increased successful reproduction by 20.4 percentage points and raised the average referee-report score by 0.93 points.” — reproduction and report score increases
- p. 9 ✓ “By the end of the day, 18 of 90 eligible AI-assisted participants had found a major error, compared with 6 of 80 human-only participants.” — major errors found by group
- p. 9 ✓ “In the unadjusted comparisons, AI assistance lowers this measure by 56.5 minutes for reproduction, 47.0 minutes for the first verified error, and 30.6 minutes for the first verified major error.” — timing reductions
- p. 10 ✓ “In the current within-field sample, AI reduces time without completion by about 50 minutes over the seven-hour window, assigning the full 420 minutes to noncompleters.” — time reduction summary
- p. 13 ✓ “For within-field graduate and senior researchers, AI-assisted participants missed about three-quarters of an error group fewer per participant in the horizontal interacted model.” — false negatives reduction
- p. 13 ✓ “Coding and proposing robustness checks showed the largest enjoyment differences, about 20 points each on a 0–100 scale.” — enjoyment increase

## c. The estimates mapped to the estimands

### e1 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1 | main | Table 1, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted | OLS without interactions |  | 64.3 |  |  |  |  | 202 | 13.8** | 13.8 | regression_coefficient | percentage points | 5.6 |  |  | ** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 13.8**” | p. 7 ✓ “In the within-discipline sample, access to AI increased the probability of successfully reproducing the assigned result by 13.8 percentage points.” |

*Why est_e1 is the main estimate:* main text results and main table

### e2 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2 | main | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI-assisted | OLS with interactions |  | 64.3 |  |  |  |  | 202 | -7.1 | -7.1 | regression_coefficient | percentage points | 15.9 |  |  |  |  | robust standard errors | p. 8 ✓ “AI-assisted \| -7.1” |  |

*Why est_e2 is the main estimate:* main table

### e3 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate students

*No estimate mapped.*

### e4 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Professor/researcher

*No estimate mapped.*

### e5 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5 | main | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×graduate | OLS with interactions |  | 64.3 |  |  |  |  | 202 | 25.6 | 25.6 | interaction | percentage points | 17.3 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| 25.6” |  |

*Why est_e5 is the main estimate:* main table

### e6 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6 | main | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×professor/researcher | OLS with interactions |  | 64.3 |  |  |  |  | 202 | 25.4 | 25.4 | interaction | percentage points | 18.2 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| 25.4” |  |

*Why est_e6 is the main estimate:* main table

### e7 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7 | main | Table 2, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted | OLS without interactions |  | 66.9 |  |  |  |  | 239 | 20.4*** | 20.4 | regression_coefficient | percentage points | 5.0 |  |  | *** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 20.4***” | p. 9 ✓ “Among retained graduate and senior researchers assigned within or outside their field, AI increased successful reproduction by 20.4 percentage points” |

*Why est_e7 is the main estimate:* main text results and main table

### e8 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8 | main | Table 2, panel B. With interactions, col (1) Reproduction (pp), row AI×outside discipline | OLS with interactions |  | 66.9 |  |  |  |  | 239 | 6.3 | 6.3 | interaction | percentage points | 11.3 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| 6.3” |  |

*Why est_e8 is the main estimate:* main table

### e9 — In AI Replication Games Assignment, AI-assisted versus Human-only on Computational reproducibility, for full sample

*No estimate mapped.*

### e10 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10 | main | Table 1, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted | OLS without interactions |  | 0.265 |  |  |  |  | 202 | 0.55*** | 0.55 | regression_coefficient | count | 0.21 |  |  | *** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 0.55***” | p. 8 ✓ “On average, assistance increased the number of accepted minor errors by 0.55” |

*Why est_e10 is the main estimate:* main text results

### e11 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11 | main | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI-assisted | OLS with interactions |  | 0.265 |  |  |  |  | 202 | 0.11 | 0.11 | regression_coefficient | count | 0.35 |  |  |  |  | robust standard errors | p. 8 ✓ “AI-assisted \| 0.11” |  |

*Why est_e11 is the main estimate:* main table

### e12 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate students

*No estimate mapped.*

### e13 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Professor/researcher

*No estimate mapped.*

### e14 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14 | main | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×graduate | OLS with interactions |  | 0.265 |  |  |  |  | 202 | 0.74 | 0.74 | interaction | count | 0.55 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| 0.74” |  |

*Why est_e14 is the main estimate:* main table

### e15 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15 | main | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×professor/researcher | OLS with interactions |  | 0.265 |  |  |  |  | 202 | 0.31 | 0.31 | interaction | count | 0.42 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| 0.31” |  |

*Why est_e15 is the main estimate:* main table

### e16 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16 | main | Table 2, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted | OLS without interactions |  | 0.195 |  |  |  |  | 239 | 0.57*** | 0.57 | regression_coefficient | count | 0.19 |  |  | *** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 0.57***” |  |

*Why est_e16 is the main estimate:* main table

### e17 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17 | main | Table 2, panel B. With interactions, col (2) Minor errors (count), row AI×outside discipline | OLS with interactions |  | 0.195 |  |  |  |  | 239 | -0.39 | -0.39 | interaction | count | 0.32 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| -0.39” |  |

*Why est_e17 is the main estimate:* main table

### e18 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted minor errors, for full sample

*No estimate mapped.*

### e19 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19 | main | Table 1, panel A. Without interactions, col (3) Major errors (count), row AI-assisted | OLS without interactions |  | 0.051 |  |  |  |  | 202 | 0.14** | 0.14 | regression_coefficient | count | 0.07 |  |  | ** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 0.14**” | p. 8 ✓ “and major errors by 0.14 per participant.” |

*Why est_e19 is the main estimate:* main text results

### e20 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20 | main | Table 1, panel B. With interactions, col (3) Major errors (count), row AI-assisted | OLS with interactions |  | 0.051 |  |  |  |  | 202 | -0.05 | -0.05 | regression_coefficient | count | 0.09 |  |  |  |  | robust standard errors | p. 8 ✓ “AI-assisted \| -0.05” |  |

*Why est_e20 is the main estimate:* main table

### e21 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate students

*No estimate mapped.*

### e22 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Professor/researcher

*No estimate mapped.*

### e23 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23 | main | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×graduate | OLS with interactions |  | 0.051 |  |  |  |  | 202 | 0.19 | 0.19 | interaction | count | 0.13 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| 0.19” |  |

*Why est_e23 is the main estimate:* main table

### e24 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24 | main | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×professor/researcher | OLS with interactions |  | 0.051 |  |  |  |  | 202 | 0.28* | 0.28 | interaction | count | 0.16 |  |  | * |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| 0.28*” |  |

*Why est_e24 is the main estimate:* main table

### e25 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25 | main | Table 2, panel A. Without interactions, col (3) Major errors (count), row AI-assisted | OLS without interactions |  | 0.068 |  |  |  |  | 239 | 0.18** | 0.18 | regression_coefficient | count | 0.07 |  |  | ** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 0.18**” |  |

*Why est_e25 is the main estimate:* main table

### e26 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e26 | main | Table 2, panel B. With interactions, col (3) Major errors (count), row AI×outside discipline | OLS with interactions |  | 0.068 |  |  |  |  | 239 | 0.02 | 0.02 | interaction | count | 0.22 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| 0.02” |  |

*Why est_e26 is the main estimate:* main table

### e27 — In AI Replication Games Assignment, AI-assisted versus Human-only on Accepted major errors, for full sample

*No estimate mapped.*

### e28 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28 | main | Table 1, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted | OLS without interactions |  | 15.3 |  |  |  |  | 201 | 16.4*** | 16.4 | regression_coefficient | percentage points | 5.3 |  |  | *** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 16.4***” | p. 8 ✓ “In the within-discipline sample, access to AI increased the probability of proposing two expert-approved robustness checks by 16.4 percentage points.” |

*Why est_e28 is the main estimate:* main text results

### e29 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29 | main | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI-assisted | OLS with interactions |  | 15.3 |  |  |  |  | 201 | 23.4** | 23.4 | regression_coefficient | percentage points | 10.3 |  |  | ** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 23.4**” |  |

*Why est_e29 is the main estimate:* main table

### e30 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate students

*No estimate mapped.*

### e31 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Professor/researcher

*No estimate mapped.*

### e32 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32 | main | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×graduate | OLS with interactions |  | 15.3 |  |  |  |  | 201 | -6.1 | -6.1 | interaction | percentage points | 13.3 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| -6.1” |  |

*Why est_e32 is the main estimate:* main table

### e33 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33 | main | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×professor/researcher | OLS with interactions |  | 15.3 |  |  |  |  | 201 | -11.2 | -11.2 | interaction | percentage points | 14.0 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher25.4 0.31 0.28” |  |

*Why est_e33 is the main estimate:* main table

### e34 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34 | main | Table 2, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted | OLS without interactions |  | 20.3 |  |  |  |  | 238 | 14.2** | 14.2 | regression_coefficient | percentage points | 5.8 |  |  | ** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 14.2**” |  |

*Why est_e34 is the main estimate:* main table

### e35 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35 | main | Table 2, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×outside discipline | OLS with interactions |  | 20.3 |  |  |  |  | 238 | -0.6 | -0.6 | interaction | percentage points | 12.9 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| -0.6” |  |

*Why est_e35 is the main estimate:* main table

### e36 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two expert-approved robustness checks, for full sample

*No estimate mapped.*

### e37 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37 | main | Table 1, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted | OLS without interactions |  | 14.3 |  |  |  |  | 201 | 13.2** | 13.2 | regression_coefficient | percentage points | 5.2 |  |  | ** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 13.2**” | p. 8 ✓ “The probability of producing two approved checks with numerical results increased by 13.2 percentage points.” |

*Why est_e37 is the main estimate:* main text results

### e38 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38 | main | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted | OLS with interactions |  | 14.3 |  |  |  |  | 201 | 20.9** | 20.9 | regression_coefficient | percentage points | 9.8 |  |  | ** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 20.9**” |  |

*Why est_e38 is the main estimate:* main table

### e39 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate students

*No estimate mapped.*

### e40 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Professor/researcher

*No estimate mapped.*

### e41 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41 | main | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×graduate | OLS with interactions |  | 14.3 |  |  |  |  | 201 | -4.6 | -4.6 | interaction | percentage points | 12.6 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| -4.6” |  |

*Why est_e41 is the main estimate:* main table

### e42 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42 | main | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×professor/researcher | OLS with interactions |  | 14.3 |  |  |  |  | 201 | -14.5 | -14.5 | interaction | percentage points | 13.5 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| -14.5” |  |

*Why est_e42 is the main estimate:* main table

### e43 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43 | main | Table 2, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted | OLS without interactions |  | 16.1 |  |  |  |  | 238 | 14.7*** | 14.7 | regression_coefficient | percentage points | 5.5 |  |  | *** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 14.7***” |  |

*Why est_e43 is the main estimate:* main table

### e44 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e44 | main | Table 2, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×outside discipline | OLS with interactions |  | 16.1 |  |  |  |  | 238 | 12.5 | 12.5 | interaction | percentage points | 12.5 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline6.3−0.39 0.02” |  |

*Why est_e44 is the main estimate:* main table

### e45 — In AI Replication Games Assignment, AI-assisted versus Human-only on Two approved robustness checks with numerical results, for full sample

*No estimate mapped.*

### e46 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e46 | main | Table 1, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted | OLS without interactions |  | 10.2 |  |  |  |  | 202 | 18.9*** | 18.9 | regression_coefficient | percentage points | 5.1 |  |  | *** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 18.9***” | p. 8 ✓ “while the probability of producing an appropriate report increased by 18.9 percentage points.” |

*Why est_e46 is the main estimate:* main text results

### e47 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e47 | main | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI-assisted | OLS with interactions |  | 10.2 |  |  |  |  | 202 | 19.3 | 19.3 | regression_coefficient | percentage points | 12.9 |  |  |  |  | robust standard errors | p. 8 ✓ “AI-assisted \| 19.3” |  |

*Why est_e47 is the main estimate:* main table

### e48 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate students

*No estimate mapped.*

### e49 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Professor/researcher

*No estimate mapped.*

### e50 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e50 | main | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×graduate | OLS with interactions |  | 10.2 |  |  |  |  | 202 | -0.1 | -0.1 | interaction | percentage points | 14.5 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| -0.1” |  |

*Why est_e50 is the main estimate:* main table

### e51 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e51 | main | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×professor/researcher | OLS with interactions |  | 10.2 |  |  |  |  | 202 | -1.0 | -1.0 | interaction | percentage points | 15.8 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| -1.0” |  |

*Why est_e51 is the main estimate:* main table

### e52 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e52 | main | Table 2, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted | OLS without interactions |  | 9.3 |  |  |  |  | 239 | 19.2*** | 19.2 | regression_coefficient | percentage points | 4.7 |  |  | *** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 19.2***” |  |

*Why est_e52 is the main estimate:* main table

### e53 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e53 | main | Table 2, panel B. With interactions, col (6) Appropriate report (pp), row AI×outside discipline | OLS with interactions |  | 9.3 |  |  |  |  | 239 | -1.7 | -1.7 | interaction | percentage points | 10.1 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| -1.7” |  |

*Why est_e53 is the main estimate:* main table

### e54 — In AI Replication Games Assignment, AI-assisted versus Human-only on Appropriate referee report, for full sample

*No estimate mapped.*

### e55 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e55 | main | Table 1, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted | OLS without interactions |  | 2.08 |  |  |  |  | 202 | 0.91*** | 0.91 | regression_coefficient | score | 0.22 |  |  | *** |  | robust standard errors | p. 8 ✓ “AI-assisted \| 0.91***” | p. 8 ✓ “The average overall score increased by 0.91 points on the zero-to-five scale” |

*Why est_e55 is the main estimate:* main text results

### e56 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Undergraduates

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e56 | main | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI-assisted | OLS with interactions |  | 2.08 |  |  |  |  | 202 | 0.76 | 0.76 | regression_coefficient | score | 0.53 |  |  |  |  | robust standard errors | p. 8 ✓ “AI-assisted \| 0.76” |  |

*Why est_e56 is the main estimate:* main table

### e57 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate students

*No estimate mapped.*

### e58 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Professor/researcher

*No estimate mapped.*

### e59 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e59 | main | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×graduate | OLS with interactions |  | 2.08 |  |  |  |  | 202 | 0.07 | 0.07 | interaction | score | 0.62 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×graduate \| 0.07” |  |

*Why est_e59 is the main estimate:* main table

### e60 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Professor/researcher vs undergraduate

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e60 | main | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×professor/researcher | OLS with interactions |  | 2.08 |  |  |  |  | 202 | 0.29 | 0.29 | interaction | score | 0.62 |  |  |  |  | robust standard errors | p. 8 ✓ “AI×professor/researcher \| 0.29” |  |

*Why est_e60 is the main estimate:* main table

### e61 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e61 | main | Table 2, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted | OLS without interactions |  | 2.23 |  |  |  |  | 239 | 0.93*** | 0.93 | regression_coefficient | score | 0.2 |  |  | *** |  | robust standard errors | p. 10 ✓ “AI-assisted \| 0.93***” | p. 9 ✓ “raised the average referee-report score by 0.93 points.” |

*Why est_e61 is the main estimate:* main text results

### e62 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for Outside discipline vs within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e62 | main | Table 2, panel B. With interactions, col (7) Overall score (0–5), row AI×outside discipline | OLS with interactions |  | 2.23 |  |  |  |  | 239 | -0.15 | -0.15 | interaction | score | 0.42 |  |  |  |  | robust standard errors | p. 10 ✓ “AI×outside discipline \| -0.15” |  |

*Why est_e62 is the main estimate:* main table

### e63 — In AI Replication Games Assignment, AI-assisted versus Human-only on Overall referee report score, for full sample

*No estimate mapped.*

### e64 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e64 | main | Table A1, col AI effect (min), row Reproduction \| Unadjusted | Unadjusted comparison |  |  |  |  |  |  | 272 | -56.5 | -56.5 | mean_difference | minutes |  | [-91.1, -21.9] |  |  |  |  | p. 20 ✓ “Reproduction \| Unadjusted \| 272 \| -56.5 \| [-91.1, -21.9]” | p. 9 ✓ “In the unadjusted comparisons, AI assistance lowers this measure by 56.5 minutes for reproduction” |

*Why est_e64 is the main estimate:* main text states these Unadjusted estimates

### e65 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e65 | main | Table A1, col AI effect (min), row Reproduction \| Within discipline | Within-discipline models adjust for academic rank |  |  |  |  |  |  | 199 | -50.6 | -50.6 | regression_coefficient | minutes |  | [-85.5, -15.8] |  |  |  | robust standard errors | p. 20 ✓ “Reproduction \| Within discipline \| 199 \| -50.6 \| [-85.5, -15.8]” |  |

*Why est_e65 is the main estimate:* main table

### e66 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to reproduction, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e66 | main | Table A1, col AI effect (min), row Reproduction \| Graduate and senior | Graduate and senior models adjust for field assignment, rank, coding years, missing coding years, and prior GPT familiarity |  |  |  |  |  |  | 235 | -71.7 | -71.7 | regression_coefficient | minutes |  | [-103.1, -40.4] |  |  |  | robust standard errors | p. 20 ✓ “Reproduction \| Graduate and senior \| 235 \| -71.7 \| [-103.1, -40.4]” |  |

*Why est_e66 is the main estimate:* main table

### e67 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e67 | main | Table A1, col AI effect (min), row First verified error \| Unadjusted | Unadjusted comparison |  |  |  |  |  |  | 247 | -47.0 | -47.0 | mean_difference | minutes |  | [-78.0, -16.1] |  |  |  |  | p. 20 ✓ “First verified error \| Unadjusted \| 247 \| -47.0 \| [-78.0, -16.1]” | p. 9 ✓ “47.0 minutes for the first verified error” |

*Why est_e67 is the main estimate:* main text states these Unadjusted estimates

### e68 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e68 | main | Table A1, col AI effect (min), row First verified error \| Within discipline | Within-discipline models adjust for academic rank |  |  |  |  |  |  | 189 | -56.4 | -56.4 | regression_coefficient | minutes |  | [-88.4, -24.4] |  |  |  | robust standard errors | p. 20 ✓ “First verified error \| Within discipline \| 189 \| -56.4 \| [-88.4, -24.4]” |  |

*Why est_e68 is the main estimate:* main table

### e69 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified error, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e69 | main | Table A1, col AI effect (min), row First verified error \| Graduate and senior | Graduate and senior models adjust for field assignment, rank, coding years, missing coding years, and prior GPT familiarity |  |  |  |  |  |  | 214 | -65.0 | -65.0 | regression_coefficient | minutes |  | [-99.1, -31.0] |  |  |  | robust standard errors | p. 20 ✓ “First verified error \| Graduate and senior \| 214 \| -65.0 \| [-99.1, -31.0]” |  |

*Why est_e69 is the main estimate:* main table

### e70 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for full sample

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e70 | main | Table A1, col AI effect (min), row First verified major error \| Unadjusted | Unadjusted comparison |  |  |  |  |  |  | 170 | -30.6 | -30.6 | mean_difference | minutes |  | [-58.9, -2.3] |  |  |  |  | p. 20 ✓ “First verified major error \| Unadjusted \| 170 \| -30.6 \| [-58.9, -2.3]” | p. 9 ✓ “and 30.6 minutes for the first verified major error.” |

*Why est_e70 is the main estimate:* main text states these Unadjusted estimates

### e71 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for Within discipline

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e71 | main | Table A1, col AI effect (min), row First verified major error \| Within discipline | Within-discipline models adjust for academic rank |  |  |  |  |  |  | 125 | -33.2 | -33.2 | regression_coefficient | minutes |  | [-64.6, -1.7] |  |  |  | robust standard errors | p. 20 ✓ “First verified major error \| Within discipline \| 125 \| -33.2 \| [-64.6, -1.7]” |  |

*Why est_e71 is the main estimate:* main table

### e72 — In AI Replication Games Assignment, AI-assisted versus Human-only on Time to first verified major error, for Graduate and senior researchers

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e72 | main | Table A1, col AI effect (min), row First verified major error \| Graduate and senior | Graduate and senior models adjust for field assignment, rank, coding years, missing coding years, and prior GPT familiarity |  |  |  |  |  |  | 147 | -39.7 | -39.7 | regression_coefficient | minutes |  | [-76.4, -3.0] |  |  |  | robust standard errors | p. 20 ✓ “First verified major error \| Graduate and senior \| 147 \| -39.7 \| [-76.4, -3.0]” |  |

*Why est_e72 is the main estimate:* main table

### e73 — In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of the event overall, for full sample

*No estimate mapped.*

### e74 — In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of coding, for full sample

*No estimate mapped.*

### e75 — In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of proposing checks, for full sample

*No estimate mapped.*

### e76 — In AI Replication Games Assignment, AI-assisted versus Human-only on Enjoyment of writing the report, for full sample

*No estimate mapped.*

### e77 — In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on reproduction, for full sample

*No estimate mapped.*

### e78 — In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on finding errors, for full sample

*No estimate mapped.*

### e79 — In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on proposing checks, for full sample

*No estimate mapped.*

### e80 — In AI Replication Games Assignment, AI-assisted versus Human-only on Expected performance on writing the report, for full sample

*No estimate mapped.*

### Estimands without a number

- e3: Table S2 is in the online appendix.
- e4: Table S2 is in the online appendix.
- e12: Table S2 is in the online appendix.
- e13: Table S2 is in the online appendix.
- e21: Table S2 is in the online appendix.
- e22: Table S2 is in the online appendix.
- e30: Table S2 is in the online appendix.
- e31: Table S2 is in the online appendix.
- e39: Table S2 is in the online appendix.
- e40: Table S2 is in the online appendix.
- e48: Table S2 is in the online appendix.
- e49: Table S2 is in the online appendix.
- e57: Table S2 is in the online appendix.
- e58: Table S2 is in the online appendix.
- e9: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e18: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e27: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e36: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e45: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e54: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e63: Table S8 is in the online appendix and Figure S3 prints no numbers.
- e73: Table S35 is in the online appendix.
- e74: Table S35 is in the online appendix.
- e75: Table S35 is in the online appendix.
- e76: Table S35 is in the online appendix.
- e77: Table S35 is in the online appendix.
- e78: Table S35 is in the online appendix.
- e79: Table S35 is in the online appendix.
- e80: Table S35 is in the online appendix.

### Effect estimates in the exhibits that belong to no estimand

- Table 1, Panel A, row Graduate: human-only difference between graduate and undergraduate
- Table 1, Panel A, row Professor/researcher: human-only difference between professor and undergraduate
- Table 2, Panel A, row Outside discipline: human-only difference between outside and within discipline

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "lab_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 4 ✓) |
| experimental_design | "across_person" (p. 5 ✓) |
| unit_of_analysis | "individual" (p. 5 ✓) |
| data_source | ["experimental_data"] (p. 5 ✓) |
| period_start_year | 2025 (p. 26 ✓) |
| period_start_month | 10 |
| period_end_year | 2026 (p. 26 ✓) |
| period_end_month | 5 |
| sample_size | 286 (p. 5 ✓) |
| preregistered | "yes" (p. 12 ✓) |
| preregistration_id | null (p. 12 ✓) |
| also_reported_in | null |
| incentivized | "no" (p. 5 ✓) |
| focus_topic | "productivity" (p. 3 ✓) |
| focus_topic_secondary | ["substitute_complement"] (p. 4 ✓) |
| focus_dimension | ["supply"] (p. 3 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "AI Replication Games Assignment" |
| task_label | null (p. 5 ✓) |
| soc_major_group | "19" (p. 5 ✓) |
| task_structure | "open_ended" (p. 5 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Human-only" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 5 ✓) |
| sample_population | "37 undergraduates, 117 master’s or PhD students, and 132 professors or doctorate-holding researchers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: academic researchers and students] (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Canada", "United Kingdom"] (p. 5 ✓) |
| n_arm | 140 (p. 5 ✓) |
| arm_description | "Participants worked on the assignment using ordinary research materials and statistical software without access to generative AI." (p. 5 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 5 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI-assisted" |
| is_baseline | false |
| control_type | null (p. 5 ✓) |
| sample_population | "37 undergraduates, 117 master’s or PhD students, and 132 professors or doctorate-holding researchers" (p. 5 ✓) |
| sample_population_type | "other" [proposed: academic researchers and students] (p. 5 ✓) |
| sample_expertise | "mixed" (p. 5 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["Canada", "United Kingdom"] (p. 5 ✓) |
| n_arm | 146 (p. 5 ✓) |
| arm_description | "Participants worked on the assignment with provisioned ChatGPT Plus access and could decide when and how to use generative AI alongside other tools." (p. 5 ✓) |
| arm_notes | null |
| ai_model | "ChatGPT Plus" (p. 5 ✓) |
| ai_role | "open_ended_assistance" (p. 5 ✓) |
| ai_use_required | "optional" (p. 5 ✓) |
| is_agentic | false (p. 5 ✓) |
| ai_measure | "experimental_access" (p. 5 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 102 result row(s) (51 reference-arm rows, 102 marked main). Quotes found: 198/198.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Computational reproducibility | Within discipline |  | reference | ✓ |  | 64.3 |  |  |  |  | Table 1, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | T1 | C | Computational reproducibility | Within discipline |  | main | ✓ |  |  |  | 13.8** | 5.6 | ** | Table 1, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | C |  | Computational reproducibility | Undergraduates |  | reference | ✓ |  | 64.3 |  |  |  |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | T1 | C | Computational reproducibility | Undergraduates |  | main | ✓ |  |  |  | -7.1 | 15.9 |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | C |  | Computational reproducibility | Graduate vs undergraduate |  | reference | ✓ |  | 64.3 |  |  |  |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×graduate |
| T1 | T1 | C | Computational reproducibility | Graduate vs undergraduate |  | main | ✓ |  |  |  | 25.6 | 17.3 |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×graduate |
| T1 | C |  | Computational reproducibility | Professor/researcher vs undergraduate |  | reference | ✓ |  | 64.3 |  |  |  |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×professor/researcher |
| T1 | T1 | C | Computational reproducibility | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | 25.4 | 18.2 |  | Table 1, panel B. With interactions, col (1) Reproduction (pp), row AI×professor/researcher |
| T1 | C |  | Computational reproducibility | Graduate and senior researchers |  | reference | ✓ |  | 66.9 |  |  |  |  | Table 2, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | T1 | C | Computational reproducibility | Graduate and senior researchers |  | main | ✓ |  |  |  | 20.4*** | 5.0 | *** | Table 2, panel A. Without interactions, col (1) Reproduction (pp), row AI-assisted |
| T1 | C |  | Computational reproducibility | Outside discipline vs within discipline |  | reference | ✓ |  | 66.9 |  |  |  |  | Table 2, panel B. With interactions, col (1) Reproduction (pp), row AI×outside discipline |
| T1 | T1 | C | Computational reproducibility | Outside discipline vs within discipline |  | main | ✓ |  |  |  | 6.3 | 11.3 |  | Table 2, panel B. With interactions, col (1) Reproduction (pp), row AI×outside discipline |
| T1 | C |  | Accepted minor errors | Within discipline |  | reference | ✓ |  | 0.265 |  |  |  |  | Table 1, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | T1 | C | Accepted minor errors | Within discipline |  | main | ✓ |  |  |  | 0.55*** | 0.21 | *** | Table 1, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | C |  | Accepted minor errors | Undergraduates |  | reference | ✓ |  | 0.265 |  |  |  |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | T1 | C | Accepted minor errors | Undergraduates |  | main | ✓ |  |  |  | 0.11 | 0.35 |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | C |  | Accepted minor errors | Graduate vs undergraduate |  | reference | ✓ |  | 0.265 |  |  |  |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×graduate |
| T1 | T1 | C | Accepted minor errors | Graduate vs undergraduate |  | main | ✓ |  |  |  | 0.74 | 0.55 |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×graduate |
| T1 | C |  | Accepted minor errors | Professor/researcher vs undergraduate |  | reference | ✓ |  | 0.265 |  |  |  |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×professor/researcher |
| T1 | T1 | C | Accepted minor errors | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | 0.31 | 0.42 |  | Table 1, panel B. With interactions, col (2) Minor errors (count), row AI×professor/researcher |
| T1 | C |  | Accepted minor errors | Graduate and senior researchers |  | reference | ✓ |  | 0.195 |  |  |  |  | Table 2, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | T1 | C | Accepted minor errors | Graduate and senior researchers |  | main | ✓ |  |  |  | 0.57*** | 0.19 | *** | Table 2, panel A. Without interactions, col (2) Minor errors (count), row AI-assisted |
| T1 | C |  | Accepted minor errors | Outside discipline vs within discipline |  | reference | ✓ |  | 0.195 |  |  |  |  | Table 2, panel B. With interactions, col (2) Minor errors (count), row AI×outside discipline |
| T1 | T1 | C | Accepted minor errors | Outside discipline vs within discipline |  | main | ✓ |  |  |  | -0.39 | 0.32 |  | Table 2, panel B. With interactions, col (2) Minor errors (count), row AI×outside discipline |
| T1 | C |  | Accepted major errors | Within discipline |  | reference | ✓ |  | 0.051 |  |  |  |  | Table 1, panel A. Without interactions, col (3) Major errors (count), row AI-assisted |
| T1 | T1 | C | Accepted major errors | Within discipline |  | main | ✓ |  |  |  | 0.14** | 0.07 | ** | Table 1, panel A. Without interactions, col (3) Major errors (count), row AI-assisted |
| T1 | C |  | Accepted major errors | Undergraduates |  | reference | ✓ |  | 0.051 |  |  |  |  | Table 1, panel B. With interactions, col (3) Major errors (count), row AI-assisted |
| T1 | T1 | C | Accepted major errors | Undergraduates |  | main | ✓ |  |  |  | -0.05 | 0.09 |  | Table 1, panel B. With interactions, col (3) Major errors (count), row AI-assisted |
| T1 | C |  | Accepted major errors | Graduate vs undergraduate |  | reference | ✓ |  | 0.051 |  |  |  |  | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×graduate |
| T1 | T1 | C | Accepted major errors | Graduate vs undergraduate |  | main | ✓ |  |  |  | 0.19 | 0.13 |  | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×graduate |
| T1 | C |  | Accepted major errors | Professor/researcher vs undergraduate |  | reference | ✓ |  | 0.051 |  |  |  |  | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×professor/researcher |
| T1 | T1 | C | Accepted major errors | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | 0.28* | 0.16 | * | Table 1, panel B. With interactions, col (3) Major errors (count), row AI×professor/researcher |
| T1 | C |  | Accepted major errors | Graduate and senior researchers |  | reference | ✓ |  | 0.068 |  |  |  |  | Table 2, panel A. Without interactions, col (3) Major errors (count), row AI-assisted |
| T1 | T1 | C | Accepted major errors | Graduate and senior researchers |  | main | ✓ |  |  |  | 0.18** | 0.07 | ** | Table 2, panel A. Without interactions, col (3) Major errors (count), row AI-assisted |
| T1 | C |  | Accepted major errors | Outside discipline vs within discipline |  | reference | ✓ |  | 0.068 |  |  |  |  | Table 2, panel B. With interactions, col (3) Major errors (count), row AI×outside discipline |
| T1 | T1 | C | Accepted major errors | Outside discipline vs within discipline |  | main | ✓ |  |  |  | 0.02 | 0.22 |  | Table 2, panel B. With interactions, col (3) Major errors (count), row AI×outside discipline |
| T1 | C |  | Two expert-approved robustness checks | Within discipline |  | reference | ✓ |  | 15.3 |  |  |  |  | Table 1, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two expert-approved robustness checks | Within discipline |  | main | ✓ |  |  |  | 16.4*** | 5.3 | *** | Table 1, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | C |  | Two expert-approved robustness checks | Undergraduates |  | reference | ✓ |  | 15.3 |  |  |  |  | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two expert-approved robustness checks | Undergraduates |  | main | ✓ |  |  |  | 23.4** | 10.3 | ** | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | C |  | Two expert-approved robustness checks | Graduate vs undergraduate |  | reference | ✓ |  | 15.3 |  |  |  |  | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×graduate |
| T1 | T1 | C | Two expert-approved robustness checks | Graduate vs undergraduate |  | main | ✓ |  |  |  | -6.1 | 13.3 |  | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×graduate |
| T1 | C |  | Two expert-approved robustness checks | Professor/researcher vs undergraduate |  | reference | ✓ |  | 15.3 |  |  |  |  | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×professor/researcher |
| T1 | T1 | C | Two expert-approved robustness checks | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | -11.2 | 14.0 |  | Table 1, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×professor/researcher |
| T1 | C |  | Two expert-approved robustness checks | Graduate and senior researchers |  | reference | ✓ |  | 20.3 |  |  |  |  | Table 2, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two expert-approved robustness checks | Graduate and senior researchers |  | main | ✓ |  |  |  | 14.2** | 5.8 | ** | Table 2, panel A. Without interactions, col (4) Approved proposals ≥2(pp), row AI-assisted |
| T1 | C |  | Two expert-approved robustness checks | Outside discipline vs within discipline |  | reference | ✓ |  | 20.3 |  |  |  |  | Table 2, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×outside discipline |
| T1 | T1 | C | Two expert-approved robustness checks | Outside discipline vs within discipline |  | main | ✓ |  |  |  | -0.6 | 12.9 |  | Table 2, panel B. With interactions, col (4) Approved proposals ≥2(pp), row AI×outside discipline |
| T1 | C |  | Two approved robustness checks with numerical results | Within discipline |  | reference | ✓ |  | 14.3 |  |  |  |  | Table 1, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two approved robustness checks with numerical results | Within discipline |  | main | ✓ |  |  |  | 13.2** | 5.2 | ** | Table 1, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | C |  | Two approved robustness checks with numerical results | Undergraduates |  | reference | ✓ |  | 14.3 |  |  |  |  | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two approved robustness checks with numerical results | Undergraduates |  | main | ✓ |  |  |  | 20.9** | 9.8 | ** | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | C |  | Two approved robustness checks with numerical results | Graduate vs undergraduate |  | reference | ✓ |  | 14.3 |  |  |  |  | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×graduate |
| T1 | T1 | C | Two approved robustness checks with numerical results | Graduate vs undergraduate |  | main | ✓ |  |  |  | -4.6 | 12.6 |  | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×graduate |
| T1 | C |  | Two approved robustness checks with numerical results | Professor/researcher vs undergraduate |  | reference | ✓ |  | 14.3 |  |  |  |  | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×professor/researcher |
| T1 | T1 | C | Two approved robustness checks with numerical results | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | -14.5 | 13.5 |  | Table 1, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×professor/researcher |
| T1 | C |  | Two approved robustness checks with numerical results | Graduate and senior researchers |  | reference | ✓ |  | 16.1 |  |  |  |  | Table 2, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | T1 | C | Two approved robustness checks with numerical results | Graduate and senior researchers |  | main | ✓ |  |  |  | 14.7*** | 5.5 | *** | Table 2, panel A. Without interactions, col (5) Approved + numerical result ≥2(pp), row AI-assisted |
| T1 | C |  | Two approved robustness checks with numerical results | Outside discipline vs within discipline |  | reference | ✓ |  | 16.1 |  |  |  |  | Table 2, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×outside discipline |
| T1 | T1 | C | Two approved robustness checks with numerical results | Outside discipline vs within discipline |  | main | ✓ |  |  |  | 12.5 | 12.5 |  | Table 2, panel B. With interactions, col (5) Approved + numerical result ≥2(pp), row AI×outside discipline |
| T1 | C |  | Appropriate referee report | Within discipline |  | reference | ✓ |  | 10.2 |  |  |  |  | Table 1, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | T1 | C | Appropriate referee report | Within discipline |  | main | ✓ |  |  |  | 18.9*** | 5.1 | *** | Table 1, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | C |  | Appropriate referee report | Undergraduates |  | reference | ✓ |  | 10.2 |  |  |  |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | T1 | C | Appropriate referee report | Undergraduates |  | main | ✓ |  |  |  | 19.3 | 12.9 |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | C |  | Appropriate referee report | Graduate vs undergraduate |  | reference | ✓ |  | 10.2 |  |  |  |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×graduate |
| T1 | T1 | C | Appropriate referee report | Graduate vs undergraduate |  | main | ✓ |  |  |  | -0.1 | 14.5 |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×graduate |
| T1 | C |  | Appropriate referee report | Professor/researcher vs undergraduate |  | reference | ✓ |  | 10.2 |  |  |  |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×professor/researcher |
| T1 | T1 | C | Appropriate referee report | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | -1.0 | 15.8 |  | Table 1, panel B. With interactions, col (6) Appropriate report (pp), row AI×professor/researcher |
| T1 | C |  | Appropriate referee report | Graduate and senior researchers |  | reference | ✓ |  | 9.3 |  |  |  |  | Table 2, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | T1 | C | Appropriate referee report | Graduate and senior researchers |  | main | ✓ |  |  |  | 19.2*** | 4.7 | *** | Table 2, panel A. Without interactions, col (6) Appropriate report (pp), row AI-assisted |
| T1 | C |  | Appropriate referee report | Outside discipline vs within discipline |  | reference | ✓ |  | 9.3 |  |  |  |  | Table 2, panel B. With interactions, col (6) Appropriate report (pp), row AI×outside discipline |
| T1 | T1 | C | Appropriate referee report | Outside discipline vs within discipline |  | main | ✓ |  |  |  | -1.7 | 10.1 |  | Table 2, panel B. With interactions, col (6) Appropriate report (pp), row AI×outside discipline |
| T1 | C |  | Overall referee report score | Within discipline |  | reference | ✓ |  | 2.08 |  |  |  |  | Table 1, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | T1 | C | Overall referee report score | Within discipline |  | main | ✓ |  |  |  | 0.91*** | 0.22 | *** | Table 1, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | C |  | Overall referee report score | Undergraduates |  | reference | ✓ |  | 2.08 |  |  |  |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | T1 | C | Overall referee report score | Undergraduates |  | main | ✓ |  |  |  | 0.76 | 0.53 |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | C |  | Overall referee report score | Graduate vs undergraduate |  | reference | ✓ |  | 2.08 |  |  |  |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×graduate |
| T1 | T1 | C | Overall referee report score | Graduate vs undergraduate |  | main | ✓ |  |  |  | 0.07 | 0.62 |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×graduate |
| T1 | C |  | Overall referee report score | Professor/researcher vs undergraduate |  | reference | ✓ |  | 2.08 |  |  |  |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×professor/researcher |
| T1 | T1 | C | Overall referee report score | Professor/researcher vs undergraduate |  | main | ✓ |  |  |  | 0.29 | 0.62 |  | Table 1, panel B. With interactions, col (7) Overall score (0–5), row AI×professor/researcher |
| T1 | C |  | Overall referee report score | Graduate and senior researchers |  | reference | ✓ |  | 2.23 |  |  |  |  | Table 2, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | T1 | C | Overall referee report score | Graduate and senior researchers |  | main | ✓ |  |  |  | 0.93*** | 0.2 | *** | Table 2, panel A. Without interactions, col (7) Overall score (0–5), row AI-assisted |
| T1 | C |  | Overall referee report score | Outside discipline vs within discipline |  | reference | ✓ |  | 2.23 |  |  |  |  | Table 2, panel B. With interactions, col (7) Overall score (0–5), row AI×outside discipline |
| T1 | T1 | C | Overall referee report score | Outside discipline vs within discipline |  | main | ✓ |  |  |  | -0.15 | 0.42 |  | Table 2, panel B. With interactions, col (7) Overall score (0–5), row AI×outside discipline |
| T1 | C |  | Time to reproduction | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row Reproduction \| Unadjusted |
| T1 | T1 | C | Time to reproduction | full sample |  | main | ✓ |  |  |  | -56.5 |  |  | Table A1, col AI effect (min), row Reproduction \| Unadjusted |
| T1 | C |  | Time to reproduction | Within discipline |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row Reproduction \| Within discipline |
| T1 | T1 | C | Time to reproduction | Within discipline |  | main | ✓ |  |  |  | -50.6 |  |  | Table A1, col AI effect (min), row Reproduction \| Within discipline |
| T1 | C |  | Time to reproduction | Graduate and senior researchers |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row Reproduction \| Graduate and senior |
| T1 | T1 | C | Time to reproduction | Graduate and senior researchers |  | main | ✓ |  |  |  | -71.7 |  |  | Table A1, col AI effect (min), row Reproduction \| Graduate and senior |
| T1 | C |  | Time to first verified error | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified error \| Unadjusted |
| T1 | T1 | C | Time to first verified error | full sample |  | main | ✓ |  |  |  | -47.0 |  |  | Table A1, col AI effect (min), row First verified error \| Unadjusted |
| T1 | C |  | Time to first verified error | Within discipline |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified error \| Within discipline |
| T1 | T1 | C | Time to first verified error | Within discipline |  | main | ✓ |  |  |  | -56.4 |  |  | Table A1, col AI effect (min), row First verified error \| Within discipline |
| T1 | C |  | Time to first verified error | Graduate and senior researchers |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified error \| Graduate and senior |
| T1 | T1 | C | Time to first verified error | Graduate and senior researchers |  | main | ✓ |  |  |  | -65.0 |  |  | Table A1, col AI effect (min), row First verified error \| Graduate and senior |
| T1 | C |  | Time to first verified major error | full sample |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified major error \| Unadjusted |
| T1 | T1 | C | Time to first verified major error | full sample |  | main | ✓ |  |  |  | -30.6 |  |  | Table A1, col AI effect (min), row First verified major error \| Unadjusted |
| T1 | C |  | Time to first verified major error | Within discipline |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified major error \| Within discipline |
| T1 | T1 | C | Time to first verified major error | Within discipline |  | main | ✓ |  |  |  | -33.2 |  |  | Table A1, col AI effect (min), row First verified major error \| Within discipline |
| T1 | C |  | Time to first verified major error | Graduate and senior researchers |  | reference | ✓ |  |  |  |  |  |  | Table A1, col AI effect (min), row First verified major error \| Graduate and senior |
| T1 | T1 | C | Time to first verified major error | Graduate and senior researchers |  | main | ✓ |  |  |  | -39.7 |  |  | Table A1, col AI effect (min), row First verified major error \| Graduate and senior |

### Checks: 53 failing, 172 warnings

- **fail** `tasks[0].results[0].stats:mean` number_not_in_quote: mean = 64.3 does not appear in its quote
- **fail** `tasks[0].results[2].stats:mean` number_not_in_quote: mean = 64.3 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 64.3 does not appear in its quote
- **fail** `tasks[0].results[6].stats:mean` number_not_in_quote: mean = 64.3 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 66.9 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 66.9 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 0.265 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.265 does not appear in its quote
- **fail** `tasks[0].results[16].stats:mean` number_not_in_quote: mean = 0.265 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.265 does not appear in its quote
- **fail** `tasks[0].results[20].stats:mean` number_not_in_quote: mean = 0.195 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 0.195 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.051 does not appear in its quote
- **fail** `tasks[0].results[26].stats:mean` number_not_in_quote: mean = 0.051 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.051 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.051 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 0.068 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 0.068 does not appear in its quote
- **fail** `tasks[0].results[36].stats:mean` number_not_in_quote: mean = 15.3 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 15.3 does not appear in its quote
- **fail** `tasks[0].results[40].stats:mean` number_not_in_quote: mean = 15.3 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 15.3 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = -11.2 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 20.3 does not appear in its quote
- **fail** `tasks[0].results[46].stats:mean` number_not_in_quote: mean = 20.3 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 14.3 does not appear in its quote
- **fail** `tasks[0].results[50].stats:mean` number_not_in_quote: mean = 14.3 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 14.3 does not appear in its quote
- **fail** `tasks[0].results[54].stats:mean` number_not_in_quote: mean = 14.3 does not appear in its quote
- **fail** `tasks[0].results[56].stats:mean` number_not_in_quote: mean = 16.1 does not appear in its quote
- **fail** `tasks[0].results[58].stats:mean` number_not_in_quote: mean = 16.1 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = 12.5 does not appear in its quote
- **fail** `tasks[0].results[60].stats:mean` number_not_in_quote: mean = 10.2 does not appear in its quote
- **fail** `tasks[0].results[62].stats:mean` number_not_in_quote: mean = 10.2 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 10.2 does not appear in its quote
- **fail** `tasks[0].results[66].stats:mean` number_not_in_quote: mean = 10.2 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 9.3 does not appear in its quote
- **fail** `tasks[0].results[70].stats:mean` number_not_in_quote: mean = 9.3 does not appear in its quote
- **fail** `tasks[0].results[72].stats:mean` number_not_in_quote: mean = 2.08 does not appear in its quote
- **fail** `tasks[0].results[74].stats:mean` number_not_in_quote: mean = 2.08 does not appear in its quote
- **fail** `tasks[0].results[76].stats:mean` number_not_in_quote: mean = 2.08 does not appear in its quote
- **fail** `tasks[0].results[78].stats:mean` number_not_in_quote: mean = 2.08 does not appear in its quote
- **fail** `tasks[0].results[80].stats:mean` number_not_in_quote: mean = 2.23 does not appear in its quote
- **fail** `tasks[0].results[82].stats:mean` number_not_in_quote: mean = 2.23 does not appear in its quote
- **fail** `estimates[est_e65]` source_cell_mismatch: effect -50.6 is not printed in the cited cell “-56.5” (Table A1, row “Reproduction”, column “AI effect (min)”)
- **fail** `estimates[est_e66]` source_cell_mismatch: effect -71.7 is not printed in the cited cell “-56.5” (Table A1, row “Reproduction”, column “AI effect (min)”)
- **fail** `estimates[est_e68]` source_cell_mismatch: effect -56.4 is not printed in the cited cell “-47.0” (Table A1, row “First verified error”, column “AI effect (min)”)
- **fail** `estimates[est_e69]` source_cell_mismatch: effect -65.0 is not printed in the cited cell “-47.0” (Table A1, row “First verified error”, column “AI effect (min)”)
- **fail** `estimates[est_e71]` source_cell_mismatch: effect -33.2 is not printed in the cited cell “-30.6” (Table A1, row “First verified major error”, column “AI effect (min)”)
- **fail** `estimates[est_e72]` source_cell_mismatch: effect -39.7 is not printed in the cited cell “-30.6” (Table A1, row “First verified major error”, column “AI effect (min)”)
- **fail** `estimates[est_e64]` duplicate_source_cell: 3 estimates cite the same cell (Table A1, row 0, column 3): est_e64, est_e65, est_e66
- **fail** `estimates[est_e67]` duplicate_source_cell: 3 estimates cite the same cell (Table A1, row 3, column 3): est_e67, est_e68, est_e69
- **fail** `estimates[est_e70]` duplicate_source_cell: 3 estimates cite the same cell (Table A1, row 6, column 3): est_e70, est_e71, est_e72
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 5.6 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 15.9 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 17.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 18.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 5.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 11.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.21 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.35 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.55 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.42 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.19 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.32 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.09 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.13 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 202 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.16 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.07 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 239 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.22 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 5.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 10.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 13.3 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 14.0 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 5.8 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 12.9 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 5.2 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 9.8 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 12.6 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 201 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:se` number_on_page_not_in_quote: se = 13.5 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 5.5 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 238 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 12.5 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 18 of 18
- estimands: 80 in both runs, 0 only here, 0 only in r2
- estimates: 51 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 31 agree, 3 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.focus_topic_secondary`: ('substitute_complement',) by 2 of 3 readings; also ('inequality',) (1)
- `tasks[0].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
