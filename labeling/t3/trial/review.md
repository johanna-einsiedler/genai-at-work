# The T3 record on 10 papers: a trial (prompt ec36131808)

Two readings a paper. A quote marked ✓ stands on its page (or a neighbouring one); ✗ was not found in the text. "Agree" lists the fields on which the two readings give the same answer.

## Demand for Digital and AI Skills in Healthcare: A NLP Analysis of Job Listings in China

`42b7353abfc5` · judge 1.0 · working paper or preprint · fits: **yes** — The paper uses a descriptive NLP analysis to measure the demand for AI, digital, and management skills in online healthcare job vacancies in China.

- **AI variable:** ai skill demand (ai and machine learning): AI and machine learning skills mentioned in job listings ✓
- **Design:** descriptive.  ✓
- **Data:** online vacancies: 51JOB; ZHAOPIN; GANJI; CJOL; CHINAHR; JOBCN; JOB1001; ZHIPIN ✓
- **Unit, place, time:** posting_or_job; China; ? to ?; 0 units, 42,032 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year (not: n_units)
- **Findings:** 5 in the first reading, 3 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | skill demand: mention rate of data analysis skills | healthcare job listings requiring a bachelor’s degree or hig | share of total job listings | not a comparison | 53.65 | ✓ p. 7 |
| main | skill demand: mention rate of AI and machine learning skills | healthcare job listings requiring a bachelor’s degree or hig | share of total job listings | not a comparison | 18.05 | ✓ p. 7 |
| main | skill demand: mention rate of technology integration skills | healthcare job listings requiring a bachelor’s degree or hig | share of total job listings | not a comparison | 28.3 | ✓ p. 7 |
| main | skill demand: mention rate of project management | healthcare job listings requiring a bachelor’s degree or hig | share of total job listings | not a comparison | 46.32 | ✓ p. 7 |
|  | skill demand: mention rate of digital health strategist role | healthcare job listings requiring a bachelor’s degree or hig | share of total job listings | not a comparison | 12.5 | ✓ p. 8 |

## Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews

`c4c607a8514d` · judge 1.0 · working paper or preprint · fits: **yes** — The paper provides direct experimental evidence on the labor-market effects (job offers, starts, retention) of using AI agents for automated job interviews.

- **AI variable:** other (generative ai): random assignment to an AI voice agent interviewer ✓
- **Design:** experiment. Applicants were randomly assigned to be interviewed by either a human recruiter or an AI voice agent, keeping the subsequent human evaluation stage constant, which isolates the causal effect of automated AI information collection. ✓
- **Data:** firm records or filings, survey, other: PSG Global Solutions recruitment records; Applicant and recruiter surveys; Interview transcripts ✓
- **Unit, place, time:** worker; Philippines; 2025 to 2025; 67,056 units, 53,660 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, countries, period_start_year, period_end_year, n_units (not: data_kinds)
- **Findings:** 10 in the first reading, 8 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | hiring or vacancies: likelihood of receiving a job offer | applicants for customer service jobs | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 12% (p < 0.001) | ✓ p. 18 |
| main | employment: likelihood of starting their job | applicants for customer service jobs | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 18% (p < 0.001) | ✓ p. 5 |
| main | employment: likelihood of having an employment spell lasting at least on | applicants for customer service jobs | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 18% (p < 0.001) | ✗ p. 5 |
| main | employment: likelihood that applicants are still employed | applicants for customer service jobs | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 19% (p < 0.001) | ✓ p. 18 |
| main | employment: likelihood of starting their job | applicants who accepted an offer | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 7% (p = 0.003) | ✓ p. 6 |
| main | employment: likelihood of still being employed after one month | applicants who accepted an offer | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | increase | 6% (p = 0.025) | ✓ p. 6 |
| main | separations or layoffs: fraction of workers who leave involuntarily versus voluntari | hired workers who left their job | workers hired from the AI Interviewer condition against those from the Human Interviewer c | no clear change |  (p = 0.95) | ✓ p. 6 |
| main | other: average time a worker spends handling customers | subset of hires with performance measures | workers hired from the AI Interviewer condition against those from the Human Interviewer c | no clear change | 1.519 ((1.027)) | ✓ p. 6 |
|  | other: acceptance rate | applicants who received job offers | applicants assigned to the AI Interviewer condition against those in the Human Interviewer | no clear change |  (p = 0.086) | ✓ p. 34 |
|  | other: share of applicants choosing AI | applicants randomized into the Choice of Interviewer conditi |  | not a comparison | 78% | ✓ p. 7 |

## Is Distance from Innovation a Barrier to the Adoption of Artificial Intelligence?

`b3561a90c0a8` · judge 1.0 · working paper or preprint · fits: **yes** — The paper estimates the effect of a commuting zone's distance to the closest AI innovation hotspot on the growth of the share of job advertisements requiring AI skills.

- **AI variable:** ai investment or patents (ai and machine learning): distance to the closest pre-2007 AI innovation hotspot (based on AI publications and patents) ✓
- **Design:** cross sectional association. The paper relies on the cross-sectional distribution of pre-2007 AI publications across commuting zones, regressing the long difference in AI job share on the time-invariant distance to the nearest AI hotspot. ✓
- **Data:** online vacancies, firm records or filings, administrative or payroll: Lightcast (Burning Glass Technologies); Microsoft Academic Graph; IRS migration data ✓
- **Unit, place, time:** region; United States; 2007 to 2019; 722 units, 2,888 observations
- **Agree across the two readings:** ai_scope, design, unit, document_type, countries, period_start_year, period_end_year, n_units (not: exposure_kind, data_kinds)
- **Findings:** 4 in the first reading, 3 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | skill demand: seven-year growth in AI jobs (as a share of vacancies) | U.S. commuting zones | an additional 200km (125 miles) from the closest AI hotspot with at least 1000 papers and  | decrease | -17 | ✓ p. 6 |
| main | skill demand: seven-year growth in AI jobs (as a share of vacancies) | vacancies for developers of software applications | an additional 200km (125 miles) from the closest hotspot | decrease | -27 | ✓ p. 6 |
|  | skill demand: seven-year difference in AI jobs' share of all job advertise | all job advertisements | distance to the closest 1000+ publication hotspot (1000km) | decrease | -0.079 (Standard error: 0.022) | ✓ p. 21 |
| main | skill demand: growth in AI jobs (as a share of vacancies) | U.S. commuting zones | distance from a hotspot of AI papers versus distance from a hotspot of AI patents | mixed |  | ✓ p. 7 |

## AI Economy Analysis of Income Inequality in China and Optimization of Income Distribution Mechanism

`2490b9c353ef` · judge 0.5 · conference paper · fits: **no** — The paper is an essay and literature review that discusses the theoretical impacts of AI on income inequality using secondary sources, rather than estimating relationships using a dedicated dataset.

- **AI variable:** other (ai and machine learning): labor substitution AI and skill enhancement AI ✓
- **Design:** descriptive.  ✓
- **Data:** other: secondary literature and regional statistics ✓
- **Unit, place, time:** region; China; ? to ?; 0 units, 0 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year, n_units
- **Findings:** 1 in the first reading, 1 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | wages or earnings: income gap | workers | workers with automated equipment against low-skilled workers | increase |  | ✓ p. 4 |

## Generative AI and Nigeria's Emerging Media Economy: Examining Socioeconomic Opportunities and Structural Constraints

`73e3d17056e8` · judge 1.0 · journal article · fits: **yes** — The paper relates generative AI awareness and usage to perceived productivity and employment impacts among Nigerian media professionals based on survey data.

- **AI variable:** adoption or use (generative ai): survey on generative AI awareness and usage ✓
- **Design:** descriptive.  ✓
- **Data:** survey: Google Forms survey of Nigerian media professionals ✓
- **Unit, place, time:** worker; Nigeria; ? to ?; 75 units, 75 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year, n_units
- **Findings:** 3 in the first reading, 3 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | ai adoption rate: knowledge of GenAI | journalists, broadcasters, and digital content creators | not_a_comparison | not a comparison | 86.7 | ✓ p. 1 |
| main | employment: concern about job displacement for entry-level roles | journalists, broadcasters, and digital content creators | not_a_comparison | not a comparison | 58 | ✓ p. 1 |
| main | hours: time spent on routine tasks | journalists, broadcasters, and digital content creators | not_a_comparison | decrease |  | ✓ p. 1 |

## AI Adoption and Firm-Level Wage Structures: Evidence from China

`c70a1ace7f37` · judge 1.0 · working paper or preprint · fits: **yes** — The paper estimates the relationship between firm-level AI adoption (measured by keyword occurrences in annual reports) and both average and total wages for employees and management.

- **AI variable:** adoption or use (ai and machine learning): frequency of AI-related keywords in the annual report ✓
- **Design:** instrumental variable. The paper instruments a firm's AI adoption with the average AI adoption of peer firms in the same industry-year cell to isolate exogenous variation. ✓
- **Data:** firm records or filings, administrative or payroll: China Stock Market & Accounting Research (CSMAR) database; China City Statistical Yearbook ✓
- **Unit, place, time:** firm; China; 2011 to 2023; 4,071 units, 30,560 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year, n_units
- **Findings:** 6 in the first reading, 5 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | wages or earnings: average employee wages | rank-and-file employees in Chinese listed firms | per unit increase in lagged log AI adoption | increase | 1.57 | ✓ p. 9 |
| main | wages or earnings: average management wages | directors, supervisors, and senior management in Chinese lis | per unit increase in lagged log AI adoption | increase | 1.26 | ✓ p. 9 |
| main | skill demand: share of graduate-level employees (Grad) | workforce of Chinese listed firms | per standard deviation increase in lagged log AI adoption | increase | 0.027 (0.009) | ✓ p. 14 |
| main | skill demand: share of lower-educated workers (High) | workforce of Chinese listed firms | per standard deviation increase in lagged log AI adoption | decrease | -0.032 (1% significance level) | ✓ p. 14 |
|  | wages or earnings: total employee wages | rank-and-file employees in Chinese listed firms | per unit increase in lagged log AI adoption | increase | 1.86 | ✓ p. 9 |
|  | wages or earnings: total management wages | directors, supervisors, and senior management in Chinese lis | per unit increase in lagged log AI adoption | increase | 1.81 | ✓ p. 9 |

## AI Washing: How Firms Use Artificial Intelligence Narratives to Mask Offshoring, Recessionary Cost-Cutting, and Post-Pandemic Restructuring

`967bf11d9d21` · judge 0.98 · working paper or preprint · fits: **yes** — The paper empirically analyzes the relationship between corporate claims of AI adoption and actual workforce reductions using state regulatory (WARN) data and national layoff announcements.

- **AI variable:** adoption or use (ai and machine learning): AI attribution in announced job cuts and WARN regulatory filings ✓
- **Design:** descriptive. Compares causal attributions for workforce reductions in investor-facing announcements against legally binding regulatory WARN filings to identify discrepancies. ✓
- **Data:** firm records or filings, administrative or payroll, other: New York Worker Adjustment and Retraining Notification (WARN) filings; Challenger, Gray & Christmas layoff announcements; SEC Form 10-K and 8-K filings ✓
- **Unit, place, time:** firm; United States; 2025 to 2026; 290 units, 316 observations
- **Agree across the two readings:** ai_scope, design, unit, document_type, countries, period_start_year, period_end_year, n_units (not: exposure_kind, data_kinds)
- **Findings:** 2 in the first reading, 4 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | other: affirmative answers to technology contribution question in W | New York WARN filers | share of 290 filers attributing layoffs to technology | not a comparison | 1 | ✓ p. 34 |
| main | separations or layoffs: monthly announced job cuts citing AI | U.S. employers announcing job cuts | October 2026 compared to July 2026 | decrease | under 3 | ✓ p. 33 |

## Factors Influencing Youth's Perception of Artificial Intelligence from the Perspective of Employment

`ce23f657afb1` · judge 0.9 · journal article · fits: **no** — The study does not examine actual labor market outcomes in data; instead, it surveys youths' perceptions, usage of AI tools, and worries about AI's potential future impact on employment.

- **AI variable:** adoption or use (generative ai): frequency of using Gen AI tools ✓
- **Design:** descriptive.  ✓
- **Data:** survey: questionnaire survey ✓
- **Unit, place, time:** worker; China; 2025 to 2025; 520 units, 520 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year, n_units
- **Findings:** 2 in the first reading, 3 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | other: share of youth who think AI will replace repetitive labor po | respondents aged 25 and under |  | not a comparison | 36.07 | ✓ p. 4 |
| main | other: prevalence of worry that jobs are replaced by AI | respondents aged 25 and under |  | not a comparison | 61.64 | ✓ p. 6 |

## Exploring the Role of Artificial Intelligence-Powered HR Practices in Shaping Employee Engagement and Retention Strategies

`d6e90cbf5384` · judge 0.11 · journal article · fits: **yes** — The paper uses survey responses from IT workers on their firm's use of AI in HR practices and relates it to employee retention and engagement.

- **AI variable:** adoption or use (ai and machine learning): Survey responses on AI-enabled HR practices (Recruitment & Selection, Training & Development, Performance Appraisal, Compensation Benefits, Team Appropriateness) ✓
- **Design:** cross sectional association. Cross-sectional comparison of survey respondents' perceptions of AI-enabled HR practices with their reported engagement and retention using structural equation modelling. ✓
- **Data:** survey: Survey of IT professionals in Chennai ✓
- **Unit, place, time:** worker; India; 2024 to 2025; 317 units, 317 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, data_kinds, countries, period_start_year, period_end_year, n_units
- **Findings:** 7 in the first reading, 4 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | separations or layoffs: employee retention | IT professionals in Chennai, India | indirect effect of AI Team Appropriateness through employee engagement | increase | 0.378 (p < 0.001) | ✓ p. 11 |
| main | separations or layoffs: employee retention | IT professionals in Chennai, India | indirect effect of AI Recruitment & Selection through employee engagement | increase | 0.316 (p < 0.001) | ✓ p. 11 |
| main | separations or layoffs: employee retention | IT professionals in Chennai, India | indirect effect of AI Training & Development through employee engagement | increase | 0.306 (p < 0.001) | ✓ p. 11 |
| main | separations or layoffs: employee retention | IT professionals in Chennai, India | indirect effect of AI Compensation & Benefits through employee engagement | increase | 0.223 (p = 0.002) | ✓ p. 11 |
| main | separations or layoffs: employee retention | IT professionals in Chennai, India | indirect effect of AI Performance Appraisal through employee engagement | no clear change | -0.003 (p = 0.954) | ✓ p. 11 |
| main | separations or layoffs: Employee Retention (EMP_RET) | IT professionals in Chennai, India | direct association with AI-Reduced Workload | increase | 0.322 (p < 0.001) | ✓ p. 11 |
| main | separations or layoffs: Employee Retention (EMP_RET) | IT professionals in Chennai, India | association with Employee Engagement | increase | 0.612 (p < 0.001) | ✓ p. 11 |

## Employer activity in public television in the age of automation: employer branding, recruitment channels, selection processes, skills and pr

`148f44a9bd99` · judge 0.1 · journal article · fits: **yes** — The paper relies on qualitative descriptive data of job postings from 10 broadcasters without formal quantitative estimation.

- **AI variable:** ai skill demand (generative ai): Job postings and required skills in public broadcaster portals ✓
- **Design:** descriptive.  ✓
- **Data:** online vacancies, survey: Job portals of 10 European public broadcasters; Interviews with directors of innovation and technology ✓
- **Unit, place, time:** firm; Germany, United Kingdom, France, Italy, Portugal, Spain, Sweden, Belgium, Finland; 2022 to 2023; 10 units, 0 observations
- **Agree across the two readings:** ai_scope, exposure_kind, design, unit, document_type, countries, period_start_year, period_end_year, n_units (not: data_kinds)
- **Findings:** 3 in the first reading, 3 in the second

| | Outcome | For whom | Compared with | Found | Estimate | |
|---|---|---|---|---|---|---|
| main | hiring or vacancies: publicación de ofertas de componente digital frente a puesto | Puestos ofertados en radiotelevisiones públicas europeas | Ofertas de puestos de componente digital comparado con puestos tradicionales | not a comparison |  | ✓ p. 5 |
| main | skill demand: demanda de especialistas en aprendizaje automático o intelig | Puestos tecnológicos en radiotelevisiones públicas europeas | Demanda de funciones tecnológicas generales frente a IA | not a comparison |  | ✗ p. 5 |
| main | skill demand: habilidades técnicas e interpersonales demandadas | Candidatos a ofertas de empleo en radiotelevisiones públicas | Relevancia de la adaptabilidad y polivalencia | not a comparison |  | ✓ p. 5 |

