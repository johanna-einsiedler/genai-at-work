# Split extraction, a trial — Beyond Code: The Multidimensional Impacts of Large Language Models in Software Development (51a593bef68f)

Four passes run 2026-11-17 08:23 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 185,096 input and 135,788 output tokens, about $2.00. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Collaborative open-source software development on GitHub | Software developers engaged in collaborative tasks on GitHub, contributing code, reviewing pull requests, discussing issues, and using programming languages. Their activities were observed across a 16-week period before, during, and after a localized ban on ChatGPT. | 88,022 active open-source software developers located in Italy, France, and Portugal | p. 18 ✓ “We collected activity data from GitHub users who listed their locations as Italy, France, or Portugal on their profiles covering a 16-week period from February 4, 2023, to May 26, 2023.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_after | Italy (Treatment Group) | Access to ChatGPT, interrupted by a 4-week complete ban | Software developers located in Italy | 21151 | p. 56 ✓ “Count Italy 21151” | p. 23 ✓ “We compare the weekly activity outcomes of users in Italy, identified based on their self-reported location on GitHub, with those in the control group (France and Portugal)” |
| T1 | T1 |  |  | France and Portugal (Control Group) | Continuous, uninterrupted access to ChatGPT throughout the 16-week observation period | Software developers located in France and Portugal |  |  | p. 23 ✓ “We compare the weekly activity outcomes of users in Italy... with those in the control group (France and Portugal)” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Productivity (Repository creations, code commits, and pull requests) | count per week | up | performance | output_count | productivity_time | worker | extracted from GitHub activity records | p. 12 ✓ “We aggregate these three activities into a composite variable, Productivity, as together, these activities are foundational to project advancement and closely associated with developer productivity.” |
| O2 | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | count per week | up | behaviour |  | other | worker | extracted from GitHub activity records | p. 12 ✓ “We aggregate these three activities into a composite variable, Knowledge Sharing, as these activities are central to enabling effective knowledge sharing among all participants” |
| O3 | Skill Acquisition (Number of new programming languages used) | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 13 ✓ “we construct the Skill Acquisition variable by tracking developers' use of new programming languages in their projects, which reflects their ongoing efforts to expand into new technical domains.” |
| O4 | Project Initiation | count per week | up | performance | output_count | productivity_time | worker | extracted from GitHub activity records (creating a repository) | p. 55 ✓ “The dependent variable is Project Initiation. On GitHub, this activity is recorded as Creating a Repository.” |
| O5 | New Programming Language Acquisition: General Purpose | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O6 | New Programming Language Acquisition: Web Development | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O7 | New Programming Language Acquisition: System Programming | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O8 | New Programming Language Acquisition: Scientific Computing | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O9 | New Programming Language Acquisition: DevOps and Configuration | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O10 | New Programming Language Acquisition: Templating and Markup | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |
| O11 | New Programming Language Acquisition: Domain-Specific | count of new programming languages | up | behaviour |  | other | worker | tracked based on the emergence of new languages in a user's repositories | p. 41 ✓ “we construct dependent variables representing the number of new programming languages from each cluster that a user employed in their projects.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Productivity, for full sample, at AfterBan (during the ban) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E2 | T1 | T1 vs C | O1 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Productivity, for full sample, at AfterLift (after the ban was lifted) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E3 | T1 | T1 vs C | O2 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterBan (during the ban) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E4 | T1 | T1 vs C | O2 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterLift (after the ban was lifted) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E5 | T1 | T1 vs C | O3 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Skill Acquisition, for full sample, at AfterBan (during the ban) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E6 | T1 | T1 vs C | O3 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 4, Table 6, Table A4 | In T1, T1 versus C on Skill Acquisition, for full sample, at AfterLift (after the ban was lifted) | p. 23 ✓ “To estimate the average treatment effect on the treated developers (ATT) for our three main dependent variables, we use a Poisson regression model” |
| E7 | T1 | T1 vs C | O1 | GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E8 | T1 | T1 vs C | O1 | GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E9 | T1 | T1 vs C | O2 | GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E10 | T1 | T1 vs C | O2 | GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E11 | T1 | T1 vs C | O3 | GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E12 | T1 | T1 vs C | O3 | GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E13 | T1 | T1 vs C | O1 | Non-GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E14 | T1 | T1 vs C | O1 | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E15 | T1 | T1 vs C | O2 | Non-GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E16 | T1 | T1 vs C | O2 | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E17 | T1 | T1 vs C | O3 | Non-GHC-covered repositories | AfterBan (during the ban) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterBan (during the ban) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E18 | T1 | T1 vs C | O3 | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 6 | In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted) | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| E19 | T1 | T1 vs C | O1 | Novice users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Novice users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E20 | T1 | T1 vs C | O1 | Novice users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Novice users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E21 | T1 | T1 vs C | O2 | Novice users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E22 | T1 | T1 vs C | O2 | Novice users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E23 | T1 | T1 vs C | O3 | Novice users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E24 | T1 | T1 vs C | O3 | Novice users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E25 | T1 | T1 vs C | O1 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Intermediate users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E26 | T1 | T1 vs C | O1 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Intermediate users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E27 | T1 | T1 vs C | O2 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E28 | T1 | T1 vs C | O2 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E29 | T1 | T1 vs C | O3 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E30 | T1 | T1 vs C | O3 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E31 | T1 | T1 vs C | O1 | Advanced users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Advanced users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E32 | T1 | T1 vs C | O1 | Advanced users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Productivity, for Advanced users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E33 | T1 | T1 vs C | O2 | Advanced users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E34 | T1 | T1 vs C | O2 | Advanced users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E35 | T1 | T1 vs C | O3 | Advanced users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterBan (during the ban) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E36 | T1 | T1 vs C | O3 | Advanced users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 7 | In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterLift (after the ban was lifted) | p. 34 ✓ “We estimate the impact of the ban and lift productivity, knowledge sharing, and skill acquisition for each experience group” |
| E37 | T1 | T1 vs C | O4 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A1 | In T1, T1 versus C on Project Initiation, for full sample, at AfterBan (during the ban) | p. 14 ✓ “we examined the initiation activities of software developers. As shown in Table A1” |
| E38 | T1 | T1 vs C | O4 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A1 | In T1, T1 versus C on Project Initiation, for full sample, at AfterLift (after the ban was lifted) | p. 14 ✓ “we examined the initiation activities of software developers. As shown in Table A1” |
| E39 | T1 | T1 vs C | O1 | full sample | Immediate Effect (first week of ban) | ai_vs_no_ai |  | Table A4 | In T1, T1 versus C on Productivity, for full sample, at Immediate Effect (first week of ban) | p. 33 ✓ “we conduct a supplementary analysis by restricting our observation window to the first week of the ban” |
| E40 | T1 | T1 vs C | O2 | full sample | Immediate Effect (first week of ban) | ai_vs_no_ai |  | Table A4 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Immediate Effect (first week of ban) | p. 33 ✓ “we conduct a supplementary analysis by restricting our observation window to the first week of the ban” |
| E41 | T1 | T1 vs C | O3 | full sample | Immediate Effect (first week of ban) | ai_vs_no_ai |  | Table A4 | In T1, T1 versus C on Skill Acquisition, for full sample, at Immediate Effect (first week of ban) | p. 33 ✓ “we conduct a supplementary analysis by restricting our observation window to the first week of the ban” |
| E42 | T1 | T1 vs C | O5 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E43 | T1 | T1 vs C | O5 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E44 | T1 | T1 vs C | O6 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E45 | T1 | T1 vs C | O6 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E46 | T1 | T1 vs C | O7 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E47 | T1 | T1 vs C | O7 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E48 | T1 | T1 vs C | O8 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E49 | T1 | T1 vs C | O8 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E50 | T1 | T1 vs C | O9 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E51 | T1 | T1 vs C | O9 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E52 | T1 | T1 vs C | O10 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E53 | T1 | T1 vs C | O10 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E54 | T1 | T1 vs C | O11 | Intermediate users | AfterBan (during the ban) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterBan (during the ban) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E55 | T1 | T1 vs C | O11 | Intermediate users | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table 9 | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterLift (after the ban was lifted) | p. 41 ✓ “we restrict this analysis to this subgroup.30 The results of this regression are presented in Table 9” |
| E56 | T1 | T1 vs C | O5 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E57 | T1 | T1 vs C | O5 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E58 | T1 | T1 vs C | O6 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E59 | T1 | T1 vs C | O6 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E60 | T1 | T1 vs C | O7 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E61 | T1 | T1 vs C | O7 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E62 | T1 | T1 vs C | O8 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E63 | T1 | T1 vs C | O8 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E64 | T1 | T1 vs C | O9 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E65 | T1 | T1 vs C | O9 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E66 | T1 | T1 vs C | O10 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E67 | T1 | T1 vs C | O10 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E68 | T1 | T1 vs C | O11 | full sample | AfterBan (during the ban) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterBan (during the ban) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E69 | T1 | T1 vs C | O11 | full sample | AfterLift (after the ban was lifted) | ai_vs_no_ai |  | Table A5 | In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterLift (after the ban was lifted) | p. 66 ✓ “we repeated the analysis using the full sample, which includes users across all experience levels. The results, shown in Table A5” |
| E70 | T1 | T1 vs C | O1 | full sample | Relative Week (-8) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E71 | T1 | T1 vs C | O1 | full sample | Relative Week (-7) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E72 | T1 | T1 vs C | O1 | full sample | Relative Week (-6) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E73 | T1 | T1 vs C | O1 | full sample | Relative Week (-5) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E74 | T1 | T1 vs C | O1 | full sample | Relative Week (-4) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E75 | T1 | T1 vs C | O1 | full sample | Relative Week (-3) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E76 | T1 | T1 vs C | O1 | full sample | Relative Week (-2) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E77 | T1 | T1 vs C | O1 | full sample | Relative Week (+1) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E78 | T1 | T1 vs C | O1 | full sample | Relative Week (+2) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E79 | T1 | T1 vs C | O1 | full sample | Relative Week (+3) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E80 | T1 | T1 vs C | O1 | full sample | Relative Week (+4) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E81 | T1 | T1 vs C | O1 | full sample | Relative Week (+5) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E82 | T1 | T1 vs C | O1 | full sample | Relative Week (+6) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E83 | T1 | T1 vs C | O1 | full sample | Relative Week (+7) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E84 | T1 | T1 vs C | O1 | full sample | Relative Week (+8) | ai_vs_no_ai |  | Table 5, Figure A4 | In T1, T1 versus C on Productivity, for full sample, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E85 | T1 | T1 vs C | O2 | full sample | Relative Week (-8) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E86 | T1 | T1 vs C | O2 | full sample | Relative Week (-7) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E87 | T1 | T1 vs C | O2 | full sample | Relative Week (-6) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E88 | T1 | T1 vs C | O2 | full sample | Relative Week (-5) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E89 | T1 | T1 vs C | O2 | full sample | Relative Week (-4) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E90 | T1 | T1 vs C | O2 | full sample | Relative Week (-3) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E91 | T1 | T1 vs C | O2 | full sample | Relative Week (-2) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E92 | T1 | T1 vs C | O2 | full sample | Relative Week (+1) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E93 | T1 | T1 vs C | O2 | full sample | Relative Week (+2) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E94 | T1 | T1 vs C | O2 | full sample | Relative Week (+3) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E95 | T1 | T1 vs C | O2 | full sample | Relative Week (+4) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E96 | T1 | T1 vs C | O2 | full sample | Relative Week (+5) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E97 | T1 | T1 vs C | O2 | full sample | Relative Week (+6) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E98 | T1 | T1 vs C | O2 | full sample | Relative Week (+7) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E99 | T1 | T1 vs C | O2 | full sample | Relative Week (+8) | ai_vs_no_ai |  | Table 5, Figure A5 | In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E100 | T1 | T1 vs C | O3 | full sample | Relative Week (-8) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E101 | T1 | T1 vs C | O3 | full sample | Relative Week (-7) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E102 | T1 | T1 vs C | O3 | full sample | Relative Week (-6) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E103 | T1 | T1 vs C | O3 | full sample | Relative Week (-5) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E104 | T1 | T1 vs C | O3 | full sample | Relative Week (-4) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E105 | T1 | T1 vs C | O3 | full sample | Relative Week (-3) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E106 | T1 | T1 vs C | O3 | full sample | Relative Week (-2) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E107 | T1 | T1 vs C | O3 | full sample | Relative Week (+1) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E108 | T1 | T1 vs C | O3 | full sample | Relative Week (+2) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E109 | T1 | T1 vs C | O3 | full sample | Relative Week (+3) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E110 | T1 | T1 vs C | O3 | full sample | Relative Week (+4) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E111 | T1 | T1 vs C | O3 | full sample | Relative Week (+5) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E112 | T1 | T1 vs C | O3 | full sample | Relative Week (+6) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E113 | T1 | T1 vs C | O3 | full sample | Relative Week (+7) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| E114 | T1 | T1 vs C | O3 | full sample | Relative Week (+8) | ai_vs_no_ai |  | Table 5, Figure A6 | In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |

## b. The exhibits as printed

### Table 1 (p. 20) — Variable Descriptions

Cells found on the page: 0/0 (empty).

| Variable | Description |
|---|---|
| Repository Creation | The number of new codebases initialized or established by the developer. |
| Code Commits | The number of code updates or changes submitted by the developer to an existing repository. |
| Pull Requests | The number of code change proposals submitted by the developer for integration into a project's codebase |
| Pull Request Reviews | The number of code change proposals evaluated or reviewed by the developer. |
| Issues Reports | The number of new entries made by the developer to report bugs, suggest enhancements, or raise questions. |
| Discussions | The number of conversation threads initiated or participated in by the developer to exchange ideas or coordinate project work. |
| Productivity | The sum of repositories created, commits made, and pull requests submitted by the developer. |
| Knowledge Sharing | The sum of pull requests reviewed, issues opened, and discussions participated in by the developer. |
| Skill Acquisition | The number of new programming languages used by the developer during the study period. A language is considered "new" if the developer had not used it in any prior project. |

### Table 2 (p. 21) — Summary Statistics for the Activity and Skill Acquisition Datasets

Cells found on the page: 54/54 (table_cells).

| Variables | Italy Obs | Italy Mean | Italy SD | France and Portugal Obs | France and Portugal Mean | France and Portugal SD |
|---|---|---|---|---|---|---|
| Productivity | 133,400 | 5.92 | 17.10 | 446,895 | 5.38 | 15.79 |
| Repositories Creation | 133,400 | 0.25 | 0.71 | 446,895 | 0.22 | 0.70 |
| Code Commits | 133,400 | 5.33 | 16.59 | 446,895 | 4.73 | 15.07 |
| Pull Requests | 133,400 | 0.35 | 1.59 | 446,895 | 0.43 | 1.83 |
| Knowledge Sharing | 133,400 | 0.48 | 2.59 | 446,895 | 0.52 | 2.48 |
| Pull Reviews | 133,400 | 0.32 | 2.26 | 446,895 | 0.34 | 1.96 |
| Issue Reports | 133,400 | 0.16 | 1.00 | 446,895 | 0.18 | 1.26 |
| Discussions | 133,400 | 0.01 | 0.16 | 446,895 | 0.01 | 0.17 |
| Skill Acquisition | 429,926 | 0.67 | 1.95 | 1,559,609 | 0.64 | 1.93 |

### Table 3 (p. 25) — Balance Table Before and After Matching

Cells found on the page: 60/60 (table_cells).

| Matching Variables | Before Match Treatment | Before Match Control | After Match Treatment | After Match Control | Before Match t | Before Match p > t | After Match t | After Match p > t |
|---|---|---|---|---|---|---|---|---|
| Has Company Affiliation Listed | 0.455 | 0.468 | 0.455 | 0.457 | -2.34 | 0.019 | -0.25 | 0.801 |
| Number of Public Repositories | 23.312 | 26.351 | 23.312 | 23.685 | -6.50 | 0.000 | -0.73 | 0.464 |
| Number of Public Gists | 2.486 | 2.801 | 2.486 | 2.449 | -1.70 | 0.089 | 0.17 | 0.863 |
| Number of Followers | 20.248 | 23.040 | 20.248 | 20.285 | -1.22 | 0.224 | -0.01 | 0.990 |
| Number of Followings | 17.093 | 20.332 | 17.093 | 16.425 | -0.46 | 0.646 | 0.12 | 0.907 |
| Tenure on Platform (Months) | 63.094 | 64.892 | 63.094 | 63.546 | -3.63 | 0.000 | -0.75 | 0.451 |
| Average Number of Code Commits | 3.437 | 3.234 | 3.437 | 3.167 | 2.00 | 0.045 | 2.07 | 0.039 |
| Average Number of Created Repositories | 0.208 | 0.200 | 0.208 | 0.202 | 2.19 | 0.029 | 1.16 | 0.245 |
| Average Number of Pull Requests | 0.210 | 0.286 | 0.210 | 0.220 | -6.47 | 0.000 | -0.91 | 0.365 |
| Average Number of Reviewed Pulls | 0.179 | 0.201 | 0.179 | 0.171 | -1.39 | 0.164 | 0.37 | 0.711 |
| Average Number of Opened Issues | 0.088 | 0.115 | 0.088 | 0.091 | -4.01 | 0.000 | -0.50 | 0.615 |
| Average Number of Initiated Discussions | 0.005 | 0.004 | 0.005 | 0.005 | 2.97 | 0.003 | 0.60 | 0.547 |
| Average Number of Joined Discussions | 0.002 | 0.002 | 0.002 | 0.002 | 0.45 | 0.652 | 0.26 | 0.794 |
| Average Number of Contributions to Private Repositories | 3.959 | 5.201 | 3.959 | 3.984 | -10.59 | 0.000 | -0.20 | 0.843 |

### Table 4 (p. 28) — Main Results

Cells found on the page: 31/31 (table_cells).

| Variables | (1) Productivity | (2) Knowledge Sharing | (3) Skill Acquisition |
|---|---|---|---|
| Treatment × AfterBan | 0.936*** | 0.972 | 0.916* |
| Treatment × AfterBan (SE) | (0.021) | (0.035) | (0.047) |
| Treatment × AfterLift | 0.993 | 1.096** | 1.013 |
| Treatment × AfterLift (SE) | (0.026) | (0.050) | (0.054) |
| Working Days | 1.069*** | 1.073*** | 0.999 |
| Working Days (SE) | (0.018) | (0.027) | (0.045) |
| Constant | 10.375*** | 2.787*** | 0.092*** |
| Constant (SE) | (0.853) | (0.336) | (0.028) |
| Observations | 298,632 | 132,598 | 70,766 |
| User FE | YES | YES | YES |
| Week FE | YES | YES | YES |
| Pseudo R2 | 0.507 | 0.535 | 0.479 |

*Notes:* Note: The dependent variables are Productivity, Knowledge Sharing, and Skill Acquisition in columns (1), (2), and (3). The DiD coefficients represent the incidence rate ratio, with 1 being the baseline. The results for the additional control terms are omitted to maintain brevity. Robust standard errors are clustered by User ID and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table 5 (p. 29) — Pre-Treatment Trends

Cells found on the page: 60/60 (table_cells).

| Relative Week | (1) Productivity | (2) Knowledge Sharing | (3) Skill Acquisition |
|---|---|---|---|
| Relative Week (-8) | 1.060 | 1.100 | 0.961 |
| Relative Week (-8) (SE) | (0.047) | (0.077) | (0.096) |
| Relative Week (-7) | 1.066 | 0.998 | 0.877 |
| Relative Week (-7) (SE) | (0.046) | (0.070) | (0.088) |
| Relative Week (-6) | 1.013 | 1.025 | 1.115 |
| Relative Week (-6) (SE) | (0.043) | (0.068) | (0.107) |
| Relative Week (-5) | 1.030 | 0.916 | 1.000 |
| Relative Week (-5) (SE) | (0.041) | (0.065) | (0.106) |
| Relative Week (-4) | 0.994 | 0.991 | 1.051 |
| Relative Week (-4) (SE) | (0.038) | (0.067) | (0.099) |
| Relative Week (-3) | 0.986 | 1.046 | 0.908 |
| Relative Week (-3) (SE) | (0.037) | (0.065) | (0.085) |
| Relative Week (-2) | 0.992 | 0.946 | 1.164 |
| Relative Week (-2) (SE) | (0.036) | (0.053) | (0.116) |
| Relative Week (-1) | Omitted | Omitted | Omitted |
| Relative Week (+1) | 0.921** | 0.898 | 0.938 |
| Relative Week (+1) (SE) | (0.032) | (0.062) | (0.093) |
| Relative Week (+2) | 0.971 | 1.036 | 0.901 |
| Relative Week (+2) (SE) | (0.038) | (0.065) | (0.096) |
| Relative Week (+3) | 0.993 | 0.982 | 0.965 |
| Relative Week (+3) (SE) | (0.039) | (0.057) | (0.109) |
| Relative Week (+4) | 0.926* | 0.990 | 0.876 |
| Relative Week (+4) (SE) | (0.041) | (0.071) | (0.103) |
| Relative Week (+5) | 0.987 | 1.033 | 0.998 |
| Relative Week (+5) (SE) | (0.039) | (0.065) | (0.104) |
| Relative Week (+6) | 0.980 | 1.058 | 0.946 |
| Relative Week (+6) (SE) | (0.041) | (0.067) | (0.109) |
| Relative Week (+7) | 1.006 | 1.209*** | 1.098 |
| Relative Week (+7) (SE) | (0.045) | (0.081) | (0.130) |
| Relative Week (+8) | 1.058 | 1.106 | 1.077 |
| Relative Week (+8) (SE) | (0.049) | (0.070) | (0.111) |
| Observations | 298,632 | 132,598 | 70,766 |
| User FE | YES | YES | YES |
| Week FE | YES | YES | YES |
| Pseudo R2 | 0.507 | 0.536 | 0.479 |

*Notes:* Note: Periods before the ban are indicated with a negative sign, while periods after the ban are indicated with a positive sign. The notation does not include a period denoted as 0 for ease of interpretation. The DiD coefficients represent the incidence rate ratio with 1 being the baseline. Robust standard errors are clustered by User ID and are reported in parentheses. The results for the additional control terms in the third column are omitted to maintain brevity. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table 6 (p. 32) — Regression Results for the GHC vs. Non-GHC Covered Repositories

Cells found on the page: 60/60 (table_cells).

| Sample Construction | (1) GHC Repos Productivity | (2) Non-GHC Repos Productivity | (3) Main Results Productivity | (4) GHC Repos Knowledge Sharing | (5) Non-GHC Repos Knowledge Sharing | (6) Main Results Knowledge Sharing | (7) GHC Repos Skill Acquisition | (8) Non-GHC Repos Skill Acquisition | (9) Main Results Skill Acquisition |
|---|---|---|---|---|---|---|---|---|---|
| Treatment × AfterBan | 0.948** | 0.915** | 0.936*** | 0.972 | 0.982 | 0.972 | 0.838** | 0.913 | 0.916* |
| Treatment × AfterBan (SE) | (0.024) | (0.041) | (0.021) | (0.035) | (0.153) | (0.035) | (0.062) | (0.091) | (0.047) |
| Treatment × AfterLift | 0.999 | 0.988 | 0.993 | 1.058 | 1.235 | 1.096** | 0.942 | 1.069 | 1.013 |
| Treatment × AfterLift (SE) | (0.031) | (0.050) | (0.026) | (0.046) | (0.251) | (0.050) | (0.079) | (0.109) | (0.054) |
| Working Days | 1.029* | 1.082** | 1.069*** | 1.060** | 1.091 | 1.073*** | 1.038 | 0.910 | 0.999 |
| Working Days (SE) | (0.018) | (0.037) | (0.018) | (0.028) | (0.087) | (0.027) | (0.074) | (0.074) | (0.045) |
| Constant | 14.848*** | 8.764*** | 10.375*** | 3.584*** | 1.628 | 2.787*** | 0.057*** | 0.166*** | 0.092*** |
| Constant (SE) | (1.221) | (1.453) | (0.853) | (0.457) | (0.600) | (0.336) | (0.026) | (0.081) | (0.028) |
| Observations | 149,410 | 108,043 | 298,632 | 79,373 | 18,690 | 132,598 | 29,428 | 26,833 | 70,766 |
| User FE | YES | YES | YES | YES | YES | YES | YES | YES | YES |
| Week FE | YES | YES | YES | YES | YES | YES | YES | YES | YES |
| Pseudo R2 | 0.477 | 0.567 | 0.507 | 0.517 | 0.467 | 0.535 | 0.508 | 0.409 | 0.479 |

*Notes:* Note: The dependent variable is Productivity in columns (1), (2), and (3), Knowledge Sharing in columns (4), (5), and (6), and Skill Acquisition in columns (7), (8), and (9). The DiD coefficients represent the incidence rate ratio with 1 being the baseline. The results for the additional control terms in the third column are omitted to maintain brevity. Robust standard errors are clustered by User ID and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table 7 (p. 38) — Regression Results by Developer Experience Level

Cells found on the page: 60/60 (table_cells).

| Variable | (1) Novice Productivity | (2) Intermediate Productivity | (3) Advanced Productivity | (4) Novice Knowledge Sharing | (5) Intermediate Knowledge Sharing | (6) Advanced Knowledge Sharing | (7) Novice Skill Acquisition | (8) Intermediate Skill Acquisition | (9) Advanced Skill Acquisition |
|---|---|---|---|---|---|---|---|---|---|
| Treatment × AfterBan | 0.848*** | 0.950 | 1.004 | 0.852 | 1.033 | 0.954 | 1.048 | 0.848** | 0.891 |
| Treatment × AfterBan (SE) | (0.036) | (0.030) | (0.043) | (0.120) | (0.064) | (0.043) | (0.082) | (0.063) | (0.115) |
| Treatment × AfterLift | 0.915* | 0.991 | 1.071 | 0.950 | 1.223** | 1.030 | 1.138 | 0.945 | 0.816 |
| Treatment × AfterLift (SE) | (0.045) | (0.038) | (0.057) | (0.145) | (0.099) | (0.058) | (0.100) | (0.075) | (0.117) |
| Working Days | 1.047 | 1.065** | 1.100*** | 1.091 | 1.003 | 1.125*** | 1.009 | 0.993 | 0.989 |
| Working Days (SE) | (0.040) | (0.027) | (0.033) | (0.078) | (0.041) | (0.039) | (0.072) | (0.069) | (0.116) |
| Constant | 12.593*** | 9.575*** | 9.871*** | 1.629 | 2.950*** | 2.941*** | 0.123*** | 0.107*** | 0.048*** |
| Constant (SE) | (2.263) | (1.149) | (1.407) | (0.563) | (0.570) | (0.482) | (0.067) | (0.046) | (0.032) |
| Observations | 64,612 | 148,961 | 85,059 | 14,396 | 62,674 | 55,528 | 28,123 | 30,268 | 12,375 |
| User FE | YES | YES | YES | YES | YES | YES | YES | YES | YES |
| Week FE | YES | YES | YES | YES | YES | YES | YES | YES | YES |
| Pseudo R2 | 0.46 | 0.49 | 0.57 | 0.40 | 0.49 | 0.59 | 0.45 | 0.49 | 0.56 |

*Notes:* Note: The dependent variable is Productivity in columns (1), (2), and (3), Knowledge Sharing in columns (4), (5), and (6), and Skill Acquisition in columns (7), (8), and (9). The p-values for the test of difference among the coefficients of ban and lift are 0.032 and 0.394 for productivity, 0.339 and 0.077 for knowledge sharing, 0.055 and 0.304 for skill acquisition. The DiD coefficients represent the incidence rate ratio with 1 being the baseline. The results for the additional control terms in the third model are omitted to maintain brevity. Robust standard errors are clustered by User ID and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table 8 (p. 40) — Programming Language Clusters by Application

Cells found on the page: 1/1 (table_cells).

| Application | Purpose | Programming Languages |
|---|---|---|
| General-Purpose | Versatile languages used for a wide range of programming tasks, from application development to automation. | Java, Python, C#, Go, Perl, Kotlin |
| Web Development | Languages and technologies specialized for creating and managing web applications, covering both front-end and back-end tasks, including browser rendering and HTTP communication. | JavaScript, HTML, CSS, TypeScript, SCSS, PHP, Ruby, Vue.js, Blade, Dart, Twig, Smarty, Handlebars.js, Less.js, Svelte, Dart |
| System Programming | Languages used to develop low-level software such as operating systems, device drivers, and other system utilities that require direct interaction with hardware. | C, C++, Rust, Assembly |
| Scientific Computing | Languages and technologies for numerical computation, data analysis, and mathematical modeling, commonly used in fields like engineering, physics, and data science. | MATLAB, R |
| DevOps and Configuration | Languages and technologies used for infrastructure management, automation, and orchestration, enabling infrastructure as code (IaC) and deployment pipelines. | Dockerfile, Makefile, CMake, Batchfile, Nix, Procfile, PowerShell, Starlark |
| Templating and Markup | Languages and technologies used for structuring and styling content, typically used to generate dynamic content while separating content from design. | TeX, Roff, XSLT, Jinja |
| Domain-Specific | Specialized languages and technologies used for particular industries, devices, or narrowly defined tasks requiring customized functionality. | Objective-C++, Solidity, Hack, Swift, Objective-C, Lua, HCL, GLSL, m4 |

*Notes:* Note: While many programming languages are versatile and can be applied across various domains, the clustering presented here focuses on their most widely adopted and primary use cases. We acknowledge that many of these technologies and tools can be used in other domains beyond their designated categories; but for clarity and analytical consistency, each has been grouped according to its predominant application.

### Table 9 (p. 41) — New Programming Language Acquisition by Cluster for Intermediate Users

Cells found on the page: 57/57 (table_cells).

|  | (1) General Purpose | (2) Web Development | (3) System Programming | (4) Scientific Computing | (5) DevOps and Configuration | (6) Templating and Markup | (7) Domain-Specific |
|---|---|---|---|---|---|---|---|
| Treatment × AfterBan | 1.202 | 0.692* | 0.499** | 2.215 | 0.867 | 1.664 | 0.355** |
| Treatment × AfterBan (SE) | (0.219) | (0.103) | (0.121) | (1.545) | (0.141) | (0.650) | (0.113) |
| Treatment × AfterLift | 1.193 | 0.743 | 0.593 | 1.229 | 0.949 | 1.763 | 0.794 |
| Treatment × AfterLift (SE) | (0.232) | (0.131) | (0.172) | (0.936) | (0.185) | (0.723) | (0.226) |
| Obs. | 10,132 | 15,450 | 6,027 | 1,401 | 11,100 | 3,773 | 6,322 |
| User FE | YES | YES | YES | YES | YES | YES | YES |
| Week FE | YES | YES | YES | YES | YES | YES | YES |
| Mean | 0.262 | 0.419 | 0.285 | 0.133 | 0.291 | 0.183 | 0.224 |
| Mean (SE) | (0.504) | (0.853) | (0.588) | (0.354) | (0.584) | (0.431) | (0.530) |
| Pseudo R2 | 0.22 | 0.38 | 0.31 | 0.40 | 0.33 | 0.39 | 0.40 |

*Notes:* Note: Column (1) reports the dependent variable as the number of new programming languages learned within the General-Purpose category. Columns (2) through (7) report the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively. Control variables are omitted for brevity. The DiD coefficients represent the incidence rate ratios (IRRs), with 1 being the baseline. Robust standard errors are clustered at the User ID level and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table A1 (p. 55) — Project Initiation of Software Developers

Cells found on the page: 11/11 (table_cells).

| Variables | Project Initiation |
|---|---|
| Treatment × AfterBan | 1.021 |
| Treatment × AfterBan (SE) | (0.029) |
| Treatment × AfterLift | 1.099*** |
| Treatment × AfterLift (SE) | (0.032) |
| Working Days | 1.045** |
| Working Days (SE) | (0.022) |
| Constant | 0.555*** |
| Constant (SE) | (0.056) |
| Observations | 260,399 |
| User FE | YES |
| Week FE | YES |
| Pseudo R2 | 0.238 |

*Notes:* Note: The dependent variable is Project Initiation. On GitHub, this activity is recorded as Creating a Repository. The DiD coefficients represent the incidence rate ratios (IRRs), with 1 being the baseline. Robust standard errors are clustered at the User ID level and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table A2 (p. 55) — GitHub Terminology

Cells found on the page: 0/0 (empty).

| Term | Definition |
|---|---|
| Repository | A directory or space for storing projects and files, along with each file's revision history. |
| Gist | A tool for sharing small pieces of code, focusing on individual files rather than entire projects. |
| Commit | A change or a set of changes to files within a repository. Each commit is a snapshot of the repository at a specific point in time. |
| Pull | A mechanism that allows contributors to request that their changes be merged into the project. |
| Issue | A feature that enables users to report problems and suggest enhancements related to a project. |
| Discussion | A forum-like space that enables open conversation about various aspects of a project. |

*Notes:* Table A2: Definitions of GitHub-specific terms

### Table A3 (p. 56) — Summary Statistics of User Profile Data

Cells found on the page: 60/60 (table_cells).

| Variable | Count Italy | Count France | Count Portugal | Mean Italy | Mean France | Mean Portugal | SD Italy | SD France | SD Portugal | Min Italy | Min France | Min Portugal | Max Italy | Max France | Max Portugal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Company Affiliation (Indicator) | 21151 | 53918 | 12953 | 0.47 | 0.49 | 0.46 | 0.50 | 0.50 | 0.50 | 0 | 0 | 0 | 1 | 1 | 1 |
| Number of Public Repositories | 21151 | 53918 | 12953 | 18.26 | 21.59 | 19.65 | 31.13 | 42.25 | 44.31 | 0 | 0 | 0 | 1278 | 3966 | 2979 |
| Number of Public Gists | 21151 | 53918 | 12953 | 2.12 | 2.50 | 2.26 | 14.11 | 14.55 | 10.34 | 0 | 0 | 0 | 868 | 1818 | 406 |
| Number of Followers | 21151 | 53918 | 12953 | 17.02 | 18.69 | 20.26 | 161.41 | 137.03 | 211.98 | 0 | 0 | 0 | 17929 | 15561 | 18673 |
| Number of Accounts Followed | 21151 | 53918 | 12953 | 14.19 | 13.03 | 27.68 | 129.61 | 153.66 | 1140.85 | 0 | 0 | 0 | 14188 | 28280 | 128333 |
| User Tenure (Months) | 21151 | 53918 | 12953 | 69.28 | 73.50 | 69.30 | 42.97 | 44.37 | 44.87 | 0 | 0 | 0 | 183 | 183 | 183 |

*Notes:* Table A3: Summary statistics of user profile data in the panel, by country

### Table A4 (p. 63) — Regression Results for the Immediate Effects of the Ban

Cells found on the page: 55/55 (table_cells).

| Sample Construction | (1) Immediate Effect Productivity | (2) Overall Effect Productivity | (3) Immediate Effect Knowledge Sharing | (4) Overall Effect Knowledge Sharing | (5) Immediate Effect Skill Acquisition | (6) Overall Effect Skill Acquisition |
|---|---|---|---|---|---|---|
| Treatment × AfterBan | 0.913*** | 0.936*** | 0.880* | 0.972 | 0.937 | 0.916* |
| Treatment × AfterBan (SE) | (0.027) | (0.021) | (0.059) | (0.035) | (0.088) | (0.047) |
| Treatment × AfterLift | – | 0.993 | – | 1.096** | – | 1.013 |
| Treatment × AfterLift (SE) | – | (0.026) | – | (0.050) | – | (0.054) |
| Working Days | 1.037 | 1.069*** | 1.214** | 1.073*** | 1.012 | 0.999 |
| Working Days (SE) | (0.044) | (0.018) | (0.113) | (0.027) | (0.115) | (0.045) |
| Constant | 12.727*** | 10.375*** | 1.669 | 2.787*** | 0.100*** | 0.092*** |
| Constant (SE) | (2.677) | (0.853) | (0.776) | (0.336) | (0.063) | (0.028) |
| Observations | 171,628 | 298,632 | 66,066 | 132,598 | 39,991 | 70,766 |
| User FE | YES | YES | YES | YES | YES | YES |
| Week FE | YES | YES | YES | YES | YES | YES |
| Pseudo R2 | 0.543 | 0.507 | 0.541 | 0.535 | 0.474 | 0.479 |

*Notes:* Note: The dependent variable is productivity in columns (1) and (2), knowledge sharing in columns (3) and (4), and skill acquisition in columns (5) and (6). The DiD coefficients represent the incidence rate ratios (IRRs), with 1 being the baseline. Robust standard errors are clustered by User ID and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Table A5 (p. 66) — Regression Results for New Programming Language Acquisition by Cluster

Cells found on the page: 43/43 (table_cells).

|  | (1) General Purpose | (2) Web Development | (3) System Programming | (4) Scientific Computing | (5) DevOps and Configuration | (6) Templating and Markup | (7) Domain-Specific |
|---|---|---|---|---|---|---|---|
| Treatment × AfterBan | 1.187 | 0.879 | 0.882 | 1.234 | 0.908 | 1.026 | 0.702* |
| Treatment × AfterBan (SE) | (0.144) | (0.081) | (0.154) | (0.573) | (0.116) | (0.281) | (0.150) |
| Treatment × AfterLift | 0.906 | 1.041 | 0.794 | 0.709 | 0.889 | 1.013 | 1.044 |
| Treatment × AfterLift (SE) | (0.121) | (0.107) | (0.149) | (0.316) | (0.121) | (0.298) | (0.203) |
| Obs. | 23,092 | 41,213 | 13,235 | 2,815 | 22,933 | 7,298 | 15,014 |
| User FE | YES | YES | YES | YES | YES | YES | YES |
| Week FE | YES | YES | YES | YES | YES | YES | YES |
| Pseudo R2 | 0.22 | 0.35 | 0.29 | 0.20 | 0.33 | 0.37 | 0.39 |

*Notes:* Note: In column (1), the dependent variable represents the total number of new programming languages learned within the General-Purpose category as the dependent variable. Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively. Control terms are omitted for brevity. The DiD coefficients represent the incidence rate ratios (IRRs), with 1 being the baseline. Robust standard errors are clustered at the User ID level and are reported in parentheses. The significance levels are denoted by ***p < 0.01, **p < 0.05, *p < 0.1.

### Figure 1 (p. 11) — Figure 1 presents a visual representation of modern collaborative OSS development.

Visual representation of software development process.

### Figure A1 (p. 57) — ChatGPT ban in Italy

Screenshot of the ChatGPT ban message in Italy.

### Figure A2 (p. 58) — GDP per capita for Italy, France, and Portugal, from 2000 to 2022

Line graph showing macro-economic comparison.

### Figure A3 (p. 58) — Percentage reduction in standardized bias for each covariate after matching

Chart demonstrating balance of covariates after propensity score matching.

### Figure A4 (p. 59) — Effect on the productivity of users in Italy, by week

Plot of lead-lag coefficients over time.

### Figure A5 (p. 59) — Effect on the knowledge sharing of users in Italy, by week

Plot of lead-lag coefficients over time.

### Figure A6 (p. 59) — Effect on the skill acquisition of users in Italy, by week

Plot of lead-lag coefficients over time.

### Figure A7 (p. 60) — Top 50 programming languages used by all users in the panel prior to the ban

Word cloud or chart of top programming languages.

### Figure A8 (p. 61) — Google Search Intensity for the term "VPN" for each country

Graph of Google search trends.

### Numbers stated in the text

- p. 3 ✓ “Using a Difference-in-Differences (DiD) framework with two-way fixed effects, we compare the activity of all OSS developers in Italy (the treatment group) to that of developers in two similar countries, France and Portugal (the control groups), encompassing a total of 88,022 GitHub users.” — Sample size
- p. 4 ✓ “We find that compared to the pre-treatment period, losing access to ChatGPT leads to a substantial 6.4% decrease in code development productivity, highlighting the magnitude of immediate efficiency gains offered by LLMs.” — Effect on productivity
- p. 4 ✓ “We further identify an 8.4% decline in developers' skill acquisition, measured through their use of new programming languages, which is an aspect impacting productivity, often overlooked yet critical for sustained innovation and adaptability.” — Effect on skill acquisition
- p. 4 ✓ “Furthermore, our analysis shows that restoring ChatGPT access boosts knowledge sharing activities by 9.6%, capturing the important indirect effects LLMs have in facilitating collaboration, peer feedback, and community engagement.” — Effect on knowledge sharing
- p. 6 ✓ “In a controlled online experiment, Peng et al. (2023) find that developers with access to GitHub Copilot complete a programming task about 56% faster.” — Effect from prior study
- p. 6 ✓ “Furthermore, a field experiment on two companies shows that software developers using GitHub Copilot complete about 26% more programming tasks (Cui et al. 2024).” — Effect from prior study
- p. 8 ✓ “Unlike our study, which investigates more sustained and longer-term effects, their research focuses on immediate outcomes by comparing productivity metrics from four days before to four days after the ban.” — Timeframe
- p. 14 ✓ “As shown in Table A1 in the Appendix, our analysis indicates that following the lifting of the ban, project initiation by software developers increased by 9.9%.” — Effect on project initiation
- p. 18 ✓ “We collected activity data from GitHub users who listed their locations as Italy, France, or Portugal on their profiles covering a 16-week period from February 4, 2023, to May 26, 2023.” — Study duration
- p. 19 ✓ “The resulting dataset contains weekly activity data for 88,022 unique users.” — Sample size
- p. 19 ✓ “Among the 88,022 active users in the panel, 486 users did not have any public repositories.” — Sample exclusion
- p. 20 ✓ “Among all activities, code commits are the most frequent, with developer in Italy averaging 5.33 commits per week, compared to 4.73 in France and Portugal.” — Descriptive stats
- p. 21 ✓ “Discussions, in particular, are rare, averaging only 0.01 per week in both groups.” — Descriptive stats
- p. 21 ✓ “When aggregated, productivity is slightly higher in Italy (5.92) than in France and Portugal (5.38), while knowledge-sharing levels are largely comparable.” — Descriptive stats
- p. 21 ✓ “Skill acquisition, measured by the adoption of new programming languages, is also similar across groups (0.67 in Italy and 0.64 in France and Portugal).” — Descriptive stats
- p. 24 ✓ “To ensure feasibility and prevent overfitting, we limit matching to the top 50 programming languages, which cover over 93% of all languages used in the panel.” — Sample prep
- p. 26 ✓ “As shown in Column (1) of Table 4, the DiD coefficient for the ban period–Treatment× AfterBan–is less than one and statistically significant (𝛽𝐷𝑖𝐷(𝐵𝑎𝑛) = 0.936, p < 0.01), indicating a 6.4% decrease in productivity (calculated as 0.936 – 1) during the ban period for developers in the treated country, Italy.” — Productivity effect
- p. 27 ✓ “As shown in Table 4, the DiD coefficient for the after lift period–Treatment× AfterLift–is greater than one and statistically significant ( 𝛽𝐷𝑖𝐷(𝐿𝑖𝑓𝑡) = 1.096, p < 0.05).” — Knowledge sharing coefficient
- p. 27 ✓ “This indicates a 9.6% increase in knowledge-sharing activity (calculated as 1.096 – 1) after the lift period relative to the pre-ban period among users in the treated country, Italy.” — Knowledge sharing effect
- p. 26 ✓ “As shown in Column (1) of Table 4, the DiD coefficient for the ban period–𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡× 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛–is less than one and statistically significant (𝛽𝐷𝑖𝐷 (𝐵𝑎𝑛) = 0.936, 𝑝 < 0.01), indicating a 6.4% decrease in productivity (calculated as 0.936 – 1) during the ban period for developers in the treated country, Italy” — Skill acquisition effect
- p. 34 ✓ “As shown in columns (1) to (3), the ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in productivity for novice users in the treated country, which they did not fully recover from in the four weeks following the lift.” — Effect on novice productivity
- p. 35 ✓ “However, the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users, with no significant changes observed for novice or advanced users.” — Effect on intermediate knowledge sharing
- p. 36 ✓ “The ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in skill acquisition among intermediate users in the treated country.” — Effect on intermediate skill acquisition
- p. 36 ✓ “Novice users experience a significant decline in productivity when they lose access to ChatGPT, as evidenced by a 14.8% reduction in productivity.” — Effect on novice productivity
- p. 36 ✓ “Intermediate users also experience losses, albeit in a different dimension: their skill acquisition drops by 15.2% after the ban.” — Effect on intermediate skill acquisition
- p. 36 ✓ “Moreover, once access to ChatGPT is reinstated, intermediate users show a 22.3% increase in knowledge sharing , possibly because access to ChatGPT helps reduce the cognitive load associated with engaging in collaborative” — Effect on intermediate knowledge sharing
- p. 41 ✓ “We find no significant effect of the ban or its lift on learning any language cluster, except for a 29.8% decrease in domain-specific language learning.” — Effect on domain-specific learning
- p. 42 ✓ “As shown in columns (2) , (3), and (7) of Table 9, the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0. 692 – 1) in learning web development languages , a 50.1% decrease (calculated as 0. 499 – 1) in learning system programming languages, and a 64.5% decrease (calculated as 0.355 – 1) in learning domain-specific languages.” — Effects by language clusters
- p. 62 ✓ “Specifically, as shown in column (1) of Table A4, the regression using the limited-window sample indicates that the ban on ChatGPT resulted in an 8.7% decrease in productivity (calculated as 0.913 − 1) for users in Italy immediately following 35 Specifically” — Effect using limited window

## c. The estimates mapped to the estimands

### E1 — In T1, T1 versus C on Productivity, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_1 | main | Table 4, col (1) Productivity, row Treatment × AfterBan | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 298632 | 0.936*** | 0.936 | other | incidence rate ratio | 0.021 |  |  | *** |  | User ID | p. 28 ✓ “Treatment × AfterBan \| 0.936***” | p. 26 ✓ “As shown in Column (1) of Table 4, the DiD coefficient for the ban period... is less than one and statistically significant” |

*Why est_1 is the main estimate:* This is the main specification from Table 4 for the full sample productivity effect during the ban.

### E2 — In T1, T1 versus C on Productivity, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_2 | main | Table 4, col (1) Productivity, row Treatment × AfterLift | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 298632 | 0.993 | 0.993 | other | incidence rate ratio | 0.026 |  |  |  |  | User ID | p. 28 ✓ “Treatment × AfterLift \| 0.993” |  |

*Why est_2 is the main estimate:* This is the main specification from Table 4 for the full sample productivity effect after the lift.

### E3 — In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_3 | main | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 132598 | 0.972 | 0.972 | other | incidence rate ratio | 0.035 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021” |  |

*Why est_3 is the main estimate:* This is the main specification from Table 4 for the full sample knowledge sharing effect during the ban.

### E4 — In T1, T1 versus C on Knowledge Sharing, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_4 | main | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 132598 | 1.096** | 1.096 | other | incidence rate ratio | 0.05 |  |  | ** |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡× 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡” | p. 27 ✓ “As shown in Table 4, the DiD coefficient for the after lift period... is greater than one and statistically significant” |

*Why est_4 is the main estimate:* This is the main specification from Table 4 for the full sample knowledge sharing effect after the lift.

### E5 — In T1, T1 versus C on Skill Acquisition, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_5 | main | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 70766 | 0.916* | 0.916 | other | incidence rate ratio | 0.047 |  |  | * |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021” | p. 27 ✓ “As shown in Column (3) of Table 4, the DiD coefficient for the ban period... is less than one and significant” |

*Why est_5 is the main estimate:* This is the main specification from Table 4 for the full sample skill acquisition effect during the ban.

### E6 — In T1, T1 versus C on Skill Acquisition, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_6 | main | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift | Main DiD model, full sample, Poisson regression with two-way fixed effects |  |  |  |  |  |  | 70766 | 1.013 | 1.013 | other | incidence rate ratio | 0.054 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡× 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡” |  |

*Why est_6 is the main estimate:* This is the main specification from Table 4 for the full sample skill acquisition effect after the lift.

### E7 — In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_7 | main | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 149410 | 0.948** | 0.948 | other | incidence rate ratio | 0.024 |  |  | ** |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948**” |  |

*Why est_7 is the main estimate:* Main estimate for this specific subgroup.

### E8 — In T1, T1 versus C on Productivity, for GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_8 | main | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 149410 | 0.999 | 0.999 | other | incidence rate ratio | 0.031 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999” |  |

*Why est_8 is the main estimate:* Main estimate for this specific subgroup.

### E9 — In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_9 | main | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 79373 | 0.972 | 0.972 | other | incidence rate ratio | 0.035 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.948** (0.024” |  |

*Why est_9 is the main estimate:* Main estimate for this specific subgroup.

### E10 — In T1, T1 versus C on Knowledge Sharing, for GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_10 | main | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 79373 | 1.058 | 1.058 | other | incidence rate ratio | 0.046 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.999 (0.031) 0” |  |

*Why est_10 is the main estimate:* Main estimate for this specific subgroup.

### E11 — In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_11 | main | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 29428 | 0.838** | 0.838 | other | incidence rate ratio | 0.062 |  |  | ** |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.948” |  |

*Why est_11 is the main estimate:* Main estimate for this specific subgroup.

### E12 — In T1, T1 versus C on Skill Acquisition, for GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_12 | main | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift | DiD model for GHC-covered repositories subsample |  |  |  |  |  |  | 29428 | 0.942 | 0.942 | other | incidence rate ratio | 0.079 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.999” |  |

*Why est_12 is the main estimate:* Main estimate for this specific subgroup.

### E13 — In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_13 | main | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 108043 | 0.915** | 0.915 | other | incidence rate ratio | 0.041 |  |  | ** |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.948” |  |

*Why est_13 is the main estimate:* Main estimate for this specific subgroup.

### E14 — In T1, T1 versus C on Productivity, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_14 | main | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 108043 | 0.988 | 0.988 | other | incidence rate ratio | 0.05 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.999” |  |

*Why est_14 is the main estimate:* Main estimate for this specific subgroup.

### E15 — In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_15 | main | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 18690 | 0.982 | 0.982 | other | incidence rate ratio | 0.153 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.948** (0.024” |  |

*Why est_15 is the main estimate:* Main estimate for this specific subgroup.

### E16 — In T1, T1 versus C on Knowledge Sharing, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_16 | main | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 18690 | 1.235 | 1.235 | other | incidence rate ratio | 0.251 |  |  |  |  | User ID | p. 26 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡× 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡” |  |

*Why est_16 is the main estimate:* Main estimate for this specific subgroup.

### E17 — In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_17 | main | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 26833 | 0.913 | 0.913 | other | incidence rate ratio | 0.091 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.913” |  |

*Why est_17 is the main estimate:* Main estimate for this specific subgroup.

### E18 — In T1, T1 versus C on Skill Acquisition, for Non-GHC-covered repositories, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_18 | main | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift | DiD model for Non-GHC-covered repositories subsample |  |  |  |  |  |  | 26833 | 1.069 | 1.069 | other | incidence rate ratio | 0.109 |  |  |  |  | User ID | p. 32 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.999 (0.031) 0” |  |

*Why est_18 is the main estimate:* Main estimate for this specific subgroup.

### E19 — In T1, T1 versus C on Productivity, for Novice users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_19 | main | Table 7, col (1) Novice Productivity, row Treatment × AfterBan | DiD model for novice users subsample |  |  |  |  |  |  | 64612 | 0.848*** | 0.848 | other | incidence rate ratio | 0.036 |  |  | *** |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848***” | p. 34 ✓ “As shown in columns (1) to (3), the ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in productivity” |

*Why est_19 is the main estimate:* Main estimate for this specific subgroup.

### E20 — In T1, T1 versus C on Productivity, for Novice users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_20 | main | Table 7, col (1) Novice Productivity, row Treatment × AfterLift | DiD model for novice users subsample |  |  |  |  |  |  | 64612 | 0.915* | 0.915 | other | incidence rate ratio | 0.045 |  |  | * |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915*” |  |

*Why est_20 is the main estimate:* Main estimate for this specific subgroup.

### E21 — In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_21 | main | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan | DiD model for novice users subsample |  |  |  |  |  |  | 14396 | 0.852 | 0.852 | other | incidence rate ratio | 0.12 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848” |  |

*Why est_21 is the main estimate:* Main estimate for this specific subgroup.

### E22 — In T1, T1 versus C on Knowledge Sharing, for Novice users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_22 | main | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift | DiD model for novice users subsample |  |  |  |  |  |  | 14396 | 0.950 | 0.95 | other | incidence rate ratio | 0.145 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915* (0” |  |

*Why est_22 is the main estimate:* Main estimate for this specific subgroup.

### E23 — In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_23 | main | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan | DiD model for novice users subsample |  |  |  |  |  |  | 28123 | 1.048 | 1.048 | other | incidence rate ratio | 0.082 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848” |  |

*Why est_23 is the main estimate:* Main estimate for this specific subgroup.

### E24 — In T1, T1 versus C on Skill Acquisition, for Novice users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_24 | main | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift | DiD model for novice users subsample |  |  |  |  |  |  | 28123 | 1.138 | 1.138 | other | incidence rate ratio | 0.1 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915” |  |

*Why est_24 is the main estimate:* Main estimate for this specific subgroup.

### E25 — In T1, T1 versus C on Productivity, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_25 | main | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan | DiD model for intermediate users subsample |  |  |  |  |  |  | 148961 | 0.950 | 0.95 | other | incidence rate ratio | 0.03 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848*** (0” |  |

*Why est_25 is the main estimate:* Main estimate for this specific subgroup.

### E26 — In T1, T1 versus C on Productivity, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_26 | main | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift | DiD model for intermediate users subsample |  |  |  |  |  |  | 148961 | 0.991 | 0.991 | other | incidence rate ratio | 0.038 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915” |  |

*Why est_26 is the main estimate:* Main estimate for this specific subgroup.

### E27 — In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_27 | main | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan | DiD model for intermediate users subsample |  |  |  |  |  |  | 62674 | 1.033 | 1.033 | other | incidence rate ratio | 0.064 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848*** (0.036” |  |

*Why est_27 is the main estimate:* Main estimate for this specific subgroup.

### E28 — In T1, T1 versus C on Knowledge Sharing, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_28 | main | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift | DiD model for intermediate users subsample |  |  |  |  |  |  | 62674 | 1.223** | 1.223 | other | incidence rate ratio | 0.099 |  |  | ** |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915” | p. 35 ✓ “However, the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users” |

*Why est_28 is the main estimate:* Main estimate for this specific subgroup.

### E29 — In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_29 | main | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan | DiD model for intermediate users subsample |  |  |  |  |  |  | 30268 | 0.848** | 0.848 | other | incidence rate ratio | 0.063 |  |  | ** |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848**” |  |

*Why est_29 is the main estimate:* Main estimate for this specific subgroup.

### E30 — In T1, T1 versus C on Skill Acquisition, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_30 | main | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift | DiD model for intermediate users subsample |  |  |  |  |  |  | 30268 | 0.945 | 0.945 | other | incidence rate ratio | 0.075 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915* (0.045” |  |

*Why est_30 is the main estimate:* Main estimate for this specific subgroup.

### E31 — In T1, T1 versus C on Productivity, for Advanced users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_31 | main | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan | DiD model for advanced users subsample |  |  |  |  |  |  | 85059 | 1.004 | 1.004 | other | incidence rate ratio | 0.043 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848*** (0.036” |  |

*Why est_31 is the main estimate:* Main estimate for this specific subgroup.

### E32 — In T1, T1 versus C on Productivity, for Advanced users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_32 | main | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift | DiD model for advanced users subsample |  |  |  |  |  |  | 85059 | 1.071 | 1.071 | other | incidence rate ratio | 0.057 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915* (0” |  |

*Why est_32 is the main estimate:* Main estimate for this specific subgroup.

### E33 — In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_33 | main | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan | DiD model for advanced users subsample |  |  |  |  |  |  | 55528 | 0.954 | 0.954 | other | incidence rate ratio | 0.043 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848” |  |

*Why est_33 is the main estimate:* Main estimate for this specific subgroup.

### E34 — In T1, T1 versus C on Knowledge Sharing, for Advanced users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_34 | main | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift | DiD model for advanced users subsample |  |  |  |  |  |  | 55528 | 1.030 | 1.03 | other | incidence rate ratio | 0.058 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915* (0.045” |  |

*Why est_34 is the main estimate:* Main estimate for this specific subgroup.

### E35 — In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_35 | main | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan | DiD model for advanced users subsample |  |  |  |  |  |  | 12375 | 0.891 | 0.891 | other | incidence rate ratio | 0.115 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.848” |  |

*Why est_35 is the main estimate:* Main estimate for this specific subgroup.

### E36 — In T1, T1 versus C on Skill Acquisition, for Advanced users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_36 | main | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift | DiD model for advanced users subsample |  |  |  |  |  |  | 12375 | 0.816 | 0.816 | other | incidence rate ratio | 0.117 |  |  |  |  | User ID | p. 38 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.915” |  |

*Why est_36 is the main estimate:* Main estimate for this specific subgroup.

### E37 — In T1, T1 versus C on Project Initiation, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_37 | main | Table A1, col Project Initiation, row Treatment × AfterBan | DiD model, full sample, project initiation outcome |  |  |  |  |  |  | 260399 | 1.021 | 1.021 | other | incidence rate ratio | 0.029 |  |  |  |  | User ID | p. 55 ✓ “Treatment × AfterBan \| 1.021” |  |

*Why est_37 is the main estimate:* Main estimate for this estimand.

### E38 — In T1, T1 versus C on Project Initiation, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_38 | main | Table A1, col Project Initiation, row Treatment × AfterLift | DiD model, full sample, project initiation outcome |  |  |  |  |  |  | 260399 | 1.099*** | 1.099 | other | incidence rate ratio | 0.032 |  |  | *** |  | User ID | p. 55 ✓ “Treatment × AfterLift \| 1.099***” | p. 14 ✓ “As shown in Table A1 in the Appendix, our analysis indicates that following the lifting of the ban, project initiation... increased by 9.9%.” |

*Why est_38 is the main estimate:* Main estimate for this estimand.

### E39 — In T1, T1 versus C on Productivity, for full sample, at Immediate Effect (first week of ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_39 | main | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan | DiD model restricted to first week of the ban |  |  |  |  |  |  | 171628 | 0.913*** | 0.913 | other | incidence rate ratio | 0.027 |  |  | *** |  | User ID | p. 63 ✓ “Treatment × AfterBan \| 0.913***” | p. 62 ✓ “Specifically, as shown in column (1) of Table A4, the regression using the limited-window sample indicates that the ban on ChatGPT resulted in an 8.7% decrease” |

*Why est_39 is the main estimate:* Main estimate for this restricted timeframe estimand.

### E40 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Immediate Effect (first week of ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_40 | main | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan | DiD model restricted to first week of the ban |  |  |  |  |  |  | 66066 | 0.880* | 0.88 | other | incidence rate ratio | 0.059 |  |  | * |  | User ID | p. 63 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.913*** (0” |  |

*Why est_40 is the main estimate:* Main estimate for this restricted timeframe estimand.

### E41 — In T1, T1 versus C on Skill Acquisition, for full sample, at Immediate Effect (first week of ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_41 | main | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan | DiD model restricted to first week of the ban |  |  |  |  |  |  | 39991 | 0.937 | 0.937 | other | incidence rate ratio | 0.088 |  |  |  |  | User ID | p. 63 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.913*** (0.027” |  |

*Why est_41 is the main estimate:* Main estimate for this restricted timeframe estimand.

### E42 — In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_42 | main | Table 9, col (1) General Purpose, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 10132 | 1.202 | 1.202 | other | incidence rate ratio | 0.219 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202” |  |

*Why est_42 is the main estimate:* Main estimate for this specific subgroup.

### E43 — In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_43 | main | Table 9, col (1) General Purpose, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 10132 | 1.193 | 1.193 | other | incidence rate ratio | 0.232 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193” |  |

*Why est_43 is the main estimate:* Main estimate for this specific subgroup.

### E44 — In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_44 | main | Table 9, col (2) Web Development, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 15450 | 0.692* | 0.692 | other | incidence rate ratio | 0.103 |  |  | * |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.202 (0.219” | p. 42 ✓ “As shown in columns (2) , (3), and (7) of Table 9, the loss of access to ChatGPT led to a 30.8% decrease” |

*Why est_44 is the main estimate:* Main estimate for this specific subgroup.

### E45 — In T1, T1 versus C on New Programming Language Acquisition: Web Development, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_45 | main | Table 9, col (2) Web Development, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 15450 | 0.743 | 0.743 | other | incidence rate ratio | 0.131 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193 (0.232” |  |

*Why est_45 is the main estimate:* Main estimate for this specific subgroup.

### E46 — In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_46 | main | Table 9, col (3) System Programming, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 6027 | 0.499** | 0.499 | other | incidence rate ratio | 0.121 |  |  | ** |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.202 (0.219” |  |

*Why est_46 is the main estimate:* Main estimate for this specific subgroup.

### E47 — In T1, T1 versus C on New Programming Language Acquisition: System Programming, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_47 | main | Table 9, col (3) System Programming, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 6027 | 0.593 | 0.593 | other | incidence rate ratio | 0.172 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193” |  |

*Why est_47 is the main estimate:* Main estimate for this specific subgroup.

### E48 — In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_48 | main | Table 9, col (4) Scientific Computing, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 1401 | 2.215 | 2.215 | other | incidence rate ratio | 1.545 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.202 (0.219” |  |

*Why est_48 is the main estimate:* Main estimate for this specific subgroup.

### E49 — In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_49 | main | Table 9, col (4) Scientific Computing, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 1401 | 1.229 | 1.229 | other | incidence rate ratio | 0.936 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193 (0.232” |  |

*Why est_49 is the main estimate:* Main estimate for this specific subgroup.

### E50 — In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_50 | main | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 11100 | 0.867 | 0.867 | other | incidence rate ratio | 0.141 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.202” |  |

*Why est_50 is the main estimate:* Main estimate for this specific subgroup.

### E51 — In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_51 | main | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 11100 | 0.949 | 0.949 | other | incidence rate ratio | 0.185 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193 (0” |  |

*Why est_51 is the main estimate:* Main estimate for this specific subgroup.

### E52 — In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_52 | main | Table 9, col (6) Templating and Markup, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 3773 | 1.664 | 1.664 | other | incidence rate ratio | 0.65 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1” |  |

*Why est_52 is the main estimate:* Main estimate for this specific subgroup.

### E53 — In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_53 | main | Table 9, col (6) Templating and Markup, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 3773 | 1.763 | 1.763 | other | incidence rate ratio | 0.723 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193” |  |

*Why est_53 is the main estimate:* Main estimate for this specific subgroup.

### E54 — In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_54 | main | Table 9, col (7) Domain-Specific, row Treatment × AfterBan | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 6322 | 0.355** | 0.355 | other | incidence rate ratio | 0.113 |  |  | ** |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.202” |  |

*Why est_54 is the main estimate:* Main estimate for this specific subgroup.

### E55 — In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for Intermediate users, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_55 | main | Table 9, col (7) Domain-Specific, row Treatment × AfterLift | DiD model, intermediate users, language cluster |  |  |  |  |  |  | 6322 | 0.794 | 0.794 | other | incidence rate ratio | 0.226 |  |  |  |  | User ID | p. 41 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 1.193 (0” |  |

*Why est_55 is the main estimate:* Main estimate for this specific subgroup.

### E56 — In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_56 | main | Table A5, col (1) General Purpose, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 23092 | 1.187 | 1.187 | other | incidence rate ratio | 0.144 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187” |  |

*Why est_56 is the main estimate:* Main estimate for this estimand.

### E57 — In T1, T1 versus C on New Programming Language Acquisition: General Purpose, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_57 | main | Table A5, col (1) General Purpose, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 23092 | 0.906 | 0.906 | other | incidence rate ratio | 0.121 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906” |  |

*Why est_57 is the main estimate:* Main estimate for this estimand.

### E58 — In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_58 | main | Table A5, col (2) Web Development, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 41213 | 0.879 | 0.879 | other | incidence rate ratio | 0.081 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187” |  |

*Why est_58 is the main estimate:* Main estimate for this estimand.

### E59 — In T1, T1 versus C on New Programming Language Acquisition: Web Development, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_59 | main | Table A5, col (2) Web Development, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 41213 | 1.041 | 1.041 | other | incidence rate ratio | 0.107 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906 (0.121” |  |

*Why est_59 is the main estimate:* Main estimate for this estimand.

### E60 — In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_60 | main | Table A5, col (3) System Programming, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 13235 | 0.882 | 0.882 | other | incidence rate ratio | 0.154 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187 (0” |  |

*Why est_60 is the main estimate:* Main estimate for this estimand.

### E61 — In T1, T1 versus C on New Programming Language Acquisition: System Programming, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_61 | main | Table A5, col (3) System Programming, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 13235 | 0.794 | 0.794 | other | incidence rate ratio | 0.149 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906” |  |

*Why est_61 is the main estimate:* Main estimate for this estimand.

### E62 — In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_62 | main | Table A5, col (4) Scientific Computing, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 2815 | 1.234 | 1.234 | other | incidence rate ratio | 0.573 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187 (0.144” |  |

*Why est_62 is the main estimate:* Main estimate for this estimand.

### E63 — In T1, T1 versus C on New Programming Language Acquisition: Scientific Computing, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_63 | main | Table A5, col (4) Scientific Computing, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 2815 | 0.709 | 0.709 | other | incidence rate ratio | 0.316 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906” |  |

*Why est_63 is the main estimate:* Main estimate for this estimand.

### E64 — In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_64 | main | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 22933 | 0.908 | 0.908 | other | incidence rate ratio | 0.116 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187 (0.144) 0” |  |

*Why est_64 is the main estimate:* Main estimate for this estimand.

### E65 — In T1, T1 versus C on New Programming Language Acquisition: DevOps and Configuration, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_65 | main | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 22933 | 0.889 | 0.889 | other | incidence rate ratio | 0.121 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906” |  |

*Why est_65 is the main estimate:* Main estimate for this estimand.

### E66 — In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_66 | main | Table A5, col (6) Templating and Markup, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 7298 | 1.026 | 1.026 | other | incidence rate ratio | 0.281 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187 (0” |  |

*Why est_66 is the main estimate:* Main estimate for this estimand.

### E67 — In T1, T1 versus C on New Programming Language Acquisition: Templating and Markup, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_67 | main | Table A5, col (6) Templating and Markup, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 7298 | 1.013 | 1.013 | other | incidence rate ratio | 0.298 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906 (0.121” |  |

*Why est_67 is the main estimate:* Main estimate for this estimand.

### E68 — In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterBan (during the ban)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_68 | main | Table A5, col (7) Domain-Specific, row Treatment × AfterBan | DiD model, full sample, language cluster |  |  |  |  |  |  | 15014 | 0.702* | 0.702 | other | incidence rate ratio | 0.15 |  |  | * |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 1.187 (0” |  |

*Why est_68 is the main estimate:* Main estimate for this estimand.

### E69 — In T1, T1 versus C on New Programming Language Acquisition: Domain-Specific, for full sample, at AfterLift (after the ban was lifted)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_69 | main | Table A5, col (7) Domain-Specific, row Treatment × AfterLift | DiD model, full sample, language cluster |  |  |  |  |  |  | 15014 | 1.044 | 1.044 | other | incidence rate ratio | 0.203 |  |  |  |  | User ID | p. 66 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.906 (0.121” |  |

*Why est_69 is the main estimate:* Main estimate for this estimand.

### E70 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_70 | main | Table 5, col (1) Productivity, row Relative Week (-8) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.060 | 1.06 | other | incidence rate ratio | 0.047 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8) \| 1.060” |  |

*Why est_70 is the main estimate:* Main estimate for this horizon.

### E71 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_71 | main | Table 5, col (1) Productivity, row Relative Week (-7) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.066 | 1.066 | other | incidence rate ratio | 0.046 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7) \| 1.066” |  |

*Why est_71 is the main estimate:* Main estimate for this horizon.

### E72 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_72 | main | Table 5, col (1) Productivity, row Relative Week (-6) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.013 | 1.013 | other | incidence rate ratio | 0.043 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6) \| 1.013” |  |

*Why est_72 is the main estimate:* Main estimate for this horizon.

### E73 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_73 | main | Table 5, col (1) Productivity, row Relative Week (-5) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.030 | 1.03 | other | incidence rate ratio | 0.041 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5) \| 1.030” |  |

*Why est_73 is the main estimate:* Main estimate for this horizon.

### E74 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_74 | main | Table 5, col (1) Productivity, row Relative Week (-4) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.994 | 0.994 | other | incidence rate ratio | 0.038 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4) \| 0.994” |  |

*Why est_74 is the main estimate:* Main estimate for this horizon.

### E75 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_75 | main | Table 5, col (1) Productivity, row Relative Week (-3) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.986 | 0.986 | other | incidence rate ratio | 0.037 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3) \| 0.986” |  |

*Why est_75 is the main estimate:* Main estimate for this horizon.

### E76 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_76 | main | Table 5, col (1) Productivity, row Relative Week (-2) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.992 | 0.992 | other | incidence rate ratio | 0.036 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2) \| 0.992” |  |

*Why est_76 is the main estimate:* Main estimate for this horizon.

### E77 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_77 | main | Table 5, col (1) Productivity, row Relative Week (+1) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.921** | 0.921 | other | incidence rate ratio | 0.032 |  |  | ** |  | User ID | p. 29 ✓ “Relative Week (+1) \| 0.921**” |  |

*Why est_77 is the main estimate:* Main estimate for this horizon.

### E78 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_78 | main | Table 5, col (1) Productivity, row Relative Week (+2) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.971 | 0.971 | other | incidence rate ratio | 0.038 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2) \| 0.971” |  |

*Why est_78 is the main estimate:* Main estimate for this horizon.

### E79 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_79 | main | Table 5, col (1) Productivity, row Relative Week (+3) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.993 | 0.993 | other | incidence rate ratio | 0.039 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3) \| 0.993” |  |

*Why est_79 is the main estimate:* Main estimate for this horizon.

### E80 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_80 | main | Table 5, col (1) Productivity, row Relative Week (+4) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.926* | 0.926 | other | incidence rate ratio | 0.041 |  |  | * |  | User ID | p. 29 ✓ “Relative Week (+4) \| 0.926*” |  |

*Why est_80 is the main estimate:* Main estimate for this horizon.

### E81 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_81 | main | Table 5, col (1) Productivity, row Relative Week (+5) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.987 | 0.987 | other | incidence rate ratio | 0.039 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5) \| 0.987” |  |

*Why est_81 is the main estimate:* Main estimate for this horizon.

### E82 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_82 | main | Table 5, col (1) Productivity, row Relative Week (+6) | Event study model, full sample |  |  |  |  |  |  | 298632 | 0.980 | 0.98 | other | incidence rate ratio | 0.041 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6) \| 0.980” |  |

*Why est_82 is the main estimate:* Main estimate for this horizon.

### E83 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_83 | main | Table 5, col (1) Productivity, row Relative Week (+7) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.006 | 1.006 | other | incidence rate ratio | 0.045 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+7) \| 1.006” |  |

*Why est_83 is the main estimate:* Main estimate for this horizon.

### E84 — In T1, T1 versus C on Productivity, for full sample, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_84 | main | Table 5, col (1) Productivity, row Relative Week (+8) | Event study model, full sample |  |  |  |  |  |  | 298632 | 1.058 | 1.058 | other | incidence rate ratio | 0.049 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8) \| 1.058” |  |

*Why est_84 is the main estimate:* Main estimate for this horizon.

### E85 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_85 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.100 | 1.1 | other | incidence rate ratio | 0.077 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8) \| 1.100” |  |

*Why est_85 is the main estimate:* Main estimate for this horizon.

### E86 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_86 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.998 | 0.998 | other | incidence rate ratio | 0.07 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7) \| 0.998” |  |

*Why est_86 is the main estimate:* Main estimate for this horizon.

### E87 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_87 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.025 | 1.025 | other | incidence rate ratio | 0.068 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6) \| 1.025” |  |

*Why est_87 is the main estimate:* Main estimate for this horizon.

### E88 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_88 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.916 | 0.916 | other | incidence rate ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5) \| 0.916” |  |

*Why est_88 is the main estimate:* Main estimate for this horizon.

### E89 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_89 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.991 | 0.991 | other | incidence rate ratio | 0.067 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4) \| 0.991” |  |

*Why est_89 is the main estimate:* Main estimate for this horizon.

### E90 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_90 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.046 | 1.046 | other | incidence rate ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3) \| 1.046” |  |

*Why est_90 is the main estimate:* Main estimate for this horizon.

### E91 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_91 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.946 | 0.946 | other | incidence rate ratio | 0.053 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2) \| 0.946” |  |

*Why est_91 is the main estimate:* Main estimate for this horizon.

### E92 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_92 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.898 | 0.898 | other | incidence rate ratio | 0.062 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+1) \| 0.898” |  |

*Why est_92 is the main estimate:* Main estimate for this horizon.

### E93 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_93 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.036 | 1.036 | other | incidence rate ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2) \| 1.036” |  |

*Why est_93 is the main estimate:* Main estimate for this horizon.

### E94 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_94 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.982 | 0.982 | other | incidence rate ratio | 0.057 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3) \| 0.982” |  |

*Why est_94 is the main estimate:* Main estimate for this horizon.

### E95 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_95 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) | Event study model, full sample |  |  |  |  |  |  | 132598 | 0.990 | 0.99 | other | incidence rate ratio | 0.071 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+4) \| 0.990” |  |

*Why est_95 is the main estimate:* Main estimate for this horizon.

### E96 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_96 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.033 | 1.033 | other | incidence rate ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5) \| 1.033” |  |

*Why est_96 is the main estimate:* Main estimate for this horizon.

### E97 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_97 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.058 | 1.058 | other | incidence rate ratio | 0.067 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6) \| 1.058” |  |

*Why est_97 is the main estimate:* Main estimate for this horizon.

### E98 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_98 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.209*** | 1.209 | other | incidence rate ratio | 0.081 |  |  | *** |  | User ID | p. 29 ✓ “Relative Week (+7) \| 1.209***” |  |

*Why est_98 is the main estimate:* Main estimate for this horizon.

### E99 — In T1, T1 versus C on Knowledge Sharing, for full sample, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_99 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) | Event study model, full sample |  |  |  |  |  |  | 132598 | 1.106 | 1.106 | other | incidence rate ratio | 0.07 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8) \| 1.106” |  |

*Why est_99 is the main estimate:* Main estimate for this horizon.

### E100 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_100 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-8) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.961 | 0.961 | other | incidence rate ratio | 0.096 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8) \| 0.961” |  |

*Why est_100 is the main estimate:* Main estimate for this horizon.

### E101 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_101 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-7) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.877 | 0.877 | other | incidence rate ratio | 0.088 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7) \| 0.877” |  |

*Why est_101 is the main estimate:* Main estimate for this horizon.

### E102 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_102 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-6) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.115 | 1.115 | other | incidence rate ratio | 0.107 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6) \| 1.115” |  |

*Why est_102 is the main estimate:* Main estimate for this horizon.

### E103 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_103 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-5) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.000 | 1.0 | other | incidence rate ratio | 0.106 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5) \| 1.000” |  |

*Why est_103 is the main estimate:* Main estimate for this horizon.

### E104 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_104 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-4) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.051 | 1.051 | other | incidence rate ratio | 0.099 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4) \| 1.051” |  |

*Why est_104 is the main estimate:* Main estimate for this horizon.

### E105 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_105 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-3) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.908 | 0.908 | other | incidence rate ratio | 0.085 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3) \| 0.908” |  |

*Why est_105 is the main estimate:* Main estimate for this horizon.

### E106 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_106 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-2) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.164 | 1.164 | other | incidence rate ratio | 0.116 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2) \| 1.164” |  |

*Why est_106 is the main estimate:* Main estimate for this horizon.

### E107 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_107 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+1) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.938 | 0.938 | other | incidence rate ratio | 0.093 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+1) \| 0.938” |  |

*Why est_107 is the main estimate:* Main estimate for this horizon.

### E108 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_108 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+2) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.901 | 0.901 | other | incidence rate ratio | 0.096 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2) \| 0.901” |  |

*Why est_108 is the main estimate:* Main estimate for this horizon.

### E109 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_109 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+3) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.965 | 0.965 | other | incidence rate ratio | 0.109 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3) \| 0.965” |  |

*Why est_109 is the main estimate:* Main estimate for this horizon.

### E110 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_110 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+4) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.876 | 0.876 | other | incidence rate ratio | 0.103 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+4) \| 0.876” |  |

*Why est_110 is the main estimate:* Main estimate for this horizon.

### E111 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_111 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+5) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.998 | 0.998 | other | incidence rate ratio | 0.104 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5) \| 0.998” |  |

*Why est_111 is the main estimate:* Main estimate for this horizon.

### E112 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_112 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+6) | Event study model, full sample |  |  |  |  |  |  | 70766 | 0.946 | 0.946 | other | incidence rate ratio | 0.109 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6) \| 0.946” |  |

*Why est_112 is the main estimate:* Main estimate for this horizon.

### E113 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_113 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+7) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.098 | 1.098 | other | incidence rate ratio | 0.13 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+7) \| 1.098” |  |

*Why est_113 is the main estimate:* Main estimate for this horizon.

### E114 — In T1, T1 versus C on Skill Acquisition, for full sample, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_114 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+8) | Event study model, full sample |  |  |  |  |  |  | 70766 | 1.077 | 1.077 | other | incidence rate ratio | 0.111 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8) \| 1.077” |  |

*Why est_114 is the main estimate:* Main estimate for this horizon.

### Effect estimates in the exhibits that belong to no estimand

- Table 4, Row 'Working Days', columns (1), (2), (3): Control variable coefficient for Working Days
- Table 6, Row 'Working Days', all columns: Control variable coefficient for Working Days
- Table 7, Row 'Working Days', all columns: Control variable coefficient for Working Days
- Table A1, Row 'Working Days': Control variable coefficient for Working Days
- Table A4, Columns (2), (4), (6): Redundant main results identical to Table 4, shown for comparison
- Table A4, Row 'Working Days', all columns: Control variable coefficient for Working Days

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 23 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 19 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 2 |
| period_end_year | 2023 (p. 18 ✓) |
| period_end_month | 5 |
| sample_size | 88022 (p. 19 ✓) |
| preregistered | null |
| incentivized | "no" (p. 16 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | ["other"] [proposed: skill acquisition and knowledge sharing] (p. 2 ✓) |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study analyzes a natural experiment created by a localized, four-week ban on ChatGPT in Italy. Developers in Italy are compared with developers in France and Portugal acting as the control group." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Collaborative open-source software development on GitHub" |
| task_label | "programming" (p. 11 ✓) |
| soc_major_group | "15" (p. 3 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Observational data analyzing various tasks developers perform on GitHub, categorized into productivity, knowledge sharing, and skill acquisition." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Italy (Treatment Group)" |
| is_baseline | true |
| control_type | "no_ai_after" (p. 23 ✓) |
| sample_population | "software developers located in Italy" (p. 18 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Italy"] (p. 18 ✓) |
| n_arm | 21151 (p. 56 ✓) |
| arm_description | "Access to ChatGPT, interrupted by a 4-week complete ban" (p. 23 ✓) |
| arm_notes | "Because this arm represents the state without AI access (during the ban period), AI variables are coded as none/null per codebook instructions for a no-AI reference arm." |
| ai_model | null |
| ai_role | "none" |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "France and Portugal (Control Group)" |
| is_baseline | false |
| control_type | null (p. 23 ✓) |
| sample_population | "developers in two similar countries, France and Portugal" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "expert" (p. 3 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["France", "Portugal"] (p. 18 ✓) |
| n_arm | null (p. 23 ✓) |
| arm_description | "Continuous, uninterrupted access to ChatGPT throughout the 16-week observation period" (p. 23 ✓) |
| arm_notes | "Sum of counts for France (53,918) and Portugal (12,953)." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 228 result row(s) (114 reference-arm rows, 228 marked main). Quotes found: 383/383.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.936*** | 0.021 | *** | Table 4, col (1) Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 4, col (1) Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.993 | 0.026 |  | Table 4, col (1) Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.972 | 0.035 |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.096** | 0.05 | ** | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.916* | 0.047 | * | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.013 | 0.054 |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.948** | 0.024 | ** | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.999 | 0.031 |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.972 | 0.035 |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.058 | 0.046 |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.838** | 0.062 | ** | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.942 | 0.079 |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Non-GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Non-GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.915** | 0.041 | ** | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.988 | 0.05 |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Non-GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Non-GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.982 | 0.153 |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.235 | 0.251 |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Non-GHC-covered repositories | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Non-GHC-covered repositories | AfterBan (during the ban) | main | ✓ |  |  |  | 0.913 | 0.091 |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Non-GHC-covered repositories | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.069 | 0.109 |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Novice users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Novice Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Novice users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.848*** | 0.036 | *** | Table 7, col (1) Novice Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Novice users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Novice Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Novice users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.915* | 0.045 | * | Table 7, col (1) Novice Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Novice users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Novice users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.852 | 0.12 |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Novice users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Novice users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.950 | 0.145 |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Novice users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Novice users | AfterBan (during the ban) | main | ✓ |  |  |  | 1.048 | 0.082 |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Novice users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Novice users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.138 | 0.1 |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.950 | 0.03 |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.991 | 0.038 |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 1.033 | 0.064 |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.223** | 0.099 | ** | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.848** | 0.063 | ** | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.945 | 0.075 |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Advanced users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Advanced users | AfterBan (during the ban) | main | ✓ |  |  |  | 1.004 | 0.043 |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | Advanced users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | Advanced users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.071 | 0.057 |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Advanced users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Advanced users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.954 | 0.043 |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Advanced users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | Advanced users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.030 | 0.058 |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Advanced users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Advanced users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.891 | 0.115 |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | Advanced users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | Advanced users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.816 | 0.117 |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Project Initiation | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A1, col Project Initiation, row Treatment × AfterBan |
| T1 | T1 | C | Project Initiation | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 1.021 | 0.029 |  | Table A1, col Project Initiation, row Treatment × AfterBan |
| T1 | C |  | Project Initiation | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A1, col Project Initiation, row Treatment × AfterLift |
| T1 | T1 | C | Project Initiation | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.099*** | 0.032 | *** | Table A1, col Project Initiation, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Immediate Effect (first week of ban) | reference | ✓ |  |  |  |  |  |  | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Immediate Effect (first week of ban) | main | ✓ |  |  |  | 0.913*** | 0.027 | *** | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Immediate Effect (first week of ban) | reference | ✓ |  |  |  |  |  |  | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Immediate Effect (first week of ban) | main | ✓ |  |  |  | 0.880* | 0.059 | * | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Immediate Effect (first week of ban) | reference | ✓ |  |  |  |  |  |  | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Immediate Effect (first week of ban) | main | ✓ |  |  |  | 0.937 | 0.088 |  | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: General Purpose | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) General Purpose, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: General Purpose | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 1.202 | 0.219 |  | Table 9, col (1) General Purpose, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: General Purpose | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (1) General Purpose, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: General Purpose | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.193 | 0.232 |  | Table 9, col (1) General Purpose, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Web Development | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (2) Web Development, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Web Development | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.692* | 0.103 | * | Table 9, col (2) Web Development, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Web Development | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (2) Web Development, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Web Development | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.743 | 0.131 |  | Table 9, col (2) Web Development, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: System Programming | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) System Programming, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: System Programming | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.499** | 0.121 | ** | Table 9, col (3) System Programming, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: System Programming | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (3) System Programming, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: System Programming | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.593 | 0.172 |  | Table 9, col (3) System Programming, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Scientific Computing | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Scientific Computing | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 2.215 | 1.545 |  | Table 9, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Scientific Computing | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Scientific Computing | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.229 | 0.936 |  | Table 9, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: DevOps and Configuration | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: DevOps and Configuration | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.867 | 0.141 |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: DevOps and Configuration | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: DevOps and Configuration | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.949 | 0.185 |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Templating and Markup | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Templating and Markup | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 1.664 | 0.65 |  | Table 9, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Templating and Markup | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Templating and Markup | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.763 | 0.723 |  | Table 9, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Domain-Specific | Intermediate users | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table 9, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Domain-Specific | Intermediate users | AfterBan (during the ban) | main | ✓ |  |  |  | 0.355** | 0.113 | ** | Table 9, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Domain-Specific | Intermediate users | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table 9, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Domain-Specific | Intermediate users | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.794 | 0.226 |  | Table 9, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: General Purpose | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (1) General Purpose, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: General Purpose | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 1.187 | 0.144 |  | Table A5, col (1) General Purpose, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: General Purpose | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (1) General Purpose, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: General Purpose | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.906 | 0.121 |  | Table A5, col (1) General Purpose, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Web Development | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (2) Web Development, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Web Development | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.879 | 0.081 |  | Table A5, col (2) Web Development, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Web Development | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (2) Web Development, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Web Development | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.041 | 0.107 |  | Table A5, col (2) Web Development, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: System Programming | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (3) System Programming, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: System Programming | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.882 | 0.154 |  | Table A5, col (3) System Programming, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: System Programming | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (3) System Programming, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: System Programming | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.794 | 0.149 |  | Table A5, col (3) System Programming, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Scientific Computing | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Scientific Computing | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 1.234 | 0.573 |  | Table A5, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Scientific Computing | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Scientific Computing | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.709 | 0.316 |  | Table A5, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: DevOps and Configuration | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: DevOps and Configuration | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.908 | 0.116 |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: DevOps and Configuration | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: DevOps and Configuration | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 0.889 | 0.121 |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Templating and Markup | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Templating and Markup | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 1.026 | 0.281 |  | Table A5, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Templating and Markup | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Templating and Markup | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.013 | 0.298 |  | Table A5, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition: Domain-Specific | full sample | AfterBan (during the ban) | reference | ✓ |  |  |  |  |  |  | Table A5, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition: Domain-Specific | full sample | AfterBan (during the ban) | main | ✓ |  |  |  | 0.702* | 0.15 | * | Table A5, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition: Domain-Specific | full sample | AfterLift (after the ban was lifted) | reference | ✓ |  |  |  |  |  |  | Table A5, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition: Domain-Specific | full sample | AfterLift (after the ban was lifted) | main | ✓ |  |  |  | 1.044 | 0.203 |  | Table A5, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-8) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-8) | main | ✓ |  |  |  | 1.060 | 0.047 |  | Table 5, col (1) Productivity, row Relative Week (-8) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-7) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-7) | main | ✓ |  |  |  | 1.066 | 0.046 |  | Table 5, col (1) Productivity, row Relative Week (-7) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-6) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.013 | 0.043 |  | Table 5, col (1) Productivity, row Relative Week (-6) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-5) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-5) | main | ✓ |  |  |  | 1.030 | 0.041 |  | Table 5, col (1) Productivity, row Relative Week (-5) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-4) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-4) | main | ✓ |  |  |  | 0.994 | 0.038 |  | Table 5, col (1) Productivity, row Relative Week (-4) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-3) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-3) | main | ✓ |  |  |  | 0.986 | 0.037 |  | Table 5, col (1) Productivity, row Relative Week (-3) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-2) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (-2) | main | ✓ |  |  |  | 0.992 | 0.036 |  | Table 5, col (1) Productivity, row Relative Week (-2) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+1) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+1) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.921** | 0.032 | ** | Table 5, col (1) Productivity, row Relative Week (+1) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+2) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+2) | main | ✓ |  |  |  | 0.971 | 0.038 |  | Table 5, col (1) Productivity, row Relative Week (+2) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+3) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.993 | 0.039 |  | Table 5, col (1) Productivity, row Relative Week (+3) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+4) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.926* | 0.041 | * | Table 5, col (1) Productivity, row Relative Week (+4) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+5) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+5) | main | ✓ |  |  |  | 0.987 | 0.039 |  | Table 5, col (1) Productivity, row Relative Week (+5) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+6) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+6) | main | ✓ |  |  |  | 0.980 | 0.041 |  | Table 5, col (1) Productivity, row Relative Week (+6) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+7) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.006 | 0.045 |  | Table 5, col (1) Productivity, row Relative Week (+7) |
| T1 | C |  | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+8) |
| T1 | T1 | C | Productivity (Repository creations, code commits, and pull requests) | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.058 | 0.049 |  | Table 5, col (1) Productivity, row Relative Week (+8) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-8) | main | ✓ |  |  |  | 1.100 | 0.077 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-7) | main | ✓ |  |  |  | 0.998 | 0.07 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.025 | 0.068 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-5) | main | ✓ |  |  |  | 0.916 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-4) | main | ✓ |  |  |  | 0.991 | 0.067 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-3) | main | ✓ |  |  |  | 1.046 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (-2) | main | ✓ |  |  |  | 0.946 | 0.053 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+1) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.898 | 0.062 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+2) | main | ✓ |  |  |  | 1.036 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.982 | 0.057 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.990 | 0.071 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+5) | main | ✓ |  |  |  | 1.033 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+6) | main | ✓ |  |  |  | 1.058 | 0.067 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.209*** | 0.081 | *** | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) |
| T1 | C |  | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) |
| T1 | T1 | C | Knowledge Sharing (Pull request reviews, issue reports, and discussion participations) | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.106 | 0.07 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-8) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-8) | main | ✓ |  |  |  | 0.961 | 0.096 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-8) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-7) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-7) | main | ✓ |  |  |  | 0.877 | 0.088 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-7) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-6) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.115 | 0.107 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-6) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-5) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-5) | main | ✓ |  |  |  | 1.000 | 0.106 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-5) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-4) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-4) | main | ✓ |  |  |  | 1.051 | 0.099 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-4) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-3) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-3) | main | ✓ |  |  |  | 0.908 | 0.085 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-3) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-2) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (-2) | main | ✓ |  |  |  | 1.164 | 0.116 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-2) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+1) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+1) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.938 | 0.093 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+1) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+2) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+2) | main | ✓ |  |  |  | 0.901 | 0.096 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+2) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+3) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.965 | 0.109 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+3) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+4) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.876 | 0.103 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+4) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+5) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+5) | main | ✓ |  |  |  | 0.998 | 0.104 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+5) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+6) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+6) | main | ✓ |  |  |  | 0.946 | 0.109 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+6) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+7) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.098 | 0.13 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+7) |
| T1 | C |  | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+8) |
| T1 | T1 | C | Skill Acquisition (Number of new programming languages used) | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.077 | 0.111 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+8) |

### Checks: 55 failing, 243 warnings

- **fail** `tasks[0].results[5].effect:effect_value` number_not_in_quote: effect_value = -0.972 does not appear in its quote
- **fail** `tasks[0].results[7].effect:effect_value` number_not_in_quote: effect_value = -1.096 does not appear in its quote
- **fail** `tasks[0].results[9].effect:effect_value` number_not_in_quote: effect_value = -0.916 does not appear in its quote
- **fail** `tasks[0].results[11].effect:effect_value` number_not_in_quote: effect_value = -1.013 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = -0.972 does not appear in its quote
- **fail** `tasks[0].results[19].effect:effect_value` number_not_in_quote: effect_value = -1.058 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = -0.838 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = -0.942 does not appear in its quote
- **fail** `tasks[0].results[25].effect:effect_value` number_not_in_quote: effect_value = -0.915 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = -0.988 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = -0.982 does not appear in its quote
- **fail** `tasks[0].results[31].effect:effect_value` number_not_in_quote: effect_value = -1.235 does not appear in its quote
- **fail** `tasks[0].results[35].effect:effect_value` number_not_in_quote: effect_value = -1.069 does not appear in its quote
- **fail** `tasks[0].results[37].effect:se` number_not_in_quote: se = 0.036 does not appear in its quote
- **fail** `tasks[0].results[41].effect:effect_value` number_not_in_quote: effect_value = -0.852 does not appear in its quote
- **fail** `tasks[0].results[43].effect:effect_value` number_not_in_quote: effect_value = -0.95 does not appear in its quote
- **fail** `tasks[0].results[45].effect:effect_value` number_not_in_quote: effect_value = -1.048 does not appear in its quote
- **fail** `tasks[0].results[47].effect:effect_value` number_not_in_quote: effect_value = -1.138 does not appear in its quote
- **fail** `tasks[0].results[49].effect:effect_value` number_not_in_quote: effect_value = -0.95 does not appear in its quote
- **fail** `tasks[0].results[51].effect:effect_value` number_not_in_quote: effect_value = -0.991 does not appear in its quote
- **fail** `tasks[0].results[53].effect:effect_value` number_not_in_quote: effect_value = -1.033 does not appear in its quote
- **fail** `tasks[0].results[55].effect:se` number_not_in_quote: se = 0.099 does not appear in its quote
- **fail** `tasks[0].results[59].effect:effect_value` number_not_in_quote: effect_value = -0.945 does not appear in its quote
- **fail** `tasks[0].results[61].effect:effect_value` number_not_in_quote: effect_value = -1.004 does not appear in its quote
- **fail** `tasks[0].results[63].effect:effect_value` number_not_in_quote: effect_value = -1.071 does not appear in its quote
- **fail** `tasks[0].results[65].effect:effect_value` number_not_in_quote: effect_value = -0.954 does not appear in its quote
- **fail** `tasks[0].results[67].effect:effect_value` number_not_in_quote: effect_value = -1.03 does not appear in its quote
- **fail** `tasks[0].results[69].effect:effect_value` number_not_in_quote: effect_value = -0.891 does not appear in its quote
- **fail** `tasks[0].results[71].effect:effect_value` number_not_in_quote: effect_value = -0.816 does not appear in its quote
- **fail** `tasks[0].results[79].effect:effect_value` number_not_in_quote: effect_value = -0.88 does not appear in its quote
- **fail** `tasks[0].results[81].effect:effect_value` number_not_in_quote: effect_value = -0.937 does not appear in its quote
- **fail** `tasks[0].results[87].effect:effect_value` number_not_in_quote: effect_value = -0.692 does not appear in its quote
- **fail** `tasks[0].results[89].effect:effect_value` number_not_in_quote: effect_value = -0.743 does not appear in its quote
- **fail** `tasks[0].results[91].effect:effect_value` number_not_in_quote: effect_value = -0.499 does not appear in its quote
- **fail** `tasks[0].results[93].effect:effect_value` number_not_in_quote: effect_value = -0.593 does not appear in its quote
- **fail** `tasks[0].results[95].effect:effect_value` number_not_in_quote: effect_value = -2.215 does not appear in its quote
- **fail** `tasks[0].results[97].effect:effect_value` number_not_in_quote: effect_value = -1.229 does not appear in its quote
- **fail** `tasks[0].results[99].effect:effect_value` number_not_in_quote: effect_value = -0.867 does not appear in its quote
- **fail** `tasks[0].results[101].effect:effect_value` number_not_in_quote: effect_value = -0.949 does not appear in its quote
- **fail** `tasks[0].results[103].effect:effect_value` number_not_in_quote: effect_value = -1.664 does not appear in its quote
- **fail** `tasks[0].results[105].effect:effect_value` number_not_in_quote: effect_value = -1.763 does not appear in its quote
- **fail** `tasks[0].results[107].effect:effect_value` number_not_in_quote: effect_value = -0.355 does not appear in its quote
- **fail** `tasks[0].results[109].effect:effect_value` number_not_in_quote: effect_value = -0.794 does not appear in its quote
- **fail** `tasks[0].results[115].effect:effect_value` number_not_in_quote: effect_value = -0.879 does not appear in its quote
- **fail** `tasks[0].results[117].effect:effect_value` number_not_in_quote: effect_value = -1.041 does not appear in its quote
- **fail** `tasks[0].results[119].effect:effect_value` number_not_in_quote: effect_value = -0.882 does not appear in its quote
- **fail** `tasks[0].results[121].effect:effect_value` number_not_in_quote: effect_value = -0.794 does not appear in its quote
- **fail** `tasks[0].results[123].effect:effect_value` number_not_in_quote: effect_value = -1.234 does not appear in its quote
- **fail** `tasks[0].results[125].effect:effect_value` number_not_in_quote: effect_value = -0.709 does not appear in its quote
- **fail** `tasks[0].results[127].effect:effect_value` number_not_in_quote: effect_value = -0.908 does not appear in its quote
- **fail** `tasks[0].results[129].effect:effect_value` number_not_in_quote: effect_value = -0.889 does not appear in its quote
- **fail** `tasks[0].results[131].effect:effect_value` number_not_in_quote: effect_value = -1.026 does not appear in its quote
- **fail** `tasks[0].results[133].effect:effect_value` number_not_in_quote: effect_value = -1.013 does not appear in its quote
- **fail** `tasks[0].results[135].effect:effect_value` number_not_in_quote: effect_value = -0.702 does not appear in its quote
- **fail** `tasks[0].results[137].effect:effect_value` number_not_in_quote: effect_value = -1.044 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 149410 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 149410 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 79373 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 79373 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 29428 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 29428 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 108043 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 108043 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 18690 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 18690 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.251 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 26833 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.091 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 26833 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` n_not_in_quote: n_obs = 64612 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 64612 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 14396 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.12 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 14396 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.145 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 28123 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.082 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 28123 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.1 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 148961 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.03 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 148961 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.038 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 62674 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.064 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` n_not_in_quote: n_obs = 62674 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 30268 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.063 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:n_obs` number_on_page_not_in_quote: n_obs = 30268 is on the cited page but not in the quote
- **warn** `tasks[0].results[59].effect:se` number_on_page_not_in_quote: se = 0.075 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:n_obs` number_on_page_not_in_quote: n_obs = 85059 is on the cited page but not in the quote
- **warn** `tasks[0].results[61].effect:se` number_on_page_not_in_quote: se = 0.043 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 114 in both runs, 0 only here, 0 only in r2
- estimates: 114 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 4/4, arms 14/16
- design cells over 0 runs and the primary: 30 agree, 4 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.preregistered`: 'not_stated' by 2 of 3 readings; also None (1)
- `tasks[0].arms[0].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
- `tasks[0].arms[1].sample_expertise`: 'mixed' by 2 of 3 readings; also expert (1)
