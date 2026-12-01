# Split extraction, a trial — Beyond Code: The Multidimensional Impacts of Large Language Models in Software Development (51a593bef68f)

Four passes run 2026-12-01 03:00 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 271,632 input and 161,021 output tokens, about $2.48. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | OSS development on GitHub | Software developers' activity on GitHub, including code development, collaborative knowledge sharing, and skill acquisition over a 16-week period surrounding the temporary ban of ChatGPT in Italy. | GitHub users who listed their locations as Italy, France, or Portugal | p. 3 ✓ “we analyze the activity of software developers on the world’s largest OSS community, GitHub.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | other | France and Portugal | continuous access to ChatGPT without any ban | developers in two similar countries, France and Portugal | 66871 | p. 56 ✗ “Count France \| Count Portugal” | p. 3 ✓ “developers in two similar countries, France and Portugal (the control groups), encompassing a total of 88,022 GitHub users.” |
| T1 | T1 |  |  | Italy | abrupt, four-week ban on ChatGPT | all OSS developers in Italy | 21151 | p. 56 ✗ “Count Italy” | p. 3 ✓ “we compare the activity of all OSS developers in Italy (the treatment group) to that of developers in two similar countries” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o_prod | Productivity | count per week | up | performance | output_count | productivity_time | worker | aggregate of repository creations, code commits, and pull requests | p. 20 ✓ “The sum of repositories created, commits made, and pull requests submitted by the developer.” |
| o_know | Knowledge Sharing | count per week | up | behaviour |  | other | worker | aggregate of pull request reviews, issues reports, and discussions | p. 20 ✓ “The sum of pull requests reviewed, issues opened, and discussions participated in by the developer.” |
| o_skill | Skill Acquisition | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | tracking developers' use of new programming languages in their projects | p. 20 ✓ “The number of new programming languages used by the developer during the study period.” |
| o_init | Project Initiation | count per week | up | performance | output_count | productivity_time | worker | number of new codebases initialized or established | p. 55 ✓ “The dependent variable is Project Initiation. On GitHub, this activity is recorded as Creating a Repository.” |
| o_lang_gen | New Programming Language Acquisition - General Purpose | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the general-purpose category | p. 66 ✓ “In column (1), the dependent variable represents the total number of new programming languages learned within the General-Purpose category.” |
| o_lang_web | New Programming Language Acquisition - Web Development | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the web development category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |
| o_lang_sys | New Programming Language Acquisition - System Programming | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the system programming category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |
| o_lang_sci | New Programming Language Acquisition - Scientific Computing | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the scientific computing category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |
| o_lang_dev | New Programming Language Acquisition - DevOps and Configuration | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the devops and configuration category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |
| o_lang_tem | New Programming Language Acquisition - Templating and Markup | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the templating and markup category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |
| o_lang_dom | New Programming Language Acquisition - Domain-Specific | count | up | performance | output_count | productivity_time (from the kind; the model said other) | worker | number of new programming languages a user employed in their projects within the domain-specific category | p. 66 ✓ “Columns (2) through (7) represent the same for Web Development, System Programming, Scientific Computing, DevOps and Configuration, Templating and Markup, and Domain-Specific categories, respectively.” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_ban | T1 | T1 vs C | o_prod | full sample | AfterBan | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at AfterBan | p. 26 ✓ “the DiD coefficient for the ban period–Treatment × AfterBan–is less than one and statistically significant” |
| est_prod_lift | T1 | T1 vs C | o_prod | full sample | AfterLift | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at AfterLift | p. 26 ✓ “The Treatment × AfterLift coefficient captures the changes in productivity after the ban was lifted, relative to the pre-ban period in Italy.” |
| est_know_ban | T1 | T1 vs C | o_know | full sample | AfterBan | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at AfterBan | p. 27 ✓ “the DiD coefficient for the ban period–Treatment × AfterBan–is not statistically significant at conventional significance levels.” |
| est_know_lift | T1 | T1 vs C | o_know | full sample | AfterLift | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at AfterLift | p. 27 ✓ “the DiD coefficient for the after lift period–Treatment × AfterLift–is greater than one and statistically significant” |
| est_skill_ban | T1 | T1 vs C | o_skill | full sample | AfterBan | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at AfterBan | p. 27 ✓ “the DiD coefficient for the ban period–Treatment × AfterBan–is less than one and significant” |
| est_skill_lift | T1 | T1 vs C | o_skill | full sample | AfterLift | other |  | Table 4, Table 6, Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at AfterLift | p. 28 ✓ “The DiD coefficient for the after-lift period–Treatment × AfterLift–is not statistically significant at conventional significance levels” |
| est_prod_im | T1 | T1 vs C | o_prod | full sample | Immediate Effect | other |  | Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Immediate Effect | p. 33 ✓ “we conduct a supplementary analysis by restricting our observation window to the first week of the ban” |
| est_know_im | T1 | T1 vs C | o_know | full sample | Immediate Effect | other |  | Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Immediate Effect | p. 63 ✓ “similar to the complete-dataset findings, the DiD coefficient for the knowledge sharing variable remains non-significant at the 5% level” |
| est_skill_im | T1 | T1 vs C | o_skill | full sample | Immediate Effect | other |  | Table A4 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Immediate Effect | p. 63 ✓ “the DiD coefficient for skill acquisition is quantitatively similar to the coefficient from the full observation window, albeit insignificant” |
| est_prod_ghc_ban | T1 | T1 vs C | o_prod | GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_prod_ghc_lift | T1 | T1 vs C | o_prod | GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_prod_nghc_ban | T1 | T1 vs C | o_prod | Non-GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Non-GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_prod_nghc_lift | T1 | T1 vs C | o_prod | Non-GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Non-GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_know_ghc_ban | T1 | T1 vs C | o_know | GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_know_ghc_lift | T1 | T1 vs C | o_know | GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_know_nghc_ban | T1 | T1 vs C | o_know | Non-GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Non-GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_know_nghc_lift | T1 | T1 vs C | o_know | Non-GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Non-GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_skill_ghc_ban | T1 | T1 vs C | o_skill | GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_skill_ghc_lift | T1 | T1 vs C | o_skill | GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_skill_nghc_ban | T1 | T1 vs C | o_skill | Non-GHC Repos | AfterBan | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Non-GHC Repos, at AfterBan | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_skill_nghc_lift | T1 | T1 vs C | o_skill | Non-GHC Repos | AfterLift | other |  | Table 6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Non-GHC Repos, at AfterLift | p. 31 ✓ “we re-estimated the models separately for the two subsamples—GHC-covered and non-GHC-covered repositories.” |
| est_prod_nov_ban | T1 | T1 vs C | o_prod | Novice | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Novice, at AfterBan | p. 34 ✓ “the ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in productivity for novice users in the treated country” |
| est_prod_nov_lift | T1 | T1 vs C | o_prod | Novice | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Novice, at AfterLift | p. 34 ✓ “Reinstating access to ChatGPT after lifting the ban did not significantly affect productivity for any subgroup relative to the pre-ban period.” |
| est_prod_int_ban | T1 | T1 vs C | o_prod | Intermediate | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Intermediate, at AfterBan | p. 34 ✓ “intermediate and advanced users did not experience significant changes in productivity due to the ban.” |
| est_prod_int_lift | T1 | T1 vs C | o_prod | Intermediate | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Intermediate, at AfterLift | p. 34 ✓ “Reinstating access to ChatGPT after lifting the ban did not significantly affect productivity for any subgroup relative to the pre-ban period.” |
| est_prod_adv_ban | T1 | T1 vs C | o_prod | Advanced | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Advanced, at AfterBan | p. 34 ✓ “intermediate and advanced users did not experience significant changes in productivity due to the ban.” |
| est_prod_adv_lift | T1 | T1 vs C | o_prod | Advanced | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Advanced, at AfterLift | p. 34 ✓ “Reinstating access to ChatGPT after lifting the ban did not significantly affect productivity for any subgroup relative to the pre-ban period.” |
| est_know_nov_ban | T1 | T1 vs C | o_know | Novice | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Novice, at AfterBan | p. 35 ✓ “The ban on ChatGPT did not significantly impact knowledge sharing across any experience group.” |
| est_know_nov_lift | T1 | T1 vs C | o_know | Novice | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Novice, at AfterLift | p. 35 ✓ “the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users, with no significant changes observed for novice or advanced users.” |
| est_know_int_ban | T1 | T1 vs C | o_know | Intermediate | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Intermediate, at AfterBan | p. 35 ✓ “The ban on ChatGPT did not significantly impact knowledge sharing across any experience group.” |
| est_know_int_lift | T1 | T1 vs C | o_know | Intermediate | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Intermediate, at AfterLift | p. 35 ✓ “the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users” |
| est_know_adv_ban | T1 | T1 vs C | o_know | Advanced | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Advanced, at AfterBan | p. 35 ✓ “The ban on ChatGPT did not significantly impact knowledge sharing across any experience group.” |
| est_know_adv_lift | T1 | T1 vs C | o_know | Advanced | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Advanced, at AfterLift | p. 35 ✓ “the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users, with no significant changes observed for novice or advanced users.” |
| est_skill_nov_ban | T1 | T1 vs C | o_skill | Novice | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Novice, at AfterBan | p. 36 ✓ “novice and advanced users did not experience significant changes in skill acquisition due to either the ban or the lift, relative to the pre-ban period.” |
| est_skill_nov_lift | T1 | T1 vs C | o_skill | Novice | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Novice, at AfterLift | p. 36 ✓ “novice and advanced users did not experience significant changes in skill acquisition due to either the ban or the lift, relative to the pre-ban period.” |
| est_skill_int_ban | T1 | T1 vs C | o_skill | Intermediate | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Intermediate, at AfterBan | p. 36 ✓ “The ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in skill acquisition among intermediate users in the treated country.” |
| est_skill_int_lift | T1 | T1 vs C | o_skill | Intermediate | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Intermediate, at AfterLift | p. 34 ✓ “we apply the empirical framework outlined in Section 4.2 to each corresponding sub-sample.” |
| est_skill_adv_ban | T1 | T1 vs C | o_skill | Advanced | AfterBan | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Advanced, at AfterBan | p. 36 ✓ “novice and advanced users did not experience significant changes in skill acquisition due to either the ban or the lift, relative to the pre-ban period.” |
| est_skill_adv_lift | T1 | T1 vs C | o_skill | Advanced | AfterLift | other |  | Table 7 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Advanced, at AfterLift | p. 36 ✓ “novice and advanced users did not experience significant changes in skill acquisition due to either the ban or the lift, relative to the pre-ban period.” |
| est_init_lift | T1 | T1 vs C | o_init | full sample | AfterLift | other |  | Table A1 | In OSS development on GitHub, Italy versus France and Portugal on Project Initiation, at AfterLift | p. 14 ✓ “our analysis indicates that following the lifting of the ban, project initiation by software developers increased by 9.9%.” |
| est_init_ban | T1 | T1 vs C | o_init | full sample | AfterBan | other |  | Table A1 | In OSS development on GitHub, Italy versus France and Portugal on Project Initiation, at AfterBan | p. 14 ✓ “Using the methodology outlined in Sections 4 and 5, we examined the initiation activities of software developers.” |
| est_lang_gen_int_ban | T1 | T1 vs C | o_lang_gen | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, for Intermediate, at AfterBan | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_gen_int_lift | T1 | T1 vs C | o_lang_gen | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_web_int_ban | T1 | T1 vs C | o_lang_web | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, for Intermediate, at AfterBan | p. 42 ✓ “the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0.692 – 1) in learning web development languages” |
| est_lang_web_int_lift | T1 | T1 vs C | o_lang_web | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_sys_int_ban | T1 | T1 vs C | o_lang_sys | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, for Intermediate, at AfterBan | p. 42 ✓ “the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0.692 – 1) in learning web development languages, a 50.1% decrease (calculated as 0.499 – 1) in learning system programming languages” |
| est_lang_sys_int_lift | T1 | T1 vs C | o_lang_sys | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_sci_int_ban | T1 | T1 vs C | o_lang_sci | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, for Intermediate, at AfterBan | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_sci_int_lift | T1 | T1 vs C | o_lang_sci | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_dev_int_ban | T1 | T1 vs C | o_lang_dev | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, for Intermediate, at AfterBan | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_dev_int_lift | T1 | T1 vs C | o_lang_dev | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_tem_int_ban | T1 | T1 vs C | o_lang_tem | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, for Intermediate, at AfterBan | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_tem_int_lift | T1 | T1 vs C | o_lang_tem | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_dom_int_ban | T1 | T1 vs C | o_lang_dom | Intermediate | AfterBan | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, for Intermediate, at AfterBan | p. 42 ✓ “and a 64.5% decrease (calculated as 0.355 – 1) in learning domain-specific languages.” |
| est_lang_dom_int_lift | T1 | T1 vs C | o_lang_dom | Intermediate | AfterLift | other |  | Table 9 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, for Intermediate, at AfterLift | p. 41 ✓ “For estimation, we use the same empirical framework outlined in Section 4.2.” |
| est_lang_gen_full_ban | T1 | T1 vs C | o_lang_gen | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_gen_full_lift | T1 | T1 vs C | o_lang_gen | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_web_full_ban | T1 | T1 vs C | o_lang_web | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_web_full_lift | T1 | T1 vs C | o_lang_web | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_sys_full_ban | T1 | T1 vs C | o_lang_sys | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_sys_full_lift | T1 | T1 vs C | o_lang_sys | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_sci_full_ban | T1 | T1 vs C | o_lang_sci | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_sci_full_lift | T1 | T1 vs C | o_lang_sci | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_dev_full_ban | T1 | T1 vs C | o_lang_dev | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_dev_full_lift | T1 | T1 vs C | o_lang_dev | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_tem_full_ban | T1 | T1 vs C | o_lang_tem | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_tem_full_lift | T1 | T1 vs C | o_lang_tem | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_dom_full_ban | T1 | T1 vs C | o_lang_dom | full sample | AfterBan | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, at AfterBan | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_lang_dom_full_lift | T1 | T1 vs C | o_lang_dom | full sample | AfterLift | other |  | Table A5 | In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, at AfterLift | p. 66 ✓ “neither the ban nor its lift had a significant effect on learning any language cluster, except for the domain-specific cluster.” |
| est_prod_rm8 | T1 | T1 vs C | o_prod | full sample | Relative Week (-8) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm7 | T1 | T1 vs C | o_prod | full sample | Relative Week (-7) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm6 | T1 | T1 vs C | o_prod | full sample | Relative Week (-6) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm5 | T1 | T1 vs C | o_prod | full sample | Relative Week (-5) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm4 | T1 | T1 vs C | o_prod | full sample | Relative Week (-4) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm3 | T1 | T1 vs C | o_prod | full sample | Relative Week (-3) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_rm2 | T1 | T1 vs C | o_prod | full sample | Relative Week (-2) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p1 | T1 | T1 vs C | o_prod | full sample | Relative Week (+1) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p2 | T1 | T1 vs C | o_prod | full sample | Relative Week (+2) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p3 | T1 | T1 vs C | o_prod | full sample | Relative Week (+3) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p4 | T1 | T1 vs C | o_prod | full sample | Relative Week (+4) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p5 | T1 | T1 vs C | o_prod | full sample | Relative Week (+5) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p6 | T1 | T1 vs C | o_prod | full sample | Relative Week (+6) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p7 | T1 | T1 vs C | o_prod | full sample | Relative Week (+7) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_prod_p8 | T1 | T1 vs C | o_prod | full sample | Relative Week (+8) | other |  | Table 5, Figure A4 | In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm8 | T1 | T1 vs C | o_know | full sample | Relative Week (-8) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm7 | T1 | T1 vs C | o_know | full sample | Relative Week (-7) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm6 | T1 | T1 vs C | o_know | full sample | Relative Week (-6) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm5 | T1 | T1 vs C | o_know | full sample | Relative Week (-5) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm4 | T1 | T1 vs C | o_know | full sample | Relative Week (-4) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm3 | T1 | T1 vs C | o_know | full sample | Relative Week (-3) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_rm2 | T1 | T1 vs C | o_know | full sample | Relative Week (-2) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p1 | T1 | T1 vs C | o_know | full sample | Relative Week (+1) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p2 | T1 | T1 vs C | o_know | full sample | Relative Week (+2) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p3 | T1 | T1 vs C | o_know | full sample | Relative Week (+3) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p4 | T1 | T1 vs C | o_know | full sample | Relative Week (+4) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p5 | T1 | T1 vs C | o_know | full sample | Relative Week (+5) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p6 | T1 | T1 vs C | o_know | full sample | Relative Week (+6) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p7 | T1 | T1 vs C | o_know | full sample | Relative Week (+7) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_know_p8 | T1 | T1 vs C | o_know | full sample | Relative Week (+8) | other |  | Table 5, Figure A5 | In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm8 | T1 | T1 vs C | o_skill | full sample | Relative Week (-8) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm7 | T1 | T1 vs C | o_skill | full sample | Relative Week (-7) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm6 | T1 | T1 vs C | o_skill | full sample | Relative Week (-6) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm5 | T1 | T1 vs C | o_skill | full sample | Relative Week (-5) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm4 | T1 | T1 vs C | o_skill | full sample | Relative Week (-4) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm3 | T1 | T1 vs C | o_skill | full sample | Relative Week (-3) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_rm2 | T1 | T1 vs C | o_skill | full sample | Relative Week (-2) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p1 | T1 | T1 vs C | o_skill | full sample | Relative Week (+1) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+1) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p2 | T1 | T1 vs C | o_skill | full sample | Relative Week (+2) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+2) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p3 | T1 | T1 vs C | o_skill | full sample | Relative Week (+3) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+3) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p4 | T1 | T1 vs C | o_skill | full sample | Relative Week (+4) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+4) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p5 | T1 | T1 vs C | o_skill | full sample | Relative Week (+5) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+5) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p6 | T1 | T1 vs C | o_skill | full sample | Relative Week (+6) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+6) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p7 | T1 | T1 vs C | o_skill | full sample | Relative Week (+7) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+7) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |
| est_skill_p8 | T1 | T1 vs C | o_skill | full sample | Relative Week (+8) | other |  | Table 5, Figure A6 | In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+8) | p. 25 ✓ “To verify whether the assumption of parallel trends holds across our three regression models, we employ a lead-lag specification” |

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

### est_prod_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_ban_main | main | Table 4, col (1) Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.936*** | 0.936 | difference_in_differences | ratio | 0.021 |  |  | <0.01 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0” | p. 26 ✓ “As shown in Column (1) of Table 4, the DiD coefficient for the ban period–Treatment× AfterBan–is less than one and statistically significant (𝛽𝐷𝑖𝐷(𝐵𝑎𝑛) = 0.936, p < 0.01), indicating a 6.4% decrease in productivity (calculated as 0.936 – 1) during the ban period for developers in the treated country, Italy.” |
| est_prod_ban_rob1 | robustness | Table 6, col (3) Main Results Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.936*** | 0.936 | difference_in_differences | ratio | 0.021 |  |  | <0.01 |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |
| est_prod_ban_rob2 | robustness | Table A4, col (2) Overall Effect Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.936*** | 0.936 | difference_in_differences | ratio | 0.021 |  |  | <0.01 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” |  |

*Why est_prod_ban_main is the main estimate:* Main table in the text

### est_prod_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_lift_main | main | Table 4, col (1) Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.993 | 0.993 | difference_in_differences | ratio | 0.026 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.993 (0.026) 1.096** (0.050) 1” |  |
| est_prod_lift_rob1 | robustness | Table 6, col (3) Main Results Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.993 | 0.993 | difference_in_differences | ratio | 0.026 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |
| est_prod_lift_rob2 | robustness | Table A4, col (2) Overall Effect Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 5.38 |  |  |  |  | 298632 | 0.993 | 0.993 | difference_in_differences | ratio | 0.026 |  |  |  |  | User ID | p. 63 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 – 0.993 (0.026) – 1.096** (0.050) – 1” |  |

*Why est_prod_lift_main is the main estimate:* Main table in the text

### est_know_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_ban_main | main | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 0.972 | 0.972 | difference_in_differences | ratio | 0.035 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0” |  |
| est_know_ban_rob1 | robustness | Table 6, col (6) Main Results Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 0.972 | 0.972 | difference_in_differences | ratio | 0.035 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |
| est_know_ban_rob2 | robustness | Table A4, col (4) Overall Effect Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 0.972 | 0.972 | difference_in_differences | ratio | 0.035 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” |  |

*Why est_know_ban_main is the main estimate:* Main table in the text

### est_know_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_lift_main | main | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 1.096** | 1.096 | difference_in_differences | ratio | 0.05 |  |  | <0.05 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.993 (0.026) 1.096** (0.050) 1” | p. 27 ✓ “As shown in Table 4, the DiD coefficient for the after lift period–Treatment× AfterLift–is greater than one and statistically significant ( 𝛽𝐷𝑖𝐷(𝐿𝑖𝑓𝑡) = 1.096, p < 0.05).” |
| est_know_lift_rob1 | robustness | Table 6, col (6) Main Results Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 1.096** | 1.096 | difference_in_differences | ratio | 0.05 |  |  | <0.05 |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |
| est_know_lift_rob2 | robustness | Table A4, col (4) Overall Effect Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.52 |  |  |  |  | 132598 | 1.096** | 1.096 | difference_in_differences | ratio | 0.05 |  |  | <0.05 |  | User ID | p. 63 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 – 0.993 (0.026) – 1.096** (0.050) – 1” |  |

*Why est_know_lift_main is the main estimate:* Main table in the text

### est_skill_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_ban_main | main | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 0.916* | 0.916 | difference_in_differences | ratio | 0.047 |  |  | <0.1 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0” | p. 4 ✓ “We further identify an 8.4% decline in developers' skill acquisition, measured through their use of new programming languages, which is an aspect impacting productivity, often overlooked yet critical for sustained innovation and adaptability.” |
| est_skill_ban_rob1 | robustness | Table 6, col (9) Main Results Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 0.916* | 0.916 | difference_in_differences | ratio | 0.047 |  |  | <0.1 |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |
| est_skill_ban_rob2 | robustness | Table A4, col (6) Overall Effect Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 0.916* | 0.916 | difference_in_differences | ratio | 0.047 |  |  | <0.1 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” |  |

*Why est_skill_ban_main is the main estimate:* Main table in the text

### est_skill_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_lift_main | main | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 1.013 | 1.013 | difference_in_differences | ratio | 0.054 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 0.993 (0.026) 1.096** (0.050) 1” |  |
| est_skill_lift_rob1 | robustness | Table 6, col (9) Main Results Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 1.013 | 1.013 | difference_in_differences | ratio | 0.054 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |
| est_skill_lift_rob2 | robustness | Table A4, col (6) Overall Effect Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.64 |  |  |  |  | 70766 | 1.013 | 1.013 | difference_in_differences | ratio | 0.054 |  |  |  |  | User ID | p. 63 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐿𝑖𝑓𝑡 – 0.993 (0.026) – 1.096** (0.050) – 1” |  |

*Why est_skill_lift_main is the main estimate:* Main table in the text

### est_prod_im — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Immediate Effect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_im_main | main | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 171628 | 0.913*** | 0.913 | difference_in_differences | ratio | 0.027 |  |  | <0.01 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” | p. 62 ✓ “Specifically, as shown in column (1) of Table A4, the regression using the limited-window sample indicates that the ban on ChatGPT resulted in an 8.7% decrease in productivity (calculated as 0.913 − 1) for users in Italy immediately following 35 Specifically” |

*Why est_prod_im_main is the main estimate:* Main table for immediate effect specification

### est_know_im — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Immediate Effect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_im_main | main | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 66066 | 0.880* | 0.88 | difference_in_differences | ratio | 0.059 |  |  | <0.1 |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” |  |

*Why est_know_im_main is the main estimate:* Main table for immediate effect specification

### est_skill_im — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Immediate Effect

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_im_main | main | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 39991 | 0.937 | 0.937 | difference_in_differences | ratio | 0.088 |  |  |  |  | User ID | p. 28 ✓ “𝑇𝑟𝑒𝑎𝑡𝑚𝑒𝑛𝑡 × 𝐴𝑓𝑡𝑒𝑟𝐵𝑎𝑛 0.936*** (0.021) 0.972 (0.035) 0.916” |  |

*Why est_skill_im_main is the main estimate:* Main table for immediate effect specification

### est_prod_ghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_ghc_ban_main | main | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 149410 | 0.948** | 0.948 | difference_in_differences | ratio | 0.024 |  |  | <0.05 |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_prod_ghc_ban_main is the main estimate:* Main table for subgroup specification

### est_prod_ghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_ghc_lift_main | main | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 149410 | 0.999 | 0.999 | difference_in_differences | ratio | 0.031 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_prod_ghc_lift_main is the main estimate:* Main table for subgroup specification

### est_prod_nghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Non-GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_nghc_ban_main | main | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 108043 | 0.915** | 0.915 | difference_in_differences | ratio | 0.041 |  |  | <0.05 |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_prod_nghc_ban_main is the main estimate:* Main table for subgroup specification

### est_prod_nghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Non-GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_nghc_lift_main | main | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 108043 | 0.988 | 0.988 | difference_in_differences | ratio | 0.05 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_prod_nghc_lift_main is the main estimate:* Main table for subgroup specification

### est_know_ghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_ghc_ban_main | main | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 79373 | 0.972 | 0.972 | difference_in_differences | ratio | 0.035 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_know_ghc_ban_main is the main estimate:* Main table for subgroup specification

### est_know_ghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_ghc_lift_main | main | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 79373 | 1.058 | 1.058 | difference_in_differences | ratio | 0.046 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_know_ghc_lift_main is the main estimate:* Main table for subgroup specification

### est_know_nghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Non-GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_nghc_ban_main | main | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 18690 | 0.982 | 0.982 | difference_in_differences | ratio | 0.153 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_know_nghc_ban_main is the main estimate:* Main table for subgroup specification

### est_know_nghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Non-GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_nghc_lift_main | main | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 18690 | 1.235 | 1.235 | difference_in_differences | ratio | 0.251 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_know_nghc_lift_main is the main estimate:* Main table for subgroup specification

### est_skill_ghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_ghc_ban_main | main | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 29428 | 0.838** | 0.838 | difference_in_differences | ratio | 0.062 |  |  | <0.05 |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_skill_ghc_ban_main is the main estimate:* Main table for subgroup specification

### est_skill_ghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_ghc_lift_main | main | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 29428 | 0.942 | 0.942 | difference_in_differences | ratio | 0.079 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_skill_ghc_lift_main is the main estimate:* Main table for subgroup specification

### est_skill_nghc_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Non-GHC Repos, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_nghc_ban_main | main | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 26833 | 0.913 | 0.913 | difference_in_differences | ratio | 0.091 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterBan \| 0.948** \| 0.915** \| 0.936*** \| 0.972 \| 0.982 \| 0.972 \| 0.838** \| 0.913 \| 0.916* \|” |  |

*Why est_skill_nghc_ban_main is the main estimate:* Main table for subgroup specification

### est_skill_nghc_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Non-GHC Repos, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_nghc_lift_main | main | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 26833 | 1.069 | 1.069 | difference_in_differences | ratio | 0.109 |  |  |  |  | User ID | p. 32 ✓ “Treatment × AfterLift \| 0.999 \| 0.988 \| 0.993 \| 1.058 \| 1.235 \| 1.096** \| 0.942 \| 1.069 \| 1.013 \|” |  |

*Why est_skill_nghc_lift_main is the main estimate:* Main table for subgroup specification

### est_prod_nov_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Novice, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_nov_ban_main | main | Table 7, col (1) Novice Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 64612 | 0.848*** | 0.848 | difference_in_differences | ratio | 0.036 |  |  | <0.01 |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” | p. 34 ✓ “As shown in columns (1) to (3), the ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in productivity for novice users in the treated country, which they did not fully recover from in the four weeks following the lift.” |

*Why est_prod_nov_ban_main is the main estimate:* Main table for subgroup specification

### est_prod_nov_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Novice, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_nov_lift_main | main | Table 7, col (1) Novice Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 64612 | 0.915* | 0.915 | difference_in_differences | ratio | 0.045 |  |  | <0.1 |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_prod_nov_lift_main is the main estimate:* Main table for subgroup specification

### est_prod_int_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_int_ban_main | main | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 148961 | 0.950 | 0.95 | difference_in_differences | ratio | 0.03 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_prod_int_ban_main is the main estimate:* Main table for subgroup specification

### est_prod_int_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_int_lift_main | main | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 148961 | 0.991 | 0.991 | difference_in_differences | ratio | 0.038 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_prod_int_lift_main is the main estimate:* Main table for subgroup specification

### est_prod_adv_ban — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Advanced, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_adv_ban_main | main | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 85059 | 1.004 | 1.004 | difference_in_differences | ratio | 0.043 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_prod_adv_ban_main is the main estimate:* Main table for subgroup specification

### est_prod_adv_lift — In OSS development on GitHub, Italy versus France and Portugal on Productivity, for Advanced, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_adv_lift_main | main | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 85059 | 1.071 | 1.071 | difference_in_differences | ratio | 0.057 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_prod_adv_lift_main is the main estimate:* Main table for subgroup specification

### est_know_nov_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Novice, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_nov_ban_main | main | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 14396 | 0.852 | 0.852 | difference_in_differences | ratio | 0.12 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_know_nov_ban_main is the main estimate:* Main table for subgroup specification

### est_know_nov_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Novice, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_nov_lift_main | main | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 14396 | 0.950 | 0.95 | difference_in_differences | ratio | 0.145 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_know_nov_lift_main is the main estimate:* Main table for subgroup specification

### est_know_int_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_int_ban_main | main | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 62674 | 1.033 | 1.033 | difference_in_differences | ratio | 0.064 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_know_int_ban_main is the main estimate:* Main table for subgroup specification

### est_know_int_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_int_lift_main | main | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 62674 | 1.223** | 1.223 | difference_in_differences | ratio | 0.099 |  |  | <0.05 |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” | p. 35 ✓ “However, the resumption of access led to a 22.3% increase (calculated as 1.223 – 1) in knowledge-sharing activity among intermediate users, with no significant changes observed for novice or advanced users.” |

*Why est_know_int_lift_main is the main estimate:* Main table for subgroup specification

### est_know_adv_ban — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Advanced, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_adv_ban_main | main | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 55528 | 0.954 | 0.954 | difference_in_differences | ratio | 0.043 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_know_adv_ban_main is the main estimate:* Main table for subgroup specification

### est_know_adv_lift — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, for Advanced, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_adv_lift_main | main | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 55528 | 1.030 | 1.03 | difference_in_differences | ratio | 0.058 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_know_adv_lift_main is the main estimate:* Main table for subgroup specification

### est_skill_nov_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Novice, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_nov_ban_main | main | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 28123 | 1.048 | 1.048 | difference_in_differences | ratio | 0.082 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_skill_nov_ban_main is the main estimate:* Main table for subgroup specification

### est_skill_nov_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Novice, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_nov_lift_main | main | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 28123 | 1.138 | 1.138 | difference_in_differences | ratio | 0.1 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_skill_nov_lift_main is the main estimate:* Main table for subgroup specification

### est_skill_int_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_int_ban_main | main | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 30268 | 0.848** | 0.848 | difference_in_differences | ratio | 0.063 |  |  | <0.05 |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” | p. 36 ✓ “The ban on ChatGPT led to a 15.2% decrease (calculated as 0.848 – 1) in skill acquisition among intermediate users in the treated country.” |

*Why est_skill_int_ban_main is the main estimate:* Main table for subgroup specification

### est_skill_int_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_int_lift_main | main | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 30268 | 0.945 | 0.945 | difference_in_differences | ratio | 0.075 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_skill_int_lift_main is the main estimate:* Main table for subgroup specification

### est_skill_adv_ban — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Advanced, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_adv_ban_main | main | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 12375 | 0.891 | 0.891 | difference_in_differences | ratio | 0.115 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterBan \| 0.848*** \| 0.950 \| 1.004 \| 0.852 \| 1.033 \| 0.954 \| 1.048 \| 0.848** \| 0.891 \|” |  |

*Why est_skill_adv_ban_main is the main estimate:* Main table for subgroup specification

### est_skill_adv_lift — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, for Advanced, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_adv_lift_main | main | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  |  |  |  |  |  | 12375 | 0.816 | 0.816 | difference_in_differences | ratio | 0.117 |  |  |  |  | User ID | p. 38 ✓ “Treatment × AfterLift \| 0.915* \| 0.991 \| 1.071 \| 0.950 \| 1.223** \| 1.030 \| 1.138 \| 0.945 \| 0.816 \|” |  |

*Why est_skill_adv_lift_main is the main estimate:* Main table for subgroup specification

### est_init_lift — In OSS development on GitHub, Italy versus France and Portugal on Project Initiation, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_init_lift_main | main | Table A1, col Project Initiation, row Treatment × AfterLift | Poisson regression with two-way fixed effects and controls |  | 0.22 |  |  |  |  | 260399 | 1.099*** | 1.099 | difference_in_differences | ratio | 0.032 |  |  | <0.01 |  | User ID | p. 55 ✓ “Treatment × AfterLift \| 1.099*** \|” | p. 14 ✓ “As shown in Table A1 in the Appendix, our analysis indicates that following the lifting of the ban, project initiation by software developers increased by 9.9%.” |

*Why est_init_lift_main is the main estimate:* Main table for this outcome

### est_init_ban — In OSS development on GitHub, Italy versus France and Portugal on Project Initiation, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_init_ban_1 | main | Table A1, col Project Initiation, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.22 |  |  |  |  | 260399 | 1.021 | 1.021 | ratio | incidence rate ratio | 0.029 |  |  |  |  | User ID | p. 55 ✓ “Treatment × AfterBan \| 1.021 \| (0.029)” |  |

*Why est_init_ban_1 is the main estimate:* Appendix table

### est_lang_gen_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_gen_int_ban_1 | main | Table 9, col (1) General Purpose, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.262 |  |  |  |  | 10132 | 1.202 | 1.202 | ratio | incidence rate ratio | 0.219 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” |  |

*Why est_lang_gen_int_ban_1 is the main estimate:* Main text table

### est_lang_gen_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_gen_int_lift_1 | main | Table 9, col (1) General Purpose, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.262 |  |  |  |  | 10132 | 1.193 | 1.193 | ratio | incidence rate ratio | 0.232 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_gen_int_lift_1 is the main estimate:* Main text table

### est_lang_web_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_web_int_ban_1 | main | Table 9, col (2) Web Development, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.419 |  |  |  |  | 15450 | 0.692* | 0.692 | ratio | incidence rate ratio | 0.103 |  |  | * |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” | p. 42 ✓ “As shown in columns (2) , (3), and (7) of Table 9, the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0. 692 – 1) in learning web development languages , a 50.1% decrease (calculated as 0. 499 – 1) in learning system programming languages, and a 64.5% decrease (calculated as 0.355 – 1) in learning domain-specific languages.” |

*Why est_lang_web_int_ban_1 is the main estimate:* Main text table

### est_lang_web_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_web_int_lift_1 | main | Table 9, col (2) Web Development, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.419 |  |  |  |  | 15450 | 0.743 | 0.743 | ratio | incidence rate ratio | 0.131 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_web_int_lift_1 is the main estimate:* Main text table

### est_lang_sys_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sys_int_ban_1 | main | Table 9, col (3) System Programming, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.285 |  |  |  |  | 6027 | 0.499** | 0.499 | ratio | incidence rate ratio | 0.121 |  |  | ** |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” | p. 42 ✓ “As shown in columns (2) , (3), and (7) of Table 9, the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0. 692 – 1) in learning web development languages , a 50.1% decrease (calculated as 0. 499 – 1) in learning system programming languages, and a 64.5% decrease (calculated as 0.355 – 1) in learning domain-specific languages.” |

*Why est_lang_sys_int_ban_1 is the main estimate:* Main text table

### est_lang_sys_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sys_int_lift_1 | main | Table 9, col (3) System Programming, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.285 |  |  |  |  | 6027 | 0.593 | 0.593 | ratio | incidence rate ratio | 0.172 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_sys_int_lift_1 is the main estimate:* Main text table

### est_lang_sci_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sci_int_ban_1 | main | Table 9, col (4) Scientific Computing, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.133 |  |  |  |  | 1401 | 2.215 | 2.215 | ratio | incidence rate ratio | 1.545 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” |  |

*Why est_lang_sci_int_ban_1 is the main estimate:* Main text table

### est_lang_sci_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sci_int_lift_1 | main | Table 9, col (4) Scientific Computing, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.133 |  |  |  |  | 1401 | 1.229 | 1.229 | ratio | incidence rate ratio | 0.936 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_sci_int_lift_1 is the main estimate:* Main text table

### est_lang_dev_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dev_int_ban_1 | main | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.291 |  |  |  |  | 11100 | 0.867 | 0.867 | ratio | incidence rate ratio | 0.141 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” |  |

*Why est_lang_dev_int_ban_1 is the main estimate:* Main text table

### est_lang_dev_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dev_int_lift_1 | main | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.291 |  |  |  |  | 11100 | 0.949 | 0.949 | ratio | incidence rate ratio | 0.185 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_dev_int_lift_1 is the main estimate:* Main text table

### est_lang_tem_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_tem_int_ban_1 | main | Table 9, col (6) Templating and Markup, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.183 |  |  |  |  | 3773 | 1.664 | 1.664 | ratio | incidence rate ratio | 0.65 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” |  |

*Why est_lang_tem_int_ban_1 is the main estimate:* Main text table

### est_lang_tem_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_tem_int_lift_1 | main | Table 9, col (6) Templating and Markup, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.183 |  |  |  |  | 3773 | 1.763 | 1.763 | ratio | incidence rate ratio | 0.723 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_tem_int_lift_1 is the main estimate:* Main text table

### est_lang_dom_int_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, for Intermediate, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dom_int_ban_1 | main | Table 9, col (7) Domain-Specific, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  | 0.224 |  |  |  |  | 6322 | 0.355** | 0.355 | ratio | incidence rate ratio | 0.113 |  |  | ** |  | User ID | p. 41 ✓ “Treatment × AfterBan \| 1.202 \| 0.692* \| 0.499** \| 2.215 \| 0.867 \| 1.664 \| 0.355**” | p. 42 ✓ “As shown in columns (2) , (3), and (7) of Table 9, the loss of access to ChatGPT led to a 30.8% decrease (calculated as 0. 692 – 1) in learning web development languages , a 50.1% decrease (calculated as 0. 499 – 1) in learning system programming languages, and a 64.5% decrease (calculated as 0.355 – 1) in learning domain-specific languages.” |

*Why est_lang_dom_int_ban_1 is the main estimate:* Main text table

### est_lang_dom_int_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, for Intermediate, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dom_int_lift_1 | main | Table 9, col (7) Domain-Specific, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  | 0.224 |  |  |  |  | 6322 | 0.794 | 0.794 | ratio | incidence rate ratio | 0.226 |  |  |  |  | User ID | p. 41 ✓ “Treatment × AfterLift \| 1.193 \| 0.743 \| 0.593 \| 1.229 \| 0.949 \| 1.763 \| 0.794” |  |

*Why est_lang_dom_int_lift_1 is the main estimate:* Main text table

### est_lang_gen_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_gen_full_ban_1 | main | Table A5, col (1) General Purpose, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 23092 | 1.187 | 1.187 | ratio | incidence rate ratio | 0.144 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_gen_full_ban_1 is the main estimate:* Appendix table

### est_lang_gen_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - General Purpose, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_gen_full_lift_1 | main | Table A5, col (1) General Purpose, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 23092 | 0.906 | 0.906 | ratio | incidence rate ratio | 0.121 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_gen_full_lift_1 is the main estimate:* Appendix table

### est_lang_web_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_web_full_ban_1 | main | Table A5, col (2) Web Development, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 41213 | 0.879 | 0.879 | ratio | incidence rate ratio | 0.081 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_web_full_ban_1 is the main estimate:* Appendix table

### est_lang_web_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Web Development, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_web_full_lift_1 | main | Table A5, col (2) Web Development, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 41213 | 1.041 | 1.041 | ratio | incidence rate ratio | 0.107 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_web_full_lift_1 is the main estimate:* Appendix table

### est_lang_sys_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sys_full_ban_1 | main | Table A5, col (3) System Programming, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 13235 | 0.882 | 0.882 | ratio | incidence rate ratio | 0.154 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_sys_full_ban_1 is the main estimate:* Appendix table

### est_lang_sys_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - System Programming, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sys_full_lift_1 | main | Table A5, col (3) System Programming, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 13235 | 0.794 | 0.794 | ratio | incidence rate ratio | 0.149 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_sys_full_lift_1 is the main estimate:* Appendix table

### est_lang_sci_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sci_full_ban_1 | main | Table A5, col (4) Scientific Computing, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 2815 | 1.234 | 1.234 | ratio | incidence rate ratio | 0.573 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_sci_full_ban_1 is the main estimate:* Appendix table

### est_lang_sci_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Scientific Computing, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_sci_full_lift_1 | main | Table A5, col (4) Scientific Computing, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 2815 | 0.709 | 0.709 | ratio | incidence rate ratio | 0.316 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_sci_full_lift_1 is the main estimate:* Appendix table

### est_lang_dev_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dev_full_ban_1 | main | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 22933 | 0.908 | 0.908 | ratio | incidence rate ratio | 0.116 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_dev_full_ban_1 is the main estimate:* Appendix table

### est_lang_dev_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - DevOps and Configuration, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dev_full_lift_1 | main | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 22933 | 0.889 | 0.889 | ratio | incidence rate ratio | 0.121 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_dev_full_lift_1 is the main estimate:* Appendix table

### est_lang_tem_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_tem_full_ban_1 | main | Table A5, col (6) Templating and Markup, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 7298 | 1.026 | 1.026 | ratio | incidence rate ratio | 0.281 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” |  |

*Why est_lang_tem_full_ban_1 is the main estimate:* Appendix table

### est_lang_tem_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Templating and Markup, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_tem_full_lift_1 | main | Table A5, col (6) Templating and Markup, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 7298 | 1.013 | 1.013 | ratio | incidence rate ratio | 0.298 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_tem_full_lift_1 is the main estimate:* Appendix table

### est_lang_dom_full_ban — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, at AfterBan

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dom_full_ban_1 | main | Table A5, col (7) Domain-Specific, row Treatment × AfterBan | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 15014 | 0.702* | 0.702 | ratio | incidence rate ratio | 0.15 |  |  | * |  | User ID | p. 66 ✓ “Treatment × AfterBan \| 1.187 \| 0.879 \| 0.882 \| 1.234 \| 0.908 \| 1.026 \| 0.702*” | p. 41 ✓ “We find no significant effect of the ban or its lift on learning any language cluster, except for a 29.8% decrease in domain-specific language learning.” |

*Why est_lang_dom_full_ban_1 is the main estimate:* Appendix table

### est_lang_dom_full_lift — In OSS development on GitHub, Italy versus France and Portugal on New Programming Language Acquisition - Domain-Specific, at AfterLift

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_lang_dom_full_lift_1 | main | Table A5, col (7) Domain-Specific, row Treatment × AfterLift | Poisson DiD regression with two-way fixed effects |  |  |  |  |  |  | 15014 | 1.044 | 1.044 | ratio | incidence rate ratio | 0.203 |  |  |  |  | User ID | p. 66 ✓ “Treatment × AfterLift \| 0.906 \| 1.041 \| 0.794 \| 0.709 \| 0.889 \| 1.013 \| 1.044” |  |

*Why est_lang_dom_full_lift_1 is the main estimate:* Appendix table

### est_prod_rm8 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm8_1 | main | Table 5, col (1) Productivity, row Relative Week (-8) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 1.060 | 1.06 | ratio | incidence rate ratio | 0.047 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8) 1.060 (0.047) 1.100 (0” |  |

*Why est_prod_rm8_1 is the main estimate:* Main text table

### est_prod_rm7 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm7_1 | main | Table 5, col (1) Productivity, row Relative Week (-7) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 1.066 | 1.066 | ratio | incidence rate ratio | 0.046 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7) 1.066 (0.046) 0.998 (0.070” |  |

*Why est_prod_rm7_1 is the main estimate:* Main text table

### est_prod_rm6 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm6_1 | main | Table 5, col (1) Productivity, row Relative Week (-6) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 1.013 | 1.013 | ratio | incidence rate ratio | 0.043 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6) 1.013 (0.043) 1.025 (0.068) 1” |  |

*Why est_prod_rm6_1 is the main estimate:* Main text table

### est_prod_rm5 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm5_1 | main | Table 5, col (1) Productivity, row Relative Week (-5) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 1.030 | 1.03 | ratio | incidence rate ratio | 0.041 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5) 1.030 (0.041) 0.916 (0.065” |  |

*Why est_prod_rm5_1 is the main estimate:* Main text table

### est_prod_rm4 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm4_1 | main | Table 5, col (1) Productivity, row Relative Week (-4) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.994 | 0.994 | ratio | incidence rate ratio | 0.038 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4) 0.994 (0.038) 0.991 (0.067) 1” |  |

*Why est_prod_rm4_1 is the main estimate:* Main text table

### est_prod_rm3 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm3_1 | main | Table 5, col (1) Productivity, row Relative Week (-3) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.986 | 0.986 | ratio | incidence rate ratio | 0.037 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3) 0.986 (0.037) 1.046 (0.065” |  |

*Why est_prod_rm3_1 is the main estimate:* Main text table

### est_prod_rm2 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_rm2_1 | main | Table 5, col (1) Productivity, row Relative Week (-2) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.992 | 0.992 | ratio | incidence rate ratio | 0.036 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2) 0.992 (0.036) 0.946 (0.053) 1” |  |

*Why est_prod_rm2_1 is the main estimate:* Main text table

### est_prod_p1 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p1_1 | main | Table 5, col (1) Productivity, row Relative Week (+1) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.921** | 0.921 | ratio | incidence rate ratio | 0.032 |  |  | ** |  | User ID | p. 29 ✓ “Relative Week (+1) 0.921** (0.032) 0.898 (0” |  |

*Why est_prod_p1_1 is the main estimate:* Main text table

### est_prod_p2 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p2_1 | main | Table 5, col (1) Productivity, row Relative Week (+2) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.971 | 0.971 | ratio | incidence rate ratio | 0.038 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2) 0.971 (0.038) 1.036 (0.065” |  |

*Why est_prod_p2_1 is the main estimate:* Main text table

### est_prod_p3 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p3_1 | main | Table 5, col (1) Productivity, row Relative Week (+3) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.993 | 0.993 | ratio | incidence rate ratio | 0.039 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3) 0.993 (0.039) 0.982 (0.057” |  |

*Why est_prod_p3_1 is the main estimate:* Main text table

### est_prod_p4 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p4_1 | main | Table 5, col (1) Productivity, row Relative Week (+4) | Poisson lead-lag event study regression with two-way fixed effects |  | 5.38 |  |  |  |  | 298632 | 0.926* | 0.926 | ratio | incidence rate ratio | 0.041 |  |  | * |  | User ID | p. 29 ✓ “Relative Week (+4) 0.926* (0.041) 0.990 (0.071” |  |

*Why est_prod_p4_1 is the main estimate:* Main text table

### est_prod_p5 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p5_tbl5 | main | Table 5, col (1) Productivity, row Relative Week (+5) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 298632 | 0.987 | 0.987 | ratio | ratio | 0.039 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5)” |  |

*Why est_prod_p5_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_prod_p6 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p6_tbl5 | main | Table 5, col (1) Productivity, row Relative Week (+6) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 298632 | 0.980 | 0.98 | ratio | ratio | 0.041 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6)” |  |

*Why est_prod_p6_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_prod_p7 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p7_tbl5 | main | Table 5, col (1) Productivity, row Relative Week (+7) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 298632 | 1.006 | 1.006 | ratio | ratio | 0.045 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+7)” |  |

*Why est_prod_p7_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_prod_p8 — In OSS development on GitHub, Italy versus France and Portugal on Productivity, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_prod_p8_tbl5 | main | Table 5, col (1) Productivity, row Relative Week (+8) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 298632 | 1.058 | 1.058 | ratio | ratio | 0.049 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8)” |  |

*Why est_prod_p8_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm8 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm8_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.100 | 1.1 | ratio | ratio | 0.077 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8)” |  |

*Why est_know_rm8_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm7 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm7_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.998 | 0.998 | ratio | ratio | 0.07 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7)” |  |

*Why est_know_rm7_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm6 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm6_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.025 | 1.025 | ratio | ratio | 0.068 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6)” |  |

*Why est_know_rm6_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm5 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm5_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.916 | 0.916 | ratio | ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5)” |  |

*Why est_know_rm5_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm4 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm4_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.991 | 0.991 | ratio | ratio | 0.067 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4)” |  |

*Why est_know_rm4_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm3 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm3_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.046 | 1.046 | ratio | ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3)” |  |

*Why est_know_rm3_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_rm2 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_rm2_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.946 | 0.946 | ratio | ratio | 0.053 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2)” |  |

*Why est_know_rm2_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p1 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p1_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.898 | 0.898 | ratio | ratio | 0.062 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+1)” |  |

*Why est_know_p1_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p2 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p2_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.036 | 1.036 | ratio | ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2)” |  |

*Why est_know_p2_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p3 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p3_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.982 | 0.982 | ratio | ratio | 0.057 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3)” |  |

*Why est_know_p3_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p4 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p4_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 0.990 | 0.99 | ratio | ratio | 0.071 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+4)” |  |

*Why est_know_p4_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p5 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p5_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.033 | 1.033 | ratio | ratio | 0.065 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5)” |  |

*Why est_know_p5_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p6 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p6_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.058 | 1.058 | ratio | ratio | 0.067 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6)” |  |

*Why est_know_p6_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p7 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p7_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.209*** | 1.209 | ratio | ratio | 0.081 |  |  | *** |  | User ID | p. 29 ✓ “Relative Week (+7)” |  |

*Why est_know_p7_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_know_p8 — In OSS development on GitHub, Italy versus France and Portugal on Knowledge Sharing, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_know_p8_tbl5 | main | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 132598 | 1.106 | 1.106 | ratio | ratio | 0.07 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8)” |  |

*Why est_know_p8_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm8 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm8_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-8) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.961 | 0.961 | ratio | ratio | 0.096 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-8)” |  |

*Why est_skill_rm8_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm7 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm7_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-7) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.877 | 0.877 | ratio | ratio | 0.088 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-7)” |  |

*Why est_skill_rm7_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm6 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm6_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-6) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.115 | 1.115 | ratio | ratio | 0.107 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-6)” |  |

*Why est_skill_rm6_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm5 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm5_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-5) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.000 | 1 | ratio | ratio | 0.106 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-5)” |  |

*Why est_skill_rm5_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm4 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm4_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-4) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.051 | 1.051 | ratio | ratio | 0.099 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-4)” |  |

*Why est_skill_rm4_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm3 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm3_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-3) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.908 | 0.908 | ratio | ratio | 0.085 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-3)” |  |

*Why est_skill_rm3_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_rm2 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (-2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_rm2_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (-2) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.164 | 1.164 | ratio | ratio | 0.116 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (-2)” |  |

*Why est_skill_rm2_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p1 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+1)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p1_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+1) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.938 | 0.938 | ratio | ratio | 0.093 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+1)” |  |

*Why est_skill_p1_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p2 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+2)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p2_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+2) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.901 | 0.901 | ratio | ratio | 0.096 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+2)” |  |

*Why est_skill_p2_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p3 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+3)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p3_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+3) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.965 | 0.965 | ratio | ratio | 0.109 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+3)” |  |

*Why est_skill_p3_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p4 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+4)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p4_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+4) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.876 | 0.876 | ratio | ratio | 0.103 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+4)” |  |

*Why est_skill_p4_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p5 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+5)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p5_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+5) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.998 | 0.998 | ratio | ratio | 0.104 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+5)” |  |

*Why est_skill_p5_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p6 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+6)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p6_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+6) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 0.946 | 0.946 | ratio | ratio | 0.109 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+6)” |  |

*Why est_skill_p6_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p7 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+7)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p7_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+7) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.098 | 1.098 | ratio | ratio | 0.13 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+7)” |  |

*Why est_skill_p7_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

### est_skill_p8 — In OSS development on GitHub, Italy versus France and Portugal on Skill Acquisition, at Relative Week (+8)

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_skill_p8_tbl5 | main | Table 5, col (3) Skill Acquisition, row Relative Week (+8) | Poisson DiD with User and Week FE |  |  |  |  |  |  | 70766 | 1.077 | 1.077 | ratio | ratio | 0.111 |  |  |  |  | User ID | p. 29 ✓ “Relative Week (+8)” |  |

*Why est_skill_p8_tbl5 is the main estimate:* Main event study presented in the text to verify dynamic effects.

*Pass c was asked in 3 request(s) of 40, 40, 34 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 2 ✓) |
| research_design | "natural_experiment" (p. 3 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "across_person" (p. 3 ✓) |
| unit_of_analysis | "individual" (p. 23 ✓) |
| data_source | ["online_platform_data"] (p. 18 ✓) |
| period_start_year | 2023 (p. 18 ✓) |
| period_start_month | 2 |
| period_end_year | 2023 (p. 18 ✓) |
| period_end_month | 5 |
| sample_size | 88022 (p. 3 ✓) |
| preregistered | "not_stated" |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" |
| focus_topic | "productivity" (p. 13 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study exploits the temporary ban of ChatGPT in Italy as a natural experiment to study its effects on developer productivity, knowledge sharing, and skill acquisition on GitHub." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "OSS development on GitHub" |
| task_label | "programming" (p. 11 ✓) |
| soc_major_group | "15" (p. 18 ✓) |
| task_structure | "open_ended" (p. 8 ✓) |
| task_embodiment | "remote" (p. 2 ✓) |
| task_notes | "Participants engaged in natural open-source software development activities on GitHub over a 16-week period." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "France and Portugal" |
| is_baseline | true |
| control_type | "other" (p. 3 ✓) |
| sample_population | "developers in two similar countries, France and Portugal" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 34 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["France", "Portugal"] (p. 18 ✓) |
| n_arm | 66871 (p. 56 ✗) |
| arm_description | "continuous access to ChatGPT without any ban" (p. 3 ✓) |
| arm_notes | "Developers in France and Portugal who had uninterrupted access to ChatGPT." |
| ai_model | "ChatGPT" (p. 2 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 30 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Italy" |
| is_baseline | false |
| control_type | null (p. 3 ✓) |
| sample_population | "all OSS developers in Italy" (p. 3 ✓) |
| sample_population_type | "professionals_in_domain" (p. 3 ✓) |
| sample_expertise | "mixed" (p. 34 ✓) |
| sample_representativeness | "non_representative_sample" (p. 18 ✓) |
| countries | ["Italy"] (p. 23 ✓) |
| n_arm | 21151 (p. 56 ✗) |
| arm_description | "abrupt, four-week ban on ChatGPT" (p. 3 ✓) |
| arm_notes | "Developers in Italy who lost access to ChatGPT during the four-week ban." |
| ai_model | "ChatGPT" (p. 3 ✓) |
| ai_role | "open_ended_assistance" (p. 7 ✓) |
| ai_use_required | "optional" (p. 30 ✓) |
| is_agentic | false (p. 7 ✓) |
| ai_measure | "adoption" (p. 3 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 240 result row(s) (114 reference-arm rows, 228 marked main). Quotes found: 409/411.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Productivity | full sample | AfterBan | reference | ✓ |  | 5.38 |  |  |  |  | Table 4, col (1) Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | full sample | AfterBan | main | ✓ |  |  |  | 0.936*** | 0.021 | <0.01 | Table 4, col (1) Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | full sample | AfterBan | robustness |  |  |  |  | 0.936*** | 0.021 | <0.01 | Table 6, col (3) Main Results Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | full sample | AfterBan | robustness |  |  |  |  | 0.936*** | 0.021 | <0.01 | Table A4, col (2) Overall Effect Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | full sample | AfterLift | reference | ✓ |  | 5.38 |  |  |  |  | Table 4, col (1) Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | full sample | AfterLift | main | ✓ |  |  |  | 0.993 | 0.026 |  | Table 4, col (1) Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | full sample | AfterLift | robustness |  |  |  |  | 0.993 | 0.026 |  | Table 6, col (3) Main Results Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | full sample | AfterLift | robustness |  |  |  |  | 0.993 | 0.026 |  | Table A4, col (2) Overall Effect Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | full sample | AfterBan | reference | ✓ |  | 0.52 |  |  |  |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterBan | main | ✓ |  |  |  | 0.972 | 0.035 |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterBan | robustness |  |  |  |  | 0.972 | 0.035 |  | Table 6, col (6) Main Results Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterBan | robustness |  |  |  |  | 0.972 | 0.035 |  | Table A4, col (4) Overall Effect Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | full sample | AfterLift | reference | ✓ |  | 0.52 |  |  |  |  | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterLift | main | ✓ |  |  |  | 1.096** | 0.05 | <0.05 | Table 4, col (2) Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterLift | robustness |  |  |  |  | 1.096** | 0.05 | <0.05 | Table 6, col (6) Main Results Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | full sample | AfterLift | robustness |  |  |  |  | 1.096** | 0.05 | <0.05 | Table A4, col (4) Overall Effect Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | full sample | AfterBan | reference | ✓ |  | 0.64 |  |  |  |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | full sample | AfterBan | main | ✓ |  |  |  | 0.916* | 0.047 | <0.1 | Table 4, col (3) Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | full sample | AfterBan | robustness |  |  |  |  | 0.916* | 0.047 | <0.1 | Table 6, col (9) Main Results Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | full sample | AfterBan | robustness |  |  |  |  | 0.916* | 0.047 | <0.1 | Table A4, col (6) Overall Effect Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | full sample | AfterLift | reference | ✓ |  | 0.64 |  |  |  |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | full sample | AfterLift | main | ✓ |  |  |  | 1.013 | 0.054 |  | Table 4, col (3) Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | full sample | AfterLift | robustness |  |  |  |  | 1.013 | 0.054 |  | Table 6, col (9) Main Results Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | full sample | AfterLift | robustness |  |  |  |  | 1.013 | 0.054 |  | Table A4, col (6) Overall Effect Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity | full sample | Immediate Effect | reference | ✓ |  |  |  |  |  |  | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | full sample | Immediate Effect | main | ✓ |  |  |  | 0.913*** | 0.027 | <0.01 | Table A4, col (1) Immediate Effect Productivity, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | full sample | Immediate Effect | reference | ✓ |  |  |  |  |  |  | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | full sample | Immediate Effect | main | ✓ |  |  |  | 0.880* | 0.059 | <0.1 | Table A4, col (3) Immediate Effect Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | full sample | Immediate Effect | reference | ✓ |  |  |  |  |  |  | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | full sample | Immediate Effect | main | ✓ |  |  |  | 0.937 | 0.088 |  | Table A4, col (5) Immediate Effect Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Productivity | GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | GHC Repos | AfterBan | main | ✓ |  |  |  | 0.948** | 0.024 | <0.05 | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | GHC Repos | AfterLift | main | ✓ |  |  |  | 0.999 | 0.031 |  | Table 6, col (1) GHC Repos Productivity, row Treatment × AfterLift |
| T1 | C |  | Productivity | Non-GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | Non-GHC Repos | AfterBan | main | ✓ |  |  |  | 0.915** | 0.041 | <0.05 | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | Non-GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | Non-GHC Repos | AfterLift | main | ✓ |  |  |  | 0.988 | 0.05 |  | Table 6, col (2) Non-GHC Repos Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | GHC Repos | AfterBan | main | ✓ |  |  |  | 0.972 | 0.035 |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | GHC Repos | AfterLift | main | ✓ |  |  |  | 1.058 | 0.046 |  | Table 6, col (4) GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | Non-GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | Non-GHC Repos | AfterBan | main | ✓ |  |  |  | 0.982 | 0.153 |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | Non-GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | Non-GHC Repos | AfterLift | main | ✓ |  |  |  | 1.235 | 0.251 |  | Table 6, col (5) Non-GHC Repos Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | GHC Repos | AfterBan | main | ✓ |  |  |  | 0.838** | 0.062 | <0.05 | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | GHC Repos | AfterLift | main | ✓ |  |  |  | 0.942 | 0.079 |  | Table 6, col (7) GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | Non-GHC Repos | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | Non-GHC Repos | AfterBan | main | ✓ |  |  |  | 0.913 | 0.091 |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | Non-GHC Repos | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | Non-GHC Repos | AfterLift | main | ✓ |  |  |  | 1.069 | 0.109 |  | Table 6, col (8) Non-GHC Repos Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Productivity | Novice | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Novice Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | Novice | AfterBan | main | ✓ |  |  |  | 0.848*** | 0.036 | <0.01 | Table 7, col (1) Novice Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | Novice | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (1) Novice Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | Novice | AfterLift | main | ✓ |  |  |  | 0.915* | 0.045 | <0.1 | Table 7, col (1) Novice Productivity, row Treatment × AfterLift |
| T1 | C |  | Productivity | Intermediate | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | Intermediate | AfterBan | main | ✓ |  |  |  | 0.950 | 0.03 |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | Intermediate | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | Intermediate | AfterLift | main | ✓ |  |  |  | 0.991 | 0.038 |  | Table 7, col (2) Intermediate Productivity, row Treatment × AfterLift |
| T1 | C |  | Productivity | Advanced | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan |
| T1 | T1 | C | Productivity | Advanced | AfterBan | main | ✓ |  |  |  | 1.004 | 0.043 |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterBan |
| T1 | C |  | Productivity | Advanced | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift |
| T1 | T1 | C | Productivity | Advanced | AfterLift | main | ✓ |  |  |  | 1.071 | 0.057 |  | Table 7, col (3) Advanced Productivity, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | Novice | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | Novice | AfterBan | main | ✓ |  |  |  | 0.852 | 0.12 |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | Novice | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | Novice | AfterLift | main | ✓ |  |  |  | 0.950 | 0.145 |  | Table 7, col (4) Novice Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | Intermediate | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | Intermediate | AfterBan | main | ✓ |  |  |  | 1.033 | 0.064 |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | Intermediate | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | Intermediate | AfterLift | main | ✓ |  |  |  | 1.223** | 0.099 | <0.05 | Table 7, col (5) Intermediate Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Knowledge Sharing | Advanced | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan |
| T1 | T1 | C | Knowledge Sharing | Advanced | AfterBan | main | ✓ |  |  |  | 0.954 | 0.043 |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterBan |
| T1 | C |  | Knowledge Sharing | Advanced | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift |
| T1 | T1 | C | Knowledge Sharing | Advanced | AfterLift | main | ✓ |  |  |  | 1.030 | 0.058 |  | Table 7, col (6) Advanced Knowledge Sharing, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | Novice | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | Novice | AfterBan | main | ✓ |  |  |  | 1.048 | 0.082 |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | Novice | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | Novice | AfterLift | main | ✓ |  |  |  | 1.138 | 0.1 |  | Table 7, col (7) Novice Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | Intermediate | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | Intermediate | AfterBan | main | ✓ |  |  |  | 0.848** | 0.063 | <0.05 | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | Intermediate | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | Intermediate | AfterLift | main | ✓ |  |  |  | 0.945 | 0.075 |  | Table 7, col (8) Intermediate Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Skill Acquisition | Advanced | AfterBan | reference | ✓ |  |  |  |  |  |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan |
| T1 | T1 | C | Skill Acquisition | Advanced | AfterBan | main | ✓ |  |  |  | 0.891 | 0.115 |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterBan |
| T1 | C |  | Skill Acquisition | Advanced | AfterLift | reference | ✓ |  |  |  |  |  |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift |
| T1 | T1 | C | Skill Acquisition | Advanced | AfterLift | main | ✓ |  |  |  | 0.816 | 0.117 |  | Table 7, col (9) Advanced Skill Acquisition, row Treatment × AfterLift |
| T1 | C |  | Project Initiation | full sample | AfterLift | reference | ✓ |  | 0.22 |  |  |  |  | Table A1, col Project Initiation, row Treatment × AfterLift |
| T1 | T1 | C | Project Initiation | full sample | AfterLift | main | ✓ |  |  |  | 1.099*** | 0.032 | <0.01 | Table A1, col Project Initiation, row Treatment × AfterLift |
| T1 | C |  | Project Initiation | full sample | AfterBan | reference | ✓ |  | 0.22 |  |  |  |  | Table A1, col Project Initiation, row Treatment × AfterBan |
| T1 | T1 | C | Project Initiation | full sample | AfterBan | main | ✓ |  |  |  | 1.021 | 0.029 |  | Table A1, col Project Initiation, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - General Purpose | Intermediate | AfterBan | reference | ✓ |  | 0.262 |  |  |  |  | Table 9, col (1) General Purpose, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - General Purpose | Intermediate | AfterBan | main | ✓ |  |  |  | 1.202 | 0.219 |  | Table 9, col (1) General Purpose, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - General Purpose | Intermediate | AfterLift | reference | ✓ |  | 0.262 |  |  |  |  | Table 9, col (1) General Purpose, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - General Purpose | Intermediate | AfterLift | main | ✓ |  |  |  | 1.193 | 0.232 |  | Table 9, col (1) General Purpose, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Web Development | Intermediate | AfterBan | reference | ✓ |  | 0.419 |  |  |  |  | Table 9, col (2) Web Development, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Web Development | Intermediate | AfterBan | main | ✓ |  |  |  | 0.692* | 0.103 | * | Table 9, col (2) Web Development, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Web Development | Intermediate | AfterLift | reference | ✓ |  | 0.419 |  |  |  |  | Table 9, col (2) Web Development, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Web Development | Intermediate | AfterLift | main | ✓ |  |  |  | 0.743 | 0.131 |  | Table 9, col (2) Web Development, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - System Programming | Intermediate | AfterBan | reference | ✓ |  | 0.285 |  |  |  |  | Table 9, col (3) System Programming, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - System Programming | Intermediate | AfterBan | main | ✓ |  |  |  | 0.499** | 0.121 | ** | Table 9, col (3) System Programming, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - System Programming | Intermediate | AfterLift | reference | ✓ |  | 0.285 |  |  |  |  | Table 9, col (3) System Programming, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - System Programming | Intermediate | AfterLift | main | ✓ |  |  |  | 0.593 | 0.172 |  | Table 9, col (3) System Programming, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Scientific Computing | Intermediate | AfterBan | reference | ✓ |  | 0.133 |  |  |  |  | Table 9, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Scientific Computing | Intermediate | AfterBan | main | ✓ |  |  |  | 2.215 | 1.545 |  | Table 9, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Scientific Computing | Intermediate | AfterLift | reference | ✓ |  | 0.133 |  |  |  |  | Table 9, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Scientific Computing | Intermediate | AfterLift | main | ✓ |  |  |  | 1.229 | 0.936 |  | Table 9, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - DevOps and Configuration | Intermediate | AfterBan | reference | ✓ |  | 0.291 |  |  |  |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - DevOps and Configuration | Intermediate | AfterBan | main | ✓ |  |  |  | 0.867 | 0.141 |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - DevOps and Configuration | Intermediate | AfterLift | reference | ✓ |  | 0.291 |  |  |  |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - DevOps and Configuration | Intermediate | AfterLift | main | ✓ |  |  |  | 0.949 | 0.185 |  | Table 9, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Templating and Markup | Intermediate | AfterBan | reference | ✓ |  | 0.183 |  |  |  |  | Table 9, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Templating and Markup | Intermediate | AfterBan | main | ✓ |  |  |  | 1.664 | 0.65 |  | Table 9, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Templating and Markup | Intermediate | AfterLift | reference | ✓ |  | 0.183 |  |  |  |  | Table 9, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Templating and Markup | Intermediate | AfterLift | main | ✓ |  |  |  | 1.763 | 0.723 |  | Table 9, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Domain-Specific | Intermediate | AfterBan | reference | ✓ |  | 0.224 |  |  |  |  | Table 9, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Domain-Specific | Intermediate | AfterBan | main | ✓ |  |  |  | 0.355** | 0.113 | ** | Table 9, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Domain-Specific | Intermediate | AfterLift | reference | ✓ |  | 0.224 |  |  |  |  | Table 9, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Domain-Specific | Intermediate | AfterLift | main | ✓ |  |  |  | 0.794 | 0.226 |  | Table 9, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - General Purpose | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (1) General Purpose, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - General Purpose | full sample | AfterBan | main | ✓ |  |  |  | 1.187 | 0.144 |  | Table A5, col (1) General Purpose, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - General Purpose | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (1) General Purpose, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - General Purpose | full sample | AfterLift | main | ✓ |  |  |  | 0.906 | 0.121 |  | Table A5, col (1) General Purpose, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Web Development | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (2) Web Development, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Web Development | full sample | AfterBan | main | ✓ |  |  |  | 0.879 | 0.081 |  | Table A5, col (2) Web Development, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Web Development | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (2) Web Development, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Web Development | full sample | AfterLift | main | ✓ |  |  |  | 1.041 | 0.107 |  | Table A5, col (2) Web Development, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - System Programming | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (3) System Programming, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - System Programming | full sample | AfterBan | main | ✓ |  |  |  | 0.882 | 0.154 |  | Table A5, col (3) System Programming, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - System Programming | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (3) System Programming, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - System Programming | full sample | AfterLift | main | ✓ |  |  |  | 0.794 | 0.149 |  | Table A5, col (3) System Programming, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Scientific Computing | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Scientific Computing | full sample | AfterBan | main | ✓ |  |  |  | 1.234 | 0.573 |  | Table A5, col (4) Scientific Computing, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Scientific Computing | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Scientific Computing | full sample | AfterLift | main | ✓ |  |  |  | 0.709 | 0.316 |  | Table A5, col (4) Scientific Computing, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - DevOps and Configuration | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - DevOps and Configuration | full sample | AfterBan | main | ✓ |  |  |  | 0.908 | 0.116 |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - DevOps and Configuration | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - DevOps and Configuration | full sample | AfterLift | main | ✓ |  |  |  | 0.889 | 0.121 |  | Table A5, col (5) DevOps and Configuration, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Templating and Markup | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Templating and Markup | full sample | AfterBan | main | ✓ |  |  |  | 1.026 | 0.281 |  | Table A5, col (6) Templating and Markup, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Templating and Markup | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Templating and Markup | full sample | AfterLift | main | ✓ |  |  |  | 1.013 | 0.298 |  | Table A5, col (6) Templating and Markup, row Treatment × AfterLift |
| T1 | C |  | New Programming Language Acquisition - Domain-Specific | full sample | AfterBan | reference | ✓ |  |  |  |  |  |  | Table A5, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | T1 | C | New Programming Language Acquisition - Domain-Specific | full sample | AfterBan | main | ✓ |  |  |  | 0.702* | 0.15 | * | Table A5, col (7) Domain-Specific, row Treatment × AfterBan |
| T1 | C |  | New Programming Language Acquisition - Domain-Specific | full sample | AfterLift | reference | ✓ |  |  |  |  |  |  | Table A5, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | T1 | C | New Programming Language Acquisition - Domain-Specific | full sample | AfterLift | main | ✓ |  |  |  | 1.044 | 0.203 |  | Table A5, col (7) Domain-Specific, row Treatment × AfterLift |
| T1 | C |  | Productivity | full sample | Relative Week (-8) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-8) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-8) | main | ✓ |  |  |  | 1.060 | 0.047 |  | Table 5, col (1) Productivity, row Relative Week (-8) |
| T1 | C |  | Productivity | full sample | Relative Week (-7) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-7) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-7) | main | ✓ |  |  |  | 1.066 | 0.046 |  | Table 5, col (1) Productivity, row Relative Week (-7) |
| T1 | C |  | Productivity | full sample | Relative Week (-6) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-6) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.013 | 0.043 |  | Table 5, col (1) Productivity, row Relative Week (-6) |
| T1 | C |  | Productivity | full sample | Relative Week (-5) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-5) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-5) | main | ✓ |  |  |  | 1.030 | 0.041 |  | Table 5, col (1) Productivity, row Relative Week (-5) |
| T1 | C |  | Productivity | full sample | Relative Week (-4) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-4) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-4) | main | ✓ |  |  |  | 0.994 | 0.038 |  | Table 5, col (1) Productivity, row Relative Week (-4) |
| T1 | C |  | Productivity | full sample | Relative Week (-3) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-3) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-3) | main | ✓ |  |  |  | 0.986 | 0.037 |  | Table 5, col (1) Productivity, row Relative Week (-3) |
| T1 | C |  | Productivity | full sample | Relative Week (-2) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (-2) |
| T1 | T1 | C | Productivity | full sample | Relative Week (-2) | main | ✓ |  |  |  | 0.992 | 0.036 |  | Table 5, col (1) Productivity, row Relative Week (-2) |
| T1 | C |  | Productivity | full sample | Relative Week (+1) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+1) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.921** | 0.032 | ** | Table 5, col (1) Productivity, row Relative Week (+1) |
| T1 | C |  | Productivity | full sample | Relative Week (+2) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+2) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+2) | main | ✓ |  |  |  | 0.971 | 0.038 |  | Table 5, col (1) Productivity, row Relative Week (+2) |
| T1 | C |  | Productivity | full sample | Relative Week (+3) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+3) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.993 | 0.039 |  | Table 5, col (1) Productivity, row Relative Week (+3) |
| T1 | C |  | Productivity | full sample | Relative Week (+4) | reference | ✓ |  | 5.38 |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+4) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.926* | 0.041 | * | Table 5, col (1) Productivity, row Relative Week (+4) |
| T1 | C |  | Productivity | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+5) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+5) | main | ✓ |  |  |  | 0.987 | 0.039 |  | Table 5, col (1) Productivity, row Relative Week (+5) |
| T1 | C |  | Productivity | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+6) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+6) | main | ✓ |  |  |  | 0.980 | 0.041 |  | Table 5, col (1) Productivity, row Relative Week (+6) |
| T1 | C |  | Productivity | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+7) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.006 | 0.045 |  | Table 5, col (1) Productivity, row Relative Week (+7) |
| T1 | C |  | Productivity | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (1) Productivity, row Relative Week (+8) |
| T1 | T1 | C | Productivity | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.058 | 0.049 |  | Table 5, col (1) Productivity, row Relative Week (+8) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-8) | main | ✓ |  |  |  | 1.100 | 0.077 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-8) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-7) | main | ✓ |  |  |  | 0.998 | 0.07 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-7) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.025 | 0.068 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-6) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-5) | main | ✓ |  |  |  | 0.916 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-5) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-4) | main | ✓ |  |  |  | 0.991 | 0.067 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-4) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-3) | main | ✓ |  |  |  | 1.046 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-3) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (-2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (-2) | main | ✓ |  |  |  | 0.946 | 0.053 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (-2) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+1) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.898 | 0.062 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+1) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+2) | main | ✓ |  |  |  | 1.036 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+2) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.982 | 0.057 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+3) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.990 | 0.071 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+4) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+5) | main | ✓ |  |  |  | 1.033 | 0.065 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+5) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+6) | main | ✓ |  |  |  | 1.058 | 0.067 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+6) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.209*** | 0.081 | *** | Table 5, col (2) Knowledge Sharing, row Relative Week (+7) |
| T1 | C |  | Knowledge Sharing | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) |
| T1 | T1 | C | Knowledge Sharing | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.106 | 0.07 |  | Table 5, col (2) Knowledge Sharing, row Relative Week (+8) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-8) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-8) | main | ✓ |  |  |  | 0.961 | 0.096 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-8) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-7) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-7) | main | ✓ |  |  |  | 0.877 | 0.088 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-7) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-6) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-6) | main | ✓ |  |  |  | 1.115 | 0.107 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-6) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-5) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-5) | main | ✓ |  |  |  | 1.000 | 0.106 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-5) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-4) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-4) | main | ✓ |  |  |  | 1.051 | 0.099 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-4) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-3) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-3) | main | ✓ |  |  |  | 0.908 | 0.085 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-3) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (-2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (-2) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (-2) | main | ✓ |  |  |  | 1.164 | 0.116 |  | Table 5, col (3) Skill Acquisition, row Relative Week (-2) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+1) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+1) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+1) | main | ✓ |  |  |  | 0.938 | 0.093 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+1) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+2) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+2) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+2) | main | ✓ |  |  |  | 0.901 | 0.096 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+2) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+3) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+3) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+3) | main | ✓ |  |  |  | 0.965 | 0.109 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+3) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+4) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+4) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+4) | main | ✓ |  |  |  | 0.876 | 0.103 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+4) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+5) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+5) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+5) | main | ✓ |  |  |  | 0.998 | 0.104 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+5) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+6) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+6) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+6) | main | ✓ |  |  |  | 0.946 | 0.109 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+6) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+7) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+7) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+7) | main | ✓ |  |  |  | 1.098 | 0.13 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+7) |
| T1 | C |  | Skill Acquisition | full sample | Relative Week (+8) | reference | ✓ |  |  |  |  |  |  | Table 5, col (3) Skill Acquisition, row Relative Week (+8) |
| T1 | T1 | C | Skill Acquisition | full sample | Relative Week (+8) | main | ✓ |  |  |  | 1.077 | 0.111 |  | Table 5, col (3) Skill Acquisition, row Relative Week (+8) |

### Checks: 60 failing, 382 warnings

- **fail** `tasks[0].arms[0].n_arm` quote_not_found: quote not found in the PDF text (p. 56): "Count France | Count Portugal"
- **fail** `tasks[0].arms[1].n_arm` quote_not_found: quote not found in the PDF text (p. 56): "Count Italy"
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 66871 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 21151 does not appear in its quote
- **fail** `tasks[0].results[17].effect:effect_value` number_not_in_quote: effect_value = 0.916 does not appear in its quote
- **fail** `tasks[0].results[17].effect:se` number_not_in_quote: se = 0.047 does not appear in its quote
- **fail** `tasks[0].results[21].effect:effect_value` number_not_in_quote: effect_value = 1.013 does not appear in its quote
- **fail** `tasks[0].results[23].effect:effect_value` number_not_in_quote: effect_value = 1.013 does not appear in its quote
- **fail** `tasks[0].results[27].effect:effect_value` number_not_in_quote: effect_value = 0.88 does not appear in its quote
- **fail** `tasks[0].results[27].effect:se` number_not_in_quote: se = 0.059 does not appear in its quote
- **fail** `tasks[0].results[29].effect:effect_value` number_not_in_quote: effect_value = 0.937 does not appear in its quote
- **fail** `tasks[0].results[55].effect:se` number_not_in_quote: se = 0.036 does not appear in its quote
- **fail** `tasks[0].results[94].stats:mean` number_not_in_quote: mean = 0.262 does not appear in its quote
- **fail** `tasks[0].results[96].stats:mean` number_not_in_quote: mean = 0.262 does not appear in its quote
- **fail** `tasks[0].results[98].stats:mean` number_not_in_quote: mean = 0.419 does not appear in its quote
- **fail** `tasks[0].results[100].stats:mean` number_not_in_quote: mean = 0.419 does not appear in its quote
- **fail** `tasks[0].results[102].stats:mean` number_not_in_quote: mean = 0.285 does not appear in its quote
- **fail** `tasks[0].results[104].stats:mean` number_not_in_quote: mean = 0.285 does not appear in its quote
- **fail** `tasks[0].results[106].stats:mean` number_not_in_quote: mean = 0.133 does not appear in its quote
- **fail** `tasks[0].results[108].stats:mean` number_not_in_quote: mean = 0.133 does not appear in its quote
- **fail** `tasks[0].results[110].stats:mean` number_not_in_quote: mean = 0.291 does not appear in its quote
- **fail** `tasks[0].results[112].stats:mean` number_not_in_quote: mean = 0.291 does not appear in its quote
- **fail** `tasks[0].results[114].stats:mean` number_not_in_quote: mean = 0.183 does not appear in its quote
- **fail** `tasks[0].results[116].stats:mean` number_not_in_quote: mean = 0.183 does not appear in its quote
- **fail** `tasks[0].results[118].stats:mean` number_not_in_quote: mean = 0.224 does not appear in its quote
- **fail** `tasks[0].results[120].stats:mean` number_not_in_quote: mean = 0.224 does not appear in its quote
- **fail** `tasks[0].results[173].effect:effect_value` number_not_in_quote: effect_value = 0.987 does not appear in its quote
- **fail** `tasks[0].results[175].effect:effect_value` number_not_in_quote: effect_value = 0.98 does not appear in its quote
- **fail** `tasks[0].results[177].effect:effect_value` number_not_in_quote: effect_value = 1.006 does not appear in its quote
- **fail** `tasks[0].results[179].effect:effect_value` number_not_in_quote: effect_value = 1.058 does not appear in its quote
- **fail** `tasks[0].results[181].effect:effect_value` number_not_in_quote: effect_value = 1.1 does not appear in its quote
- **fail** `tasks[0].results[183].effect:effect_value` number_not_in_quote: effect_value = 0.998 does not appear in its quote
- **fail** `tasks[0].results[185].effect:effect_value` number_not_in_quote: effect_value = 1.025 does not appear in its quote
- **fail** `tasks[0].results[187].effect:effect_value` number_not_in_quote: effect_value = 0.916 does not appear in its quote
- **fail** `tasks[0].results[189].effect:effect_value` number_not_in_quote: effect_value = 0.991 does not appear in its quote
- **fail** `tasks[0].results[191].effect:effect_value` number_not_in_quote: effect_value = 1.046 does not appear in its quote
- **fail** `tasks[0].results[193].effect:effect_value` number_not_in_quote: effect_value = 0.946 does not appear in its quote
- **fail** `tasks[0].results[195].effect:effect_value` number_not_in_quote: effect_value = 0.898 does not appear in its quote
- **fail** `tasks[0].results[197].effect:effect_value` number_not_in_quote: effect_value = 1.036 does not appear in its quote
- **fail** `tasks[0].results[199].effect:effect_value` number_not_in_quote: effect_value = 0.982 does not appear in its quote
- **fail** `tasks[0].results[201].effect:effect_value` number_not_in_quote: effect_value = 0.99 does not appear in its quote
- **fail** `tasks[0].results[203].effect:effect_value` number_not_in_quote: effect_value = 1.033 does not appear in its quote
- **fail** `tasks[0].results[205].effect:effect_value` number_not_in_quote: effect_value = 1.058 does not appear in its quote
- **fail** `tasks[0].results[207].effect:effect_value` number_not_in_quote: effect_value = 1.209 does not appear in its quote
- **fail** `tasks[0].results[209].effect:effect_value` number_not_in_quote: effect_value = 1.106 does not appear in its quote
- **fail** `tasks[0].results[211].effect:effect_value` number_not_in_quote: effect_value = 0.961 does not appear in its quote
- **fail** `tasks[0].results[213].effect:effect_value` number_not_in_quote: effect_value = 0.877 does not appear in its quote
- **fail** `tasks[0].results[215].effect:effect_value` number_not_in_quote: effect_value = 1.115 does not appear in its quote
- **fail** `tasks[0].results[217].effect:effect_value` number_not_in_quote: effect_value = 1 does not appear in its quote
- **fail** `tasks[0].results[219].effect:effect_value` number_not_in_quote: effect_value = 1.051 does not appear in its quote
- **fail** `tasks[0].results[221].effect:effect_value` number_not_in_quote: effect_value = 0.908 does not appear in its quote
- **fail** `tasks[0].results[223].effect:effect_value` number_not_in_quote: effect_value = 1.164 does not appear in its quote
- **fail** `tasks[0].results[225].effect:effect_value` number_not_in_quote: effect_value = 0.938 does not appear in its quote
- **fail** `tasks[0].results[227].effect:effect_value` number_not_in_quote: effect_value = 0.901 does not appear in its quote
- **fail** `tasks[0].results[229].effect:effect_value` number_not_in_quote: effect_value = 0.965 does not appear in its quote
- **fail** `tasks[0].results[231].effect:effect_value` number_not_in_quote: effect_value = 0.876 does not appear in its quote
- **fail** `tasks[0].results[233].effect:effect_value` number_not_in_quote: effect_value = 0.998 does not appear in its quote
- **fail** `tasks[0].results[235].effect:effect_value` number_not_in_quote: effect_value = 0.946 does not appear in its quote
- **fail** `tasks[0].results[237].effect:effect_value` number_not_in_quote: effect_value = 1.098 does not appear in its quote
- **fail** `tasks[0].results[239].effect:effect_value` number_not_in_quote: effect_value = 1.077 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.021 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.026 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 298632 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 132598 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` n_not_in_quote: n_obs = 70766 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[18].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 70766 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.054 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 171628 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` n_not_in_quote: n_obs = 66066 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:n_obs` n_not_in_quote: n_obs = 39991 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[29].effect:se` number_on_page_not_in_quote: se = 0.088 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 149410 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:se` number_on_page_not_in_quote: se = 0.024 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 149410 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 108043 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:se` number_on_page_not_in_quote: se = 0.041 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 108043 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.05 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 79373 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:se` number_on_page_not_in_quote: se = 0.035 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 79373 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:se` number_on_page_not_in_quote: se = 0.046 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 18690 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.153 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 18690 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:se` number_on_page_not_in_quote: se = 0.251 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 29428 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.062 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 29428 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:se` number_on_page_not_in_quote: se = 0.079 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 26833 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.091 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 26833 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` n_not_in_quote: n_obs = 64612 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[57].effect:n_obs` number_on_page_not_in_quote: n_obs = 64612 is on the cited page but not in the quote
- **warn** `tasks[0].results[57].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 11 of 11
- estimands: 114 in both runs, 0 only here, 0 only in r2
- estimates: 126 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 12/14, tasks 3/4, arms 12/16
- design cells over 0 runs and the primary: 22 agree, 11 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.experimental_design`: 'within_person' by 2 of 3 readings; also across_person (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `study.focus_topic_secondary`: () by 2 of 3 readings; also ('other',) (1)
- `tasks[0].task_label`: None by 2 of 3 readings; also programming (1)
- `tasks[0].arms[0].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[0].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].sample_expertise`: 'expert' by 2 of 3 readings; also mixed (1)
- `tasks[0].arms[1].sample_representativeness`: 'population_wide' by 2 of 3 readings; also non_representative_sample (1)
- `tasks[0].arms[1].ai_role`: 'open_ended_assistance' by 2 of 3 readings; also none (1)
- `tasks[0].arms[1].is_agentic`: False by 2 of 3 readings; also None (1)
- `tasks[0].arms[1].ai_measure`: 'adoption' by 2 of 3 readings; also None (1)
