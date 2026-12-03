# T3 scope review: what the labour-market dashboard leaves out

Decisions of 3 December 2026, on the 142 primary empirical GenAI papers of the T3 first-pass enrichment. The rule and the categories are defined in `t3_v3_extraction_spec.md` (Section 6, `ai_role`). The records stay in `labeling/t3/`; only the dashboard (`scripts/dashboard/build_labor_market_data.py`) leaves them out.

**The rule.** The labour-market dashboard shows a study only when AI changes the work itself (exposure, adoption or use in jobs, a tool released to do work, demand for AI skills) and at least one finding is a labour-market quantity (employment, hiring, postings, wages, hours, separations, transitions). Studies of individuals with 200 people or fewer are left out, as in T1.

**Where it is recorded.** Hand decisions: `labeling/t3/genai_review.csv` (category, route, reason). The agent pass that proposed them: `labeling/t3/genai_ai_role.csv` (`ai_role` and `primary_data_source` for all 138 papers, model-coded from the `v2` quotes, not checked by a person). The sample-size rule is applied in the build script.

**Result.** 30 papers left out; the dashboard shows 112 studies and 441 main findings.

## AI used by job seekers (applicant side) — routed to T1 (2)

- `014947e6edf3` Signaling in the Age of AI: Evidence from Cover Letters — Signaling in the Age of AI: job seekers use an AI bid writer for their applications; a work-output effect on the applicant side, closer to T1.
- `14fe638bd40a` When are Biomedical Postdocs Ready for the Faculty Job Market? A Mixed-Methods Analysis of Metrics and Resilience Among Faculty Job Seekers — Biomedical postdocs and the faculty job market: applicants use AI in their job search; outcome is offers (also n = 25).

## AI used in the work, no labour-market outcome — routed to T1 (to check: several are not experiments and may fail T1's design criterion) (9)

- `136e1063adb4` SkillMORTEX: An Innovation Ecosystem for Monitoring Digital Skill Dynamics Using Stack Overflow Data — Outcomes are Stack Overflow question activity by skill, not employment, postings or wages.
- `5f67b0577a83` Relationships between ChatGPT use with self-directed learning and critical thinking among school and university nurses in Taiwan — Outcomes are critical thinking, self-directed learning and ChatGPT use among nurses.
- `659b6250120d` Job Evolution and Automation Impact on labour Markets — AI-usage findings are descriptive; the only labour finding relates BLS projected growth to Frey-Osborne automation risk, not to AI usage.
- `6927df2b9d3e` From AI Drag to AI Boost: A Preceptorship Framework for Developing Software Engineering Expertise in the Agentic Era — From AI Drag to AI Boost: one firm's AI-assisted onboarding of new developers; outcomes are time to competency and programme retention.
- `b9865728cabb` From AI Exposure to Training Access: Evidence from U.S. Workforce Boards — Outcomes are training participation and AI-training shares, not labour-market quantities.
- `c975b58533f8` Spatial Sorting and the Geography of Innovation — Structural model outcomes are innovation shares and concentration, not employment or wages.
- `cb7b527d64f0` The impact of generative AI on information processing: Evidence from the ban of ChatGPT in Italy — ChatGPT ban affects analyst output, forecast accuracy and stock returns; no labour-market quantity.
- `f5060ba1544c` AI Agents and Higher-Order Work — Outcomes are coding output and quality (merges, reverts) only.
- `f5b28abacd26` From fear to adaptation: The dynamic impact of AI on worker behavior and technological well-being — AI measure is worry about replacement; outcomes are digital-tool use and well-being, not labour-market quantities.

## Adoption or use rates only — kept in the T3 records, not shown on the dashboard; belongs with T2 (13)

- `1061a078f17a` The AI Skills Shift: Mapping Skill Obsolescence, Emergence, and Transition Pathways in the LLM Era — Outcomes are LLM benchmark skill scores and AEI usage shares; no labour-market quantity.
- `16f5555fbfc7` Beyond Exposure: Predicting AI Adoption Based on Comparative Advantage — All findings are AI adoption rates from the DiWaBe worker survey.
- `2677c15f8df6` Automation and the Future of Tech Careers in Canada — ICT worker survey reports only adoption, task automation and productivity perceptions.
- `273e41fe8beb` Exploring gender disparities in AI use among European youth — Only AI-use rates by gender among youth.
- `31da6005be0c` Good Work Design and AI Adoption - Action Research in Eight Cross-Sector Case Studies — Case studies report time savings, AI use and training only.
- `39a961979f2f` Generative AI and the Reconfiguration of STEM Practice: Comparing Student and Employer Perspectives — Student and SME-employee surveys of AI use and perceptions only.
- `3ad02bf15d58` Effects of AI on Software Development — Developer survey reports only usage and perceived productivity.
- `3da93576d512` Integration Of Generative Artificial Intelligence (AI) Technologies in Educational Settings Through the Lens of Educator Perspectives — Educator survey of AI awareness, use and attitudes only.
- `94f43b99c124` Generative artificial intelligence adoption and the future of the primary care profession: an online survey of UK general practitioners’ experiences and opinions — GP survey of GenAI use, workload perceptions and attitudes only.
- `a71f0ae5f061` The Organizational Transmission of AI: The Role of Managers on AI Adoption and Impact — Outcomes are AI use frequency, engagement, burnout and perceived productivity.
- `b0b3e76d8b16` Four Years of GenAI: How Educators and Industry Adapted Their Assessment Strategies — Small surveys of educators and hiring professionals on GenAI use, assessment changes and perceived skill gaps; no labour-market quantity.
- `d5b2d4cbeff1` AI and the Transformation of Occupational Tasks in the United States: Implications for Green Jobs, Task Clustering, and Central Bank Policy — All findings are descriptive AI-usage shares from Claude conversations.
- `f645db5e5a42` The Frontline Exposure Gap: Evidence on AI Adoption in Retail and Service Occupations from Task-Level Usage Data — Outcomes are AI usage representation and observed exposure; OEWS employment only used as weights.

## AI used by the employer in hiring or HR — excluded (2)

- `5995324b127c` Digital transformation in human resources management and its impact on recruitment processes — Digital transformation in HR management: descriptive case study of AI inside HR (Ukraine, Nestle); no labour-market outcome for exposed workers.
- `c4c607a8514d` Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews — Voice AI in Firms: an employer uses AI as job interviewer; outcomes measure the tool as a recruiter, not AI's effect on labour demand.

## Treatment is not AI used in work — excluded (1)

- `716a36cbfd68` The Efficiency Costs of Information Assurance in AI-Enabled Labor Markets: Evidence from LinkedIn's Policy Changes — LinkedIn data-policy change: the treatment restricts use of member data to train LinkedIn's AI; outcomes are platform matching, not AI used in work.

## Small descriptive sample — excluded (1)

- `86310dbe816a` From Double to Triple Burden: Gender Stratification in the Latin American Data Annotation Gig Economy — Latin American data-annotation gig work: descriptive survey of 30 people; AI is the product annotated, not a tool changing the work.

## Sample-size rule (200 individuals or fewer, as T1's E17) — excluded in code (2)

- `46a61c0484a4` Impact of AI Tools on the Productivity and Economic Development of Migrants in Bangalore — Study of 100 individuals (rule: 200 or fewer, as T1's E17_small_sample).
- `7e1e08cd9e4c` Workforce Impact of AI-Based Automation in Media — Study of 128 individuals (rule: 200 or fewer, as T1's E17_small_sample).

## Open points

- **Applicant-side AI** is a strand of its own (AI used to search and apply for jobs). If T1 does not take these papers, decide whether T3 shows them separately.
- **T1 routing** is a suggestion: send the nine `no_labour_market_outcome` papers to T1 screening; those without a comparison design (surveys, structural models) will fail T1's design criterion.
- **Sample-size rule** is new for T3. It caught two papers coded as production technology: *Impact of AI Tools on … Migrants* (Bangalore, n = 100) and *Workforce Impact of AI-Based Automation in Media* (n = 128).
- **Freelancing and seniority.** Only Winners and losers (Teutloff et al.) splits by the platform's experience tier (novice). Nine other freelancing findings split by prior earnings or ratings, which is skill or success, not career stage; they are not shown as entry-level vs. senior. Four papers mention tiers or skill levels without a result in the `v2` quotes and go to the full-text `v3` run: `a533279894d0`, `d4c871c0b545`, `91d34aa18ba3`, `8161a65c81e0`.
- **Also noticed:** `204655ba5d96` and `d3667fda83a6` look like duplicates; BLS OEWS is coded as a firm survey in some records and as public admin data in others.
