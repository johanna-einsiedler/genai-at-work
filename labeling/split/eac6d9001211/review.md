# Split extraction, a trial — Not Faster, but Better: Generative AI and Teacher Skill in Peru (eac6d9001211)

Four passes run 2026-11-18 00:48 with gemini-3.1-pro-preview, prompt version 810861b1ac+afbb8492d2; 354,422 input and 286,143 output tokens, about $4.14. ✓ = the quote was found on its page (✗ not found). The abstract was withheld.

## a. What the paper estimates

### Tasks

| id | name | description | sample | quote |
|---|---|---|---|---|
| T1 | AI adoption and usage | Teachers' take-up of training and use of the Microsoft Copilot platform over the school year. | Sixth-grade public school teachers in Metropolitan Lima | p. 4 ✓ “We track all teachers for eight months through administrative platform data and a blind-graded endline survey” |
| T2 | Time allocation on professional tasks | Self-reported engagement in and time spent on seven core professional teaching activities. | Sixth-grade public school teachers in Metropolitan Lima | p. 4 ✓ “Across seven core professional tasks—lesson planning, differentiating materials, designing assessments, grading, collaborative work, administrative tasks, and parent communication—treated teachers saved no time” |
| T3 | Beliefs about AI equity | Teachers self-reported their beliefs regarding AI's impact on equity and their willingness to pay for it. | Sixth-grade public school teachers in Metropolitan Lima | p. 10 ✓ “we assess teachers’ beliefs about equity, including which groups of teachers benefit most from AI use and their willingness to pay.” |
| T4 | Endline survey prompt skills test | Teachers completed a post-test assessing their prompt generation and evaluation skills without AI assistance. This was measured afterwards without the AI in use, so no outcomes or estimands are listed for these measures. | Sixth-grade public school teachers in Metropolitan Lima | p. 9 ✓ “In the survey, teachers were asked to complete a set of tasks designed to capture both prompt generation and evaluation skills.” |

### Arms

| id | tasks | reference | control type | label | got | sample | n | n printed in | quote |
|---|---|---|---|---|---|---|---|---|---|
| C | T1, T2, T3 | yes | no_ai_concurrent | Control | No intervention, but retained access to publicly available AI tools. | Sixth-grade public school teachers | 609 | p. 4 ✓ “Control schools (194 schools, 609 teachers) received no intervention” | p. 4 ✓ “Control schools (194 schools, 609 teachers) received no intervention but retained access to publicly available AI tools.” |
| C2 | T1, T2, T3 | yes | other_ai | Peer message (reference) | WhatsApp follow-up messages sent by a peer teacher. | Sixth-grade public school teachers assigned to peer messages |  |  | p. 6 ✓ “In the peer networks arm, messages were sent by a teacher selected based on their participation” |
| C3 | T1, T2, T3 | yes | other_ai | Non-TaRL message (reference) | WhatsApp follow-up messages with general AI-use support without TaRL emphasis. | Sixth-grade public school teachers assigned to non-TaRL messages |  |  | p. 6 ✓ “messages that either focused on general instructional support” |
| T1 | T1, T2, T3 |  |  | Main Treatment | One-day, in-person training, a Microsoft Copilot license, and eight months of WhatsApp-based follow-up. | Sixth-grade public school teachers | 660 | p. 4 ✓ “Treatment schools (196 schools, 660 teachers) received a one-day, in-person training” | p. 4 ✓ “Treatment schools (196 schools, 660 teachers) received a one-day, in-person training... along with a Microsoft Copilot license” |
| T2 | T1, T2, T3 |  |  | Peer message | WhatsApp follow-up messages sent by a peer teacher. | Sixth-grade public school teachers assigned to peer messages |  |  | p. 6 ✓ “In the peer networks arm, messages were sent by a teacher selected based on their participation” |
| T3 | T1, T2, T3 |  |  | Authority message | WhatsApp follow-up messages sent by an education specialist. | Sixth-grade public school teachers assigned to authority messages |  |  | p. 6 ✓ “In the authority arm, messages were sent by an education specialist from the Office of Pedagogical Management” |
| T4 | T1, T2, T3 |  |  | Non-TaRL message | WhatsApp follow-up messages with general AI-use support without TaRL emphasis. | Sixth-grade public school teachers assigned to non-TaRL messages |  |  | p. 6 ✓ “messages that either focused on general instructional support” |
| T5 | T1, T2, T3 |  |  | TaRL message | WhatsApp follow-up messages emphasizing teaching at the right level. | Sixth-grade public school teachers assigned to TaRL messages |  |  | p. 6 ✓ “or emphasized teaching at the right level (TaRL) practices” |

### Outcomes

| id | measure | unit | better | class | kind | finding type | measured on | how measured | quote |
|---|---|---|---|---|---|---|---|---|---|
| o1 | Attended training | probability | up | behaviour |  | adoption_usage | worker | attendance records | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o2 | Active user | probability | up | behaviour |  | adoption_usage | worker | administrative platform data | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o3 | Active weeks | weeks | up | behaviour |  | adoption_usage | worker | administrative platform data | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o4 | Responded endline | probability | up | behaviour |  | other | worker | survey completion records | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o5 | Copilot most used AI | probability | up | behaviour |  | adoption_usage | worker | self-report in endline survey | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o6 | Tasks Index | standard deviations | up | behaviour |  | adoption_usage | worker | self-report in endline survey | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o7 | Personal >= Prof | probability | down | behaviour |  | adoption_usage | worker | self-report in endline survey | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| o8 | Reported performing Lesson Plan | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o9 | Reported performing Diff. Materials | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o10 | Reported performing Design Evaluation | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o11 | Reported performing Grading | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o12 | Reported performing Collab Work | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o13 | Reported performing Admin Work | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o14 | Reported performing Comm w/ Parents | probability | neutral | behaviour |  | other | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o15 | Time spent on Lesson Plan | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o16 | Time spent on Diff. Materials | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o17 | Time spent on Design Evaluation | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o18 | Time spent on Grading | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o19 | Time spent on Collab Work | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o20 | Time spent on Admin Work | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o21 | Time spent on Comm w/ Parents | minutes | down | performance | duration | productivity_time | worker | self-report in endline survey | p. 19 ✓ “TABLE 3: Time Allocation” |
| o37 | Benefits Particular Group | probability | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |
| o38 | Benefits Everyone | probability | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |
| o39 | Reduce Disparities | probability | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |
| o40 | Would not Pay | probability | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |
| o41 | Would Pay Market Price Or More | probability | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |
| o42 | Price Bracket | bracket | neutral | subjective |  | secondary_outcome | worker | endline survey | p. 26 ✓ “TABLE A6: Equity” |

### Estimands

| id | task | arm vs ref | outcome | subgroup | horizon | contrast | estimand type | exhibits | statement | quote |
|---|---|---|---|---|---|---|---|---|---|---|
| e1 | T1 | T1 vs C | o1 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e2 | T1 | T2 vs C | o1 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e3 | T1 | T3 vs C | o1 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e4 | T1 | T3 vs C2 | o1 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e5 | T1 | T4 vs C | o1 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e6 | T1 | T5 vs C | o1 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e7 | T1 | T5 vs C3 | o1 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o1, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e8 | T1 | T1 vs C | o2 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e9 | T1 | T2 vs C | o2 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e10 | T1 | T3 vs C | o2 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e11 | T1 | T3 vs C2 | o2 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e12 | T1 | T4 vs C | o2 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e13 | T1 | T5 vs C | o2 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e14 | T1 | T5 vs C3 | o2 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o2, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e15 | T1 | T1 vs C | o3 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e16 | T1 | T2 vs C | o3 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e17 | T1 | T3 vs C | o3 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e18 | T1 | T3 vs C2 | o3 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e19 | T1 | T4 vs C | o3 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e20 | T1 | T5 vs C | o3 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e21 | T1 | T5 vs C3 | o3 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o3, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e22 | T1 | T1 vs C | o4 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e23 | T1 | T2 vs C | o4 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e24 | T1 | T3 vs C | o4 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e25 | T1 | T3 vs C2 | o4 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e26 | T1 | T4 vs C | o4 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e27 | T1 | T5 vs C | o4 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e28 | T1 | T5 vs C3 | o4 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o4, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e29 | T1 | T1 vs C | o5 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e30 | T1 | T2 vs C | o5 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e31 | T1 | T3 vs C | o5 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e32 | T1 | T3 vs C2 | o5 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e33 | T1 | T4 vs C | o5 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e34 | T1 | T5 vs C | o5 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e35 | T1 | T5 vs C3 | o5 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o5, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e36 | T1 | T1 vs C | o6 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e37 | T1 | T2 vs C | o6 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e38 | T1 | T3 vs C | o6 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e39 | T1 | T3 vs C2 | o6 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e40 | T1 | T4 vs C | o6 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e41 | T1 | T5 vs C | o6 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e42 | T1 | T5 vs C3 | o6 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o6, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e43 | T1 | T1 vs C | o7 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T versus C on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e44 | T1 | T2 vs C | o7 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_peer versus C on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e45 | T1 | T3 vs C | o7 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_auth versus C on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e46 | T1 | T3 vs C2 | o7 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_auth versus C_peer on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e47 | T1 | T4 vs C | o7 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_notarl versus C on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e48 | T1 | T5 vs C | o7 | full sample |  | ai_vs_no_ai |  | TABLE 2 | In t1, T_tarl versus C on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e49 | T1 | T5 vs C3 | o7 | full sample |  | ai_variant |  | TABLE 2 | In t1, T_tarl versus C_notarl on o7, for full sample. | p. 19 ✓ “TABLE 2: First Stage: Take-up of AI Training Program” |
| e50 | T2 | T1 vs C | o8 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o8, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e51 | T2 | T2 vs C | o8 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e52 | T2 | T3 vs C | o8 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e53 | T2 | T3 vs C2 | o8 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e54 | T2 | T4 vs C | o8 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e55 | T2 | T5 vs C | o8 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e56 | T2 | T5 vs C3 | o8 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o8, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e57 | T2 | T1 vs C | o9 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o9, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e58 | T2 | T2 vs C | o9 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e59 | T2 | T3 vs C | o9 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e60 | T2 | T3 vs C2 | o9 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e61 | T2 | T4 vs C | o9 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e62 | T2 | T5 vs C | o9 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e63 | T2 | T5 vs C3 | o9 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o9, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e64 | T2 | T1 vs C | o10 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o10, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e65 | T2 | T2 vs C | o10 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e66 | T2 | T3 vs C | o10 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e67 | T2 | T3 vs C2 | o10 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e68 | T2 | T4 vs C | o10 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e69 | T2 | T5 vs C | o10 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e70 | T2 | T5 vs C3 | o10 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o10, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e71 | T2 | T1 vs C | o11 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o11, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e72 | T2 | T2 vs C | o11 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e73 | T2 | T3 vs C | o11 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e74 | T2 | T3 vs C2 | o11 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e75 | T2 | T4 vs C | o11 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e76 | T2 | T5 vs C | o11 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e77 | T2 | T5 vs C3 | o11 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o11, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e78 | T2 | T1 vs C | o12 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o12, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e79 | T2 | T2 vs C | o12 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e80 | T2 | T3 vs C | o12 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e81 | T2 | T3 vs C2 | o12 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e82 | T2 | T4 vs C | o12 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e83 | T2 | T5 vs C | o12 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e84 | T2 | T5 vs C3 | o12 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o12, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e85 | T2 | T1 vs C | o13 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o13, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e86 | T2 | T2 vs C | o13 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e87 | T2 | T3 vs C | o13 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e88 | T2 | T3 vs C2 | o13 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e89 | T2 | T4 vs C | o13 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e90 | T2 | T5 vs C | o13 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e91 | T2 | T5 vs C3 | o13 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o13, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e92 | T2 | T1 vs C | o14 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o14, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e93 | T2 | T2 vs C | o14 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e94 | T2 | T3 vs C | o14 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e95 | T2 | T3 vs C2 | o14 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e96 | T2 | T4 vs C | o14 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e97 | T2 | T5 vs C | o14 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e98 | T2 | T5 vs C3 | o14 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o14, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e99 | T2 | T1 vs C | o15 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o15, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e100 | T2 | T2 vs C | o15 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e101 | T2 | T3 vs C | o15 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e102 | T2 | T3 vs C2 | o15 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e103 | T2 | T4 vs C | o15 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e104 | T2 | T5 vs C | o15 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e105 | T2 | T5 vs C3 | o15 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o15, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e106 | T2 | T1 vs C | o16 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o16, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e107 | T2 | T2 vs C | o16 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e108 | T2 | T3 vs C | o16 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e109 | T2 | T3 vs C2 | o16 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e110 | T2 | T4 vs C | o16 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e111 | T2 | T5 vs C | o16 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e112 | T2 | T5 vs C3 | o16 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o16, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e113 | T2 | T1 vs C | o17 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o17, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e114 | T2 | T2 vs C | o17 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e115 | T2 | T3 vs C | o17 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e116 | T2 | T3 vs C2 | o17 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e117 | T2 | T4 vs C | o17 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e118 | T2 | T5 vs C | o17 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e119 | T2 | T5 vs C3 | o17 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o17, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e120 | T2 | T1 vs C | o18 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o18, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e121 | T2 | T2 vs C | o18 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e122 | T2 | T3 vs C | o18 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e123 | T2 | T3 vs C2 | o18 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e124 | T2 | T4 vs C | o18 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e125 | T2 | T5 vs C | o18 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e126 | T2 | T5 vs C3 | o18 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o18, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e127 | T2 | T1 vs C | o19 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o19, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e128 | T2 | T2 vs C | o19 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e129 | T2 | T3 vs C | o19 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e130 | T2 | T3 vs C2 | o19 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e131 | T2 | T4 vs C | o19 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e132 | T2 | T5 vs C | o19 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e133 | T2 | T5 vs C3 | o19 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o19, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e134 | T2 | T1 vs C | o20 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o20, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e135 | T2 | T2 vs C | o20 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e136 | T2 | T3 vs C | o20 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e137 | T2 | T3 vs C2 | o20 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e138 | T2 | T4 vs C | o20 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e139 | T2 | T5 vs C | o20 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e140 | T2 | T5 vs C3 | o20 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o20, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e141 | T2 | T1 vs C | o21 | full sample |  | ai_vs_no_ai |  | TABLE 3 | In t2, T versus C on o21, for full sample. | p. 19 ✓ “TABLE 3: Time Allocation” |
| e142 | T2 | T2 vs C | o21 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_peer versus C on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e143 | T2 | T3 vs C | o21 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_auth versus C on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e144 | T2 | T3 vs C2 | o21 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_auth versus C_peer on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e145 | T2 | T4 vs C | o21 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_notarl versus C on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e146 | T2 | T5 vs C | o21 | full sample |  | ai_vs_no_ai |  | TABLE A3 | In t2, T_tarl versus C on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e147 | T2 | T5 vs C3 | o21 | full sample |  | ai_variant |  | TABLE A3 | In t2, T_tarl versus C_notarl on o21, for full sample. | p. 23 ✓ “TABLE A3: Time Allocation by Cross-Randomized Treatment Arms” |
| e148 | T3 | T1 vs C | o37 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e149 | T3 | T2 vs C | o37 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e150 | T3 | T3 vs C | o37 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e151 | T3 | T3 vs C2 | o37 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e152 | T3 | T4 vs C | o37 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e153 | T3 | T5 vs C | o37 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e154 | T3 | T5 vs C3 | o37 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o37, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e155 | T3 | T1 vs C | o38 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e156 | T3 | T2 vs C | o38 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e157 | T3 | T3 vs C | o38 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e158 | T3 | T3 vs C2 | o38 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e159 | T3 | T4 vs C | o38 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e160 | T3 | T5 vs C | o38 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e161 | T3 | T5 vs C3 | o38 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o38, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e162 | T3 | T1 vs C | o39 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e163 | T3 | T2 vs C | o39 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e164 | T3 | T3 vs C | o39 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e165 | T3 | T3 vs C2 | o39 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e166 | T3 | T4 vs C | o39 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e167 | T3 | T5 vs C | o39 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e168 | T3 | T5 vs C3 | o39 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o39, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e169 | T3 | T1 vs C | o40 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e170 | T3 | T2 vs C | o40 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e171 | T3 | T3 vs C | o40 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e172 | T3 | T3 vs C2 | o40 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e173 | T3 | T4 vs C | o40 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e174 | T3 | T5 vs C | o40 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e175 | T3 | T5 vs C3 | o40 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o40, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e176 | T3 | T1 vs C | o41 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e177 | T3 | T2 vs C | o41 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e178 | T3 | T3 vs C | o41 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e179 | T3 | T3 vs C2 | o41 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e180 | T3 | T4 vs C | o41 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e181 | T3 | T5 vs C | o41 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e182 | T3 | T5 vs C3 | o41 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o41, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e183 | T3 | T1 vs C | o42 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T versus C on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e184 | T3 | T2 vs C | o42 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_peer versus C on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e185 | T3 | T3 vs C | o42 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_auth versus C on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e186 | T3 | T3 vs C2 | o42 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_auth versus C_peer on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e187 | T3 | T4 vs C | o42 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_notarl versus C on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e188 | T3 | T5 vs C | o42 | full sample |  | ai_vs_no_ai |  | TABLE A6 | In t3, T_tarl versus C on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |
| e189 | T3 | T5 vs C3 | o42 | full sample |  | ai_variant |  | TABLE A6 | In t3, T_tarl versus C_notarl on o42, for full sample. | p. 26 ✓ “TABLE A6: Equity” |

## b. The exhibits as printed

### TABLE 1 (p. 18) — Descriptive Statistics and Balance

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | Treatment Mean (2) | Difference (3) | Complier Mean (4) |
|---|---|---|---|---|
| Age | 52.227 | 52.327 | 0.053 | 52.143 |
| Age (SE) | [0.407] | [0.362] | (0.562) | (0.593) |
| Gender | 0.802 | 0.792 | -0.012 | 0.809 |
| Gender (SE) | [0.017] | [0.016] | (0.023) | (0.026) |
| Has university degree | 0.785 | 0.746 | -0.036 | 0.778 |
| Has university degree (SE) | [0.019] | [0.019] | (0.026) | (0.028) |
| Teaching experience (years) | 24.115 | 24.334 | 0.135 | 23.980 |
| Teaching experience (years) (SE) | [0.490] | [0.418] | (0.675) | (0.664) |
| Teach. exp. current school (years) | 12.930 | 12.896 | -0.036 | 11.873 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.507] | (0.796) | (0.861) |
| 6th grade teach. exp. (years) | 6.198 | 6.395 | 0.183 | 6.241 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.300] | (0.438) | (0.481) |
| No additional employment | 0.771 | 0.755 | -0.015 | 0.729 |
| No additional employment (SE) | [0.019] | [0.019] | (0.028) | (0.032) |
| Responded to endline | 0.470 | 0.486 | 0.021 | 0.502 |
| Responded to endline (SE) | [0.020] | [0.019] | (0.032) | (0.042) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | Treatment Mean (2) | Difference (3) |
|---|---|---|---|
| Total students | 91.402 | 90.224 | -1.288 |
| Total students (SE) | [3.201] | [3.183] | (4.442) |
| Total classes | 3.082 | 3.092 | 0.011 |
| Total classes (SE) | [0.098] | [0.100] | (0.141) |
| Network size | 5.593 | 5.556 | -0.041 |
| Network size (SE) | [0.153] | [0.153] | (0.212) |
| Mean math score | 0.127 | 0.132 | 0.007 |
| Mean math score (SE) | [0.031] | [0.034] | (0.045) |
| Mean language score | 0.142 | 0.103 | -0.037 |
| Mean language score (SE) | [0.029] | [0.038] | (0.046) |
| Share of tech devices | 0.614 | 0.624 | 0.011 |
| Share of tech devices (SE) | [0.016] | [0.016] | (0.022) |

*Notes:* Notes: Difference column reports coefficients from regressions of each variable on treatment indicator with strata fixed effects, clustering at school level. Complier mean (Panel A only) from instrumental variable regression on the interaction of each covariate with compliance regressed on compliance, which in turn uses treatment as instrument.

### TABLE 2 (p. 19) — First Stage: Take-up of AI Training Program

Cells found on the page: 60/60 (table_cells).

**Panel A. Main treatment effect**

**A. Main treatment effect**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Treatment | 0.488*** | 0.204*** | 3.154*** | 0.019 | 0.293*** | 0.214** | -0.172*** |
| Treatment (SE) | (0.035) | (0.021) | (0.341) | (0.031) | (0.035) | (0.096) | (0.049) |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

**Panel B. Authority cross-randomization**

**B. Authority cross-randomization**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | 0.497*** | 0.164*** | 2.427*** | -0.011 | 0.254*** | 0.267** | -0.116* |
| Peers effect (SE) | (0.047) | (0.027) | (0.424) | (0.040) | (0.047) | (0.128) | (0.062) |
| Authority effect | 0.514*** | 0.265*** | 4.234*** | -0.008 | 0.368*** | 0.205* | -0.173*** |
| Authority effect (SE) | (0.042) | (0.031) | (0.517) | (0.040) | (0.047) | (0.109) | (0.058) |
| p-value Auth−Peers | 0.759 | 0.011 | 0.005 | 0.954 | 0.049 | 0.623 | 0.397 |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

**Panel C. TaRL cross-randomization**

**C. TaRL cross-randomization**
|  | Attended training (1) | Active user (2) | Active weeks (3) | Responded endline (4) | Copilot most used AI (5) | Tasks Index (6) | Personal ≥ Prof (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | 0.497*** | 0.209*** | 3.368*** | -0.032 | 0.349*** | 0.254** | -0.123* |
| Non-TaRL effect (SE) | (0.045) | (0.028) | (0.457) | (0.039) | (0.045) | (0.117) | (0.064) |
| TaRL effect | 0.513*** | 0.220*** | 3.303*** | 0.012 | 0.286*** | 0.217* | -0.164*** |
| TaRL effect (SE) | (0.045) | (0.030) | (0.507) | (0.040) | (0.049) | (0.119) | (0.057) |
| p-value TaRL−No-TaRL | 0.779 | 0.776 | 0.923 | 0.343 | 0.290 | 0.769 | 0.550 |
| Control mean | 0.128 | 0.028 | 0.337 | 0.470 | 0.096 | -0.000 | 0.619 |
| N | 1,269 | 1,269 | 1,269 | 1,269 | 531 | 531 | 448 |

*Notes:* Notes: All panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators and strata fixed effects, clustering at school level. Columns (5)–(7) additionally control for whether teachers responded to the endline survey online. Panel A reports the main treatment effect. Panel B reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference from a lincom test. Panel C reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 3 (p. 19) — Time Allocation

Cells found on the page: 56/56 (table_cells).

**Panel A. Reported last time activity was performed, endline**

**A. Reported last time activity was performed, endline**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Treatment | -0.004 | -0.069** | -0.024 | -0.017 | -0.023 | -0.046 | -0.018 |
| Treatment (SE) | ( 0.032) | ( 0.034) | ( 0.034) | ( 0.038) | ( 0.036) | ( 0.041) | ( 0.033) |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel B. Time it took to perform last time they did, in minutes**

**B. Time it took to perform last time they did, in minutes**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Treatment | 1.653 | -4.385 | -1.737 | 0.541 | 4.738 | -7.668 | 2.914 |
| Treatment (SE) | ( 6.237) | ( 5.211) | ( 5.371) | ( 7.593) | ( 7.166) | ( 6.641) | ( 4.466) |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

*Notes:* Notes: Both panels report effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects for whether teachers who responded to endline reported a time in minutes for the activity. Panel B reports treatment effects for time reported, considering zero for teachers who did not report a time; * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 4 (p. 20) — Prompt Quality

Cells found on the page: 40/40 (table_cells).

**Panel A. Training-based rubric**

**A. Training-based rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment | 0.293*** | 0.248*** | 0.253*** | 0.358*** | 0.314*** |
| Treatment (SE) | ( 0.071) | ( 0.073) | ( 0.063) | ( 0.078) | ( 0.083) |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric**

**B. General rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment | 0.375*** | 0.179** | 0.331*** | 0.502*** | 0.486*** |
| Treatment (SE) | ( 0.086) | ( 0.077) | ( 0.082) | ( 0.102) | ( 0.102) |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects for a prompt rubric based on the program’s training materials, where the measures are: (1) how well teacher specifies a who, (2) how well teacher specifies a what, (3) how well teacher specifies a how, and (4) how well teacher connects to peruvian national curriculum components. Panel B reports effects for a general rubric, not designed based-off the training materials, where the measures are: (1) clarity, (2) specificity, (3) context, and (4) well-specified components; * p<0.10, ** p<0.05, *** p<0.01.

### TABLE 5 (p. 20) — Prompt Scenarios

Cells found on the page: 20/20 (table_cells).

|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Treatment | 0.094** | -0.099** | -0.067*** | 0.059 | 0.007 |
| Treatment (SE) | ( 0.039) | ( 0.047) | ( 0.025) | ( 0.044) | ( 0.046) |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

*Notes:* Notes: Table reports effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level; * p<0.10, ** p<0.05, *** p<0.01

### TABLE A1 (p. 21) — Balance: Authority Cross-Randomization

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | T1: Peer Mean (2) | T2: Authority Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Age | 52.227 | 52.476 | 52.174 | 0.193 | -0.175 | -0.358 |
| Age (SE) | [0.407] | [0.507] | [0.519] | (0.675) | (0.662) | (0.705) |
| Gender | 0.802 | 0.802 | 0.781 | 0.000 | -0.025 | -0.022 |
| Gender (SE) | [0.017] | [0.023] | [0.024] | (0.026) | (0.029) | (0.032) |
| Has university degree | 0.785 | 0.730 | 0.762 | -0.052 | -0.024 | 0.046 |
| Has university degree (SE) | [0.019] | [0.027] | [0.026] | (0.032) | (0.033) | (0.037) |
| Teaching experience (years) | 24.115 | 24.661 | 23.996 | 0.453 | -0.267 | -0.781 |
| Teaching experience (years) (SE) | [0.490] | [0.590] | [0.591] | (0.822) | (0.775) | (0.855) |
| Teach. exp. current school (years) | 12.930 | 13.438 | 12.336 | 0.352 | -0.481 | -0.963 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.708] | [0.727] | (0.930) | (0.967) | (1.003) |
| 6th grade teach. exp. (years) | 6.198 | 6.263 | 6.532 | -0.059 | 0.396 | 0.326 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.390] | [0.458] | (0.509) | (0.542) | (0.565) |
| No additional employment | 0.771 | 0.741 | 0.770 | -0.029 | 0.001 | 0.017 |
| No additional employment (SE) | [0.019] | [0.027] | [0.026] | (0.035) | (0.033) | (0.040) |
| Responded to endline | 0.495 | 0.451 | 0.473 | -0.033 | -0.016 | 0.016 |
| Responded to endline (SE) | [0.020] | [0.028] | [0.028] | (0.040) | (0.040) | (0.046) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | T1: Peer Mean (2) | T2: Authority Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Total students | 90.804 | 93.978 | 87.816 | 2.260 | -3.217 | -5.742 |
| Total students (SE) | [3.149] | [4.920] | [4.245] | (5.583) | (5.298) | (6.547) |
| Total classes | 3.070 | 3.194 | 3.020 | 0.111 | -0.056 | -0.176 |
| Total classes (SE) | [0.097] | [0.157] | [0.132] | (0.180) | (0.166) | (0.207) |
| Network size | 5.598 | 5.645 | 5.459 | 0.031 | -0.158 | -0.172 |
| Network size (SE) | [0.150] | [0.223] | [0.218] | (0.270) | (0.260) | (0.314) |
| Mean math score | 0.121 | 0.139 | 0.140 | 0.012 | 0.026 | 0.008 |
| Mean math score (SE) | [0.031] | [0.043] | [0.050] | (0.052) | (0.056) | (0.065) |
| Mean language score | 0.135 | 0.111 | 0.110 | -0.027 | -0.023 | 0.008 |
| Mean language score (SE) | [0.029] | [0.045] | [0.060] | (0.052) | (0.062) | (0.072) |
| Share of tech devices | 0.615 | 0.642 | 0.606 | 0.030 | -0.008 | -0.036 |
| Share of tech devices (SE) | [0.016] | [0.021] | [0.023] | (0.026) | (0.027) | (0.030) |

*Notes:* Notes: Columns (4)–(6) report coefficients from regressions of each variable on group indicators with strata fixed effects, clustering at school level. T1 refers to the peer message treatment and T2 refers to the authority message treatment.

### TABLE A2 (p. 22) — Balance: TaRL Cross-Randomization

Cells found on the page: 60/60 (table_cells).

**Panel A. Teacher Characteristics**

**A. Teacher Characteristics**
|  | Control Mean (1) | T1: Non-TaRL Mean (2) | T2: TaRL Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Age | 52.227 | 52.182 | 52.461 | -0.205 | 0.288 | 0.367 |
| Age (SE) | [0.407] | [0.515] | [0.510] | (0.667) | (0.657) | (0.694) |
| Gender | 0.802 | 0.769 | 0.814 | -0.036 | 0.010 | 0.047 |
| Gender (SE) | [0.017] | [0.024] | [0.022] | (0.028) | (0.028) | (0.031) |
| Has university degree | 0.785 | 0.741 | 0.750 | -0.044 | -0.028 | 0.005 |
| Has university degree (SE) | [0.019] | [0.027] | [0.026] | (0.033) | (0.033) | (0.037) |
| Teaching experience (years) | 24.115 | 24.205 | 24.454 | -0.037 | 0.274 | 0.293 |
| Teaching experience (years) (SE) | [0.490] | [0.598] | [0.584] | (0.765) | (0.802) | (0.844) |
| Teach. exp. current school (years) | 12.930 | 13.131 | 12.679 | 0.221 | -0.349 | -0.551 |
| Teach. exp. current school (years) (SE) | [0.554] | [0.736] | [0.702] | (0.938) | (0.952) | (0.985) |
| 6th grade teach. exp. (years) | 6.198 | 6.201 | 6.575 | -0.117 | 0.420 | 0.516 |
| 6th grade teach. exp. (years) (SE) | [0.321] | [0.402] | [0.442] | (0.485) | (0.551) | (0.538) |
| No additional employment | 0.771 | 0.757 | 0.754 | -0.012 | -0.015 | 0.004 |
| No additional employment (SE) | [0.019] | [0.027] | [0.026] | (0.035) | (0.034) | (0.039) |
| Responded to endline | 0.495 | 0.440 | 0.483 | -0.047 | -0.007 | 0.047 |
| Responded to endline (SE) | [0.020] | [0.028] | [0.028] | (0.042) | (0.039) | (0.044) |

**Panel B. School Characteristics**

**B. School Characteristics**
|  | Control Mean (1) | T1: Non-TaRL Mean (2) | T2: TaRL Mean (3) | C vs T1 (4) | C vs T2 (5) | T1 vs T2 (6) |
|---|---|---|---|---|---|---|
| Total students | 90.804 | 88.404 | 93.155 | -2.795 | 1.845 | 5.075 |
| Total students (SE) | [3.149] | [4.460] | [4.695] | (5.466) | (5.590) | (6.702) |
| Total classes | 3.070 | 2.989 | 3.216 | -0.087 | 0.142 | 0.242 |
| Total classes (SE) | [0.097] | [0.135] | [0.152] | (0.170) | (0.180) | (0.212) |
| Network size | 5.598 | 5.383 | 5.711 | -0.229 | 0.081 | 0.315 |
| Network size (SE) | [0.150] | [0.225] | [0.215] | (0.269) | (0.256) | (0.317) |
| Mean math score | 0.121 | 0.121 | 0.157 | -0.005 | 0.039 | 0.052 |
| Mean math score (SE) | [0.031] | [0.048] | [0.047] | (0.054) | (0.055) | (0.065) |
| Mean language score | 0.135 | 0.096 | 0.125 | -0.044 | -0.008 | 0.047 |
| Mean language score (SE) | [0.029] | [0.044] | [0.062] | (0.050) | (0.065) | (0.073) |
| Share of tech devices | 0.615 | 0.616 | 0.631 | 0.003 | 0.018 | 0.016 |
| Share of tech devices (SE) | [0.016] | [0.023] | [0.022] | (0.028) | (0.027) | (0.030) |

*Notes:* Notes: Columns (4)–(6) report coefficients from regressions of each variable on group indicators with strata fixed effects, clustering at school level. T1 refers to the no-TaRL treatment arm and T2 refers to the TaRL treatment arm.

### TABLE A3 (p. 23) — Time Allocation by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel IA. Reported last time activity was performed – Authority cross-randomization**

**IA. Reported last time activity was performed – Authority cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | -0.020 | -0.089** | -0.040 | -0.015 | -0.017 | -0.029 | -0.032 |
| Peers effect (SE) | (0.041) | (0.044) | (0.043) | (0.047) | (0.045) | (0.052) | (0.042) |
| Authority effect | -0.001 | -0.063 | -0.003 | -0.018 | -0.043 | -0.086 | -0.015 |
| Authority effect (SE) | (0.034) | (0.039) | (0.039) | (0.044) | (0.045) | (0.053) | (0.038) |
| Auth−Peers (p-value) | 0.622 | 0.562 | 0.382 | 0.945 | 0.602 | 0.326 | 0.687 |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IB. Reported last time activity was performed – TaRL cross-randomization**

**IB. Reported last time activity was performed – TaRL cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | -0.040 | -0.081* | -0.040 | -0.057 | -0.029 | -0.046 | -0.024 |
| Non-TaRL effect (SE) | (0.038) | (0.043) | (0.043) | (0.047) | (0.047) | (0.054) | (0.042) |
| TaRL effect | 0.015 | -0.071* | -0.005 | 0.019 | -0.032 | -0.068 | -0.024 |
| TaRL effect (SE) | (0.037) | (0.041) | (0.041) | (0.043) | (0.044) | (0.052) | (0.039) |
| TaRL−Non-TaRL (p-value) | 0.153 | 0.827 | 0.439 | 0.126 | 0.960 | 0.707 | 0.998 |
| Control mean | 0.853 | 0.829 | 0.843 | 0.794 | 0.797 | 0.675 | 0.822 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization**

**IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Peers effect | -3.265 | -6.315 | -6.200 | 0.329 | 6.002 | -3.122 | 7.366 |
| Peers effect (SE) | (7.524) | (7.024) | (7.607) | (9.665) | (9.082) | (8.962) | (6.979) |
| Authority effect | 2.890 | -8.083 | -1.346 | -0.089 | 3.718 | -11.143 | -0.256 |
| Authority effect (SE) | (8.140) | (6.786) | (7.382) | (10.122) | (9.710) | (9.096) | (5.201) |
| Auth−Peers (p-value) | 0.463 | 0.800 | 0.504 | 0.967 | 0.836 | 0.373 | 0.289 |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

**Panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization**

**IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization**
|  | Lesson Plan (1) | Diff. Materials (2) | Design Evaluation (3) | Grading (4) | Collab Work (5) | Admin Work (6) | Comm w/ Parents (7) |
|---|---|---|---|---|---|---|---|
| Non-TaRL effect | 3.699 | -6.027 | -4.570 | -5.179 | 8.459 | -3.565 | 2.633 |
| Non-TaRL effect (SE) | (9.067) | (7.392) | (7.625) | (10.386) | (10.157) | (9.618) | (5.358) |
| TaRL effect | -3.464 | -8.235 | -3.019 | 4.693 | 1.720 | -10.322 | 4.249 |
| TaRL effect (SE) | (7.139) | (6.516) | (7.499) | (9.426) | (9.145) | (8.701) | (6.711) |
| TaRL−Non-TaRL (p-value) | 0.441 | 0.757 | 0.837 | 0.332 | 0.566 | 0.470 | 0.819 |
| Control mean | 71.182 | 60.808 | 49.524 | 76.801 | 72.944 | 60.052 | 28.962 |
| N | 607 | 607 | 607 | 607 | 607 | 607 | 607 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A4 (p. 24) — Prompt Quality by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel A. Training-based rubric – Authority cross-randomization**

**A. Training-based rubric – Authority cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Peers effect | 0.338*** | 0.292*** | 0.308*** | 0.387*** | 0.363*** |
| Peers effect (SE) | (0.082) | (0.086) | (0.074) | (0.092) | (0.097) |
| Authority effect | 0.313*** | 0.291*** | 0.222*** | 0.392*** | 0.349*** |
| Authority effect (SE) | (0.084) | (0.086) | (0.072) | (0.095) | (0.104) |
| Auth−Peers (p-value) | 0.767 | 0.993 | 0.211 | 0.958 | 0.889 |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel A. Training-based rubric – TaRL cross-randomization**

**A. Training-based rubric – TaRL cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| No-TaRL effect | 0.363*** | 0.313*** | 0.296*** | 0.452*** | 0.392*** |
| No-TaRL effect (SE) | (0.087) | (0.090) | (0.072) | (0.098) | (0.107) |
| TaRL effect | 0.292*** | 0.273*** | 0.236*** | 0.336*** | 0.324*** |
| TaRL effect (SE) | (0.081) | (0.082) | (0.074) | (0.090) | (0.096) |
| TaRL−No-TaRL (p-value) | 0.389 | 0.621 | 0.380 | 0.238 | 0.521 |
| Control mean | 3.197 | 3.155 | 3.596 | 2.955 | 3.083 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric – Authority cross-randomization**

**B. General rubric – Authority cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Peers effect | 0.463*** | 0.234** | 0.418*** | 0.578*** | 0.624*** |
| Peers effect (SE) | (0.101) | (0.093) | (0.097) | (0.122) | (0.122) |
| Authority effect | 0.436*** | 0.197** | 0.374*** | 0.605*** | 0.569*** |
| Authority effect (SE) | (0.106) | (0.087) | (0.102) | (0.124) | (0.129) |
| Auth−Peers (p-value) | 0.793 | 0.690 | 0.661 | 0.827 | 0.668 |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric – TaRL cross-randomization**

**B. General rubric – TaRL cross-randomization**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Non-TaRL effect | 0.487*** | 0.250*** | 0.434*** | 0.597*** | 0.669*** |
| Non-TaRL effect (SE) | (0.111) | (0.096) | (0.105) | (0.130) | (0.136) |
| TaRL effect | 0.416*** | 0.184** | 0.362*** | 0.587*** | 0.532*** |
| TaRL effect (SE) | (0.098) | (0.085) | (0.095) | (0.119) | (0.119) |
| TaRL−Non-TaRL (p-value) | 0.507 | 0.471 | 0.487 | 0.941 | 0.302 |
| Control mean | 3.374 | 3.891 | 3.528 | 2.970 | 3.106 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A5 (p. 25) — Prompt Scenarios by Cross-Randomized Treatment Arms

Cells found on the page: 60/60 (table_cells).

**Panel A. Authority cross-randomization**

**A. Authority cross-randomization**
|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Peers effect | 0.111** | -0.145** | -0.069** | 0.105* | -0.036 |
| Peers effect (SE) | (0.052) | (0.059) | (0.032) | (0.060) | (0.056) |
| Authority effect | 0.100** | -0.063 | -0.115*** | 0.044 | 0.071 |
| Authority effect (SE) | (0.049) | (0.057) | (0.028) | (0.053) | (0.056) |
| Auth−Peers (p-value) | 0.840 | 0.185 | 0.147 | 0.325 | 0.076 |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

**Panel B. TaRL cross-randomization**

**B. TaRL cross-randomization**
|  | Uses AI for Lesson Plan (1) | Incorrect Prompt Assessment (2) | Considers Good AI Response (3) | Considers Bad AI Response Content (4) | Considers Bad AI Response Format (5) |
|---|---|---|---|---|---|
| Non-TaRL effect | 0.059 | -0.137** | -0.095*** | 0.120** | -0.025 |
| Non-TaRL effect (SE) | (0.055) | (0.058) | (0.032) | (0.056) | (0.057) |
| TaRL effect | 0.145*** | -0.073 | -0.091*** | 0.033 | 0.058 |
| TaRL effect (SE) | (0.045) | (0.058) | (0.029) | (0.056) | (0.056) |
| TaRL−Non-TaRL (p-value) | 0.107 | 0.308 | 0.914 | 0.155 | 0.177 |
| Control mean | 0.687 | 0.674 | 0.136 | 0.436 | 0.428 |
| N | 562 | 560 | 560 | 560 | 560 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the third row reports the difference between T2 and T1. Panel B reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the third row reports the difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A6 (p. 26) — Equity

Cells found on the page: 60/60 (table_cells).

**Panel A. Main treatment effect**

**A. Main treatment effect**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Treatment | 0.074* | -0.084* | 0.050 | -0.036 | -0.078*** | -5.558*** |
| Treatment (SE) | (0.039) | (0.046) | (0.040) | (0.045) | (0.022) | (1.862) |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

**Panel B. Authority cross-randomization**

**B. Authority cross-randomization**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Peers effect | 0.106** | -0.138** | 0.041 | -0.047 | -0.085*** | -7.082*** |
| Peers effect (SE) | (0.046) | (0.056) | (0.053) | (0.056) | (0.023) | (2.100) |
| Authority effect | 0.054 | -0.046 | 0.082* | -0.062 | -0.033 | -2.569 |
| Authority effect (SE) | (0.048) | (0.055) | (0.049) | (0.052) | (0.028) | (2.262) |
| Auth−Peers (p-value) | 0.282 | 0.130 | 0.442 | 0.810 | 0.051 | 0.044 |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

**Panel C. TaRL cross-randomization**

**C. TaRL cross-randomization**
|  | Benefits Particular Group (1) | Benefits Everyone (2) | Reduce Disparities (3) | Would not Pay (4) | Would Pay Market Price Or More (5) | Price Bracket (6) |
|---|---|---|---|---|---|---|
| Non-TaRL effect | 0.074 | -0.079 | 0.115** | -0.053 | -0.050* | -3.836* |
| Non-TaRL effect (SE) | (0.049) | (0.056) | (0.051) | (0.056) | (0.028) | (2.324) |
| TaRL effect | 0.084* | -0.100* | 0.017 | -0.056 | -0.064*** | -5.531*** |
| TaRL effect (SE) | (0.046) | (0.057) | (0.050) | (0.053) | (0.025) | (2.129) |
| TaRL−Non-TaRL (p-value) | 0.847 | 0.741 | 0.068 | 0.961 | 0.636 | 0.478 |
| Control mean | 0.654 | 0.535 | 0.685 | 0.346 | 0.112 | 18.788 |
| N | 607 | 554 | 554 | 554 | 554 | 554 |

*Notes:* Notes: All panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Panel A reports the main treatment effect. Panel B reports effects by authority cross-randomization arm: peers message (T1) and authority message (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference from a lincom test. Panel C reports effects by TaRL cross-randomization arm: non-TaRL (T1) and TaRL (T2), each relative to control; the p-value row reports the p-value of the T2−T1 difference. * p<0.10, ** p<0.05, *** p<0.01.

### TABLE A7 (p. 27) — Prompt Quality: Heterogeneity by Age

Cells found on the page: 60/60 (table_cells).

**Panel A. Training-based rubric**

**A. Training-based rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment (age≤median) | 0.192** | 0.138 | 0.135* | 0.292*** | 0.208** |
| Treatment (age≤median) (SE) | (0.086) | (0.092) | (0.074) | (0.098) | (0.104) |
| Age above median | -0.452*** | -0.500*** | -0.414*** | -0.386*** | -0.493*** |
| Age above median (SE) | (0.113) | (0.120) | (0.111) | (0.118) | (0.132) |
| Treatment×Age above median | 0.341** | 0.412*** | 0.283** | 0.259* | 0.391** |
| Treatment×Age above median (SE) | (0.144) | (0.148) | (0.141) | (0.155) | (0.171) |
| Treatment (age>median) | 0.533 | 0.550 | 0.419 | 0.551 | 0.599 |
| Treatment (age>median) (SE) | (0.126) | (0.128) | (0.127) | (0.133) | (0.146) |
| Control mean (age≤median) | 3.366 | 3.321 | 3.771 | 3.107 | 3.264 |
| Control mean (age>median) | 2.929 | 2.838 | 3.365 | 2.730 | 2.784 |
| N | 562 | 562 | 562 | 562 | 562 |

**Panel B. General rubric**

**B. General rubric**
|  | Overall (1) | Measure 1 (2) | Measure 2 (3) | Measure 3 (4) | Measure 4 (5) |
|---|---|---|---|---|---|
| Treatment (age≤median) | 0.249** | 0.090 | 0.164* | 0.400*** | 0.348*** |
| Treatment (age≤median) (SE) | (0.101) | (0.087) | (0.098) | (0.126) | (0.122) |
| Age above median | -0.514*** | -0.381*** | -0.477*** | -0.576*** | -0.603*** |
| Age above median (SE) | (0.150) | (0.141) | (0.152) | (0.175) | (0.169) |
| Treatment×Age above median | 0.405** | 0.247 | 0.453** | 0.404* | 0.492** |
| Treatment×Age above median (SE) | (0.181) | (0.168) | (0.180) | (0.212) | (0.212) |
| Treatment (age>median) | 0.655 | 0.337 | 0.617 | 0.804 | 0.840 |
| Treatment (age>median) (SE) | (0.158) | (0.147) | (0.155) | (0.183) | (0.187) |
| Control mean (age≤median) | 3.568 | 4.050 | 3.729 | 3.179 | 3.314 |
| Control mean (age>median) | 3.081 | 3.689 | 3.257 | 2.635 | 2.743 |
| N | 562 | 562 | 562 | 562 | 562 |

*Notes:* Notes: Both panels report treatment effects from double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online, clustering at school level. Age above median is a binary indicator equal to 1 if the teacher’s age is above the sample median. reports the main treatment effect for teachers at or below the median age. reports the sum of the treatment effect and the interaction term (i.e. the treatment effect for teachers above the median age), estimated via lincom. Panel A uses the training-based prompt rubric; Panel B uses the general rubric. * p<0.10, ** p<0.05, *** p<0.01.

### Numbers stated in the text

- p. 4 ✓ “A rapidly growing experimental literature documents large productivity gains from generative AI: 15 percent more calls resolved per hour by customer support agents (Brynjolfsson et al., 2025), 40 percent faster professional writing (Noy and Zhang, 2023), and 40 percent higher-quality consulting deliverables (Dell’Acqua et al., 2026).” — productivity gains in previous literature
- p. 4 ✓ “We study both in a school-level randomized controlled trial covering 1,269 sixth-grade teachers across the 390 public schools in Metropolitan Lima that operate at this grade level.” — sample size of teachers and schools
- p. 4 ✓ “Treatment schools (196 schools, 660 teachers) received a one-day, in-person training built around a general framework for using large language models in instruction, along with a Microsoft Copilot license and eight months of WhatsApp-based follow-up.” — treatment arm sample sizes and duration
- p. 4 ✓ “Control schools (194 schools, 609 teachers) received no intervention but retained access to publicly available AI tools.” — control arm sample sizes
- p. 4 ✓ “Activation of the Copilot license rose by 20.4 percentage points (p.p.) over a control mean of 2.8 percent, and the share of teachers naming Copilot their most-used AI tool rose by 29.3 p.p. over a control mean of 9.6 percent.” — effect on AI adoption
- p. 4 ✓ “Blind-graded prompts written by treated teachers scored 0.29 points higher on a 5-point rubric built from the training content, and 0.38 points higher on a rubric designed independently of the training.” — effect on prompt quality
- p. 4 ✓ “Treated teachers were also better at judging AI output: they were 9.9 p.p. less likely to misjudge the quality of a weak prompt and 6.7 p.p. less likely to accept an inadequate AI response as good.” — effect on judging AI output
- p. 4 ✓ “The intervention also shifted the composition of use toward professional work: treated teachers were 17 p.p. less likely than controls to report using AI more for personal than for professional purposes, indicating that the program built specifically professional human capital rather than general familiarity with the technology.” — effect on professional AI use
- p. 4 ✓ “The effect on prompt quality was largest for teachers above the median age of 54—those who scored lowest in the absence of training—so that the program narrowed, rather than widened, the age gap in AI skill.” — age threshold for heterogeneity in effect on prompt quality
- p. 6 ✓ “Evidence from Peru’s national teacher survey, the Encuesta Nacional a Docentes (ENDO), shows that in 2021 most public-school teachers reported access to basic digital devices and services: 99 percent had a cellphone, 81 percent had a laptop or tablet, 37 percent had a computer, 88 percent had a mobile data plan, and 63 percent had internet at home (MINEDU, 2021).” — baseline access to devices among teachers
- p. 6 ✓ “Further, recent evidence from the Ministry’s national assessment (ENLA) in 2025 indicates that teachers nationwide are already using AI, as roughly 70 percent of teachers in grades 4, 8 and 11 report using AI to create math teaching materials and 40 percent report using it for this purpose for half of their classes or more.” — national AI use among teachers
- p. 6 ✓ “Socioeconomically advantaged students outperformed disadvantaged students by 86 score points in mathematics, and socioeconomic status accounted for 17 percent of the variation in mathematics performance (OECD, 2023).” — student performance disparities in math
- p. 7 ✓ “The training materials were co-designed with 12 teachers who had won an innovation contest from DRELM in 2024.” — training materials design sample
- p. 8 ✓ “There are 143 school networks in total, with an average of six schools per network.” — school networks sample
- p. 8 ✓ “We randomly selected 84 of the 143 networks to be eligible for the intervention.” — eligible networks sample
- p. 8 ✓ “The final experimental sample consists of 390 schools, of which 196 were assigned to the treatment group and 194 to the control group.” — final experimental sample size
- p. 9 ✓ “After approximately 300 teachers attended these sessions, an online version of the survey was distributed to the remaining teachers to maximize response rates.” — survey distribution sample
- p. 10 ✓ “The results show that the treatment increases the probability of attending the in-person training session by 48.8 p.p. (s.e. 3.5 p.p.), relative to a control-group participation rate of 12.8%.” — effect on training attendance
- p. 10 ✓ “Column 2 of Table 2 shows that treatment increased the likelihood of activating a Copilot license by 20.4 p.p. (s.e. = 2.1 p.p.).” — effect on Copilot license activation
- p. 10 ✓ “This corresponds to an average increase of 3.15 active weeks on the platform (s.e. = 0.34) over the 28-week program period (column 3).” — effect on active weeks using AI
- p. 10 ✓ “Column 4 shows that treatment did not affect the likelihood of completing the endline survey: the estimated effect is 1.9 p.p. and it is not statistically significant (s.e. = 3.1 p.p.).” — effect on survey completion
- p. 10 ✓ “We find an increase of 29.3 p.p. (s.e. 3.5 p.p.), relative to a control-group usage rate of 9.6%.” — effect on Copilot being most frequently used tool
- p. 10 ✓ “Column 6 shows that the general index of AI use rises by 0.214σ relative to the control mean.” — effect on general index of AI use
- p. 10 ✓ “The treatment reduces this likelihood by 17.2 p.p. (s.e. 4.9 p.p.), from a control mean of 61.9%.” — effect on using AI for personal over professional purposes
- p. 12 ✓ “Across the different quality measures in Panels A and B, we find positive and statistically significant effects ranging from 0.18 to 0.50 points, corresponding to increases of 4.6% to 16.9% relative to the control mean.” — range of effects on prompt quality
- p. 12 ✓ “The aggregate indices in Column 1 show effects of 0.293 points in Panel A and 0.375 points in Panel B, which correspond to increases of 9.2% and 11.1% relative to the control mean, respectively.” — effect on aggregate indices of prompt quality
- p. 12 ✓ “Column 1 shows an increase of 9.4 p.p. (s.e. 3.9 p.p.) in the likelihood that teachers would use AI to improve the response, relative to a baseline of 68.7% in control schools.” — effect on using AI to improve responses
- p. 12 ✓ “Moreover, teachers in treated schools are 9.9 p.p. less likely (s.e. 4.7 p.p.) to incorrectly assess the quality of the prompt and 6.7 p.p. less likely (s.e. 2.5 p.p.) to consider the AI response to be good, as shown in Columns 2 and 3, respectively.” — effect on assessing prompt quality correctly
- p. 13 ✓ “Teachers in treated schools are 7.4 p.p. more likely (s.e. 3.9 p.p.) to report that AI benefits a particular group (Column 1) and 8.4 p.p. less likely (s.e. 4.6 p.p.) to report that it benefits everyone (Column 2).” — effect on beliefs regarding who benefits from AI

## c. The estimates mapped to the estimands

### e1 — In t1, T versus C on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e1 | main | TABLE 2, panel A. Main treatment effect, col Attended training (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.488*** | 0.488 | regression_coefficient |  | 0.035 |  |  | *** |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “The results show that the treatment increases the probability of attending the in-person training session by 48.8 p.p. (s.e. 3.5 p.p.), relative to a control-group participation rate of 12.8%.” |

*Why est_e1 is the main estimate:* Main text table and explicitly discussed in text.

### e2 — In t1, T_peer versus C on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e2 | main | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.497*** | 0.497 | regression_coefficient |  | 0.047 |  |  | *** |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e2 is the main estimate:* Main text table.

### e3 — In t1, T_auth versus C on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e3 | main | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.514*** | 0.514 | regression_coefficient |  | 0.042 |  |  | *** |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e3 is the main estimate:* Main text table.

### e4 — In t1, T_auth versus C_peer on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e4 | main | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.128 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.759 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e4 is the main estimate:* Main text table.

### e5 — In t1, T_notarl versus C on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e5 | main | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.497*** | 0.497 | regression_coefficient |  | 0.045 |  |  | *** |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e5 is the main estimate:* Main text table.

### e6 — In t1, T_tarl versus C on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e6 | main | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.128 |  |  |  |  | 1269 | 0.513*** | 0.513 | regression_coefficient |  | 0.045 |  |  | *** |  | school | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e6 is the main estimate:* Main text table.

### e7 — In t1, T_tarl versus C_notarl on o1, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e7 | main | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row p-value TaRL−No-TaRL | Lincom test on double post-lasso regression |  | 0.128 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.779 |  |  | school | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e7 is the main estimate:* Main text table.

### e8 — In t1, T versus C on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e8 | main | TABLE 2, panel A. Main treatment effect, col Active user (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.204*** | 0.204 | regression_coefficient |  | 0.021 |  |  | *** |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “Column 2 of Table 2 shows that treatment increased the likelihood of activating a Copilot license by 20.4 p.p. (s.e. = 2.1 p.p.).” |

*Why est_e8 is the main estimate:* Main text table and explicitly discussed in text.

### e9 — In t1, T_peer versus C on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e9 | main | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.164*** | 0.164 | regression_coefficient |  | 0.027 |  |  | *** |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e9 is the main estimate:* Main text table.

### e10 — In t1, T_auth versus C on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e10 | main | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.265*** | 0.265 | regression_coefficient |  | 0.031 |  |  | *** |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e10 is the main estimate:* Main text table.

### e11 — In t1, T_auth versus C_peer on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e11 | main | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.028 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.011 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e11 is the main estimate:* Main text table.

### e12 — In t1, T_notarl versus C on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e12 | main | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.209*** | 0.209 | regression_coefficient |  | 0.028 |  |  | *** |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e12 is the main estimate:* Main text table.

### e13 — In t1, T_tarl versus C on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e13 | main | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.028 |  |  |  |  | 1269 | 0.220*** | 0.22 | regression_coefficient |  | 0.03 |  |  | *** |  | school | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e13 is the main estimate:* Main text table.

### e14 — In t1, T_tarl versus C_notarl on o2, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e14 | main | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row p-value TaRL−No-TaRL | Lincom test on double post-lasso regression |  | 0.028 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.776 |  |  | school | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e14 is the main estimate:* Main text table.

### e15 — In t1, T versus C on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e15 | main | TABLE 2, panel A. Main treatment effect, col Active weeks (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.154*** | 3.154 | regression_coefficient | weeks | 0.341 |  |  | *** |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “This corresponds to an average increase of 3.15 active weeks on the platform (s.e. = 0.34) over the 28-week program period (column 3).” |

*Why est_e15 is the main estimate:* Main text table and explicitly discussed in text.

### e16 — In t1, T_peer versus C on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e16 | main | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 2.427*** | 2.427 | regression_coefficient | weeks | 0.424 |  |  | *** |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e16 is the main estimate:* Main text table.

### e17 — In t1, T_auth versus C on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e17 | main | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 4.234*** | 4.234 | regression_coefficient | weeks | 0.517 |  |  | *** |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e17 is the main estimate:* Main text table.

### e18 — In t1, T_auth versus C_peer on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e18 | main | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.337 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.005 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e18 is the main estimate:* Main text table.

### e19 — In t1, T_notarl versus C on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e19 | main | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.368*** | 3.368 | regression_coefficient | weeks | 0.457 |  |  | *** |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e19 is the main estimate:* Main text table.

### e20 — In t1, T_tarl versus C on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e20 | main | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.337 |  |  |  |  | 1269 | 3.303*** | 3.303 | regression_coefficient | weeks | 0.507 |  |  | *** |  | school | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e20 is the main estimate:* Main text table.

### e21 — In t1, T_tarl versus C_notarl on o3, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e21 | main | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row p-value TaRL−No-TaRL | Lincom test on double post-lasso regression |  | 0.337 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.923 |  |  | school | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e21 is the main estimate:* Main text table.

### e22 — In t1, T versus C on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e22 | main | TABLE 2, panel A. Main treatment effect, col Responded endline (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | 0.019 | 0.019 | regression_coefficient |  | 0.031 |  |  |  |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “Column 4 shows that treatment did not affect the likelihood of completing the endline survey: the estimated effect is 1.9 p.p. and it is not statistically significant (s.e. = 3.1 p.p.).” |

*Why est_e22 is the main estimate:* Main text table and explicitly discussed in text.

### e23 — In t1, T_peer versus C on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e23 | main | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.011 | -0.011 | regression_coefficient |  | 0.04 |  |  |  |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e23 is the main estimate:* Main text table.

### e24 — In t1, T_auth versus C on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e24 | main | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.008 | -0.008 | regression_coefficient |  | 0.04 |  |  |  |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e24 is the main estimate:* Main text table.

### e25 — In t1, T_auth versus C_peer on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e25 | main | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.47 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.954 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e25 is the main estimate:* Main text table.

### e26 — In t1, T_notarl versus C on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e26 | main | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | -0.032 | -0.032 | regression_coefficient |  | 0.039 |  |  |  |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e26 is the main estimate:* Main text table.

### e27 — In t1, T_tarl versus C on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e27 | main | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators and strata fixed effects |  | 0.47 |  |  |  |  | 1269 | 0.012 | 0.012 | regression_coefficient |  | 0.04 |  |  |  |  | school | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e27 is the main estimate:* Main text table.

### e28 — In t1, T_tarl versus C_notarl on o4, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e28 | main | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row p-value TaRL−No-TaRL | Lincom test on double post-lasso regression |  | 0.47 |  |  |  |  | 1269 |  |  |  |  |  |  | 0.343 |  |  | school | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e28 is the main estimate:* Main text table.

### e29 — In t1, T versus C on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e29 | main | TABLE 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.096 |  |  |  |  | 531 | 0.293*** | 0.293 | regression_coefficient |  | 0.035 |  |  | *** |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “We find an increase of 29.3 p.p. (s.e. 3.5 p.p.), relative to a control-group usage rate of 9.6%.” |

*Why est_e29 is the main estimate:* Main text table and explicitly discussed in text.

### e30 — In t1, T_peer versus C on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e30 | main | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.096 |  |  |  |  | 531 | 0.254*** | 0.254 | regression_coefficient |  | 0.047 |  |  | *** |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e30 is the main estimate:* Main text table.

### e31 — In t1, T_auth versus C on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e31 | main | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.096 |  |  |  |  | 531 | 0.368*** | 0.368 | regression_coefficient |  | 0.047 |  |  | *** |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e31 is the main estimate:* Main text table.

### e32 — In t1, T_auth versus C_peer on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e32 | main | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.096 |  |  |  |  | 531 |  |  |  |  |  |  | 0.049 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e32 is the main estimate:* Main text table.

### e33 — In t1, T_notarl versus C on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e33 | main | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.096 |  |  |  |  | 531 | 0.349*** | 0.349 | regression_coefficient |  | 0.045 |  |  | *** |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e33 is the main estimate:* Main text table.

### e34 — In t1, T_tarl versus C on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e34 | main | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.096 |  |  |  |  | 531 | 0.286*** | 0.286 | regression_coefficient |  | 0.049 |  |  | *** |  | school | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e34 is the main estimate:* Main text table.

### e35 — In t1, T_tarl versus C_notarl on o5, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e35 | main | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row p-value TaRL−No-TaRL | Lincom test on double post-lasso regression |  | 0.096 |  |  |  |  | 531 |  |  |  |  |  |  | 0.29 |  |  | school | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e35 is the main estimate:* Main text table.

### e36 — In t1, T versus C on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e36 | main | TABLE 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.0 |  |  |  |  | 531 | 0.214** | 0.214 | regression_coefficient | standard deviations | 0.096 |  |  | ** |  | school | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “Column 6 shows that the general index of AI use rises by 0.214σ relative to the control mean.” |

*Why est_e36 is the main estimate:* Main text table and explicitly discussed in text.

### e37 — In t1, T_peer versus C on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e37 | main | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.0 |  |  |  |  | 531 | 0.267** | 0.267 | regression_coefficient | standard deviations | 0.128 |  |  | ** |  | school | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e37 is the main estimate:* Main text table.

### e38 — In t1, T_auth versus C on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e38 | main | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.0 |  |  |  |  | 531 | 0.205* | 0.205 | regression_coefficient | standard deviations | 0.109 |  |  | * |  | school | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e38 is the main estimate:* Main text table.

### e39 — In t1, T_auth versus C_peer on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e39 | main | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row p-value Auth−Peers | Lincom test on double post-lasso regression |  | 0.0 |  |  |  |  | 531 |  |  |  |  |  |  | 0.623 |  |  | school | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e39 is the main estimate:* Main text table.

### e40 — In t1, T_notarl versus C on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e40 | main | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response indicator |  | 0.0 |  |  |  |  | 531 | 0.254** | 0.254 | regression_coefficient | standard deviations | 0.117 |  |  | ** |  | school | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e40 is the main estimate:* Main text table.

### e41 — In t1, T_tarl versus C on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e41 | main | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | -0.0 |  |  |  |  | 531 | 0.217* | 0.217 | regression_coefficient | standard deviations | 0.119 |  |  |  |  | school level | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e41 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e42 — In t1, T_tarl versus C_notarl on o6, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e42 | main | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row p-value TaRL−No-TaRL | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | -0.0 |  |  |  |  | 531 | 0.769 |  | regression_coefficient |  |  |  | 0.769 |  |  | school level | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e42 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e43 — In t1, T versus C on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e43 | main | TABLE 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | -0.172*** | -0.172 | regression_coefficient | probability | 0.049 |  |  |  |  | school level | p. 19 ✓ “Treatment \| 0.488*** \| 0.204*** \| 3.154*** \| 0.019 \| 0.293*** \| 0.214** \| -0.172***” | p. 10 ✓ “The treatment reduces this likelihood by 17.2 p.p. (s.e. 4.9 p.p.), from a control mean of 61.9%.” |

*Why est_e43 is the main estimate:* Main text references this specific point estimate as the primary treatment effect

### e44 — In t1, T_peer versus C on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e44 | main | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | -0.116* | -0.116 | regression_coefficient | probability | 0.062 |  |  |  |  | school level | p. 19 ✓ “Peers effect \| 0.497*** \| 0.164*** \| 2.427*** \| -0.011 \| 0.254*** \| 0.267** \| -0.116*” |  |

*Why est_e44 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e45 — In t1, T_auth versus C on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e45 | main | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | -0.173*** | -0.173 | regression_coefficient | probability | 0.058 |  |  |  |  | school level | p. 19 ✓ “Authority effect \| 0.514*** \| 0.265*** \| 4.234*** \| -0.008 \| 0.368*** \| 0.205* \| -0.173***” |  |

*Why est_e45 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e46 — In t1, T_auth versus C_peer on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e46 | main | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row p-value Auth−Peers | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | 0.397 |  | regression_coefficient |  |  |  | 0.397 |  |  | school level | p. 19 ✓ “p-value Auth−Peers \| 0.759 \| 0.011 \| 0.005 \| 0.954 \| 0.049 \| 0.623 \| 0.397” |  |

*Why est_e46 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e47 — In t1, T_notarl versus C on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e47 | main | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | -0.123* | -0.123 | regression_coefficient | probability | 0.064 |  |  |  |  | school level | p. 19 ✓ “Non-TaRL effect \| 0.497*** \| 0.209*** \| 3.368*** \| -0.032 \| 0.349*** \| 0.254** \| -0.123*” |  |

*Why est_e47 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e48 — In t1, T_tarl versus C on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e48 | main | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | -0.164*** | -0.164 | regression_coefficient | probability | 0.057 |  |  |  |  | school level | p. 19 ✓ “TaRL effect \| 0.513*** \| 0.220*** \| 3.303*** \| 0.012 \| 0.286*** \| 0.217* \| -0.164***” |  |

*Why est_e48 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e49 — In t1, T_tarl versus C_notarl on o7, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e49 | main | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row p-value TaRL−No-TaRL | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and endline survey online control |  | 0.619 |  |  |  |  | 448 | 0.550 |  | regression_coefficient |  |  |  | 0.55 |  |  | school level | p. 19 ✓ “p-value TaRL−No-TaRL \| 0.779 \| 0.776 \| 0.923 \| 0.343 \| 0.290 \| 0.769 \| 0.550” |  |

*Why est_e49 is the main estimate:* Subtreatment cross-randomization reported below main effects

### e50 — In t2, T versus C on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e50 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.004 | -0.004 | regression_coefficient | probability | 0.032 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e50 is the main estimate:* Primary estimate of the main treatment effect on this time allocation outcome

### e51 — In t2, T_peer versus C on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e51 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.020 | -0.02 | regression_coefficient | probability | 0.041 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e51 is the main estimate:* Subtreatment variation reported in appendix table

### e52 — In t2, T_auth versus C on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e52 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.001 | -0.001 | regression_coefficient | probability | 0.034 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e52 is the main estimate:* Subtreatment variation reported in appendix table

### e53 — In t2, T_auth versus C_peer on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e53 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | 0.622 |  | regression_coefficient |  |  |  | 0.622 |  |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e53 is the main estimate:* Subtreatment variation reported in appendix table

### e54 — In t2, T_notarl versus C on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e54 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | probability | 0.038 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e54 is the main estimate:* Subtreatment variation reported in appendix table

### e55 — In t2, T_tarl versus C on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e55 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | 0.015 | 0.015 | regression_coefficient | probability | 0.037 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e55 is the main estimate:* Subtreatment variation reported in appendix table

### e56 — In t2, T_tarl versus C_notarl on o8, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e56 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.853 |  |  |  |  | 607 | 0.153 |  | regression_coefficient |  |  |  | 0.153 |  |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e56 is the main estimate:* Subtreatment variation reported in appendix table

### e57 — In t2, T versus C on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e57 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Diff. Materials (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.069** | -0.069 | regression_coefficient | probability | 0.034 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e57 is the main estimate:* Primary estimate of the main treatment effect on this time allocation outcome

### e58 — In t2, T_peer versus C on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e58 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.089** | -0.089 | regression_coefficient | probability | 0.044 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e58 is the main estimate:* Subtreatment variation reported in appendix table

### e59 — In t2, T_auth versus C on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e59 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.063 | -0.063 | regression_coefficient | probability | 0.039 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e59 is the main estimate:* Subtreatment variation reported in appendix table

### e60 — In t2, T_auth versus C_peer on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e60 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | 0.562 |  | regression_coefficient |  |  |  | 0.562 |  |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e60 is the main estimate:* Subtreatment variation reported in appendix table

### e61 — In t2, T_notarl versus C on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e61 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.081* | -0.081 | regression_coefficient | probability | 0.043 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e61 is the main estimate:* Subtreatment variation reported in appendix table

### e62 — In t2, T_tarl versus C on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e62 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | -0.071* | -0.071 | regression_coefficient | probability | 0.041 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e62 is the main estimate:* Subtreatment variation reported in appendix table

### e63 — In t2, T_tarl versus C_notarl on o9, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e63 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.829 |  |  |  |  | 607 | 0.827 |  | regression_coefficient |  |  |  | 0.827 |  |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e63 is the main estimate:* Subtreatment variation reported in appendix table

### e64 — In t2, T versus C on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e64 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Design Evaluation (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient | probability | 0.034 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e64 is the main estimate:* Primary estimate of the main treatment effect on this time allocation outcome

### e65 — In t2, T_peer versus C on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e65 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | probability | 0.043 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e65 is the main estimate:* Subtreatment variation reported in appendix table

### e66 — In t2, T_auth versus C on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e66 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.003 | -0.003 | regression_coefficient | probability | 0.039 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e66 is the main estimate:* Subtreatment variation reported in appendix table

### e67 — In t2, T_auth versus C_peer on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e67 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | 0.382 |  | regression_coefficient |  |  |  | 0.382 |  |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e67 is the main estimate:* Subtreatment variation reported in appendix table

### e68 — In t2, T_notarl versus C on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e68 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.040 | -0.04 | regression_coefficient | probability | 0.043 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e68 is the main estimate:* Subtreatment variation reported in appendix table

### e69 — In t2, T_tarl versus C on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e69 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | -0.005 | -0.005 | regression_coefficient | probability | 0.041 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e69 is the main estimate:* Subtreatment variation reported in appendix table

### e70 — In t2, T_tarl versus C_notarl on o10, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e70 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.843 |  |  |  |  | 607 | 0.439 |  | regression_coefficient |  |  |  | 0.439 |  |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e70 is the main estimate:* Subtreatment variation reported in appendix table

### e71 — In t2, T versus C on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e71 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Grading (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.017 | -0.017 | regression_coefficient | probability | 0.038 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e71 is the main estimate:* Primary estimate of the main treatment effect on this time allocation outcome

### e72 — In t2, T_peer versus C on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e72 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.015 | -0.015 | regression_coefficient | probability | 0.047 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e72 is the main estimate:* Subtreatment variation reported in appendix table

### e73 — In t2, T_auth versus C on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e73 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.018 | -0.018 | regression_coefficient | probability | 0.044 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e73 is the main estimate:* Subtreatment variation reported in appendix table

### e74 — In t2, T_auth versus C_peer on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e74 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | 0.945 |  | regression_coefficient |  |  |  | 0.945 |  |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e74 is the main estimate:* Subtreatment variation reported in appendix table

### e75 — In t2, T_notarl versus C on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e75 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row Non-TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | -0.057 | -0.057 | regression_coefficient | probability | 0.047 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e75 is the main estimate:* Subtreatment variation reported in appendix table

### e76 — In t2, T_tarl versus C on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e76 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | 0.019 | 0.019 | regression_coefficient | probability | 0.043 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e76 is the main estimate:* Subtreatment variation reported in appendix table

### e77 — In t2, T_tarl versus C_notarl on o11, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e77 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.794 |  |  |  |  | 607 | 0.126 |  | regression_coefficient |  |  |  | 0.126 |  |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e77 is the main estimate:* Subtreatment variation reported in appendix table

### e78 — In t2, T versus C on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e78 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Collab Work (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.023 | -0.023 | regression_coefficient | probability | 0.036 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e78 is the main estimate:* Primary estimate of the main treatment effect on this time allocation outcome

### e79 — In t2, T_peer versus C on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e79 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Peers effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.017 | -0.017 | regression_coefficient | probability | 0.045 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e79 is the main estimate:* Subtreatment variation reported in appendix table

### e80 — In t2, T_auth versus C on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e80 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Authority effect | Double post-lasso regressions with baseline covariates, missingness indicators, strata fixed effects and whether teachers responded to endline online |  | 0.797 |  |  |  |  | 607 | -0.043 | -0.043 | regression_coefficient | probability | 0.045 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e80 is the main estimate:* Subtreatment variation reported in appendix table

### e81 — In t2, T_auth versus C_peer on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e81 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.797 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.602 | 0.602 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e81 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e82 — In t2, T_notarl versus C on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e82 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.797 |  |  |  |  | 607 | -0.029 | -0.029 | regression_coefficient |  | 0.047 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e82 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e83 — In t2, T_tarl versus C on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e83 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.797 |  |  |  |  | 607 | -0.032 | -0.032 | regression_coefficient |  | 0.044 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e83 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e84 — In t2, T_tarl versus C_notarl on o12, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e84 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.797 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.96 | 0.960 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e84 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e85 — In t2, T versus C on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e85 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Admin Work (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 | -0.046 | -0.046 | regression_coefficient |  | 0.041 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e85 is the main estimate:* Reported in the main text table with the preferred specification.

### e86 — In t2, T_peer versus C on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e86 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 | -0.029 | -0.029 | regression_coefficient |  | 0.052 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e86 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e87 — In t2, T_auth versus C on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e87 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 | -0.086 | -0.086 | regression_coefficient |  | 0.053 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e87 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e88 — In t2, T_auth versus C_peer on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e88 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.326 | 0.326 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e88 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e89 — In t2, T_notarl versus C on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e89 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 | -0.046 | -0.046 | regression_coefficient |  | 0.054 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e89 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e90 — In t2, T_tarl versus C on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e90 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 | -0.068 | -0.068 | regression_coefficient |  | 0.052 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e90 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e91 — In t2, T_tarl versus C_notarl on o13, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e91 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.675 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.707 | 0.707 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e91 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e92 — In t2, T versus C on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e92 | main | TABLE 3, panel A. Reported last time activity was performed, endline, col Comm w/ Parents (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 | -0.018 | -0.018 | regression_coefficient |  | 0.033 |  |  |  |  | school level | p. 19 ✓ “Treatment \| -0.004 \| -0.069** \| -0.024 \| -0.017 \| -0.023 \| -0.046 \| -0.018” |  |

*Why est_e92 is the main estimate:* Reported in the main text table with the preferred specification.

### e93 — In t2, T_peer versus C on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e93 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 | -0.032 | -0.032 | regression_coefficient |  | 0.042 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -0.020 \| -0.089** \| -0.040 \| -0.015 \| -0.017 \| -0.029 \| -0.032” |  |

*Why est_e93 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e94 — In t2, T_auth versus C on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e94 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 | -0.015 | -0.015 | regression_coefficient |  | 0.038 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| -0.001 \| -0.063 \| -0.003 \| -0.018 \| -0.043 \| -0.086 \| -0.015” |  |

*Why est_e94 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e95 — In t2, T_auth versus C_peer on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e95 | main | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.687 | 0.687 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.622 \| 0.562 \| 0.382 \| 0.945 \| 0.602 \| 0.326 \| 0.687” |  |

*Why est_e95 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e96 — In t2, T_notarl versus C on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e96 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient |  | 0.042 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| -0.040 \| -0.081* \| -0.040 \| -0.057 \| -0.029 \| -0.046 \| -0.024” |  |

*Why est_e96 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e97 — In t2, T_tarl versus C on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e97 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 | -0.024 | -0.024 | regression_coefficient |  | 0.039 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| 0.015 \| -0.071* \| -0.005 \| 0.019 \| -0.032 \| -0.068 \| -0.024” |  |

*Why est_e97 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e98 — In t2, T_tarl versus C_notarl on o14, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e98 | main | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 0.822 |  |  |  |  | 607 |  |  | regression_coefficient |  |  |  | 0.998 | 0.998 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.153 \| 0.827 \| 0.439 \| 0.126 \| 0.960 \| 0.707 \| 0.998” |  |

*Why est_e98 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e99 — In t2, T versus C on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e99 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 | 1.653 | 1.653 | regression_coefficient | minutes | 6.237 |  |  |  |  | school level | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e99 is the main estimate:* Reported in the main text table with the preferred specification.

### e100 — In t2, T_peer versus C on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e100 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 | -3.265 | -3.265 | regression_coefficient | minutes | 7.524 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e100 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e101 — In t2, T_auth versus C on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e101 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 | 2.890 | 2.89 | regression_coefficient | minutes | 8.14 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e101 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e102 — In t2, T_auth versus C_peer on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e102 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.463 | 0.463 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e102 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e103 — In t2, T_notarl versus C on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e103 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 | 3.699 | 3.699 | regression_coefficient | minutes | 9.067 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e103 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e104 — In t2, T_tarl versus C on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e104 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 | -3.464 | -3.464 | regression_coefficient | minutes | 7.139 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e104 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e105 — In t2, T_tarl versus C_notarl on o15, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e105 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 71.182 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.441 | 0.441 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e105 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e106 — In t2, T versus C on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e106 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Diff. Materials (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 | -4.385 | -4.385 | regression_coefficient | minutes | 5.211 |  |  |  |  | school level | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e106 is the main estimate:* Reported in the main text table with the preferred specification.

### e107 — In t2, T_peer versus C on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e107 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 | -6.315 | -6.315 | regression_coefficient | minutes | 7.024 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e107 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e108 — In t2, T_auth versus C on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e108 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 | -8.083 | -8.083 | regression_coefficient | minutes | 6.786 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e108 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e109 — In t2, T_auth versus C_peer on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e109 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.8 | 0.800 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e109 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e110 — In t2, T_notarl versus C on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e110 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 | -6.027 | -6.027 | regression_coefficient | minutes | 7.392 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e110 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e111 — In t2, T_tarl versus C on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e111 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 | -8.235 | -8.235 | regression_coefficient | minutes | 6.516 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e111 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e112 — In t2, T_tarl versus C_notarl on o16, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e112 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 60.808 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.757 | 0.757 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e112 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e113 — In t2, T versus C on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e113 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Design Evaluation (3), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 | -1.737 | -1.737 | regression_coefficient | minutes | 5.371 |  |  |  |  | school level | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e113 is the main estimate:* Reported in the main text table with the preferred specification.

### e114 — In t2, T_peer versus C on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e114 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 | -6.200 | -6.2 | regression_coefficient | minutes | 7.607 |  |  |  |  | school level | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e114 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e115 — In t2, T_auth versus C on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e115 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 | -1.346 | -1.346 | regression_coefficient | minutes | 7.382 |  |  |  |  | school level | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e115 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e116 — In t2, T_auth versus C_peer on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e116 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.504 | 0.504 |  | school level | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e116 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e117 — In t2, T_notarl versus C on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e117 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 | -4.570 | -4.57 | regression_coefficient | minutes | 7.625 |  |  |  |  | school level | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e117 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e118 — In t2, T_tarl versus C on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e118 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 | -3.019 | -3.019 | regression_coefficient | minutes | 7.499 |  |  |  |  | school level | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e118 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e119 — In t2, T_tarl versus C_notarl on o17, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e119 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 49.524 |  |  |  |  | 607 |  |  | regression_coefficient | minutes |  |  | 0.837 | 0.837 |  | school level | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e119 is the main estimate:* Reported in an appendix table without being singled out as the main result.

### e120 — In t2, T versus C on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e120 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Grading (4), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and survey modality |  | 76.801 |  |  |  |  | 607 | 0.541 | 0.541 | regression_coefficient | minutes | 7.593 |  |  |  |  | school level | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e120 is the main estimate:* Reported in the main text table with the preferred specification.

### e121 — In t2, T_peer versus C on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e121 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 | 0.329 | 0.329 | regression_coefficient | minutes | 9.665 |  |  |  |  | school | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e121 is the main estimate:* Subtreatment arm effects reported in appendix.

### e122 — In t2, T_auth versus C on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e122 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 | -0.089 | -0.089 | regression_coefficient | minutes | 10.122 |  |  |  |  | school | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e122 is the main estimate:* Subtreatment arm effects reported in appendix.

### e123 — In t2, T_auth versus C_peer on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e123 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 |  |  |  |  |  |  | 0.967 | 0.967 |  | school | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e123 is the main estimate:* Subtreatment arm effects reported in appendix.

### e124 — In t2, T_notarl versus C on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e124 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 | -5.179 | -5.179 | regression_coefficient | minutes | 10.386 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e124 is the main estimate:* Subtreatment arm effects reported in appendix.

### e125 — In t2, T_tarl versus C on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e125 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 | 4.693 | 4.693 | regression_coefficient | minutes | 9.426 |  |  |  |  | school | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e125 is the main estimate:* Subtreatment arm effects reported in appendix.

### e126 — In t2, T_tarl versus C_notarl on o18, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e126 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 76.801 |  |  |  |  | 607 |  |  |  |  |  |  | 0.332 | 0.332 |  | school | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e126 is the main estimate:* Subtreatment arm effects reported in appendix.

### e127 — In t2, T versus C on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e127 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Collab Work (5), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 | 4.738 | 4.738 | regression_coefficient | minutes | 7.166 |  |  |  |  | school | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e127 is the main estimate:* Main treatment effect on time allocation reported in main text table.

### e128 — In t2, T_peer versus C on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e128 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 | 6.002 | 6.002 | regression_coefficient | minutes | 9.082 |  |  |  |  | school | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e128 is the main estimate:* Subtreatment arm effects reported in appendix.

### e129 — In t2, T_auth versus C on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e129 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 | 3.718 | 3.718 | regression_coefficient | minutes | 9.71 |  |  |  |  | school | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e129 is the main estimate:* Subtreatment arm effects reported in appendix.

### e130 — In t2, T_auth versus C_peer on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e130 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 |  |  |  |  |  |  | 0.836 | 0.836 |  | school | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e130 is the main estimate:* Subtreatment arm effects reported in appendix.

### e131 — In t2, T_notarl versus C on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e131 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 | 8.459 | 8.459 | regression_coefficient | minutes | 10.157 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e131 is the main estimate:* Subtreatment arm effects reported in appendix.

### e132 — In t2, T_tarl versus C on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e132 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 | 1.720 | 1.72 | regression_coefficient | minutes | 9.145 |  |  |  |  | school | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e132 is the main estimate:* Subtreatment arm effects reported in appendix.

### e133 — In t2, T_tarl versus C_notarl on o19, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e133 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 72.944 |  |  |  |  | 607 |  |  |  |  |  |  | 0.566 | 0.566 |  | school | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e133 is the main estimate:* Subtreatment arm effects reported in appendix.

### e134 — In t2, T versus C on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e134 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Admin Work (6), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 | -7.668 | -7.668 | regression_coefficient | minutes | 6.641 |  |  |  |  | school | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e134 is the main estimate:* Main treatment effect on time allocation reported in main text table.

### e135 — In t2, T_peer versus C on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e135 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 | -3.122 | -3.122 | regression_coefficient | minutes | 8.962 |  |  |  |  | school | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e135 is the main estimate:* Subtreatment arm effects reported in appendix.

### e136 — In t2, T_auth versus C on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e136 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 | -11.143 | -11.143 | regression_coefficient | minutes | 9.096 |  |  |  |  | school | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e136 is the main estimate:* Subtreatment arm effects reported in appendix.

### e137 — In t2, T_auth versus C_peer on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e137 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 |  |  |  |  |  |  | 0.373 | 0.373 |  | school | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e137 is the main estimate:* Subtreatment arm effects reported in appendix.

### e138 — In t2, T_notarl versus C on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e138 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 | -3.565 | -3.565 | regression_coefficient | minutes | 9.618 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e138 is the main estimate:* Subtreatment arm effects reported in appendix.

### e139 — In t2, T_tarl versus C on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e139 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 | -10.322 | -10.322 | regression_coefficient | minutes | 8.701 |  |  |  |  | school | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e139 is the main estimate:* Subtreatment arm effects reported in appendix.

### e140 — In t2, T_tarl versus C_notarl on o20, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e140 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 60.052 |  |  |  |  | 607 |  |  |  |  |  |  | 0.47 | 0.470 |  | school | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e140 is the main estimate:* Subtreatment arm effects reported in appendix.

### e141 — In t2, T versus C on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e141 | main | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Comm w/ Parents (7), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 | 2.914 | 2.914 | regression_coefficient | minutes | 4.466 |  |  |  |  | school | p. 19 ✓ “Treatment \| 1.653 \| -4.385 \| -1.737 \| 0.541 \| 4.738 \| -7.668 \| 2.914” |  |

*Why est_e141 is the main estimate:* Main treatment effect on time allocation reported in main text table.

### e142 — In t2, T_peer versus C on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e142 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 | 7.366 | 7.366 | regression_coefficient | minutes | 6.979 |  |  |  |  | school | p. 23 ✓ “Peers effect \| -3.265 \| -6.315 \| -6.200 \| 0.329 \| 6.002 \| -3.122 \| 7.366” |  |

*Why est_e142 is the main estimate:* Subtreatment arm effects reported in appendix.

### e143 — In t2, T_auth versus C on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e143 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 | -0.256 | -0.256 | regression_coefficient | minutes | 5.201 |  |  |  |  | school | p. 23 ✓ “Authority effect \| 2.890 \| -8.083 \| -1.346 \| -0.089 \| 3.718 \| -11.143 \| -0.256” |  |

*Why est_e143 is the main estimate:* Subtreatment arm effects reported in appendix.

### e144 — In t2, T_auth versus C_peer on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e144 | main | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 |  |  |  |  |  |  | 0.289 | 0.289 |  | school | p. 23 ✓ “Auth−Peers (p-value) \| 0.463 \| 0.800 \| 0.504 \| 0.967 \| 0.836 \| 0.373 \| 0.289” |  |

*Why est_e144 is the main estimate:* Subtreatment arm effects reported in appendix.

### e145 — In t2, T_notarl versus C on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e145 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 | 2.633 | 2.633 | regression_coefficient | minutes | 5.358 |  |  |  |  | school | p. 23 ✓ “Non-TaRL effect \| 3.699 \| -6.027 \| -4.570 \| -5.179 \| 8.459 \| -3.565 \| 2.633” |  |

*Why est_e145 is the main estimate:* Subtreatment arm effects reported in appendix.

### e146 — In t2, T_tarl versus C on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e146 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 | 4.249 | 4.249 | regression_coefficient | minutes | 6.711 |  |  |  |  | school | p. 23 ✓ “TaRL effect \| -3.464 \| -8.235 \| -3.019 \| 4.693 \| 1.720 \| -10.322 \| 4.249” |  |

*Why est_e146 is the main estimate:* Subtreatment arm effects reported in appendix.

### e147 — In t2, T_tarl versus C_notarl on o21, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e147 | main | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 28.962 |  |  |  |  | 607 |  |  |  |  |  |  | 0.819 | 0.819 |  | school | p. 23 ✓ “TaRL−Non-TaRL (p-value) \| 0.441 \| 0.757 \| 0.837 \| 0.332 \| 0.566 \| 0.470 \| 0.819” |  |

*Why est_e147 is the main estimate:* Subtreatment arm effects reported in appendix.

### e148 — In t3, T versus C on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e148 | main | TABLE A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 | 0.074* | 0.074 | regression_coefficient |  | 0.039 |  |  | * |  | school | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558***” | p. 13 ✓ “Teachers in treated schools are 7.4 p.p. more likely (s.e. 3.9 p.p.) to report that AI benefits a particular group (Column 1) and 8.4 p.p. less likely (s.e. 4.6 p.p.) to report that it benefits everyone (Column 2).” |

*Why est_e148 is the main estimate:* Main treatment effect discussed in text.

### e149 — In t3, T_peer versus C on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e149 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 | 0.106** | 0.106 | regression_coefficient |  | 0.046 |  |  | ** |  | school | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082***” |  |

*Why est_e149 is the main estimate:* Subtreatment arm effects reported in appendix.

### e150 — In t3, T_auth versus C on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e150 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 | 0.054 | 0.054 | regression_coefficient |  | 0.048 |  |  |  |  | school | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569” |  |

*Why est_e150 is the main estimate:* Subtreatment arm effects reported in appendix.

### e151 — In t3, T_auth versus C_peer on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e151 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 |  |  |  |  |  |  | 0.282 | 0.282 |  | school | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why est_e151 is the main estimate:* Subtreatment arm effects reported in appendix.

### e152 — In t3, T_notarl versus C on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e152 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 | 0.074 | 0.074 | regression_coefficient |  | 0.049 |  |  |  |  | school | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836*” |  |

*Why est_e152 is the main estimate:* Subtreatment arm effects reported in appendix.

### e153 — In t3, T_tarl versus C on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e153 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 | 0.084* | 0.084 | regression_coefficient |  | 0.046 |  |  | * |  | school | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531***” |  |

*Why est_e153 is the main estimate:* Subtreatment arm effects reported in appendix.

### e154 — In t3, T_tarl versus C_notarl on o37, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e154 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL−Non-TaRL (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.654 |  |  |  |  | 607 |  |  |  |  |  |  | 0.847 | 0.847 |  | school | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why est_e154 is the main estimate:* Subtreatment arm effects reported in appendix.

### e155 — In t3, T versus C on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e155 | main | TABLE A6, panel A. Main treatment effect, col Benefits Everyone (2), row Treatment | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 | -0.084* | -0.084 | regression_coefficient |  | 0.046 |  |  | * |  | school | p. 26 ✓ “Treatment \| 0.074* \| -0.084* \| 0.050 \| -0.036 \| -0.078*** \| -5.558***” | p. 13 ✓ “Teachers in treated schools are 7.4 p.p. more likely (s.e. 3.9 p.p.) to report that AI benefits a particular group (Column 1) and 8.4 p.p. less likely (s.e. 4.6 p.p.) to report that it benefits everyone (Column 2).” |

*Why est_e155 is the main estimate:* Main treatment effect discussed in text.

### e156 — In t3, T_peer versus C on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e156 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Peers effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 | -0.138** | -0.138 | regression_coefficient |  | 0.056 |  |  | ** |  | school | p. 26 ✓ “Peers effect \| 0.106** \| -0.138** \| 0.041 \| -0.047 \| -0.085*** \| -7.082***” |  |

*Why est_e156 is the main estimate:* Subtreatment arm effects reported in appendix.

### e157 — In t3, T_auth versus C on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e157 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Authority effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 | -0.046 | -0.046 | regression_coefficient |  | 0.055 |  |  |  |  | school | p. 26 ✓ “Authority effect \| 0.054 \| -0.046 \| 0.082* \| -0.062 \| -0.033 \| -2.569” |  |

*Why est_e157 is the main estimate:* Subtreatment arm effects reported in appendix.

### e158 — In t3, T_auth versus C_peer on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e158 | main | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Auth−Peers (p-value) | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 |  |  |  |  |  |  | 0.13 | 0.130 |  | school | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why est_e158 is the main estimate:* Subtreatment arm effects reported in appendix.

### e159 — In t3, T_notarl versus C on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e159 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row Non-TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 | -0.079 | -0.079 | regression_coefficient |  | 0.056 |  |  |  |  | school | p. 26 ✓ “Non-TaRL effect \| 0.074 \| -0.079 \| 0.115** \| -0.053 \| -0.050* \| -3.836*” |  |

*Why est_e159 is the main estimate:* Subtreatment arm effects reported in appendix.

### e160 — In t3, T_tarl versus C on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| est_e160 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL effect | Double post-lasso regression with baseline covariates, missingness indicators, strata fixed effects, and online response control |  | 0.535 |  |  |  |  | 554 | -0.100* | -0.1 | regression_coefficient |  | 0.057 |  |  | * |  | school | p. 26 ✓ “TaRL effect \| 0.084* \| -0.100* \| 0.017 \| -0.056 \| -0.064*** \| -5.531***” |  |

*Why est_e160 is the main estimate:* Subtreatment arm effects reported in appendix.

### e161 — In t3, T_tarl versus C_notarl on o38, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e161_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL−Non-TaRL (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.741 | 0.741 |  | school level | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why e161_1 is the main estimate:* Only estimate for this estimand.

### e162 — In t3, T versus C on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e162_1 | main | TABLE A6, panel A. Main treatment effect, col Reduce Disparities (3), row Treatment | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.050 | 0.05 | regression_coefficient |  | 0.04 |  |  |  |  | school level | p. 26 ✓ “Treatment 0.074* -0.084* 0.050 -0.036 -0.078*** -5.558*** (0.039) (0.046) (0.040) (0.045) (0.022) (1.862” |  |

*Why e162_1 is the main estimate:* Only estimate for this estimand.

### e163 — In t3, T_peer versus C on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e163_1 | main | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Peers effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.041 | 0.041 | regression_coefficient |  | 0.053 |  |  |  |  | school level | p. 26 ✓ “Peers effect 0.106** -0.138** 0.041 -0.047 -0.085*** -7.082*** (0.046) (0.056) (0.053) (0.056) (0.023) (2.100” |  |

*Why e163_1 is the main estimate:* Only estimate for this estimand.

### e164 — In t3, T_auth versus C on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e164_1 | main | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Authority effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.082* | 0.082 | regression_coefficient |  | 0.049 |  |  |  |  | school level | p. 26 ✓ “Authority effect 0.054 -0.046 0.082* -0.062 -0.033 -2.569 (0.048) (0.055) (0.049) (0.052) (0.028) (2.262” |  |

*Why e164_1 is the main estimate:* Only estimate for this estimand.

### e165 — In t3, T_auth versus C_peer on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e165_1 | main | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Auth−Peers (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.442 | 0.442 |  | school level | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why e165_1 is the main estimate:* Only estimate for this estimand.

### e166 — In t3, T_notarl versus C on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e166_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row Non-TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.115** | 0.115 | regression_coefficient |  | 0.051 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect 0.074 -0.079 0.115** -0.053 -0.050* -3.836* (0.049) (0.056) (0.051) (0.056) (0.028) (2.324” |  |

*Why e166_1 is the main estimate:* Only estimate for this estimand.

### e167 — In t3, T_tarl versus C on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e167_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.685 |  |  |  |  | 554 | 0.017 | 0.017 | regression_coefficient |  | 0.05 |  |  |  |  | school level | p. 26 ✓ “TaRL effect 0.084* -0.100* 0.017 -0.056 -0.064*** -5.531*** (0.046) (0.057) (0.050) (0.053) (0.025) (2.129” |  |

*Why e167_1 is the main estimate:* Only estimate for this estimand.

### e168 — In t3, T_tarl versus C_notarl on o39, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e168_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL−Non-TaRL (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.068 | 0.068 |  | school level | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why e168_1 is the main estimate:* Only estimate for this estimand.

### e169 — In t3, T versus C on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e169_1 | main | TABLE A6, panel A. Main treatment effect, col Would not Pay (4), row Treatment | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.036 | -0.036 | regression_coefficient |  | 0.045 |  |  |  |  | school level | p. 26 ✓ “Treatment 0.074* -0.084* 0.050 -0.036 -0.078*** -5.558*** (0.039) (0.046) (0.040) (0.045) (0.022) (1.862” |  |

*Why e169_1 is the main estimate:* Only estimate for this estimand.

### e170 — In t3, T_peer versus C on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e170_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Peers effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.047 | -0.047 | regression_coefficient |  | 0.056 |  |  |  |  | school level | p. 26 ✓ “Peers effect 0.106** -0.138** 0.041 -0.047 -0.085*** -7.082*** (0.046) (0.056) (0.053) (0.056) (0.023) (2.100” |  |

*Why e170_1 is the main estimate:* Only estimate for this estimand.

### e171 — In t3, T_auth versus C on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e171_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Authority effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.062 | -0.062 | regression_coefficient |  | 0.052 |  |  |  |  | school level | p. 26 ✓ “Authority effect 0.054 -0.046 0.082* -0.062 -0.033 -2.569 (0.048) (0.055) (0.049) (0.052) (0.028) (2.262” |  |

*Why e171_1 is the main estimate:* Only estimate for this estimand.

### e172 — In t3, T_auth versus C_peer on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e172_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Auth−Peers (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.81 | 0.810 |  | school level | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why e172_1 is the main estimate:* Only estimate for this estimand.

### e173 — In t3, T_notarl versus C on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e173_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row Non-TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.053 | -0.053 | regression_coefficient |  | 0.056 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect 0.074 -0.079 0.115** -0.053 -0.050* -3.836* (0.049) (0.056) (0.051) (0.056) (0.028) (2.324” |  |

*Why e173_1 is the main estimate:* Only estimate for this estimand.

### e174 — In t3, T_tarl versus C on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e174_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.346 |  |  |  |  | 554 | -0.056 | -0.056 | regression_coefficient |  | 0.053 |  |  |  |  | school level | p. 26 ✓ “TaRL effect 0.084* -0.100* 0.017 -0.056 -0.064*** -5.531*** (0.046) (0.057) (0.050) (0.053) (0.025) (2.129” |  |

*Why e174_1 is the main estimate:* Only estimate for this estimand.

### e175 — In t3, T_tarl versus C_notarl on o40, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e175_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL−Non-TaRL (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.961 | 0.961 |  | school level | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why e175_1 is the main estimate:* Only estimate for this estimand.

### e176 — In t3, T versus C on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e176_1 | main | TABLE A6, panel A. Main treatment effect, col Would Pay Market Price Or More (5), row Treatment | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.078*** | -0.078 | regression_coefficient |  | 0.022 |  |  |  |  | school level | p. 26 ✓ “Treatment 0.074* -0.084* 0.050 -0.036 -0.078*** -5.558*** (0.039) (0.046) (0.040) (0.045) (0.022) (1.862” |  |

*Why e176_1 is the main estimate:* Only estimate for this estimand.

### e177 — In t3, T_peer versus C on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e177_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Peers effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.085*** | -0.085 | regression_coefficient |  | 0.023 |  |  |  |  | school level | p. 26 ✓ “Peers effect 0.106** -0.138** 0.041 -0.047 -0.085*** -7.082*** (0.046) (0.056) (0.053) (0.056) (0.023) (2.100” |  |

*Why e177_1 is the main estimate:* Only estimate for this estimand.

### e178 — In t3, T_auth versus C on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e178_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Authority effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.033 | -0.033 | regression_coefficient |  | 0.028 |  |  |  |  | school level | p. 26 ✓ “Authority effect 0.054 -0.046 0.082* -0.062 -0.033 -2.569 (0.048) (0.055) (0.049) (0.052) (0.028) (2.262” |  |

*Why e178_1 is the main estimate:* Only estimate for this estimand.

### e179 — In t3, T_auth versus C_peer on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e179_1 | main | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Auth−Peers (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.051 | 0.051 |  | school level | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why e179_1 is the main estimate:* Only estimate for this estimand.

### e180 — In t3, T_notarl versus C on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e180_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row Non-TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.050* | -0.05 | regression_coefficient |  | 0.028 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect 0.074 -0.079 0.115** -0.053 -0.050* -3.836* (0.049) (0.056) (0.051) (0.056) (0.028) (2.324” |  |

*Why e180_1 is the main estimate:* Only estimate for this estimand.

### e181 — In t3, T_tarl versus C on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e181_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 0.112 |  |  |  |  | 554 | -0.064*** | -0.064 | regression_coefficient |  | 0.025 |  |  |  |  | school level | p. 26 ✓ “TaRL effect 0.084* -0.100* 0.017 -0.056 -0.064*** -5.531*** (0.046) (0.057) (0.050) (0.053) (0.025) (2.129” |  |

*Why e181_1 is the main estimate:* Only estimate for this estimand.

### e182 — In t3, T_tarl versus C_notarl on o41, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e182_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL−Non-TaRL (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.636 | 0.636 |  | school level | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why e182_1 is the main estimate:* Only estimate for this estimand.

### e183 — In t3, T versus C on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e183_1 | main | TABLE A6, panel A. Main treatment effect, col Price Bracket (6), row Treatment | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 18.788 |  |  |  |  | 554 | -5.558*** | -5.558 | regression_coefficient |  | 1.862 |  |  |  |  | school level | p. 26 ✓ “Treatment 0.074* -0.084* 0.050 -0.036 -0.078*** -5.558*** (0.039) (0.046) (0.040) (0.045) (0.022) (1.862” |  |

*Why e183_1 is the main estimate:* Only estimate for this estimand.

### e184 — In t3, T_peer versus C on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e184_1 | main | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Peers effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 18.788 |  |  |  |  | 554 | -7.082*** | -7.082 | regression_coefficient |  | 2.1 |  |  |  |  | school level | p. 26 ✓ “Peers effect 0.106** -0.138** 0.041 -0.047 -0.085*** -7.082*** (0.046) (0.056) (0.053) (0.056) (0.023) (2.100” |  |

*Why e184_1 is the main estimate:* Only estimate for this estimand.

### e185 — In t3, T_auth versus C on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e185_1 | main | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Authority effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 18.788 |  |  |  |  | 554 | -2.569 | -2.569 | regression_coefficient |  | 2.262 |  |  |  |  | school level | p. 26 ✓ “Authority effect 0.054 -0.046 0.082* -0.062 -0.033 -2.569 (0.048) (0.055) (0.049) (0.052) (0.028) (2.262” |  |

*Why e185_1 is the main estimate:* Only estimate for this estimand.

### e186 — In t3, T_auth versus C_peer on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e186_1 | main | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Auth−Peers (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.044 | 0.044 |  | school level | p. 26 ✓ “Auth−Peers (p-value) \| 0.282 \| 0.130 \| 0.442 \| 0.810 \| 0.051 \| 0.044” |  |

*Why e186_1 is the main estimate:* Only estimate for this estimand.

### e187 — In t3, T_notarl versus C on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e187_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row Non-TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 18.788 |  |  |  |  | 554 | -3.836* | -3.836 | regression_coefficient |  | 2.324 |  |  |  |  | school level | p. 26 ✓ “Non-TaRL effect 0.074 -0.079 0.115** -0.053 -0.050* -3.836* (0.049) (0.056) (0.051) (0.056) (0.028) (2.324” |  |

*Why e187_1 is the main estimate:* Only estimate for this estimand.

### e188 — In t3, T_tarl versus C on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e188_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL effect | Double post-lasso regression with baseline covariates, strata FE, and survey modality control |  | 18.788 |  |  |  |  | 554 | -5.531*** | -5.531 | regression_coefficient |  | 2.129 |  |  |  |  | school level | p. 26 ✓ “TaRL effect 0.084* -0.100* 0.017 -0.056 -0.064*** -5.531*** (0.046) (0.057) (0.050) (0.053) (0.025) (2.129” |  |

*Why e188_1 is the main estimate:* Only estimate for this estimand.

### e189 — In t3, T_tarl versus C_notarl on o42, for full sample.

| id | role | source | specification | n ref | mean ref | sd ref | n treat | mean treat | sd treat | n obs | effect (as printed) | value | type | units | se | ci | p | p printed | statistic | clustered on | quote | stated in the text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| e189_1 | main | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL−Non-TaRL (p-value) | p-value of the T2-T1 difference from a lincom test |  |  |  |  |  |  | 554 |  |  |  |  |  |  | 0.478 | 0.478 |  | school level | p. 26 ✓ “TaRL−Non-TaRL (p-value) \| 0.847 \| 0.741 \| 0.068 \| 0.961 \| 0.636 \| 0.478” |  |

*Why e189_1 is the main estimate:* Only estimate for this estimand.

### Effect estimates in the exhibits that belong to no estimand

- TABLE 4, Panel A and B, Columns 1 to 5, Row Treatment: Effect of treatment on Prompt Quality rubrics (t_posttest, unlisted)
- TABLE 5, Columns 1 to 5, Row Treatment: Effect of treatment on Prompt Scenarios / evaluation skills (t_posttest, unlisted)
- TABLE A4, Panels A and B, Columns 1 to 5, Rows for subtreatments: Effect of subtreatments on Prompt Quality rubrics (t_posttest, unlisted)
- TABLE A5, Panels A and B, Columns 1 to 5, Rows for subtreatments: Effect of subtreatments on Prompt Scenarios (t_posttest, unlisted)
- TABLE A7, Panels A and B, Columns 1 to 5, Rows for treatment by age: Heterogeneous effects of treatment by age on Prompt Quality (t_posttest, unlisted)

*Pass c was asked in 5 request(s) of 40, 40, 40, 40, 29 estimands.*

## d. Study, task and arm variables

| field | value |
|---|---|
| scale | "micro" (p. 4 ✓) |
| research_design | "field_rct" (p. 4 ✓) |
| identification_strategy | "random_assignment" (p. 9 ✓) |
| experimental_design | "across_person" (p. 9 ✓) |
| unit_of_analysis | "individual" (p. 9 ✓) |
| data_source | ["experimental_data", "public_admin_data"] (p. 9 ✓) |
| period_start_year | 2025 (p. 7 ✓) |
| period_start_month | 3 |
| period_end_year | 2025 (p. 9 ✓) |
| period_end_month | 12 |
| sample_size | 1269 (p. 4 ✓) |
| preregistered | "yes" (p. 3 ✓) |
| incentivized | "not_stated" (p. 9 ✓) |
| focus_topic | "productivity" (p. 4 ✓) |
| focus_topic_secondary | ["inequality"] (p. 12 ✓) |
| focus_dimension | ["supply"] (p. 4 ✓) |
| study_notes | null |

### Task T1

| field | value |
|---|---|
| task_id | "T1" |
| task_name | "AI adoption and usage" |
| task_label | "other" [proposed: technology adoption] (p. 4 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 10 ✓) |
| task_embodiment | "remote" (p. 10 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 609 (p. 4 ✓) |
| arm_description | "No intervention, but retained access to publicly available AI tools." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Peer message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | "Serves as a reference arm within the treated sample for cross-randomization tests." |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Non-TaRL message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Main Treatment" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 660 (p. 4 ✓) |
| arm_description | "One-day, in-person training, a Microsoft Copilot license, and eight months of WhatsApp-based follow-up." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Peer message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Authority message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to authority messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by an education specialist." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Non-TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages emphasizing teaching at the right level." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T2

| field | value |
|---|---|
| task_id | "T2" |
| task_name | "Time allocation on professional tasks" |
| task_label | "other" [proposed: time allocation across teaching tasks] (p. 11 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 609 (p. 4 ✓) |
| arm_description | "No intervention, but retained access to publicly available AI tools." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Peer message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | "Serves as a reference arm within the treated sample for cross-randomization tests." |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Non-TaRL message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Main Treatment" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 660 (p. 4 ✓) |
| arm_description | "One-day, in-person training, a Microsoft Copilot license, and eight months of WhatsApp-based follow-up." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Peer message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Authority message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to authority messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by an education specialist." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Non-TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages emphasizing teaching at the right level." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T3

| field | value |
|---|---|
| task_id | "T3" |
| task_name | "Beliefs about AI equity" |
| task_label | "other" [proposed: survey responses on beliefs] (p. 12 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 12 ✓) |
| task_embodiment | "remote" (p. 12 ✓) |
| task_notes | null |

**Arm C**

| field | value |
|---|---|
| arm_id | "C" |
| arm_label | "Control" |
| is_baseline | true |
| control_type | "no_ai_concurrent" (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 609 (p. 4 ✓) |
| arm_description | "No intervention, but retained access to publicly available AI tools." (p. 4 ✓) |
| arm_notes | null |
| ai_model | null (p. 4 ✓) |
| ai_role | "none" (p. 4 ✓) |
| is_agentic | null (p. 4 ✓) |
| ai_measure | null (p. 4 ✓) |

**Arm C2**

| field | value |
|---|---|
| arm_id | "C2" |
| arm_label | "Peer message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | "Serves as a reference arm within the treated sample for cross-randomization tests." |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm C3**

| field | value |
|---|---|
| arm_id | "C3" |
| arm_label | "Non-TaRL message (reference)" |
| is_baseline | true |
| control_type | "other_ai" (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T1**

| field | value |
|---|---|
| arm_id | "T1" |
| arm_label | "Main Treatment" |
| is_baseline | false |
| control_type | null (p. 4 ✓) |
| sample_population | "Sixth-grade public school teachers" (p. 4 ✓) |
| sample_population_type | "professionals_in_domain" (p. 4 ✓) |
| sample_expertise | "expert" (p. 4 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | 660 (p. 4 ✓) |
| arm_description | "One-day, in-person training, a Microsoft Copilot license, and eight months of WhatsApp-based follow-up." (p. 4 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 4 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T2**

| field | value |
|---|---|
| arm_id | "T2" |
| arm_label | "Peer message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to peer messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by a peer teacher." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T3**

| field | value |
|---|---|
| arm_id | "T3" |
| arm_label | "Authority message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to authority messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages sent by an education specialist." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T4**

| field | value |
|---|---|
| arm_id | "T4" |
| arm_label | "Non-TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to non-TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages with general AI-use support without TaRL emphasis." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

**Arm T5**

| field | value |
|---|---|
| arm_id | "T5" |
| arm_label | "TaRL message" |
| is_baseline | false |
| control_type | null (p. 6 ✓) |
| sample_population | "Sixth-grade public school teachers assigned to TaRL messages" (p. 8 ✓) |
| sample_population_type | "professionals_in_domain" (p. 8 ✓) |
| sample_expertise | "expert" (p. 8 ✓) |
| sample_representativeness | "population_wide" (p. 4 ✓) |
| countries | ["Peru"] (p. 4 ✓) |
| n_arm | null (p. 6 ✓) |
| arm_description | "WhatsApp follow-up messages emphasizing teaching at the right level." (p. 6 ✓) |
| arm_notes | null |
| ai_model | "Microsoft Copilot" (p. 7 ✓) |
| ai_role | "open_ended_assistance" (p. 4 ✓) |
| is_agentic | false (p. 4 ✓) |
| ai_measure | "experimental_access" (p. 7 ✓) |

### Task T4

| field | value |
|---|---|
| task_id | "T4" |
| task_name | "Endline survey prompt skills test" |
| task_label | "writing" (p. 11 ✓) |
| soc_major_group | "25" (p. 4 ✓) |
| task_structure | "open_ended" (p. 11 ✓) |
| task_embodiment | "remote" (p. 11 ✓) |
| task_notes | "Prompt test was completed without AI assistance." |

## The assembled record and its checks

4 task(s), 24 arm(s), 270 result row(s) (81 reference-arm rows, 270 marked main). Quotes found: 793/793.

### Result rows

| task | arm | vs | measure | subgroup | horizon | role | main | n | mean | sd | effect | se | p | source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T1 | C |  | Attended training | full sample |  | reference | ✓ |  | 0.128 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Attended training (1), row Treatment |
| T1 | T1 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.488*** | 0.035 | *** | TABLE 2, panel A. Main treatment effect, col Attended training (1), row Treatment |
| T1 | T2 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.497*** | 0.047 | *** | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row Peers effect |
| T1 | T3 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.514*** | 0.042 | *** | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row Authority effect |
| T1 | C2 |  | Attended training | full sample |  | reference | ✓ |  | 0.128 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row p-value Auth−Peers |
| T1 | T3 | C2 | Attended training | full sample |  | main | ✓ |  |  |  |  |  | 0.759 | TABLE 2, panel B. Authority cross-randomization, col Attended training (1), row p-value Auth−Peers |
| T1 | T4 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.497*** | 0.045 | *** | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row Non-TaRL effect |
| T1 | T5 | C | Attended training | full sample |  | main | ✓ |  |  |  | 0.513*** | 0.045 | *** | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row TaRL effect |
| T1 | C3 |  | Attended training | full sample |  | reference | ✓ |  | 0.128 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Attended training | full sample |  | main | ✓ |  |  |  |  |  | 0.779 | TABLE 2, panel C. TaRL cross-randomization, col Attended training (1), row p-value TaRL−No-TaRL |
| T1 | C |  | Active user | full sample |  | reference | ✓ |  | 0.028 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Active user (2), row Treatment |
| T1 | T1 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.204*** | 0.021 | *** | TABLE 2, panel A. Main treatment effect, col Active user (2), row Treatment |
| T1 | T2 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.164*** | 0.027 | *** | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row Peers effect |
| T1 | T3 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.265*** | 0.031 | *** | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row Authority effect |
| T1 | C2 |  | Active user | full sample |  | reference | ✓ |  | 0.028 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row p-value Auth−Peers |
| T1 | T3 | C2 | Active user | full sample |  | main | ✓ |  |  |  |  |  | 0.011 | TABLE 2, panel B. Authority cross-randomization, col Active user (2), row p-value Auth−Peers |
| T1 | T4 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.209*** | 0.028 | *** | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row Non-TaRL effect |
| T1 | T5 | C | Active user | full sample |  | main | ✓ |  |  |  | 0.220*** | 0.03 | *** | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row TaRL effect |
| T1 | C3 |  | Active user | full sample |  | reference | ✓ |  | 0.028 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Active user | full sample |  | main | ✓ |  |  |  |  |  | 0.776 | TABLE 2, panel C. TaRL cross-randomization, col Active user (2), row p-value TaRL−No-TaRL |
| T1 | C |  | Active weeks | full sample |  | reference | ✓ |  | 0.337 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Active weeks (3), row Treatment |
| T1 | T1 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.154*** | 0.341 | *** | TABLE 2, panel A. Main treatment effect, col Active weeks (3), row Treatment |
| T1 | T2 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 2.427*** | 0.424 | *** | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row Peers effect |
| T1 | T3 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 4.234*** | 0.517 | *** | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row Authority effect |
| T1 | C2 |  | Active weeks | full sample |  | reference | ✓ |  | 0.337 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row p-value Auth−Peers |
| T1 | T3 | C2 | Active weeks | full sample |  | main | ✓ |  |  |  |  |  | 0.005 | TABLE 2, panel B. Authority cross-randomization, col Active weeks (3), row p-value Auth−Peers |
| T1 | T4 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.368*** | 0.457 | *** | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row Non-TaRL effect |
| T1 | T5 | C | Active weeks | full sample |  | main | ✓ |  |  |  | 3.303*** | 0.507 | *** | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row TaRL effect |
| T1 | C3 |  | Active weeks | full sample |  | reference | ✓ |  | 0.337 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Active weeks | full sample |  | main | ✓ |  |  |  |  |  | 0.923 | TABLE 2, panel C. TaRL cross-randomization, col Active weeks (3), row p-value TaRL−No-TaRL |
| T1 | C |  | Responded endline | full sample |  | reference | ✓ |  | 0.47 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Responded endline (4), row Treatment |
| T1 | T1 | C | Responded endline | full sample |  | main | ✓ |  |  |  | 0.019 | 0.031 |  | TABLE 2, panel A. Main treatment effect, col Responded endline (4), row Treatment |
| T1 | T2 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.011 | 0.04 |  | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row Peers effect |
| T1 | T3 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.008 | 0.04 |  | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row Authority effect |
| T1 | C2 |  | Responded endline | full sample |  | reference | ✓ |  | 0.47 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row p-value Auth−Peers |
| T1 | T3 | C2 | Responded endline | full sample |  | main | ✓ |  |  |  |  |  | 0.954 | TABLE 2, panel B. Authority cross-randomization, col Responded endline (4), row p-value Auth−Peers |
| T1 | T4 | C | Responded endline | full sample |  | main | ✓ |  |  |  | -0.032 | 0.039 |  | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row Non-TaRL effect |
| T1 | T5 | C | Responded endline | full sample |  | main | ✓ |  |  |  | 0.012 | 0.04 |  | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row TaRL effect |
| T1 | C3 |  | Responded endline | full sample |  | reference | ✓ |  | 0.47 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Responded endline | full sample |  | main | ✓ |  |  |  |  |  | 0.343 | TABLE 2, panel C. TaRL cross-randomization, col Responded endline (4), row p-value TaRL−No-TaRL |
| T1 | C |  | Copilot most used AI | full sample |  | reference | ✓ |  | 0.096 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment |
| T1 | T1 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.293*** | 0.035 | *** | TABLE 2, panel A. Main treatment effect, col Copilot most used AI (5), row Treatment |
| T1 | T2 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.254*** | 0.047 | *** | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Peers effect |
| T1 | T3 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.368*** | 0.047 | *** | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row Authority effect |
| T1 | C2 |  | Copilot most used AI | full sample |  | reference | ✓ |  | 0.096 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row p-value Auth−Peers |
| T1 | T3 | C2 | Copilot most used AI | full sample |  | main | ✓ |  |  |  |  |  | 0.049 | TABLE 2, panel B. Authority cross-randomization, col Copilot most used AI (5), row p-value Auth−Peers |
| T1 | T4 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.349*** | 0.045 | *** | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row Non-TaRL effect |
| T1 | T5 | C | Copilot most used AI | full sample |  | main | ✓ |  |  |  | 0.286*** | 0.049 | *** | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row TaRL effect |
| T1 | C3 |  | Copilot most used AI | full sample |  | reference | ✓ |  | 0.096 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Copilot most used AI | full sample |  | main | ✓ |  |  |  |  |  | 0.29 | TABLE 2, panel C. TaRL cross-randomization, col Copilot most used AI (5), row p-value TaRL−No-TaRL |
| T1 | C |  | Tasks Index | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment |
| T1 | T1 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.214** | 0.096 | ** | TABLE 2, panel A. Main treatment effect, col Tasks Index (6), row Treatment |
| T1 | T2 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.267** | 0.128 | ** | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row Peers effect |
| T1 | T3 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.205* | 0.109 | * | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row Authority effect |
| T1 | C2 |  | Tasks Index | full sample |  | reference | ✓ |  | 0.0 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row p-value Auth−Peers |
| T1 | T3 | C2 | Tasks Index | full sample |  | main | ✓ |  |  |  |  |  | 0.623 | TABLE 2, panel B. Authority cross-randomization, col Tasks Index (6), row p-value Auth−Peers |
| T1 | T4 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.254** | 0.117 | ** | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row Non-TaRL effect |
| T1 | T5 | C | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.217* | 0.119 |  | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row TaRL effect |
| T1 | C3 |  | Tasks Index | full sample |  | reference | ✓ |  | -0.0 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Tasks Index | full sample |  | main | ✓ |  |  |  | 0.769 |  | 0.769 | TABLE 2, panel C. TaRL cross-randomization, col Tasks Index (6), row p-value TaRL−No-TaRL |
| T1 | C |  | Personal >= Prof | full sample |  | reference | ✓ |  | 0.619 |  |  |  |  | TABLE 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment |
| T1 | T1 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.172*** | 0.049 |  | TABLE 2, panel A. Main treatment effect, col Personal ≥ Prof (7), row Treatment |
| T1 | T2 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.116* | 0.062 |  | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Peers effect |
| T1 | T3 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.173*** | 0.058 |  | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row Authority effect |
| T1 | C2 |  | Personal >= Prof | full sample |  | reference | ✓ |  | 0.619 |  |  |  |  | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row p-value Auth−Peers |
| T1 | T3 | C2 | Personal >= Prof | full sample |  | main | ✓ |  |  |  | 0.397 |  | 0.397 | TABLE 2, panel B. Authority cross-randomization, col Personal ≥ Prof (7), row p-value Auth−Peers |
| T1 | T4 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.123* | 0.064 |  | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row Non-TaRL effect |
| T1 | T5 | C | Personal >= Prof | full sample |  | main | ✓ |  |  |  | -0.164*** | 0.057 |  | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row TaRL effect |
| T1 | C3 |  | Personal >= Prof | full sample |  | reference | ✓ |  | 0.619 |  |  |  |  | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row p-value TaRL−No-TaRL |
| T1 | T5 | C3 | Personal >= Prof | full sample |  | main | ✓ |  |  |  | 0.550 |  | 0.55 | TABLE 2, panel C. TaRL cross-randomization, col Personal ≥ Prof (7), row p-value TaRL−No-TaRL |
| T2 | C |  | Reported performing Lesson Plan | full sample |  | reference | ✓ |  | 0.853 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment |
| T2 | T1 | C | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | -0.004 | 0.032 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Lesson Plan (1), row Treatment |
| T2 | T2 | C | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | -0.020 | 0.041 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Peers effect |
| T2 | T3 | C | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | -0.001 | 0.034 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Authority effect |
| T2 | C2 |  | Reported performing Lesson Plan | full sample |  | reference | ✓ |  | 0.853 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | 0.622 |  | 0.622 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | -0.040 | 0.038 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | 0.015 | 0.037 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect |
| T2 | C3 |  | Reported performing Lesson Plan | full sample |  | reference | ✓ |  | 0.853 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Lesson Plan | full sample |  | main | ✓ |  |  |  | 0.153 |  | 0.153 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Diff. Materials | full sample |  | reference | ✓ |  | 0.829 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Diff. Materials (2), row Treatment |
| T2 | T1 | C | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | -0.069** | 0.034 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Diff. Materials (2), row Treatment |
| T2 | T2 | C | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | -0.089** | 0.044 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Peers effect |
| T2 | T3 | C | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | -0.063 | 0.039 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Authority effect |
| T2 | C2 |  | Reported performing Diff. Materials | full sample |  | reference | ✓ |  | 0.829 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | 0.562 |  | 0.562 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | -0.081* | 0.043 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | -0.071* | 0.041 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect |
| T2 | C3 |  | Reported performing Diff. Materials | full sample |  | reference | ✓ |  | 0.829 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Diff. Materials | full sample |  | main | ✓ |  |  |  | 0.827 |  | 0.827 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Design Evaluation | full sample |  | reference | ✓ |  | 0.843 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Design Evaluation (3), row Treatment |
| T2 | T1 | C | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | -0.024 | 0.034 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Design Evaluation (3), row Treatment |
| T2 | T2 | C | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | -0.040 | 0.043 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Peers effect |
| T2 | T3 | C | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | -0.003 | 0.039 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Authority effect |
| T2 | C2 |  | Reported performing Design Evaluation | full sample |  | reference | ✓ |  | 0.843 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | 0.382 |  | 0.382 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | -0.040 | 0.043 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | -0.005 | 0.041 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect |
| T2 | C3 |  | Reported performing Design Evaluation | full sample |  | reference | ✓ |  | 0.843 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Design Evaluation | full sample |  | main | ✓ |  |  |  | 0.439 |  | 0.439 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Grading | full sample |  | reference | ✓ |  | 0.794 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Grading (4), row Treatment |
| T2 | T1 | C | Reported performing Grading | full sample |  | main | ✓ |  |  |  | -0.017 | 0.038 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Grading (4), row Treatment |
| T2 | T2 | C | Reported performing Grading | full sample |  | main | ✓ |  |  |  | -0.015 | 0.047 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Peers effect |
| T2 | T3 | C | Reported performing Grading | full sample |  | main | ✓ |  |  |  | -0.018 | 0.044 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Authority effect |
| T2 | C2 |  | Reported performing Grading | full sample |  | reference | ✓ |  | 0.794 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Grading | full sample |  | main | ✓ |  |  |  | 0.945 |  | 0.945 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Grading | full sample |  | main | ✓ |  |  |  | -0.057 | 0.047 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Grading | full sample |  | main | ✓ |  |  |  | 0.019 | 0.043 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL effect |
| T2 | C3 |  | Reported performing Grading | full sample |  | reference | ✓ |  | 0.794 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Grading | full sample |  | main | ✓ |  |  |  | 0.126 |  | 0.126 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Collab Work | full sample |  | reference | ✓ |  | 0.797 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Collab Work (5), row Treatment |
| T2 | T1 | C | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  | -0.023 | 0.036 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Collab Work (5), row Treatment |
| T2 | T2 | C | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  | -0.017 | 0.045 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Peers effect |
| T2 | T3 | C | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  | -0.043 | 0.045 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Authority effect |
| T2 | C2 |  | Reported performing Collab Work | full sample |  | reference | ✓ |  | 0.797 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  |  |  | 0.602 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  | -0.029 | 0.047 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  | -0.032 | 0.044 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL effect |
| T2 | C3 |  | Reported performing Collab Work | full sample |  | reference | ✓ |  | 0.797 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Collab Work | full sample |  | main | ✓ |  |  |  |  |  | 0.96 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Admin Work | full sample |  | reference | ✓ |  | 0.675 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Admin Work (6), row Treatment |
| T2 | T1 | C | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  | -0.046 | 0.041 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Admin Work (6), row Treatment |
| T2 | T2 | C | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  | -0.029 | 0.052 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Peers effect |
| T2 | T3 | C | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  | -0.086 | 0.053 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Authority effect |
| T2 | C2 |  | Reported performing Admin Work | full sample |  | reference | ✓ |  | 0.675 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  |  |  | 0.326 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  | -0.046 | 0.054 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  | -0.068 | 0.052 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL effect |
| T2 | C3 |  | Reported performing Admin Work | full sample |  | reference | ✓ |  | 0.675 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Admin Work | full sample |  | main | ✓ |  |  |  |  |  | 0.707 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Reported performing Comm w/ Parents | full sample |  | reference | ✓ |  | 0.822 |  |  |  |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Comm w/ Parents (7), row Treatment |
| T2 | T1 | C | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.018 | 0.033 |  | TABLE 3, panel A. Reported last time activity was performed, endline, col Comm w/ Parents (7), row Treatment |
| T2 | T2 | C | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.032 | 0.042 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect |
| T2 | T3 | C | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.015 | 0.038 |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect |
| T2 | C2 |  | Reported performing Comm w/ Parents | full sample |  | reference | ✓ |  | 0.822 |  |  |  |  | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  |  |  | 0.687 | TABLE A3, panel IA. Reported last time activity was performed – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) |
| T2 | T4 | C | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.024 | 0.042 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect |
| T2 | T5 | C | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.024 | 0.039 |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect |
| T2 | C3 |  | Reported performing Comm w/ Parents | full sample |  | reference | ✓ |  | 0.822 |  |  |  |  | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Reported performing Comm w/ Parents | full sample |  | main | ✓ |  |  |  |  |  | 0.998 | TABLE A3, panel IB. Reported last time activity was performed – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Lesson Plan | full sample |  | reference | ✓ |  | 71.182 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment |
| T2 | T1 | C | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  | 1.653 | 6.237 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Lesson Plan (1), row Treatment |
| T2 | T2 | C | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  | -3.265 | 7.524 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Peers effect |
| T2 | T3 | C | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  | 2.890 | 8.14 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Authority effect |
| T2 | C2 |  | Time spent on Lesson Plan | full sample |  | reference | ✓ |  | 71.182 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  |  |  | 0.463 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Lesson Plan (1), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  | 3.699 | 9.067 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  | -3.464 | 7.139 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL effect |
| T2 | C3 |  | Time spent on Lesson Plan | full sample |  | reference | ✓ |  | 71.182 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Lesson Plan | full sample |  | main | ✓ |  |  |  |  |  | 0.441 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Lesson Plan (1), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Diff. Materials | full sample |  | reference | ✓ |  | 60.808 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Diff. Materials (2), row Treatment |
| T2 | T1 | C | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  | -4.385 | 5.211 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Diff. Materials (2), row Treatment |
| T2 | T2 | C | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  | -6.315 | 7.024 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Peers effect |
| T2 | T3 | C | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  | -8.083 | 6.786 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Authority effect |
| T2 | C2 |  | Time spent on Diff. Materials | full sample |  | reference | ✓ |  | 60.808 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  |  |  | 0.8 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Diff. Materials (2), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  | -6.027 | 7.392 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  | -8.235 | 6.516 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL effect |
| T2 | C3 |  | Time spent on Diff. Materials | full sample |  | reference | ✓ |  | 60.808 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Diff. Materials | full sample |  | main | ✓ |  |  |  |  |  | 0.757 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Diff. Materials (2), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Design Evaluation | full sample |  | reference | ✓ |  | 49.524 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Design Evaluation (3), row Treatment |
| T2 | T1 | C | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  | -1.737 | 5.371 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Design Evaluation (3), row Treatment |
| T2 | T2 | C | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  | -6.200 | 7.607 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Peers effect |
| T2 | T3 | C | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  | -1.346 | 7.382 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Authority effect |
| T2 | C2 |  | Time spent on Design Evaluation | full sample |  | reference | ✓ |  | 49.524 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  |  |  | 0.504 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Design Evaluation (3), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  | -4.570 | 7.625 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  | -3.019 | 7.499 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL effect |
| T2 | C3 |  | Time spent on Design Evaluation | full sample |  | reference | ✓ |  | 49.524 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Design Evaluation | full sample |  | main | ✓ |  |  |  |  |  | 0.837 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Design Evaluation (3), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Grading | full sample |  | reference | ✓ |  | 76.801 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Grading (4), row Treatment |
| T2 | T1 | C | Time spent on Grading | full sample |  | main | ✓ |  |  |  | 0.541 | 7.593 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Grading (4), row Treatment |
| T2 | T2 | C | Time spent on Grading | full sample |  | main | ✓ |  |  |  | 0.329 | 9.665 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Peers effect |
| T2 | T3 | C | Time spent on Grading | full sample |  | main | ✓ |  |  |  | -0.089 | 10.122 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Authority effect |
| T2 | C2 |  | Time spent on Grading | full sample |  | reference | ✓ |  | 76.801 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Grading | full sample |  | main | ✓ |  |  |  |  |  | 0.967 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Grading (4), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Grading | full sample |  | main | ✓ |  |  |  | -5.179 | 10.386 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Grading | full sample |  | main | ✓ |  |  |  | 4.693 | 9.426 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL effect |
| T2 | C3 |  | Time spent on Grading | full sample |  | reference | ✓ |  | 76.801 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Grading | full sample |  | main | ✓ |  |  |  |  |  | 0.332 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Grading (4), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Collab Work | full sample |  | reference | ✓ |  | 72.944 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Collab Work (5), row Treatment |
| T2 | T1 | C | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  | 4.738 | 7.166 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Collab Work (5), row Treatment |
| T2 | T2 | C | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  | 6.002 | 9.082 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Peers effect |
| T2 | T3 | C | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  | 3.718 | 9.71 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Authority effect |
| T2 | C2 |  | Time spent on Collab Work | full sample |  | reference | ✓ |  | 72.944 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  |  |  | 0.836 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Collab Work (5), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  | 8.459 | 10.157 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  | 1.720 | 9.145 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL effect |
| T2 | C3 |  | Time spent on Collab Work | full sample |  | reference | ✓ |  | 72.944 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Collab Work | full sample |  | main | ✓ |  |  |  |  |  | 0.566 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Collab Work (5), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Admin Work | full sample |  | reference | ✓ |  | 60.052 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Admin Work (6), row Treatment |
| T2 | T1 | C | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  | -7.668 | 6.641 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Admin Work (6), row Treatment |
| T2 | T2 | C | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  | -3.122 | 8.962 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Peers effect |
| T2 | T3 | C | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  | -11.143 | 9.096 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Authority effect |
| T2 | C2 |  | Time spent on Admin Work | full sample |  | reference | ✓ |  | 60.052 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  |  |  | 0.373 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Admin Work (6), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  | -3.565 | 9.618 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  | -10.322 | 8.701 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL effect |
| T2 | C3 |  | Time spent on Admin Work | full sample |  | reference | ✓ |  | 60.052 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Admin Work | full sample |  | main | ✓ |  |  |  |  |  | 0.47 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Admin Work (6), row TaRL−Non-TaRL (p-value) |
| T2 | C |  | Time spent on Comm w/ Parents | full sample |  | reference | ✓ |  | 28.962 |  |  |  |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Comm w/ Parents (7), row Treatment |
| T2 | T1 | C | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  | 2.914 | 4.466 |  | TABLE 3, panel B. Time it took to perform last time they did, in minutes, col Comm w/ Parents (7), row Treatment |
| T2 | T2 | C | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  | 7.366 | 6.979 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Peers effect |
| T2 | T3 | C | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  | -0.256 | 5.201 |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Authority effect |
| T2 | C2 |  | Time spent on Comm w/ Parents | full sample |  | reference | ✓ |  | 28.962 |  |  |  |  | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) |
| T2 | T3 | C2 | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  |  |  | 0.289 | TABLE A3, panel IIA. Time it took to perform last time they did, in minutes – Authority cross-randomization, col Comm w/ Parents (7), row Auth−Peers (p-value) |
| T2 | T4 | C | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  | 2.633 | 5.358 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row Non-TaRL effect |
| T2 | T5 | C | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  | 4.249 | 6.711 |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL effect |
| T2 | C3 |  | Time spent on Comm w/ Parents | full sample |  | reference | ✓ |  | 28.962 |  |  |  |  | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) |
| T2 | T5 | C3 | Time spent on Comm w/ Parents | full sample |  | main | ✓ |  |  |  |  |  | 0.819 | TABLE A3, panel IIB. Time it took to perform last time they did, in minutes – TaRL cross-randomization, col Comm w/ Parents (7), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Benefits Particular Group | full sample |  | reference | ✓ |  | 0.654 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment |
| T3 | T1 | C | Benefits Particular Group | full sample |  | main | ✓ |  |  |  | 0.074* | 0.039 | * | TABLE A6, panel A. Main treatment effect, col Benefits Particular Group (1), row Treatment |
| T3 | T2 | C | Benefits Particular Group | full sample |  | main | ✓ |  |  |  | 0.106** | 0.046 | ** | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Peers effect |
| T3 | T3 | C | Benefits Particular Group | full sample |  | main | ✓ |  |  |  | 0.054 | 0.048 |  | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Authority effect |
| T3 | C2 |  | Benefits Particular Group | full sample |  | reference | ✓ |  | 0.654 |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Benefits Particular Group | full sample |  | main | ✓ |  |  |  |  |  | 0.282 | TABLE A6, panel B. Authority cross-randomization, col Benefits Particular Group (1), row Auth−Peers (p-value) |
| T3 | T4 | C | Benefits Particular Group | full sample |  | main | ✓ |  |  |  | 0.074 | 0.049 |  | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row Non-TaRL effect |
| T3 | T5 | C | Benefits Particular Group | full sample |  | main | ✓ |  |  |  | 0.084* | 0.046 | * | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL effect |
| T3 | C3 |  | Benefits Particular Group | full sample |  | reference | ✓ |  | 0.654 |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Benefits Particular Group | full sample |  | main | ✓ |  |  |  |  |  | 0.847 | TABLE A6, panel C. TaRL cross-randomization, col Benefits Particular Group (1), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Benefits Everyone | full sample |  | reference | ✓ |  | 0.535 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Benefits Everyone (2), row Treatment |
| T3 | T1 | C | Benefits Everyone | full sample |  | main | ✓ |  |  |  | -0.084* | 0.046 | * | TABLE A6, panel A. Main treatment effect, col Benefits Everyone (2), row Treatment |
| T3 | T2 | C | Benefits Everyone | full sample |  | main | ✓ |  |  |  | -0.138** | 0.056 | ** | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Peers effect |
| T3 | T3 | C | Benefits Everyone | full sample |  | main | ✓ |  |  |  | -0.046 | 0.055 |  | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Authority effect |
| T3 | C2 |  | Benefits Everyone | full sample |  | reference | ✓ |  | 0.535 |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Benefits Everyone | full sample |  | main | ✓ |  |  |  |  |  | 0.13 | TABLE A6, panel B. Authority cross-randomization, col Benefits Everyone (2), row Auth−Peers (p-value) |
| T3 | T4 | C | Benefits Everyone | full sample |  | main | ✓ |  |  |  | -0.079 | 0.056 |  | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row Non-TaRL effect |
| T3 | T5 | C | Benefits Everyone | full sample |  | main | ✓ |  |  |  | -0.100* | 0.057 | * | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL effect |
| T3 | C3 |  | Benefits Everyone | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Benefits Everyone | full sample |  | main | ✓ |  |  |  |  |  | 0.741 | TABLE A6, panel C. TaRL cross-randomization, col Benefits Everyone (2), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Reduce Disparities | full sample |  | reference | ✓ |  | 0.685 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Reduce Disparities (3), row Treatment |
| T3 | T1 | C | Reduce Disparities | full sample |  | main | ✓ |  |  |  | 0.050 | 0.04 |  | TABLE A6, panel A. Main treatment effect, col Reduce Disparities (3), row Treatment |
| T3 | T2 | C | Reduce Disparities | full sample |  | main | ✓ |  |  |  | 0.041 | 0.053 |  | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Peers effect |
| T3 | T3 | C | Reduce Disparities | full sample |  | main | ✓ |  |  |  | 0.082* | 0.049 |  | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Authority effect |
| T3 | C2 |  | Reduce Disparities | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Reduce Disparities | full sample |  | main | ✓ |  |  |  |  |  | 0.442 | TABLE A6, panel B. Authority cross-randomization, col Reduce Disparities (3), row Auth−Peers (p-value) |
| T3 | T4 | C | Reduce Disparities | full sample |  | main | ✓ |  |  |  | 0.115** | 0.051 |  | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row Non-TaRL effect |
| T3 | T5 | C | Reduce Disparities | full sample |  | main | ✓ |  |  |  | 0.017 | 0.05 |  | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL effect |
| T3 | C3 |  | Reduce Disparities | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Reduce Disparities | full sample |  | main | ✓ |  |  |  |  |  | 0.068 | TABLE A6, panel C. TaRL cross-randomization, col Reduce Disparities (3), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Would not Pay | full sample |  | reference | ✓ |  | 0.346 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Would not Pay (4), row Treatment |
| T3 | T1 | C | Would not Pay | full sample |  | main | ✓ |  |  |  | -0.036 | 0.045 |  | TABLE A6, panel A. Main treatment effect, col Would not Pay (4), row Treatment |
| T3 | T2 | C | Would not Pay | full sample |  | main | ✓ |  |  |  | -0.047 | 0.056 |  | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Peers effect |
| T3 | T3 | C | Would not Pay | full sample |  | main | ✓ |  |  |  | -0.062 | 0.052 |  | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Authority effect |
| T3 | C2 |  | Would not Pay | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Would not Pay | full sample |  | main | ✓ |  |  |  |  |  | 0.81 | TABLE A6, panel B. Authority cross-randomization, col Would not Pay (4), row Auth−Peers (p-value) |
| T3 | T4 | C | Would not Pay | full sample |  | main | ✓ |  |  |  | -0.053 | 0.056 |  | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row Non-TaRL effect |
| T3 | T5 | C | Would not Pay | full sample |  | main | ✓ |  |  |  | -0.056 | 0.053 |  | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL effect |
| T3 | C3 |  | Would not Pay | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Would not Pay | full sample |  | main | ✓ |  |  |  |  |  | 0.961 | TABLE A6, panel C. TaRL cross-randomization, col Would not Pay (4), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Would Pay Market Price Or More | full sample |  | reference | ✓ |  | 0.112 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Would Pay Market Price Or More (5), row Treatment |
| T3 | T1 | C | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  | -0.078*** | 0.022 |  | TABLE A6, panel A. Main treatment effect, col Would Pay Market Price Or More (5), row Treatment |
| T3 | T2 | C | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  | -0.085*** | 0.023 |  | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Peers effect |
| T3 | T3 | C | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  | -0.033 | 0.028 |  | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Authority effect |
| T3 | C2 |  | Would Pay Market Price Or More | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  |  |  | 0.051 | TABLE A6, panel B. Authority cross-randomization, col Would Pay Market Price Or More (5), row Auth−Peers (p-value) |
| T3 | T4 | C | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  | -0.050* | 0.028 |  | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row Non-TaRL effect |
| T3 | T5 | C | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  | -0.064*** | 0.025 |  | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL effect |
| T3 | C3 |  | Would Pay Market Price Or More | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Would Pay Market Price Or More | full sample |  | main | ✓ |  |  |  |  |  | 0.636 | TABLE A6, panel C. TaRL cross-randomization, col Would Pay Market Price Or More (5), row TaRL−Non-TaRL (p-value) |
| T3 | C |  | Price Bracket | full sample |  | reference | ✓ |  | 18.788 |  |  |  |  | TABLE A6, panel A. Main treatment effect, col Price Bracket (6), row Treatment |
| T3 | T1 | C | Price Bracket | full sample |  | main | ✓ |  |  |  | -5.558*** | 1.862 |  | TABLE A6, panel A. Main treatment effect, col Price Bracket (6), row Treatment |
| T3 | T2 | C | Price Bracket | full sample |  | main | ✓ |  |  |  | -7.082*** | 2.1 |  | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Peers effect |
| T3 | T3 | C | Price Bracket | full sample |  | main | ✓ |  |  |  | -2.569 | 2.262 |  | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Authority effect |
| T3 | C2 |  | Price Bracket | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Auth−Peers (p-value) |
| T3 | T3 | C2 | Price Bracket | full sample |  | main | ✓ |  |  |  |  |  | 0.044 | TABLE A6, panel B. Authority cross-randomization, col Price Bracket (6), row Auth−Peers (p-value) |
| T3 | T4 | C | Price Bracket | full sample |  | main | ✓ |  |  |  | -3.836* | 2.324 |  | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row Non-TaRL effect |
| T3 | T5 | C | Price Bracket | full sample |  | main | ✓ |  |  |  | -5.531*** | 2.129 |  | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL effect |
| T3 | C3 |  | Price Bracket | full sample |  | reference | ✓ |  |  |  |  |  |  | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL−Non-TaRL (p-value) |
| T3 | T5 | C3 | Price Bracket | full sample |  | main | ✓ |  |  |  |  |  | 0.478 | TABLE A6, panel C. TaRL cross-randomization, col Price Bracket (6), row TaRL−Non-TaRL (p-value) |

### Checks: 66 failing, 681 warnings

- **fail** `study.period_end_year` number_not_in_quote: period_end_year = 2025 does not appear in its quote
- **fail** `tasks[0].results[4].stats:mean` number_not_in_quote: mean = 0.128 does not appear in its quote
- **fail** `tasks[0].results[8].stats:mean` number_not_in_quote: mean = 0.128 does not appear in its quote
- **fail** `tasks[0].results[10].stats:mean` number_not_in_quote: mean = 0.028 does not appear in its quote
- **fail** `tasks[0].results[14].stats:mean` number_not_in_quote: mean = 0.028 does not appear in its quote
- **fail** `tasks[0].results[18].stats:mean` number_not_in_quote: mean = 0.028 does not appear in its quote
- **fail** `tasks[0].results[24].stats:mean` number_not_in_quote: mean = 0.337 does not appear in its quote
- **fail** `tasks[0].results[28].stats:mean` number_not_in_quote: mean = 0.337 does not appear in its quote
- **fail** `tasks[0].results[30].stats:mean` number_not_in_quote: mean = 0.47 does not appear in its quote
- **fail** `tasks[0].results[34].stats:mean` number_not_in_quote: mean = 0.47 does not appear in its quote
- **fail** `tasks[0].results[38].stats:mean` number_not_in_quote: mean = 0.47 does not appear in its quote
- **fail** `tasks[0].results[44].stats:mean` number_not_in_quote: mean = 0.096 does not appear in its quote
- **fail** `tasks[0].results[48].stats:mean` number_not_in_quote: mean = 0.096 does not appear in its quote
- **fail** `tasks[0].results[64].stats:mean` number_not_in_quote: mean = 0.619 does not appear in its quote
- **fail** `tasks[0].results[68].stats:mean` number_not_in_quote: mean = 0.619 does not appear in its quote
- **fail** `tasks[1].results[0].stats:mean` number_not_in_quote: mean = 0.853 does not appear in its quote
- **fail** `tasks[1].results[4].stats:mean` number_not_in_quote: mean = 0.853 does not appear in its quote
- **fail** `tasks[1].results[8].stats:mean` number_not_in_quote: mean = 0.853 does not appear in its quote
- **fail** `tasks[1].results[10].stats:mean` number_not_in_quote: mean = 0.829 does not appear in its quote
- **fail** `tasks[1].results[14].stats:mean` number_not_in_quote: mean = 0.829 does not appear in its quote
- **fail** `tasks[1].results[18].stats:mean` number_not_in_quote: mean = 0.829 does not appear in its quote
- **fail** `tasks[1].results[20].stats:mean` number_not_in_quote: mean = 0.843 does not appear in its quote
- **fail** `tasks[1].results[24].stats:mean` number_not_in_quote: mean = 0.843 does not appear in its quote
- **fail** `tasks[1].results[28].stats:mean` number_not_in_quote: mean = 0.843 does not appear in its quote
- **fail** `tasks[1].results[30].stats:mean` number_not_in_quote: mean = 0.794 does not appear in its quote
- **fail** `tasks[1].results[34].stats:mean` number_not_in_quote: mean = 0.794 does not appear in its quote
- **fail** `tasks[1].results[38].stats:mean` number_not_in_quote: mean = 0.794 does not appear in its quote
- **fail** `tasks[1].results[40].stats:mean` number_not_in_quote: mean = 0.797 does not appear in its quote
- **fail** `tasks[1].results[44].stats:mean` number_not_in_quote: mean = 0.797 does not appear in its quote
- **fail** `tasks[1].results[48].stats:mean` number_not_in_quote: mean = 0.797 does not appear in its quote
- **fail** `tasks[1].results[50].stats:mean` number_not_in_quote: mean = 0.675 does not appear in its quote
- **fail** `tasks[1].results[54].stats:mean` number_not_in_quote: mean = 0.675 does not appear in its quote
- **fail** `tasks[1].results[58].stats:mean` number_not_in_quote: mean = 0.675 does not appear in its quote
- **fail** `tasks[1].results[60].stats:mean` number_not_in_quote: mean = 0.822 does not appear in its quote
- **fail** `tasks[1].results[64].stats:mean` number_not_in_quote: mean = 0.822 does not appear in its quote
- **fail** `tasks[1].results[68].stats:mean` number_not_in_quote: mean = 0.822 does not appear in its quote
- **fail** `tasks[1].results[70].stats:mean` number_not_in_quote: mean = 71.182 does not appear in its quote
- **fail** `tasks[1].results[74].stats:mean` number_not_in_quote: mean = 71.182 does not appear in its quote
- **fail** `tasks[1].results[78].stats:mean` number_not_in_quote: mean = 71.182 does not appear in its quote
- **fail** `tasks[1].results[80].stats:mean` number_not_in_quote: mean = 60.808 does not appear in its quote
- **fail** `tasks[1].results[84].stats:mean` number_not_in_quote: mean = 60.808 does not appear in its quote
- **fail** `tasks[1].results[88].stats:mean` number_not_in_quote: mean = 60.808 does not appear in its quote
- **fail** `tasks[1].results[90].stats:mean` number_not_in_quote: mean = 49.524 does not appear in its quote
- **fail** `tasks[1].results[94].stats:mean` number_not_in_quote: mean = 49.524 does not appear in its quote
- **fail** `tasks[1].results[98].stats:mean` number_not_in_quote: mean = 49.524 does not appear in its quote
- **fail** `tasks[1].results[100].stats:mean` number_not_in_quote: mean = 76.801 does not appear in its quote
- **fail** `tasks[1].results[104].stats:mean` number_not_in_quote: mean = 76.801 does not appear in its quote
- **fail** `tasks[1].results[108].stats:mean` number_not_in_quote: mean = 76.801 does not appear in its quote
- **fail** `tasks[1].results[110].stats:mean` number_not_in_quote: mean = 72.944 does not appear in its quote
- **fail** `tasks[1].results[114].stats:mean` number_not_in_quote: mean = 72.944 does not appear in its quote
- **fail** `tasks[1].results[118].stats:mean` number_not_in_quote: mean = 72.944 does not appear in its quote
- **fail** `tasks[1].results[120].stats:mean` number_not_in_quote: mean = 60.052 does not appear in its quote
- **fail** `tasks[1].results[124].stats:mean` number_not_in_quote: mean = 60.052 does not appear in its quote
- **fail** `tasks[1].results[128].stats:mean` number_not_in_quote: mean = 60.052 does not appear in its quote
- **fail** `tasks[1].results[130].stats:mean` number_not_in_quote: mean = 28.962 does not appear in its quote
- **fail** `tasks[1].results[134].stats:mean` number_not_in_quote: mean = 28.962 does not appear in its quote
- **fail** `tasks[1].results[138].stats:mean` number_not_in_quote: mean = 28.962 does not appear in its quote
- **fail** `tasks[2].results[0].stats:mean` number_not_in_quote: mean = 0.654 does not appear in its quote
- **fail** `tasks[2].results[4].stats:mean` number_not_in_quote: mean = 0.654 does not appear in its quote
- **fail** `tasks[2].results[8].stats:mean` number_not_in_quote: mean = 0.654 does not appear in its quote
- **fail** `tasks[2].results[10].stats:mean` number_not_in_quote: mean = 0.535 does not appear in its quote
- **fail** `tasks[2].results[14].stats:mean` number_not_in_quote: mean = 0.535 does not appear in its quote
- **fail** `tasks[2].results[20].stats:mean` number_not_in_quote: mean = 0.685 does not appear in its quote
- **fail** `tasks[2].results[30].stats:mean` number_not_in_quote: mean = 0.346 does not appear in its quote
- **fail** `tasks[2].results[40].stats:mean` number_not_in_quote: mean = 0.112 does not appear in its quote
- **fail** `tasks[2].results[50].stats:mean` number_not_in_quote: mean = 18.788 does not appear in its quote
- **warn** `tasks[0].results[1].effect:n_obs` n_not_in_quote: n_obs = 1269 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[2].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[2].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[3].effect:se` number_on_page_not_in_quote: se = 0.042 is on the cited page but not in the quote
- **warn** `tasks[0].results[5].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[6].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[7].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[9].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[11].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[12].effect:se` number_on_page_not_in_quote: se = 0.027 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[13].effect:se` number_on_page_not_in_quote: se = 0.031 is on the cited page but not in the quote
- **warn** `tasks[0].results[15].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[16].effect:se` number_on_page_not_in_quote: se = 0.028 is on the cited page but not in the quote
- **warn** `tasks[0].results[17].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[19].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[21].effect:n_obs` n_not_in_quote: n_obs = 1269 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[22].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[22].effect:se` number_on_page_not_in_quote: se = 0.424 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[23].effect:se` number_on_page_not_in_quote: se = 0.517 is on the cited page but not in the quote
- **warn** `tasks[0].results[25].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[26].effect:se` number_on_page_not_in_quote: se = 0.457 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[27].effect:se` number_on_page_not_in_quote: se = 0.507 is on the cited page but not in the quote
- **warn** `tasks[0].results[29].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[31].effect:n_obs` n_not_in_quote: n_obs = 1269 is not in the quote (counts are often stated elsewhere)
- **warn** `tasks[0].results[32].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[32].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[33].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[35].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[36].effect:se` number_on_page_not_in_quote: se = 0.039 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[37].effect:se` number_on_page_not_in_quote: se = 0.04 is on the cited page but not in the quote
- **warn** `tasks[0].results[39].effect:n_obs` number_on_page_not_in_quote: n_obs = 1269 is on the cited page but not in the quote
- **warn** `tasks[0].results[41].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[42].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[43].effect:se` number_on_page_not_in_quote: se = 0.047 is on the cited page but not in the quote
- **warn** `tasks[0].results[45].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[46].effect:se` number_on_page_not_in_quote: se = 0.045 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[47].effect:se` number_on_page_not_in_quote: se = 0.049 is on the cited page but not in the quote
- **warn** `tasks[0].results[49].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[51].effect:se` number_on_page_not_in_quote: se = 0.096 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[52].effect:se` number_on_page_not_in_quote: se = 0.128 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- **warn** `tasks[0].results[53].effect:se` number_on_page_not_in_quote: se = 0.109 is on the cited page but not in the quote
- **warn** `tasks[0].results[55].effect:n_obs` number_on_page_not_in_quote: n_obs = 531 is on the cited page but not in the quote
- …

## Stability across runs (primary vs r2)

- tasks: 4 of 4 aligned (4 in r2); arms 8 of 8; outcomes 27 of 27
- estimands: 189 in both runs, 0 only here, 0 only in r2
- estimates: 189 stable, 0 with a differing field, 0 without a counterpart in r2, 0 extra in r2
- design cells equal: study 13/14, tasks 0/0, arms 0/0
- design cells over 0 runs and the primary: 195 agree, 2 settled by a majority (uncertainty marker), 25 unsettled (for a coder)

Disagreements:

- `study.data_source`: ('experimental_data', 'public_admin_data') by 2 of 3 readings; also ('ai_usage_data', 'experimental_data', 'public_admin_data') (1)
- `study.incentivized`: 'not_stated' by 2 of 3 readings; also no (1)
- `tasks[0].arms[0].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[1].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[2].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[3].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[4].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[5].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[6].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[0].arms[7].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[0].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[1].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[2].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[3].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[4].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[5].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[6].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[1].arms[7].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[0].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[1].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[2].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[3].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[4].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[5].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[6].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[2].arms[7].sample_representativeness`: 2 readings, no majority: population_wide (1), representative_sample (1)
- `tasks[3].task_label`: 2 readings, no majority: writing (1), editing_feedback (1)
