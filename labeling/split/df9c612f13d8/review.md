# Split extraction, a trial — The Effect of Generative Artificial Intelligence on Software Engineering Productivity in the Software Industry (df9c612f13d8)

Four passes run 2026-12-03 06:41 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 100,686 input and 84,223 output tokens, about $1.21. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Software engineering tasks | Software engineers developed software over 24 two-week sprints. Their work was tracked in a corporate issue tracker system to measure the time taken to complete tasks and the volume of work delivered. | Software engineers across multiple global entities at EPAM Systems. | p. 5 ✓ “During the tracked project members of the teams needed to register their progress in the corporate issue tracker system, Rally.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Non-AI users | Worked without Generative AI tools. | Software engineers who did not use AI tools. | 488 | p. 6 ✓ “Among the software engineers with identified seniority levels (680), the breakdown of AI users vs. non-AI users yields subgroups of 192 and 488 software engineers respectively.” | p. 6 ✓ “To establish a true control group and minimize selection bias, all selected software engineers, regardless of their AI usage worked on similar products.” |
| T1 | T1 |  |  | AI users | Actively used GenAI tools (Copilot) and completed mandatory hands-on training. | Software engineers actively using AI tools. | 192 | p. 6 ✓ “Among the software engineers with identified seniority levels (680), the breakdown of AI users vs. non-AI users yields subgroups of 192 and 488 software engineers respectively.” | p. 6 ✓ “Consequently, software engineers maintaining an active AI license throughout the evaluation window are guaranteed to be regular users of the tools, having also completed mandatory hands-on corporate GenAI training prior to the observation period.” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Cycle Time | days | down | performance | duration | productivity_time | worker | Average elapsed time per engineer from when a work item starts being actively worked on until completion, in a given iteration. | p. 3 ✓ “Cycle Time is the total elapsed time from when a work item starts being actively worked on until it is completed and ready for delivery.” |
| O2 | Story Points delivered | story points | up | performance | output_count | productivity_time | worker | Average amount of story point values of the tasks delivered by a software engineer in a given iteration. | p. 4 ✓ “This metric simply measures the amount of story point values of the tasks delivered by a software engineer in a given iteration/sprint.” |
| O3 | Cycle Time Absolute Deviation | days | neutral | performance | dispersion | performance_dispersion | worker | Calculated as the median absolute deviation (MAD) of the average cycle times across software engineers. | p. 7 ✓ “Consequently, no winsorization or trimming techniques were applied to cap upper-bound values; rather, we relied on robust statistical measures such as the median and Median Absolute Deviation (MAD) to naturally mitigate the skewing effect of these extremes.” |
| O4 | Story Points Absolute Deviation | story points | neutral | performance | dispersion | performance_dispersion | worker | Calculated as the median absolute deviation (MAD) of the average story points across software engineers. | p. 8 ✓ “The MAD clearly decreases for AI users here again, while the medians show only 0.27 story point difference.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for the full sample. | p. 8 ✓ “From a statistical perspective, determining whether the expected cycle time of AI-assisted developers is indeed higher than that of developers who do not use AI was performed using a two-sample t-test.” |
| E2 | T1 | T1 vs C | O2 | full sample |  | ai_vs_no_ai |  | Figure 4 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for the full sample. | p. 8 ✓ “Figure 4 (bottom) presents a similar diagram for the average story points.” |
| E3 | T1 | T1 vs C | O3 | full sample |  | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for the full sample. | p. 8 ✓ “The MAD around the median of AI users (0.95 for CT and 0.98 for SP) is smaller than those who are not using AI (1.90 for CT and 1.47 for SP)” |
| E4 | T1 | T1 vs C | O4 | full sample |  | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for the full sample. | p. 8 ✓ “The MAD around the median of AI users (0.95 for CT and 0.98 for SP) is smaller than those who are not using AI (1.90 for CT and 1.47 for SP)” |
| E5 | T1 | T1 vs C | O1 | Junior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E6 | T1 | T1 vs C | O2 | Junior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E7 | T1 | T1 vs C | O3 | Junior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E8 | T1 | T1 vs C | O4 | Junior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E9 | T1 | T1 vs C | O1 | Medior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E10 | T1 | T1 vs C | O2 | Medior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E11 | T1 | T1 vs C | O3 | Medior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E12 | T1 | T1 vs C | O4 | Medior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E13 | T1 | T1 vs C | O1 | Senior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E14 | T1 | T1 vs C | O2 | Senior |  | ai_vs_no_ai |  | Table 3, Figure 5 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E15 | T1 | T1 vs C | O3 | Senior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E16 | T1 | T1 vs C | O4 | Senior |  | ai_vs_no_ai |  | Table 3 | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior. | p. 9 ✓ “Table 3: Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.” |
| E17 | T1 | T1 vs C | O1 | full sample | Sprints 1-12 | ai_vs_no_ai |  | Table 4, Figure 6 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, at Sprints 1-12. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E18 | T1 | T1 vs C | O2 | full sample | Sprints 1-12 | ai_vs_no_ai |  | Table 4, Figure 6 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, at Sprints 1-12. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E19 | T1 | T1 vs C | O3 | full sample | Sprints 1-12 | ai_vs_no_ai |  | Table 4 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, at Sprints 1-12. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E20 | T1 | T1 vs C | O4 | full sample | Sprints 1-12 | ai_vs_no_ai |  | Table 4 | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, at Sprints 1-12. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E21 | T1 | T1 vs C | O1 | full sample | Sprints 13-24 | ai_vs_no_ai |  | Table 4, Figure 6 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, at Sprints 13-24. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E22 | T1 | T1 vs C | O2 | full sample | Sprints 13-24 | ai_vs_no_ai |  | Table 4, Figure 6 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, at Sprints 13-24. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E23 | T1 | T1 vs C | O3 | full sample | Sprints 13-24 | ai_vs_no_ai |  | Table 4 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, at Sprints 13-24. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E24 | T1 | T1 vs C | O4 | full sample | Sprints 13-24 | ai_vs_no_ai |  | Table 4 | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, at Sprints 13-24. | p. 11 ✓ “Table 4: Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.” |
| E25 | T1 | T1 vs C | O1 | Junior | Sprints 1-12 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior, at Sprints 1-12. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E26 | T1 | T1 vs C | O2 | Junior | Sprints 1-12 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior, at Sprints 1-12. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E27 | T1 | T1 vs C | O3 | Junior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior, at Sprints 1-12. | p. 14 ✓ “AI users show smaller deviations in several panels, but this is not universal: in the late period the AI MAD is higher than the non-AI MAD for juniors” |
| E28 | T1 | T1 vs C | O4 | Junior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior, at Sprints 1-12. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |
| E29 | T1 | T1 vs C | O1 | Junior | Sprints 13-24 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior, at Sprints 13-24. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E30 | T1 | T1 vs C | O2 | Junior | Sprints 13-24 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior, at Sprints 13-24. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E31 | T1 | T1 vs C | O3 | Junior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior, at Sprints 13-24. | p. 14 ✓ “in the late period the AI MAD is higher than the non-AI MAD for juniors (1.90 vs. 1.64) and mediors (5.35 vs. 1.56).” |
| E32 | T1 | T1 vs C | O4 | Junior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior, at Sprints 13-24. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |
| E33 | T1 | T1 vs C | O1 | Medior | Sprints 1-12 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior, at Sprints 1-12. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E34 | T1 | T1 vs C | O2 | Medior | Sprints 1-12 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior, at Sprints 1-12. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E35 | T1 | T1 vs C | O3 | Medior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior, at Sprints 1-12. | p. 14 ✓ “AI users show smaller deviations in several panels, but this is not universal: in the late period the AI MAD is higher than the non-AI MAD for juniors” |
| E36 | T1 | T1 vs C | O4 | Medior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior, at Sprints 1-12. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |
| E37 | T1 | T1 vs C | O1 | Medior | Sprints 13-24 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior, at Sprints 13-24. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E38 | T1 | T1 vs C | O2 | Medior | Sprints 13-24 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior, at Sprints 13-24. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E39 | T1 | T1 vs C | O3 | Medior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior, at Sprints 13-24. | p. 14 ✓ “in the late period the AI MAD is higher than the non-AI MAD for juniors (1.90 vs. 1.64) and mediors (5.35 vs. 1.56).” |
| E40 | T1 | T1 vs C | O4 | Medior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior, at Sprints 13-24. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |
| E41 | T1 | T1 vs C | O1 | Senior | Sprints 1-12 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior, at Sprints 1-12. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E42 | T1 | T1 vs C | O2 | Senior | Sprints 1-12 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior, at Sprints 1-12. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E43 | T1 | T1 vs C | O3 | Senior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior, at Sprints 1-12. | p. 14 ✓ “AI users show smaller deviations in several panels, but this is not universal: in the late period the AI MAD is higher than the non-AI MAD for juniors” |
| E44 | T1 | T1 vs C | O4 | Senior | Sprints 1-12 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior, at Sprints 1-12. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |
| E45 | T1 | T1 vs C | O1 | Senior | Sprints 13-24 | ai_vs_no_ai |  | Figure 7 | In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior, at Sprints 13-24. | p. 11 ✓ “Figure 7: Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.” |
| E46 | T1 | T1 vs C | O2 | Senior | Sprints 13-24 | ai_vs_no_ai |  | Figure 8 | In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior, at Sprints 13-24. | p. 12 ✓ “Figure 8: The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right).” |
| E47 | T1 | T1 vs C | O3 | Senior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior, at Sprints 13-24. | p. 14 ✓ “AI users show smaller deviations in several panels, but this is not universal: in the late period the AI MAD is higher than the non-AI MAD for juniors” |
| E48 | T1 | T1 vs C | O4 | Senior | Sprints 13-24 | ai_vs_no_ai |  |  | In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior, at Sprints 13-24. | p. 15 ✓ “MAD patterns vary by seniority; only the junior panels show a clear improvement in AI-versus-control dispersion over time.” |

## b. The exhibits as printed

### Table 1 (p. 4) — Identified agile productivity metrics by SDLC phases and Job roles.

Cells found on the page: 0/0 (empty).

| SDLC Phase | Scrum Master | Business Analyst | Software Engineer | DevOps Engineer | Quality Assurance |
|---|---|---|---|---|---|
| Requirements | - | Time in requirements | - | - | Test case creation |
| Design | - | - | - | Arch. Review time | - |
| Development | Velocity / Sprint goal success | - | Velocity | Deploy freq. | - |
| Testing | - | - | - | - | Test execution time |
| Deployment | - | - | - | Lead time for change | - |
| Maintenance | - | - | - | Mean time to rec. | - |
| Overall | Cycle time | Cycle time | Cycle time | Cycle time | Cycle time |

### Table 2 (p. 6) — Our dataset provides software engineers from three different levels of seniority. Some of them are using AI, while others are not. 367 of them were filtered out as they registered no values during the measurements.

Cells found on the page: 11/15 (table_cells).

|  | Junior | Medior | Senior | Unknown | Total |
|---|---|---|---|---|---|
| AI Yes | 9 | 25 | 158 | 0 | 192 |
| No AI | 27 | 112 | 349 | 387 | 875 |
| Total | 36 | 137 | 507 | 387 | 1067 |

### Table 3 (p. 9) — Cycle time (CT) and average story point (SP) values for different seniority levels for groups of software engineers not using AI and using AI.

Cells found on the page: 16/36 (not_found).

| Seniority | Group | CT mean | CT median | CT MAD | SP mean | SP median | SP MAD |
|---|---|---|---|---|---|---|---|
| Junior | No AI | 9.79 | 5.10 | 1.74 | 4.45 | 3.94 | 1.52 |
| Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62 |
| Medior | No AI | 6.49 | 5.56 | 1.69 | 4.90 | 4.46 | 1.52 |
| Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72 |
| Senior | No AI | 9.68 | 6.14 | 1.89 | 5.11 | 4.74 | 1.47 |
| Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89 |

### Table 4 (p. 11) — Cycle time (CT) and average story point (SP) values for different subintervals of our measurements.

Cells found on the page: 35/40 (table_cells).

| Interval | Group | CT mean | CT median | CT MAD | SP mean | SP median | SP MAD |
|---|---|---|---|---|---|---|---|
| Sprint 1–12 | No AI | 7.50 | 5.63 | 1.79 | 4.73 | 4.37 | 1.52 |
| Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96 |
| Change | No AI | +34% | +3% | +6% | +6% | -4% | -6% |
| Change | AI Yes | +109% | +1% | +27% | +55% | +13% | +8% |
| Sprint 13–24 | No AI | 10.05 | 5.82 | 1.90 | 4.99 | 4.18 | 1.42 |
| Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04 |

### Figure 1 (p. 5) — Frequency of Sprints with zero values for SP. N σ 0 = 24 cases have been removed from the dataset as being extremes, while lower values were kept to keep consistency.

Bar chart visualizing the frequency of zero values across sprints.

### Figure 2 (p. 6) — The gathering process and structure of the studied industrial data. Based on the provided raw data and seniority levels, the data is labeled according to software engineers’ seniority and their AI usage. Finally our metrics are derived.

A process diagram depicting data extraction, filtering, labeling, and metrics derivation.

### Figure 3 (p. 7) — D sd E and D cd E plotted for each software engineer. Filled markers show the ones using AI, while empty markers are for the ones not using AI. Green, orange, blue and gray colors are respectively for junior, medior, senior and unknown seniority levels. The top figure shows the whole dataset in full and zoomed view, while bottom figures show the same dataset split by AI usage. On the figure note the overall heterogeneity and extreme outliers of the raw dataset as initial overview. The visually implied clustering and performance differences are evaluated with formal statistical methods in section IV-D.

Scatter plots of average cycle time against average story points by seniority and AI use.

### Figure 4 (p. 8) — The histograms and boxplots of both metrics for all software engineers. The outer figures are for the whole dataset, while insets are zooming on the majority for better presentation. The boxplots present the middle half of the datasets, the medians and averages.

Histograms and boxplots showing the distributions of cycle times and story points for AI and non-AI users.

### Figure 5 (p. 9) — Cycle time (left) and Story point (right) values from our measurements for different levels of seniority levels (junior, medior and senior from top to bottom respectively). Boxplots show again the middle half of the datasets, the medians and averages. Though the extreme values of medior software engineers lead the boxes span out of the subfigures intentionally we kept the y axis sizes similar to keep results comparable.

Panels containing histograms and boxplots separated by junior, medior, and senior levels.

### Figure 6 (p. 10) — Distributions and boxplots of Cycle Time (top row) and average Story Points delivered (bottom row) for all software engineers during Sprints 1–12 (left column) and Sprints 13–24 (right column), stratified by AI usage. Outer histograms show the complete distributions, while inset plots zoom into the ranges containing the majority of observations.

Histograms and boxplots evaluating throughput metrics separated by the first 12 and the last 12 sprints.

### Figure 7 (p. 11) — Cycle Time distributions and boxplots for AI and non-AI software engineers during Sprints 1–12 (left) and Sprints 13–24 (right), stratified by seniority: Junior, Medior, and Senior from top to bottom.

Histograms and boxplots for Cycle Time separated by both timeframe and seniority.

### Figure 8 (p. 12) — The histograms and boxplots of the story points delivered by software engineers for the first 12 sprints (left) and for the last 12 sprints (right). The seniority levels change from the top to the bottom as junior, medior and senior respectively.

Histograms and boxplots for Story Points delivered separated by timeframe and seniority.

### Numbers stated in the text

- p. 1 ✓ “According to a note published by IMF in 2024 ‘‘Almost 40 percent of global employment is exposed to AI’’ [1].” — percentage of global employment exposed to AI
- p. 2 ✓ “Brynjolfsson et al. in[11] have found in 2023 that the use of AI tools during customer support can increase the measured issues resolved per hour, by 14% on average.” — average increase in customer support issue resolution using AI
- p. 2 ✓ “Moreover they have also pointed out that low-skilled/junior employees have shown up to 34% improvement while experienced and highly skilled workers’ productivity barely increased.” — productivity improvement for low-skilled/junior employees
- p. 2 ✓ “Pend et al. in 2023 for example have measured a 55.8% increase on speed for an exact and easy task [12].” — speed increase on an exact and easy task using AI
- p. 2 ✓ “In their research they found that about 1/4 of the examined code snippets contained some form of weakness.” — proportion of code snippets containing weaknesses
- p. 2 ✓ “While even the perceptions based on the state-of-the-art results and the developers themselves predicted about 20% increase in productivity before and also after completing the tasks, the final measures showed a different picture.” — predicted increase in productivity by developers
- p. 4 ✓ “where i is one of the N = 24 iterations from one of the 6 program increments (PI) studied in our research and |Bσ i | is the number of tasks in the set of backlog tasks (B σ i ) delivered by software engineer σ in iteration i.” — iterations and program increments studied in the research
- p. 5 ✓ “While N 0 0 = N = 24 cases have been left out by definition, in the remaining dataset 60 + 96 = 156 cases have been found where software engineer σ reported data only once or twice (see Figure 1).” — cases of software engineers reporting data infrequently
- p. 5 ✓ “The data we have received is based on a set of software development projects spanning across 131 software delivery teams led by EPAM Systems across multiple global international entities (and not all engineers in the dataset were employed by the same entity).” — number of software delivery teams included in the dataset
- p. 5 ✓ “Nevertheless, the raw data required for the metrics defined in Section III-A were properly registered across 24 iterations split into 6 program increments.” — data registration iterations and program increments
- p. 5 ✓ “The original raw dataset contained data for 1434 software engineers of various primary roles within the SDLC.” — total number of software engineers in the raw dataset
- p. 5 ✓ “In order to avoid measurement bias resulted by those software engineers who have not registered any non-zero values during the measurement (367).” — number of software engineers excluded for reporting only zero values
- p. 6 ✓ “the measurements. with at least 1 reported story point are considered” — inclusion threshold based on reported story points
- p. 6 ✓ “As a part of the cleaning and pre-processing the data 680 of them have been successfully labeled as junior (36), medior (137), or senior (507).” — sample sizes of engineers labeled by seniority level
- p. 6 ✓ “Among the software engineers with identified seniority levels (680), the breakdown of AI users vs. non-AI users yields subgroups of 192 and 488 software engineers respectively.” — subgroups of AI users and non-AI users among labeled engineers
- p. 6 ✓ “From each software engineer the above mentioned metrics have been registered through Rally from July 17, 2023 till January 11, 2025 on program increment (PI) and sprint level (2 weeks in most cases).” — data registration timeframe and common sprint length
- p. 6 ✓ “Thus our window of investigation has been narrowed to the about one year long interval starting at September 25, 2023 and ending at September 21, 2024 through 24 sprints.” — narrowed interval and number of sprints for the investigation
- p. 6 ✓ “At a significance level of α = 0.01 and with 1067 observations, the critical r value for a two-tailed test is approximately 0.0788.” — statistical significance criteria used for the correlation test
- p. 8 ✓ “At fist glance the sample mean of the average cycle times seems to be higher for AI users (10.82 vs. 8.97).” — sample mean of average cycle times between AI and non-AI users
- p. 8 ✓ “The result of the hypothesis test shows that, at a significance level of α = 0.05, the obtained test statistic (t = 0.861) does not exceed the critical value (t 0 = 1.653).” — hypothesis test result for cycle times
- p. 8 ✓ “Moreover the median shows that the majority of the AI using set of developers is slightly faster (5.30 vs. 5.86).” — median comparison for cycle times between AI and non-AI developers
- p. 8 ✓ “The MAD around the median of AI users (0.95 for CT and 0.98 for SP) is smaller than those who are not using AI (1.90 for CT and 1.47 for SP), which suggests that, following the introduction of AI, the software engineers’ performance gets more uniform (with fewer instances of extremely high or low values).” — median absolute deviations for AI and non-AI users
- p. 8 ✓ “The MAD clearly decreases for AI users here again, while the medians show only 0.27 story point difference.” — difference in story point medians between groups
- p. 9 ✓ “The most promising results are shown for the mediors’ data (average SP increases from 4.90 to 27.84 while median SP increases from 4.46 to 5.16, even though this is the set that is the most affected by the pollution of extremes resulting in the increase of the deviation values (see Table 3).” — average and median story point increases for medior engineers
- p. 10 ✓ “The p-values calculated for the junior, medior, and senior groups, were as follows: 0.008, 0.030, and 0.058 respectively.” — p-values for median story point differences by seniority group
- p. 10 ✓ “The first set contains data from the first 12 sprints of the measurements, while the second contains data from the last 12 sprints.” — division of the study timeframe into two halves
- p. 11 ✓ “As shown, the median cycle time is lower for AI users than for non-AI users in both measurement periods, with the relative difference changing from −9% in Sprints 1–12 to −11% in Sprints 13–24, even while extreme data points substantially affect the averages.” — relative difference in median cycle times over the two periods
- p. 11 ✓ “In contrast, the ‘‘not using AI’’ control group does not show a natural productivity increase in the medians across the two periods: median CT increases from 5.63 to 5.82 days, while median SP decreases from 4.37 to 4.18.” — median metric changes across the two periods for the control group
- p. 11 ✓ “As another important note, the aggregate averages do not show decreasing cycle times: mean CT increases from 7.50 to 10.05 for non-AI users and from 5.43 to 11.37 for AI users between the two periods.” — mean cycle time shifts across the two periods
- p. 12 ✓ “medior and senior respectively. stable for non-AI users (4.73 to 4.99), while it increases for AI users from 4.07 to 6.31” — mean story points comparison across the two periods
- p. 12 ✓ “For AI users, median CT increases from 5.46 to 7.55 for juniors and from 4.84 to 10.17 for mediors, while it decreases slightly from 5.15 to 5.11 for seniors.” — median cycle time changes by seniority for AI users
- p. 12 ✓ “AI users show smaller deviations in several panels, but this is not universal: in the late period the AI MAD is higher than the non-AI MAD for juniors (1.90 vs. 1.64) and mediors (5.35 vs. 1.56).” — MAD deviations in the late period for juniors and mediors
- p. 13 ✓ “Our study is based on real industrial data including records from hundreds of software engineers through a 24-sprint window spanning approximately one year of projects between September 2023 and January 2025.” — study scale and time scope
- p. 13 ✓ “A more realistic prognosis for software engineers (and not for the overall pipeline) is to get an about 5%–10% increase for medior to senior software engineers that have substantial experience with AI tools.” — projected realistic productivity increase for experienced software engineers

## c. The estimates mapped to the estimands

### E1 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_main | main | text | Median cycle time |  | 5.86 |  |  | 5.3 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “Moreover the median shows that the majority of the AI using set of developers is slightly faster (5.30 vs. 5.86).” |  |
| E1_supp | supporting | text | Mean cycle time |  | 8.97 |  |  | 10.82 |  |  |  |  |  |  |  |  |  |  | t = 0.861 |  | p. 8 ✓ “At fist glance the sample mean of the average cycle times seems to be higher for AI users (10.82 vs. 8.97). The result of the hypothesis test shows that, at a significance level of α = 0.05, the obtained test statistic (t = 0.861) does not exceed the critical value (t 0 = 1.653).” |  |

*Why E1_main is the main estimate:* Authors state median is used instead of average to better reflect the majority.

### E2 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_main | main | text | Median story point difference |  |  |  |  |  |  |  | 0.27 | 0.27 | other | story points |  |  |  |  |  |  | p. 8 ✓ “The MAD clearly decreases for AI users here again, while the medians show only 0.27 story point difference.” |  |

*Why E2_main is the main estimate:* Median is used to mitigate the effect of extremes.

### E3 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E3_main | main | text | Median absolute deviation of cycle time |  | 1.9 |  |  | 0.95 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “The MAD around the median of AI users (0.95 for CT and 0.98 for SP) is smaller than those who are not using AI (1.90 for CT and 1.47 for SP)” |  |

*Why E3_main is the main estimate:* MAD is the primary metric presented for output variance.

### E4 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for the full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E4_main | main | text | Median absolute deviation of story points |  | 1.47 |  |  | 0.98 |  |  |  |  |  |  |  |  |  |  |  |  | p. 8 ✓ “The MAD around the median of AI users (0.95 for CT and 0.98 for SP) is smaller than those who are not using AI (1.90 for CT and 1.47 for SP)” |  |

*Why E4_main is the main estimate:* MAD is the primary metric presented for output variance.

### E5 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E5_main | main | Table 3, col CT median, row Junior AI Yes | Median cycle time |  | 5.1 |  |  | 5.59 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” |  |
| E5_supp | supporting | Table 3, col CT mean, row Junior AI Yes | Mean cycle time |  | 9.79 |  |  | 6.22 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” |  |

*Why E5_main is the main estimate:* Median is the preferred central tendency metric.

### E6 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E6_main | main | Table 3, col SP median, row Junior AI Yes | Median story points delivered |  | 3.94 |  |  | 2.17 |  |  |  |  |  |  |  |  | 0.008 |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” | p. 10 ✓ “The p-values calculated for the junior, medior, and senior groups, were as follows: 0.008, 0.030, and 0.058 respectively.” |
| E6_supp | supporting | Table 3, col SP mean, row Junior AI Yes | Mean story points delivered |  | 4.45 |  |  | 3.08 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” |  |

*Why E6_main is the main estimate:* Median is the preferred central tendency metric.

### E7 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E7_main | main | Table 3, col CT MAD, row Junior AI Yes | Median absolute deviation of cycle time |  | 1.74 |  |  | 1.23 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” |  |

*Why E7_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E8 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E8_main | main | Table 3, col SP MAD, row Junior AI Yes | Median absolute deviation of story points |  | 1.52 |  |  | 0.62 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Junior \| AI Yes \| 6.22 \| 5.59 \| 1.23 \| 3.08 \| 2.17 \| 0.62” |  |

*Why E8_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E9 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_main | main | Table 3, col CT median, row Medior AI Yes | Median cycle time |  | 5.56 |  |  | 5.88 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” |  |
| E9_supp | supporting | Table 3, col CT mean, row Medior AI Yes | Mean cycle time |  | 6.49 |  |  | 14.28 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” |  |

*Why E9_main is the main estimate:* Median is the preferred central tendency metric.

### E10 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E10_main | main | Table 3, col SP median, row Medior AI Yes | Median story points delivered |  | 4.46 |  |  | 5.16 |  |  |  |  |  |  |  |  | 0.03 |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” | p. 10 ✓ “The p-values calculated for the junior, medior, and senior groups, were as follows: 0.008, 0.030, and 0.058 respectively.” |
| E10_supp | supporting | Table 3, col SP mean, row Medior AI Yes | Mean story points delivered |  | 4.9 |  |  | 27.84 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” |  |

*Why E10_main is the main estimate:* Median is the preferred central tendency metric.

### E11 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E11_main | main | Table 3, col CT MAD, row Medior AI Yes | Median absolute deviation of cycle time |  | 1.69 |  |  | 1.16 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” |  |

*Why E11_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E12 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E12_main | main | Table 3, col SP MAD, row Medior AI Yes | Median absolute deviation of story points |  | 1.52 |  |  | 1.72 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Medior \| AI Yes \| 14.28 \| 5.88 \| 1.16 \| 27.84 \| 5.16 \| 1.72” |  |

*Why E12_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E13 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E13_main | main | Table 3, col CT median, row Senior AI Yes | Median cycle time |  | 6.14 |  |  | 5.15 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” |  |
| E13_supp | supporting | Table 3, col CT mean, row Senior AI Yes | Mean cycle time |  | 9.68 |  |  | 10.66 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” |  |

*Why E13_main is the main estimate:* Median is the preferred central tendency metric.

### E14 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E14_main | main | Table 3, col SP median, row Senior AI Yes | Median story points delivered |  | 4.74 |  |  | 4.76 |  |  |  |  |  |  |  |  | 0.058 |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” | p. 10 ✓ “The p-values calculated for the junior, medior, and senior groups, were as follows: 0.008, 0.030, and 0.058 respectively.” |
| E14_supp | supporting | Table 3, col SP mean, row Senior AI Yes | Mean story points delivered |  | 5.11 |  |  | 5.6 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” |  |

*Why E14_main is the main estimate:* Median is the preferred central tendency metric.

### E15 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E15_main | main | Table 3, col CT MAD, row Senior AI Yes | Median absolute deviation of cycle time |  | 1.89 |  |  | 0.85 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” |  |

*Why E15_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E16 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_main | main | Table 3, col SP MAD, row Senior AI Yes | Median absolute deviation of story points |  | 1.47 |  |  | 0.89 |  |  |  |  |  |  |  |  |  |  |  |  | p. 9 ✗ “Senior \| AI Yes \| 10.66 \| 5.15 \| 0.85 \| 5.60 \| 4.76 \| 0.89” |  |

*Why E16_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E17 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, at Sprints 1-12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_main | main | Table 4, col CT median, row Sprint 1–12 AI Yes | Median cycle time |  | 5.63 |  |  | 5.12 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |
| E17_supp | supporting | Table 4, col CT mean, row Sprint 1–12 AI Yes | Mean cycle time |  | 7.5 |  |  | 5.43 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |

*Why E17_main is the main estimate:* Median is the preferred central tendency metric.

### E18 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, at Sprints 1-12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_main | main | Table 4, col SP median, row Sprint 1–12 AI Yes | Median story points delivered |  | 4.37 |  |  | 3.67 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |
| E18_supp | supporting | Table 4, col SP mean, row Sprint 1–12 AI Yes | Mean story points delivered |  | 4.73 |  |  | 4.07 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |

*Why E18_main is the main estimate:* Median is the preferred central tendency metric.

### E19 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, at Sprints 1-12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E19_main | main | Table 4, col CT MAD, row Sprint 1–12 AI Yes | Median absolute deviation of cycle time |  | 1.79 |  |  | 0.86 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |

*Why E19_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E20 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, at Sprints 1-12.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E20_main | main | Table 4, col SP MAD, row Sprint 1–12 AI Yes | Median absolute deviation of story points |  | 1.52 |  |  | 0.96 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 1–12 \| AI Yes \| 5.43 \| 5.12 \| 0.86 \| 4.07 \| 3.67 \| 0.96” |  |

*Why E20_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E21 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E21_main | main | Table 4, col CT median, row Sprint 13–24 AI Yes | Median cycle time |  | 5.82 |  |  | 5.15 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |
| E21_supp | supporting | Table 4, col CT mean, row Sprint 13–24 AI Yes | Mean cycle time |  | 10.05 |  |  | 11.37 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |

*Why E21_main is the main estimate:* Median is the preferred central tendency metric.

### E22 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E22_main | main | Table 4, col SP median, row Sprint 13–24 AI Yes | Median story points delivered |  | 4.18 |  |  | 4.14 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |
| E22_supp | supporting | Table 4, col SP mean, row Sprint 13–24 AI Yes | Mean story points delivered |  | 4.99 |  |  | 6.31 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |

*Why E22_main is the main estimate:* Median is the preferred central tendency metric.

### E23 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E23_main | main | Table 4, col CT MAD, row Sprint 13–24 AI Yes | Median absolute deviation of cycle time |  | 1.9 |  |  | 1.09 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |

*Why E23_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E24 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E24_main | main | Table 4, col SP MAD, row Sprint 13–24 AI Yes | Median absolute deviation of story points |  | 1.42 |  |  | 1.04 |  |  |  |  |  |  |  |  |  |  |  |  | p. 11 ✗ “Sprint 13–24 \| AI Yes \| 11.37 \| 5.15 \| 1.09 \| 6.31 \| 4.14 \| 1.04” |  |

*Why E24_main is the main estimate:* MAD is the sole metric reported for dispersion.

### E25 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior, at Sprints 1-12.

*No estimate mapped.*

### E26 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior, at Sprints 1-12.

*No estimate mapped.*

### E27 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior, at Sprints 1-12.

*No estimate mapped.*

### E28 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior, at Sprints 1-12.

*No estimate mapped.*

### E29 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Junior, at Sprints 13-24.

*No estimate mapped.*

### E30 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Junior, at Sprints 13-24.

*No estimate mapped.*

### E31 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Junior, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E31_main | main | text | Median absolute deviation of cycle time |  | 1.64 |  |  | 1.9 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “in the late period the AI MAD is higher than the non-AI MAD for juniors (1.90 vs. 1.64) and mediors (5.35 vs. 1.56).” |  |

*Why E31_main is the main estimate:* Only specification reported for this estimand.

### E32 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Junior, at Sprints 13-24.

*No estimate mapped.*

### E33 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior, at Sprints 1-12.

*No estimate mapped.*

### E34 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior, at Sprints 1-12.

*No estimate mapped.*

### E35 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior, at Sprints 1-12.

*No estimate mapped.*

### E36 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior, at Sprints 1-12.

*No estimate mapped.*

### E37 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Medior, at Sprints 13-24.

*No estimate mapped.*

### E38 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Medior, at Sprints 13-24.

*No estimate mapped.*

### E39 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Medior, at Sprints 13-24.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E39_main | main | text | Median absolute deviation of cycle time |  | 1.56 |  |  | 5.35 |  |  |  |  |  |  |  |  |  |  |  |  | p. 12 ✓ “in the late period the AI MAD is higher than the non-AI MAD for juniors (1.90 vs. 1.64) and mediors (5.35 vs. 1.56).” |  |

*Why E39_main is the main estimate:* Only specification reported for this estimand.

### E40 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Medior, at Sprints 13-24.

*No estimate mapped.*

### E41 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior, at Sprints 1-12.

*No estimate mapped.*

### E42 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior, at Sprints 1-12.

*No estimate mapped.*

### E43 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior, at Sprints 1-12.

*No estimate mapped.*

### E44 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior, at Sprints 1-12.

*No estimate mapped.*

### E45 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time, for Senior, at Sprints 13-24.

*No estimate mapped.*

### E46 — In Software engineering tasks, AI users versus Non-AI users on Story Points delivered, for Senior, at Sprints 13-24.

*No estimate mapped.*

### E47 — In Software engineering tasks, AI users versus Non-AI users on Cycle Time Absolute Deviation, for Senior, at Sprints 13-24.

*No estimate mapped.*

### E48 — In Software engineering tasks, AI users versus Non-AI users on Story Points Absolute Deviation, for Senior, at Sprints 13-24.

*No estimate mapped.*

### Estimands without a number

- E25: Figure 7 plots the distributions and boxplots for Cycle Time of Juniors in Sprints 1-12, but prints no numbers.
- E26: Figure 8 plots the distributions and boxplots for Story Points of Juniors in Sprints 1-12, but prints no numbers.
- E27: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E28: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E29: Figure 7 plots the distributions and boxplots for Cycle Time of Juniors in Sprints 13-24, but prints no numbers.
- E30: Figure 8 plots the distributions and boxplots for Story Points of Juniors in Sprints 13-24, but prints no numbers.
- E32: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E33: Figure 7 plots the distributions and boxplots for Cycle Time of Mediors in Sprints 1-12, but prints no numbers.
- E34: Figure 8 plots the distributions and boxplots for Story Points of Mediors in Sprints 1-12, but prints no numbers.
- E35: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E36: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E37: Figure 7 plots the distributions and boxplots for Cycle Time of Mediors in Sprints 13-24, but prints no numbers.
- E38: Figure 8 plots the distributions and boxplots for Story Points of Mediors in Sprints 13-24, but prints no numbers.
- E40: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E41: Figure 7 plots the distributions and boxplots for Cycle Time of Seniors in Sprints 1-12, but prints no numbers.
- E42: Figure 8 plots the distributions and boxplots for Story Points of Seniors in Sprints 1-12, but prints no numbers.
- E43: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E44: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E45: Figure 7 plots the distributions and boxplots for Cycle Time of Seniors in Sprints 13-24, but prints no numbers.
- E46: Figure 8 plots the distributions and boxplots for Story Points of Seniors in Sprints 13-24, but prints no numbers.
- E47: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.
- E48: The text discusses MAD patterns for subgroups but prints no numbers for this group and horizon.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, row Change: Percentage change across sprints for each group.

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 5 ✓) |
| research_design | "observational" (p. 13 ✓) |
| identification_strategy | "none" (p. 9 ✗) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 2 ✓) |
| data_source | ["private_admin_data"] (p. 5 ✓) |
| period_start_year | 2023 (p. 6 ✓) |
| period_start_month | 9 |
| period_end_year | 2024 (p. 6 ✓) |
| period_end_month | 9 |
| sample_size | 680 (p. 6 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "software engineering tasks" |
| task_label | "programming" (p. 5 ✓) |
| soc_major_group | "15" (p. 6 ✓) |
| task_structure | "open_ended" (p. 4 ✓) |
| task_embodiment | "remote" (p. 5 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Non-AI users" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 6 ✓) |
| sample_population | "software engineers" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 488 (p. 6 ✓) |
| arm_description | "Worked without Generative AI tools." (p. 6 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "AI users" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "software engineers" (p. 6 ✓) |
| sample_population_type | "professionals_in_domain" (p. 6 ✓) |
| sample_expertise | "expert" (p. 6 ✓) |
| sample_representativeness | "non_representative_sample" (p. 5 ✓) |
| countries | ["online, unspecified"] (p. 5 ✓) |
| n_arm | 192 (p. 6 ✓) |
| arm_description | "Actively used GenAI tools (Copilot) and completed mandatory hands-on training." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "copilot" (p. 6 ✓) |
| ai_role | "open_ended_assistance" (p. 6 ✓) |
| ai_use_required | "optional" (p. 6 ✓) |
| is_agentic | false (p. 3 ✓) |
| ai_measure | "observed_usage" (p. 6 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 63 result row(s) (26 reference-arm rows, 52 marked main). Quotes found: 61/136.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Cycle Time | full sample |  | reference | ✓ |  | 5.86 |  |  |  |  | text |
| T1 | T1 | C | Cycle Time | full sample |  | main | ✓ |  | 5.3 |  |  |  |  | text |
| T1 | T1 | C | Cycle Time | full sample |  | supporting |  |  | 10.82 |  |  |  |  | text |
| T1 | C |  | Story Points delivered | full sample |  | reference | ✓ |  |  |  |  |  |  | text |
| T1 | T1 | C | Story Points delivered | full sample |  | main | ✓ |  |  |  | 0.27 |  |  | text |
| T1 | C |  | Cycle Time Absolute Deviation | full sample |  | reference | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | T1 | C | Cycle Time Absolute Deviation | full sample |  | main | ✓ |  | 0.95 |  |  |  |  | text |
| T1 | C |  | Story Points Absolute Deviation | full sample |  | reference | ✓ |  | 1.47 |  |  |  |  | text |
| T1 | T1 | C | Story Points Absolute Deviation | full sample |  | main | ✓ |  | 0.98 |  |  |  |  | text |
| T1 | C |  | Cycle Time | Junior |  | reference | ✓ |  | 5.1 |  |  |  |  | Table 3, col CT median, row Junior AI Yes |
| T1 | T1 | C | Cycle Time | Junior |  | main | ✓ |  | 5.59 |  |  |  |  | Table 3, col CT median, row Junior AI Yes |
| T1 | T1 | C | Cycle Time | Junior |  | supporting |  |  | 6.22 |  |  |  |  | Table 3, col CT mean, row Junior AI Yes |
| T1 | C |  | Story Points delivered | Junior |  | reference | ✓ |  | 3.94 |  |  |  |  | Table 3, col SP median, row Junior AI Yes |
| T1 | T1 | C | Story Points delivered | Junior |  | main | ✓ |  | 2.17 |  |  |  | 0.008 | Table 3, col SP median, row Junior AI Yes |
| T1 | T1 | C | Story Points delivered | Junior |  | supporting |  |  | 3.08 |  |  |  |  | Table 3, col SP mean, row Junior AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | Junior |  | reference | ✓ |  | 1.74 |  |  |  |  | Table 3, col CT MAD, row Junior AI Yes |
| T1 | T1 | C | Cycle Time Absolute Deviation | Junior |  | main | ✓ |  | 1.23 |  |  |  |  | Table 3, col CT MAD, row Junior AI Yes |
| T1 | C |  | Story Points Absolute Deviation | Junior |  | reference | ✓ |  | 1.52 |  |  |  |  | Table 3, col SP MAD, row Junior AI Yes |
| T1 | T1 | C | Story Points Absolute Deviation | Junior |  | main | ✓ |  | 0.62 |  |  |  |  | Table 3, col SP MAD, row Junior AI Yes |
| T1 | C |  | Cycle Time | Medior |  | reference | ✓ |  | 5.56 |  |  |  |  | Table 3, col CT median, row Medior AI Yes |
| T1 | T1 | C | Cycle Time | Medior |  | main | ✓ |  | 5.88 |  |  |  |  | Table 3, col CT median, row Medior AI Yes |
| T1 | T1 | C | Cycle Time | Medior |  | supporting |  |  | 14.28 |  |  |  |  | Table 3, col CT mean, row Medior AI Yes |
| T1 | C |  | Story Points delivered | Medior |  | reference | ✓ |  | 4.46 |  |  |  |  | Table 3, col SP median, row Medior AI Yes |
| T1 | T1 | C | Story Points delivered | Medior |  | main | ✓ |  | 5.16 |  |  |  | 0.03 | Table 3, col SP median, row Medior AI Yes |
| T1 | T1 | C | Story Points delivered | Medior |  | supporting |  |  | 27.84 |  |  |  |  | Table 3, col SP mean, row Medior AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | Medior |  | reference | ✓ |  | 1.69 |  |  |  |  | Table 3, col CT MAD, row Medior AI Yes |
| T1 | T1 | C | Cycle Time Absolute Deviation | Medior |  | main | ✓ |  | 1.16 |  |  |  |  | Table 3, col CT MAD, row Medior AI Yes |
| T1 | C |  | Story Points Absolute Deviation | Medior |  | reference | ✓ |  | 1.52 |  |  |  |  | Table 3, col SP MAD, row Medior AI Yes |
| T1 | T1 | C | Story Points Absolute Deviation | Medior |  | main | ✓ |  | 1.72 |  |  |  |  | Table 3, col SP MAD, row Medior AI Yes |
| T1 | C |  | Cycle Time | Senior |  | reference | ✓ |  | 6.14 |  |  |  |  | Table 3, col CT median, row Senior AI Yes |
| T1 | T1 | C | Cycle Time | Senior |  | main | ✓ |  | 5.15 |  |  |  |  | Table 3, col CT median, row Senior AI Yes |
| T1 | T1 | C | Cycle Time | Senior |  | supporting |  |  | 10.66 |  |  |  |  | Table 3, col CT mean, row Senior AI Yes |
| T1 | C |  | Story Points delivered | Senior |  | reference | ✓ |  | 4.74 |  |  |  |  | Table 3, col SP median, row Senior AI Yes |
| T1 | T1 | C | Story Points delivered | Senior |  | main | ✓ |  | 4.76 |  |  |  | 0.058 | Table 3, col SP median, row Senior AI Yes |
| T1 | T1 | C | Story Points delivered | Senior |  | supporting |  |  | 5.6 |  |  |  |  | Table 3, col SP mean, row Senior AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | Senior |  | reference | ✓ |  | 1.89 |  |  |  |  | Table 3, col CT MAD, row Senior AI Yes |
| T1 | T1 | C | Cycle Time Absolute Deviation | Senior |  | main | ✓ |  | 0.85 |  |  |  |  | Table 3, col CT MAD, row Senior AI Yes |
| T1 | C |  | Story Points Absolute Deviation | Senior |  | reference | ✓ |  | 1.47 |  |  |  |  | Table 3, col SP MAD, row Senior AI Yes |
| T1 | T1 | C | Story Points Absolute Deviation | Senior |  | main | ✓ |  | 0.89 |  |  |  |  | Table 3, col SP MAD, row Senior AI Yes |
| T1 | C |  | Cycle Time | full sample | Sprints 1-12 | reference | ✓ |  | 5.63 |  |  |  |  | Table 4, col CT median, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Cycle Time | full sample | Sprints 1-12 | main | ✓ |  | 5.12 |  |  |  |  | Table 4, col CT median, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Cycle Time | full sample | Sprints 1-12 | supporting |  |  | 5.43 |  |  |  |  | Table 4, col CT mean, row Sprint 1–12 AI Yes |
| T1 | C |  | Story Points delivered | full sample | Sprints 1-12 | reference | ✓ |  | 4.37 |  |  |  |  | Table 4, col SP median, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Story Points delivered | full sample | Sprints 1-12 | main | ✓ |  | 3.67 |  |  |  |  | Table 4, col SP median, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Story Points delivered | full sample | Sprints 1-12 | supporting |  |  | 4.07 |  |  |  |  | Table 4, col SP mean, row Sprint 1–12 AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | full sample | Sprints 1-12 | reference | ✓ |  | 1.79 |  |  |  |  | Table 4, col CT MAD, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Cycle Time Absolute Deviation | full sample | Sprints 1-12 | main | ✓ |  | 0.86 |  |  |  |  | Table 4, col CT MAD, row Sprint 1–12 AI Yes |
| T1 | C |  | Story Points Absolute Deviation | full sample | Sprints 1-12 | reference | ✓ |  | 1.52 |  |  |  |  | Table 4, col SP MAD, row Sprint 1–12 AI Yes |
| T1 | T1 | C | Story Points Absolute Deviation | full sample | Sprints 1-12 | main | ✓ |  | 0.96 |  |  |  |  | Table 4, col SP MAD, row Sprint 1–12 AI Yes |
| T1 | C |  | Cycle Time | full sample | Sprints 13-24 | reference | ✓ |  | 5.82 |  |  |  |  | Table 4, col CT median, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Cycle Time | full sample | Sprints 13-24 | main | ✓ |  | 5.15 |  |  |  |  | Table 4, col CT median, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Cycle Time | full sample | Sprints 13-24 | supporting |  |  | 11.37 |  |  |  |  | Table 4, col CT mean, row Sprint 13–24 AI Yes |
| T1 | C |  | Story Points delivered | full sample | Sprints 13-24 | reference | ✓ |  | 4.18 |  |  |  |  | Table 4, col SP median, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Story Points delivered | full sample | Sprints 13-24 | main | ✓ |  | 4.14 |  |  |  |  | Table 4, col SP median, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Story Points delivered | full sample | Sprints 13-24 | supporting |  |  | 6.31 |  |  |  |  | Table 4, col SP mean, row Sprint 13–24 AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | full sample | Sprints 13-24 | reference | ✓ |  | 1.9 |  |  |  |  | Table 4, col CT MAD, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Cycle Time Absolute Deviation | full sample | Sprints 13-24 | main | ✓ |  | 1.09 |  |  |  |  | Table 4, col CT MAD, row Sprint 13–24 AI Yes |
| T1 | C |  | Story Points Absolute Deviation | full sample | Sprints 13-24 | reference | ✓ |  | 1.42 |  |  |  |  | Table 4, col SP MAD, row Sprint 13–24 AI Yes |
| T1 | T1 | C | Story Points Absolute Deviation | full sample | Sprints 13-24 | main | ✓ |  | 1.04 |  |  |  |  | Table 4, col SP MAD, row Sprint 13–24 AI Yes |
| T1 | C |  | Cycle Time Absolute Deviation | Junior | Sprints 13-24 | reference | ✓ |  | 1.64 |  |  |  |  | text |
| T1 | T1 | C | Cycle Time Absolute Deviation | Junior | Sprints 13-24 | main | ✓ |  | 1.9 |  |  |  |  | text |
| T1 | C |  | Cycle Time Absolute Deviation | Medior | Sprints 13-24 | reference | ✓ |  | 1.56 |  |  |  |  | text |
| T1 | T1 | C | Cycle Time Absolute Deviation | Medior | Sprints 13-24 | main | ✓ |  | 5.35 |  |  |  |  | text |

### Checks: 95 failing, 75 warnings

- **fail** `study.identification_strategy` quote_not_found: quote not found in the PDF text (p. 9): "The statistical significance of the differences between the obtained median SP values was assessed using hypothesis test"
- **fail** `tasks[0].results[9].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[10].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[10].effect` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[11].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[11].effect` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[13].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62 | The p-values calculated for the junior, medior, and senior g"
- **fail** `tasks[0].results[14].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[14].effect` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[15].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[16].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[16].effect` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[17].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[18].stats` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[18].effect` quote_not_found: quote not found in the PDF text (p. 9): "Junior | AI Yes | 6.22 | 5.59 | 1.23 | 3.08 | 2.17 | 0.62"
- **fail** `tasks[0].results[19].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[20].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[20].effect` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[21].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[21].effect` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[23].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72 | The p-values calculated for the junior, medior, and senior"
- **fail** `tasks[0].results[24].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[24].effect` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[25].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[26].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[26].effect` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[27].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[28].stats` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[28].effect` quote_not_found: quote not found in the PDF text (p. 9): "Medior | AI Yes | 14.28 | 5.88 | 1.16 | 27.84 | 5.16 | 1.72"
- **fail** `tasks[0].results[29].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[30].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[30].effect` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[31].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[31].effect` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[33].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89 | The p-values calculated for the junior, medior, and senior "
- **fail** `tasks[0].results[34].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[34].effect` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[35].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[36].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[36].effect` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[37].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[38].stats` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[38].effect` quote_not_found: quote not found in the PDF text (p. 9): "Senior | AI Yes | 10.66 | 5.15 | 0.85 | 5.60 | 4.76 | 0.89"
- **fail** `tasks[0].results[39].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[40].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[40].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[41].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[41].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[42].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[43].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[43].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[44].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[44].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[45].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[46].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[46].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[47].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[48].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[48].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 1–12 | AI Yes | 5.43 | 5.12 | 0.86 | 4.07 | 3.67 | 0.96"
- **fail** `tasks[0].results[49].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[50].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[50].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[51].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[51].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[52].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[53].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[53].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[54].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[54].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[55].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[56].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[56].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[57].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[58].stats` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[58].effect` quote_not_found: quote not found in the PDF text (p. 11): "Sprint 13–24 | AI Yes | 11.37 | 5.15 | 1.09 | 6.31 | 4.14 | 1.04"
- **fail** `tasks[0].results[9].stats:mean` number_not_in_quote: mean = 5.1 does not appear in its quote
- **fail** `tasks[0].results[12].stats:mean` number_not_in_quote: mean = 3.94 does not appear in its quote
- **fail** `tasks[0].results[15].stats:mean` number_not_in_quote: mean = 1.74 does not appear in its quote
- **fail** `tasks[0].results[17].stats:mean` number_not_in_quote: mean = 1.52 does not appear in its quote
- **fail** `tasks[0].results[19].stats:mean` number_not_in_quote: mean = 5.56 does not appear in its quote
- **fail** `tasks[0].results[22].stats:mean` number_not_in_quote: mean = 4.46 does not appear in its quote
- **fail** `tasks[0].results[25].stats:mean` number_not_in_quote: mean = 1.69 does not appear in its quote
- **fail** `tasks[0].results[27].stats:mean` number_not_in_quote: mean = 1.52 does not appear in its quote
- **fail** `tasks[0].results[29].stats:mean` number_not_in_quote: mean = 6.14 does not appear in its quote
- **fail** `tasks[0].results[32].stats:mean` number_not_in_quote: mean = 4.74 does not appear in its quote
- **fail** `tasks[0].results[35].stats:mean` number_not_in_quote: mean = 1.89 does not appear in its quote
- **fail** `tasks[0].results[37].stats:mean` number_not_in_quote: mean = 1.47 does not appear in its quote
- **fail** `tasks[0].results[39].stats:mean` number_not_in_quote: mean = 5.63 does not appear in its quote
- **fail** `tasks[0].results[42].stats:mean` number_not_in_quote: mean = 4.37 does not appear in its quote
- **fail** `tasks[0].results[45].stats:mean` number_not_in_quote: mean = 1.79 does not appear in its quote
- **fail** `tasks[0].results[47].stats:mean` number_not_in_quote: mean = 1.52 does not appear in its quote
- **fail** `tasks[0].results[49].stats:mean` number_not_in_quote: mean = 5.82 does not appear in its quote
- **fail** `tasks[0].results[52].stats:mean` number_not_in_quote: mean = 4.18 does not appear in its quote
- **fail** `tasks[0].results[55].stats:mean` number_not_in_quote: mean = 1.9 does not appear in its quote
- **fail** `tasks[0].results[57].stats:mean` number_not_in_quote: mean = 1.42 does not appear in its quote
- **warn** `estimates[E5_main]` number_not_in_source_row: mean_treat = 5.59 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E5_supp]` number_not_in_source_row: mean_treat = 6.22 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E6_main]` number_not_in_source_row: p_value = 0.008 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E6_main]` number_not_in_source_row: mean_treat = 2.17 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E6_supp]` number_not_in_source_row: mean_treat = 3.08 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E7_main]` number_not_in_source_row: mean_treat = 1.23 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E8_main]` number_not_in_source_row: mean_treat = 0.62 is not in the cited row “Junior” nor its SE row
- **warn** `estimates[E9_main]` number_not_in_source_row: mean_treat = 5.88 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E9_supp]` number_not_in_source_row: mean_treat = 14.28 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: p_value = 0.03 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E10_main]` number_not_in_source_row: mean_treat = 5.16 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E10_supp]` number_not_in_source_row: mean_treat = 27.84 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E11_main]` number_not_in_source_row: mean_treat = 1.16 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E12_main]` number_not_in_source_row: mean_treat = 1.72 is not in the cited row “Medior” nor its SE row
- **warn** `estimates[E13_main]` number_not_in_source_row: mean_treat = 5.15 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E13_supp]` number_not_in_source_row: mean_treat = 10.66 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: p_value = 0.058 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E14_main]` number_not_in_source_row: mean_treat = 4.76 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E14_supp]` number_not_in_source_row: mean_treat = 5.6 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E15_main]` number_not_in_source_row: mean_treat = 0.85 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E16_main]` number_not_in_source_row: mean_treat = 0.89 is not in the cited row “Senior” nor its SE row
- **warn** `estimates[E17_main]` number_not_in_source_row: mean_treat = 5.12 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E17_supp]` number_not_in_source_row: mean_treat = 5.43 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E18_main]` number_not_in_source_row: mean_treat = 3.67 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E18_supp]` number_not_in_source_row: mean_treat = 4.07 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E19_main]` number_not_in_source_row: mean_treat = 0.86 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E20_main]` number_not_in_source_row: mean_treat = 0.96 is not in the cited row “Sprint 1–12” nor its SE row
- **warn** `estimates[E21_main]` number_not_in_source_row: mean_treat = 5.15 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `estimates[E21_supp]` number_not_in_source_row: mean_treat = 11.37 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `estimates[E22_main]` number_not_in_source_row: mean_treat = 4.14 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `estimates[E22_supp]` number_not_in_source_row: mean_treat = 6.31 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `estimates[E23_main]` number_not_in_source_row: mean_treat = 1.09 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `estimates[E24_main]` number_not_in_source_row: mean_treat = 1.04 is not in the cited row “Sprint 13–24” nor its SE row
- **warn** `exhibits[Table 3].panels[0].rows[1]` exhibit_row_unreferenced: row “Junior” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[3]` exhibit_row_unreferenced: row “Medior” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].rows[5]` exhibit_row_unreferenced: row “Senior” of Table 3 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 3].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table 3 is never cited although the panel is in use
- **warn** `exhibits[Table 3]` exhibit_unverified: Table 3: 16 of 36 transcribed cells found on the page
- **warn** `exhibits[Table 4].panels[0].rows[1]` exhibit_row_unreferenced: row “Sprint 1–12” of Table 4 carries coefficients but no estimate cites it
- **info** `exhibits[Table 4].panels[0].rows[2]` exhibit_row_unreferenced: row “Change” of Table 4 carries coefficients but no estimate cites it
- **info** `exhibits[Table 4].panels[0].rows[3]` exhibit_row_unreferenced: row “Change” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].rows[5]` exhibit_row_unreferenced: row “Sprint 13–24” of Table 4 carries coefficients but no estimate cites it
- **warn** `exhibits[Table 4].panels[0].header[1]` exhibit_column_unreferenced: column “Group” of Table 4 is never cited although the panel is in use
- **info** `estimates[E5_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E5_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E6_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E6_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E7_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E8_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E9_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E10_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E10_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E11_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E12_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E13_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E14_supp]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- **info** `estimates[E15_main]` placement_missing: an estimate for a subgroup or a horizon with no words that place its cell there
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 4 of 4
- estimands: 48 in both runs, 0 only here, 0 only in r2
- estimates: 37 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 14/14, tasks 4/4, arms 16/16
- design cells over 0 runs and the primary: 34 agree, 0 settled by a majority (uncertainty marker), 0 unsettled (for a coder)
