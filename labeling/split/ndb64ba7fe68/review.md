# Split extraction, a trial — AI IDEs or Autonomous Agents? Measuring the Impact of Coding Agents on Software Development (ndb64ba7fe68)

Four passes run 2026-12-03 01:04 with gemini-3.1-pro-preview, prompt version db533ee319+884c340cb8; 72,765 input and 88,223 output tokens, about $1.20. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | Open-source software development | Longitudinal development activity and software quality of open-source GitHub repositories adopting autonomous coding agents. | GitHub repositories with >= 10 stars | p. 2 ✓ “In this paper, we use the AIDev dataset [28] to examine how agentic coding tools affect software development velocity and quality at the repository level” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1 | yes | no_ai_concurrent | Control repositories (matched) | GitHub repositories without agentic tool adoption, matched on propensity scores, or treated repositories prior to their adoption month. | GitHub repositories with >= 10 stars | 679 | p. 3 ✓ “After filtering, our heterogeneous samples contain 401 AF repositories matched to 606 controls and 117 IF repositories matched to 73 controls.” | p. 3 ✓ “later adopters serve as controls for earlier adopters prior to adoption; never-adopters provide additional counterfactuals.” |
| T1 | T1 |  |  | Agentic coding tool adoption | Adoption of LLM-based autonomous coding agents at the repository level. | GitHub repositories with >= 10 stars | 518 | p. 3 ✓ “After filtering, our heterogeneous samples contain 401 AF repositories matched to 606 controls and 117 IF repositories matched to 73 controls.” | p. 2 ✓ “We estimate the causal effects of adopting LLM-based coding agents on project-level development velocity and software quality” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| O1 | Commits | count | up | performance | output_count | productivity_time | output | monthly commit counts ... from GHArchive | p. 3 ✓ “We measure development velocity via monthly commit counts and lines added” |
| O2 | Lines Added | count | up | performance | output_count | productivity_time | output | lines added ... from SonarQube | p. 3 ✓ “We measure development velocity via monthly commit counts and lines added;” |
| O3 | Duplicate Line Density | density | down | performance | error_count | productivity_quality | output | duplicated-line density ... using SonarQube | p. 3 ✓ “software quality via static-analysis warnings, duplicated-line density, and cognitive complexity using SonarQube[11].” |
| O4 | Comment Line Density | density | neutral | performance | other | other | output | comment line density | p. 4 ✓ “Comment density diverges across groups: IF repositories show substantial and sustained increases” |
| O5 | Static Analysis Warnings | count | down | performance | error_count | productivity_quality | output | static-analysis warnings ... using SonarQube | p. 3 ✓ “software quality via static-analysis warnings, duplicated-line density, and cognitive complexity using SonarQube” |
| O6 | Code Complexity | score | down | performance | other | productivity_quality | output | cognitive complexity using SonarQube | p. 3 ✓ “cognitive complexity using SonarQube[11].” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | T1 | T1 vs C | O1 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E2 | T1 | T1 vs C | O1 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E3 | T1 | T1 vs C | O1 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E4 | T1 | T1 vs C | O1 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E5 | T1 | T1 vs C | O1 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E6 | T1 | T1 vs C | O1 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E7 | T1 | T1 vs C | O1 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E8 | T1 | T1 vs C | O1 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E9 | T1 | T1 vs C | O1 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E10 | T1 | T1 vs C | O1 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E11 | T1 | T1 vs C | O1 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E12 | T1 | T1 vs C | O1 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E13 | T1 | T1 vs C | O1 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E14 | T1 | T1 vs C | O1 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E15 | T1 | T1 vs C | O1 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E16 | T1 | T1 vs C | O1 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E17 | T1 | T1 vs C | O2 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E18 | T1 | T1 vs C | O2 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E19 | T1 | T1 vs C | O2 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E20 | T1 | T1 vs C | O2 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E21 | T1 | T1 vs C | O2 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E22 | T1 | T1 vs C | O2 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E23 | T1 | T1 vs C | O2 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E24 | T1 | T1 vs C | O2 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E25 | T1 | T1 vs C | O2 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E26 | T1 | T1 vs C | O2 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E27 | T1 | T1 vs C | O2 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E28 | T1 | T1 vs C | O2 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E29 | T1 | T1 vs C | O2 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E30 | T1 | T1 vs C | O2 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E31 | T1 | T1 vs C | O2 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E32 | T1 | T1 vs C | O2 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E33 | T1 | T1 vs C | O3 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E34 | T1 | T1 vs C | O3 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E35 | T1 | T1 vs C | O3 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E36 | T1 | T1 vs C | O3 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E37 | T1 | T1 vs C | O3 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E38 | T1 | T1 vs C | O3 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E39 | T1 | T1 vs C | O3 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E40 | T1 | T1 vs C | O3 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E41 | T1 | T1 vs C | O3 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E42 | T1 | T1 vs C | O3 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E43 | T1 | T1 vs C | O3 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E44 | T1 | T1 vs C | O3 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E45 | T1 | T1 vs C | O3 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E46 | T1 | T1 vs C | O3 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E47 | T1 | T1 vs C | O3 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E48 | T1 | T1 vs C | O3 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E49 | T1 | T1 vs C | O4 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E50 | T1 | T1 vs C | O4 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E51 | T1 | T1 vs C | O4 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E52 | T1 | T1 vs C | O4 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E53 | T1 | T1 vs C | O4 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E54 | T1 | T1 vs C | O4 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E55 | T1 | T1 vs C | O4 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E56 | T1 | T1 vs C | O4 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E57 | T1 | T1 vs C | O4 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E58 | T1 | T1 vs C | O4 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E59 | T1 | T1 vs C | O4 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E60 | T1 | T1 vs C | O4 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E61 | T1 | T1 vs C | O4 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E62 | T1 | T1 vs C | O4 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E63 | T1 | T1 vs C | O4 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E64 | T1 | T1 vs C | O4 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E65 | T1 | T1 vs C | O5 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E66 | T1 | T1 vs C | O5 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E67 | T1 | T1 vs C | O5 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E68 | T1 | T1 vs C | O5 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E69 | T1 | T1 vs C | O5 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E70 | T1 | T1 vs C | O5 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E71 | T1 | T1 vs C | O5 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E72 | T1 | T1 vs C | O5 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E73 | T1 | T1 vs C | O5 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E74 | T1 | T1 vs C | O5 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E75 | T1 | T1 vs C | O5 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E76 | T1 | T1 vs C | O5 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E77 | T1 | T1 vs C | O5 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E78 | T1 | T1 vs C | O5 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E79 | T1 | T1 vs C | O5 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E80 | T1 | T1 vs C | O5 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E81 | T1 | T1 vs C | O6 | AF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E82 | T1 | T1 vs C | O6 | AF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E83 | T1 | T1 vs C | O6 | AF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E84 | T1 | T1 vs C | O6 | AF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E85 | T1 | T1 vs C | O6 | AF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E86 | T1 | T1 vs C | O6 | AF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E87 | T1 | T1 vs C | O6 | AF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E88 | T1 | T1 vs C | O6 | AF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E89 | T1 | T1 vs C | O6 | IF | average post-adoption | ai_vs_no_ai |  | Table 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at average post-adoption | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E90 | T1 | T1 vs C | O6 | IF | month 0 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 0 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E91 | T1 | T1 vs C | O6 | IF | month 1 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 1 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E92 | T1 | T1 vs C | O6 | IF | month 2 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 2 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E93 | T1 | T1 vs C | O6 | IF | month 3 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 3 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E94 | T1 | T1 vs C | O6 | IF | month 4 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 4 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E95 | T1 | T1 vs C | O6 | IF | month 5 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 5 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |
| E96 | T1 | T1 vs C | O6 | IF | month 6 | ai_vs_no_ai |  | Figure 2 | In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 6 | p. 3 ✓ “Table 2 summarizes average post-adoption effects, while Figure 2 shows six-month dynamic estimates.” |

## b. The exhibits as printed

### Table 1 (p. 2) — Descriptive statistics of treated repositories by prior AI exposure. AF repositories are older but smaller and less popular, while IF repositories are more starred, forked, and active; both exhibit substantial agentic contributions.

Cells found on the page: 20/20 (table_cells).

| Outcome | Mean (AF/IF) | Min (AF/IF) | Median (AF/IF) | Max (AF/IF) |
|---|---|---|---|---|
| Age (days) † | 1537.8/1215.2 | 131/199 | 1069/926 | 6141/5570 |
| Stars †† | 1460.9/8123.4 | 10/10 | 68/423 | 48110/177379 |
| Forks †† | 236.8/1340.2 | 0/0 | 12/120 | 8940/45908 |
| Pull Requests † | 696.7/2146.0 | 10/21 | 122/740 | 31836/35389 |
| Agentic Pull Requests † | 121.5/101.5 | 10/10 | 28/37 | 13462/912 |

*Notes:* Note: † as of November end; †† as in original dataset.

### Table 2 (p. 3) — The Borusyak et al . [18] estimated average post-adoption treatment effects of agentic coding tools separated by prior AI exposure. The estimate and standard error are log-transformed to facilitate easy comparison.

Cells found on the page: 18/18 (table_cells).

| Outcome | 𝛽(AF / IF) | Std. Err. (AF / IF) | % Change (AF / IF) |
|---|---|---|---|
| Commits | 0.309 ∗∗∗/0.030 | (0.051)/(0.092) | 36.25 / 3.06 |
| Lines Added | 0.569 ∗∗∗/–0.066 | (0.103)/(0.189) | 76.59 / –6.34 |
| Duplicate Line Density | 0.076/–0.009 | (0.044)/(0.056) | 7.92 / –0.94 |
| Comment Line Density | 0.042/0.201 ∗∗∗ | (0.028)/(0.055) | 4.34 / 22.30 |
| Static Analysis Warnings | 0.163 ∗∗∗/0.174 | (0.048)/(0.114) | 17.73 / 19.00 |
| Code Complexity | 0.299 ∗∗∗/0.357∗∗ | (0.059)/(0.114) | 34.85 / 42.87 |

*Notes:* Note: ∗𝑝<0.05; ∗∗𝑝<0.01; ∗∗∗𝑝<0.001.

### Figure 1 (p. 2) — Monthly distribution of agent adoption dates, separated by prior AI exposure. Most adoptions occur between May–July 2025.

Bar chart showing counts of repositories (AF vs IF) adopting agents over time.

| label | value |
|---|---|
| Bar annotation | 10 |
| Bar annotation | 01 |
| Bar annotation | 11 |
| Bar annotation | 69 |
| Bar annotation | 211 |
| Bar annotation | 38 |
| Bar annotation | 310 |
| Bar annotation | 85 |
| Bar annotation | 51 |
| Bar annotation | 147 |
| Bar annotation | 38 |
| Bar annotation | 159 |
| Bar annotation | 4 |
| Bar annotation | 50 |
| Y-axis | 0 |
| Y-axis | 50 |
| Y-axis | 100 |
| Y-axis | 150 |
| Y-axis | 200 |
| Y-axis | 250 |
| X-axis | 2024-07 |
| X-axis | 2024-09 |
| X-axis | 2024-11 |
| X-axis | 2024-12 |
| X-axis | 2025-01 |
| X-axis | 2025-02 |
| X-axis | 2025-03 |
| X-axis | 2025-04 |
| X-axis | 2025-05 |
| X-axis | 2025-06 |
| X-axis | 2025-07 |

Numbers found on the page: 31/31.

### Figure 2 (p. 4) — Estimated post-adoption effects of agentic coding tools by prior AI exposure. AF repositories gain velocity and accumulate maintainability risks; IF repositories show minimal velocity gains but comparable maintainability increases.

Event study plots of dynamic treatment effects on outcomes across six months pre- and post-adoption, partitioned by prior AI exposure.

| label | value |
|---|---|
| X-axis | -6 |
| X-axis | -5 |
| X-axis | -4 |
| X-axis | -3 |
| X-axis | -2 |
| X-axis | -1 |
| X-axis | 0 |
| X-axis | 1 |
| X-axis | 2 |
| X-axis | 3 |
| X-axis | 4 |
| X-axis | 5 |
| X-axis | 6 |
| Y-axis (Commits) | -0.5 |
| Y-axis (Commits) | 0.0 |
| Y-axis (Commits) | 0.5 |
| Y-axis (Lines Added) | -0.4 |
| Y-axis (Lines Added) | -0.2 |
| Y-axis (Lines Added) | 0.0 |
| Y-axis (Lines Added) | 0.2 |
| Y-axis (Lines Added) | 0.4 |
| Y-axis (Lines Added) | 0.6 |
| Y-axis (% Comment Lines) | -0.2 |
| Y-axis (% Comment Lines) | -0.1 |
| Y-axis (% Comment Lines) | 0.0 |
| Y-axis (% Comment Lines) | 0.1 |
| Y-axis (% Comment Lines) | 0.2 |
| Y-axis (% Comment Lines) | 0.3 |
| Y-axis (Duplicated Lines Density) | 0.0 |
| Y-axis (Duplicated Lines Density) | 0.2 |
| Y-axis (Duplicated Lines Density) | 0.4 |
| Y-axis (Static Analysis Warnings) | -1 |
| Y-axis (Static Analysis Warnings) | 0 |
| Y-axis (Static Analysis Warnings) | 1 |
| Y-axis (Cognitive/Code Complexity) | -0.5 |
| Y-axis (Cognitive/Code Complexity) | 0.0 |
| Y-axis (Cognitive/Code Complexity) | 0.5 |
| Legend n (AF treated) | 401 |
| Legend n (AF controls) | 606 |
| Legend obs (AF) | 15664 |
| Legend n (IF treated) | 117 |
| Legend n (IF controls) | 73 |
| Legend obs (IF) | 3572 |

Numbers found on the page: 40/40.

### Numbers stated in the text

- p. 2 ✓ “In contrast, early studies of agentic tools show mixed results: maintainers merge the majority of Claude Code pull requests (83.8% of 567) [42], yet controlled experiments with tools such as Cursor find limited productivity benefits for experienced open-source developers [16], potentially due to over-optimism, unreliability, and high task complexity.” — Claude Code pull requests merge rate
- p. 3 ✓ “We restrict analysis to repositories with ≥10 stars to exclude toy and spam projects and require ≥10 agentic PRs per treated repository to ensure non-trivial exposure.” — Repository filtering criteria
- p. 3 ✓ “After filtering, our heterogeneous samples contain 401 AF repositories matched to 606 controls and 117 IF repositories matched to 73 controls.” — Sample size after matching
- p. 3 ✓ “Because candidates outnumber adopters, we subsample at most 10,000 candidates/month, yielding propensity models with AUC 0.92–0.99.” — Subsampling and propensity model AUC
- p. 3 ✓ “Treated repositories are matched to maximum three controls with similar propensity scores and the same primary language, ensuring comparable pre-adoption activity, exposure histories, and language-specific performance characteristics.” — Matching constraints
- p. 4 ✓ “AF repos see large average gains (+36.3%commits; +76.6% lines added), whereas IF repos show minimal changes (+3.1%; −6.3%).” — Average velocity gains by prior AI exposure
- p. 4 ✓ “Dynamics reveal a sharper contrast: AF repositories experience a spike at 𝑡=0(about +111%commits; +216%lines added) and persistently elevated activity, with lines added remaining roughly +49–+109%through 𝑡=6.” — Dynamic velocity effects for AF repositories
- p. 4 ✓ “IF repositories show only a short-lived bump around adoption (commits +16–28%at 𝑡=0–2) before estimates return near zero and eventually turn negative (lines ∼ − 61%, commits∼ −35%by𝑡=6).” — Dynamic velocity effects for IF repositories
- p. 4 ✓ “Across both AF and IF repositories, static-analysis warnings rise by about18%and cognitive complexity by roughly39%(Table 2).” — Overall increases in warnings and complexity
- p. 4 ✓ “Dynamics show persistent complexity accumulation: AF repos increase +20.7%at 𝑡=0and reach ∼ + 49%by 𝑡=5, while IF repositories become significantly elevated as early as 𝑡=−2and remain ∼ + 15–+62%through 𝑡=6.” — Dynamic complexity effects
- p. 4 ✓ “Warning growth is somewhat noisier but similarly persistent (∼ +22–+31%in AF by 𝑡=4–5; IF values consistently positive around +25%at𝑡=4–6).” — Dynamic warning effects
- p. 4 ✓ “IF repositories show substantial and sustained increases (about +22%on average and >+ 30%by 𝑡=6), whereas AF effects are muted, hinting that teams already using AI IDEs rely on agents for documentation as well as code.” — Dynamic comment density effects

## c. The estimates mapped to the estimands

### E1 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1_beta | main | Table 2, col 𝛽(AF / IF), row Commits | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.309 *** | 0.309 | regression_coefficient | log points | 0.051 |  |  | <0.001 |  | repository | p. 3 ✓ “Commits \| 0.309 ***/0.030 \| (0.051)/(0.092)” |  |
| E1_pct | supporting | Table 2, col % Change (AF / IF), row Commits | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 36.25 | 36.25 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Commits \| 0.309 ***/0.030 \| (0.051)/(0.092) \| 36.25 / 3.06” | p. 4 ✓ “AF repos see large average gains (+36.3%commits; +76.6% lines added)” |

*Why E1_beta is the main estimate:* main table result

### E2 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E2_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | +111% | 111.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “AF repositories experience a spike at 𝑡=0(about +111%commits; +216%lines added)” |  |

*Why E2_text is the main estimate:* only point estimate provided in text for this horizon

### E3 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 1

*No estimate mapped.*

### E4 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 2

*No estimate mapped.*

### E5 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 3

*No estimate mapped.*

### E6 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 4

*No estimate mapped.*

### E7 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 5

*No estimate mapped.*

### E8 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for AF, at month 6

*No estimate mapped.*

### E9 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E9_beta | main | Table 2, col 𝛽(AF / IF), row Commits | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | 0.030 | 0.03 | regression_coefficient | log points | 0.092 |  |  |  |  | repository | p. 3 ✓ “Commits \| 0.309 ***/0.030 \| (0.051)/(0.092)” |  |
| E9_pct | supporting | Table 2, col % Change (AF / IF), row Commits | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | 3.06 | 3.06 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Commits \| 0.309 ***/0.030 \| (0.051)/(0.092) \| 36.25 / 3.06” | p. 4 ✓ “whereas IF repos show minimal changes (+3.1%; −6.3%)” |

*Why E9_beta is the main estimate:* main table result

### E10 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 0

*No estimate mapped.*

### E11 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 1

*No estimate mapped.*

### E12 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 2

*No estimate mapped.*

### E13 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 3

*No estimate mapped.*

### E14 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 4

*No estimate mapped.*

### E15 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 5

*No estimate mapped.*

### E16 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Commits, for IF, at month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E16_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | −35% | -35.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “IF repositories show only a short-lived bump around adoption (commits +16–28%at 𝑡=0–2) before estimates return near zero and eventually turn negative (lines ∼ − 61%, commits∼ −35%by𝑡=6).” |  |

*Why E16_text is the main estimate:* only point estimate provided in text for this horizon

### E17 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E17_beta | main | Table 2, col 𝛽(AF / IF), row Lines Added | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.569 *** | 0.569 | regression_coefficient | log points | 0.103 |  |  | <0.001 |  | repository | p. 3 ✓ “Lines Added \| 0.569 ***/–0.066 \| (0.103)/(0.189)” |  |
| E17_pct | supporting | Table 2, col % Change (AF / IF), row Lines Added | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 76.59 | 76.59 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Lines Added \| 0.569 ***/–0.066 \| (0.103)/(0.189) \| 76.59 / –6.34” | p. 4 ✓ “+76.6% lines added” |

*Why E17_beta is the main estimate:* main table result

### E18 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E18_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | +216% | 216.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “AF repositories experience a spike at 𝑡=0(about +111%commits; +216%lines added)” |  |

*Why E18_text is the main estimate:* only point estimate provided in text for this horizon

### E19 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 1

*No estimate mapped.*

### E20 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 2

*No estimate mapped.*

### E21 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 3

*No estimate mapped.*

### E22 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 4

*No estimate mapped.*

### E23 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 5

*No estimate mapped.*

### E24 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for AF, at month 6

*No estimate mapped.*

### E25 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E25_beta | main | Table 2, col 𝛽(AF / IF), row Lines Added | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | –0.066 | -0.066 | regression_coefficient | log points | 0.189 |  |  |  |  | repository | p. 3 ✓ “Lines Added \| 0.569 ***/–0.066 \| (0.103)/(0.189)” |  |
| E25_pct | supporting | Table 2, col % Change (AF / IF), row Lines Added | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | –6.34 | -6.34 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Lines Added \| 0.569 ***/–0.066 \| (0.103)/(0.189) \| 76.59 / –6.34” | p. 4 ✓ “−6.3%” |

*Why E25_beta is the main estimate:* main table result

### E26 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 0

*No estimate mapped.*

### E27 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 1

*No estimate mapped.*

### E28 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 2

*No estimate mapped.*

### E29 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 3

*No estimate mapped.*

### E30 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 4

*No estimate mapped.*

### E31 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 5

*No estimate mapped.*

### E32 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Lines Added, for IF, at month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E32_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | − 61% | -61.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “IF repositories show only a short-lived bump around adoption (commits +16–28%at 𝑡=0–2) before estimates return near zero and eventually turn negative (lines ∼ − 61%, commits∼ −35%by𝑡=6).” |  |

*Why E32_text is the main estimate:* only point estimate provided in text for this horizon

### E33 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E33_beta | main | Table 2, col 𝛽(AF / IF), row Duplicate Line Density | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.076 | 0.076 | regression_coefficient | log points | 0.044 |  |  |  |  | repository | p. 3 ✓ “Duplicate Line Density \| 0.076/–0.009 \| (0.044)/(0.056)” |  |
| E33_pct | supporting | Table 2, col % Change (AF / IF), row Duplicate Line Density | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 7.92 | 7.92 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Duplicate Line Density \| 0.076/–0.009 \| (0.044)/(0.056) \| 7.92 / –0.94” |  |

*Why E33_beta is the main estimate:* main table result

### E34 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 0

*No estimate mapped.*

### E35 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 1

*No estimate mapped.*

### E36 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 2

*No estimate mapped.*

### E37 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 3

*No estimate mapped.*

### E38 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 4

*No estimate mapped.*

### E39 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 5

*No estimate mapped.*

### E40 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for AF, at month 6

*No estimate mapped.*

### E41 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E41_beta | main | Table 2, col 𝛽(AF / IF), row Duplicate Line Density | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | –0.009 | -0.009 | regression_coefficient | log points | 0.056 |  |  |  |  | repository | p. 3 ✓ “Duplicate Line Density \| 0.076/–0.009 \| (0.044)/(0.056)” |  |
| E41_pct | supporting | Table 2, col % Change (AF / IF), row Duplicate Line Density | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | –0.94 | -0.94 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Duplicate Line Density \| 0.076/–0.009 \| (0.044)/(0.056) \| 7.92 / –0.94” |  |

*Why E41_beta is the main estimate:* main table result

### E42 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 0

*No estimate mapped.*

### E43 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 1

*No estimate mapped.*

### E44 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 2

*No estimate mapped.*

### E45 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 3

*No estimate mapped.*

### E46 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 4

*No estimate mapped.*

### E47 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 5

*No estimate mapped.*

### E48 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Duplicate Line Density, for IF, at month 6

*No estimate mapped.*

### E49 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E49_beta | main | Table 2, col 𝛽(AF / IF), row Comment Line Density | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.042 | 0.042 | regression_coefficient | log points | 0.028 |  |  |  |  | repository | p. 3 ✓ “Comment Line Density \| 0.042/0.201 *** \| (0.028)/(0.055)” |  |
| E49_pct | supporting | Table 2, col % Change (AF / IF), row Comment Line Density | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 4.34 | 4.34 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Comment Line Density \| 0.042/0.201 *** \| (0.028)/(0.055) \| 4.34 / 22.30” |  |

*Why E49_beta is the main estimate:* main table result

### E50 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 0

*No estimate mapped.*

### E51 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 1

*No estimate mapped.*

### E52 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 2

*No estimate mapped.*

### E53 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 3

*No estimate mapped.*

### E54 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 4

*No estimate mapped.*

### E55 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 5

*No estimate mapped.*

### E56 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for AF, at month 6

*No estimate mapped.*

### E57 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E57_beta | main | Table 2, col 𝛽(AF / IF), row Comment Line Density | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | 0.201 *** | 0.201 | regression_coefficient | log points | 0.055 |  |  | <0.001 |  | repository | p. 3 ✓ “Comment Line Density \| 0.042/0.201 *** \| (0.028)/(0.055)” |  |
| E57_pct | supporting | Table 2, col % Change (AF / IF), row Comment Line Density | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | 22.30 | 22.3 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Comment Line Density \| 0.042/0.201 *** \| (0.028)/(0.055) \| 4.34 / 22.30” | p. 4 ✓ “IF repositories show substantial and sustained increases (about +22%on average and >+ 30%by 𝑡=6)” |

*Why E57_beta is the main estimate:* main table result

### E58 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 0

*No estimate mapped.*

### E59 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 1

*No estimate mapped.*

### E60 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 2

*No estimate mapped.*

### E61 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 3

*No estimate mapped.*

### E62 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 4

*No estimate mapped.*

### E63 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 5

*No estimate mapped.*

### E64 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Comment Line Density, for IF, at month 6

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E64_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | >+ 30% | 30.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “IF repositories show substantial and sustained increases (about +22%on average and >+ 30%by 𝑡=6)” |  |

*Why E64_text is the main estimate:* only point estimate provided in text for this horizon

### E65 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E65_beta | main | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.163 *** | 0.163 | regression_coefficient | log points | 0.048 |  |  | <0.001 |  | repository | p. 3 ✓ “Static Analysis Warnings \| 0.163 ***/0.174 \| (0.048)/(0.114)” |  |
| E65_pct | supporting | Table 2, col % Change (AF / IF), row Static Analysis Warnings | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 17.73 | 17.73 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Static Analysis Warnings \| 0.163 ***/0.174 \| (0.048)/(0.114) \| 17.73 / 19.00” | p. 4 ✓ “Across both AF and IF repositories, static-analysis warnings rise by about18%and cognitive complexity by roughly39%(Table 2).” |

*Why E65_beta is the main estimate:* main table result

### E66 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 0

*No estimate mapped.*

### E67 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 1

*No estimate mapped.*

### E68 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 2

*No estimate mapped.*

### E69 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 3

*No estimate mapped.*

### E70 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 4

*No estimate mapped.*

### E71 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 5

*No estimate mapped.*

### E72 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for AF, at month 6

*No estimate mapped.*

### E73 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E73_beta | main | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | 0.174 | 0.174 | regression_coefficient | log points | 0.114 |  |  |  |  | repository | p. 3 ✓ “Static Analysis Warnings \| 0.163 ***/0.174 \| (0.048)/(0.114)” |  |
| E73_pct | supporting | Table 2, col % Change (AF / IF), row Static Analysis Warnings | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | 19.00 | 19.0 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Static Analysis Warnings \| 0.163 ***/0.174 \| (0.048)/(0.114) \| 17.73 / 19.00” | p. 4 ✓ “Across both AF and IF repositories, static-analysis warnings rise by about18%and cognitive complexity by roughly39%(Table 2).” |

*Why E73_beta is the main estimate:* main table result

### E74 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 0

*No estimate mapped.*

### E75 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 1

*No estimate mapped.*

### E76 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 2

*No estimate mapped.*

### E77 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 3

*No estimate mapped.*

### E78 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 4

*No estimate mapped.*

### E79 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 5

*No estimate mapped.*

### E80 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Static Analysis Warnings, for IF, at month 6

*No estimate mapped.*

### E81 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E81_beta | main | Table 2, col 𝛽(AF / IF), row Code Complexity | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | 0.299 *** | 0.299 | regression_coefficient | log points | 0.059 |  |  | <0.001 |  | repository | p. 3 ✓ “Code Complexity \| 0.299 ***/0.357** \| (0.059)/(0.114)” |  |
| E81_pct | supporting | Table 2, col % Change (AF / IF), row Code Complexity | percentage change derived from imputation-based DiD | 606 |  |  | 401 |  |  | 15664 | 34.85 | 34.85 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Code Complexity \| 0.299 ***/0.357** \| (0.059)/(0.114) \| 34.85 / 42.87” | p. 4 ✓ “Across both AF and IF repositories, static-analysis warnings rise by about18%and cognitive complexity by roughly39%(Table 2).” |

*Why E81_beta is the main estimate:* main table result

### E82 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 0

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E82_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | +20.7% | 20.7 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “Dynamics show persistent complexity accumulation: AF repos increase +20.7%at 𝑡=0and reach ∼ + 49%by 𝑡=5” |  |

*Why E82_text is the main estimate:* only point estimate provided in text for this horizon

### E83 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 1

*No estimate mapped.*

### E84 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 2

*No estimate mapped.*

### E85 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 3

*No estimate mapped.*

### E86 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 4

*No estimate mapped.*

### E87 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 5

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E87_text | main | text | imputation-based DiD estimator with staggered adoption and matching | 606 |  |  | 401 |  |  | 15664 | + 49% | 49.0 | percent_change | percent |  |  |  |  |  | repository | p. 4 ✓ “Dynamics show persistent complexity accumulation: AF repos increase +20.7%at 𝑡=0and reach ∼ + 49%by 𝑡=5” |  |

*Why E87_text is the main estimate:* only point estimate provided in text for this horizon

### E88 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for AF, at month 6

*No estimate mapped.*

### E89 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at average post-adoption

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E89_beta | main | Table 2, col 𝛽(AF / IF), row Code Complexity | imputation-based DiD estimator with staggered adoption and matching | 73 |  |  | 117 |  |  | 3572 | 0.357 ** | 0.357 | regression_coefficient | log points | 0.114 |  |  | <0.01 |  | repository | p. 3 ✓ “Code Complexity \| 0.299 ***/0.357** \| (0.059)/(0.114)” |  |
| E89_pct | supporting | Table 2, col % Change (AF / IF), row Code Complexity | percentage change derived from imputation-based DiD | 73 |  |  | 117 |  |  | 3572 | 42.87 | 42.87 | percent_change | percent |  |  |  |  |  | repository | p. 3 ✓ “Code Complexity \| 0.299 ***/0.357** \| (0.059)/(0.114) \| 34.85 / 42.87” | p. 4 ✓ “Across both AF and IF repositories, static-analysis warnings rise by about18%and cognitive complexity by roughly39%(Table 2).” |

*Why E89_beta is the main estimate:* main table result

### E90 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 0

*No estimate mapped.*

### E91 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 1

*No estimate mapped.*

### E92 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 2

*No estimate mapped.*

### E93 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 3

*No estimate mapped.*

### E94 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 4

*No estimate mapped.*

### E95 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 5

*No estimate mapped.*

### E96 — In Open-source software development, Agentic coding tool adoption versus Control repositories (matched) on Code Complexity, for IF, at month 6

*No estimate mapped.*

### Estimands without a number

- E3: Figure 2 prints no numbers for this month point
- E4: Figure 2 prints no numbers for this month point
- E5: Figure 2 prints no numbers for this month point
- E6: Figure 2 prints no numbers for this month point
- E7: Figure 2 prints no numbers for this month point
- E8: Figure 2 prints no numbers for this month point
- E10: Figure 2 prints no numbers for this month point
- E11: Figure 2 prints no numbers for this month point
- E12: Figure 2 prints no numbers for this month point
- E13: Figure 2 prints no numbers for this month point
- E14: Figure 2 prints no numbers for this month point
- E15: Figure 2 prints no numbers for this month point
- E19: Figure 2 prints no numbers for this month point
- E20: Figure 2 prints no numbers for this month point
- E21: Figure 2 prints no numbers for this month point
- E22: Figure 2 prints no numbers for this month point
- E23: Figure 2 prints no numbers for this month point
- E24: Figure 2 prints no numbers for this month point
- E26: Figure 2 prints no numbers for this month point
- E27: Figure 2 prints no numbers for this month point
- E28: Figure 2 prints no numbers for this month point
- E29: Figure 2 prints no numbers for this month point
- E30: Figure 2 prints no numbers for this month point
- E31: Figure 2 prints no numbers for this month point
- E34: Figure 2 prints no numbers for this month point
- E35: Figure 2 prints no numbers for this month point
- E36: Figure 2 prints no numbers for this month point
- E37: Figure 2 prints no numbers for this month point
- E38: Figure 2 prints no numbers for this month point
- E39: Figure 2 prints no numbers for this month point
- E40: Figure 2 prints no numbers for this month point
- E42: Figure 2 prints no numbers for this month point
- E43: Figure 2 prints no numbers for this month point
- E44: Figure 2 prints no numbers for this month point
- E45: Figure 2 prints no numbers for this month point
- E46: Figure 2 prints no numbers for this month point
- E47: Figure 2 prints no numbers for this month point
- E48: Figure 2 prints no numbers for this month point
- E50: Figure 2 prints no numbers for this month point
- E51: Figure 2 prints no numbers for this month point
- E52: Figure 2 prints no numbers for this month point
- E53: Figure 2 prints no numbers for this month point
- E54: Figure 2 prints no numbers for this month point
- E55: Figure 2 prints no numbers for this month point
- E56: Figure 2 prints no numbers for this month point
- E58: Figure 2 prints no numbers for this month point
- E59: Figure 2 prints no numbers for this month point
- E60: Figure 2 prints no numbers for this month point
- E61: Figure 2 prints no numbers for this month point
- E62: Figure 2 prints no numbers for this month point
- E63: Figure 2 prints no numbers for this month point
- E66: Figure 2 prints no numbers for this month point
- E67: Figure 2 prints no numbers for this month point
- E68: Figure 2 prints no numbers for this month point
- E69: Figure 2 prints no numbers for this month point
- E70: Figure 2 prints no numbers for this month point
- E71: Figure 2 prints no numbers for this month point
- E72: Figure 2 prints no numbers for this month point
- E74: Figure 2 prints no numbers for this month point
- E75: Figure 2 prints no numbers for this month point
- E76: Figure 2 prints no numbers for this month point
- E77: Figure 2 prints no numbers for this month point
- E78: Figure 2 prints no numbers for this month point
- E79: Figure 2 prints no numbers for this month point
- E80: Figure 2 prints no numbers for this month point
- E83: Figure 2 prints no numbers for this month point
- E84: Figure 2 prints no numbers for this month point
- E85: Figure 2 prints no numbers for this month point
- E86: Figure 2 prints no numbers for this month point
- E88: Figure 2 prints no numbers for this month point
- E90: Figure 2 prints no numbers for this month point
- E91: Figure 2 prints no numbers for this month point
- E92: Figure 2 prints no numbers for this month point
- E93: Figure 2 prints no numbers for this month point
- E94: Figure 2 prints no numbers for this month point
- E95: Figure 2 prints no numbers for this month point
- E96: Figure 2 prints no numbers for this month point

### Effect estimates in the exhibits that belong to no estimand

- text, page 4, 'roughly +49–+109%through 𝑡=6': Range of dynamic treatment effects across multiple months for Lines Added, AF
- text, page 4, 'commits +16–28%at 𝑡=0–2': Range of dynamic treatment effects across multiple months for Commits, IF
- text, page 4, '∼ + 15–+62%through 𝑡=6': Range of dynamic treatment effects across multiple months for Code Complexity, IF
- text, page 4, '∼ +22–+31%in AF by 𝑡=4–5': Range of dynamic treatment effects across multiple months for Static Analysis Warnings, AF
- text, page 4, 'around +25%at𝑡=4–6': Range of dynamic treatment effects across multiple months for Static Analysis Warnings, IF

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "meso" (p. 2 ✓) |
| research_design | "quasi_experiment" (p. 2 ✓) |
| identification_strategy | "difference_in_differences" (p. 3 ✓) |
| experimental_design | "not_applicable" (p. 2 ✓) |
| unit_of_analysis | "other" [proposed: repository] (p. 3 ✓) |
| data_source | ["online_platform_data"] (p. 3 ✓) |
| period_start_year | 2024 (p. 2 ✓) |
| period_start_month | 1 |
| period_end_year | 2025 (p. 2 ✓) |
| period_end_month | 11 |
| sample_size | -1 (p. 3 ✓) |
| preregistered | "not_stated" (p. 2 ✓) |
| preregistration_id | null |
| also_reported_in | null |
| incentivized | "not_stated" (p. 2 ✓) |
| focus_topic | "productivity" (p. 2 ✓) |
| focus_topic_secondary | [] |
| focus_dimension | ["supply"] (p. 2 ✓) |
| study_notes | "The study evaluates GitHub repositories rather than individual workers. Sample size is -1 as human participants are not explicitly counted." |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "Open-source software development" |
| task_label | "programming" (p. 1 ✓) |
| soc_major_group | "15" (p. 1 ✓) |
| task_structure | "open_ended" (p. 3 ✓) |
| task_embodiment | "remote" (p. 1 ✓) |
| task_notes | "Repository-level analysis of agentic PRs and overall project trajectory." |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control repositories (matched)" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 3 ✓) |
| sample_population | "all GitHub repositories with ≥10 stars at collection time" (p. 3 ✓) |
| sample_population_type | "other" [proposed: open-source repositories] (p. 3 ✓) |
| sample_expertise | "not_stated" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 679 (p. 3 ✓) |
| arm_description | "GitHub repositories without agentic tool adoption, matched on propensity scores, or treated repositories prior to their adoption month." (p. 3 ✓) |
| arm_notes | null |
| ai_model | null |
| ai_role | "none" (p. 3 ✓) |
| ai_use_required | null |
| is_agentic | null |
| ai_measure | null |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Agentic coding tool adoption" |
| is_baseline | false |
| control_type | null (p. 2 ✓) |
| sample_population | "repositories with ≥10 stars and require ≥10 agentic PRs per treated repository" (p. 3 ✓) |
| sample_population_type | "other" [proposed: open-source repositories] (p. 3 ✓) |
| sample_expertise | "not_stated" (p. 3 ✓) |
| sample_representativeness | "population_wide" (p. 3 ✓) |
| countries | ["online, unspecified"] (p. 3 ✓) |
| n_arm | 518 (p. 3 ✓) |
| arm_description | "Adoption of LLM-based autonomous coding agents at the repository level." (p. 2 ✓) |
| arm_notes | null |
| ai_model | "Claude, Copilot, Cursor, Devin, Codex, jules, openhands, codegen, cosine, and tembo" (p. 2 ✓) |
| ai_role | "ai_acts_human_oversees" (p. 1 ✓) |
| ai_use_required | "optional" (p. 1 ✓) |
| is_agentic | true (p. 1 ✓) |
| ai_measure | "adoption" (p. 2 ✓) |

## The assembled record and its checks

1 task(s), 2 arm(s), 50 result row(s) (19 reference-arm rows, 38 marked main). Quotes found: 124/124.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Commits | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Commits |
| T1 | T1 | C | Commits | AF | average post-adoption | main | ✓ | 401 |  |  | 0.309 *** | 0.051 | <0.001 | Table 2, col 𝛽(AF / IF), row Commits |
| T1 | T1 | C | Commits | AF | average post-adoption | supporting |  | 401 |  |  | 36.25 |  |  | Table 2, col % Change (AF / IF), row Commits |
| T1 | C |  | Commits | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Commits |
| T1 | T1 | C | Commits | IF | average post-adoption | main | ✓ | 117 |  |  | 0.030 | 0.092 |  | Table 2, col 𝛽(AF / IF), row Commits |
| T1 | T1 | C | Commits | IF | average post-adoption | supporting |  | 117 |  |  | 3.06 |  |  | Table 2, col % Change (AF / IF), row Commits |
| T1 | C |  | Lines Added | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Lines Added |
| T1 | T1 | C | Lines Added | AF | average post-adoption | main | ✓ | 401 |  |  | 0.569 *** | 0.103 | <0.001 | Table 2, col 𝛽(AF / IF), row Lines Added |
| T1 | T1 | C | Lines Added | AF | average post-adoption | supporting |  | 401 |  |  | 76.59 |  |  | Table 2, col % Change (AF / IF), row Lines Added |
| T1 | C |  | Lines Added | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Lines Added |
| T1 | T1 | C | Lines Added | IF | average post-adoption | main | ✓ | 117 |  |  | –0.066 | 0.189 |  | Table 2, col 𝛽(AF / IF), row Lines Added |
| T1 | T1 | C | Lines Added | IF | average post-adoption | supporting |  | 117 |  |  | –6.34 |  |  | Table 2, col % Change (AF / IF), row Lines Added |
| T1 | C |  | Duplicate Line Density | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Duplicate Line Density |
| T1 | T1 | C | Duplicate Line Density | AF | average post-adoption | main | ✓ | 401 |  |  | 0.076 | 0.044 |  | Table 2, col 𝛽(AF / IF), row Duplicate Line Density |
| T1 | T1 | C | Duplicate Line Density | AF | average post-adoption | supporting |  | 401 |  |  | 7.92 |  |  | Table 2, col % Change (AF / IF), row Duplicate Line Density |
| T1 | C |  | Duplicate Line Density | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Duplicate Line Density |
| T1 | T1 | C | Duplicate Line Density | IF | average post-adoption | main | ✓ | 117 |  |  | –0.009 | 0.056 |  | Table 2, col 𝛽(AF / IF), row Duplicate Line Density |
| T1 | T1 | C | Duplicate Line Density | IF | average post-adoption | supporting |  | 117 |  |  | –0.94 |  |  | Table 2, col % Change (AF / IF), row Duplicate Line Density |
| T1 | C |  | Comment Line Density | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Comment Line Density |
| T1 | T1 | C | Comment Line Density | AF | average post-adoption | main | ✓ | 401 |  |  | 0.042 | 0.028 |  | Table 2, col 𝛽(AF / IF), row Comment Line Density |
| T1 | T1 | C | Comment Line Density | AF | average post-adoption | supporting |  | 401 |  |  | 4.34 |  |  | Table 2, col % Change (AF / IF), row Comment Line Density |
| T1 | C |  | Comment Line Density | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Comment Line Density |
| T1 | T1 | C | Comment Line Density | IF | average post-adoption | main | ✓ | 117 |  |  | 0.201 *** | 0.055 | <0.001 | Table 2, col 𝛽(AF / IF), row Comment Line Density |
| T1 | T1 | C | Comment Line Density | IF | average post-adoption | supporting |  | 117 |  |  | 22.30 |  |  | Table 2, col % Change (AF / IF), row Comment Line Density |
| T1 | C |  | Static Analysis Warnings | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings |
| T1 | T1 | C | Static Analysis Warnings | AF | average post-adoption | main | ✓ | 401 |  |  | 0.163 *** | 0.048 | <0.001 | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings |
| T1 | T1 | C | Static Analysis Warnings | AF | average post-adoption | supporting |  | 401 |  |  | 17.73 |  |  | Table 2, col % Change (AF / IF), row Static Analysis Warnings |
| T1 | C |  | Static Analysis Warnings | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings |
| T1 | T1 | C | Static Analysis Warnings | IF | average post-adoption | main | ✓ | 117 |  |  | 0.174 | 0.114 |  | Table 2, col 𝛽(AF / IF), row Static Analysis Warnings |
| T1 | T1 | C | Static Analysis Warnings | IF | average post-adoption | supporting |  | 117 |  |  | 19.00 |  |  | Table 2, col % Change (AF / IF), row Static Analysis Warnings |
| T1 | C |  | Code Complexity | AF | average post-adoption | reference | ✓ | 606 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Code Complexity |
| T1 | T1 | C | Code Complexity | AF | average post-adoption | main | ✓ | 401 |  |  | 0.299 *** | 0.059 | <0.001 | Table 2, col 𝛽(AF / IF), row Code Complexity |
| T1 | T1 | C | Code Complexity | AF | average post-adoption | supporting |  | 401 |  |  | 34.85 |  |  | Table 2, col % Change (AF / IF), row Code Complexity |
| T1 | C |  | Code Complexity | IF | average post-adoption | reference | ✓ | 73 |  |  |  |  |  | Table 2, col 𝛽(AF / IF), row Code Complexity |
| T1 | T1 | C | Code Complexity | IF | average post-adoption | main | ✓ | 117 |  |  | 0.357 ** | 0.114 | <0.01 | Table 2, col 𝛽(AF / IF), row Code Complexity |
| T1 | T1 | C | Code Complexity | IF | average post-adoption | supporting |  | 117 |  |  | 42.87 |  |  | Table 2, col % Change (AF / IF), row Code Complexity |
| T1 | C |  | Commits | AF | month 0 | reference | ✓ | 606 |  |  |  |  |  | text |
| T1 | T1 | C | Commits | AF | month 0 | main | ✓ | 401 |  |  | +111% |  |  | text |
| T1 | C |  | Lines Added | AF | month 0 | reference | ✓ | 606 |  |  |  |  |  | text |
| T1 | T1 | C | Lines Added | AF | month 0 | main | ✓ | 401 |  |  | +216% |  |  | text |
| T1 | C |  | Commits | IF | month 6 | reference | ✓ | 73 |  |  |  |  |  | text |
| T1 | T1 | C | Commits | IF | month 6 | main | ✓ | 117 |  |  | −35% |  |  | text |
| T1 | C |  | Lines Added | IF | month 6 | reference | ✓ | 73 |  |  |  |  |  | text |
| T1 | T1 | C | Lines Added | IF | month 6 | main | ✓ | 117 |  |  | − 61% |  |  | text |
| T1 | C |  | Code Complexity | AF | month 0 | reference | ✓ | 606 |  |  |  |  |  | text |
| T1 | T1 | C | Code Complexity | AF | month 0 | main | ✓ | 401 |  |  | +20.7% |  |  | text |
| T1 | C |  | Code Complexity | AF | month 5 | reference | ✓ | 606 |  |  |  |  |  | text |
| T1 | T1 | C | Code Complexity | AF | month 5 | main | ✓ | 401 |  |  | + 49% |  |  | text |
| T1 | C |  | Comment Line Density | IF | month 6 | reference | ✓ | 73 |  |  |  |  |  | text |
| T1 | T1 | C | Comment Line Density | IF | month 6 | main | ✓ | 117 |  |  | >+ 30% |  |  | text |

### Checks: 15 failing, 99 warnings

- **fail** `study.sample_size` number_not_in_quote: sample_size = -1 does not appear in its quote
- **fail** `tasks[0].arms[0].n_arm` number_not_in_quote: n_arm = 679 does not appear in its quote
- **fail** `tasks[0].arms[1].n_arm` number_not_in_quote: n_arm = 518 does not appear in its quote
- **fail** `estimates[E1_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 1): E1_beta, E9_beta
- **fail** `estimates[E1_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 0, column 3): E1_pct, E9_pct
- **fail** `estimates[E17_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 1): E17_beta, E25_beta
- **fail** `estimates[E17_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 1, column 3): E17_pct, E25_pct
- **fail** `estimates[E33_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 1): E33_beta, E41_beta
- **fail** `estimates[E33_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 2, column 3): E33_pct, E41_pct
- **fail** `estimates[E49_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 3, column 1): E49_beta, E57_beta
- **fail** `estimates[E49_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 3, column 3): E49_pct, E57_pct
- **fail** `estimates[E65_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 4, column 1): E65_beta, E73_beta
- **fail** `estimates[E65_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 4, column 3): E65_pct, E73_pct
- **fail** `estimates[E81_beta]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 1): E81_beta, E89_beta
- **fail** `estimates[E81_pct]` duplicate_source_cell: 2 estimates cite the same cell (Table 2, row 5, column 3): E81_pct, E89_pct
- **warn** `tasks[0].results[0].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[1].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[4].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[8].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[10].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[14].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[18].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[20].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[24].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[28].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[30].stats:n` number_on_page_not_in_quote: n = 606 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].stats:n` number_on_page_not_in_quote: n = 401 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 15664 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].stats:n` number_on_page_not_in_quote: n = 73 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[34].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].stats:n` number_on_page_not_in_quote: n = 117 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 3572 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 1 of 1 aligned (1 in r2); arms 2 of 2; outcomes 6 of 6
- estimands: 96 in both runs, 0 only here, 0 only in r2
- estimates: 31 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 4/4, arms 13/16
- design cells over 0 runs and the primary: 28 agree, 5 settled by a majority (uncertainty marker), 0 unsettled (for a coder)

Disagreements:

- `study.research_design`: 'observational' by 2 of 3 readings; also quasi_experiment (1)
- `tasks[0].arms[0].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[0].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
- `tasks[0].arms[1].sample_population_type`: 'other' by 2 of 3 readings; also professionals_in_domain (1)
- `tasks[0].arms[1].sample_representativeness`: 'non_representative_sample' by 2 of 3 readings; also population_wide (1)
